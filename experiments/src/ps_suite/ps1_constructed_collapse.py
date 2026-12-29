"""Constructed paired-world calibration for the PS-1 measurement contract.

This module asks whether a fixed measurement pipeline recognizes a distinction
that is present in a richer reference frame and erased by a declared metric
restriction.  It does not compare Structural Observability with telemetry and
does not test PS-2 representation distortion or PS-3 causal attribution.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from enum import Enum
import hashlib
import json
import math
from pathlib import Path
from statistics import fmean
from typing import Any, Mapping, Sequence

import numpy as np

from ._types import ExperimentConfig
from .graphgen import build_graph
from .scenarios import structural_observability_pilot_configs
from .telemetry import simulate_telemetry

FULL_METRICS = (0, 1, 2, 3, 4)
SHAM_METRICS = (0, 1, 2)
RESTRICTED_METRICS = (2, 3, 4)
SIGNATURE_METRICS = (0, 1)
SIGNATURE_AMPLITUDE = 6.0
EXPERIMENT_VERSION = "v4.4.3-ps1-measurement-calibration"


class CalibrationStatus(str, Enum):
    """Fail-closed outcomes for the bounded PS-1 calibration."""

    ABSTAIN = "abstain_design_contract_failed"
    FAILED = "ps1_measurement_contract_failed"
    SUPPORTED = "ps1_measurement_contract_supported"


@dataclass(frozen=True)
class ObservationComparison:
    identical_missing_mask: bool
    finite_pair_count: int
    rmse: float | None
    maximum_absolute_difference: float | None


@dataclass(frozen=True)
class DecoderResult:
    predicted_label: str
    finite_node_count: int
    top_score: float


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def validate_preregistration(
    preregistration: Mapping[str, Any],
    lock: Mapping[str, Any],
    preregistration_path: Path,
) -> None:
    """Reject drift from the prospectively fixed measurement contract."""

    if sha256_file(preregistration_path) != lock.get("preregistration_sha256"):
        raise ValueError("preregistration hash does not match its analysis lock")
    if preregistration.get("version") != EXPERIMENT_VERSION:
        raise ValueError("unexpected PS-1 calibration version")
    if lock.get("execution_started") is not False:
        raise ValueError("analysis lock must record its pre-execution state")

    dataset = preregistration.get("dataset", {})
    if int(dataset.get("expected_pairs", -1)) != 32:
        raise ValueError("the locked PS-1 calibration must contain 32 pairs")
    if int(dataset.get("pairs_per_configuration", -1)) != 4:
        raise ValueError("the locked PS-1 calibration requires four pairs per config")
    if int(dataset.get("n_metrics", -1)) != len(FULL_METRICS):
        raise ValueError("the locked PS-1 calibration requires five metrics")
    if dataset.get("future_heldout_accessed_in_this_slice") is not False:
        raise ValueError("the future held-out seed must remain unread")

    construction = preregistration.get("paired_world_construction", {})
    if tuple(construction.get("signature_metric_indices", ())) != SIGNATURE_METRICS:
        raise ValueError("signature metrics differ from the executable contract")
    if float(construction.get("signature_amplitude", math.nan)) != SIGNATURE_AMPLITUDE:
        raise ValueError("signature amplitude differs from the executable contract")

    frames = preregistration.get("frames", {})
    observed = {
        "full": tuple(frames.get("full", {}).get("retained_metric_indices", ())),
        "task_preserving_sham": tuple(
            frames.get("task_preserving_sham", {}).get("retained_metric_indices", ())
        ),
        "task_relevant_restricted": tuple(
            frames.get("task_relevant_restricted", {}).get(
                "retained_metric_indices", ()
            )
        ),
    }
    expected = {
        "full": FULL_METRICS,
        "task_preserving_sham": SHAM_METRICS,
        "task_relevant_restricted": RESTRICTED_METRICS,
    }
    if observed != expected:
        raise ValueError("frame definitions differ from the executable contract")


def _telemetry_digest(telemetry: Mapping[str, np.ndarray]) -> str:
    digest = hashlib.sha256()
    for node in sorted(telemetry):
        values = np.asarray(telemetry[node], dtype="<f8")
        missing = np.isnan(values)
        finite = np.nan_to_num(values, nan=0.0, posinf=0.0, neginf=0.0)
        digest.update(node.encode("utf-8"))
        digest.update(json.dumps(values.shape).encode("ascii"))
        digest.update(np.asarray(missing, dtype=np.uint8).tobytes(order="C"))
        digest.update(np.asarray(finite, dtype="<f8").tobytes(order="C"))
    return digest.hexdigest()


def project_telemetry(
    telemetry: Mapping[str, np.ndarray],
    retained_metrics: Sequence[int],
) -> dict[str, np.ndarray]:
    """Apply a fixed metric projection without mutating the source world."""

    retained = tuple(int(index) for index in retained_metrics)
    if not retained or len(set(retained)) != len(retained):
        raise ValueError("retained metric indices must be non-empty and unique")
    projected: dict[str, np.ndarray] = {}
    for node, values in telemetry.items():
        array = np.asarray(values, dtype=float)
        if array.ndim != 2 or min(retained) < 0 or max(retained) >= array.shape[1]:
            raise ValueError("metric projection falls outside telemetry support")
        projected[node] = np.array(array[:, retained], copy=True)
    return projected


def construct_paired_worlds(
    base_telemetry: Mapping[str, np.ndarray],
    *,
    root_a: str,
    root_b: str,
    t0: int,
    t1: int,
    signature_metrics: Sequence[int] = SIGNATURE_METRICS,
    signature_amplitude: float = SIGNATURE_AMPLITUDE,
) -> tuple[dict[str, np.ndarray], dict[str, np.ndarray]]:
    """Create two worlds differing only in the labeled root signature."""

    if root_a == root_b or root_a not in base_telemetry or root_b not in base_telemetry:
        raise ValueError("paired worlds require two distinct supported roots")
    metrics = tuple(int(index) for index in signature_metrics)
    if metrics != SIGNATURE_METRICS:
        raise ValueError("unexpected signature metric set")
    if float(signature_amplitude) != SIGNATURE_AMPLITUDE:
        raise ValueError("unexpected signature amplitude")

    world_a = {
        node: np.array(values, dtype=float, copy=True)
        for node, values in base_telemetry.items()
    }
    world_b = {
        node: np.array(values, dtype=float, copy=True)
        for node, values in base_telemetry.items()
    }
    sample = world_a[root_a]
    if not (0 <= int(t0) < int(t1) <= sample.shape[0]):
        raise ValueError("signature window falls outside telemetry support")
    if max(metrics) >= sample.shape[1]:
        raise ValueError("signature metrics fall outside telemetry support")

    rows = np.arange(int(t0), int(t1), dtype=int)
    world_a[root_a][np.ix_(rows, np.asarray(metrics, dtype=int))] += signature_amplitude
    world_b[root_b][np.ix_(rows, np.asarray(metrics, dtype=int))] += signature_amplitude
    return world_a, world_b


def compare_observations(
    world_a: Mapping[str, np.ndarray],
    world_b: Mapping[str, np.ndarray],
) -> ObservationComparison:
    """Measure paired observation difference while preserving missingness."""

    if set(world_a) != set(world_b):
        raise ValueError("paired observations require identical node support")
    identical_masks = True
    differences: list[np.ndarray] = []
    for node in sorted(world_a):
        left = np.asarray(world_a[node], dtype=float)
        right = np.asarray(world_b[node], dtype=float)
        if left.shape != right.shape:
            raise ValueError("paired observations require identical shapes")
        left_missing = np.isnan(left)
        right_missing = np.isnan(right)
        identical_masks = bool(
            identical_masks and np.array_equal(left_missing, right_missing)
        )
        common = np.isfinite(left) & np.isfinite(right)
        if np.any(common):
            differences.append(left[common] - right[common])

    if not differences:
        return ObservationComparison(identical_masks, 0, None, None)
    vector = np.concatenate(differences)
    return ObservationComparison(
        identical_missing_mask=identical_masks,
        finite_pair_count=int(vector.size),
        rmse=float(np.sqrt(np.mean(np.square(vector)))),
        maximum_absolute_difference=float(np.max(np.abs(vector))),
    )


def decode_root(
    telemetry: Mapping[str, np.ndarray],
    *,
    t0: int,
    t1: int,
) -> DecoderResult:
    """Run the locked incident-minus-baseline decoder with ID tie breaking."""

    scores: list[tuple[str, float]] = []
    for node in sorted(telemetry):
        values = np.asarray(telemetry[node], dtype=float)
        baseline = values[: int(t0)]
        incident = values[int(t0) : int(t1)]
        baseline_finite = baseline[np.isfinite(baseline)]
        incident_finite = incident[np.isfinite(incident)]
        if baseline_finite.size == 0 or incident_finite.size == 0:
            score = -math.inf
        else:
            score = float(np.mean(incident_finite) - np.mean(baseline_finite))
        scores.append((node, score))
    if not scores:
        raise ValueError("decoder requires at least one node")
    ranked = sorted(scores, key=lambda item: (-item[1], item[0]))
    return DecoderResult(
        predicted_label=ranked[0][0],
        finite_node_count=sum(math.isfinite(score) for _, score in scores),
        top_score=float(ranked[0][1]),
    )


def _construction_matches_contract(
    base: Mapping[str, np.ndarray],
    world_a: Mapping[str, np.ndarray],
    world_b: Mapping[str, np.ndarray],
    *,
    root_a: str,
    root_b: str,
    t0: int,
    t1: int,
) -> bool:
    expected_a, expected_b = construct_paired_worlds(
        base,
        root_a=root_a,
        root_b=root_b,
        t0=t0,
        t1=t1,
    )
    return all(
        np.array_equal(world_a[node], expected_a[node], equal_nan=True)
        and np.array_equal(world_b[node], expected_b[node], equal_nan=True)
        for node in base
    )


def run_calibration_case(
    *,
    config: ExperimentConfig,
    config_id: int,
    pair_index: int,
    seed_graph: int,
    seed_telemetry: int,
    preregistration: Mapping[str, Any],
) -> dict[str, Any]:
    """Run one fixed constructed pair through all three declared frames."""

    if int(config.tele.n_metrics) != len(FULL_METRICS):
        raise ValueError("PS-1 calibration requires exactly five metrics")
    graph, services, _, hubs = build_graph(config.graph, seed_graph)
    non_hubs = sorted(service for service in services if service not in set(hubs))
    if len(non_hubs) < 2:
        raise ValueError("PS-1 calibration requires two non-hub candidate roots")
    root_a, root_b = non_hubs[:2]

    base_config = replace(
        config,
        tele=replace(config.tele, incident_amp=0.0),
    )
    base, _, _ = simulate_telemetry(
        graph,
        list(hubs),
        non_hubs,
        base_config.tele,
        base_config.incident,
        seed_telemetry,
    )
    world_a, world_b = construct_paired_worlds(
        base,
        root_a=root_a,
        root_b=root_b,
        t0=config.tele.t0,
        t1=config.tele.t1,
    )
    construction_valid = _construction_matches_contract(
        base,
        world_a,
        world_b,
        root_a=root_a,
        root_b=root_b,
        t0=config.tele.t0,
        t1=config.tele.t1,
    )

    frame_metrics = {
        "full": FULL_METRICS,
        "task_preserving_sham": SHAM_METRICS,
        "task_relevant_restricted": RESTRICTED_METRICS,
    }
    frames: dict[str, Any] = {}
    for frame_name, retained_metrics in frame_metrics.items():
        projected_a = project_telemetry(world_a, retained_metrics)
        projected_b = project_telemetry(world_b, retained_metrics)
        comparison = compare_observations(projected_a, projected_b)
        decoder_a = decode_root(projected_a, t0=config.tele.t0, t1=config.tele.t1)
        decoder_b = decode_root(projected_b, t0=config.tele.t0, t1=config.tele.t1)
        frames[frame_name] = {
            "retained_metric_indices": list(retained_metrics),
            "observation_comparison": asdict(comparison),
            "decoder_world_a": asdict(decoder_a),
            "decoder_world_b": asdict(decoder_b),
            "world_a_correct": decoder_a.predicted_label == root_a,
            "world_b_correct": decoder_b.predicted_label == root_b,
            "paired_decoder_output_identical": (
                decoder_a.predicted_label == decoder_b.predicted_label
            ),
        }

    gates = preregistration["decision_gates"]
    full = frames["full"]
    sham = frames["task_preserving_sham"]
    restricted = frames["task_relevant_restricted"]
    full_comparison = full["observation_comparison"]
    sham_comparison = sham["observation_comparison"]
    restricted_comparison = restricted["observation_comparison"]
    full_distinguished = bool(
        full_comparison["rmse"] is not None
        and full_comparison["rmse"] > float(gates["minimum_full_observation_distance"])
        and full["world_a_correct"]
        and full["world_b_correct"]
    )
    sham_preserved = bool(
        sham_comparison["rmse"] is not None
        and sham_comparison["rmse"] > float(gates["minimum_sham_observation_distance"])
        and sham["world_a_correct"]
        and sham["world_b_correct"]
    )
    restricted_collapsed = bool(
        restricted_comparison["maximum_absolute_difference"] is not None
        and restricted_comparison["maximum_absolute_difference"]
        <= float(gates["maximum_restricted_absolute_difference"])
        and restricted["paired_decoder_output_identical"]
    )
    all_masks_identical = all(
        frame["observation_comparison"]["identical_missing_mask"]
        for frame in frames.values()
    )

    return {
        "case_id": f"cfg-{config_id:02d}-pair-{pair_index:02d}",
        "config_id": int(config_id),
        "pair_index": int(pair_index),
        "seed_graph": int(seed_graph),
        "seed_telemetry": int(seed_telemetry),
        "candidate_root_a": root_a,
        "candidate_root_b": root_b,
        "missing_rate": float(config.tele.missing_rate),
        "incident_mode_in_grid": config.incident.mode,
        "alpha_in_grid": float(config.affinity.alpha),
        "topology_mode_in_grid": config.affinity.topology_mode,
        "base_telemetry_sha256": _telemetry_digest(base),
        "world_a_sha256": _telemetry_digest(world_a),
        "world_b_sha256": _telemetry_digest(world_b),
        "construction_valid": construction_valid,
        "all_missing_masks_identical": all_masks_identical,
        "frames": frames,
        "task_distinction": {
            "full_distinguished": full_distinguished,
            "sham_preserved": sham_preserved,
            "restricted_collapsed": restricted_collapsed,
        },
    }


def analyze_calibration_rows(
    rows: Sequence[Mapping[str, Any]],
    preregistration: Mapping[str, Any],
) -> dict[str, Any]:
    """Apply the locked aggregate gates without repairing an observed result."""

    gates = preregistration["decision_gates"]
    expected_pairs = int(gates["required_pair_count"])
    pair_count = len(rows)
    frame_names = (
        "full",
        "task_preserving_sham",
        "task_relevant_restricted",
    )
    finite = all(
        row["frames"][name]["observation_comparison"]["rmse"] is not None
        and row["frames"][name]["observation_comparison"]["maximum_absolute_difference"]
        is not None
        for row in rows
        for name in frame_names
    )
    construction_valid = bool(rows) and all(row["construction_valid"] for row in rows)
    mask_rate = (
        fmean(float(row["all_missing_masks_identical"]) for row in rows)
        if rows
        else 0.0
    )
    full_distances = [
        float(row["frames"]["full"]["observation_comparison"]["rmse"])
        for row in rows
        if row["frames"]["full"]["observation_comparison"]["rmse"] is not None
    ]
    sham_distances = [
        float(row["frames"]["task_preserving_sham"]["observation_comparison"]["rmse"])
        for row in rows
        if row["frames"]["task_preserving_sham"]["observation_comparison"]["rmse"]
        is not None
    ]
    restricted_maxima = [
        float(
            row["frames"]["task_relevant_restricted"]["observation_comparison"][
                "maximum_absolute_difference"
            ]
        )
        for row in rows
        if row["frames"]["task_relevant_restricted"]["observation_comparison"][
            "maximum_absolute_difference"
        ]
        is not None
    ]
    full_predictions = [
        float(row["frames"]["full"][key])
        for row in rows
        for key in ("world_a_correct", "world_b_correct")
    ]
    sham_predictions = [
        float(row["frames"]["task_preserving_sham"][key])
        for row in rows
        for key in ("world_a_correct", "world_b_correct")
    ]
    restricted_collapse_rate = (
        fmean(float(row["task_distinction"]["restricted_collapsed"]) for row in rows)
        if rows
        else 0.0
    )
    full_accuracy = fmean(full_predictions) if full_predictions else 0.0
    sham_accuracy = fmean(sham_predictions) if sham_predictions else 0.0

    design_gates = {
        "pair_count_exact": pair_count == expected_pairs,
        "construction_matches_lock_all_cases": construction_valid,
        "finite_measurements_all_cases": finite,
        "identical_missing_mask_rate_meets_minimum": mask_rate
        >= float(gates["minimum_identical_missing_mask_rate"]),
        "future_heldout_seed_remained_unread": preregistration["dataset"][
            "future_heldout_accessed_in_this_slice"
        ]
        is False,
    }
    outcome_gates = {
        "full_distance_exceeds_minimum_all_cases": bool(full_distances)
        and min(full_distances) > float(gates["minimum_full_observation_distance"]),
        "sham_distance_exceeds_minimum_all_cases": bool(sham_distances)
        and min(sham_distances) > float(gates["minimum_sham_observation_distance"]),
        "restricted_difference_within_maximum_all_cases": bool(restricted_maxima)
        and max(restricted_maxima)
        <= float(gates["maximum_restricted_absolute_difference"]),
        "full_decoder_accuracy_meets_minimum": full_accuracy
        >= float(gates["minimum_full_decoder_accuracy"]),
        "sham_decoder_accuracy_meets_minimum": sham_accuracy
        >= float(gates["minimum_sham_decoder_accuracy"]),
        "restricted_pair_collapse_rate_meets_minimum": restricted_collapse_rate
        >= float(gates["minimum_restricted_pair_collapse_rate"]),
    }
    if not all(design_gates.values()):
        status = CalibrationStatus.ABSTAIN
    elif all(outcome_gates.values()):
        status = CalibrationStatus.SUPPORTED
    else:
        status = CalibrationStatus.FAILED

    supported = status is CalibrationStatus.SUPPORTED
    return {
        "gate_status": status.value,
        "design_gates": design_gates,
        "outcome_gates": outcome_gates,
        "all_design_gates_pass": all(design_gates.values()),
        "all_outcome_gates_pass": all(outcome_gates.values()),
        "descriptive_outcomes": {
            "pair_count": pair_count,
            "minimum_full_observation_distance": (
                min(full_distances) if full_distances else None
            ),
            "minimum_sham_observation_distance": (
                min(sham_distances) if sham_distances else None
            ),
            "maximum_restricted_absolute_difference": (
                max(restricted_maxima) if restricted_maxima else None
            ),
            "full_decoder_accuracy": float(full_accuracy),
            "sham_decoder_accuracy": float(sham_accuracy),
            "restricted_pair_collapse_rate": float(restricted_collapse_rate),
            "identical_missing_mask_rate": float(mask_rate),
            "full_distinguished_pair_rate": (
                float(
                    fmean(
                        float(row["task_distinction"]["full_distinguished"])
                        for row in rows
                    )
                )
                if rows
                else 0.0
            ),
            "sham_preserved_pair_rate": (
                float(
                    fmean(
                        float(row["task_distinction"]["sham_preserved"]) for row in rows
                    )
                )
                if rows
                else 0.0
            ),
        },
        "bounded_warrant": (
            "CONSTRUCTED_PS1_MEASUREMENT_CALIBRATION_ONLY"
            if supported
            else "NO_PS1_MEASUREMENT_WARRANT"
        ),
        "withheld_warrants": [
            "NO_PS2_REPRESENTATION_DISTORTION_WARRANT",
            "NO_PS3_ATTRIBUTION_WARRANT",
            "NO_STRUCTURAL_OBSERVABILITY_SUPERIORITY_WARRANT",
            "NO_EXTERNAL_REPLICATION_WARRANT",
            "NO_REAL_INCIDENT_VALIDATION_WARRANT",
            "NO_DOMAIN_GENERALIZATION_WARRANT",
            "NO_INTERVENTION_AUTHORITY",
        ],
        "interpretation": (
            "The locked implementation recognized the constructed PS-1 collapse. "
            "This calibrates only the measurement contract."
            if supported
            else (
                "The design contract failed, so the calibration abstains."
                if status is CalibrationStatus.ABSTAIN
                else "At least one locked outcome gate failed; the PS-1 measurement remains blocked."
            )
        ),
    }


def _select_configs(configs: Sequence[Any], limit: int) -> list[Any]:
    if limit <= 0 or limit >= len(configs):
        return list(configs)
    if limit == 1:
        return [configs[0]]
    last = len(configs) - 1
    indices = sorted({round(index * last / (limit - 1)) for index in range(limit)})
    return [configs[index] for index in indices]


def run_calibration_suite(
    preregistration: Mapping[str, Any],
    preregistration_sha256: str,
) -> dict[str, Any]:
    """Execute the exact locked 32-pair calibration set."""

    dataset = preregistration["dataset"]
    config_count = 8
    pairs_per_config = int(dataset["pairs_per_configuration"])
    base_seed = int(dataset["base_seed"])
    configs = _select_configs(structural_observability_pilot_configs(), config_count)
    rows: list[dict[str, Any]] = []
    for config_id, config in enumerate(configs):
        for pair_index in range(pairs_per_config):
            seed_graph = int(base_seed + (config_id * 10000) + (pair_index * 17))
            seed_telemetry = int(seed_graph + 5)
            rows.append(
                run_calibration_case(
                    config=config,
                    config_id=config_id,
                    pair_index=pair_index,
                    seed_graph=seed_graph,
                    seed_telemetry=seed_telemetry,
                    preregistration=preregistration,
                )
            )
    analysis = analyze_calibration_rows(rows, preregistration)
    return {
        "artifact": "ps1-constructed-collapse-calibration-execution-v0.1",
        "suite_version": EXPERIMENT_VERSION,
        "preregistration": {
            "artifact": preregistration["artifact"],
            "sha256": preregistration_sha256,
            "locked_date": preregistration["locked_date"],
            "scope": preregistration["registration_scope"],
        },
        "evidence_lineage": preregistration["evidence_lineage"],
        "config_count": len(configs),
        "pairs_per_config": pairs_per_config,
        "base_seed": base_seed,
        "future_heldout_seed": {
            "base_seed": int(dataset["future_heldout_base_seed"]),
            "accessed": False,
        },
        "pair_count": len(rows),
        "frames": preregistration["frames"],
        "analysis": analysis,
        "rows": rows,
        "claim_boundary": (
            "This execution tests only whether the implementation detects a "
            "distinguishability collapse known by construction. Complete "
            "telemetry is not a competing method in this calibration. The "
            "result cannot establish PS-2 distortion, PS-3 attribution, "
            "Structural Observability superiority, natural-frame behavior, "
            "external validity, domain generality, or intervention authority."
        ),
    }


def render_markdown(report: Mapping[str, Any]) -> str:
    analysis = report["analysis"]
    outcomes = analysis["descriptive_outcomes"]
    lines = [
        "# PS-1 Constructed Collapse Calibration v4.4.3",
        "",
        "## Outcome",
        "",
        f"- Gate status: `{analysis['gate_status']}`",
        f"- Bounded warrant: `{analysis['bounded_warrant']}`",
        f"- Pairs: `{report['pair_count']}`",
        f"- Preregistration SHA-256: `{report['preregistration']['sha256']}`",
        "- Held-out seed 404 accessed: `False`",
        "",
        "## Locked gates",
        "",
    ]
    for name, value in analysis["design_gates"].items():
        lines.append(f"- Design `{name}`: `{value}`")
    for name, value in analysis["outcome_gates"].items():
        lines.append(f"- Outcome `{name}`: `{value}`")
    lines.extend(
        [
            "",
            "## Measurements",
            "",
            f"- Minimum full-frame observation distance: `{outcomes['minimum_full_observation_distance']}`",
            f"- Minimum sham-frame observation distance: `{outcomes['minimum_sham_observation_distance']}`",
            f"- Maximum restricted-frame absolute difference: `{outcomes['maximum_restricted_absolute_difference']}`",
            f"- Full-frame decoder accuracy: `{outcomes['full_decoder_accuracy']}`",
            f"- Sham-frame decoder accuracy: `{outcomes['sham_decoder_accuracy']}`",
            f"- Restricted pair-collapse rate: `{outcomes['restricted_pair_collapse_rate']}`",
            f"- Identical missing-mask rate: `{outcomes['identical_missing_mask_rate']}`",
            "",
            "## Interpretation",
            "",
            str(analysis["interpretation"]),
            "",
            "The calibration does not compare Structural Observability with standard telemetry. The later Perceptual Shadows paper treats complete telemetry as a reference surface for measuring recoverable signal under projection.",
            "",
            "## Claim boundary",
            "",
            str(report["claim_boundary"]),
            "",
        ]
    )
    return "\n".join(lines)

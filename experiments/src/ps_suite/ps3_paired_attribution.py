"""Prospectively locked paired-frame experiment for the PS-3 candidate gate.

The experiment is deliberately narrow: it reuses one synthetic graph and raw
telemetry realization across a full frame, a dimension-matched sham
restriction, and a task-relevant restriction. A positive result is at most an
internal synthetic PS-3 candidate under this exact simulator and operator.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from enum import Enum
import hashlib
import json
import math
from pathlib import Path
import random
from statistics import fmean
from typing import Any, Mapping, Sequence

import numpy as np

from ._types import ExperimentConfig
from .affinity import (
    blend_affinity,
    extract_node_features,
    telemetry_similarity_knn,
    topology_similarity_knn,
)
from .cartography import normalize_to_prob
from .correspondence import CorrespondenceContract
from .graphgen import build_graph
from .operators import backward_diffusion_root_score
from .ps3_empirical_gate import (
    AccessManifest,
    assess_equal_access,
    assess_matched_attribution,
)
from .scenarios import structural_observability_pilot_configs
from .telemetry import simulate_telemetry


FULL_METRICS = (0, 1, 2, 3, 4)
SHAM_METRICS = (0, 1, 2)
RESTRICTED_METRICS = (2, 3, 4)
EXPERIMENT_VERSION = "v4.4.2-paired-attribution"


class PairedGateStatus(str, Enum):
    """Fail-closed outcomes for the bounded paired experiment."""

    ABSTAIN = "abstain_design_contract_failed"
    CONTESTED = "internal_synthetic_ps3_candidate_contested"
    CANDIDATE = "internal_synthetic_ps3_candidate_supported"


@dataclass(frozen=True)
class BootstrapMeanAssessment:
    n_pairs: int
    mean: float
    bootstrap_ci_low: float
    bootstrap_ci_high: float
    confidence: float
    threshold: float
    rule: str
    passes: bool


@dataclass
class _ArmResult:
    name: str
    retained_metrics: tuple[int, ...]
    predicted_root: str
    true_rank: int
    normalized_rank_loss: float
    task_distinction_margin: float
    affinity: Any
    guidance: np.ndarray

    def public_record(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "retained_metric_indices": list(self.retained_metrics),
            "retained_metric_count": len(self.retained_metrics),
            "predicted_root": self.predicted_root,
            "true_rank": self.true_rank,
            "normalized_rank_loss": self.normalized_rank_loss,
            "task_distinction_margin": self.task_distinction_margin,
        }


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
    """Fail if the analysis lock or bounded execution contract has drifted."""

    observed_hash = sha256_file(preregistration_path)
    if observed_hash != lock.get("preregistration_sha256"):
        raise ValueError("preregistration hash does not match its analysis lock")
    if preregistration.get("version") != EXPERIMENT_VERSION:
        raise ValueError("unexpected paired-attribution version")
    if lock.get("execution_started") is not False:
        raise ValueError("analysis lock must record its pre-execution state")
    dataset = preregistration.get("dataset", {})
    if int(dataset.get("expected_pairs", -1)) != 64:
        raise ValueError("the locked paired experiment must contain 64 pairs")
    if int(dataset.get("n_metrics", -1)) != len(FULL_METRICS):
        raise ValueError("the locked projection requires five telemetry metrics")
    arms = preregistration.get("arms", {})
    observed = {
        "full": tuple(arms.get("full", {}).get("retained_metric_indices", ())),
        "task_preserving_sham": tuple(
            arms.get("task_preserving_sham", {}).get(
                "retained_metric_indices",
                (),
            )
        ),
        "task_relevant_restricted": tuple(
            arms.get("task_relevant_restricted", {}).get(
                "retained_metric_indices",
                (),
            )
        ),
    }
    expected = {
        "full": FULL_METRICS,
        "task_preserving_sham": SHAM_METRICS,
        "task_relevant_restricted": RESTRICTED_METRICS,
    }
    if observed != expected:
        raise ValueError("arm definitions differ from the executable contract")


def project_telemetry(
    telemetry: Mapping[str, np.ndarray],
    retained_metrics: Sequence[int],
) -> dict[str, np.ndarray]:
    """Apply a fixed metric-subset projection without mutating raw evidence."""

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


def _ranked_nodes(nodes: Sequence[str], scores: np.ndarray) -> list[str]:
    return [
        node
        for node, _ in sorted(
            zip(nodes, scores),
            key=lambda item: (-float(item[1]), item[0]),
        )
    ]


def _run_arm(
    *,
    name: str,
    retained_metrics: tuple[int, ...],
    telemetry: Mapping[str, np.ndarray],
    topology_affinity,
    config: ExperimentConfig,
    true_root: str,
) -> _ArmResult:
    projected = project_telemetry(telemetry, retained_metrics)
    nodes, features, anomaly = extract_node_features(
        projected,
        config.tele.t0,
        config.tele.t1,
    )
    telemetry_affinity = telemetry_similarity_knn(
        features,
        k=config.affinity.tele_k,
    )
    affinity = blend_affinity(
        topology_affinity,
        telemetry_affinity,
        config.affinity,
    )
    scores = backward_diffusion_root_score(
        affinity,
        anomaly,
        config.operator.diffusion_t,
    )
    ranked = _ranked_nodes(nodes, scores)
    true_index = nodes.index(true_root)
    true_rank = ranked.index(true_root) + 1
    nonroot = np.delete(anomaly, true_index)
    margin = float(anomaly[true_index] - np.max(nonroot))
    denominator = max(len(nodes) - 1, 1)
    return _ArmResult(
        name=name,
        retained_metrics=retained_metrics,
        predicted_root=ranked[0],
        true_rank=true_rank,
        normalized_rank_loss=float((true_rank - 1) / denominator),
        task_distinction_margin=margin,
        affinity=affinity,
        guidance=normalize_to_prob(scores),
    )


def _relative_frobenius(reference, candidate) -> float:
    difference = (candidate - reference).tocsr()
    numerator = math.sqrt(float(difference.multiply(difference).sum()))
    denominator = math.sqrt(float(reference.multiply(reference).sum()))
    return float(numerator / max(denominator, np.finfo(float).eps))


def _guidance_comparison(
    *,
    case_id: str,
    target_name: str,
    reference: np.ndarray,
    target: np.ndarray,
    tolerance: float,
    t0: int,
    t1: int,
) -> dict[str, Any]:
    dimension = int(reference.size)
    identity = np.eye(dimension, dtype=float).tolist()
    contract = CorrespondenceContract(
        contract_id=f"cmp-ps3-{case_id}-full-to-{target_name}",
        purpose="Compare root-guidance distributions on identical node support.",
        source_frame_id=f"{case_id}:full",
        target_frame_id=f"{case_id}:{target_name}",
        comparison_domain={
            "support": {
                "source_dimension": dimension,
                "target_dimension": dimension,
                "semantic_axis": "sorted_service_node_identity",
            },
            "time_window": {"start": int(t0), "end": int(t1)},
        },
        kind="stochastic_kernel",
        directionality="source_to_target",
        transform_spec={"kernel": identity},
        divergence_name="total_variation",
        divergence_units="probability_mass",
        tolerance=float(tolerance),
        warrant_status="warranted",
        warrant_basis="Same generated graph, sorted node identities, task, and time window.",
        units_alignment="compatible",
        temporal_alignment="aligned",
        source_aperture="sufficient",
        target_aperture="sufficient",
        uncertainty_method="paired_case_bootstrap_at_suite_level",
        validity_scope="One synthetic case and the declared root-guidance vectors.",
        non_claims=(
            "The identity correspondence does not validate the frame restriction.",
            "Total variation alone does not attribute a cause.",
        ),
    )
    result = contract.compare(reference.tolist(), target.tolist())
    return {
        "contract_id": contract.contract_id,
        "status": result.status.value,
        "divergence": result.divergence,
        "tolerance": tolerance,
        "warrant_status": contract.warrant_status,
        "warrant_basis": contract.warrant_basis,
    }


def run_paired_case(
    *,
    config: ExperimentConfig,
    config_id: int,
    trial_index: int,
    seed_graph: int,
    seed_telemetry: int,
    preregistration: Mapping[str, Any],
) -> dict[str, Any]:
    """Run all three arms on one graph/telemetry realization."""

    if int(config.tele.n_metrics) != len(FULL_METRICS):
        raise ValueError("paired PS-3 execution requires exactly five metrics")
    graph, services, _, hubs = build_graph(config.graph, seed_graph)
    hub_set = set(hubs)
    non_hubs = [service for service in services if service not in hub_set]
    telemetry, true_root, _ = simulate_telemetry(
        graph,
        hubs,
        non_hubs,
        config.tele,
        config.incident,
        seed_telemetry,
    )
    nodes = sorted(telemetry)
    case_id = f"cfg-{config_id:02d}-trial-{trial_index:02d}"
    evidence_digest = _telemetry_digest(telemetry)
    common_steps = tuple(
        preregistration["resource_and_access_contract"]["common_preprocessing"]
    )
    manifest = AccessManifest(
        task_id="synthetic_microservice_root_localization",
        evidence_ids=(case_id, f"raw-telemetry-sha256:{evidence_digest}"),
        preprocessing_steps=common_steps,
        seeds=(int(seed_graph), int(seed_telemetry)),
    )
    full_manifest = manifest
    sham_manifest = manifest
    restricted_manifest = manifest
    full_sham_access = assess_equal_access(full_manifest, sham_manifest)
    full_restricted_access = assess_equal_access(
        full_manifest,
        restricted_manifest,
    )

    topology_affinity = topology_similarity_knn(
        graph,
        nodes,
        k=config.affinity.topo_k,
        sigma_sp=config.affinity.sigma_sp,
        mode=config.affinity.topology_mode,
    )
    full = _run_arm(
        name="full",
        retained_metrics=FULL_METRICS,
        telemetry=telemetry,
        topology_affinity=topology_affinity,
        config=config,
        true_root=true_root,
    )
    sham = _run_arm(
        name="task_preserving_sham",
        retained_metrics=SHAM_METRICS,
        telemetry=telemetry,
        topology_affinity=topology_affinity,
        config=config,
        true_root=true_root,
    )
    restricted = _run_arm(
        name="task_relevant_restricted",
        retained_metrics=RESTRICTED_METRICS,
        telemetry=telemetry,
        topology_affinity=topology_affinity,
        config=config,
        true_root=true_root,
    )

    tolerance = float(
        preregistration["decision_gates"]["per_case_guidance_tv_tolerance"]
    )
    sham_guidance = _guidance_comparison(
        case_id=case_id,
        target_name=sham.name,
        reference=full.guidance,
        target=sham.guidance,
        tolerance=tolerance,
        t0=config.tele.t0,
        t1=config.tele.t1,
    )
    restricted_guidance = _guidance_comparison(
        case_id=case_id,
        target_name=restricted.name,
        reference=full.guidance,
        target=restricted.guidance,
        tolerance=tolerance,
        t0=config.tele.t0,
        t1=config.tele.t1,
    )
    full_distinguished = full.task_distinction_margin > 0.0
    restricted_collapse = bool(
        full_distinguished and restricted.task_distinction_margin <= 0.0
    )
    sham_preservation = bool(
        full_distinguished and sham.task_distinction_margin > 0.0
    )
    resource_parity = bool(
        len(sham.retained_metrics) == len(restricted.retained_metrics)
        and len(sham.retained_metrics)
        == int(
            preregistration["resource_and_access_contract"][
                "matched_arm_metric_count"
            ]
        )
    )

    return {
        "case_id": case_id,
        "config_id": int(config_id),
        "trial_index": int(trial_index),
        "seed_graph": int(seed_graph),
        "seed_telemetry": int(seed_telemetry),
        "true_root": true_root,
        "incident_mode": config.incident.mode,
        "missing_rate": float(config.tele.missing_rate),
        "alpha": float(config.affinity.alpha),
        "topology_mode": config.affinity.topology_mode,
        "raw_evidence_sha256": evidence_digest,
        "access_manifest": {
            **asdict(manifest),
            "fingerprint": manifest.fingerprint,
        },
        "equal_access": {
            "full_vs_sham": asdict(full_sham_access),
            "full_vs_restricted": asdict(full_restricted_access),
            "passes": bool(
                full_sham_access.passes and full_restricted_access.passes
            ),
        },
        "resource_parity": {
            "passes": resource_parity,
            "sham_metric_count": len(sham.retained_metrics),
            "restricted_metric_count": len(restricted.retained_metrics),
            "same_affinity_operator": True,
            "same_diffusion_operator": True,
        },
        "arms": {
            "full": full.public_record(),
            "task_preserving_sham": sham.public_record(),
            "task_relevant_restricted": restricted.public_record(),
        },
        "task_distinction": {
            "full_distinguished": full_distinguished,
            "restricted_collapse": restricted_collapse,
            "sham_preservation": sham_preservation,
        },
        "representation_distortion": {
            "metric": "relative_frobenius_after_identity_node_correspondence",
            "full_to_sham": _relative_frobenius(full.affinity, sham.affinity),
            "full_to_restricted": _relative_frobenius(
                full.affinity,
                restricted.affinity,
            ),
        },
        "guidance_correspondence": {
            "full_to_sham": sham_guidance,
            "full_to_restricted": restricted_guidance,
        },
    }


def _bootstrap_mean_assessment(
    values: Sequence[float],
    *,
    threshold: float,
    rule: str,
    confidence: float,
    bootstrap_samples: int,
    bootstrap_seed: int,
) -> BootstrapMeanAssessment:
    vector = tuple(float(value) for value in values)
    if len(vector) < 4 or any(not math.isfinite(value) for value in vector):
        raise ValueError("bootstrap assessment requires at least four finite pairs")
    rng = random.Random(int(bootstrap_seed))
    n_pairs = len(vector)
    means = sorted(
        fmean(vector[rng.randrange(n_pairs)] for _ in range(n_pairs))
        for _ in range(int(bootstrap_samples))
    )
    alpha = 1.0 - float(confidence)
    low_index = max(0, int(math.floor((alpha / 2.0) * (bootstrap_samples - 1))))
    high_index = min(
        bootstrap_samples - 1,
        int(math.ceil((1.0 - alpha / 2.0) * (bootstrap_samples - 1))),
    )
    low = float(means[low_index])
    high = float(means[high_index])
    if rule == "lower_gt":
        passes = low > threshold
    elif rule == "upper_lte":
        passes = high <= threshold
    else:
        raise ValueError("unknown bootstrap decision rule")
    return BootstrapMeanAssessment(
        n_pairs=n_pairs,
        mean=float(fmean(vector)),
        bootstrap_ci_low=low,
        bootstrap_ci_high=high,
        confidence=float(confidence),
        threshold=float(threshold),
        rule=rule,
        passes=bool(passes),
    )


def analyze_paired_rows(
    rows: Sequence[Mapping[str, Any]],
    preregistration: Mapping[str, Any],
) -> dict[str, Any]:
    """Apply the locked paired gates without post-outcome tuning."""

    gates = preregistration["decision_gates"]
    expected_pairs = int(preregistration["dataset"]["expected_pairs"])
    confidence = float(gates["confidence"])
    bootstrap_samples = int(gates["bootstrap_samples"])
    bootstrap_seed = int(gates["bootstrap_seed"])

    pair_count_exact = len(rows) == expected_pairs
    equal_access = bool(rows) and all(
        row["equal_access"]["passes"] is True for row in rows
    )
    resource_parity = bool(rows) and all(
        row["resource_parity"]["passes"] is True for row in rows
    )
    full_losses = [row["arms"]["full"]["normalized_rank_loss"] for row in rows]
    sham_losses = [
        row["arms"]["task_preserving_sham"]["normalized_rank_loss"]
        for row in rows
    ]
    restricted_losses = [
        row["arms"]["task_relevant_restricted"]["normalized_rank_loss"]
        for row in rows
    ]
    finite_primary = bool(rows) and all(
        math.isfinite(float(value))
        for value in (*full_losses, *sham_losses, *restricted_losses)
    )

    eligible = [
        row for row in rows if row["task_distinction"]["full_distinguished"]
    ]
    eligible_count = len(eligible)
    collapse_rate = (
        sum(row["task_distinction"]["restricted_collapse"] for row in eligible)
        / eligible_count
        if eligible_count
        else None
    )
    sham_preservation_rate = (
        sum(row["task_distinction"]["sham_preservation"] for row in eligible)
        / eligible_count
        if eligible_count
        else None
    )
    eligible_count_passes = eligible_count >= int(
        gates["minimum_full_distinguished_cases"]
    )
    collapse_rate_passes = bool(
        collapse_rate is not None
        and collapse_rate >= float(gates["minimum_restricted_collapse_rate"])
    )
    sham_preservation_passes = bool(
        sham_preservation_rate is not None
        and sham_preservation_rate
        >= float(gates["minimum_sham_preservation_rate"])
    )

    if len(rows) >= 4 and finite_primary:
        primary = assess_matched_attribution(
            baseline_losses=full_losses,
            sham_losses=sham_losses,
            restricted_losses=restricted_losses,
            minimum_effect=float(gates["minimum_primary_effect"]),
            confidence=confidence,
            bootstrap_samples=bootstrap_samples,
            bootstrap_seed=bootstrap_seed,
        )
        sham_equivalence = _bootstrap_mean_assessment(
            [sham - full for full, sham in zip(full_losses, sham_losses)],
            threshold=float(gates["maximum_sham_loss_increase"]),
            rule="upper_lte",
            confidence=confidence,
            bootstrap_samples=bootstrap_samples,
            bootstrap_seed=bootstrap_seed + 1,
        )
        sham_guidance = [
            float(
                row["guidance_correspondence"]["full_to_sham"]["divergence"]
            )
            for row in rows
        ]
        restricted_guidance = [
            float(
                row["guidance_correspondence"]["full_to_restricted"][
                    "divergence"
                ]
            )
            for row in rows
        ]
        guidance_excess = _bootstrap_mean_assessment(
            [
                restricted - sham
                for sham, restricted in zip(
                    sham_guidance,
                    restricted_guidance,
                )
            ],
            threshold=float(gates["minimum_guidance_tv_excess"]),
            rule="lower_gt",
            confidence=confidence,
            bootstrap_samples=bootstrap_samples,
            bootstrap_seed=bootstrap_seed + 2,
        )
    else:
        primary = None
        sham_equivalence = None
        guidance_excess = None

    design_gates = {
        "pair_count_exact": pair_count_exact,
        "equal_access_all_cases": equal_access,
        "restricted_arm_resource_parity_all_cases": resource_parity,
        "finite_primary_endpoints": finite_primary,
        "minimum_full_distinguished_cases": eligible_count_passes,
    }
    outcome_gates = {
        "primary_effect_lower_bound_exceeds_minimum": bool(
            primary and primary.supported
        ),
        "sham_loss_upper_bound_within_equivalence_margin": bool(
            sham_equivalence and sham_equivalence.passes
        ),
        "restricted_collapse_rate_meets_minimum": collapse_rate_passes,
        "sham_preservation_rate_meets_minimum": sham_preservation_passes,
        "guidance_excess_lower_bound_exceeds_minimum": bool(
            guidance_excess and guidance_excess.passes
        ),
    }
    if not all(design_gates.values()):
        status = PairedGateStatus.ABSTAIN
    elif all(outcome_gates.values()):
        status = PairedGateStatus.CANDIDATE
    else:
        status = PairedGateStatus.CONTESTED

    affinity_sham = [
        float(row["representation_distortion"]["full_to_sham"])
        for row in rows
    ]
    affinity_restricted = [
        float(row["representation_distortion"]["full_to_restricted"])
        for row in rows
    ]
    return {
        "gate_status": status.value,
        "design_gates": design_gates,
        "outcome_gates": outcome_gates,
        "all_design_gates_pass": all(design_gates.values()),
        "all_outcome_gates_pass": all(outcome_gates.values()),
        "primary_attribution": asdict(primary) if primary else None,
        "sham_equivalence": (
            asdict(sham_equivalence) if sham_equivalence else None
        ),
        "guidance_excess": asdict(guidance_excess) if guidance_excess else None,
        "task_distinction": {
            "full_distinguished_cases": eligible_count,
            "restricted_collapse_rate": collapse_rate,
            "sham_preservation_rate": sham_preservation_rate,
        },
        "descriptive_outcomes": {
            "mean_full_loss": float(fmean(full_losses)) if full_losses else None,
            "mean_sham_loss": float(fmean(sham_losses)) if sham_losses else None,
            "mean_restricted_loss": (
                float(fmean(restricted_losses)) if restricted_losses else None
            ),
            "mean_full_to_sham_affinity_distortion": (
                float(fmean(affinity_sham)) if affinity_sham else None
            ),
            "mean_full_to_restricted_affinity_distortion": (
                float(fmean(affinity_restricted)) if affinity_restricted else None
            ),
        },
        "bounded_warrant": (
            "INTERNAL_SYNTHETIC_PS3_CANDIDATE_ONLY"
            if status is PairedGateStatus.CANDIDATE
            else "NO_PS3_ATTRIBUTION_WARRANT"
        ),
        "withheld_warrants": [
            "NO_EXTERNAL_REPLICATION_WARRANT",
            "NO_REAL_INCIDENT_VALIDATION_WARRANT",
            "NO_DOMAIN_GENERALIZATION_WARRANT",
            "NO_INTERVENTION_AUTHORITY",
        ],
        "interpretation": (
            "All preregistered design and outcome gates passed; this supports "
            "only an internal synthetic PS-3 candidate under the declared "
            "simulator intervention."
            if status is PairedGateStatus.CANDIDATE
            else (
                "The design contract failed, so the paired attribution result "
                "abstains."
                if status is PairedGateStatus.ABSTAIN
                else "The design executed, but at least one preregistered outcome gate failed; attribution is contested."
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


def run_paired_suite(
    preregistration: Mapping[str, Any],
    preregistration_sha256: str,
) -> dict[str, Any]:
    """Execute the exact locked 64-pair synthetic suite."""

    dataset = preregistration["dataset"]
    config_count = 16
    n_trials = int(dataset["trials_per_configuration"])
    base_seed = int(dataset["base_seed"])
    configs = _select_configs(
        structural_observability_pilot_configs(),
        config_count,
    )
    rows: list[dict[str, Any]] = []
    for config_id, config in enumerate(configs):
        for trial_index in range(n_trials):
            seed_graph = int(base_seed + (config_id * 10000) + (trial_index * 17))
            seed_telemetry = int(seed_graph + 5)
            rows.append(
                run_paired_case(
                    config=config,
                    config_id=config_id,
                    trial_index=trial_index,
                    seed_graph=seed_graph,
                    seed_telemetry=seed_telemetry,
                    preregistration=preregistration,
                )
            )
    analysis = analyze_paired_rows(rows, preregistration)
    return {
        "artifact": "ps3-paired-attribution-execution-v0.1",
        "suite_version": EXPERIMENT_VERSION,
        "preregistration": {
            "artifact": preregistration["artifact"],
            "sha256": preregistration_sha256,
            "locked_date": preregistration["locked_date"],
            "scope": preregistration["registration_scope"],
        },
        "config_count": len(configs),
        "trials_per_config": n_trials,
        "base_seed": base_seed,
        "pair_count": len(rows),
        "arms": preregistration["arms"],
        "analysis": analysis,
        "rows": rows,
        "claim_boundary": (
            "This paired execution can support at most an internal synthetic "
            "PS-3 candidate under the simulator-defined metric intervention. "
            "It cannot establish external, natural-frame, real-incident, "
            "domain-general, or intervention warrant."
        ),
    }


def render_markdown(report: Mapping[str, Any]) -> str:
    analysis = report["analysis"]
    primary = analysis.get("primary_attribution") or {}
    sham = analysis.get("sham_equivalence") or {}
    guidance = analysis.get("guidance_excess") or {}
    distinction = analysis["task_distinction"]
    outcomes = analysis["descriptive_outcomes"]
    lines = [
        "# PS-3 Paired Attribution v4.4.2",
        "",
        "## Outcome",
        "",
        f"- Gate status: `{analysis['gate_status']}`",
        f"- Bounded warrant: `{analysis['bounded_warrant']}`",
        f"- Pairs: `{report['pair_count']}`",
        f"- Preregistration SHA-256: `{report['preregistration']['sha256']}`",
        "",
        "## Preregistered gates",
        "",
    ]
    for name, value in analysis["design_gates"].items():
        lines.append(f"- Design `{name}`: `{value}`")
    for name, value in analysis["outcome_gates"].items():
        lines.append(f"- Outcome `{name}`: `{value}`")
    lines.extend(
        [
            "",
            "## Paired effects",
            "",
            f"- Restricted minus sham normalized-rank loss: mean `{primary.get('mean_restricted_minus_sham')}`, 95% CI `[{primary.get('bootstrap_ci_low')}, {primary.get('bootstrap_ci_high')}]`, minimum `{primary.get('minimum_effect')}`.",
            f"- Sham minus full normalized-rank loss: mean `{sham.get('mean')}`, 95% CI `[{sham.get('bootstrap_ci_low')}, {sham.get('bootstrap_ci_high')}]`, maximum `{sham.get('threshold')}`.",
            f"- Restricted minus sham guidance TV: mean `{guidance.get('mean')}`, 95% CI `[{guidance.get('bootstrap_ci_low')}, {guidance.get('bootstrap_ci_high')}]`, minimum `{guidance.get('threshold')}`.",
            "",
            "## Mechanism checks",
            "",
            f"- Full-distinguished cases: `{distinction['full_distinguished_cases']}`",
            f"- Restricted collapse rate: `{distinction['restricted_collapse_rate']}`",
            f"- Sham preservation rate: `{distinction['sham_preservation_rate']}`",
            f"- Mean full loss: `{outcomes['mean_full_loss']}`",
            f"- Mean sham loss: `{outcomes['mean_sham_loss']}`",
            f"- Mean restricted loss: `{outcomes['mean_restricted_loss']}`",
            f"- Mean full-to-sham affinity distortion: `{outcomes['mean_full_to_sham_affinity_distortion']}`",
            f"- Mean full-to-restricted affinity distortion: `{outcomes['mean_full_to_restricted_affinity_distortion']}`",
            "",
            "## Interpretation",
            "",
            str(analysis["interpretation"]),
            "",
            "## Claim boundary",
            "",
            str(report["claim_boundary"]),
            "",
        ]
    )
    return "\n".join(lines)

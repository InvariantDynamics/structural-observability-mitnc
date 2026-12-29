"""One-time seed-606 execution path for the locked constructed PS-3 design.

Importing this module does not access seed 606. The real measurement path is
loaded only after authorization and all pre-access validators pass.
"""

from __future__ import annotations

from datetime import datetime, timezone
import importlib.metadata
import json
import math
from pathlib import Path
import platform
from statistics import fmean
from typing import Any, Callable, Mapping, Sequence

import numpy as np

from .ps3_constructed_guidance_heldout_contract import (
    CONTRACT_STATUS,
    EXPECTED_LOCK_SHA256,
    EXPECTED_PREREGISTRATION_SHA256,
    validate_contract,
)
from .ps3_constructed_guidance_heldout_readiness import validate_readiness

AUTHORIZATION_PHRASE = "I_AUTHORIZE_PS3_SEED_606_ONCE"
EXPECTED_BASE_SEED = 606
EXPECTED_PAIRED_UNITS = 32
BOOTSTRAP_SAMPLES = 10000
BOOTSTRAP_SEED = 20260822
CONFIDENCE = 0.95
EXPECTED_FRAMES = {
    "full": [0, 1, 2, 3, 4],
    "task_preserving_sham": [0, 1, 2],
    "task_relevant_restricted": [2, 3, 4],
}

MeasurementRunner = Callable[[Mapping[str, Any]], list[dict[str, Any]]]
MeasurementLoader = Callable[[Path], MeasurementRunner]


def sha256_file(path: Path) -> str:
    import hashlib

    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _write_json(path: Path, value: Mapping[str, Any]) -> None:
    path.write_text(
        json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + "\n",
        encoding="utf-8",
    )


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _load_frozen_measurement(repo_root: Path) -> MeasurementRunner:
    """Import the real row path only after authorization and validation."""

    from .ps1_constructed_collapse import _select_configs, run_calibration_case
    from .ps3_constructed_guidance_adapter import (
        build_measurement_compatible_preregistration,
    )
    from .scenarios import structural_observability_pilot_configs

    ps1_path = (
        repo_root / "projects/structural-observability-theory/research-monograph/"
        "ps1-constructed-collapse-calibration-v0.1/preregistration.json"
    )
    ps1_preregistration = json.loads(ps1_path.read_text(encoding="utf-8"))

    def run(preregistration: Mapping[str, Any]) -> list[dict[str, Any]]:
        dataset = preregistration["dataset"]
        base_seed = int(dataset["base_seed"])
        if base_seed != EXPECTED_BASE_SEED:
            raise RuntimeError("held-out measurement runner requires base seed 606")
        adapted = build_measurement_compatible_preregistration(
            preregistration,
            ps1_preregistration,
        )
        pairs_per_config = int(dataset["paired_world_units_per_configuration"])
        configs = _select_configs(structural_observability_pilot_configs(), 8)
        rows: list[dict[str, Any]] = []
        for config_id, config in enumerate(configs):
            for pair_index in range(pairs_per_config):
                seed_graph = base_seed + (config_id * 10000) + (pair_index * 17)
                rows.append(
                    run_calibration_case(
                        config=config,
                        config_id=config_id,
                        pair_index=pair_index,
                        seed_graph=seed_graph,
                        seed_telemetry=seed_graph + 5,
                        preregistration=adapted,
                    )
                )
        return rows

    return run


def _validate_output_boundary(output_dir: Path, repo_root: Path) -> None:
    output_dir = output_dir.resolve()
    repo_root = repo_root.resolve()
    if output_dir == repo_root or output_dir.is_relative_to(repo_root):
        raise ValueError("raw PS-3 seed-606 output must remain outside Git")
    if output_dir.exists():
        raise FileExistsError("one-time PS-3 seed-606 output directory already exists")
    if not output_dir.parent.is_dir():
        raise FileNotFoundError("PS-3 seed-606 output parent directory does not exist")


def percentile_bootstrap_mean(
    values: Sequence[float],
    *,
    samples: int = BOOTSTRAP_SAMPLES,
    seed: int = BOOTSTRAP_SEED,
    confidence: float = CONFIDENCE,
) -> dict[str, Any]:
    """Locked paired-unit percentile interval."""

    array = np.asarray(values, dtype=float)
    if array.ndim != 1 or array.size == 0 or not np.all(np.isfinite(array)):
        return {
            "n_paired_units": int(array.size),
            "mean": None,
            "ci_low": None,
            "ci_high": None,
            "confidence": confidence,
            "bootstrap_samples": samples,
            "bootstrap_seed": seed,
            "quantile_method": "linear",
        }
    rng = np.random.default_rng(seed)
    draws = rng.integers(0, array.size, size=(samples, array.size))
    bootstrap_means = np.mean(array[draws], axis=1)
    alpha = 1.0 - confidence
    low, high = np.quantile(
        bootstrap_means,
        [alpha / 2.0, 1.0 - (alpha / 2.0)],
        method="linear",
    )
    return {
        "n_paired_units": int(array.size),
        "mean": float(np.mean(array)),
        "ci_low": float(low),
        "ci_high": float(high),
        "confidence": confidence,
        "bootstrap_samples": samples,
        "bootstrap_seed": seed,
        "quantile_method": "linear",
    }


def _loss(frame: Mapping[str, Any]) -> float:
    return fmean(
        [
            float(not bool(frame["world_a_correct"])),
            float(not bool(frame["world_b_correct"])),
        ]
    )


def _guidance_divergence(
    restricted: Mapping[str, Any],
    sham: Mapping[str, Any],
) -> float:
    return fmean(
        [
            float(
                restricted["decoder_world_a"]["predicted_label"]
                != sham["decoder_world_a"]["predicted_label"]
            ),
            float(
                restricted["decoder_world_b"]["predicted_label"]
                != sham["decoder_world_b"]["predicted_label"]
            ),
        ]
    )


def analyze_guidance_rows(
    rows: Sequence[Mapping[str, Any]],
    preregistration: Mapping[str, Any],
) -> dict[str, Any]:
    """Apply the unchanged gates while validating the seed-606 row grid."""

    dataset = preregistration["dataset"]
    base_seed = int(dataset["base_seed"])
    if base_seed != EXPECTED_BASE_SEED:
        raise ValueError("seed-606 analysis received a different base seed")
    pairs_per_config = int(dataset["paired_world_units_per_configuration"])
    expected_units = int(dataset["expected_paired_world_units"])
    if expected_units != EXPECTED_PAIRED_UNITS or pairs_per_config != 4:
        raise ValueError("seed-606 analysis sample contract drifted")

    gates = preregistration["decision_gates"]
    paired_records: list[dict[str, Any]] = []
    structural_rows_valid = True
    observed_grid: set[tuple[int, int]] = set()
    for row in rows:
        try:
            config_id = int(row["config_id"])
            pair_index = int(row["pair_index"])
            frames = row["frames"]
            full = frames["full"]
            sham = frames["task_preserving_sham"]
            restricted = frames["task_relevant_restricted"]
            observed_frames = {
                name: list(frames[name]["retained_metric_indices"])
                for name in EXPECTED_FRAMES
            }
            expected_graph_seed = base_seed + (config_id * 10000) + (pair_index * 17)
            structural_rows_valid = structural_rows_valid and bool(
                observed_frames == EXPECTED_FRAMES
                and row["seed_graph"] == expected_graph_seed
                and row["seed_telemetry"] == expected_graph_seed + 5
                and row["construction_valid"]
                and len(sham["retained_metric_indices"])
                == len(restricted["retained_metric_indices"])
            )
            observed_grid.add((config_id, pair_index))
            full_loss = _loss(full)
            sham_loss = _loss(sham)
            restricted_loss = _loss(restricted)
            paired_records.append(
                {
                    "case_id": str(row["case_id"]),
                    "config_id": config_id,
                    "pair_index": pair_index,
                    "seed_graph": int(row["seed_graph"]),
                    "seed_telemetry": int(row["seed_telemetry"]),
                    "base_telemetry_sha256": str(row["base_telemetry_sha256"]),
                    "world_a_sha256": str(row["world_a_sha256"]),
                    "world_b_sha256": str(row["world_b_sha256"]),
                    "full_loss": full_loss,
                    "sham_loss": sham_loss,
                    "restricted_loss": restricted_loss,
                    "primary_effect": restricted_loss - sham_loss,
                    "sham_effect": sham_loss - full_loss,
                    "guidance_divergence": _guidance_divergence(restricted, sham),
                    "full_distinguished": bool(
                        row["task_distinction"]["full_distinguished"]
                    ),
                    "sham_preserved": bool(row["task_distinction"]["sham_preserved"]),
                    "restricted_collapsed": bool(
                        row["task_distinction"]["restricted_collapsed"]
                    ),
                    "identical_missing_masks": bool(row["all_missing_masks_identical"]),
                    "restricted_action_identical": bool(
                        restricted["paired_decoder_output_identical"]
                    ),
                    "restricted_world_a_action": str(
                        restricted["decoder_world_a"]["predicted_label"]
                    ),
                    "restricted_world_b_action": str(
                        restricted["decoder_world_b"]["predicted_label"]
                    ),
                    "sham_world_a_action": str(
                        sham["decoder_world_a"]["predicted_label"]
                    ),
                    "sham_world_b_action": str(
                        sham["decoder_world_b"]["predicted_label"]
                    ),
                }
            )
        except (KeyError, TypeError, ValueError):
            structural_rows_valid = False

    config_count = expected_units // pairs_per_config
    expected_grid = {
        (config_id, pair_index)
        for config_id in range(config_count)
        for pair_index in range(pairs_per_config)
    }
    pair_count = len(paired_records)
    finite = bool(paired_records) and all(
        math.isfinite(record[name])
        for record in paired_records
        for name in (
            "full_loss",
            "sham_loss",
            "restricted_loss",
            "primary_effect",
            "sham_effect",
            "guidance_divergence",
        )
    )

    def rate(name: str) -> float:
        return (
            fmean(float(record[name]) for record in paired_records)
            if paired_records
            else 0.0
        )

    primary = percentile_bootstrap_mean(
        [record["primary_effect"] for record in paired_records]
    )
    sham = percentile_bootstrap_mean(
        [record["sham_effect"] for record in paired_records]
    )
    divergence = percentile_bootstrap_mean(
        [record["guidance_divergence"] for record in paired_records]
    )
    rates = {
        "identical_missing_mask_rate": rate("identical_missing_masks"),
        "ps1_full_distinction_rate": rate("full_distinguished"),
        "ps1_sham_preservation_rate": rate("sham_preserved"),
        "ps1_restricted_collapse_rate": rate("restricted_collapsed"),
        "restricted_action_identity_rate": rate("restricted_action_identical"),
    }
    design_gates = {
        "paired_world_unit_count_exact": pair_count
        == int(gates["required_paired_world_units"]),
        "paired_world_grid_exact": observed_grid == expected_grid,
        "construction_seed_frame_and_resource_contract_valid": structural_rows_valid,
        "finite_endpoints_all_units": finite,
        "identical_missing_mask_rate_meets_minimum": rates[
            "identical_missing_mask_rate"
        ]
        >= float(gates["minimum_identical_missing_mask_rate"]),
        "ps1_full_distinction_rate_meets_minimum": rates["ps1_full_distinction_rate"]
        >= float(gates["minimum_ps1_full_distinction_rate"]),
        "ps1_sham_preservation_rate_meets_minimum": rates["ps1_sham_preservation_rate"]
        >= float(gates["minimum_ps1_sham_preservation_rate"]),
        "ps1_restricted_collapse_rate_meets_minimum": rates[
            "ps1_restricted_collapse_rate"
        ]
        >= float(gates["minimum_ps1_restricted_collapse_rate"]),
        "restricted_action_identity_rate_exact": rates[
            "restricted_action_identity_rate"
        ]
        == 1.0,
    }
    outcome_gates = {
        "sham_loss_upper_bound_within_margin": sham["ci_high"] is not None
        and sham["ci_high"] <= float(gates["maximum_sham_minus_full_loss_upper_bound"]),
        "primary_effect_lower_bound_meets_minimum": primary["ci_low"] is not None
        and primary["ci_low"] >= float(gates["minimum_primary_effect_lower_bound"]),
        "guidance_divergence_lower_bound_meets_minimum": divergence["ci_low"]
        is not None
        and divergence["ci_low"]
        >= float(gates["minimum_guidance_divergence_lower_bound"]),
    }
    all_design = all(design_gates.values())
    all_outcome = all(outcome_gates.values())
    statuses = preregistration["interpretation_plan"]["status_labels"]
    if not all_design:
        status = statuses["abstain"]
    elif all_outcome:
        status = statuses["supported"]
    else:
        status = statuses["contested"]
    return {
        "gate_status": status,
        "all_design_gates_pass": all_design,
        "all_outcome_gates_pass": all_outcome,
        "design_gates": design_gates,
        "outcome_gates": outcome_gates,
        "rates": rates,
        "primary_attribution": primary,
        "sham_equivalence": sham,
        "guidance_divergence": divergence,
        "paired_world_unit_count": pair_count,
        "world_decision_count_per_arm": pair_count * 2,
        "sampling_unit": "paired-world unit",
        "paired_records": paired_records,
        "bounded_warrant": (
            "INTERNAL_SAME_GENERATOR_CONSTRUCTED_PS3_CANDIDATE_ONLY"
            if status == statuses["supported"]
            else "NO_CONSTRUCTED_PS3_CANDIDATE_WARRANT"
        ),
        "withheld_warrants": [
            "NO_EMPIRICAL_NATURAL_FRAME_PS3_WARRANT",
            "NO_STRUCTURAL_OBSERVABILITY_SUPERIORITY_WARRANT",
            "NO_EXTERNAL_REPLICATION_WARRANT",
            "NO_REAL_INCIDENT_VALIDATION_WARRANT",
            "NO_DOMAIN_GENERALIZATION_WARRANT",
            "NO_INTERVENTION_AUTHORITY",
        ],
    }


def _render_markdown(report: Mapping[str, Any]) -> str:
    analysis = report["analysis"]
    primary = analysis["primary_attribution"]
    sham = analysis["sham_equivalence"]
    divergence = analysis["guidance_divergence"]
    return "\n".join(
        [
            "# PS-3 Constructed Guidance Held-Out Result — Seed 606",
            "",
            "## Outcome",
            "",
            f"- Status: `{analysis['gate_status']}`",
            f"- Bounded warrant: `{analysis['bounded_warrant']}`",
            f"- Seed 606 accessed: `{report['access_audit']['seed_606_accessed']}`",
            f"- Execution count: `{report['access_audit']['execution_count']}`",
            f"- Paired-world units: `{analysis['paired_world_unit_count']}`",
            f"- Primary restricted-minus-sham mean: `{primary['mean']}`",
            f"- Primary 95% interval: `[{primary['ci_low']}, {primary['ci_high']}]`",
            f"- Sham-minus-full mean: `{sham['mean']}`",
            f"- Sham 95% interval: `[{sham['ci_low']}, {sham['ci_high']}]`",
            f"- Guidance-divergence mean: `{divergence['mean']}`",
            f"- Guidance-divergence 95% interval: `[{divergence['ci_low']}, {divergence['ci_high']}]`",
            "",
            "## Claim boundary",
            "",
            str(report["claim_boundary"]),
            "",
        ]
    )


def execute_guidance_once(
    *,
    contract_package_dir: Path,
    readiness_package_dir: Path,
    repo_root: Path,
    output_dir: Path,
    authorization: str,
    authorizing_instruction: str,
    measurement_loader: MeasurementLoader | None = None,
) -> Path:
    """Consume seed 606 once after explicit authorization and validation."""

    if authorization != AUTHORIZATION_PHRASE:
        raise PermissionError("exact one-time seed-606 authorization phrase required")
    if not authorizing_instruction.strip():
        raise PermissionError("the user instruction opening this gate must be recorded")

    contract_package_dir = contract_package_dir.resolve()
    readiness_package_dir = readiness_package_dir.resolve()
    repo_root = repo_root.resolve()
    output_dir = output_dir.resolve()
    _validate_output_boundary(output_dir, repo_root)

    contract_validation = validate_contract(contract_package_dir, repo_root)
    if (
        not contract_validation["valid"]
        or contract_validation["status"] != CONTRACT_STATUS
    ):
        raise RuntimeError(
            "pre-access seed-606 contract validation failed: "
            + ",".join(contract_validation["errors"])
        )
    readiness_validation = validate_readiness(readiness_package_dir, repo_root)
    if not readiness_validation["valid"]:
        raise RuntimeError(
            "pre-access seed-606 readiness validation failed: "
            + ",".join(readiness_validation["errors"])
        )

    preregistration_path = contract_package_dir / "preregistration.json"
    lock_path = contract_package_dir / "preregistration.lock.json"
    preregistration_sha256 = sha256_file(preregistration_path)
    lock_sha256 = sha256_file(lock_path)
    if preregistration_sha256 != EXPECTED_PREREGISTRATION_SHA256:
        raise RuntimeError("unexpected seed-606 preregistration hash")
    if lock_sha256 != EXPECTED_LOCK_SHA256:
        raise RuntimeError("unexpected seed-606 lock hash")
    preregistration = json.loads(preregistration_path.read_text(encoding="utf-8"))
    if preregistration["dataset"]["base_seed"] != EXPECTED_BASE_SEED:
        raise RuntimeError("held-out preregistration no longer selects seed 606")

    output_dir.mkdir()
    started_at = _utc_now()
    execution_module_path = (
        repo_root
        / "experiments/src/ps_suite/ps3_constructed_guidance_heldout_execution.py"
    )
    execution_script_path = (
        repo_root / "experiments/scripts/execute_ps3_guidance_seed606_once.py"
    )
    preaccess = {
        "artifact": "ps3-constructed-guidance-seed606-preaccess-validation-v0.1",
        "recorded_at": started_at,
        "authorizing_instruction": authorizing_instruction,
        "authorization_phrase_verified": True,
        "contract_validation": contract_validation,
        "readiness_validation": readiness_validation,
        "preregistration_sha256": preregistration_sha256,
        "preregistration_lock_sha256": lock_sha256,
        "execution_module_sha256": sha256_file(execution_module_path),
        "execution_script_sha256": sha256_file(execution_script_path),
        "analysis_spec": {
            "primary_unit": "paired-world unit",
            "bootstrap_engine": "numpy.random.default_rng with PCG64",
            "bootstrap_samples": BOOTSTRAP_SAMPLES,
            "bootstrap_seed": BOOTSTRAP_SEED,
            "confidence": CONFIDENCE,
            "interval": "percentile interval using numpy.quantile method=linear",
            "gate_inequalities": "lower bounds use >=; sham upper bound uses <=",
            "post_access_exclusions": [],
        },
        "execution_count_before_access": 0,
        "seed_606_accessed_before_execution": False,
    }
    _write_json(output_dir / "preaccess-validation.json", preaccess)
    state_path = output_dir / "execution-state.json"
    state = {
        "artifact": "ps3-constructed-guidance-seed606-execution-state-v0.1",
        "status": "AUTHORIZED_NOT_ACCESSED",
        "started_at": started_at,
        "completed_at": None,
        "base_seed": EXPECTED_BASE_SEED,
        "execution_count": 0,
        "execution_started": False,
        "seed_606_accessed": False,
        "result_complete": False,
        "rerun_authorized": False,
    }
    _write_json(state_path, state)

    loader = measurement_loader or _load_frozen_measurement
    runner = loader(repo_root)
    state.update(
        {
            "status": "RUNNING_AFTER_ACCESS",
            "execution_count": 1,
            "execution_started": True,
            "seed_606_accessed": True,
        }
    )
    _write_json(state_path, state)
    try:
        rows = runner(preregistration)
        analysis = analyze_guidance_rows(rows, preregistration)
    except Exception:
        state.update(
            {
                "status": "FAILED_AFTER_ACCESS_NO_RERUN",
                "completed_at": _utc_now(),
                "result_complete": False,
            }
        )
        _write_json(state_path, state)
        raise

    completed_at = _utc_now()
    report = {
        "artifact": "ps3-constructed-guidance-seed606-execution-v0.1",
        "completed_at": completed_at,
        "preregistration": {
            "artifact": preregistration["artifact"],
            "sha256": preregistration_sha256,
            "lock_sha256": lock_sha256,
        },
        "analysis": analysis,
        "access_audit": {
            "base_seed": EXPECTED_BASE_SEED,
            "seed_606_accessed": True,
            "execution_count": 1,
            "rerun_authorized": False,
            "seed_505_reused": False,
        },
        "source_bindings": {
            "execution_module_sha256": sha256_file(execution_module_path),
            "execution_script_sha256": sha256_file(execution_script_path),
        },
        "environment": {
            "python": platform.python_version(),
            "platform": platform.platform(),
            "numpy": importlib.metadata.version("numpy"),
            "networkx": importlib.metadata.version("networkx"),
            "dependency_lock": "experiments/requirements-v4.4-lock.txt",
        },
        "prior_results_preserved": {
            "prior_negative_ps3": preregistration["evidence_lineage"][
                "prior_negative_ps3"
            ]["immutable_result"],
            "seed505_execution_failure": preregistration["evidence_lineage"][
                "seed505_execution_failure"
            ]["immutable_result"],
        },
        "claim_boundary": (
            "This result can establish at most an internal same-generator "
            "constructed PS-3 candidate: bounded causal attribution of fixed-policy "
            "guidance loss to the declared metric projection within this exact "
            "synthetic generator. Complete telemetry remains a calibration "
            "reference. The result cannot establish natural-frame PS-3 behavior, "
            "Structural Observability superiority, external or real-incident "
            "validity, domain generality, operational value, or intervention "
            "authority. The prior negative result and seed-505 failure remain "
            "immutable."
        ),
    }
    report_path = output_dir / "constructed-guidance-report.json"
    markdown_path = output_dir / "constructed-guidance-report.md"
    _write_json(report_path, report)
    markdown_path.write_text(_render_markdown(report), encoding="utf-8")
    state.update(
        {
            "status": "COMPLETED_CONSUMED_NO_RERUN",
            "completed_at": completed_at,
            "result_complete": True,
            "gate_status": analysis["gate_status"],
            "bounded_warrant": analysis["bounded_warrant"],
            "report_sha256": sha256_file(report_path),
        }
    )
    _write_json(state_path, state)
    return output_dir

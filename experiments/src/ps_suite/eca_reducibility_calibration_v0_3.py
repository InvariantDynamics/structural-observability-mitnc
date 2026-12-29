"""Calibration-only timing lock for the ECA reducibility v0.3 benchmark."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
from collections.abc import Callable, Mapping, Sequence
from pathlib import Path
from time import get_clock_info, perf_counter
from typing import Any

import numpy as np
from ps_suite.eca_reducibility_benchmark import (
    assert_path_outside_repo,
    evolve_eca,
)
from ps_suite.eca_reducibility_lineage_v0_3 import (
    rule90_power_of_two_shortcut,
    validate_analysis_spec,
    validate_generator_validation,
    validate_lineage_package,
)
from ps_suite.eca_reducibility_protocol import (
    canonical_json_sha256,
    load_json_object,
)
from ps_suite.eca_reducibility_protocol_v0_3 import (
    HORIZONS,
    PROTOCOL_ID,
    WIDTH,
    validate_eca_reducibility_protocol_v0_3,
)

CALIBRATION_SCHEMA_VERSION = "so.eca_rule90_calibration_lock.v0.3"
CALIBRATION_VALIDATION_SCHEMA_VERSION = "so.eca_rule90_calibration_lock_validation.v0.3"
PACKAGE_VALIDATION_SCHEMA_VERSION = "so.eca_rule90_calibration_package_validation.v0.3"
MANIFEST_SCHEMA_VERSION = "so.eca_rule90_calibration_manifest.v0.3"
CALIBRATION_CLAIM_CLASSIFICATION = (
    "calibration_only_host_relative_timing_lock_not_held_out_evidence"
)
EXPECTED_PACKAGE_FILES = (
    "analysis_spec.json",
    "calibration_lock.json",
    "generator_validation.json",
    "manifest.json",
    "validation.json",
)
PROHIBITED_RESULT_KEYS = {
    "atlas_entries",
    "held_out_report",
    "primary_results",
    "replication_results",
    "supported_reducibility",
}
PROHIBITED_RAW_KEYS = {
    "initial_states",
    "latent_states",
    "realized_states",
    "future_states",
    "raw_payload",
}
MACHINE_METADATA_FIELDS = (
    "python_version",
    "platform_system",
    "platform_release",
    "machine",
    "processor",
    "numpy_version",
    "perf_counter_resolution_seconds",
)
CALIBRATION_TOP_LEVEL_KEYS = {
    "schema_version",
    "artifact_id",
    "claim_classification",
    "protocol_binding",
    "generator_validation_binding",
    "analysis_spec_binding",
    "calibration_implementation",
    "access_audit",
    "calibration_fixture",
    "machine_metadata",
    "timing_plan_binding",
    "cost_plan_binding",
    "timing_profiles",
    "operation_count_diagnostics",
    "calibration_observation",
    "no_tuning_lock",
    "evidence_boundary",
    "next_stage_gate",
    "scientific_claim_ready",
}
TIMING_PROFILE_KEYS = {
    "horizon",
    "clock",
    "warmup_runs",
    "repeat_count",
    "aggregation",
    "paired_order",
    "scoring_target_materialization",
    "verification_included_in_each_timed_algorithm",
    "warmup_all_exact",
    "samples",
    "gain_summary",
}
TIMING_SAMPLE_KEYS = {
    "repeat_index",
    "order",
    "baseline_seconds",
    "shortcut_seconds",
    "paired_log_gain",
    "baseline_exact",
    "shortcut_exact",
}


def build_calibration_lock(
    protocol: Mapping[str, Any],
    *,
    generator_validation: Mapping[str, Any],
    analysis_spec: Mapping[str, Any],
    clock: Callable[[], float] = perf_counter,
) -> dict[str, Any]:
    """Execute the frozen calibration timing harness and bind its output."""

    protocol_check = validate_eca_reducibility_protocol_v0_3(protocol)
    generator_check = validate_generator_validation(
        generator_validation,
        protocol=protocol,
    )
    analysis_check = validate_analysis_spec(
        analysis_spec,
        protocol=protocol,
        generator_validation=generator_validation,
    )
    prerequisite_errors = [
        *protocol_check["errors"],
        *(f"generator:{error}" for error in generator_check["errors"]),
        *(f"analysis:{error}" for error in analysis_check["errors"]),
    ]
    if prerequisite_errors:
        raise ValueError(
            "invalid calibration prerequisites: " + ",".join(prerequisite_errors)
        )
    if (
        analysis_spec["next_stage_gate"][
            "calibration_lock_generation_eligible_after_validation"
        ]
        is not True
    ):
        raise ValueError("analysis specification does not unlock calibration")

    fixture = _build_calibration_fixture(protocol)
    timing_profiles = [
        _measure_horizon(
            fixture["realized"],
            horizon=horizon,
            timing_policy=protocol["timing_policy"],
            clock=clock,
        )
        for horizon in HORIZONS
    ]
    positive_by_horizon = {
        str(profile["horizon"]): bool(profile["gain_summary"]["interval_positive"])
        for profile in timing_profiles
    }
    longest_positive_run = _longest_adjacent_positive_run(timing_profiles)
    calibration_core = {
        "protocol_binding": {
            "protocol_id": PROTOCOL_ID,
            "protocol_canonical_sha256": protocol_check["protocol_canonical_sha256"],
        },
        "generator_validation_binding": {
            "generator_validation_id": generator_validation["artifact_id"],
            "generator_validation_canonical_sha256": generator_check[
                "artifact_canonical_sha256"
            ],
        },
        "analysis_spec_binding": {
            "analysis_spec_id": analysis_spec["artifact_id"],
            "analysis_spec_canonical_sha256": analysis_check[
                "artifact_canonical_sha256"
            ],
        },
        "calibration_implementation": {
            "module": "ps_suite.eca_reducibility_calibration_v0_3",
            "calibration_source_sha256": _module_sha256(),
            "baseline_algorithm": "full_stepwise_eca_rollout",
            "candidate_algorithm": "rule90_power_of_two_xor_shift_v0",
            "fitted_parameters": False,
        },
        "access_audit": {
            "roles_read_for_prerequisite_validation": ["METRIC_TRAINING"],
            "roles_read_for_measurement": ["CALIBRATION"],
            "primary_evaluation_payload_read": False,
            "replication_payload_read": False,
            "atlas_admission_evaluated": False,
        },
        "calibration_fixture": fixture["record"],
        "machine_metadata": _machine_metadata(),
        "timing_plan_binding": dict(analysis_spec["timing_plan"]),
        "cost_plan_binding": dict(analysis_spec["cost_plan"]),
        "timing_profiles": timing_profiles,
        "operation_count_diagnostics": [
            _operation_count_diagnostic(
                instance_count=fixture["record"]["instance_count"],
                horizon=horizon,
            )
            for horizon in HORIZONS
        ],
        "calibration_observation": {
            "positive_interval_by_horizon": positive_by_horizon,
            "longest_adjacent_positive_horizon_run": longest_positive_run,
            "frozen_gate_minimum_adjacent_horizons": int(
                analysis_spec["decision_rules"][
                    "minimum_adjacent_positive_timing_horizons"
                ]
            ),
            "descriptive_only": True,
            "held_out_gate_evaluated": False,
            "atlas_admission_evaluated": False,
        },
        "no_tuning_lock": {
            "frozen_parameter_changes": [],
            "horizons_changed": False,
            "width_changed": False,
            "fidelity_tolerance_changed": False,
            "control_policy_changed": False,
            "timing_policy_changed": False,
            "decision_rule_changed": False,
            "failure_interpretation_changed": False,
        },
        "evidence_boundary": {
            "calibration_only": True,
            "host_relative_timing_observation": True,
            "population_confidence_interval_claim": False,
            "held_out_fidelity_evidence": False,
            "held_out_timing_evidence": False,
            "neural_geometry_validation_authorized": False,
            "architecture_independent_complexity_claim_authorized": False,
            "general_reducibility_claim_authorized": False,
            "raw_latent_or_realized_states_written": False,
            "raw_repeat_timing_samples_written": True,
            "negative_results_preserved": True,
        },
        "next_stage_gate": {
            "lineage_complete_through_calibration_lock": True,
            "held_out_execution_requires_separate_authorization": True,
            "primary_evaluation_authorized": False,
            "replication_authorized": False,
        },
        "scientific_claim_ready": False,
    }
    return {
        "schema_version": CALIBRATION_SCHEMA_VERSION,
        "artifact_id": (
            "eca_rule90_calibration_lock_"
            + canonical_json_sha256(calibration_core)[:16]
        ),
        "claim_classification": CALIBRATION_CLAIM_CLASSIFICATION,
        **calibration_core,
    }


def validate_calibration_lock(
    artifact: Mapping[str, Any],
    *,
    protocol: Mapping[str, Any],
    generator_validation: Mapping[str, Any],
    analysis_spec: Mapping[str, Any],
) -> dict[str, Any]:
    """Validate bindings, split access, timing arithmetic, and claim limits."""

    errors: list[str] = []
    protocol_check = validate_eca_reducibility_protocol_v0_3(protocol)
    generator_check = validate_generator_validation(
        generator_validation,
        protocol=protocol,
    )
    analysis_check = validate_analysis_spec(
        analysis_spec,
        protocol=protocol,
        generator_validation=generator_validation,
    )
    if not protocol_check["valid"]:
        errors.extend(f"protocol:{error}" for error in protocol_check["errors"])
    if not generator_check["valid"]:
        errors.extend(f"generator:{error}" for error in generator_check["errors"])
    if not analysis_check["valid"]:
        errors.extend(f"analysis:{error}" for error in analysis_check["errors"])

    expected_bindings = {
        "protocol_binding": {
            "protocol_id": PROTOCOL_ID,
            "protocol_canonical_sha256": protocol_check["protocol_canonical_sha256"],
        },
        "generator_validation_binding": {
            "generator_validation_id": generator_validation.get("artifact_id"),
            "generator_validation_canonical_sha256": generator_check[
                "artifact_canonical_sha256"
            ],
        },
        "analysis_spec_binding": {
            "analysis_spec_id": analysis_spec.get("artifact_id"),
            "analysis_spec_canonical_sha256": analysis_check[
                "artifact_canonical_sha256"
            ],
        },
    }
    if artifact.get("schema_version") != CALIBRATION_SCHEMA_VERSION:
        errors.append("calibration_schema_version_mismatch")
    if (
        artifact.get("claim_classification") != CALIBRATION_CLAIM_CLASSIFICATION
        or artifact.get("scientific_claim_ready") is not False
    ):
        errors.append("calibration_claim_boundary_mismatch")
    if set(artifact) != CALIBRATION_TOP_LEVEL_KEYS:
        errors.append("calibration_top_level_fields_mismatch")
    for key, expected in expected_bindings.items():
        if artifact.get(key) != expected:
            errors.append(f"{key}_mismatch")

    implementation = artifact.get("calibration_implementation")
    if not isinstance(implementation, dict) or implementation != {
        "module": "ps_suite.eca_reducibility_calibration_v0_3",
        "calibration_source_sha256": _module_sha256(),
        "baseline_algorithm": "full_stepwise_eca_rollout",
        "candidate_algorithm": "rule90_power_of_two_xor_shift_v0",
        "fitted_parameters": False,
    }:
        errors.append("calibration_implementation_mismatch")

    access = artifact.get("access_audit")
    if access != {
        "roles_read_for_prerequisite_validation": ["METRIC_TRAINING"],
        "roles_read_for_measurement": ["CALIBRATION"],
        "primary_evaluation_payload_read": False,
        "replication_payload_read": False,
        "atlas_admission_evaluated": False,
    }:
        errors.append("calibration_access_boundary_mismatch")

    fixture = artifact.get("calibration_fixture")
    expected_role = _role_spec(protocol, "CALIBRATION")
    expected_fixture = _build_calibration_fixture(protocol)["record"]
    if fixture != expected_fixture or not _valid_fixture_record(
        fixture,
        expected_role=expected_role,
        protocol=protocol,
    ):
        errors.append("calibration_fixture_record_invalid")

    machine_metadata = artifact.get("machine_metadata")
    if (
        not isinstance(machine_metadata, dict)
        or set(machine_metadata) != set(MACHINE_METADATA_FIELDS)
        or not all(
            isinstance(machine_metadata[field], str)
            for field in MACHINE_METADATA_FIELDS[:-1]
        )
        or not _positive_finite(machine_metadata["perf_counter_resolution_seconds"])
    ):
        errors.append("machine_metadata_invalid")

    if artifact.get("timing_plan_binding") != analysis_spec.get("timing_plan"):
        errors.append("timing_plan_binding_mismatch")
    if artifact.get("cost_plan_binding") != analysis_spec.get("cost_plan"):
        errors.append("cost_plan_binding_mismatch")

    timing_profiles = artifact.get("timing_profiles")
    profile_errors = _validate_timing_profiles(
        timing_profiles,
        protocol=protocol,
    )
    errors.extend(profile_errors)
    if isinstance(timing_profiles, list) and not profile_errors:
        expected_observation = {
            "positive_interval_by_horizon": {
                str(profile["horizon"]): bool(
                    profile["gain_summary"]["interval_positive"]
                )
                for profile in timing_profiles
            },
            "longest_adjacent_positive_horizon_run": (
                _longest_adjacent_positive_run(timing_profiles)
            ),
            "frozen_gate_minimum_adjacent_horizons": int(
                analysis_spec["decision_rules"][
                    "minimum_adjacent_positive_timing_horizons"
                ]
            ),
            "descriptive_only": True,
            "held_out_gate_evaluated": False,
            "atlas_admission_evaluated": False,
        }
        if artifact.get("calibration_observation") != expected_observation:
            errors.append("calibration_observation_mismatch")

    instance_count = (
        fixture.get("instance_count") if isinstance(fixture, dict) else None
    )
    expected_diagnostics = (
        [
            _operation_count_diagnostic(
                instance_count=instance_count,
                horizon=horizon,
            )
            for horizon in HORIZONS
        ]
        if isinstance(instance_count, int)
        else None
    )
    if artifact.get("operation_count_diagnostics") != expected_diagnostics:
        errors.append("operation_count_diagnostics_mismatch")

    no_tuning = artifact.get("no_tuning_lock")
    if no_tuning != {
        "frozen_parameter_changes": [],
        "horizons_changed": False,
        "width_changed": False,
        "fidelity_tolerance_changed": False,
        "control_policy_changed": False,
        "timing_policy_changed": False,
        "decision_rule_changed": False,
        "failure_interpretation_changed": False,
    }:
        errors.append("no_tuning_lock_mismatch")

    evidence = artifact.get("evidence_boundary")
    if evidence != {
        "calibration_only": True,
        "host_relative_timing_observation": True,
        "population_confidence_interval_claim": False,
        "held_out_fidelity_evidence": False,
        "held_out_timing_evidence": False,
        "neural_geometry_validation_authorized": False,
        "architecture_independent_complexity_claim_authorized": False,
        "general_reducibility_claim_authorized": False,
        "raw_latent_or_realized_states_written": False,
        "raw_repeat_timing_samples_written": True,
        "negative_results_preserved": True,
    }:
        errors.append("calibration_evidence_boundary_mismatch")
    next_stage = artifact.get("next_stage_gate")
    if next_stage != {
        "lineage_complete_through_calibration_lock": True,
        "held_out_execution_requires_separate_authorization": True,
        "primary_evaluation_authorized": False,
        "replication_authorized": False,
    }:
        errors.append("held_out_execution_must_remain_unauthorized")

    prohibited = PROHIBITED_RESULT_KEYS.intersection(_iter_keys(artifact))
    if prohibited:
        errors.append(
            "calibration_contains_prohibited_held_out_results:"
            + ",".join(sorted(prohibited))
        )
    prohibited_raw = PROHIBITED_RAW_KEYS.intersection(_iter_keys(artifact))
    if prohibited_raw:
        errors.append(
            "calibration_contains_prohibited_raw_state_fields:"
            + ",".join(sorted(prohibited_raw))
        )
    if _contains_held_out_seed(artifact, protocol=protocol):
        errors.append("calibration_contains_primary_or_replication_seed")

    core = {
        key: value
        for key, value in artifact.items()
        if key not in {"schema_version", "artifact_id", "claim_classification"}
    }
    expected_artifact_id = (
        "eca_rule90_calibration_lock_" + canonical_json_sha256(core)[:16]
    )
    if artifact.get("artifact_id") != expected_artifact_id:
        errors.append("calibration_artifact_id_mismatch")
    return {
        "schema_version": CALIBRATION_VALIDATION_SCHEMA_VERSION,
        "claim_classification": ("calibration_lock_validation_not_held_out_evidence"),
        "valid": not errors,
        "errors": errors,
        "calibration_lock_canonical_sha256": canonical_json_sha256(artifact),
        "calibration_payload_read": True,
        "primary_evaluation_authorized": False,
        "replication_authorized": False,
        "scientific_claim_ready": False,
    }


def write_calibration_package(
    *,
    protocol_path: Path,
    lineage_dir: Path,
    output_dir: Path,
    repo_root: Path,
) -> Path:
    """Write a calibration-lock package outside Git from bound lineage."""

    assert_path_outside_repo(lineage_dir, repo_root)
    assert_path_outside_repo(output_dir, repo_root)
    if output_dir.exists() and any(output_dir.iterdir()):
        raise RuntimeError("output directory must be absent or empty")
    protocol = load_json_object(protocol_path)
    lineage_validation = validate_lineage_package(
        lineage_dir,
        protocol=protocol,
    )
    if not lineage_validation["valid"]:
        raise ValueError(
            "invalid input lineage package: " + ",".join(lineage_validation["errors"])
        )
    generator_validation = load_json_object(lineage_dir / "generator_validation.json")
    analysis_spec = load_json_object(lineage_dir / "analysis_spec.json")
    calibration_lock = build_calibration_lock(
        protocol,
        generator_validation=generator_validation,
        analysis_spec=analysis_spec,
    )
    calibration_validation = validate_calibration_lock(
        calibration_lock,
        protocol=protocol,
        generator_validation=generator_validation,
        analysis_spec=analysis_spec,
    )
    if not calibration_validation["valid"]:
        raise RuntimeError(
            "generated calibration lock failed validation: "
            + ",".join(calibration_validation["errors"])
        )

    output_dir.mkdir(parents=True, exist_ok=True)
    _write_json(
        output_dir / "generator_validation.json",
        generator_validation,
    )
    _write_json(output_dir / "analysis_spec.json", analysis_spec)
    _write_json(output_dir / "calibration_lock.json", calibration_lock)
    _write_json(output_dir / "validation.json", calibration_validation)
    manifest = {
        "schema_version": MANIFEST_SCHEMA_VERSION,
        "claim_classification": ("calibration_package_manifest_not_held_out_evidence"),
        "exact_file_set": list(EXPECTED_PACKAGE_FILES),
        "files": [
            {
                "path": name,
                "sha256": _file_sha256(output_dir / name),
            }
            for name in EXPECTED_PACKAGE_FILES
            if name != "manifest.json"
        ],
        "primary_evaluation_authorized": False,
        "replication_authorized": False,
        "scientific_claim_ready": False,
    }
    _write_json(output_dir / "manifest.json", manifest)
    package_validation = validate_calibration_package(
        output_dir,
        protocol=protocol,
    )
    if not package_validation["valid"]:
        raise RuntimeError(
            "generated calibration package failed validation: "
            + ",".join(package_validation["errors"])
        )
    return output_dir


def validate_calibration_package(
    output_dir: Path,
    *,
    protocol: Mapping[str, Any],
) -> dict[str, Any]:
    """Validate the exact calibration package and all canonical bindings."""

    errors: list[str] = []
    observed = tuple(sorted(path.name for path in output_dir.iterdir()))
    if observed != EXPECTED_PACKAGE_FILES:
        errors.append("calibration_package_file_set_must_be_exact")
    try:
        generator_validation = load_json_object(
            output_dir / "generator_validation.json"
        )
        analysis_spec = load_json_object(output_dir / "analysis_spec.json")
        calibration_lock = load_json_object(output_dir / "calibration_lock.json")
        expected_validation = validate_calibration_lock(
            calibration_lock,
            protocol=protocol,
            generator_validation=generator_validation,
            analysis_spec=analysis_spec,
        )
        stored_validation = load_json_object(output_dir / "validation.json")
        if stored_validation != expected_validation:
            errors.append("stored_calibration_validation_mismatch")
        manifest = load_json_object(output_dir / "manifest.json")
        if manifest.get("schema_version") != MANIFEST_SCHEMA_VERSION:
            errors.append("calibration_manifest_schema_mismatch")
        if (
            manifest.get("claim_classification")
            != "calibration_package_manifest_not_held_out_evidence"
            or manifest.get("primary_evaluation_authorized") is not False
            or manifest.get("replication_authorized") is not False
            or manifest.get("scientific_claim_ready") is not False
        ):
            errors.append("calibration_manifest_claim_boundary_mismatch")
        if tuple(manifest.get("exact_file_set", ())) != EXPECTED_PACKAGE_FILES:
            errors.append("calibration_manifest_file_set_mismatch")
        expected_manifest_paths = [
            name for name in EXPECTED_PACKAGE_FILES if name != "manifest.json"
        ]
        manifest_files = manifest.get("files")
        if (
            not isinstance(manifest_files, list)
            or [item.get("path") for item in manifest_files if isinstance(item, dict)]
            != expected_manifest_paths
        ):
            errors.append("calibration_manifest_records_mismatch")
            manifest_files = []
        for item in manifest_files:
            path = output_dir / item["path"]
            if _file_sha256(path) != item.get("sha256"):
                errors.append(f"calibration_manifest_hash_mismatch:{path.name}")
        if not expected_validation["valid"]:
            errors.extend(expected_validation["errors"])
    except (OSError, KeyError, TypeError, ValueError) as exc:
        errors.append(f"calibration_package_load_error:{type(exc).__name__}")
    return {
        "schema_version": PACKAGE_VALIDATION_SCHEMA_VERSION,
        "claim_classification": (
            "calibration_package_validation_not_held_out_evidence"
        ),
        "valid": not errors,
        "errors": errors,
        "calibration_payload_read": True,
        "primary_evaluation_authorized": False,
        "replication_authorized": False,
        "scientific_claim_ready": False,
    }


def timing_gain_summary(
    baseline_samples: Sequence[float],
    shortcut_samples: Sequence[float],
    *,
    interval_quantiles: Sequence[float],
    minimum_log_gain: float,
) -> dict[str, Any]:
    """Compute the frozen paired empirical log-gain interval."""

    if len(baseline_samples) != len(shortcut_samples) or len(baseline_samples) < 3:
        raise ValueError("paired timing samples must have equal length >= 3")
    gains = []
    for baseline, shortcut in zip(
        baseline_samples,
        shortcut_samples,
        strict=True,
    ):
        if (
            not math.isfinite(float(baseline))
            or not math.isfinite(float(shortcut))
            or float(baseline) <= 0
            or float(shortcut) <= 0
        ):
            raise ValueError("paired timing samples must be finite and positive")
        gains.append(math.log(float(baseline) / float(shortcut)))
    if len(interval_quantiles) != 2:
        raise ValueError("interval_quantiles must contain two values")
    lower_quantile, upper_quantile = (
        float(interval_quantiles[0]),
        float(interval_quantiles[1]),
    )
    lower, median, upper = np.quantile(
        np.asarray(gains, dtype=float),
        [lower_quantile, 0.5, upper_quantile],
    )
    return {
        "repeat_count": len(gains),
        "minimum_log_gain": float(minimum_log_gain),
        "lower_quantile": lower_quantile,
        "upper_quantile": upper_quantile,
        "lower_log_gain": float(lower),
        "median_log_gain": float(median),
        "upper_log_gain": float(upper),
        "interval_positive": bool(lower > minimum_log_gain),
    }


def _measure_horizon(
    realized: np.ndarray,
    *,
    horizon: int,
    timing_policy: Mapping[str, Any],
    clock: Callable[[], float],
) -> dict[str, Any]:
    expected = evolve_eca(realized, rule=90, steps=horizon)
    warmup_checks = [
        _measure_pair(
            realized,
            expected=expected,
            horizon=horizon,
            repeat_index=index,
            clock=clock,
        )
        for index in range(int(timing_policy["warmup_runs"]))
    ]
    samples = [
        _measure_pair(
            realized,
            expected=expected,
            horizon=horizon,
            repeat_index=index,
            clock=clock,
        )
        for index in range(int(timing_policy["repeat_count"]))
    ]
    baseline_samples = [sample["baseline_seconds"] for sample in samples]
    shortcut_samples = [sample["shortcut_seconds"] for sample in samples]
    gain_summary = timing_gain_summary(
        baseline_samples,
        shortcut_samples,
        interval_quantiles=timing_policy["interval_quantiles"],
        minimum_log_gain=float(timing_policy["minimum_log_gain"]),
    )
    return {
        "horizon": horizon,
        "clock": timing_policy["clock"],
        "warmup_runs": timing_policy["warmup_runs"],
        "repeat_count": timing_policy["repeat_count"],
        "aggregation": timing_policy["aggregation"],
        "paired_order": timing_policy["paired_baseline_and_shortcut_order"],
        "scoring_target_materialization": (
            "once_before_warmup_outside_timed_algorithms"
        ),
        "verification_included_in_each_timed_algorithm": True,
        "warmup_all_exact": all(
            sample["baseline_exact"] and sample["shortcut_exact"]
            for sample in warmup_checks
        ),
        "samples": samples,
        "gain_summary": gain_summary,
    }


def _measure_pair(
    realized: np.ndarray,
    *,
    expected: np.ndarray,
    horizon: int,
    repeat_index: int,
    clock: Callable[[], float],
) -> dict[str, Any]:
    def measure_baseline() -> tuple[float, bool]:
        started = clock()
        predicted = evolve_eca(realized, rule=90, steps=horizon)
        exact = bool(np.array_equal(predicted, expected))
        return max(clock() - started, 1e-12), exact

    def measure_shortcut() -> tuple[float, bool]:
        started = clock()
        predicted = rule90_power_of_two_shortcut(
            realized,
            horizon=horizon,
        )
        exact = bool(np.array_equal(predicted, expected))
        return max(clock() - started, 1e-12), exact

    if repeat_index % 2 == 0:
        order = "baseline_then_shortcut"
        baseline_seconds, baseline_exact = measure_baseline()
        shortcut_seconds, shortcut_exact = measure_shortcut()
    else:
        order = "shortcut_then_baseline"
        shortcut_seconds, shortcut_exact = measure_shortcut()
        baseline_seconds, baseline_exact = measure_baseline()
    return {
        "repeat_index": repeat_index,
        "order": order,
        "baseline_seconds": baseline_seconds,
        "shortcut_seconds": shortcut_seconds,
        "paired_log_gain": math.log(baseline_seconds / shortcut_seconds),
        "baseline_exact": baseline_exact,
        "shortcut_exact": shortcut_exact,
    }


def _validate_timing_profiles(
    profiles: object,
    *,
    protocol: Mapping[str, Any],
) -> list[str]:
    if not isinstance(profiles, list) or len(profiles) != len(HORIZONS):
        return ["timing_profiles_must_cover_frozen_horizons"]
    errors: list[str] = []
    if not all(isinstance(profile, dict) for profile in profiles):
        return ["timing_profile_must_be_object"]
    if [profile.get("horizon") for profile in profiles] != list(HORIZONS):
        errors.append("timing_profile_horizon_order_mismatch")
    timing_policy = protocol["timing_policy"]
    for profile in profiles:
        horizon = profile.get("horizon")
        samples = profile.get("samples")
        if (
            set(profile) != TIMING_PROFILE_KEYS
            or profile.get("clock") != timing_policy["clock"]
            or profile.get("warmup_runs") != timing_policy["warmup_runs"]
            or profile.get("repeat_count") != timing_policy["repeat_count"]
            or profile.get("aggregation") != timing_policy["aggregation"]
            or profile.get("paired_order")
            != timing_policy["paired_baseline_and_shortcut_order"]
            or profile.get("warmup_all_exact") is not True
            or profile.get("verification_included_in_each_timed_algorithm") is not True
            or profile.get("scoring_target_materialization")
            != "once_before_warmup_outside_timed_algorithms"
        ):
            errors.append(f"timing_profile_policy_mismatch:{horizon}")
        if not isinstance(samples, list) or len(samples) != int(
            timing_policy["repeat_count"]
        ):
            errors.append(f"timing_sample_count_mismatch:{horizon}")
            continue
        for index, sample in enumerate(samples):
            expected_order = (
                "baseline_then_shortcut" if index % 2 == 0 else "shortcut_then_baseline"
            )
            if (
                not isinstance(sample, dict)
                or set(sample) != TIMING_SAMPLE_KEYS
                or sample.get("repeat_index") != index
                or sample.get("order") != expected_order
                or sample.get("baseline_exact") is not True
                or sample.get("shortcut_exact") is not True
            ):
                errors.append(f"timing_sample_semantics_mismatch:{horizon}")
                break
            baseline = sample.get("baseline_seconds")
            shortcut = sample.get("shortcut_seconds")
            gain = sample.get("paired_log_gain")
            if (
                not _positive_finite(baseline)
                or not _positive_finite(shortcut)
                or not isinstance(gain, (int, float))
                or not math.isclose(
                    float(gain),
                    math.log(float(baseline) / float(shortcut)),
                    rel_tol=1e-12,
                    abs_tol=1e-12,
                )
            ):
                errors.append(f"timing_sample_arithmetic_mismatch:{horizon}")
                break
        if any(error.endswith(f":{horizon}") for error in errors):
            continue
        expected_summary = timing_gain_summary(
            [sample["baseline_seconds"] for sample in samples],
            [sample["shortcut_seconds"] for sample in samples],
            interval_quantiles=timing_policy["interval_quantiles"],
            minimum_log_gain=float(timing_policy["minimum_log_gain"]),
        )
        if profile.get("gain_summary") != expected_summary:
            errors.append(f"timing_gain_summary_mismatch:{horizon}")
    return errors


def _build_calibration_fixture(
    protocol: Mapping[str, Any],
) -> dict[str, Any]:
    role_spec = _role_spec(protocol, "CALIBRATION")
    seeds = role_spec["seeds"]
    count_per_seed = int(protocol["systems"]["instances_per_seed"])
    latent_parts = []
    realized_parts = []
    for index, latent_seed in enumerate(seeds["latent_generation"]):
        latent = np.random.default_rng(int(latent_seed)).integers(
            0,
            2,
            size=(count_per_seed, WIDTH),
            dtype=np.uint8,
        )
        realized = _realize_state(
            latent,
            noise_seed=int(seeds["observation_noise"][index]),
            missingness_seed=int(seeds["missingness"][index]),
            policy=protocol["initial_state_realization_policy"],
        )
        latent_parts.append(latent)
        realized_parts.append(realized)
    latent_all = np.concatenate(latent_parts, axis=0)
    realized_all = np.concatenate(realized_parts, axis=0)
    record = {
        "split_role": "CALIBRATION",
        "latent_instance_id_prefix": role_spec["latent_instance_id_prefix"],
        "seeds": {
            namespace: [int(seed) for seed in values]
            for namespace, values in seeds.items()
        },
        "instance_count": int(realized_all.shape[0]),
        "width": int(realized_all.shape[1]),
        "latent_state_digest": _array_digest(latent_all),
        "realized_system_initial_state_digest": _array_digest(realized_all),
        "binary": bool(np.isin(realized_all, (0, 1)).all()),
        "raw_states_written": False,
    }
    return {
        "record": record,
        "realized": realized_all,
    }


def _valid_fixture_record(
    fixture: object,
    *,
    expected_role: Mapping[str, Any],
    protocol: Mapping[str, Any],
) -> bool:
    if not isinstance(fixture, dict):
        return False
    expected_seeds = {
        namespace: [int(seed) for seed in values]
        for namespace, values in expected_role["seeds"].items()
    }
    expected_count = int(protocol["systems"]["instances_per_seed"]) * len(
        expected_role["seeds"]["latent_generation"]
    )
    return (
        fixture.get("split_role") == "CALIBRATION"
        and fixture.get("latent_instance_id_prefix")
        == expected_role["latent_instance_id_prefix"]
        and fixture.get("seeds") == expected_seeds
        and fixture.get("instance_count") == expected_count
        and fixture.get("width") == WIDTH
        and _is_sha256(fixture.get("latent_state_digest"))
        and _is_sha256(fixture.get("realized_system_initial_state_digest"))
        and fixture.get("binary") is True
        and fixture.get("raw_states_written") is False
    )


def _realize_state(
    latent: np.ndarray,
    *,
    noise_seed: int,
    missingness_seed: int,
    policy: Mapping[str, Any],
) -> np.ndarray:
    realized = np.asarray(latent, dtype=np.uint8).copy()
    flips = np.random.default_rng(noise_seed).random(realized.shape) < float(
        policy["observation_noise_probability"]
    )
    realized = np.bitwise_xor(realized, flips.astype(np.uint8))
    missing = np.random.default_rng(missingness_seed).random(realized.shape) < float(
        policy["missingness_probability"]
    )
    realized[missing] = int(policy["missing_value_fill"])
    return realized


def _operation_count_diagnostic(
    *,
    instance_count: int,
    horizon: int,
) -> dict[str, Any]:
    return {
        "horizon": horizon,
        "instance_count": instance_count,
        "baseline_cell_updates": WIDTH * horizon * instance_count,
        "shortcut_shifted_cells": 2 * WIDTH * instance_count,
        "shortcut_xor_cells": WIDTH * instance_count,
        "cross_operation_scalarization": "forbidden",
        "atlas_eligible": False,
    }


def _longest_adjacent_positive_run(
    profiles: Sequence[Mapping[str, Any]],
) -> int:
    longest = 0
    current = 0
    for profile in profiles:
        if profile["gain_summary"]["interval_positive"]:
            current += 1
            longest = max(longest, current)
        else:
            current = 0
    return longest


def _machine_metadata() -> dict[str, Any]:
    clock = get_clock_info("perf_counter")
    return {
        "python_version": platform.python_version(),
        "platform_system": platform.system(),
        "platform_release": platform.release(),
        "machine": platform.machine(),
        "processor": platform.processor(),
        "numpy_version": np.__version__,
        "perf_counter_resolution_seconds": clock.resolution,
    }


def _contains_held_out_seed(
    artifact: Mapping[str, Any],
    *,
    protocol: Mapping[str, Any],
) -> bool:
    held_out_seeds = {
        int(seed)
        for role in protocol["split_policy"]["roles"]
        if role["role"] in {"PRIMARY_EVALUATION", "REPLICATION"}
        for values in role["seeds"].values()
        for seed in values
    }
    return bool(held_out_seeds.intersection(_iter_int_values(artifact)))


def _role_spec(
    protocol: Mapping[str, Any],
    role: str,
) -> Mapping[str, Any]:
    for role_spec in protocol["split_policy"]["roles"]:
        if role_spec["role"] == role:
            return role_spec
    raise ValueError(f"missing split role: {role}")


def _array_digest(array: np.ndarray) -> str:
    contiguous = np.ascontiguousarray(array)
    digest = hashlib.sha256()
    digest.update(str(contiguous.shape).encode("utf-8"))
    digest.update(str(contiguous.dtype).encode("utf-8"))
    digest.update(contiguous.tobytes())
    return digest.hexdigest()


def _module_sha256() -> str:
    return hashlib.sha256(Path(__file__).read_bytes()).hexdigest()


def _iter_keys(value: object) -> set[str]:
    keys: set[str] = set()
    if isinstance(value, dict):
        for key, child in value.items():
            keys.add(str(key))
            keys.update(_iter_keys(child))
    elif isinstance(value, list):
        for child in value:
            keys.update(_iter_keys(child))
    return keys


def _iter_int_values(value: object) -> set[int]:
    values: set[int] = set()
    if isinstance(value, bool):
        return values
    if isinstance(value, int):
        values.add(value)
    elif isinstance(value, dict):
        for child in value.values():
            values.update(_iter_int_values(child))
    elif isinstance(value, list):
        for child in value:
            values.update(_iter_int_values(child))
    return values


def _positive_finite(value: object) -> bool:
    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(float(value))
        and float(value) > 0
    )


def _is_sha256(value: object) -> bool:
    return (
        isinstance(value, str)
        and len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
    )


def _write_json(path: Path, payload: Mapping[str, Any]) -> None:
    path.write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def _file_sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--protocol", type=Path, required=True)
    parser.add_argument("--lineage-dir", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--repo-root", type=Path, required=True)
    args = parser.parse_args(argv)
    output = write_calibration_package(
        protocol_path=args.protocol,
        lineage_dir=args.lineage_dir,
        output_dir=args.output_dir,
        repo_root=args.repo_root,
    )
    validation = load_json_object(output / "validation.json")
    lock = load_json_object(output / "calibration_lock.json")
    print(
        json.dumps(
            {
                "output_dir": str(output),
                "valid": validation["valid"],
                "calibration_lock_id": lock["artifact_id"],
                "calibration_payload_read": True,
                "primary_evaluation_authorized": False,
                "replication_authorized": False,
                "scientific_claim_ready": False,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()

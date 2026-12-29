"""Training-only lineage artifacts for the ECA reducibility v0.3 benchmark."""

from __future__ import annotations

import argparse
import hashlib
import json
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any

import numpy as np
from ps_suite.eca_reducibility_benchmark import (
    assert_path_outside_repo,
    evolve_eca,
)
from ps_suite.eca_reducibility_protocol import (
    canonical_json_sha256,
    load_json_object,
)
from ps_suite.eca_reducibility_protocol_v0_3 import (
    HORIZONS,
    PROTOCOL_ID,
    REQUIRED_CONTROLS,
    WIDTH,
    validate_eca_reducibility_protocol_v0_3,
)

GENERATOR_SCHEMA_VERSION = "so.eca_rule90_generator_validation.v0.3"
ANALYSIS_SCHEMA_VERSION = "so.eca_rule90_analysis_spec.v0.3"
VALIDATION_SCHEMA_VERSION = "so.eca_rule90_lineage_validation.v0.3"
MANIFEST_SCHEMA_VERSION = "so.eca_rule90_lineage_manifest.v0.3"
PACKAGE_VALIDATION_SCHEMA_VERSION = "so.eca_rule90_lineage_package_validation.v0.3"
GENERATOR_CLAIM_CLASSIFICATION = (
    "training_only_generator_software_validation_not_measurement_evidence"
)
ANALYSIS_CLAIM_CLASSIFICATION = "frozen_analysis_contract_not_measurement_evidence"
EXPECTED_PACKAGE_FILES = (
    "analysis_spec.json",
    "generator_validation.json",
    "manifest.json",
    "validation.json",
)
PROHIBITED_RAW_KEYS = {
    "initial_states",
    "latent_states",
    "realized_states",
    "future_states",
    "raw_payload",
}


def rule90_power_of_two_shortcut(
    realized_states: np.ndarray,
    *,
    horizon: int,
) -> np.ndarray:
    """Apply the frozen two-shift XOR identity for Rule 90."""

    states = np.asarray(realized_states, dtype=np.uint8)
    if states.ndim != 2 or states.shape[1] != WIDTH:
        raise ValueError(f"realized_states must have shape n x {WIDTH}")
    if horizon not in HORIZONS:
        raise ValueError("horizon must be one of the frozen v0.3 horizons")
    if not np.isin(states, (0, 1)).all():
        raise ValueError("realized_states must be binary")
    return np.bitwise_xor(
        np.roll(states, horizon, axis=1),
        np.roll(states, -horizon, axis=1),
    )


def build_generator_validation(
    protocol: Mapping[str, Any],
) -> dict[str, Any]:
    """Build the deterministic training-only generator validation artifact."""

    protocol_validation = validate_eca_reducibility_protocol_v0_3(protocol)
    if not protocol_validation["valid"]:
        raise ValueError(
            "invalid ECA reducibility v0.3 protocol: "
            + ",".join(protocol_validation["errors"])
        )
    protocol_sha256 = protocol_validation["protocol_canonical_sha256"]
    training_role = _role_spec(protocol, "METRIC_TRAINING")
    records_with_arrays = [
        _build_training_record(
            protocol=protocol,
            role_spec=training_role,
            seed_index=seed_index,
        )
        for seed_index in range(2)
    ]

    reproducibility_record = _build_training_record(
        protocol=protocol,
        role_spec=training_role,
        seed_index=0,
    )
    semantic_records = [item["record"] for item in records_with_arrays]
    horizon_checks = []
    for horizon in HORIZONS:
        baseline_parts = [
            evolve_eca(item["realized"], rule=90, steps=horizon)
            for item in records_with_arrays
        ]
        shortcut_parts = [
            rule90_power_of_two_shortcut(
                item["realized"],
                horizon=horizon,
            )
            for item in records_with_arrays
        ]
        baseline = np.concatenate(baseline_parts, axis=0)
        shortcut = np.concatenate(shortcut_parts, axis=0)
        horizon_checks.append(
            {
                "horizon": horizon,
                "checked_instance_count": int(baseline.shape[0]),
                "all_training_instances_exact": bool(
                    np.array_equal(baseline, shortcut)
                ),
                "baseline_future_state_digest": _array_digest(baseline),
                "shortcut_future_state_digest": _array_digest(shortcut),
            }
        )

    first = records_with_arrays[0]
    second = records_with_arrays[1]
    nuisance_counterfactual = _realize_state(
        latent=first["latent"],
        noise_seed=int(training_role["seeds"]["observation_noise"][1]),
        missingness_seed=int(training_role["seeds"]["missingness"][1]),
        policy=protocol["initial_state_realization_policy"],
    )
    alternate_controls = _control_digests(
        first["realized"],
        control_seed=int(training_role["seeds"]["control_transform"][1]),
        horizon=HORIZONS[0],
    )
    source_sha256 = _module_sha256()
    identity_payload = {
        "protocol_id": PROTOCOL_ID,
        "protocol_canonical_sha256": protocol_sha256,
        "generator_source_sha256": source_sha256,
        "split_role": "METRIC_TRAINING",
    }
    return {
        "schema_version": GENERATOR_SCHEMA_VERSION,
        "artifact_id": (
            "eca_rule90_generator_validation_"
            + canonical_json_sha256(identity_payload)[:16]
        ),
        "claim_classification": GENERATOR_CLAIM_CLASSIFICATION,
        "scientific_claim_ready": False,
        "protocol_binding": {
            "protocol_id": PROTOCOL_ID,
            "protocol_canonical_sha256": protocol_sha256,
        },
        "generator_implementation": {
            "module": "ps_suite.eca_reducibility_lineage_v0_3",
            "generator_source_sha256": source_sha256,
            "numpy_version": np.__version__,
            "candidate_rule": 90,
            "width": WIDTH,
            "horizons": list(HORIZONS),
        },
        "access_audit": {
            "roles_read": ["METRIC_TRAINING"],
            "calibration_payload_read": False,
            "primary_evaluation_payload_read": False,
            "replication_payload_read": False,
            "timing_executed": False,
            "atlas_admission_evaluated": False,
        },
        "semantic_records": semantic_records,
        "semantic_validation": {
            "same_seed_regeneration_byte_identical": (
                first["record"] == reproducibility_record["record"]
                and np.array_equal(
                    first["latent"],
                    reproducibility_record["latent"],
                )
                and np.array_equal(
                    first["realized"],
                    reproducibility_record["realized"],
                )
            ),
            "changed_latent_seed_changes_latent_payload": (
                first["record"]["latent_state_digest"]
                != second["record"]["latent_state_digest"]
            ),
            "changed_nuisance_seeds_change_realized_payload": (
                first["record"]["realized_system_initial_state_digest"]
                != _array_digest(nuisance_counterfactual)
            ),
            "changed_control_seed_changes_control_payload": (
                first["record"]["control_transform_digests"] != alternate_controls
            ),
            "all_records_binary": all(
                bool(np.isin(item["realized"], (0, 1)).all())
                for item in records_with_arrays
            ),
            "all_records_shape": [
                len(records_with_arrays)
                * int(protocol["systems"]["instances_per_seed"]),
                WIDTH,
            ],
        },
        "algebraic_identity_checks": horizon_checks,
        "control_constructor_checks": {
            "control_ids": list(REQUIRED_CONTROLS[:3]),
            "same_realized_state_source": True,
            "all_control_digests_distinct_from_candidate": all(
                all(
                    digest != item["record"]["realized_system_initial_state_digest"]
                    for digest in item["record"]["control_transform_digests"].values()
                )
                for item in records_with_arrays
            ),
            "control_outcomes_scored": False,
        },
        "evidence_boundary": {
            "training_only": True,
            "software_validation_only": True,
            "raw_latent_or_realized_states_written": False,
            "timing_evidence": False,
            "held_out_evidence": False,
            "neural_geometry_validation_authorized": False,
            "general_reducibility_claim_authorized": False,
        },
    }


def validate_generator_validation(
    artifact: Mapping[str, Any],
    *,
    protocol: Mapping[str, Any],
) -> dict[str, Any]:
    """Validate the generator artifact by deterministic reconstruction."""

    errors: list[str] = []
    try:
        expected = build_generator_validation(protocol)
    except (KeyError, TypeError, ValueError) as exc:
        errors.append(f"bound_protocol_or_generator_invalid:{type(exc).__name__}")
        expected = {}
    if artifact != expected:
        errors.append("generator_validation_does_not_match_frozen_reconstruction")
    prohibited = PROHIBITED_RAW_KEYS.intersection(_iter_keys(artifact))
    if prohibited:
        errors.append("raw_state_payload_key_present:" + ",".join(sorted(prohibited)))
    access = artifact.get("access_audit")
    if (
        not isinstance(access, dict)
        or access.get("roles_read") != ["METRIC_TRAINING"]
        or access.get("calibration_payload_read") is not False
        or access.get("primary_evaluation_payload_read") is not False
        or access.get("replication_payload_read") is not False
    ):
        errors.append("generator_access_boundary_must_be_training_only")
    semantic_validation = artifact.get("semantic_validation")
    systems = protocol.get("systems")
    instances_per_seed = (
        systems.get("instances_per_seed") if isinstance(systems, dict) else None
    )
    required_semantic_checks = (
        "same_seed_regeneration_byte_identical",
        "changed_latent_seed_changes_latent_payload",
        "changed_nuisance_seeds_change_realized_payload",
        "changed_control_seed_changes_control_payload",
        "all_records_binary",
    )
    if (
        not isinstance(semantic_validation, dict)
        or any(
            semantic_validation.get(check) is not True
            for check in required_semantic_checks
        )
        or semantic_validation.get("all_records_shape")
        != [
            2 * int(instances_per_seed) if isinstance(instances_per_seed, int) else -1,
            WIDTH,
        ]
    ):
        errors.append("generator_semantic_validation_must_pass")
    identity_checks = artifact.get("algebraic_identity_checks")
    if (
        not isinstance(identity_checks, list)
        or len(identity_checks) != len(HORIZONS)
        or any(
            not isinstance(check, dict)
            or check.get("all_training_instances_exact") is not True
            or check.get("baseline_future_state_digest")
            != check.get("shortcut_future_state_digest")
            for check in identity_checks
        )
    ):
        errors.append("rule90_training_identity_must_pass")
    control_checks = artifact.get("control_constructor_checks")
    if (
        not isinstance(control_checks, dict)
        or control_checks.get("same_realized_state_source") is not True
        or control_checks.get("all_control_digests_distinct_from_candidate") is not True
        or control_checks.get("control_outcomes_scored") is not False
    ):
        errors.append("control_constructor_checks_must_pass")
    return {
        "schema_version": "so.eca_rule90_generator_validation_check.v0.3",
        "claim_classification": "generator_validation_not_measurement_evidence",
        "valid": not errors,
        "errors": errors,
        "artifact_canonical_sha256": canonical_json_sha256(artifact),
        "scientific_claim_ready": False,
        "calibration_payload_read": False,
        "held_out_execution_authorized": False,
    }


def build_analysis_spec(
    protocol: Mapping[str, Any],
    *,
    generator_validation: Mapping[str, Any],
) -> dict[str, Any]:
    """Freeze the analysis specification before any calibration read."""

    generator_check = validate_generator_validation(
        generator_validation,
        protocol=protocol,
    )
    if not generator_check["valid"]:
        raise ValueError(
            "invalid generator validation artifact: "
            + ",".join(generator_check["errors"])
        )
    protocol_validation = validate_eca_reducibility_protocol_v0_3(protocol)
    protocol_sha256 = protocol_validation["protocol_canonical_sha256"]
    generator_sha256 = generator_check["artifact_canonical_sha256"]
    core = {
        "protocol_binding": {
            "protocol_id": PROTOCOL_ID,
            "protocol_canonical_sha256": protocol_sha256,
        },
        "generator_validation_binding": {
            "generator_validation_id": generator_validation["artifact_id"],
            "generator_validation_canonical_sha256": generator_sha256,
        },
        "measured_object": {
            "input_representation": "exact_realized_system_initial_state",
            "target": "exact_binary_future_state",
            "candidate_rule": 90,
            "guardrail_rules": [30, 110],
            "width": WIDTH,
            "boundary_condition": "periodic",
            "horizons": list(HORIZONS),
            "fidelity_metric": "cell_error_rate",
            "fidelity_tolerance": 0.0,
        },
        "algorithms": {
            "baseline": "full_stepwise_eca_rollout",
            "candidate": "rule90_power_of_two_xor_shift_v0",
            "fitted_parameters": False,
            "algorithm_discovery_claim": False,
        },
        "split_use": {
            "METRIC_TRAINING": ("generator_and_algorithm_software_validation_only"),
            "CALIBRATION": ("frozen_timing_harness_execution_and_no_tuning_lock_only"),
            "PRIMARY_EVALUATION": "single_held_out_execution_after_lock",
            "REPLICATION": "independent_held_out_execution_after_same_lock",
        },
        "decision_rules": {
            "fidelity_decision_rule": (
                "candidate_cell_error_equals_zero_at_every_declared_horizon"
            ),
            "timing_decision_rule": (
                "paired_repeat_log_gain_lower_quantile_strictly_greater_than_zero"
            ),
            "paired_repeat_aggregation": "median",
            "interval_method": "paired_repeat_empirical_quantile",
            "interval_quantiles": [0.025, 0.975],
            "minimum_adjacent_positive_timing_horizons": 3,
            "tie_break": "fail_closed",
            "failure_rule": (
                "preserve_failure_and_stop_without_posthoc_protocol_widening"
            ),
            "independent_fidelity_unit": "latent_fixture_instance",
            "timing_repeat_unit": "paired_process_repeat",
        },
        "controls": {
            "required_controls": list(REQUIRED_CONTROLS),
            "destructive_and_no_geometry_expected_decision": "REJECT",
            "guardrail_supported_entries_allowed": 0,
            "out_of_library_decision": "ABSTAIN",
            "expected_decision_usage": "posthoc_gate_comparison_only",
        },
        "timing_plan": {
            **dict(protocol["timing_policy"]),
            "baseline_and_shortcut_verification_included": True,
            "raw_repeat_samples_required": True,
            "population_confidence_interval_claim": False,
        },
        "cost_plan": dict(protocol["cost_policy"]),
        "interpretation_plan": {
            "pass_claim": protocol["admission_gate"]["claim_if_passed"],
            "negative_result_interpretation": (
                "no_qualifying_shortcut_observed_under_the_frozen_host_relative_trial"
            ),
            "absolute_irreducibility_claim_authorized": False,
            "neural_geometry_validation_authorized": False,
            "architecture_independent_complexity_claim_authorized": False,
        },
        "access_audit": {
            "generator_validation_read": True,
            "calibration_payload_read": False,
            "primary_evaluation_payload_read": False,
            "replication_payload_read": False,
            "timing_executed": False,
        },
        "next_stage_gate": {
            "calibration_lock_generation_eligible_after_validation": True,
            "primary_evaluation_authorized": False,
            "replication_authorized": False,
            "held_out_execution_requires_valid_calibration_lock": True,
        },
    }
    return {
        "schema_version": ANALYSIS_SCHEMA_VERSION,
        "artifact_id": ("eca_rule90_analysis_spec_" + canonical_json_sha256(core)[:16]),
        "claim_classification": ANALYSIS_CLAIM_CLASSIFICATION,
        "scientific_claim_ready": False,
        **core,
    }


def validate_analysis_spec(
    artifact: Mapping[str, Any],
    *,
    protocol: Mapping[str, Any],
    generator_validation: Mapping[str, Any],
) -> dict[str, Any]:
    """Validate the pre-calibration analysis specification."""

    errors: list[str] = []
    try:
        expected = build_analysis_spec(
            protocol,
            generator_validation=generator_validation,
        )
    except (KeyError, TypeError, ValueError) as exc:
        errors.append(f"bound_lineage_invalid:{type(exc).__name__}")
        expected = {}
    if artifact != expected:
        errors.append("analysis_spec_does_not_match_frozen_reconstruction")
    prohibited = {
        "calibration_results",
        "primary_results",
        "replication_results",
        "shortcut_gain_log",
        "atlas_entries",
    }.intersection(_iter_keys(artifact))
    if prohibited:
        errors.append("analysis_spec_contains_prohibited_results")
    access = artifact.get("access_audit")
    if (
        not isinstance(access, dict)
        or access.get("calibration_payload_read") is not False
        or access.get("primary_evaluation_payload_read") is not False
        or access.get("replication_payload_read") is not False
        or access.get("timing_executed") is not False
    ):
        errors.append("analysis_spec_must_precede_calibration_access")
    return {
        "schema_version": "so.eca_rule90_analysis_spec_check.v0.3",
        "claim_classification": "analysis_spec_validation_not_measurement_evidence",
        "valid": not errors,
        "errors": errors,
        "artifact_canonical_sha256": canonical_json_sha256(artifact),
        "scientific_claim_ready": False,
        "calibration_payload_read": False,
        "held_out_execution_authorized": False,
    }


def build_lineage_validation(
    protocol: Mapping[str, Any],
    *,
    generator_validation: Mapping[str, Any],
    analysis_spec: Mapping[str, Any],
) -> dict[str, Any]:
    generator_check = validate_generator_validation(
        generator_validation,
        protocol=protocol,
    )
    analysis_check = validate_analysis_spec(
        analysis_spec,
        protocol=protocol,
        generator_validation=generator_validation,
    )
    errors = [
        *(f"generator:{error}" for error in generator_check["errors"]),
        *(f"analysis:{error}" for error in analysis_check["errors"]),
    ]
    return {
        "schema_version": VALIDATION_SCHEMA_VERSION,
        "claim_classification": "lineage_validation_not_measurement_evidence",
        "valid": not errors,
        "errors": errors,
        "generator_validation_canonical_sha256": generator_check[
            "artifact_canonical_sha256"
        ],
        "analysis_spec_canonical_sha256": analysis_check["artifact_canonical_sha256"],
        "calibration_lock_generation_eligible": not errors,
        "calibration_payload_read": False,
        "primary_evaluation_authorized": False,
        "replication_authorized": False,
        "scientific_claim_ready": False,
    }


def write_lineage_package(
    *,
    protocol_path: Path,
    output_dir: Path,
    repo_root: Path,
) -> Path:
    """Write the first two v0.3 lineage artifacts outside Git."""

    protocol = load_json_object(protocol_path)
    assert_path_outside_repo(output_dir, repo_root)
    if output_dir.exists() and any(output_dir.iterdir()):
        raise RuntimeError("output directory must be absent or empty")
    output_dir.mkdir(parents=True, exist_ok=True)

    generator_validation = build_generator_validation(protocol)
    analysis_spec = build_analysis_spec(
        protocol,
        generator_validation=generator_validation,
    )
    validation = build_lineage_validation(
        protocol,
        generator_validation=generator_validation,
        analysis_spec=analysis_spec,
    )
    if not validation["valid"]:
        raise RuntimeError(
            "generated lineage failed validation: " + ",".join(validation["errors"])
        )

    _write_json(output_dir / "generator_validation.json", generator_validation)
    _write_json(output_dir / "analysis_spec.json", analysis_spec)
    _write_json(output_dir / "validation.json", validation)
    manifest = {
        "schema_version": MANIFEST_SCHEMA_VERSION,
        "claim_classification": "artifact_manifest_not_measurement_evidence",
        "exact_file_set": list(EXPECTED_PACKAGE_FILES),
        "files": [
            {
                "path": name,
                "sha256": _file_sha256(output_dir / name),
            }
            for name in EXPECTED_PACKAGE_FILES
            if name != "manifest.json"
        ],
        "scientific_claim_ready": False,
    }
    _write_json(output_dir / "manifest.json", manifest)
    package_validation = validate_lineage_package(
        output_dir,
        protocol=protocol,
    )
    if not package_validation["valid"]:
        raise RuntimeError(
            "generated package failed validation: "
            + ",".join(package_validation["errors"])
        )
    return output_dir


def validate_lineage_package(
    output_dir: Path,
    *,
    protocol: Mapping[str, Any],
) -> dict[str, Any]:
    errors: list[str] = []
    observed = tuple(sorted(path.name for path in output_dir.iterdir()))
    if observed != EXPECTED_PACKAGE_FILES:
        errors.append("package_file_set_must_be_exact")
    try:
        generator_validation = load_json_object(
            output_dir / "generator_validation.json"
        )
        analysis_spec = load_json_object(output_dir / "analysis_spec.json")
        expected_validation = build_lineage_validation(
            protocol,
            generator_validation=generator_validation,
            analysis_spec=analysis_spec,
        )
        stored_validation = load_json_object(output_dir / "validation.json")
        if stored_validation != expected_validation:
            errors.append("stored_validation_mismatch")
        manifest = load_json_object(output_dir / "manifest.json")
        if manifest.get("schema_version") != MANIFEST_SCHEMA_VERSION:
            errors.append("manifest_schema_version_mismatch")
        if (
            manifest.get("claim_classification")
            != "artifact_manifest_not_measurement_evidence"
            or manifest.get("scientific_claim_ready") is not False
        ):
            errors.append("manifest_claim_boundary_mismatch")
        if tuple(manifest.get("exact_file_set", ())) != EXPECTED_PACKAGE_FILES:
            errors.append("manifest_exact_file_set_mismatch")
        expected_manifest_paths = [
            name for name in EXPECTED_PACKAGE_FILES if name != "manifest.json"
        ]
        manifest_files = manifest.get("files")
        if (
            not isinstance(manifest_files, list)
            or [item.get("path") for item in manifest_files if isinstance(item, dict)]
            != expected_manifest_paths
        ):
            errors.append("manifest_file_records_mismatch")
            manifest_files = []
        for item in manifest_files:
            path = output_dir / item["path"]
            if _file_sha256(path) != item.get("sha256"):
                errors.append(f"manifest_hash_mismatch:{path.name}")
        if not expected_validation["valid"]:
            errors.extend(expected_validation["errors"])
    except (OSError, KeyError, TypeError, ValueError) as exc:
        errors.append(f"package_load_error:{type(exc).__name__}")
    return {
        "schema_version": PACKAGE_VALIDATION_SCHEMA_VERSION,
        "claim_classification": "package_validation_not_measurement_evidence",
        "valid": not errors,
        "errors": errors,
        "calibration_payload_read": False,
        "held_out_execution_authorized": False,
        "scientific_claim_ready": False,
    }


def _build_training_record(
    *,
    protocol: Mapping[str, Any],
    role_spec: Mapping[str, Any],
    seed_index: int,
) -> dict[str, Any]:
    seeds = role_spec["seeds"]
    latent_seed = int(seeds["latent_generation"][seed_index])
    noise_seed = int(seeds["observation_noise"][seed_index])
    missingness_seed = int(seeds["missingness"][seed_index])
    control_seed = int(seeds["control_transform"][seed_index])
    count = int(protocol["systems"]["instances_per_seed"])
    latent = np.random.default_rng(latent_seed).integers(
        0,
        2,
        size=(count, WIDTH),
        dtype=np.uint8,
    )
    realized = _realize_state(
        latent=latent,
        noise_seed=noise_seed,
        missingness_seed=missingness_seed,
        policy=protocol["initial_state_realization_policy"],
    )
    record = {
        "record_id": f"v0_3_metric_training_seed_index_{seed_index}",
        "split_role": "METRIC_TRAINING",
        "seed_index": seed_index,
        "seeds": {
            "latent_generation": latent_seed,
            "observation_noise": noise_seed,
            "missingness": missingness_seed,
            "control_transform": control_seed,
        },
        "instance_count": count,
        "width": WIDTH,
        "latent_state_digest": _array_digest(latent),
        "realized_system_initial_state_digest": _array_digest(realized),
        "control_transform_digests": _control_digests(
            realized,
            control_seed=control_seed,
            horizon=HORIZONS[0],
        ),
    }
    return {
        "record": record,
        "latent": latent,
        "realized": realized,
    }


def _realize_state(
    *,
    latent: np.ndarray,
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


def _control_digests(
    realized: np.ndarray,
    *,
    control_seed: int,
    horizon: int,
) -> dict[str, str]:
    seed_sequence = np.random.SeedSequence(control_seed)
    permutation_seed, no_geometry_seed = seed_sequence.spawn(2)
    permutation = np.random.default_rng(permutation_seed).permutation(WIDTH)
    permuted = realized[:, permutation]
    no_geometry = np.random.default_rng(no_geometry_seed).integers(
        0,
        2,
        size=realized.shape,
        dtype=np.uint8,
    )
    single_shift = np.roll(realized, horizon, axis=1)
    return {
        "single_shift_ablation": _array_digest(single_shift),
        "permuted_frame": _array_digest(permuted),
        "independent_bernoulli_no_geometry": _array_digest(no_geometry),
    }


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
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--repo-root", type=Path, required=True)
    args = parser.parse_args(argv)
    output = write_lineage_package(
        protocol_path=args.protocol,
        output_dir=args.output_dir,
        repo_root=args.repo_root,
    )
    validation = load_json_object(output / "validation.json")
    print(
        json.dumps(
            {
                "output_dir": str(output),
                "valid": validation["valid"],
                "calibration_lock_generation_eligible": validation[
                    "calibration_lock_generation_eligible"
                ],
                "calibration_payload_read": False,
                "held_out_execution_authorized": False,
                "scientific_claim_ready": False,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()

"""Fail-closed validation for the ECA reducibility v0.2 calibration protocol."""

from __future__ import annotations

import argparse
import json
from collections.abc import Iterable, Mapping
from pathlib import Path
from typing import Any

from ps_suite.eca_reducibility_protocol import (
    EXPECTED_OUTPUT_FILES,
    FORMAL_METRIC_PROTOCOL_SHA256,
    KNOWN_GEOMETRY_PROTOCOL_SHA256,
    SEED_NAMESPACES,
    SPLIT_ROLES,
    canonical_json_sha256,
    load_json_object,
)

SCHEMA_VERSION = "so.eca_reducibility_protocol.v0.2"
PROTOCOL_ID = "eca_reducibility_benchmark_v0_2"
CLAIM_CLASSIFICATION = "contract_only_not_measurement_evidence"
RECOGNITION_LIBRARY = (0, 30, 110, 204)
POSITIVE_CONTROL_RULE = 204
GUARDRAIL_RULES = (0, 30, 110)
QUERY_IDS = (
    "exact_state_h32",
    "exact_state_h64",
    "exact_state_h128",
)
QUERY_HORIZONS = (32, 64, 128)
FRAME_IDS = (
    "raw_identity",
    "no_geometry_match_candidate",
    "label_permuted",
)
REQUIRED_CONTROLS = (
    "label_permuted",
    "no_geometry",
    "replication_within_tolerance",
    "timing_interval_positive",
)
AMORTIZATION_QUERY_COUNTS = (16, 64, 256, 1024, 4096, 16384)
GATE_AMORTIZATION_QUERIES = 16384
TIMING_COMPONENTS = (
    "baseline_execution",
    "baseline_verification",
    "frame_construction",
    "training",
    "shortcut_inference",
    "shortcut_verification",
)
MACHINE_METADATA_FIELDS = (
    "python_version",
    "platform_system",
    "platform_release",
    "machine",
    "processor",
    "numpy_version",
    "perf_counter_resolution_seconds",
)
EXPECTED_TOP_LEVEL_FIELDS = {
    "schema_version",
    "protocol_id",
    "claim_classification",
    "scientific_claim_ready",
    "goal",
    "boundary",
    "non_goals",
    "hypotheses",
    "systems",
    "queries",
    "frames",
    "split_policy",
    "seed_namespace_policy",
    "observation_policy",
    "surrogate_policy",
    "control_policy",
    "provenance_firewall",
    "timing_policy",
    "cost_policy",
    "positive_control_gate",
    "artifact_policy",
    "neural_geometry_alignment",
}


def validate_eca_reducibility_protocol_v0_2(
    payload: Mapping[str, Any],
) -> dict[str, Any]:
    """Validate the frozen, result-free v0.2 protocol."""

    errors: list[str] = []
    if set(payload) != EXPECTED_TOP_LEVEL_FIELDS:
        errors.append("protocol_top_level_fields_must_be_exact")
    if payload.get("schema_version") != SCHEMA_VERSION:
        errors.append("invalid_schema_version")
    if payload.get("protocol_id") != PROTOCOL_ID:
        errors.append("invalid_protocol_id")
    if payload.get("claim_classification") != CLAIM_CLASSIFICATION:
        errors.append("invalid_claim_classification")
    if payload.get("scientific_claim_ready") is not False:
        errors.append("scientific_claim_ready_must_be_false")

    _validate_hypotheses(payload.get("hypotheses"), errors)
    _validate_systems(payload.get("systems"), errors)
    _validate_queries(payload.get("queries"), errors)
    _validate_frames(payload.get("frames"), errors)
    _validate_splits(payload.get("split_policy"), errors)
    _validate_seed_policy(payload.get("seed_namespace_policy"), errors)
    _validate_observation_policy(payload.get("observation_policy"), errors)
    _validate_surrogate_policy(payload.get("surrogate_policy"), errors)
    _validate_controls(payload.get("control_policy"), errors)
    _validate_firewall(payload.get("provenance_firewall"), errors)
    _validate_timing_policy(payload.get("timing_policy"), errors)
    _validate_cost_policy(payload.get("cost_policy"), errors)
    _validate_positive_control_gate(
        payload.get("positive_control_gate"),
        errors,
    )
    _validate_artifact_policy(payload.get("artifact_policy"), errors)
    _validate_neural_geometry_alignment(
        payload.get("neural_geometry_alignment"),
        errors,
    )
    _reject_result_fields(payload, errors)

    return {
        "schema_version": "so.eca_reducibility_protocol_validation.v0.2",
        "protocol_id": payload.get("protocol_id"),
        "claim_classification": "contract_validation_not_measurement_evidence",
        "valid": not errors,
        "errors": errors,
        "protocol_canonical_sha256": canonical_json_sha256(payload),
        "scientific_claim_ready": False,
    }


def _validate_hypotheses(value: object, errors: list[str]) -> None:
    expected_ids = ("H_ECA_CAL_1", "H_ECA_CAL_2", "H_ECA_CAL_3")
    if not isinstance(value, list):
        errors.append("hypotheses_required")
        return
    observed = tuple(
        item.get("hypothesis_id") for item in value if isinstance(item, dict)
    )
    if observed != expected_ids or len(value) != len(expected_ids):
        errors.append("hypotheses_must_be_exact_and_ordered")


def _validate_systems(value: object, errors: list[str]) -> None:
    if not isinstance(value, dict):
        errors.append("systems_contract_required")
        return
    if (
        value.get("family") != "elementary_cellular_automata"
        or tuple(value.get("rules", ())) != RECOGNITION_LIBRARY
        or tuple(value.get("recognition_library", ())) != RECOGNITION_LIBRARY
        or value.get("positive_control_rule") != POSITIVE_CONTROL_RULE
        or tuple(value.get("guardrail_rules", ())) != GUARDRAIL_RULES
    ):
        errors.append("system_library_must_be_exact")
    if (
        value.get("out_of_library_rule") in RECOGNITION_LIBRARY
        or value.get("out_of_library_decision") != "ABSTAIN"
    ):
        errors.append("out_of_library_contract_must_abstain")
    if (
        value.get("width") != 64
        or value.get("boundary_condition") != "periodic"
        or value.get("instances_per_seed") != 128
    ):
        errors.append("eca_system_shape_must_be_frozen")


def _validate_queries(value: object, errors: list[str]) -> None:
    if not isinstance(value, list):
        errors.append("queries_required")
        return
    ids = tuple(item.get("query_id") for item in value if isinstance(item, dict))
    horizons = tuple(item.get("horizon") for item in value if isinstance(item, dict))
    if ids != QUERY_IDS or horizons != QUERY_HORIZONS or len(value) != len(QUERY_IDS):
        errors.append("queries_must_be_exact_and_ordered")
    for item in value:
        if not isinstance(item, dict):
            errors.append("query_must_be_object")
            continue
        if (
            item.get("observable")
            != {
                "kind": "binary_cell_state",
                "spatial_scope": "all_cells",
            }
            or item.get("tolerance") != 0.05
            or item.get("error_metric") != "cell_error_rate"
        ):
            errors.append("exact_state_query_contract_must_be_frozen")


def _validate_frames(value: object, errors: list[str]) -> None:
    if not isinstance(value, list):
        errors.append("frames_required")
        return
    ids = tuple(item.get("frame_id") for item in value if isinstance(item, dict))
    if ids != FRAME_IDS or len(value) != len(FRAME_IDS):
        errors.append("frames_must_be_exact_and_ordered")
        return
    roles = {item["frame_id"]: item.get("role") for item in value}
    if roles != {
        "raw_identity": "POSITIVE_CONTROL_CANDIDATE",
        "no_geometry_match_candidate": "NO_GEOMETRY_CONTROL",
        "label_permuted": "DESTRUCTIVE_CONTROL",
    }:
        errors.append("frame_roles_must_be_exact")


def _validate_splits(value: object, errors: list[str]) -> None:
    if not isinstance(value, dict):
        errors.append("split_policy_required")
        return
    roles = value.get("roles")
    if not isinstance(roles, list):
        errors.append("split_roles_required")
        return
    role_names = tuple(role.get("role") for role in roles if isinstance(role, dict))
    if role_names != SPLIT_ROLES or len(roles) != len(SPLIT_ROLES):
        errors.append("split_roles_must_be_exact_and_ordered")
        return

    prefixes: set[str] = set()
    for role in roles:
        prefix = role.get("latent_instance_id_prefix")
        if isinstance(prefix, str):
            prefixes.add(prefix)
        seeds = role.get("seeds")
        if not isinstance(seeds, dict) or set(seeds) != set(SEED_NAMESPACES):
            errors.append("split_seed_namespaces_must_be_exact")
            continue
        for namespace in SEED_NAMESPACES:
            values = seeds.get(namespace)
            if (
                not isinstance(values, list)
                or len(values) != 2
                or not all(isinstance(seed, int) for seed in values)
            ):
                errors.append(f"{namespace}_seeds_must_be_two_integers")

    if len(prefixes) != len(SPLIT_ROLES):
        errors.append("latent_instance_id_prefixes_must_be_disjoint")
    for namespace in SEED_NAMESPACES:
        seed_sets = [
            set(role["seeds"][namespace])
            for role in roles
            if isinstance(role.get("seeds"), dict)
            and isinstance(role["seeds"].get(namespace), list)
        ]
        for index, left in enumerate(seed_sets):
            if any(left.intersection(right) for right in seed_sets[index + 1 :]):
                errors.append(f"{namespace}_seed_overlap_across_split_roles")
                break


def _validate_seed_policy(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, dict)
        or tuple(value.get("namespaces", ())) != SEED_NAMESPACES
        or value.get("same_configuration_and_seed") != "byte_identical_semantic_payload"
        or value.get("different_latent_generation_seed")
        != "semantic_payload_sha256_must_change"
        or value.get("identifier_only_seed_effect") != "forbidden"
    ):
        errors.append("semantic_seed_policy_must_be_exact")


def _validate_observation_policy(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, dict)
        or value.get("observation_noise_bit_flip_probability") != 0.01
        or value.get("missingness_probability") != 0.01
        or value.get("missing_value_fill") != 0
    ):
        errors.append("observation_policy_must_be_frozen")


def _validate_surrogate_policy(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, dict)
        or value.get("algorithm_class") != "closed_form_ridge_v0"
        or value.get("ridge_alpha") != 0.1
        or value.get("intercept") is not True
        or value.get("threshold_for_binary_state") != 0.5
        or value.get("parameter_selection") != "fixed_in_protocol"
        or value.get("calibration_split_used") is not False
    ):
        errors.append("surrogate_policy_must_be_frozen")


def _validate_controls(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, dict)
        or tuple(value.get("required_controls", ())) != REQUIRED_CONTROLS
        or value.get("expected_decision_usage") != "posthoc_gate_comparison_only"
        or value.get("failed_controls") != "preserve_and_block_atlas_entry"
        or value.get("comparison_rule")
        != "candidate_error_strictly_less_than_control_error"
    ):
        errors.append("control_policy_must_be_exact")


def _validate_firewall(value: object, errors: list[str]) -> None:
    if not isinstance(value, dict):
        errors.append("provenance_firewall_required")
        return
    if value.get("observer_adapter_allowed_inputs") != ["observed_frame"]:
        errors.append("observer_adapter_input_boundary_must_be_exact")
    if set(value.get("observer_adapter_forbidden_inputs", ())) != {
        "latent_truth",
        "future_state",
        "scoring_target",
        "expected_control_decision",
    }:
        errors.append("observer_adapter_truth_firewall_must_be_exact")
    if (
        value.get("same_latent_and_nuisance_instances_across_frames") is not True
        or value.get("scoring_feedback_to_observer_adapter") != "forbidden"
    ):
        errors.append("matched_firewall_policy_must_be_exact")


def _validate_timing_policy(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, dict)
        or value.get("clock") != "perf_counter"
        or value.get("warmup_runs") != 3
        or value.get("repeat_count") != 31
        or value.get("aggregation") != "median"
        or value.get("paired_component_samples") is not True
        or value.get("interval_quantiles") != [0.025, 0.975]
        or value.get("positive_interval_rule")
        != "lower_quantile_strictly_greater_than_minimum_log_gain"
        or tuple(value.get("machine_metadata_fields", ())) != MACHINE_METADATA_FIELDS
    ):
        errors.append("timing_policy_must_be_exact")


def _validate_cost_policy(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, dict)
        or value.get("unit") != "wall_time_seconds"
        or value.get("measurement_method") != "measured"
        or tuple(value.get("components", ())) != TIMING_COMPONENTS
        or value.get("training_includes_target_generation") is not True
        or tuple(value.get("amortization_query_counts", ()))
        != AMORTIZATION_QUERY_COUNTS
        or value.get("minimum_log_gain") != 0.0
        or value.get("gate_amortization_queries") != GATE_AMORTIZATION_QUERIES
        or value.get("incomparable_operation_counts")
        != "report_separately_as_non_claim_diagnostics"
    ):
        errors.append("cost_policy_must_be_exact")


def _validate_positive_control_gate(
    value: object,
    errors: list[str],
) -> None:
    if (
        not isinstance(value, dict)
        or value.get("rule") != POSITIVE_CONTROL_RULE
        or value.get("frame_id") != "raw_identity"
        or tuple(value.get("ordered_query_ids", ())) != QUERY_IDS
        or value.get("gate_amortization_queries") != GATE_AMORTIZATION_QUERIES
        or value.get("minimum_adjacent_supported_workloads") != 2
        or value.get("guardrail_supported_entries_allowed") != 0
        or value.get("pass_claim")
        != "harness_calibrated_on_synthetic_positive_control_only"
        or value.get("failure_action")
        != "stop_and_diagnose_without_widening_algorithm_class"
    ):
        errors.append("positive_control_gate_must_be_exact")


def _validate_artifact_policy(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, dict)
        or value.get("generated_payload_location") != "outside_git"
        or value.get("report_destination_state") != "absent_or_empty"
        or value.get("raw_latent_or_observed_states_written") is not False
        or value.get("raw_timing_component_samples_written") is not True
        or value.get("negative_results_preserved") is not True
        or tuple(value.get("exact_file_set", ())) != EXPECTED_OUTPUT_FILES
    ):
        errors.append("artifact_policy_must_be_exact")


def _validate_neural_geometry_alignment(
    value: object,
    errors: list[str],
) -> None:
    if not isinstance(value, dict):
        errors.append("neural_geometry_alignment_required")
        return
    if (
        value.get("known_geometry_protocol_id")
        != "known_geometry_measurement_protocol_v1"
        or value.get("known_geometry_protocol_canonical_sha256")
        != KNOWN_GEOMETRY_PROTOCOL_SHA256
        or value.get("formal_metric_protocol_id")
        != "sno_formal_metrics_v1_reference_contract"
        or value.get("formal_metric_protocol_canonical_sha256")
        != FORMAL_METRIC_PROTOCOL_SHA256
        or value.get("alignment_scope") != "governance_semantics_only"
        or value.get("metric_relation")
        != "CRG_is_distinct_from_PS_SO_LGD_OME_and_does_not_validate_them"
    ):
        errors.append("neural_geometry_alignment_binding_must_be_exact")


def _reject_result_fields(
    payload: Mapping[str, Any],
    errors: list[str],
) -> None:
    prohibited = {
        "result",
        "results",
        "metric_value",
        "shortcut_gain",
        "shortcut_gain_log",
        "atlas_entries",
        "calibration_gate_passed",
    }
    observed = {name.lower() for name in _iter_field_names(payload)}
    if observed.intersection(prohibited):
        errors.append("protocol_contains_prohibited_result_fields")


def _iter_field_names(value: object) -> Iterable[str]:
    if isinstance(value, dict):
        for key, child in value.items():
            yield str(key)
            yield from _iter_field_names(child)
    elif isinstance(value, list):
        for child in value:
            yield from _iter_field_names(child)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--protocol", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        payload = load_json_object(args.protocol)
        report = validate_eca_reducibility_protocol_v0_2(payload)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        report = {
            "schema_version": "so.eca_reducibility_protocol_validation.v0.2",
            "claim_classification": "contract_validation_not_measurement_evidence",
            "valid": False,
            "errors": [f"input_load_error:{type(exc).__name__}"],
            "scientific_claim_ready": False,
        }
    print(json.dumps(report, indent=2, sort_keys=True))
    raise SystemExit(0 if report["valid"] else 1)


if __name__ == "__main__":
    main()

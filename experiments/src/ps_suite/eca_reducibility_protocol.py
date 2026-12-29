"""Fail-closed protocol validation for the ECA reducibility benchmark."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any, Iterable, Mapping


SCHEMA_VERSION = "so.eca_reducibility_protocol.v0.1"
PROTOCOL_ID = "eca_reducibility_benchmark_v0_1"
CLAIM_CLASSIFICATION = "contract_only_not_measurement_evidence"
SPLIT_ROLES = (
    "METRIC_TRAINING",
    "CALIBRATION",
    "PRIMARY_EVALUATION",
    "REPLICATION",
)
SEED_NAMESPACES = (
    "latent_generation",
    "observation_noise",
    "missingness",
    "control_transform",
)
RECOGNITION_LIBRARY = (0, 30, 110)
QUERY_IDS = (
    "mean_density_h8",
    "mean_density_h16",
    "exact_state_h8",
    "exact_state_h16",
)
FRAME_IDS = (
    "raw_identity",
    "block_density_8",
    "random_projection_16",
    "no_geometry_match_candidate",
    "label_permuted",
)
REQUIRED_CONTROLS = (
    "label_permuted",
    "no_geometry",
    "replication_within_tolerance",
)
EXPECTED_OUTPUT_FILES = (
    "benchmark_report.json",
    "validation.json",
    "summary.md",
    "manifest.json",
)
KNOWN_GEOMETRY_PROTOCOL_SHA256 = (
    "e1bcfbca779a8a6461f2b436e93691a8f9b050526e894b7da33047b3f73e1d70"
)
FORMAL_METRIC_PROTOCOL_SHA256 = (
    "de241a2a32e0799ea6e9555e82d4a607a6e19d2035f7bc82bf88596c4cb5fbe1"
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
    "cost_policy",
    "artifact_policy",
    "neural_geometry_alignment",
}


def canonical_json_sha256(payload: Mapping[str, Any]) -> str:
    encoded = json.dumps(
        payload,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def load_json_object(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError(f"expected JSON object at {path}")
    return payload


def validate_eca_reducibility_protocol(
    payload: Mapping[str, Any],
) -> dict[str, Any]:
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

    _validate_systems(payload.get("systems"), errors)
    _validate_queries(payload.get("queries"), errors)
    _validate_frames(payload.get("frames"), errors)
    _validate_splits(payload.get("split_policy"), errors)
    _validate_seed_policy(payload.get("seed_namespace_policy"), errors)
    _validate_controls(payload.get("control_policy"), errors)
    _validate_firewall(payload.get("provenance_firewall"), errors)
    _validate_cost_policy(payload.get("cost_policy"), errors)
    _validate_artifact_policy(payload.get("artifact_policy"), errors)
    _validate_neural_geometry_alignment(
        payload.get("neural_geometry_alignment"),
        errors,
    )
    _reject_result_fields(payload, errors)

    return {
        "schema_version": "so.eca_reducibility_protocol_validation.v0.1",
        "protocol_id": payload.get("protocol_id"),
        "claim_classification": "contract_validation_not_measurement_evidence",
        "valid": not errors,
        "errors": errors,
        "protocol_canonical_sha256": canonical_json_sha256(payload),
        "scientific_claim_ready": False,
    }


def _validate_systems(value: object, errors: list[str]) -> None:
    if not isinstance(value, dict):
        errors.append("systems_contract_required")
        return
    if value.get("family") != "elementary_cellular_automata":
        errors.append("system_family_must_be_elementary_cellular_automata")
    if tuple(value.get("rules", ())) != RECOGNITION_LIBRARY:
        errors.append("rules_must_match_frozen_recognition_library")
    if tuple(value.get("recognition_library", ())) != RECOGNITION_LIBRARY:
        errors.append("recognition_library_must_be_exact")
    if value.get("out_of_library_rule") in RECOGNITION_LIBRARY:
        errors.append("out_of_library_rule_must_not_be_recognized")
    if value.get("out_of_library_decision") != "ABSTAIN":
        errors.append("out_of_library_decision_must_abstain")
    if value.get("width") != 64 or value.get("boundary_condition") != "periodic":
        errors.append("eca_system_shape_must_be_frozen")
    if not isinstance(value.get("instances_per_seed"), int) or value[
        "instances_per_seed"
    ] < 2:
        errors.append("instances_per_seed_must_be_at_least_two")


def _validate_queries(value: object, errors: list[str]) -> None:
    if not isinstance(value, list):
        errors.append("queries_required")
        return
    ids = tuple(
        item.get("query_id")
        for item in value
        if isinstance(item, dict)
    )
    if ids != QUERY_IDS or len(value) != len(QUERY_IDS):
        errors.append("queries_must_be_exact_and_ordered")
    for item in value:
        if not isinstance(item, dict):
            errors.append("query_must_be_object")
            continue
        if not isinstance(item.get("horizon"), int) or item["horizon"] < 1:
            errors.append("query_horizon_must_be_positive")
        tolerance = item.get("tolerance")
        if not isinstance(tolerance, (int, float)) or tolerance < 0:
            errors.append("query_tolerance_must_be_nonnegative")
        if item.get("error_metric") not in {
            "mean_absolute_error",
            "cell_error_rate",
        }:
            errors.append("query_error_metric_must_be_supported")


def _validate_frames(value: object, errors: list[str]) -> None:
    if not isinstance(value, list):
        errors.append("frames_required")
        return
    ids = tuple(
        item.get("frame_id")
        for item in value
        if isinstance(item, dict)
    )
    if ids != FRAME_IDS or len(value) != len(FRAME_IDS):
        errors.append("frames_must_be_exact_and_ordered")
        return
    roles = {item["frame_id"]: item.get("role") for item in value}
    if roles.get("raw_identity") != "PRESERVING_CONTROL":
        errors.append("raw_identity_must_be_preserving_control")
    if roles.get("no_geometry_match_candidate") != "NO_GEOMETRY_CONTROL":
        errors.append("no_geometry_control_required")
    if roles.get("label_permuted") != "DESTRUCTIVE_CONTROL":
        errors.append("label_permuted_must_be_destructive_control")


def _validate_splits(value: object, errors: list[str]) -> None:
    if not isinstance(value, dict):
        errors.append("split_policy_required")
        return
    roles = value.get("roles")
    if not isinstance(roles, list):
        errors.append("split_roles_required")
        return
    role_names = tuple(
        role.get("role")
        for role in roles
        if isinstance(role, dict)
    )
    if role_names != SPLIT_ROLES or len(roles) != len(SPLIT_ROLES):
        errors.append("split_roles_must_be_exact_and_ordered")
        return
    prefixes: set[str] = set()
    for namespace in SEED_NAMESPACES:
        seed_sets: list[set[int]] = []
        for role in roles:
            prefix = role.get("latent_instance_id_prefix")
            if isinstance(prefix, str):
                prefixes.add(prefix)
            seeds = role.get("seeds")
            if not isinstance(seeds, dict) or set(seeds) != set(SEED_NAMESPACES):
                errors.append("split_seed_namespaces_must_be_exact")
                continue
            namespace_values = seeds.get(namespace)
            if (
                not isinstance(namespace_values, list)
                or not namespace_values
                or not all(isinstance(seed, int) for seed in namespace_values)
            ):
                errors.append(f"{namespace}_seeds_must_be_nonempty_integers")
                continue
            seed_sets.append(set(namespace_values))
        for index, left in enumerate(seed_sets):
            if any(left.intersection(right) for right in seed_sets[index + 1 :]):
                errors.append(f"{namespace}_seed_overlap_across_split_roles")
                break
    if len(prefixes) != len(SPLIT_ROLES):
        errors.append("latent_instance_id_prefixes_must_be_disjoint")


def _validate_seed_policy(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, dict)
        or tuple(value.get("namespaces", ())) != SEED_NAMESPACES
        or value.get("same_configuration_and_seed")
        != "byte_identical_semantic_payload"
        or value.get("different_latent_generation_seed")
        != "semantic_payload_sha256_must_change"
        or value.get("identifier_only_seed_effect") != "forbidden"
    ):
        errors.append("semantic_seed_policy_must_be_exact")


def _validate_controls(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, dict)
        or tuple(value.get("required_controls", ())) != REQUIRED_CONTROLS
        or value.get("expected_decision_usage")
        != "posthoc_gate_comparison_only"
        or value.get("failed_controls")
        != "preserve_and_block_atlas_entry"
    ):
        errors.append("control_policy_must_be_exact")


def _validate_firewall(value: object, errors: list[str]) -> None:
    if not isinstance(value, dict):
        errors.append("provenance_firewall_required")
        return
    if value.get("observer_adapter_allowed_inputs") != ["observed_frame"]:
        errors.append("observer_adapter_input_boundary_must_be_exact")
    forbidden = set(value.get("observer_adapter_forbidden_inputs", ()))
    if forbidden != {
        "latent_truth",
        "future_state",
        "scoring_target",
        "expected_control_decision",
    }:
        errors.append("observer_adapter_truth_firewall_must_be_exact")
    if value.get("same_latent_and_nuisance_instances_across_frames") is not True:
        errors.append("matched_frame_instances_required")
    if value.get("scoring_feedback_to_observer_adapter") != "forbidden":
        errors.append("scoring_feedback_must_be_forbidden")


def _validate_cost_policy(value: object, errors: list[str]) -> None:
    required_components = {
        "baseline_execution",
        "baseline_verification",
        "frame_construction",
        "training",
        "shortcut_inference",
        "shortcut_verification",
    }
    if not isinstance(value, dict):
        errors.append("cost_policy_required")
        return
    if (
        value.get("unit") != "wall_time_seconds"
        or value.get("measurement_method") != "measured"
        or value.get("clock") != "perf_counter"
        or set(value.get("components", ())) != required_components
        or value.get("training_includes_target_generation") is not True
        or value.get("amortization_queries")
        != "primary_evaluation_query_count"
    ):
        errors.append("cost_policy_must_be_exact")


def _validate_artifact_policy(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, dict)
        or value.get("generated_payload_location") != "outside_git"
        or value.get("report_destination_state") != "absent_or_empty"
        or value.get("raw_latent_or_observed_states_written") is not False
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
        report = validate_eca_reducibility_protocol(payload)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        report = {
            "schema_version": "so.eca_reducibility_protocol_validation.v0.1",
            "claim_classification": "contract_validation_not_measurement_evidence",
            "valid": False,
            "errors": [f"input_load_error:{type(exc).__name__}"],
            "scientific_claim_ready": False,
        }
    print(json.dumps(report, indent=2, sort_keys=True))
    raise SystemExit(0 if report["valid"] else 1)


if __name__ == "__main__":
    main()

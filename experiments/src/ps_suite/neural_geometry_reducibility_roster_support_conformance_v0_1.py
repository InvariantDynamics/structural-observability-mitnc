"""Metadata-only roster runner and support conformance for NG reducibility v0.1."""

from __future__ import annotations

import argparse
import json
import math
from collections.abc import Iterable, Mapping, Sequence
from pathlib import Path
from typing import Any

from ps_suite.eca_reducibility_protocol import canonical_json_sha256, load_json_object
from ps_suite.neural_geometry_reducibility_consumer_binding_v0_1 import (
    BINDING_CANONICAL_SHA256,
    BINDING_ID,
    build_metadata_roster,
    validate_neural_geometry_reducibility_consumer_binding_v0_1,
)

SCHEMA_VERSION = "so.neural_geometry_reducibility_roster_support_conformance.v0.1"
CONFORMANCE_ID = "ngcr_pythia410m_roster_support_conformance_v0_1"
CONFORMANCE_CANONICAL_SHA256 = (
    "9daf3538324dbd7ff585b82f71f1807b3de54aee22f893625d1bbdd5266c416e"
)
PARENT_BINDING_COMMIT = "1e5f70fbb52d589d676aed57e87d1a611b3bef5f"
NEURAL_GEOMETRY_COMMIT = "603b236552482479463f246892e0b538be06afd1"
FORMAL_METRIC_PROTOCOL_SHA256 = (
    "de241a2a32e0799ea6e9555e82d4a607a6e19d2035f7bc82bf88596c4cb5fbe1"
)
FORMAL_METRIC_SOURCE_SHA256 = (
    "0b4e0400a096a7f838a7e8bc479258ef94bc3d7a5f55435ab35c8853df48ce52"
)
TOPOLOGY_REFERENCE_SOURCE_SHA256 = (
    "d641702c0746a743f17f6dfdad8df59448cf86c47225ceb04c609eb8f86bfb3c"
)
EVALUATION_ROLES = ("CALIBRATION", "PRIMARY_EVALUATION", "REPLICATION")
STABILITY_FRAME_IDS = (
    "base",
    "training_only_standardized_pca64_bootstrap_seed_64002",
    "training_only_standardized_pca64_bootstrap_seed_64003",
)
EXPECTED_TOP_LEVEL_FIELDS = {
    "schema_version",
    "conformance_id",
    "conformance_status",
    "evidence_class",
    "claim_classification",
    "scientific_claim_ready",
    "parent_consumer_binding",
    "stage_scope",
    "producer_reference_binding",
    "roster_runner_contract",
    "formal_support_contract",
    "topology_adapter_contract",
    "formal_metric_input_binding",
    "synthetic_conformance_binding",
    "remaining_execution_blockers",
    "artifact_policy",
}


def build_example_rows() -> list[dict[str, Any]]:
    """Expand the frozen metadata roster without creating prompts or token IDs."""

    rows: list[dict[str, Any]] = []
    for group in build_metadata_roster():
        for example_index in range(group["examples_per_group"]):
            rows.append(
                {
                    "example_id": (f"{group['group_id']}_example_{example_index:02d}"),
                    "group_id": group["group_id"],
                    "role": group["role"],
                    "training_subpartition": group["training_subpartition"],
                    "domain_family": group["domain_family"],
                    "template_id": group["template_id"],
                    "matched_condition_set_id": group["matched_condition_set_id"],
                    "example_index": example_index,
                }
            )
    return rows


def build_pair_rows() -> list[dict[str, str]]:
    """Build all uniform unordered within-group pairs for the frozen roster."""

    pairs: list[dict[str, str]] = []
    for group in build_metadata_roster():
        group_id = group["group_id"]
        for left_index in range(group["examples_per_group"]):
            for right_index in range(left_index + 1, group["examples_per_group"]):
                pairs.append(
                    {
                        "pair_id": (
                            f"{group_id}_pair_{left_index:02d}_{right_index:02d}"
                        ),
                        "group_id": group_id,
                        "role": group["role"],
                        "training_subpartition": group["training_subpartition"],
                        "left_example_id": (f"{group_id}_example_{left_index:02d}"),
                        "right_example_id": (f"{group_id}_example_{right_index:02d}"),
                    }
                )
    return pairs


def _bootstrap_group_ids(seed: int) -> list[str]:
    training_groups = [
        row["group_id"]
        for row in build_metadata_roster()
        if row["training_subpartition"] == "FRAME_FIT"
    ]
    selected: list[str] = []
    for draw_index in range(len(training_groups)):
        digest = canonical_json_sha256(
            {
                "namespace": "ngcr_v0_1_frame_bootstrap",
                "seed": seed,
                "draw_index": draw_index,
            }
        )
        selected.append(training_groups[int(digest[:16], 16) % len(training_groups)])
    return selected


def build_support_manifest() -> dict[str, Any]:
    """Return the complete metadata-only support manifest."""

    examples = build_example_rows()
    pairs = build_pair_rows()
    roles: dict[str, Any] = {}
    for role in EVALUATION_ROLES:
        role_examples = [row["example_id"] for row in examples if row["role"] == role]
        role_pairs = [row["pair_id"] for row in pairs if row["role"] == role]
        roles[role] = {
            "evaluation_support_id": f"ngcr_v0_1_{role.lower()}_pair_support",
            "coverage_support_id": f"ngcr_v0_1_{role.lower()}_example_support",
            "example_count": len(role_examples),
            "pair_count": len(role_pairs),
            "ordered_example_ids_canonical_sha256": canonical_json_sha256(
                role_examples
            ),
            "ordered_pair_ids_canonical_sha256": canonical_json_sha256(role_pairs),
        }
    calibration_pairs = [
        row["pair_id"]
        for row in pairs
        if row["training_subpartition"] == "METRIC_SCALE_FIT"
    ]
    bootstraps = {
        str(seed): {
            "frame_id": f"training_only_standardized_pca64_bootstrap_seed_{seed}",
            "draw_count": 30,
            "ordered_group_ids": _bootstrap_group_ids(seed),
            "ordered_group_ids_canonical_sha256": canonical_json_sha256(
                _bootstrap_group_ids(seed)
            ),
        }
        for seed in (64002, 64003)
    }
    return {
        "schema_version": "so.neural_geometry_reducibility_support_manifest.v0.1",
        "manifest_id": "ngcr_pythia410m_support_manifest_v0_1",
        "evidence_class": "METADATA_ONLY_SUPPORT_CONFORMANCE",
        "claim_classification": "support_identity_not_neural_measurement",
        "parent_binding_id": BINDING_ID,
        "parent_binding_canonical_sha256": BINDING_CANONICAL_SHA256,
        "group_count": 100,
        "example_count": len(examples),
        "pair_count": len(pairs),
        "ordered_example_rows_canonical_sha256": canonical_json_sha256(examples),
        "ordered_pair_rows_canonical_sha256": canonical_json_sha256(pairs),
        "scale_calibration_support": {
            "support_id": "ngcr_v0_1_metric_scale_fit_pair_support",
            "pair_count": len(calibration_pairs),
            "ordered_pair_ids_canonical_sha256": canonical_json_sha256(
                calibration_pairs
            ),
        },
        "evaluation_supports": roles,
        "stability_frames": {
            "frame_ids": list(STABILITY_FRAME_IDS),
            "manifest_id": "ngcr_v0_1_training_only_stability_frames",
            "bootstrap_group_manifests": bootstraps,
        },
        "prompt_text_present": False,
        "token_ids_present": False,
        "model_payload_present": False,
        "measurement_values_present": False,
    }


def _validate_distance_matrix(
    matrix: Sequence[Sequence[float]],
) -> list[list[float]]:
    if len(matrix) != 16 or any(len(row) != 16 for row in matrix):
        raise ValueError("topology adapter requires one 16 by 16 group matrix")
    values: list[list[float]] = []
    for row_index, row in enumerate(matrix):
        numeric_row: list[float] = []
        for column_index, value in enumerate(row):
            if isinstance(value, bool) or not isinstance(value, int | float):
                raise TypeError("topology distances must be numeric")
            numeric = float(value)
            if not math.isfinite(numeric) or numeric < 0.0:
                raise ValueError("topology distances must be finite and nonnegative")
            if row_index == column_index and numeric != 0.0:
                raise ValueError("topology distance diagonal must equal zero")
            numeric_row.append(numeric)
        values.append(numeric_row)
    for left_index in range(16):
        for right_index in range(left_index + 1, 16):
            if values[left_index][right_index] != values[right_index][left_index]:
                raise ValueError("topology distance matrix must be exactly symmetric")
    return values


def _knn_sets(matrix: Sequence[Sequence[float]]) -> list[set[int]]:
    values = _validate_distance_matrix(matrix)
    neighborhoods: list[set[int]] = []
    for row_index, row in enumerate(values):
        candidates = sorted(
            (
                (distance, column_index)
                for column_index, distance in enumerate(row)
                if column_index != row_index
            ),
            key=lambda item: (item[0], item[1]),
        )
        neighborhoods.append({column_index for _, column_index in candidates[:10]})
    return neighborhoods


def _component_count(neighborhoods: Sequence[set[int]]) -> int:
    adjacency = [set(neighbors) for neighbors in neighborhoods]
    for source, neighbors in enumerate(neighborhoods):
        for target in neighbors:
            adjacency[target].add(source)
    remaining = set(range(len(adjacency)))
    count = 0
    while remaining:
        count += 1
        frontier = [min(remaining)]
        remaining.remove(frontier[0])
        while frontier:
            node = frontier.pop()
            discovered = adjacency[node] & remaining
            remaining.difference_update(discovered)
            frontier.extend(sorted(discovered, reverse=True))
    return count


def evaluate_topology_adapter(
    intrinsic_distances: Sequence[Sequence[float]],
    frame_distances: Sequence[Sequence[float]],
) -> dict[str, Any]:
    """Evaluate the frozen group-local kNN topology adapter."""

    intrinsic_neighbors = _knn_sets(intrinsic_distances)
    frame_neighbors = _knn_sets(frame_distances)
    jaccards = []
    for intrinsic, frame in zip(intrinsic_neighbors, frame_neighbors):
        jaccards.append(len(intrinsic & frame) / len(intrinsic | frame))
    intrinsic_components = _component_count(intrinsic_neighbors)
    frame_components = _component_count(frame_neighbors)
    mean_jaccard = math.fsum(jaccards) / len(jaccards)
    passed = intrinsic_components == frame_components and mean_jaccard >= 0.80
    return {
        "adapter_id": "knn10_component_and_edge_preservation_v0_1",
        "node_count": 16,
        "neighbor_count": 10,
        "intrinsic_component_count": intrinsic_components,
        "frame_component_count": frame_components,
        "mean_per_node_neighbor_jaccard": mean_jaccard,
        "passed": passed,
    }


def aggregate_topology_role(
    role: str,
    group_outputs: Sequence[Mapping[str, Any]],
) -> dict[str, Any]:
    """Aggregate exact group-local adapter outputs into one role decision."""

    if role not in EVALUATION_ROLES:
        raise ValueError("topology role must be one frozen evaluation role")
    expected_group_ids = [
        row["group_id"] for row in build_metadata_roster() if row["role"] == role
    ]
    supplied_group_ids = [output.get("group_id") for output in group_outputs]
    if supplied_group_ids != expected_group_ids:
        raise ValueError("topology group outputs must match exact ordered role support")
    jaccards: list[float] = []
    component_rules: list[bool] = []
    for output in group_outputs:
        intrinsic_components = output.get("intrinsic_component_count")
        frame_components = output.get("frame_component_count")
        if (
            output.get("adapter_id") != "knn10_component_and_edge_preservation_v0_1"
            or output.get("node_count") != 16
            or output.get("neighbor_count") != 10
            or isinstance(intrinsic_components, bool)
            or not isinstance(intrinsic_components, int)
            or intrinsic_components < 1
            or isinstance(frame_components, bool)
            or not isinstance(frame_components, int)
            or frame_components < 1
        ):
            raise ValueError("topology group output identity must be exact")
        jaccard = output.get("mean_per_node_neighbor_jaccard")
        if (
            isinstance(jaccard, bool)
            or not isinstance(jaccard, int | float)
            or not math.isfinite(float(jaccard))
            or float(jaccard) < 0.0
            or float(jaccard) > 1.0
        ):
            raise ValueError("topology group jaccard must be finite and bounded")
        jaccards.append(float(jaccard))
        component_rules.append(intrinsic_components == frame_components)
    role_mean = math.fsum(value * 16 for value in jaccards) / (16 * len(jaccards))
    return {
        "adapter_id": "knn10_component_and_edge_preservation_v0_1",
        "role": role,
        "group_count": len(group_outputs),
        "node_count": 16 * len(group_outputs),
        "all_group_component_rules_pass": all(component_rules),
        "mean_per_node_neighbor_jaccard": role_mean,
        "minimum_mean_neighbor_jaccard": 0.80,
        "passed": all(component_rules) and role_mean >= 0.80,
        "actual_topology_result_bound": False,
    }


def linear_type7_quantile(values: Sequence[float], probability: float) -> float:
    """Return the frozen linear type-7 quantile used for the LGD radius."""

    numeric = []
    for value in values:
        if isinstance(value, bool) or not isinstance(value, int | float):
            raise TypeError("quantile values must be numeric")
        converted = float(value)
        if not math.isfinite(converted):
            raise ValueError("quantile values must be finite")
        numeric.append(converted)
    if not numeric:
        raise ValueError("quantile requires at least one value")
    if not math.isfinite(probability) or probability < 0.0 or probability > 1.0:
        raise ValueError("quantile probability must be in [0, 1]")
    ordered = sorted(numeric)
    position = (len(ordered) - 1) * probability
    lower = math.floor(position)
    upper = math.ceil(position)
    weight = position - lower
    return ordered[lower] + weight * (ordered[upper] - ordered[lower])


def _distance_matrix(points: Sequence[tuple[float, float]]) -> list[list[float]]:
    return [
        [math.hypot(left[0] - right[0], left[1] - right[1]) for right in points]
        for left in points
    ]


def build_synthetic_topology_conformance() -> dict[str, Any]:
    """Exercise the adapter on deterministic preserving and destructive fixtures."""

    intrinsic_points = [(float(index), float((index * 7) % 5)) for index in range(16)]
    preserving_points = list(intrinsic_points)
    permutation = (0, 9, 2, 13, 4, 15, 6, 11, 8, 1, 10, 7, 12, 3, 14, 5)
    destructive_points = [intrinsic_points[index] for index in permutation]
    intrinsic = _distance_matrix(intrinsic_points)
    preserving = evaluate_topology_adapter(
        intrinsic, _distance_matrix(preserving_points)
    )
    destructive = evaluate_topology_adapter(
        intrinsic, _distance_matrix(destructive_points)
    )
    cases = [
        {
            "case_id": "identity_preserving",
            "expected_pass": True,
            "observed_pass": preserving["passed"],
            "adapter_output": preserving,
        },
        {
            "case_id": "node_relabeling_destructive",
            "expected_pass": False,
            "observed_pass": destructive["passed"],
            "adapter_output": destructive,
        },
    ]
    return {
        "schema_version": "so.neural_geometry_topology_adapter_conformance.v0.1",
        "adapter_id": "knn10_component_and_edge_preservation_v0_1",
        "evidence_class": "SYNTHETIC_SOFTWARE_CONFORMANCE",
        "claim_classification": "adapter_behavior_not_neural_topology_evidence",
        "passed": all(case["expected_pass"] is case["observed_pass"] for case in cases),
        "cases": cases,
        "actual_topology_result_bound": False,
        "scientific_claim_ready": False,
    }


def validate_roster_support_conformance_v0_1(
    contract: Mapping[str, Any],
    binding: Mapping[str, Any],
    bridge: Mapping[str, Any],
) -> dict[str, Any]:
    """Validate the exact metadata/support contract and keep execution blocked."""

    errors: list[str] = []
    parent_validation = validate_neural_geometry_reducibility_consumer_binding_v0_1(
        binding,
        bridge,
    )
    if not parent_validation["valid"]:
        errors.append("parent_consumer_binding_must_validate")
    try:
        _validate_contract_structure(contract, errors)
        support_manifest = build_support_manifest()
        synthetic = build_synthetic_topology_conformance()
        runner = contract.get("roster_runner_contract")
        support = contract.get("formal_support_contract")
        synthetic_binding = contract.get("synthetic_conformance_binding")
        if not isinstance(runner, Mapping) or runner.get(
            "support_manifest_canonical_sha256"
        ) != canonical_json_sha256(support_manifest):
            errors.append("support_manifest_digest_must_match_reconstruction")
        if not isinstance(support, Mapping) or support.get(
            "support_identity_summary"
        ) != _support_identity_summary(support_manifest):
            errors.append("support_identity_summary_must_match_reconstruction")
        if (
            not isinstance(synthetic_binding, Mapping)
            or synthetic_binding.get("synthetic_conformance_canonical_sha256")
            != canonical_json_sha256(synthetic)
            or synthetic_binding.get("expected_overall_pass") is not True
            or synthetic["passed"] is not True
        ):
            errors.append("synthetic_topology_conformance_must_match_and_pass")
    except (AttributeError, IndexError, KeyError, TypeError, ValueError):
        errors.append("conformance_structure_must_fail_closed")
        support_manifest = {}
        synthetic = {}
    _reject_prohibited_payload_fields(contract, errors)
    actual_sha256 = canonical_json_sha256(contract)
    if actual_sha256 != CONFORMANCE_CANONICAL_SHA256:
        errors.append("conformance_canonical_sha256_mismatch")
    return {
        "schema_version": (
            "so.neural_geometry_reducibility_roster_support_conformance_validation.v0.1"
        ),
        "conformance_id": contract.get("conformance_id"),
        "evidence_class": "SOFTWARE_CONFORMANCE_VALIDATION",
        "claim_classification": "contract_validation_not_neural_measurement",
        "valid": not errors,
        "errors": errors,
        "conformance_canonical_sha256": actual_sha256,
        "expected_conformance_canonical_sha256": CONFORMANCE_CANONICAL_SHA256,
        "support_manifest_canonical_sha256": (
            canonical_json_sha256(support_manifest) if support_manifest else None
        ),
        "synthetic_adapter_conformance_passed": synthetic.get("passed", False),
        "prompt_materialization_authorized": False,
        "model_or_measurement_execution_authorized": False,
        "actual_topology_result_bound": False,
        "scientific_claim_ready": False,
    }


def _support_identity_summary(manifest: Mapping[str, Any]) -> dict[str, Any]:
    scale = manifest["scale_calibration_support"]
    evaluations = manifest["evaluation_supports"]
    bootstraps = manifest["stability_frames"]["bootstrap_group_manifests"]
    return {
        "group_count": manifest["group_count"],
        "example_count": manifest["example_count"],
        "pair_count": manifest["pair_count"],
        "ordered_example_rows_canonical_sha256": manifest[
            "ordered_example_rows_canonical_sha256"
        ],
        "ordered_pair_rows_canonical_sha256": manifest[
            "ordered_pair_rows_canonical_sha256"
        ],
        "scale_calibration_support": scale,
        "evaluation_supports": evaluations,
        "bootstrap_group_hashes": {
            seed: value["ordered_group_ids_canonical_sha256"]
            for seed, value in bootstraps.items()
        },
    }


def _validate_contract_structure(
    contract: Mapping[str, Any], errors: list[str]
) -> None:
    if set(contract) != EXPECTED_TOP_LEVEL_FIELDS:
        errors.append("conformance_top_level_fields_must_be_exact")
    if contract.get("schema_version") != SCHEMA_VERSION:
        errors.append("invalid_schema_version")
    if contract.get("conformance_id") != CONFORMANCE_ID:
        errors.append("invalid_conformance_id")
    if contract.get("conformance_status") != "software_conformant_execution_blocked":
        errors.append("status_must_keep_execution_blocked")
    if contract.get("evidence_class") != "SOFTWARE_CONFORMANCE":
        errors.append("invalid_evidence_class")
    if (
        contract.get("claim_classification")
        != "metadata_and_synthetic_conformance_not_neural_measurement"
        or contract.get("scientific_claim_ready") is not False
    ):
        errors.append("claim_boundary_must_be_explicit")
    _validate_parent(contract.get("parent_consumer_binding"), errors)
    _validate_stage(contract.get("stage_scope"), errors)
    _validate_producer(contract.get("producer_reference_binding"), errors)
    _validate_runner(contract.get("roster_runner_contract"), errors)
    _validate_support(contract.get("formal_support_contract"), errors)
    _validate_topology(contract.get("topology_adapter_contract"), errors)
    _validate_metric_inputs(contract.get("formal_metric_input_binding"), errors)
    _validate_synthetic(contract.get("synthetic_conformance_binding"), errors)
    _validate_blockers(contract.get("remaining_execution_blockers"), errors)
    _validate_artifact_policy(contract.get("artifact_policy"), errors)


def _validate_parent(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, Mapping)
        or value.get("binding_id") != BINDING_ID
        or value.get("binding_canonical_sha256") != BINDING_CANONICAL_SHA256
        or value.get("reviewed_binding_commit") != PARENT_BINDING_COMMIT
    ):
        errors.append("parent_binding_lineage_must_be_exact")


def _validate_stage(value: object, errors: list[str]) -> None:
    false_fields = (
        "prompt_materialization_authorized",
        "model_load_authorized",
        "model_weight_access_authorized",
        "activation_access_authorized",
        "shortcut_training_authorized",
        "calibration_access_authorized",
        "primary_evaluation_authorized",
        "replication_authorized",
        "atlas_admission_authorized",
    )
    if (
        not isinstance(value, Mapping)
        or value.get("slice_id") != "roster_runner_and_support_conformance"
        or value.get("contract_only") is not True
        or value.get("metadata_manifest_emission_authorized") is not True
        or value.get("synthetic_adapter_conformance_authorized") is not True
        or any(value.get(field) is not False for field in false_fields)
        or value.get("next_artifact")
        != "prompt_generator_snapshot_and_prior_role_attestations"
    ):
        errors.append("stage_scope_must_remain_metadata_and_synthetic_only")


def _validate_producer(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, Mapping)
        or value.get("repository") != "InvariantDynamics/neural-geometry"
        or value.get("reviewed_commit") != NEURAL_GEOMETRY_COMMIT
        or value.get("formal_metric_protocol_canonical_sha256")
        != FORMAL_METRIC_PROTOCOL_SHA256
        or value.get("formal_metric_source_sha256") != FORMAL_METRIC_SOURCE_SHA256
        or value.get("topology_reference_source_sha256")
        != TOPOLOGY_REFERENCE_SOURCE_SHA256
        or value.get("topology_reference_alignment_role")
        != "synthetic_conformance_pattern_only_not_knn_adapter_implementation"
        or value.get("runtime_dependency_created") is not False
    ):
        errors.append("producer_reference_must_be_exact_and_static")


def _validate_runner(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, Mapping)
        or value.get("runner_id") != "ngcr_metadata_roster_support_runner_v0_1"
        or value.get("input") != "validated_consumer_binding_only"
        or value.get("output") != "metadata_only_support_manifest"
        or value.get("destination_policy") != "outside_git_absent_or_empty_directory"
        or value.get("deterministic_reconstruction") is not True
        or value.get("prompt_or_token_generation") is not False
        or value.get("model_import_or_access") is not False
        or value.get("measurement_calculation") is not False
        or not isinstance(value.get("support_manifest_canonical_sha256"), str)
    ):
        errors.append("roster_runner_must_be_deterministic_and_payload_free")


def _validate_support(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, Mapping)
        or value.get("example_id_format")
        != "ngcr_v0_1_group_{group_index:03d}_example_{example_index:02d}"
        or value.get("pair_id_format")
        != "ngcr_v0_1_group_{group_index:03d}_pair_{left:02d}_{right:02d}"
        or value.get("pair_order")
        != "group_index_then_left_index_then_right_index_ascending"
        or value.get("pair_membership")
        != "all_unordered_pairs_strictly_within_one_group"
        or value.get("pair_weighting") != "uniform"
        or value.get("cross_group_pairs") is not False
        or value.get("cross_role_pairs") is not False
        or value.get("scale_fit_support") != "METRIC_SCALE_FIT_only"
        or tuple(value.get("evaluation_supports", ())) != EVALUATION_ROLES
        or value.get("local_radius_rule")
        != "quantile_0_10_of_positive_intrinsic_distances_on_METRIC_SCALE_FIT"
        or value.get("quantile_method") != "linear_type7_zero_based"
        or value.get("zero_intrinsic_pairs_in_evaluation") != "included"
        or not isinstance(value.get("support_identity_summary"), Mapping)
    ):
        errors.append("formal_support_semantics_must_be_exact")


def _validate_topology(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, Mapping)
        or value.get("adapter_id") != "knn10_component_and_edge_preservation_v0_1"
        or value.get("support") != "each_evaluation_group_independently"
        or value.get("node_count_per_group") != 16
        or value.get("neighbor_count") != 10
        or value.get("self_neighbor") is not False
        or value.get("neighbor_order") != "distance_ascending_then_example_index"
        or value.get("edge_direction") != "directed_for_neighbor_jaccard"
        or value.get("component_graph") != "undirected_union_of_directed_knn_edges"
        or value.get("group_component_rule") != "intrinsic_count_equals_frame_count"
        or value.get("aggregate_neighbor_jaccard") != "mean_over_all_role_nodes"
        or value.get("minimum_mean_neighbor_jaccard") != 0.80
        or value.get("role_pass_rule")
        != "all_group_component_rules_pass_and_role_mean_neighbor_jaccard_at_least_0_80"
        or value.get("missing_nonfinite_or_asymmetric_input") != "fail_closed"
        or value.get("actual_topology_result_id") is not None
        or value.get("actual_topology_result_canonical_sha256") is not None
    ):
        errors.append("topology_adapter_semantics_must_be_exact_and_result_unbound")


def _validate_metric_inputs(value: object, errors: list[str]) -> None:
    required = (
        "expected_distances",
        "observed_distances",
        "evaluation_pair_ids",
        "evaluation_support_id",
        "scale_policy",
        "scale_calibration_id",
        "calibration_pair_ids",
        "calibration_expected_distances",
        "calibration_observed_distances",
        "coverage_observed_support",
        "coverage_declared_support",
        "coverage_method",
        "coverage_support_id",
        "stability_observed_distance_sets",
        "stability_frame_ids",
        "stability_manifest_id",
        "topology_preserved",
        "topology_adapter_id",
        "topology_result_id",
        "topology_result_sha256",
        "local_radius",
    )
    unbound = (
        "guidance_vectors",
        "guidance_source_ids",
        "guidance_manifest_id",
        "guidance_orientation_rule",
    )
    alias = value.get("base_frame_alias") if isinstance(value, Mapping) else None
    observer = (
        value.get("observer_frame_argument") if isinstance(value, Mapping) else None
    )
    expected_observer_fields = {
        "system": (
            "EleutherAI/pythia-410m-deduped@c4fc8d586d62df497f1f9b69d66d3ca419992d3e"
        ),
        "state": "layer12_final_nonpadding_token_residual_vector",
        "projection": "training_only_standardized_pca64_v0_1",
        "intrinsic_distance_metric": "euclidean_l2",
        "intrinsic_distance_unit": "raw_float64_layer12_residual_coordinate",
        "frame_distance_metric": "euclidean_l2",
        "frame_distance_unit": "pca64_float64_coordinate",
    }
    if (
        not isinstance(value, Mapping)
        or tuple(value.get("bound_formal_v1_fields", ())) != required
        or tuple(value.get("unbound_formal_v1_fields", ())) != unbound
        or value.get("scale_policy") != "disjoint_calibration_support"
        or value.get("calibration_support_id")
        != "ngcr_v0_1_metric_scale_fit_pair_support"
        or tuple(value.get("stability_frame_ids", ())) != STABILITY_FRAME_IDS
        or not isinstance(alias, Mapping)
        or alias.get("consumer_frame_id") != "training_only_standardized_pca64_v0_1"
        or alias.get("producer_required_frame_id") != "base"
        or not isinstance(observer, Mapping)
        or observer.get("bound_fields") != expected_observer_fields
        or tuple(observer.get("unbound_fields", ())) != ("guidance_coordinate_frame",)
        or observer.get("status")
        != "partially_bound_guidance_coordinate_frame_blocks_builder"
        or value.get("guidance_fields_disposition")
        != "LGDisc_v1_deferred_and_unbound_fields_block_monolithic_report_builder"
        or value.get("monolithic_formal_report_builder_authorized") is not False
        or value.get("formal_metric_values_computed") is not False
    ):
        errors.append("formal_metric_input_binding_must_match_producer_contract")


def _validate_synthetic(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, Mapping)
        or value.get("fixture_count") != 2
        or tuple(value.get("fixture_ids", ()))
        != ("identity_preserving", "node_relabeling_destructive")
        or value.get("expected_overall_pass") is not True
        or value.get("claim_classification")
        != "adapter_behavior_not_neural_topology_evidence"
        or value.get("actual_topology_result_bound") is not False
    ):
        errors.append("synthetic_conformance_must_not_bind_neural_topology")


def _validate_blockers(value: object, errors: list[str]) -> None:
    required = (
        "model_snapshot_byte_attestation_unbound",
        "prior_consumed_role_disposition_unbound",
        "prompt_generator_and_materialized_roster_conformance_absent",
        "actual_topology_attestation_unbound",
        "consumer_model_runner_implementation_absent",
        "precalibration_analysis_spec_absent",
    )
    if (
        not isinstance(value, Mapping)
        or tuple(value.get("blockers", ())) != required
        or value.get("all_must_be_resolved_by_hash_bound_successors") is not True
        or value.get("model_or_measurement_execution_authorized") is not False
        or value.get("scientific_claim_ready") is not False
    ):
        errors.append("execution_blockers_must_remain_explicit")


def _validate_artifact_policy(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, Mapping)
        or value.get("git_tracked_outputs")
        != "contract_validator_tests_and_documentation_only"
        or value.get("generated_manifest_destination")
        != "outside_git_absent_or_empty_directory"
        or value.get("raw_prompts_token_ids_activations_logits_or_model_outputs_in_git")
        is not False
        or value.get("negative_conformance_cases_preserved") is not True
        or value.get("runtime_dependency_on_neural_geometry") is not False
    ):
        errors.append("artifact_policy_must_remain_payload_free")


def _reject_prohibited_payload_fields(
    payload: Mapping[str, Any], errors: list[str]
) -> None:
    prohibited = {
        "prompt_text",
        "token_ids",
        "activation_values",
        "hidden_states",
        "logits",
        "model_outputs",
        "calibration_measurements",
        "primary_measurements",
        "replication_measurements",
        "metric_values",
        "atlas_entry",
    }
    if prohibited.intersection(name.lower() for name in _iter_field_names(payload)):
        errors.append("conformance_contains_prohibited_payload_or_measurement_fields")


def _iter_field_names(value: object) -> Iterable[str]:
    if isinstance(value, Mapping):
        for key, nested in value.items():
            yield str(key)
            yield from _iter_field_names(nested)
    elif isinstance(value, list):
        for nested in value:
            yield from _iter_field_names(nested)


def _ensure_external_empty_destination(output_dir: Path) -> Path:
    repo_root = Path(__file__).resolve().parents[3]
    resolved = output_dir.resolve()
    if resolved == repo_root or repo_root in resolved.parents:
        raise ValueError("generated support manifests must remain outside git")
    if resolved.exists() and any(resolved.iterdir()):
        raise ValueError("output directory must be absent or empty")
    resolved.mkdir(parents=True, exist_ok=True)
    return resolved


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        description="Validate and optionally emit metadata-only NGCR supports.",
    )
    parser.add_argument("--contract", type=Path, required=True)
    parser.add_argument("--binding", type=Path, required=True)
    parser.add_argument("--bridge", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path)
    args = parser.parse_args(argv)
    try:
        contract = load_json_object(args.contract)
        binding = load_json_object(args.binding)
        bridge = load_json_object(args.bridge)
        validation = validate_roster_support_conformance_v0_1(
            contract,
            binding,
            bridge,
        )
        if validation["valid"] and args.output_dir is not None:
            destination = _ensure_external_empty_destination(args.output_dir)
            support = build_support_manifest()
            synthetic = build_synthetic_topology_conformance()
            (destination / "support-manifest.json").write_text(
                json.dumps(support, indent=2, sort_keys=True) + "\n"
            )
            (destination / "synthetic-topology-conformance.json").write_text(
                json.dumps(synthetic, indent=2, sort_keys=True) + "\n"
            )
            validation["emitted_output_dir"] = str(destination)
    except (
        AttributeError,
        IndexError,
        KeyError,
        OSError,
        TypeError,
        ValueError,
        json.JSONDecodeError,
    ) as error:
        validation = {
            "schema_version": (
                "so.neural_geometry_reducibility_roster_support_conformance_validation.v0.1"
            ),
            "conformance_id": None,
            "evidence_class": "SOFTWARE_CONFORMANCE_VALIDATION",
            "claim_classification": "contract_validation_not_neural_measurement",
            "valid": False,
            "errors": [f"load_or_validation_error:{error}"],
            "prompt_materialization_authorized": False,
            "model_or_measurement_execution_authorized": False,
            "actual_topology_result_bound": False,
            "scientific_claim_ready": False,
        }
    print(json.dumps(validation, indent=2, sort_keys=True))
    if not validation["valid"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

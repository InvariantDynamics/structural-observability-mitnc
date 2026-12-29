"""Fail-closed validation for the Neural Geometry consumer binding v0.1."""

from __future__ import annotations

import argparse
import json
from collections.abc import Iterable, Mapping
from pathlib import Path
from typing import Any

from ps_suite.eca_reducibility_protocol import (
    canonical_json_sha256,
    load_json_object,
)
from ps_suite.neural_geometry_reducibility_protocol_v0_1 import (
    PROTOCOL_CANONICAL_SHA256 as BRIDGE_CANONICAL_SHA256,
)
from ps_suite.neural_geometry_reducibility_protocol_v0_1 import (
    PROTOCOL_ID as BRIDGE_PROTOCOL_ID,
)
from ps_suite.neural_geometry_reducibility_protocol_v0_1 import (
    validate_neural_geometry_reducibility_protocol_v0_1,
)

SCHEMA_VERSION = "so.neural_geometry_reducibility_consumer_binding.v0.1"
BINDING_ID = "pythia410m_layer12_to24_pca64_ridge_v0_1"
BINDING_CANONICAL_SHA256 = (
    "680a3f3238a23f09ecabff352fca7f9cc8b7ca24595b7747f81e96f99897922b"
)
CONSUMER_BASE_COMMIT = "c8cebbbf229902ba3c805806a8aaa5fc96f4b3aa"
NEURAL_GEOMETRY_COMMIT = "603b236552482479463f246892e0b538be06afd1"
MODEL_REVISION = "c4fc8d586d62df497f1f9b69d66d3ca419992d3e"
MODEL_REGISTRY_CANONICAL_SHA256 = (
    "d9bd80ebc2b38b23bdcab6f6e69eeb4b1f9b58a9ecfd7094b37729cb12d00595"
)
FORMAL_METRIC_CANONICAL_SHA256 = (
    "de241a2a32e0799ea6e9555e82d4a607a6e19d2035f7bc82bf88596c4cb5fbe1"
)
MODEL_CONFIG_SHA256 = "d4c11e84a59c8af4d88446bba53b718f7aef740daa070ded08fd6a9a3aca4fc6"
ROSTER_CANONICAL_SHA256 = (
    "4a44429878b33a35325856eeeb2d0628455189ad1d37a3ca96e77ba3a4b98251"
)
ASSIGNMENT_CANONICAL_SHA256 = (
    "242dd2dc99a6bc052cb19a9fbcfe99ca4c69c7d0c4a0d97c227c356f62065630"
)
TEMPLATE_CANONICAL_SHA256 = (
    "1f5b3ba181ec71b0e437b155a011ee4e4a8a2115b7aec940ead148dd61747a09"
)
SEED_CANONICAL_SHA256 = (
    "d5d3ee4f425cad9c4363c3d8b5f71a6b994ae8206f1bb6c76a1ce2bcfe87dda6"
)
ROLE_HASHES = {
    "METRIC_TRAINING": "d71b15acef69224af544d104f933b6690d2e61e06e9c06dfb06eb69408498c56",
    "CALIBRATION": "60527e4e20e64969c2f21499af4bd3a62ce7aea453ab7af5c64b2bac8af9553f",
    "PRIMARY_EVALUATION": "a5084655066820ce1093d703d7a4d105a9bce52e1508849ba452f6b12d6250bc",
    "REPLICATION": "45aa6f145d9fcd38a2064f20259d3cf375aa7655c75f2bffe2b383da45b3274d",
}
SUBPARTITION_HASHES = {
    "FRAME_FIT": "b3ae6cb6c3690d55adaa0b1fda02b9096cfae28d33c70e6a162251225669f106",
    "SHORTCUT_FIT": "11fc1fb5d2fd9b29e9f50974934efc29b428ac88ea64e91324451ca7bb3a35f8",
    "METRIC_SCALE_FIT": "39ba28f9d038c1c8f9781865d1d597be2e8047d8f932d56fd455a4e5d72b918c",
}
DOMAINS = (
    "weekday_offset",
    "month_offset",
    "letter_offset",
    "modular_integer",
)
EXPECTED_TOP_LEVEL_FIELDS = {
    "schema_version",
    "binding_id",
    "binding_status",
    "claim_classification",
    "scientific_claim_ready",
    "parent_bridge_binding",
    "stage_scope",
    "producer_contract_binding",
    "expected_model_binding",
    "continuation_boundary",
    "query_binding",
    "observer_frame_binding",
    "candidate_algorithm_binding",
    "metadata_roster_binding",
    "formal_metric_support_binding",
    "baseline_and_control_binding",
    "cost_binding",
    "analysis_binding",
    "execution_blockers",
    "artifact_and_ontology_policy",
}


def build_metadata_roster() -> list[dict[str, Any]]:
    """Reconstruct the exact metadata-only roster without prompt materialization."""

    rows: list[dict[str, Any]] = []
    for index in range(100):
        if index < 60:
            role = "METRIC_TRAINING"
            if index < 30:
                subpartition = "FRAME_FIT"
            elif index < 50:
                subpartition = "SHORTCUT_FIT"
            else:
                subpartition = "METRIC_SCALE_FIT"
        elif index < 75:
            role, subpartition = "CALIBRATION", None
        elif index < 90:
            role, subpartition = "PRIMARY_EVALUATION", None
        else:
            role, subpartition = "REPLICATION", None
        rows.append(
            {
                "group_id": f"ngcr_v0_1_group_{index:03d}",
                "role": role,
                "training_subpartition": subpartition,
                "domain_family": DOMAINS[index % len(DOMAINS)],
                "template_id": (f"ngcr_v0_1_{role.lower()}_template_{index:03d}"),
                "semantic_seed": 880000 + index,
                "template_seed": 990000 + index,
                "control_seed": 770000 + index,
                "examples_per_group": 16,
                "matched_condition_set_id": f"ngcr_v0_1_matched_{index:03d}",
            }
        )
    return rows


def validate_neural_geometry_reducibility_consumer_binding_v0_1(
    binding: Mapping[str, Any],
    bridge: Mapping[str, Any],
) -> dict[str, Any]:
    """Validate one exact design binding while keeping execution blocked."""

    errors: list[str] = []
    if set(binding) != EXPECTED_TOP_LEVEL_FIELDS:
        errors.append("binding_top_level_fields_must_be_exact")
    if binding.get("schema_version") != SCHEMA_VERSION:
        errors.append("invalid_schema_version")
    if binding.get("binding_id") != BINDING_ID:
        errors.append("invalid_binding_id")
    if binding.get("binding_status") != "frozen_design_execution_blocked":
        errors.append("binding_status_must_remain_execution_blocked")
    if (
        binding.get("claim_classification")
        != "consumer_design_contract_not_neural_measurement_or_reducibility_evidence"
    ):
        errors.append("invalid_claim_classification")
    if binding.get("scientific_claim_ready") is not False:
        errors.append("scientific_claim_ready_must_be_false")

    roster_hashes: dict[str, Any] = {}
    try:
        bridge_validation = validate_neural_geometry_reducibility_protocol_v0_1(bridge)
        if not bridge_validation["valid"]:
            errors.append("parent_bridge_must_validate")
        _validate_parent(binding.get("parent_bridge_binding"), bridge, errors)
        _validate_stage(binding.get("stage_scope"), errors)
        _validate_producer(binding.get("producer_contract_binding"), errors)
        _validate_model(binding.get("expected_model_binding"), errors)
        _validate_continuation(binding.get("continuation_boundary"), errors)
        _validate_query(binding.get("query_binding"), errors)
        _validate_frame(binding.get("observer_frame_binding"), errors)
        _validate_candidate(binding.get("candidate_algorithm_binding"), errors)
        roster_hashes = _validate_roster(binding.get("metadata_roster_binding"), errors)
        _validate_metric_support(binding.get("formal_metric_support_binding"), errors)
        _validate_baselines(binding.get("baseline_and_control_binding"), errors)
        _validate_cost(binding.get("cost_binding"), errors)
        _validate_analysis(binding.get("analysis_binding"), errors)
        _validate_blockers(binding.get("execution_blockers"), errors)
        _validate_artifact_policy(binding.get("artifact_and_ontology_policy"), errors)
        _reject_payload_and_result_fields(binding, errors)
    except (AttributeError, IndexError, KeyError, TypeError, ValueError):
        errors.append("binding_structure_must_fail_closed")

    binding_sha256 = canonical_json_sha256(binding)
    if binding_sha256 != BINDING_CANONICAL_SHA256:
        errors.append("binding_canonical_sha256_mismatch")

    return {
        "schema_version": (
            "so.neural_geometry_reducibility_consumer_binding_validation.v0.1"
        ),
        "binding_id": binding.get("binding_id"),
        "claim_classification": "consumer_binding_validation_not_measurement_evidence",
        "valid": not errors,
        "errors": errors,
        "binding_canonical_sha256": binding_sha256,
        "expected_binding_canonical_sha256": BINDING_CANONICAL_SHA256,
        "parent_bridge_canonical_sha256": canonical_json_sha256(bridge),
        "metadata_roster_hashes": roster_hashes,
        "roster_and_generator_validation_eligible": not errors,
        "prompt_materialization_authorized": False,
        "model_or_measurement_execution_authorized": False,
        "scientific_claim_ready": False,
    }


def _validate_parent(
    value: object,
    bridge: Mapping[str, Any],
    errors: list[str],
) -> None:
    if (
        not isinstance(value, Mapping)
        or value.get("protocol_id") != BRIDGE_PROTOCOL_ID
        or value.get("protocol_canonical_sha256") != BRIDGE_CANONICAL_SHA256
        or canonical_json_sha256(bridge) != BRIDGE_CANONICAL_SHA256
        or value.get("consumer_repository")
        != "InvariantDynamics/structural-observability"
        or value.get("reviewed_consumer_base_commit") != CONSUMER_BASE_COMMIT
    ):
        errors.append("parent_bridge_and_consumer_lineage_must_be_exact")


def _validate_stage(value: object, errors: list[str]) -> None:
    false_authorities = (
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
        or value.get("slice_id")
        != "neural_geometry_reducibility_consumer_design_binding"
        or value.get("contract_only") is not True
        or value.get("metadata_roster_reconstruction_authorized") is not True
        or value.get("roster_and_generator_validation_eligible") is not True
        or any(value.get(field) is not False for field in false_authorities)
        or value.get("next_artifact") != "roster_runner_and_support_conformance"
    ):
        errors.append("stage_scope_must_allow_metadata_only_and_block_execution")


def _validate_producer(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, Mapping)
        or value.get("repository") != "InvariantDynamics/neural-geometry"
        or value.get("reviewed_commit") != NEURAL_GEOMETRY_COMMIT
        or value.get("model_registry_path")
        != "protocols/models/small_causal_lms_v0.json"
        or value.get("model_registry_id") != "small_causal_lms_v0"
        or value.get("model_registry_canonical_sha256")
        != MODEL_REGISTRY_CANONICAL_SHA256
        or value.get("formal_metric_protocol_id")
        != "sno_formal_metrics_v1_reference_contract"
        or value.get("formal_metric_protocol_canonical_sha256")
        != FORMAL_METRIC_CANONICAL_SHA256
        or value.get("runtime_dependency_created") is not False
    ):
        errors.append("producer_contract_binding_must_be_exact_and_decoupled")


def _validate_model(value: object, errors: list[str]) -> None:
    attestation = (
        value.get("snapshot_byte_attestation") if isinstance(value, Mapping) else None
    )
    if (
        not isinstance(value, Mapping)
        or value.get("model_key") != "pythia410m"
        or value.get("model_id") != "EleutherAI/pythia-410m-deduped"
        or value.get("model_revision") != MODEL_REVISION
        or value.get("tokenizer_revision") != MODEL_REVISION
        or value.get("model_family") != "gpt_neox"
        or value.get("config_sha256") != MODEL_CONFIG_SHA256
        or value.get("config_metadata_only_read") is not True
        or value.get("hidden_state_tensor_count") != 25
        or value.get("hidden_width") != 1024
        or value.get("transformer_block_count") != 24
        or value.get("tokenizer_class") != "GPTNeoXTokenizer"
        or value.get("maximum_sequence_length") != 64
        or value.get("evaluation_mode") is not True
        or value.get("gradient_tracking") is not False
        or value.get("dropout_policy") != "disabled_by_eval_mode"
        or value.get("dtype") != "float32"
        or value.get("device_class") != "cpu"
        or value.get("backend") != "pytorch_eager"
        or value.get("batch_size") != 1
        or value.get("use_cache") is not False
        or value.get("deterministic_algorithms_required") is not True
        or not isinstance(attestation, Mapping)
        or attestation.get("status") != "required_unbound_execution_blocker"
        or attestation.get("attestation_canonical_sha256") is not None
        or attestation.get("weight_digest_claim_authorized") is not False
    ):
        errors.append("expected_model_identity_must_be_exact_without_attestation_claim")


def _validate_continuation(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, Mapping)
        or value.get("source_layer_index") != 12
        or value.get("target_layer_index") != 24
        or value.get("replay_block_start_inclusive") != 12
        or value.get("replay_block_end_exclusive") != 24
        or value.get("final_layer_norm_included") is not True
        or value.get("source_hook_semantics")
        != "complete_sequence_state_after_block_11_before_block_12"
        or value.get("target_hook_semantics")
        != "complete_sequence_state_after_block_23_and_final_layer_norm"
        or value.get("final_token_rule") != "attention_mask_sum_minus_one_per_example"
        or value.get("direct_replay_state_max_absolute_error_tolerance") != 0.0001
        or value.get("baseline_private_state_available_to_shortcut") is not False
        or value.get("target_available_to_shortcut_or_frame_fit") is not False
        or "complete_source_layer_sequence_state"
        not in value.get("baseline_private_state", ())
        or tuple(value.get("observer_visible_state", ()))
        != (
            "source_layer_final_nonpadding_token_activation",
            "frozen_token_position_metadata",
            "frozen_frame_parameters",
        )
    ):
        errors.append("continuation_query_boundary_must_be_exact_and_leak_free")


def _validate_query(value: object, errors: list[str]) -> None:
    thresholds = value.get("claim_thresholds") if isinstance(value, Mapping) else None
    if (
        not isinstance(value, Mapping)
        or value.get("query_family")
        != "predict_final_layer_final_token_residual_vector"
        or value.get("evaluation_distribution_id")
        != "ngcr_synthetic_balanced_four_domain_v0_1"
        or value.get("horizon_blocks") != 12
        or value.get("target_vector_dimension") != 1024
        or value.get("error_metric") != "per_example_relative_l2_error"
        or value.get("error_formula") != "l2(prediction-target)/max(l2(target),1e-12)"
        or not isinstance(thresholds, Mapping)
        or thresholds.get("maximum_macro_mean_relative_l2_error") != 0.15
        or thresholds.get("maximum_pooled_q95_relative_l2_error") != 0.3
        or thresholds.get("minimum_coverage") != 1.0
        or value.get("claim_threshold_calibration") != "forbidden"
        or value.get("abstention_policy") != "no_abstention_full_coverage_required"
        or value.get("nonfinite_value_policy") != "fail_closed"
    ):
        errors.append("query_identity_thresholds_and_coverage_must_be_exact")


def _validate_frame(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, Mapping)
        or value.get("frame_id") != "training_only_standardized_pca64_v0_1"
        or value.get("frame_class") != "deterministic_standardize_then_pca"
        or value.get("input_dimension") != 1024
        or value.get("output_dimension") != 64
        or value.get("hidden_dimension_count") != 960
        or value.get("fit_support") != "FRAME_FIT_only"
        or value.get("standardization_policy")
        != "coordinate_mean_and_population_std_from_FRAME_FIT_with_1e-12_floor"
        or value.get("svd_dtype") != "float64"
        or value.get("frame_seed") != 64001
        or value.get("frame_parameters_locked_before_calibration") is not True
        or value.get("geometry_scores_available_to_fit_or_selection") is not False
    ):
        errors.append("observer_frame_binding_must_be_exact_and_training_only")


def _validate_candidate(value: object, errors: list[str]) -> None:
    expected_grid = (
        0.000001,
        0.00001,
        0.0001,
        0.001,
        0.01,
        0.1,
        1.0,
        10.0,
        100.0,
    )
    if (
        not isinstance(value, Mapping)
        or value.get("candidate_id") != "pca64_multioutput_affine_ridge_v0_1"
        or value.get("algorithm_class") != "deterministic_multioutput_affine_ridge"
        or value.get("algorithm_class_count") != 1
        or value.get("input_dimension") != 64
        or value.get("output_dimension") != 1024
        or value.get("trainable_parameter_count") != 66560
        or value.get("fit_support") != "SHORTCUT_FIT_only"
        or value.get("selection_support") != "CALIBRATION_only"
        or tuple(value.get("ridge_lambda_grid", ())) != expected_grid
        or value.get("selection_objective")
        != "minimum_calibration_macro_mean_relative_l2_error"
        or value.get("tie_break_rule")
        != "largest_lambda_then_lexicographic_candidate_id"
        or value.get("fit_seed") != 65001
        or value.get("post_calibration_refit") is not False
        or value.get("primary_or_replication_feedback") != "forbidden"
    ):
        errors.append("one_bounded_candidate_and_selection_policy_required")


def _validate_roster(value: object, errors: list[str]) -> dict[str, Any]:
    rows = build_metadata_roster()
    assignments = [
        {key: row[key] for key in ("group_id", "role", "training_subpartition")}
        for row in rows
    ]
    templates = [{key: row[key] for key in ("group_id", "template_id")} for row in rows]
    seeds = [
        {
            key: row[key]
            for key in (
                "group_id",
                "semantic_seed",
                "template_seed",
                "control_seed",
            )
        }
        for row in rows
    ]
    calculated = {
        "ordered_roster_canonical_sha256": canonical_json_sha256(rows),
        "assignment_canonical_sha256": canonical_json_sha256(assignments),
        "template_roster_canonical_sha256": canonical_json_sha256(templates),
        "seed_roster_canonical_sha256": canonical_json_sha256(seeds),
        "role_canonical_sha256": {
            role: canonical_json_sha256([row for row in rows if row["role"] == role])
            for role in ROLE_HASHES
        },
        "training_subpartition_canonical_sha256": {
            subpartition: canonical_json_sha256(
                [row for row in rows if row["training_subpartition"] == subpartition]
            )
            for subpartition in SUBPARTITION_HASHES
        },
    }
    prior = (
        value.get("prior_consumed_role_disposition")
        if isinstance(value, Mapping)
        else None
    )
    subpartitions = (
        value.get("training_subpartition_ranges", ())
        if isinstance(value, Mapping)
        else ()
    )
    supplied_subpartition_hashes = {
        item.get("subpartition"): item.get("canonical_sha256")
        for item in subpartitions
        if isinstance(item, Mapping)
    }
    if (
        not isinstance(value, Mapping)
        or value.get("group_count") != 100
        or value.get("examples_per_group") != 16
        or value.get("expected_prompt_count") != 1600
        or tuple(value.get("domain_cycle", ())) != DOMAINS
        or value.get("ordered_roster_canonical_sha256") != ROSTER_CANONICAL_SHA256
        or value.get("assignment_canonical_sha256") != ASSIGNMENT_CANONICAL_SHA256
        or value.get("template_roster_canonical_sha256") != TEMPLATE_CANONICAL_SHA256
        or value.get("seed_roster_canonical_sha256") != SEED_CANONICAL_SHA256
        or value.get("role_canonical_sha256") != ROLE_HASHES
        or supplied_subpartition_hashes != SUBPARTITION_HASHES
        or calculated["ordered_roster_canonical_sha256"] != ROSTER_CANONICAL_SHA256
        or calculated["assignment_canonical_sha256"] != ASSIGNMENT_CANONICAL_SHA256
        or calculated["template_roster_canonical_sha256"] != TEMPLATE_CANONICAL_SHA256
        or calculated["seed_roster_canonical_sha256"] != SEED_CANONICAL_SHA256
        or calculated["role_canonical_sha256"] != ROLE_HASHES
        or calculated["training_subpartition_canonical_sha256"] != SUBPARTITION_HASHES
        or value.get("cross_role_template_overlap") != "zero_by_construction"
        or value.get("cross_role_group_overlap") != "zero_by_construction"
        or value.get("cross_role_seed_overlap") != "zero_by_construction"
        or value.get("matched_conditions_remain_with_group") is not True
        or value.get("prompt_text_or_token_ids_in_binding") is not False
        or not isinstance(prior, Mapping)
        or prior.get("status") != "required_unbound_execution_blocker"
        or prior.get("artifact_canonical_sha256") is not None
        or prior.get("self_attestation_sufficient") is not False
    ):
        errors.append("metadata_roster_must_reconstruct_exactly_and_keep_reuse_blocked")
    return calculated


def _validate_metric_support(value: object, errors: list[str]) -> None:
    lgd = value.get("LGD_v1") if isinstance(value, Mapping) else None
    so = value.get("SO_v1") if isinstance(value, Mapping) else None
    if (
        not isinstance(value, Mapping)
        or value.get("intrinsic_object")
        != "source_layer_12_final_token_residual_vector_in_1024d"
        or value.get("frame_object")
        != "standardized_pca64_projection_of_the_same_source_vector"
        or value.get("distance_pair_support")
        != "all_unordered_within_group_pairs_uniformly_weighted_and_never_crossing_group_or_role"
        or value.get("scale_fit_support")
        != "METRIC_SCALE_FIT_only_disjoint_from_every_evaluation_role"
        or tuple(value.get("evaluation_supports", ()))
        != ("CALIBRATION", "PRIMARY_EVALUATION", "REPLICATION")
        or value.get("PSE_v1_status") != "required_after_support_conformance"
        or value.get("PS_v1_status") != "required_after_support_conformance"
        or not isinstance(lgd, Mapping)
        or lgd.get("local_radius_rule")
        != "quantile_0_10_of_positive_intrinsic_distances_on_METRIC_SCALE_FIT"
        or lgd.get("zero_distance_pairs_included") is not True
        or not isinstance(so, Mapping)
        or so.get("status") != "required_but_topology_result_unbound_execution_blocker"
        or so.get("coverage_declared_mass")
        != "all_frozen_examples_in_each_separately_evaluated_role"
        or so.get("coverage_observed_mass")
        != "finite_valid_records_with_exact_membership_in_that_same_role"
        or len(so.get("stability_frame_set", ())) != 3
        or so.get("topology_adapter_id") != "knn10_component_and_edge_preservation_v0_1"
        or so.get("topology_result_id") is not None
        or so.get("topology_result_canonical_sha256") is not None
        or value.get("LGDisc_v1_status")
        != "deferred_no_multiple_oriented_guidance_source_contract"
        or value.get("OME_status") != "deferred_unbound_no_formal_v1_contract"
        or value.get("formal_metric_values_are_shortcut_gate_thresholds") is not False
        or value.get("formal_metric_validity_claim_authorized") is not False
    ):
        errors.append("formal_metric_supports_must_be_explicit_and_unbound_parts_block")


def _validate_baselines(value: object, errors: list[str]) -> None:
    predictive = (
        value.get("predictive_baselines") if isinstance(value, Mapping) else None
    )
    controls = value.get("negative_controls") if isinstance(value, Mapping) else None
    attribution = (
        value.get("geometry_attribution_gate") if isinstance(value, Mapping) else None
    )
    if (
        not isinstance(value, Mapping)
        or not isinstance(predictive, list)
        or [item.get("baseline_id") for item in predictive]
        != [
            "training_target_mean_v0_1",
            "fixed_raw_coordinate_subset64_affine_ridge_v0_1",
        ]
        or predictive[1].get("feature_dimension") != 64
        or predictive[1].get("trainable_parameter_count") != 66560
        or predictive[1].get("training_budget") != "identical_ridge_grid_and_solver"
        or not isinstance(controls, list)
        or [item.get("control_id") for item in controls]
        != [
            "shuffled_training_targets_v0_1",
            "per_example_coordinate_permutation_v0_1",
            "independent_gaussian_no_geometry_64d_v0_1",
        ]
        or any(
            item.get("predictor_access_to_transform_seed") is not False
            for item in controls
        )
        or any(
            item.get("capacity_policy") != "identical_to_candidate" for item in controls
        )
        or any(
            item.get("expected_decision") != "must_fail_fidelity_gate"
            for item in controls
        )
        or not isinstance(attribution, Mapping)
        or attribution.get("candidate_minus_raw_error_maximum") != -0.02
        or attribution.get("capacity_match_required") is not True
        or attribution.get("separate_from_shortcut_admission") is not True
        or value.get("failed_control_action")
        != "preserve_failure_and_block_atlas_entry"
    ):
        errors.append("baselines_controls_and_capacity_match_must_be_exact")


def _validate_cost(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, Mapping)
        or value.get("conditional_boundary") != "shared_complete_layer12_sequence_state"
        or value.get("primary_cost_unit") != "wall_time_seconds"
        or tuple(value.get("required_profiles", ()))
        != ("cold_start_fully_burdened", "warm_recurring")
        or value.get("primary_profile") != "warm_recurring"
        or value.get("amortization_query_count") != 10000
        or tuple(value.get("required_components", ()))
        != (
            "baseline_execution",
            "baseline_verification",
            "frame_construction",
            "shortcut_training",
            "shortcut_inference",
            "shortcut_verification",
        )
        or value.get("timer") != "time_perf_counter_ns"
        or value.get("process_count") != 1
        or value.get("torch_thread_count") != 1
        or value.get("minimum_warmups") != 5
        or value.get("minimum_paired_repeats") != 51
        or value.get("cross_unit_scalarization") != "forbidden"
        or value.get("minimum_crg") != 0.0
        or value.get("positive_lower_paired_crg_interval_required") is not True
        or value.get("hidden_or_unreported_amortization") != "forbidden"
    ):
        errors.append("cost_components_timing_and_amortization_must_be_exact")


def _validate_analysis(value: object, errors: list[str]) -> None:
    forbidden_selection = {
        "query",
        "layer_pair",
        "frame_class",
        "algorithm_class",
        "claim_threshold",
        "cost_unit",
        "amortization_query_count",
        "control_expected_decision",
    }
    if (
        not isinstance(value, Mapping)
        or value.get("confirmatory_endpoint_count") != 1
        or value.get("claim_thresholds_locked_before_any_access") is not True
        or value.get("calibration_may_select")
        != "one_ridge_lambda_from_frozen_grid_only"
        or set(value.get("calibration_may_not_select", ())) != forbidden_selection
        or value.get("independent_resampling_unit") != "leakage_group"
        or value.get("interval_method") != "paired_percentile_bootstrap"
        or tuple(value.get("interval_quantiles", ())) != (0.025, 0.975)
        or value.get("bootstrap_resamples") != 10000
        or value.get("bootstrap_seed") != 70001
        or value.get("primary_and_replication_pass_independently") is not True
        or value.get("primary_replication_pooling") != "forbidden"
        or value.get("replication_open_before_passing_primary") is not False
        or value.get("tie_or_nonfinite_decision") != "fail_closed"
    ):
        errors.append("analysis_threshold_and_replication_policy_must_be_exact")


def _validate_blockers(value: object, errors: list[str]) -> None:
    runner = (
        value.get("consumer_runner_contract") if isinstance(value, Mapping) else None
    )
    required_blockers = (
        "model_snapshot_byte_attestation_unbound",
        "prior_consumed_role_disposition_unbound",
        "prompt_roster_and_generator_conformance_absent",
        "formal_metric_support_and_topology_attestation_absent",
        "consumer_runner_implementation_absent",
        "precalibration_analysis_spec_absent",
    )
    if (
        not isinstance(value, Mapping)
        or value.get("all_must_be_resolved_in_hash_bound_successor_artifacts")
        is not True
        or tuple(value.get("blockers", ())) != required_blockers
        or not isinstance(runner, Mapping)
        or runner.get("required_runner_id") != "ngcr_pythia410m_pca64_ridge_runner_v0_1"
        or runner.get("reviewed_implementation_commit") is not None
        or runner.get("implementation_source_sha256") is not None
        or runner.get("status") != "required_unbound_execution_blocker"
        or value.get("model_or_measurement_execution_authorized") is not False
        or value.get("scientific_claim_ready") is not False
    ):
        errors.append("execution_blockers_must_remain_explicit_and_unresolved")


def _validate_artifact_policy(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, Mapping)
        or value.get("generated_payload_location")
        != "outside_git_absent_or_empty_destination"
        or value.get("raw_activations_logits_prompts_token_ids_or_model_outputs_in_git")
        is not False
        or value.get("negative_results_preserved") is not True
        or value.get("binding_contains_measurement_results") is not False
        or value.get("classification")
        != "proposed_methodological_consumer_binding_not_ontological_framework"
        or value.get("system_and_observer_bounded") is not True
        or value.get("observation_relational_and_non_global") is not True
        or value.get("projection_surface_and_hidden_dimensions_declared") is not True
        or value.get("frame_is_not_the_system") is not True
        or value.get(
            "navigation_intervention_mechanism_transfer_scaling_or_safety_claims"
        )
        != "not_invoked"
    ):
        errors.append("artifact_and_ontology_policy_must_remain_bounded")


def _reject_payload_and_result_fields(
    payload: Mapping[str, Any],
    errors: list[str],
) -> None:
    prohibited = {
        "result",
        "results",
        "metric_value",
        "metric_values",
        "crg_value",
        "shortcut_gain",
        "atlas_entry",
        "activation_values",
        "hidden_states",
        "logits",
        "model_outputs",
        "prompt_text",
        "token_ids",
        "calibration_measurements",
        "primary_measurements",
        "replication_measurements",
    }
    if prohibited.intersection(name.lower() for name in _iter_field_names(payload)):
        errors.append("binding_contains_prohibited_payload_or_result_fields")


def _iter_field_names(value: object) -> Iterable[str]:
    if isinstance(value, Mapping):
        for key, nested in value.items():
            yield str(key)
            yield from _iter_field_names(nested)
    elif isinstance(value, list):
        for nested in value:
            yield from _iter_field_names(nested)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        description="Validate the Neural Geometry consumer binding v0.1.",
    )
    parser.add_argument("--binding", type=Path, required=True)
    parser.add_argument("--bridge", type=Path, required=True)
    args = parser.parse_args(argv)

    try:
        binding = load_json_object(args.binding)
        bridge = load_json_object(args.bridge)
        validation = validate_neural_geometry_reducibility_consumer_binding_v0_1(
            binding,
            bridge,
        )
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
                "so.neural_geometry_reducibility_consumer_binding_validation.v0.1"
            ),
            "binding_id": None,
            "claim_classification": (
                "consumer_binding_validation_not_measurement_evidence"
            ),
            "valid": False,
            "errors": [f"load_or_validation_error:{error}"],
            "binding_canonical_sha256": None,
            "expected_binding_canonical_sha256": BINDING_CANONICAL_SHA256,
            "parent_bridge_canonical_sha256": None,
            "metadata_roster_hashes": {},
            "roster_and_generator_validation_eligible": False,
            "prompt_materialization_authorized": False,
            "model_or_measurement_execution_authorized": False,
            "scientific_claim_ready": False,
        }

    print(json.dumps(validation, indent=2, sort_keys=True))
    if not validation["valid"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

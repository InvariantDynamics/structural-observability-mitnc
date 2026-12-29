"""Fail-closed validation for the Neural Geometry reducibility bridge v0.1."""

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

SCHEMA_VERSION = "so.neural_geometry_reducibility_bridge_protocol.v0.1"
PROTOCOL_ID = "neural_geometry_reducibility_bridge_v0_1"
PROTOCOL_CANONICAL_SHA256 = (
    "54a13045aa4338efb8be9914cd93bba8641e321bbedd1bdc51be2727e72004b6"
)
STRUCTURAL_OBSERVABILITY_BASE_COMMIT = "2fa9981092d19f9f850c5d12810b36c69523696a"
NEURAL_GEOMETRY_REVIEWED_COMMIT = "603b236552482479463f246892e0b538be06afd1"
FORMAL_METRIC_PROTOCOL_SHA256 = (
    "de241a2a32e0799ea6e9555e82d4a607a6e19d2035f7bc82bf88596c4cb5fbe1"
)
KNOWN_GEOMETRY_PROTOCOL_SHA256 = (
    "e1bcfbca779a8a6461f2b436e93691a8f9b050526e894b7da33047b3f73e1d70"
)
SPLIT_ROLES = (
    "METRIC_TRAINING",
    "CALIBRATION",
    "PRIMARY_EVALUATION",
    "REPLICATION",
)
TRAINING_SUBPARTITIONS = (
    "FRAME_FIT",
    "SHORTCUT_FIT",
    "METRIC_SCALE_FIT",
)
REQUIRED_FORMAL_METRICS = ("PSE_v1", "PS_v1", "SO_v1", "LGD_v1")
OPTIONAL_FORMAL_METRICS = ("LGDisc_v1",)
REQUIRED_COST_COMPONENTS = (
    "baseline_execution",
    "baseline_verification",
    "frame_construction",
    "shortcut_training",
    "shortcut_inference",
    "shortcut_verification",
)
ORDERED_ARTIFACTS = (
    "consumer_binding",
    "roster_and_generator_validation",
    "precalibration_analysis_spec",
    "calibration_lock",
    "primary_evaluation",
    "replication_evaluation",
)
EXPECTED_TOP_LEVEL_FIELDS = {
    "schema_version",
    "protocol_id",
    "claim_classification",
    "scientific_claim_ready",
    "stage_scope",
    "goal",
    "boundary",
    "non_goals",
    "source_bindings",
    "hypotheses",
    "measured_object",
    "query_contract",
    "observer_frame_contract",
    "shortcut_contract",
    "baseline_and_comparator_contract",
    "metric_crosswalk",
    "split_contract",
    "leakage_firewall",
    "cost_policy",
    "analysis_policy",
    "admission_gate",
    "artifact_lineage_policy",
    "artifact_policy",
    "prior_evidence_firewall",
    "ontology_compliance",
}


def validate_neural_geometry_reducibility_protocol_v0_1(
    payload: Mapping[str, Any],
) -> dict[str, Any]:
    """Validate the exact, result-free bridge preregistration."""

    errors: list[str] = []
    if set(payload) != EXPECTED_TOP_LEVEL_FIELDS:
        errors.append("protocol_top_level_fields_must_be_exact")
    if payload.get("schema_version") != SCHEMA_VERSION:
        errors.append("invalid_schema_version")
    if payload.get("protocol_id") != PROTOCOL_ID:
        errors.append("invalid_protocol_id")
    if (
        payload.get("claim_classification")
        != "contract_only_not_neural_measurement_or_reducibility_evidence"
    ):
        errors.append("invalid_claim_classification")
    if payload.get("scientific_claim_ready") is not False:
        errors.append("scientific_claim_ready_must_be_false")

    _validate_stage_scope(payload.get("stage_scope"), errors)
    _validate_source_bindings(payload.get("source_bindings"), errors)
    _validate_hypotheses(payload.get("hypotheses"), errors)
    _validate_measured_object(payload.get("measured_object"), errors)
    _validate_query(payload.get("query_contract"), errors)
    _validate_observer_frame(payload.get("observer_frame_contract"), errors)
    _validate_shortcut(payload.get("shortcut_contract"), errors)
    _validate_baselines(
        payload.get("baseline_and_comparator_contract"),
        errors,
    )
    _validate_metric_crosswalk(payload.get("metric_crosswalk"), errors)
    _validate_splits(payload.get("split_contract"), errors)
    _validate_leakage(payload.get("leakage_firewall"), errors)
    _validate_cost(payload.get("cost_policy"), errors)
    _validate_analysis(payload.get("analysis_policy"), errors)
    _validate_gate(payload.get("admission_gate"), errors)
    _validate_lineage(payload.get("artifact_lineage_policy"), errors)
    _validate_artifacts(payload.get("artifact_policy"), errors)
    _validate_prior_evidence(payload.get("prior_evidence_firewall"), errors)
    _validate_ontology(payload.get("ontology_compliance"), errors)
    _reject_result_fields(payload, errors)

    protocol_sha256 = canonical_json_sha256(payload)
    if protocol_sha256 != PROTOCOL_CANONICAL_SHA256:
        errors.append("protocol_canonical_sha256_mismatch")

    return {
        "schema_version": (
            "so.neural_geometry_reducibility_bridge_protocol_validation.v0.1"
        ),
        "protocol_id": payload.get("protocol_id"),
        "claim_classification": "contract_validation_not_measurement_evidence",
        "valid": not errors,
        "errors": errors,
        "protocol_canonical_sha256": protocol_sha256,
        "expected_protocol_canonical_sha256": PROTOCOL_CANONICAL_SHA256,
        "scientific_claim_ready": False,
        "model_or_measurement_execution_authorized": False,
    }


def _validate_stage_scope(value: object, errors: list[str]) -> None:
    authorization_fields = (
        "model_load_authorized",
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
        != "neural_geometry_reducibility_bridge_preregistration"
        or value.get("contract_only") is not True
        or value.get("next_artifact") != "consumer_binding"
        or any(value.get(field) is not False for field in authorization_fields)
    ):
        errors.append("stage_scope_must_remain_contract_only")


def _validate_source_bindings(value: object, errors: list[str]) -> None:
    if not isinstance(value, Mapping):
        errors.append("source_bindings_must_be_exact")
        return
    structural = value.get("structural_observability")
    neural = value.get("neural_geometry")
    if (
        not isinstance(structural, Mapping)
        or structural.get("reviewed_base_commit")
        != STRUCTURAL_OBSERVABILITY_BASE_COMMIT
        or structural.get("formal_contract_file_sha256")
        != "f50fbafb2022a9cdafefd8decb26a42ecc2c291a3ca83648272249b395565ec9"
        or structural.get("canonical_decision_file_sha256")
        != "2faaf9fb7ab690f1fee75feb1410781890f8fe0257f02705a52c35c0cd9a7512"
        or not isinstance(neural, Mapping)
        or neural.get("reviewed_commit") != NEURAL_GEOMETRY_REVIEWED_COMMIT
        or neural.get("formal_metric_protocol_id")
        != "sno_formal_metrics_v1_reference_contract"
        or neural.get("formal_metric_protocol_canonical_sha256")
        != FORMAL_METRIC_PROTOCOL_SHA256
        or neural.get("known_geometry_protocol_id")
        != "known_geometry_measurement_protocol_v1"
        or neural.get("known_geometry_protocol_canonical_sha256")
        != KNOWN_GEOMETRY_PROTOCOL_SHA256
        or neural.get("alignment_scope")
        != "metric_semantics_governance_and_provenance_only"
        or neural.get("runtime_dependency") is not False
    ):
        errors.append("source_bindings_must_be_exact")


def _validate_hypotheses(value: object, errors: list[str]) -> None:
    ids = (
        tuple(item.get("hypothesis_id") for item in value)
        if isinstance(value, list) and all(isinstance(item, Mapping) for item in value)
        else ()
    )
    kinds = (
        tuple(item.get("kind") for item in value)
        if isinstance(value, list) and all(isinstance(item, Mapping) for item in value)
        else ()
    )
    if ids != ("H_NG_CR_1", "H_NG_CR_2", "H_NG_CR_3") or kinds != (
        "confirmatory_shortcut",
        "descriptive_geometry_context",
        "conditional_geometry_attribution",
    ):
        errors.append("hypotheses_must_be_exact_and_ordered")


def _validate_measured_object(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, Mapping)
        or value.get("system")
        != "frozen_deterministic_transformer_continuation_from_complete_source_layer_sequence_state"
        or value.get("state")
        != "complete_source_layer_residual_stream_sequence_with_one_frozen_final_nonpadding_token_selection_rule"
        or value.get("observer")
        != "bounded_frame_adapter_receiving_only_the_declared_source_layer_final_token_activation_and_frozen_metadata"
        or value.get("query_family")
        != "predict_final_layer_final_token_residual_vector"
        or value.get("horizon") != "final_layer_index_minus_source_layer_index"
        or value.get("evaluation_unit") != "leakage_group_not_prompt_row"
        or any(
            value.get(field) is not True
            for field in (
                "system_snapshot_identity_required",
                "source_and_target_layer_identity_required",
                "token_selection_rule_required",
                "query_vector_order_and_units_required",
            )
        )
    ):
        errors.append("measured_object_must_be_explicit_and_bounded")


def _validate_query(value: object, errors: list[str]) -> None:
    equality_fields = (
        "baseline_and_shortcut_same_query",
        "baseline_and_shortcut_same_evaluation_cases",
        "baseline_and_shortcut_same_error_metric",
        "baseline_and_shortcut_same_tolerance",
        "baseline_and_shortcut_same_coverage_rule",
    )
    required_binding = (
        "query_id",
        "source_layer_id",
        "target_layer_or_output_id",
        "token_selection_rule",
        "residual_vector_dimension",
        "residual_vector_coordinate_order",
        "residual_vector_unit",
        "error_metric",
        "tolerance",
        "minimum_coverage",
    )
    if (
        not isinstance(value, Mapping)
        or any(value.get(field) is not True for field in equality_fields)
        or value.get("baseline_target")
        != "final_layer_final_token_residual_vector_from_direct_continuation_of_the_complete_source_sequence_state"
        or value.get("shortcut_target")
        != "prediction_of_the_identical_final_layer_final_token_residual_vector"
        or tuple(value.get("consumer_binding_must_freeze", ())) != required_binding
        or value.get("query_change_after_training_access") != "forbidden"
    ):
        errors.append("query_identity_and_consumer_binding_must_be_exact")


def _validate_observer_frame(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, Mapping)
        or tuple(value.get("allowed_inputs", ()))
        != (
            "source_layer_final_token_activation",
            "frozen_token_position_metadata",
            "frozen_frame_parameters",
        )
        or tuple(value.get("forbidden_inputs", ()))
        != (
            "target_layer_activation",
            "downstream_logits_or_outputs",
            "scoring_target",
            "split_role",
            "expected_control_decision",
            "primary_or_replication_metrics",
        )
        or value.get("frame_fit_support") != "METRIC_TRAINING_only"
        or value.get("frame_parameters_locked_before_calibration") is not True
        or value.get("projection_surface_and_hidden_dimensions_required") is not True
        or value.get("frame_is_not_the_system") is not True
    ):
        errors.append("observer_frame_firewall_must_be_exact")


def _validate_shortcut(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, Mapping)
        or value.get("one_candidate_algorithm_class_per_consumer_binding") is not True
        or value.get(
            "candidate_algorithm_and_hyperparameter_grid_frozen_before_training_access"
        )
        is not True
        or value.get("fit_support") != "METRIC_TRAINING_only"
        or value.get("selection_support") != "CALIBRATION_only"
        or value.get("refit_after_calibration") is not False
        or value.get("primary_or_replication_feedback") != "forbidden"
        or value.get("posthoc_algorithm_class_expansion") != "new_protocol_required"
    ):
        errors.append("shortcut_selection_and_refit_boundary_must_be_exact")


def _validate_baselines(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, Mapping)
        or value.get("cost_baseline")
        != "full_direct_continuation_from_the_same_source_state_to_the_same_query"
        or value.get("instrument_check")
        != "direct_replay_must_match_the_frozen_model_continuation_before_cost_comparison"
        or tuple(value.get("required_predictive_baselines", ()))
        != (
            "training_target_mean",
            "capacity_matched_raw_coordinate_surrogate",
        )
        or tuple(value.get("required_negative_controls", ()))
        != (
            "shuffled_training_targets",
            "per_example_coordinate_permutation",
            "independent_gaussian_no_geometry_same_dimension_and_capacity",
        )
        or value.get("failed_negative_control_action")
        != "preserve_failure_and_block_atlas_entry"
        or value.get("raw_coordinate_success_interpretation")
        != "possible_neural_shortcut_without_geometry_specific_attribution"
    ):
        errors.append("baseline_and_control_contract_must_be_exact")


def _validate_metric_crosswalk(value: object, errors: list[str]) -> None:
    crg = value.get("crg") if isinstance(value, Mapping) else None
    if (
        not isinstance(value, Mapping)
        or not isinstance(crg, Mapping)
        or crg.get("owner") != "structural_observability"
        or crg.get("not_a_geometry_metric") is not True
        or tuple(value.get("required_neural_geometry_context", ()))
        != REQUIRED_FORMAL_METRICS
        or tuple(value.get("optional_neural_geometry_context", ()))
        != OPTIONAL_FORMAL_METRICS
        or value.get("formal_metric_directions")
        != {
            "PSE_v1": "lower_is_better",
            "PS_v1": "higher_is_better",
            "SO_v1": "higher_is_better",
            "LGD_v1": "lower_is_better",
            "LGDisc_v1": "lower_is_better",
        }
        or value.get("formal_metric_protocol")
        != "sno_formal_metrics_v1_reference_contract"
        or value.get("metric_values_must_validate_under_formal_v1") is not True
        or value.get("formal_metric_validity_claim_authorized") is not False
        or value.get("metric_thresholds_for_shortcut_admission") != "none"
        or value.get("metric_relation")
        != "co_reported_descriptors_not_proxies_causes_or_substitutes_for_CRG"
        or value.get("OME_status") != "deferred_unbound_no_formal_v1_contract"
    ):
        errors.append("metric_crosswalk_must_preserve_semantic_separation")


def _validate_splits(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, Mapping)
        or tuple(value.get("roles", ())) != SPLIT_ROLES
        or value.get("assignment_unit") != "leakage_group"
        or tuple(value.get("metric_training_subpartitions", ()))
        != TRAINING_SUBPARTITIONS
        or value.get("subpartition_overlap") != "zero"
        or value.get("cross_role_prompt_overlap") != "zero"
        or value.get("cross_role_template_overlap") != "zero"
        or value.get("cross_role_group_overlap") != "zero"
        or value.get("cross_role_seed_overlap") != "zero"
        or value.get("matched_conditions_remain_with_group") is not True
        or value.get("primary_and_replication_reported_separately") is not True
        or value.get("primary_replication_pooling") != "forbidden"
        or value.get("consumer_binding_must_freeze_group_roster_and_assignment_hashes")
        is not True
        or value.get("consumer_binding_must_attest_no_reuse_of_prior_consumed_roles")
        is not True
    ):
        errors.append("split_and_group_isolation_must_be_exact")


def _validate_leakage(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, Mapping)
        or value.get("normalization_fit") != "METRIC_TRAINING_only"
        or value.get("frame_fit") != "METRIC_TRAINING_only"
        or value.get("shortcut_fit") != "METRIC_TRAINING_only"
        or value.get("hyperparameter_and_threshold_selection") != "CALIBRATION_only"
        or value.get("target_available_to_observer_or_frame_builder") is not False
        or value.get("geometry_scores_available_to_candidate_fit_or_selection")
        is not False
        or value.get("evaluation_rows_available_during_fit") is not False
        or value.get("calibration_feedback_after_lock") != "forbidden"
        or value.get("primary_feedback_into_upstream_artifacts") != "forbidden"
        or value.get("replication_feedback_into_upstream_artifacts") != "forbidden"
        or value.get("replication_open_before_passing_primary") is not False
        or value.get(
            "past_G4_or_other_consumed_measurements_can_satisfy_new_primary_or_replication"
        )
        is not False
    ):
        errors.append("leakage_firewall_must_be_exact")


def _validate_cost(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, Mapping)
        or value.get("conditional_query_boundary")
        != "costs_begin_at_the_shared_source_layer_state"
        or value.get("upstream_source_state_generation")
        != "common_cost_excluded_from_conditional_CRG_or_included_equally_in_a_separate_end_to_end_profile"
        or tuple(value.get("required_cost_components", ())) != REQUIRED_COST_COMPONENTS
        or tuple(value.get("required_profiles", ()))
        != ("cold_start_fully_burdened", "warm_recurring")
        or value.get("amortization_query_count_frozen_in_consumer_binding") is not True
        or value.get("cost_units_are_separate_trials") is not True
        or value.get("cross_unit_scalarization") != "forbidden"
        or tuple(value.get("allowed_cost_units", ()))
        != ("wall_time_seconds", "cpu_seconds", "flop_estimate", "joules")
        or value.get("primary_cost_unit_must_be_frozen_in_consumer_binding") is not True
        or value.get("paired_timing_order") != "alternating"
        or value.get("minimum_warmups") != 5
        or value.get("minimum_paired_repeats") != 51
        or value.get("architecture_independent_complexity_claim") != "forbidden"
    ):
        errors.append("cost_boundary_and_profiles_must_be_exact")


def _validate_analysis(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, Mapping)
        or value.get("analysis_spec_required_before_calibration_access") is not True
        or value.get("calibration_lock_required_before_primary_access") is not True
        or value.get("passing_primary_required_before_replication_access") is not True
        or value.get("independent_resampling_unit") != "leakage_group"
        or value.get("prompt_row_resampling") != "forbidden"
        or value.get(
            "multiplicity_policy_required_for_multiple_queries_layers_or_cost_units"
        )
        is not True
        or value.get("all_prespecified_queries_and_failures_reported") is not True
        or value.get("tie_break_and_abstention_rules_required") is not True
        or value.get("no_observed_shortcut_interpretation")
        != "tested_candidate_failed_within_declared_scope_not_computational_irreducibility"
    ):
        errors.append("analysis_and_ordered_access_policy_must_be_exact")


def _validate_gate(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, Mapping)
        or value.get("gate_id") != "neural_geometry_reducibility_bridge_v0_1_gate"
        or value.get("required_trial_status") != "supported_reducibility"
        or value.get("primary_and_replication_must_pass_independently") is not True
        or value.get("baseline_instrument_check_required") is not True
        or value.get("fidelity_and_coverage_required_before_crg") is not True
        or value.get("primary_cost_unit_crg_must_exceed_frozen_minimum") is not True
        or value.get("positive_lower_paired_crg_interval_required") is not True
        or value.get("all_required_negative_controls_must_pass") is not True
        or value.get("complete_cost_measurement_required") is not True
        or value.get("formal_v1_metric_records_required_but_not_shortcut_gating")
        is not True
        or value.get(
            "geometry_specific_attribution_requires_separate_comparator_advantage_gate"
        )
        is not True
        or value.get("scientific_claim_ready") is not False
        or value.get("failure_action")
        != "preserve_failure_and_stop_without_posthoc_refit_or_scope_widening"
    ):
        errors.append("admission_gate_must_be_exact_and_non_upgrading")


def _validate_lineage(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, Mapping)
        or tuple(value.get("ordered_artifacts", ())) != ORDERED_ARTIFACTS
        or value.get("each_artifact_binds_all_prior_ids_and_canonical_sha256")
        is not True
        or value.get("missing_or_mismatched_binding") != "fail_closed"
        or value.get(
            "execution_requires_separate_explicit_authorization_at_each_consuming_stage"
        )
        is not True
    ):
        errors.append("artifact_lineage_and_authority_must_be_exact")


def _validate_artifacts(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, Mapping)
        or value.get("generated_payload_location") != "outside_git"
        or value.get("protocol_contains_measurement_results") is not False
        or value.get("raw_activations_logits_prompts_or_model_outputs_in_git")
        is not False
        or value.get("report_destination_state") != "absent_or_empty"
        or value.get("aggregate_and_metadata_only_git_policy") is not True
        or value.get("negative_results_preserved") is not True
        or value.get("model_snapshot_and_source_artifact_hashes_required") is not True
    ):
        errors.append("artifact_policy_must_be_payload_free_and_fail_closed")


def _validate_prior_evidence(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, Mapping)
        or value.get("prior_neural_shortcut_or_geometry_results")
        != "design_context_only"
        or value.get(
            "prior_results_can_set_new_thresholds_or_select_new_primary_queries"
        )
        is not False
        or value.get("prior_consumed_primary_or_replication_groups_reusable")
        is not False
        or value.get("retrospective_relabeling_as_bridge_confirmation") != "forbidden"
    ):
        errors.append("prior_evidence_firewall_must_be_exact")


def _validate_ontology(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, Mapping)
        or value.get("classification")
        != "proposed_methodological_bridge_not_ontological_framework"
        or value.get("system_and_observer_bounded") is not True
        or value.get("observation_relational_and_non_global") is not True
        or value.get("projection_surface_and_hidden_dimensions_required") is not True
        or value.get("field_manifold_curvature_claims") != "not_invoked_by_CRG_trial"
        or value.get("navigation_and_intervention") != "not_invoked"
        or value.get("failure_and_non_claim_boundaries_required") is not True
    ):
        errors.append("ontology_boundary_must_remain_methodological")


def _reject_result_fields(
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
        "shortcut_gain_log",
        "atlas_entry",
        "atlas_entries",
        "primary_measurements",
        "replication_measurements",
    }
    if prohibited.intersection(name.lower() for name in _iter_field_names(payload)):
        errors.append("protocol_contains_prohibited_result_fields")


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
        description="Validate the Neural Geometry reducibility bridge v0.1.",
    )
    parser.add_argument("--protocol", type=Path, required=True)
    args = parser.parse_args(argv)

    try:
        protocol = load_json_object(args.protocol)
        validation = validate_neural_geometry_reducibility_protocol_v0_1(protocol)
    except (OSError, ValueError, json.JSONDecodeError) as error:
        validation = {
            "schema_version": (
                "so.neural_geometry_reducibility_bridge_protocol_validation.v0.1"
            ),
            "protocol_id": None,
            "claim_classification": "contract_validation_not_measurement_evidence",
            "valid": False,
            "errors": [f"load_or_validation_error:{error}"],
            "protocol_canonical_sha256": None,
            "expected_protocol_canonical_sha256": PROTOCOL_CANONICAL_SHA256,
            "scientific_claim_ready": False,
            "model_or_measurement_execution_authorized": False,
        }

    print(json.dumps(validation, indent=2, sort_keys=True))
    if not validation["valid"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

"""Fail-closed validation for the ECA reducibility v0.3 preregistration."""

from __future__ import annotations

import argparse
import json
from collections.abc import Iterable, Mapping, Sequence
from pathlib import Path
from typing import Any

from ps_suite.eca_reducibility_protocol import (
    FORMAL_METRIC_PROTOCOL_SHA256,
    KNOWN_GEOMETRY_PROTOCOL_SHA256,
    SEED_NAMESPACES,
    SPLIT_ROLES,
    canonical_json_sha256,
    load_json_object,
)

SCHEMA_VERSION = "so.eca_reducibility_protocol.v0.3"
PROTOCOL_ID = "eca_reducibility_benchmark_v0_3"
RULES = (30, 90, 110)
CANDIDATE_RULE = 90
GUARDRAIL_RULES = (30, 110)
HORIZONS = (32, 64, 128, 256)
WIDTH = 521
REQUIRED_CONTROLS = (
    "single_shift_ablation",
    "permuted_frame",
    "independent_bernoulli_no_geometry",
    "replication_exact",
    "timing_interval_positive",
    "guardrail_rule_rejection",
)
ORDERED_ARTIFACT_SCHEMAS = (
    "so.eca_rule90_generator_validation.v0.3",
    "so.eca_rule90_analysis_spec.v0.3",
    "so.eca_rule90_calibration_lock.v0.3",
    "so.eca_rule90_held_out_execution.v0.3",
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
    "theory_basis",
    "hypotheses",
    "systems",
    "queries",
    "frame_and_algorithm",
    "split_policy",
    "seed_namespace_policy",
    "initial_state_realization_policy",
    "control_policy",
    "provenance_firewall",
    "precalibration_analysis_spec",
    "timing_policy",
    "cost_policy",
    "admission_gate",
    "artifact_lineage_policy",
    "artifact_policy",
    "neural_geometry_alignment",
}


def validate_eca_reducibility_protocol_v0_3(
    payload: Mapping[str, Any],
) -> dict[str, Any]:
    """Validate the frozen, result-free v0.3 protocol."""

    errors: list[str] = []
    if set(payload) != EXPECTED_TOP_LEVEL_FIELDS:
        errors.append("protocol_top_level_fields_must_be_exact")
    if payload.get("schema_version") != SCHEMA_VERSION:
        errors.append("invalid_schema_version")
    if payload.get("protocol_id") != PROTOCOL_ID:
        errors.append("invalid_protocol_id")
    if payload.get("claim_classification") != "contract_only_not_measurement_evidence":
        errors.append("invalid_claim_classification")
    if payload.get("scientific_claim_ready") is not False:
        errors.append("scientific_claim_ready_must_be_false")

    _validate_stage_scope(payload.get("stage_scope"), errors)
    _validate_theory_basis(payload.get("theory_basis"), errors)
    _validate_hypotheses(payload.get("hypotheses"), errors)
    _validate_systems(payload.get("systems"), errors)
    _validate_queries(payload.get("queries"), errors)
    _validate_algorithm(payload.get("frame_and_algorithm"), errors)
    _validate_splits(payload.get("split_policy"), errors)
    _validate_seed_policy(payload.get("seed_namespace_policy"), errors)
    _validate_initial_state_realization(
        payload.get("initial_state_realization_policy"),
        errors,
    )
    _validate_controls(payload.get("control_policy"), errors)
    _validate_firewall(payload.get("provenance_firewall"), errors)
    _validate_analysis_spec(payload.get("precalibration_analysis_spec"), errors)
    _validate_timing(payload.get("timing_policy"), errors)
    _validate_cost(payload.get("cost_policy"), errors)
    _validate_gate(payload.get("admission_gate"), errors)
    _validate_lineage(payload.get("artifact_lineage_policy"), errors)
    _validate_artifacts(payload.get("artifact_policy"), errors)
    _validate_neural_geometry_alignment(
        payload.get("neural_geometry_alignment"),
        errors,
    )
    _reject_result_fields(payload, errors)

    return {
        "schema_version": "so.eca_reducibility_protocol_validation.v0.3",
        "protocol_id": payload.get("protocol_id"),
        "claim_classification": "contract_validation_not_measurement_evidence",
        "valid": not errors,
        "errors": errors,
        "protocol_canonical_sha256": canonical_json_sha256(payload),
        "scientific_claim_ready": False,
        "measurement_execution_authorized": False,
    }


def _validate_stage_scope(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, dict)
        or value.get("slice_id") != "rule90_nonidentity_shortcut_preregistration"
        or value.get("contract_only") is not True
        or value.get("measurement_execution_authorized") is not False
        or value.get("calibration_read_authorized") is not False
        or value.get("primary_evaluation_authorized") is not False
        or value.get("replication_authorized") is not False
        or tuple(value.get("ordered_next_artifacts", ()))
        != ORDERED_ARTIFACT_SCHEMAS
    ):
        errors.append("stage_scope_must_remain_contract_only")


def _validate_theory_basis(value: object, errors: list[str]) -> None:
    references = value.get("primary_references") if isinstance(value, dict) else None
    dois = (
        tuple(item.get("doi") for item in references)
        if isinstance(references, list)
        and all(isinstance(item, dict) for item in references)
        else ()
    )
    if (
        not isinstance(value, dict)
        or value.get("candidate_rule") != CANDIDATE_RULE
        or value.get("algebraic_class")
        != "additive_linear_cellular_automaton_over_gf2"
        or value.get("one_step_operator")
        != "sigma_plus_sigma_inverse_over_gf2"
        or value.get("derivation_scope")
        != "Frobenius_identity_in_characteristic_two"
        or dois != ("10.1007/BF01223745", "10.1143/ptp/89.2.325")
    ):
        errors.append("rule90_theory_basis_must_be_exact")


def _validate_hypotheses(value: object, errors: list[str]) -> None:
    observed = (
        tuple(item.get("hypothesis_id") for item in value)
        if isinstance(value, list) and all(isinstance(item, dict) for item in value)
        else ()
    )
    if observed != (
        "H_ECA_R90_1",
        "H_ECA_R90_2",
        "H_ECA_R90_3",
        "H_ECA_R90_4",
    ):
        errors.append("hypotheses_must_be_exact_and_ordered")


def _validate_systems(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, dict)
        or value.get("family") != "elementary_cellular_automata"
        or tuple(value.get("rules", ())) != RULES
        or tuple(value.get("recognition_library", ())) != RULES
        or value.get("candidate_rule") != CANDIDATE_RULE
        or tuple(value.get("guardrail_rules", ())) != GUARDRAIL_RULES
        or value.get("out_of_library_decision") != "ABSTAIN"
        or value.get("width") != WIDTH
        or value.get("boundary_condition") != "periodic"
        or value.get("instances_per_seed") != 64
        or value.get("periodic_alias_guard")
        != "for_every_horizon_h_two_h_mod_width_must_be_nonzero"
    ):
        errors.append("eca_system_contract_must_be_exact")
    if any((2 * horizon) % WIDTH == 0 for horizon in HORIZONS):
        errors.append("periodic_width_aliases_declared_horizon")


def _validate_queries(value: object, errors: list[str]) -> None:
    if not isinstance(value, list) or len(value) != len(HORIZONS):
        errors.append("queries_must_be_exact_and_ordered")
        return
    observed: list[object] = []
    for query in value:
        if not isinstance(query, dict):
            errors.append("queries_must_be_exact_and_ordered")
            return
        horizon = query.get("horizon")
        observed.append(horizon)
        observable = query.get("observable")
        if (
            not isinstance(observable, dict)
            or observable.get("kind") != "binary_cell_state"
            or observable.get("spatial_scope") != "all_cells"
            or query.get("tolerance") != 0.0
            or query.get("error_metric") != "cell_error_rate"
            or query.get("query_id") != f"exact_state_h{horizon}"
        ):
            errors.append("query_contract_must_be_exact_state_zero_tolerance")
    if tuple(observed) != HORIZONS or any(
        not _is_power_of_two(horizon) for horizon in observed
    ):
        errors.append("queries_must_use_frozen_power_of_two_horizons")


def _validate_algorithm(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, dict)
        or value.get("frame_id") != "raw_identity"
        or value.get("frame_transform") != "identity"
        or value.get("algorithm_id") != "rule90_power_of_two_xor_shift_v0"
        or value.get("algorithm_class")
        != "declared_closed_form_algebraic_shortcut"
        or value.get("algorithm_selection")
        != "supplied_from_declared_rule_structure_not_discovered_from_evaluation_data"
        or value.get("applicable_rule") != CANDIDATE_RULE
        or tuple(value.get("applicable_horizons", ())) != HORIZONS
        or value.get("fitted_parameters") is not False
        or value.get("formula") != "roll(x,+h) XOR roll(x,-h)"
        or value.get("guardrail_application")
        != "apply_the_same_fixed_formula_without_rule_specific_tuning"
    ):
        errors.append("frame_and_algorithm_must_be_exact")


def _validate_splits(value: object, errors: list[str]) -> None:
    roles = value.get("roles") if isinstance(value, dict) else None
    if (
        not isinstance(value, dict)
        or value.get("assignment_unit") != "latent_fixture_instance"
        or value.get("cross_role_overlap_policy")
        != "zero_for_every_seed_namespace_and_latent_instance_id"
        or not isinstance(roles, list)
        or tuple(role.get("role") for role in roles if isinstance(role, dict))
        != SPLIT_ROLES
    ):
        errors.append("split_roles_must_be_exact_and_ordered")
        return

    observed_seeds: set[int] = set()
    prefixes: set[str] = set()
    for role in roles:
        if not isinstance(role, dict):
            errors.append("split_role_must_be_object")
            continue
        prefix = role.get("latent_instance_id_prefix")
        seeds = role.get("seeds")
        if not isinstance(prefix, str) or prefix in prefixes:
            errors.append("latent_instance_prefixes_must_be_unique")
        else:
            prefixes.add(prefix)
        if not isinstance(seeds, dict) or tuple(seeds) != SEED_NAMESPACES:
            errors.append("seed_namespaces_must_be_exact_and_ordered")
            continue
        for namespace in SEED_NAMESPACES:
            namespace_seeds = seeds.get(namespace)
            if (
                not isinstance(namespace_seeds, list)
                or len(namespace_seeds) != 2
                or not all(isinstance(seed, int) for seed in namespace_seeds)
            ):
                errors.append("each_seed_namespace_requires_two_integer_seeds")
                continue
            for seed in namespace_seeds:
                if seed in observed_seeds:
                    errors.append("cross_role_or_namespace_seed_overlap")
                observed_seeds.add(seed)


def _validate_seed_policy(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, dict)
        or tuple(value.get("namespaces", ())) != SEED_NAMESPACES
        or value.get("same_configuration_and_seed")
        != "byte_identical_semantic_payload"
        or value.get("different_latent_generation_seed")
        != "semantic_payload_sha256_must_change"
        or value.get("identifier_only_seed_effect") != "forbidden"
        or value.get("semantic_reproducibility_required") is not True
    ):
        errors.append("seed_namespace_policy_must_be_exact")


def _validate_initial_state_realization(
    value: object,
    errors: list[str],
) -> None:
    if (
        not isinstance(value, dict)
        or value.get("latent_generation") != "seeded_binary_state"
        or value.get("observation_noise")
        != "seeded_bit_flip_applied_before_system_realization"
        or value.get("observation_noise_probability") != 0.01
        or value.get("missingness")
        != "seeded_mask_applied_before_system_realization"
        or value.get("missingness_probability") != 0.01
        or value.get("missing_value_fill") != 0
        or value.get("realized_system_initial_state")
        != "post_nuisance_binary_state"
        or value.get("observer_receives")
        != "exact_realized_system_initial_state"
        or value.get("scoring_target")
        != "declared_rule_evolution_of_realized_system_initial_state"
        or value.get("pre_nuisance_latent_used_as_scoring_truth") is not False
        or value.get("partial_observation_claim") is not False
    ):
        errors.append("initial_state_realization_policy_must_be_exact")


def _validate_controls(value: object, errors: list[str]) -> None:
    controls = value.get("controls") if isinstance(value, dict) else None
    control_ids = (
        tuple(item.get("control_id") for item in controls)
        if isinstance(controls, list)
        and all(isinstance(item, dict) for item in controls)
        else ()
    )
    if (
        not isinstance(value, dict)
        or tuple(value.get("required_controls", ())) != REQUIRED_CONTROLS
        or control_ids != REQUIRED_CONTROLS[:3]
        or any(item.get("expected_decision") != "REJECT" for item in controls or ())
        or value.get(
            "same_latent_and_nuisance_instances_across_candidate_and_controls"
        )
        is not True
        or value.get("expected_decision_usage")
        != "posthoc_gate_comparison_only"
        or value.get("failed_controls") != "preserve_and_block_atlas_entry"
    ):
        errors.append("control_policy_must_be_exact")


def _validate_firewall(value: object, errors: list[str]) -> None:
    forbidden = (
        set(value.get("observer_adapter_forbidden_inputs", ()))
        if isinstance(value, dict)
        else set()
    )
    if (
        not isinstance(value, dict)
        or tuple(value.get("observer_adapter_allowed_inputs", ()))
        != (
            "observed_frame",
            "query_horizon",
            "periodic_width",
            "declared_algorithm_id",
        )
        or not {
            "latent_truth",
            "future_state",
            "scoring_target",
            "expected_control_decision",
            "primary_or_replication_metrics",
        }.issubset(forbidden)
        or value.get("scoring_feedback_to_observer_adapter") != "forbidden"
        or value.get("truth_consumption_by_observer_adapter") != "forbidden"
    ):
        errors.append("provenance_firewall_must_be_exact")


def _validate_analysis_spec(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, dict)
        or value.get("required_before_calibration_payload_read") is not True
        or value.get("calibration_results_allowed") is not False
        or value.get("required_binding")
        != "protocol_and_generator_validation_ids_and_canonical_sha256"
        or tuple(value.get("required_fields", ()))
        != (
            "fidelity_decision_rule",
            "timing_decision_rule",
            "paired_repeat_aggregation",
            "interval_method",
            "tie_break",
            "failure_rule",
            "independent_fidelity_unit",
            "timing_repeat_unit",
        )
        or value.get("posthoc_revision_after_calibration_access") != "forbidden"
    ):
        errors.append("precalibration_analysis_spec_must_be_exact")


def _validate_timing(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, dict)
        or value.get("clock") != "perf_counter"
        or value.get("warmup_runs") != 5
        or value.get("repeat_count") != 51
        or value.get("aggregation") != "median"
        or value.get("paired_baseline_and_shortcut_order")
        != "alternating_by_repeat"
        or value.get("interval_method") != "paired_repeat_empirical_quantile"
        or tuple(value.get("interval_quantiles", ())) != (0.025, 0.975)
        or value.get("minimum_log_gain") != 0.0
        or value.get("primary_and_replication_reported_separately") is not True
    ):
        errors.append("timing_policy_must_be_exact")


def _validate_cost(value: object, errors: list[str]) -> None:
    diagnostics = value.get("deterministic_diagnostics") if isinstance(value, dict) else None
    if (
        not isinstance(value, dict)
        or value.get("atlas_eligible_cost_unit") != "wall_clock_seconds"
        or value.get("construction_and_training_cost")
        != "zero_no_fitted_state_or_learned_parameters"
        or value.get("per_query_normalization") is not True
        or not isinstance(diagnostics, dict)
        or diagnostics.get("cross_operation_scalarization") != "forbidden"
        or value.get("architecture_independent_complexity_claim") != "forbidden"
    ):
        errors.append("cost_policy_must_be_exact")


def _validate_gate(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, dict)
        or value.get("gate_id") != "eca_v0_3_rule90_nonidentity_shortcut"
        or value.get("candidate_rule") != CANDIDATE_RULE
        or tuple(value.get("required_exact_horizons", ())) != HORIZONS
        or value.get("minimum_adjacent_positive_timing_horizons") != 3
        or value.get("primary_and_replication_must_pass_independently") is not True
        or value.get("candidate_fidelity") != "zero_cell_error"
        or value.get("required_control_decision") != "all_required_controls_pass"
        or value.get("guardrail_supported_entries_allowed") != 0
        or value.get("out_of_library_decision") != "ABSTAIN"
        or value.get("scientific_claim_ready") is not False
        or value.get("failure_action")
        != "preserve_failure_and_stop_without_posthoc_protocol_widening"
    ):
        errors.append("admission_gate_must_be_exact")


def _validate_lineage(value: object, errors: list[str]) -> None:
    chain = value.get("required_binding_chain") if isinstance(value, dict) else None
    if (
        not isinstance(value, dict)
        or value.get("missing_or_mismatched_binding") != "fail_closed"
        or not isinstance(chain, list)
        or tuple(
            item.get("artifact_schema") for item in chain if isinstance(item, dict)
        )
        != ORDERED_ARTIFACT_SCHEMAS
    ):
        errors.append("artifact_lineage_chain_must_be_exact")
        return
    expected = (
        ("protocol_id", "protocol_canonical_sha256"),
        (
            "protocol_id",
            "protocol_canonical_sha256",
            "generator_validation_id",
            "generator_validation_canonical_sha256",
        ),
        (
            "protocol_id",
            "protocol_canonical_sha256",
            "generator_validation_id",
            "generator_validation_canonical_sha256",
            "analysis_spec_id",
            "analysis_spec_canonical_sha256",
        ),
        (
            "protocol_id",
            "protocol_canonical_sha256",
            "generator_validation_id",
            "generator_validation_canonical_sha256",
            "analysis_spec_id",
            "analysis_spec_canonical_sha256",
            "calibration_lock_id",
            "calibration_lock_canonical_sha256",
        ),
    )
    observed = tuple(
        tuple(item.get("must_bind", ())) for item in chain if isinstance(item, dict)
    )
    if observed != expected:
        errors.append("artifact_lineage_bindings_must_be_exact")


def _validate_artifacts(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, dict)
        or value.get("generated_payload_location") != "outside_git"
        or value.get("protocol_contains_measurement_results") is not False
        or value.get("report_destination_state") != "absent_or_empty"
        or value.get("raw_latent_or_observed_states_written") is not False
        or value.get("negative_results_preserved") is not True
        or value.get("source_bindings") != "canonical_sha256_required"
        or tuple(value.get("future_execution_package_file_set", ()))
        != (
            "generator_validation.json",
            "analysis_spec.json",
            "calibration_lock.json",
            "held_out_report.json",
            "validation.json",
            "summary.md",
            "manifest.json",
        )
    ):
        errors.append("artifact_policy_must_be_exact")


def _validate_neural_geometry_alignment(
    value: object,
    errors: list[str],
) -> None:
    if (
        not isinstance(value, dict)
        or value.get("known_geometry_protocol_id")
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
        or value.get("runtime_dependency") is not False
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
        "held_out_measurements",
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


def _is_power_of_two(value: object) -> bool:
    return isinstance(value, int) and value > 0 and value & (value - 1) == 0


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--protocol", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        protocol = load_json_object(args.protocol)
        validation = validate_eca_reducibility_protocol_v0_3(protocol)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        validation = {
            "schema_version": "so.eca_reducibility_protocol_validation.v0.3",
            "protocol_id": None,
            "claim_classification": "contract_validation_not_measurement_evidence",
            "valid": False,
            "errors": [f"invalid_protocol_input:{exc}"],
            "protocol_canonical_sha256": None,
            "scientific_claim_ready": False,
            "measurement_execution_authorized": False,
        }
    print(json.dumps(validation, indent=2, sort_keys=True))
    raise SystemExit(0 if validation["valid"] else 1)


if __name__ == "__main__":
    main()

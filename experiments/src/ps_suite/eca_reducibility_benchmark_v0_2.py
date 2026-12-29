"""ECA v0.2 positive-control and timing-crossover calibration benchmark."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
import sys
from collections import Counter
from collections.abc import Mapping
from pathlib import Path
from time import get_clock_info, perf_counter
from typing import Any

import numpy as np
from ps_suite.eca_reducibility_benchmark import (
    SplitData,
    assert_path_outside_repo,
    build_split_data,
    fit_ridge,
    frame_features,
    predict_ridge,
    query_error,
    query_targets,
)
from ps_suite.eca_reducibility_protocol import (
    EXPECTED_OUTPUT_FILES,
    SPLIT_ROLES,
    load_json_object,
)
from ps_suite.eca_reducibility_protocol_v0_2 import (
    AMORTIZATION_QUERY_COUNTS,
    GUARDRAIL_RULES,
    PROTOCOL_ID,
    QUERY_IDS,
    RECOGNITION_LIBRARY,
    REQUIRED_CONTROLS,
    TIMING_COMPONENTS,
    validate_eca_reducibility_protocol_v0_2,
)
from ps_suite.reducibility import (
    ControlResult,
    CostModel,
    ReducibilityAtlasEntry,
    ReducibilityQuery,
    ShortcutTrial,
    TrialStatus,
)

REPORT_SCHEMA_VERSION = "so.eca_reducibility_benchmark_report.v0.2"
REPORT_CLAIM_CLASSIFICATION = (
    "synthetic_eca_positive_control_calibration_not_general_scientific_evidence"
)
VALIDATION_SCHEMA_VERSION = "so.eca_reducibility_benchmark_validation.v0.2"
MANIFEST_SCHEMA_VERSION = "so.eca_reducibility_benchmark_manifest.v0.2"
PACKAGE_VALIDATION_SCHEMA_VERSION = "so.eca_reducibility_package_validation.v0.2"
FRAME_ID = "raw_identity"


def build_benchmark_report(
    protocol: Mapping[str, Any],
) -> dict[str, Any]:
    """Execute the frozen v0.2 matrix and return a claim-bounded report."""

    validation = validate_eca_reducibility_protocol_v0_2(protocol)
    if not validation["valid"]:
        raise ValueError(
            "invalid ECA reducibility v0.2 protocol: " + ",".join(validation["errors"])
        )

    protocol_sha256 = validation["protocol_canonical_sha256"]
    systems = protocol["systems"]
    observation_policy = protocol["observation_policy"]
    split_specs = protocol["split_policy"]["roles"]
    splits = {
        role_spec["role"]: build_split_data(
            role_spec=role_spec,
            width=int(systems["width"]),
            instances_per_seed=int(systems["instances_per_seed"]),
            observation_noise_probability=float(
                observation_policy["observation_noise_bit_flip_probability"]
            ),
            missingness_probability=float(
                observation_policy["missingness_probability"]
            ),
        )
        for role_spec in split_specs
    }
    _assert_split_isolation(splits)

    frame_specs = {frame["frame_id"]: frame for frame in protocol["frames"]}
    results: list[dict[str, Any]] = []
    atlas_entries: list[dict[str, Any]] = []
    timing_profiles: list[dict[str, Any]] = []
    operation_count_diagnostics: list[dict[str, Any]] = []

    for rule in systems["rules"]:
        for query_spec in protocol["queries"]:
            condition = _prepare_condition(
                protocol=protocol,
                splits=splits,
                frame_specs=frame_specs,
                rule=int(rule),
                query_spec=query_spec,
            )
            timing_profile = _measure_condition(
                protocol=protocol,
                splits=splits,
                frame_spec=frame_specs[FRAME_ID],
                rule=int(rule),
                query_spec=query_spec,
            )
            timing_profiles.append(timing_profile)
            operation_count_diagnostics.append(
                _operation_count_diagnostic(
                    protocol=protocol,
                    splits=splits,
                    rule=int(rule),
                    query_spec=query_spec,
                )
            )
            condition_results = _build_condition_results(
                protocol=protocol,
                protocol_sha256=protocol_sha256,
                condition=condition,
                timing_profile=timing_profile,
                rule=int(rule),
                query_spec=query_spec,
            )
            for result in condition_results:
                results.append(result)
                trial = ShortcutTrial.from_record(result["trial"])
                if trial.assess() in {
                    TrialStatus.CANDIDATE_REDUCIBILITY,
                    TrialStatus.SUPPORTED_REDUCIBILITY,
                }:
                    entry = ReducibilityAtlasEntry.from_trial(
                        entry_id=result["result_id"],
                        trial=trial,
                        region_spec={
                            "rule": rule,
                            "width": systems["width"],
                            "boundary_condition": systems["boundary_condition"],
                            "amortization_queries": result["amortization_queries"],
                        },
                        validity_scope=(
                            "Synthetic ECA v0.2 positive-control calibration "
                            "under the bound host-relative timing protocol; "
                            "no neural or global irreducibility claim."
                        ),
                        evidence_artifact=(
                            f"benchmark_report.json#{result['result_id']}"
                        ),
                    )
                    atlas_entries.append(entry.to_record())

    calibration_gate = _assess_calibration_gate(
        results,
        protocol=protocol,
    )
    status_counts = Counter(result["assessment"] for result in results)
    report = {
        "schema_version": REPORT_SCHEMA_VERSION,
        "report_id": "eca_reducibility_benchmark_report_v0_2",
        "claim_classification": REPORT_CLAIM_CLASSIFICATION,
        "scientific_claim_ready": False,
        "protocol_binding": {
            "protocol_id": PROTOCOL_ID,
            "protocol_canonical_sha256": protocol_sha256,
        },
        "neural_geometry_alignment": dict(protocol["neural_geometry_alignment"]),
        "evidence_boundary": {
            "synthetic_only": True,
            "positive_control_calibration_only": True,
            "general_irreducibility_claim_authorized": False,
            "neural_geometry_validation_authorized": False,
            "raw_latent_or_observed_states_written": False,
            "raw_timing_component_samples_written": True,
            "negative_results_preserved": True,
        },
        "machine_metadata": _machine_metadata(),
        "split_summaries": [
            {
                "role": role,
                "sample_count": len(splits[role].latent_instance_ids),
                "latent_payload_sha256": splits[role].latent_payload_sha256,
                "observed_payload_sha256": splits[role].observed_payload_sha256,
            }
            for role in SPLIT_ROLES
        ],
        "out_of_library_check": {
            "rule": systems["out_of_library_rule"],
            "decision": "ABSTAIN",
            "executed": False,
        },
        "result_summary": {
            "trial_count": len(results),
            "atlas_entry_count": len(atlas_entries),
            "status_counts": dict(sorted(status_counts.items())),
        },
        "calibration_gate": calibration_gate,
        "timing_profiles": timing_profiles,
        "operation_count_diagnostics": operation_count_diagnostics,
        "results": results,
        "atlas_entries": atlas_entries,
        "limitations": [
            "Wall-clock measurements are single-process, host-relative, and not architecture-independent complexity evidence.",
            "The timing interval is an empirical repeat quantile interval, not a population confidence interval.",
            "Operation-count diagnostics remain non-comparable and cannot create atlas entries.",
            "Rule 204 is a synthetic positive control, not evidence that Rules 30 or 110 are irreducible.",
            "The fixed ridge surrogate does not exhaust possible shortcut algorithms.",
            "ECA calibration does not validate neural representation geometry.",
        ],
    }
    return report


def _prepare_condition(
    *,
    protocol: Mapping[str, Any],
    splits: Mapping[str, SplitData],
    frame_specs: Mapping[str, Mapping[str, Any]],
    rule: int,
    query_spec: Mapping[str, Any],
) -> dict[str, Any]:
    training = splits["METRIC_TRAINING"]
    primary = splits["PRIMARY_EVALUATION"]
    replication = splits["REPLICATION"]
    surrogate = protocol["surrogate_policy"]
    alpha = float(surrogate["ridge_alpha"])
    binary_threshold = float(surrogate["threshold_for_binary_state"])
    frame_spec = frame_specs[FRAME_ID]

    training_targets = query_targets(
        training.initial_states,
        rule=rule,
        query_spec=query_spec,
    )
    training_features = frame_features(
        training.observed_states,
        frame_spec=frame_spec,
        control_tokens=training.control_tokens,
    )
    coefficients = fit_ridge(
        training_features,
        training_targets,
        alpha=alpha,
    )
    primary_targets = query_targets(
        primary.initial_states,
        rule=rule,
        query_spec=query_spec,
    )
    primary_features = frame_features(
        primary.observed_states,
        frame_spec=frame_spec,
        control_tokens=primary.control_tokens,
    )
    primary_predictions = predict_ridge(primary_features, coefficients)
    replication_targets = query_targets(
        replication.initial_states,
        rule=rule,
        query_spec=query_spec,
    )
    replication_features = frame_features(
        replication.observed_states,
        frame_spec=frame_spec,
        control_tokens=replication.control_tokens,
    )
    replication_predictions = predict_ridge(
        replication_features,
        coefficients,
    )

    baseline_error = query_error(
        primary_targets,
        primary_targets,
        error_metric=str(query_spec["error_metric"]),
        binary_threshold=binary_threshold,
    )
    shortcut_error = query_error(
        primary_targets,
        primary_predictions,
        error_metric=str(query_spec["error_metric"]),
        binary_threshold=binary_threshold,
    )
    replication_error = query_error(
        replication_targets,
        replication_predictions,
        error_metric=str(query_spec["error_metric"]),
        binary_threshold=binary_threshold,
    )

    no_geometry_training = frame_features(
        training.observed_states,
        frame_spec=frame_specs["no_geometry_match_candidate"],
        control_tokens=training.control_tokens,
        matched_dimension=training_features.shape[1],
    )
    no_geometry_primary = frame_features(
        primary.observed_states,
        frame_spec=frame_specs["no_geometry_match_candidate"],
        control_tokens=primary.control_tokens,
        matched_dimension=training_features.shape[1],
    )
    no_geometry_coefficients = fit_ridge(
        no_geometry_training,
        training_targets,
        alpha=alpha,
    )
    no_geometry_error = query_error(
        primary_targets,
        predict_ridge(no_geometry_primary, no_geometry_coefficients),
        error_metric=str(query_spec["error_metric"]),
        binary_threshold=binary_threshold,
    )

    permutation_rng = np.random.default_rng(int(training.control_tokens[0]))
    permuted_targets = training_targets[
        permutation_rng.permutation(training_targets.shape[0])
    ]
    permuted_coefficients = fit_ridge(
        training_features,
        permuted_targets,
        alpha=alpha,
    )
    label_permuted_error = query_error(
        primary_targets,
        predict_ridge(primary_features, permuted_coefficients),
        error_metric=str(query_spec["error_metric"]),
        binary_threshold=binary_threshold,
    )
    return {
        "baseline_error": baseline_error,
        "shortcut_error": shortcut_error,
        "replication_error": replication_error,
        "label_permuted_error": label_permuted_error,
        "no_geometry_error": no_geometry_error,
        "shortcut_coverage": float(np.isfinite(primary_predictions).mean()),
    }


def _measure_condition(
    *,
    protocol: Mapping[str, Any],
    splits: Mapping[str, SplitData],
    frame_spec: Mapping[str, Any],
    rule: int,
    query_spec: Mapping[str, Any],
) -> dict[str, Any]:
    timing_policy = protocol["timing_policy"]
    for _ in range(int(timing_policy["warmup_runs"])):
        _measure_once(
            protocol=protocol,
            splits=splits,
            frame_spec=frame_spec,
            rule=rule,
            query_spec=query_spec,
        )
    samples = [
        _measure_once(
            protocol=protocol,
            splits=splits,
            frame_spec=frame_spec,
            rule=rule,
            query_spec=query_spec,
        )
        for _ in range(int(timing_policy["repeat_count"]))
    ]
    component_samples = {
        component: [sample[component] for sample in samples]
        for component in TIMING_COMPONENTS
    }
    component_summaries = {
        component: _distribution_summary(values)
        for component, values in component_samples.items()
    }
    return {
        "timing_profile_id": _timing_profile_id(
            rule,
            str(query_spec["query_id"]),
        ),
        "rule": rule,
        "query_id": query_spec["query_id"],
        "clock": "perf_counter",
        "warmup_runs": timing_policy["warmup_runs"],
        "repeat_count": timing_policy["repeat_count"],
        "aggregation": timing_policy["aggregation"],
        "component_samples_seconds": component_samples,
        "component_summaries_seconds": component_summaries,
    }


def _measure_once(
    *,
    protocol: Mapping[str, Any],
    splits: Mapping[str, SplitData],
    frame_spec: Mapping[str, Any],
    rule: int,
    query_spec: Mapping[str, Any],
) -> dict[str, float]:
    training = splits["METRIC_TRAINING"]
    primary = splits["PRIMARY_EVALUATION"]
    surrogate = protocol["surrogate_policy"]
    alpha = float(surrogate["ridge_alpha"])
    binary_threshold = float(surrogate["threshold_for_binary_state"])

    started = perf_counter()
    primary_targets = query_targets(
        primary.initial_states,
        rule=rule,
        query_spec=query_spec,
    )
    baseline_execution = perf_counter() - started

    started = perf_counter()
    query_error(
        primary_targets,
        primary_targets,
        error_metric=str(query_spec["error_metric"]),
        binary_threshold=binary_threshold,
    )
    baseline_verification = perf_counter() - started

    started = perf_counter()
    training_features = frame_features(
        training.observed_states,
        frame_spec=frame_spec,
        control_tokens=training.control_tokens,
    )
    frame_construction = perf_counter() - started

    started = perf_counter()
    training_targets = query_targets(
        training.initial_states,
        rule=rule,
        query_spec=query_spec,
    )
    coefficients = fit_ridge(
        training_features,
        training_targets,
        alpha=alpha,
    )
    training_cost = perf_counter() - started

    started = perf_counter()
    primary_features = frame_features(
        primary.observed_states,
        frame_spec=frame_spec,
        control_tokens=primary.control_tokens,
    )
    primary_predictions = predict_ridge(
        primary_features,
        coefficients,
    )
    shortcut_inference = perf_counter() - started

    started = perf_counter()
    query_error(
        primary_targets,
        primary_predictions,
        error_metric=str(query_spec["error_metric"]),
        binary_threshold=binary_threshold,
    )
    shortcut_verification = perf_counter() - started
    return {
        "baseline_execution": max(baseline_execution, 1e-12),
        "baseline_verification": max(baseline_verification, 0.0),
        "frame_construction": max(frame_construction, 0.0),
        "training": max(training_cost, 1e-12),
        "shortcut_inference": max(shortcut_inference, 1e-12),
        "shortcut_verification": max(shortcut_verification, 0.0),
    }


def _build_condition_results(
    *,
    protocol: Mapping[str, Any],
    protocol_sha256: str,
    condition: Mapping[str, Any],
    timing_profile: Mapping[str, Any],
    rule: int,
    query_spec: Mapping[str, Any],
) -> list[dict[str, Any]]:
    query_id = str(query_spec["query_id"])
    tolerance = float(query_spec["tolerance"])
    evaluation_count = int(
        timing_profile["component_samples_seconds"]["baseline_execution"]
        and protocol["systems"]["instances_per_seed"]
        * len(
            next(
                role["seeds"]["latent_generation"]
                for role in protocol["split_policy"]["roles"]
                if role["role"] == "PRIMARY_EVALUATION"
            )
        )
    )
    medians = {
        component: float(
            timing_profile["component_summaries_seconds"][component]["median"]
        )
        for component in TIMING_COMPONENTS
    }
    results: list[dict[str, Any]] = []
    for amortization_queries in AMORTIZATION_QUERY_COUNTS:
        gain_summary = timing_gain_summary(
            timing_profile["component_samples_seconds"],
            evaluation_queries=evaluation_count,
            amortization_queries=amortization_queries,
            interval_quantiles=tuple(
                float(value)
                for value in protocol["timing_policy"]["interval_quantiles"]
            ),
            minimum_log_gain=float(protocol["cost_policy"]["minimum_log_gain"]),
        )
        controls = (
            ControlResult(
                name="label_permuted",
                passed=condition["shortcut_error"] < condition["label_permuted_error"],
                details=(
                    f"candidate_error={condition['shortcut_error']:.12g};"
                    f"control_error={condition['label_permuted_error']:.12g}"
                ),
            ),
            ControlResult(
                name="no_geometry",
                passed=condition["shortcut_error"] < condition["no_geometry_error"],
                details=(
                    f"candidate_error={condition['shortcut_error']:.12g};"
                    f"control_error={condition['no_geometry_error']:.12g}"
                ),
            ),
            ControlResult(
                name="replication_within_tolerance",
                passed=condition["replication_error"] <= tolerance,
                details=(
                    f"replication_error={condition['replication_error']:.12g};"
                    f"tolerance={tolerance:.12g}"
                ),
            ),
            ControlResult(
                name="timing_interval_positive",
                passed=bool(gain_summary["interval_positive"]),
                details=(
                    f"lower_log_gain={gain_summary['lower_log_gain']:.12g};"
                    f"minimum_log_gain={gain_summary['minimum_log_gain']:.12g}"
                ),
            ),
        )
        query = ReducibilityQuery(
            query_id=query_id,
            observable=dict(query_spec["observable"]),
            horizon=int(query_spec["horizon"]),
            tolerance=tolerance,
            error_metric=str(query_spec["error_metric"]),
            evaluation_distribution_id=(
                f"{PROTOCOL_ID}:{protocol_sha256}:PRIMARY_EVALUATION"
            ),
        )
        cost_model = CostModel(
            cost_model_id=(
                f"perf-counter-v0-2-rule-{rule}-{query_id}-a{amortization_queries}"
            ),
            unit="wall_time_seconds",
            measurement_method="measured",
            evaluation_queries=evaluation_count,
            amortization_queries=amortization_queries,
            baseline_execution=medians["baseline_execution"],
            baseline_verification=medians["baseline_verification"],
            frame_construction=medians["frame_construction"],
            training=medians["training"],
            shortcut_inference=medians["shortcut_inference"],
            shortcut_verification=medians["shortcut_verification"],
        )
        trial = ShortcutTrial(
            trial_id=(
                f"eca-v0-2-rule-{rule}-{query_id}-{FRAME_ID}-a{amortization_queries}"
            ),
            system_id=(f"eca-rule-{rule}-width-{protocol['systems']['width']}"),
            frame_id=FRAME_ID,
            algorithm_class=str(protocol["surrogate_policy"]["algorithm_class"]),
            query=query,
            cost_model=cost_model,
            baseline_error=float(condition["baseline_error"]),
            shortcut_error=float(condition["shortcut_error"]),
            baseline_coverage=1.0,
            shortcut_coverage=float(condition["shortcut_coverage"]),
            minimum_coverage=1.0,
            same_query=True,
            same_evaluation_set=True,
            same_error_metric=True,
            same_tolerance=True,
            held_out_evaluation=True,
            required_controls=REQUIRED_CONTROLS,
            controls=controls,
            minimum_log_gain=float(protocol["cost_policy"]["minimum_log_gain"]),
        )
        results.append(
            {
                "result_id": trial.trial_id,
                "rule": rule,
                "query_id": query_id,
                "frame_id": FRAME_ID,
                "amortization_queries": amortization_queries,
                "timing_profile_id": timing_profile["timing_profile_id"],
                "assessment": trial.assess().value,
                "trial": trial.to_record(),
                "timing_gain_summary": gain_summary,
                "replication": {
                    "split_role": "REPLICATION",
                    "error": condition["replication_error"],
                    "within_tolerance": condition["replication_error"] <= tolerance,
                    "reported_separately": True,
                },
                "control_metrics": {
                    "label_permuted_error": condition["label_permuted_error"],
                    "no_geometry_error": condition["no_geometry_error"],
                },
            }
        )
    return results


def timing_gain_summary(
    component_samples: Mapping[str, list[float]],
    *,
    evaluation_queries: int,
    amortization_queries: int,
    interval_quantiles: tuple[float, float],
    minimum_log_gain: float,
) -> dict[str, Any]:
    """Compute paired repeat-level CRG and the frozen empirical interval."""

    lengths = {len(component_samples[name]) for name in TIMING_COMPONENTS}
    if len(lengths) != 1 or not lengths or next(iter(lengths)) < 3:
        raise ValueError("timing components must have equal repeat counts")
    gains: list[float] = []
    repeat_count = next(iter(lengths))
    for index in range(repeat_count):
        baseline_per_query = (
            component_samples["baseline_execution"][index]
            + component_samples["baseline_verification"][index]
        ) / evaluation_queries
        shortcut_per_query = (
            component_samples["frame_construction"][index]
            + component_samples["training"][index]
        ) / amortization_queries + (
            component_samples["shortcut_inference"][index]
            + component_samples["shortcut_verification"][index]
        ) / evaluation_queries
        if baseline_per_query <= 0 or shortcut_per_query <= 0:
            raise ValueError("paired timing costs must be positive")
        gains.append(math.log(baseline_per_query / shortcut_per_query))
    lower_quantile, upper_quantile = interval_quantiles
    lower, median, upper = np.quantile(
        np.asarray(gains, dtype=float),
        [lower_quantile, 0.5, upper_quantile],
    )
    return {
        "repeat_count": repeat_count,
        "amortization_queries": amortization_queries,
        "minimum_log_gain": minimum_log_gain,
        "lower_quantile": lower_quantile,
        "upper_quantile": upper_quantile,
        "lower_log_gain": float(lower),
        "median_log_gain": float(median),
        "upper_log_gain": float(upper),
        "interval_positive": bool(lower > minimum_log_gain),
    }


def _distribution_summary(values: list[float]) -> dict[str, float]:
    array = np.asarray(values, dtype=float)
    q1, median, q3 = np.quantile(array, [0.25, 0.5, 0.75])
    return {
        "minimum": float(array.min()),
        "q1": float(q1),
        "median": float(median),
        "q3": float(q3),
        "maximum": float(array.max()),
    }


def _assess_calibration_gate(
    results: list[Mapping[str, Any]],
    *,
    protocol: Mapping[str, Any],
) -> dict[str, Any]:
    gate = protocol["positive_control_gate"]
    query_ids = tuple(gate["ordered_query_ids"])
    gate_amortization = int(gate["gate_amortization_queries"])
    positive_status_by_query = {
        query_id: any(
            result["rule"] == gate["rule"]
            and result["frame_id"] == gate["frame_id"]
            and result["query_id"] == query_id
            and result["amortization_queries"] == gate_amortization
            and result["assessment"] == TrialStatus.SUPPORTED_REDUCIBILITY.value
            for result in results
        )
        for query_id in query_ids
    }
    longest_run = 0
    current_run = 0
    for query_id in query_ids:
        if positive_status_by_query[query_id]:
            current_run += 1
            longest_run = max(longest_run, current_run)
        else:
            current_run = 0
    guardrail_supported = [
        result["result_id"]
        for result in results
        if result["rule"] in GUARDRAIL_RULES
        and result["amortization_queries"] == gate_amortization
        and result["assessment"] == TrialStatus.SUPPORTED_REDUCIBILITY.value
    ]
    passed = longest_run >= int(gate["minimum_adjacent_supported_workloads"]) and len(
        guardrail_supported
    ) <= int(gate["guardrail_supported_entries_allowed"])
    return {
        "gate_id": "eca_v0_2_positive_control_calibration",
        "passed": passed,
        "claim_if_passed": gate["pass_claim"],
        "scientific_claim_ready": False,
        "gate_amortization_queries": gate_amortization,
        "positive_control_rule": gate["rule"],
        "positive_control_supported_by_query": positive_status_by_query,
        "longest_adjacent_supported_workload_run": longest_run,
        "minimum_adjacent_supported_workloads": gate[
            "minimum_adjacent_supported_workloads"
        ],
        "guardrail_supported_result_ids": guardrail_supported,
        "guardrail_supported_entries_allowed": gate[
            "guardrail_supported_entries_allowed"
        ],
        "stop_condition_triggered": not passed,
        "failure_action": gate["failure_action"],
    }


def _operation_count_diagnostic(
    *,
    protocol: Mapping[str, Any],
    splits: Mapping[str, SplitData],
    rule: int,
    query_spec: Mapping[str, Any],
) -> dict[str, Any]:
    training_count = splits["METRIC_TRAINING"].initial_states.shape[0]
    evaluation_count = splits["PRIMARY_EVALUATION"].initial_states.shape[0]
    width = int(protocol["systems"]["width"])
    horizon = int(query_spec["horizon"])
    return {
        "diagnostic_id": (f"noncomparable-counts-rule-{rule}-{query_spec['query_id']}"),
        "rule": rule,
        "query_id": query_spec["query_id"],
        "claim_classification": ("noncomparable_operation_counts_not_atlas_eligible"),
        "atlas_eligible": False,
        "baseline_eca_cell_updates": evaluation_count * width * horizon,
        "training_target_eca_cell_updates": (training_count * width * horizon),
        "training_design_values": training_count * width,
        "shortcut_inference_design_values": evaluation_count * width,
        "reason_not_comparable": (
            "ECA cell updates, dense linear algebra, and copied feature values "
            "are different operation classes and are not collapsed into one "
            "undocumented scalar."
        ),
    }


def validate_benchmark_report(
    report: Mapping[str, Any],
    *,
    protocol: Mapping[str, Any],
) -> dict[str, Any]:
    errors: list[str] = []
    protocol_validation = validate_eca_reducibility_protocol_v0_2(protocol)
    if not protocol_validation["valid"]:
        errors.append("bound_protocol_invalid")
    if report.get("schema_version") != REPORT_SCHEMA_VERSION:
        errors.append("invalid_report_schema_version")
    if report.get("claim_classification") != REPORT_CLAIM_CLASSIFICATION:
        errors.append("invalid_report_claim_classification")
    if report.get("scientific_claim_ready") is not False:
        errors.append("report_scientific_claim_ready_must_be_false")
    binding = report.get("protocol_binding")
    if (
        not isinstance(binding, dict)
        or binding.get("protocol_id") != PROTOCOL_ID
        or binding.get("protocol_canonical_sha256")
        != protocol_validation["protocol_canonical_sha256"]
    ):
        errors.append("protocol_binding_mismatch")

    boundary = report.get("evidence_boundary")
    if (
        not isinstance(boundary, dict)
        or boundary.get("synthetic_only") is not True
        or boundary.get("positive_control_calibration_only") is not True
        or boundary.get("general_irreducibility_claim_authorized") is not False
        or boundary.get("neural_geometry_validation_authorized") is not False
        or boundary.get("raw_latent_or_observed_states_written") is not False
        or boundary.get("raw_timing_component_samples_written") is not True
        or boundary.get("negative_results_preserved") is not True
    ):
        errors.append("evidence_boundary_must_be_exact")

    expected_condition_count = len(RECOGNITION_LIBRARY) * len(QUERY_IDS)
    expected_trial_count = expected_condition_count * len(AMORTIZATION_QUERY_COUNTS)
    timing_profiles = report.get("timing_profiles")
    if (
        not isinstance(timing_profiles, list)
        or len(timing_profiles) != expected_condition_count
    ):
        errors.append("timing_profile_matrix_must_be_complete")
        timing_profiles = []
    observed_profile_ids: set[str] = set()
    for profile in timing_profiles:
        if not isinstance(profile, dict):
            errors.append("timing_profile_must_be_object")
            continue
        profile_id = profile.get("timing_profile_id")
        if not isinstance(profile_id, str) or profile_id in observed_profile_ids:
            errors.append("timing_profile_ids_must_be_unique")
        observed_profile_ids.add(str(profile_id))
        samples = profile.get("component_samples_seconds")
        if not isinstance(samples, dict) or set(samples) != set(TIMING_COMPONENTS):
            errors.append("timing_components_must_be_exact_and_ordered")
            continue
        for values in samples.values():
            if (
                not isinstance(values, list)
                or len(values) != protocol["timing_policy"]["repeat_count"]
                or not all(
                    isinstance(value, (int, float)) and value >= 0 for value in values
                )
            ):
                errors.append("timing_component_samples_must_be_complete")

    results = report.get("results")
    if not isinstance(results, list) or len(results) != expected_trial_count:
        errors.append("trial_matrix_must_be_complete")
        results = []
    observed_result_ids: set[str] = set()
    for result in results:
        if not isinstance(result, dict):
            errors.append("result_must_be_object")
            continue
        try:
            trial = ShortcutTrial.from_record(result["trial"])
        except (KeyError, TypeError, ValueError) as exc:
            errors.append(f"invalid_trial_record:{type(exc).__name__}")
            continue
        if trial.trial_id in observed_result_ids:
            errors.append("trial_ids_must_be_unique")
        observed_result_ids.add(trial.trial_id)
        if result.get("assessment") != trial.assess().value:
            errors.append("trial_assessment_mismatch")
        if trial.frame_id != FRAME_ID:
            errors.append("noncalibration_frame_emitted_as_trial")
        if tuple(trial.required_controls) != REQUIRED_CONTROLS:
            errors.append("trial_required_controls_mismatch")
        if result.get("amortization_queries") not in AMORTIZATION_QUERY_COUNTS:
            errors.append("undeclared_amortization_count")
        if result.get("timing_profile_id") not in observed_profile_ids:
            errors.append("result_timing_profile_missing")
        gain_summary = result.get("timing_gain_summary")
        timing_control = next(
            (
                control
                for control in trial.controls
                if control.name == "timing_interval_positive"
            ),
            None,
        )
        if (
            not isinstance(gain_summary, dict)
            or timing_control is None
            or timing_control.passed is not bool(gain_summary.get("interval_positive"))
        ):
            errors.append("timing_interval_control_mismatch")

    entries = report.get("atlas_entries")
    if not isinstance(entries, list):
        errors.append("atlas_entries_must_be_array")
        entries = []
    positive_statuses = {
        TrialStatus.CANDIDATE_REDUCIBILITY.value,
        TrialStatus.SUPPORTED_REDUCIBILITY.value,
    }
    expected_entries = sum(
        result.get("assessment") in positive_statuses
        for result in results
        if isinstance(result, dict)
    )
    if len(entries) != expected_entries:
        errors.append("atlas_entry_count_must_match_positive_trials")
    for entry in entries:
        try:
            ReducibilityAtlasEntry(
                entry_id=entry["entry_id"],
                trial_id=entry["trial_id"],
                system_id=entry["system_id"],
                frame_id=entry["frame_id"],
                query_id=entry["query_id"],
                region_spec=entry["region_spec"],
                horizon=entry["horizon"],
                tolerance=entry["tolerance"],
                error_metric=entry["error_metric"],
                cost_unit=entry["cost_unit"],
                shortcut_gain_log=entry["shortcut_gain_log"],
                coverage=entry["coverage"],
                claim_status=TrialStatus(entry["claim_status"]),
                validity_scope=entry["validity_scope"],
                evidence_artifact=entry["evidence_artifact"],
            )
        except (KeyError, TypeError, ValueError) as exc:
            errors.append(f"invalid_atlas_entry:{type(exc).__name__}")

    stored_gate = report.get("calibration_gate")
    recomputed_gate = _assess_calibration_gate(results, protocol=protocol)
    if stored_gate != recomputed_gate:
        errors.append("calibration_gate_mismatch")
    if prohibited := {
        "initial_states",
        "observed_states",
        "future_states",
        "raw_payload",
    }.intersection(_iter_keys(report)):
        errors.append("raw_state_payload_key_present:" + ",".join(sorted(prohibited)))
    return {
        "schema_version": VALIDATION_SCHEMA_VERSION,
        "claim_classification": ("synthetic_report_validation_not_scientific_evidence"),
        "valid": not errors,
        "errors": errors,
        "trial_count": len(results),
        "atlas_entry_count": len(entries),
        "calibration_gate_passed": bool(
            isinstance(stored_gate, dict) and stored_gate.get("passed")
        ),
        "scientific_claim_ready": False,
    }


def write_benchmark_package(
    *,
    protocol_path: Path,
    output_dir: Path,
    repo_root: Path,
) -> Path:
    protocol = load_json_object(protocol_path)
    assert_path_outside_repo(output_dir, repo_root)
    if output_dir.exists() and any(output_dir.iterdir()):
        raise RuntimeError("output directory must be absent or empty")
    output_dir.mkdir(parents=True, exist_ok=True)

    report = build_benchmark_report(protocol)
    validation = validate_benchmark_report(report, protocol=protocol)
    if not validation["valid"]:
        raise RuntimeError(
            "generated report failed validation: " + ",".join(validation["errors"])
        )
    report_path = output_dir / "benchmark_report.json"
    validation_path = output_dir / "validation.json"
    summary_path = output_dir / "summary.md"
    _write_json(report_path, report)
    _write_json(validation_path, validation)
    summary_path.write_text(_render_summary(report), encoding="utf-8")

    manifest = {
        "schema_version": MANIFEST_SCHEMA_VERSION,
        "claim_classification": "artifact_manifest_not_scientific_evidence",
        "scientific_claim_ready": False,
        "protocol_binding": report["protocol_binding"],
        "files": [
            {"path": path.name, "sha256": _file_sha256(path)}
            for path in (report_path, validation_path, summary_path)
        ],
        "exact_file_set": list(EXPECTED_OUTPUT_FILES),
    }
    _write_json(output_dir / "manifest.json", manifest)
    package_validation = validate_benchmark_package(
        output_dir,
        protocol=protocol,
    )
    if not package_validation["valid"]:
        raise RuntimeError(
            "generated package failed validation: "
            + ",".join(package_validation["errors"])
        )
    return output_dir


def validate_benchmark_package(
    output_dir: Path,
    *,
    protocol: Mapping[str, Any],
) -> dict[str, Any]:
    errors: list[str] = []
    observed_files = tuple(sorted(path.name for path in output_dir.iterdir()))
    if observed_files != tuple(sorted(EXPECTED_OUTPUT_FILES)):
        errors.append("package_file_set_must_be_exact")
    try:
        report = load_json_object(output_dir / "benchmark_report.json")
        report_validation = validate_benchmark_report(
            report,
            protocol=protocol,
        )
        if not report_validation["valid"]:
            errors.extend(f"report:{error}" for error in report_validation["errors"])
        stored_validation = load_json_object(output_dir / "validation.json")
        if stored_validation != report_validation:
            errors.append("stored_validation_mismatch")
        manifest = load_json_object(output_dir / "manifest.json")
        if manifest.get("exact_file_set") != list(EXPECTED_OUTPUT_FILES):
            errors.append("manifest_exact_file_set_mismatch")
        for item in manifest.get("files", []):
            path = output_dir / item["path"]
            if _file_sha256(path) != item.get("sha256"):
                errors.append(f"manifest_hash_mismatch:{path.name}")
    except (OSError, KeyError, TypeError, ValueError, json.JSONDecodeError) as exc:
        errors.append(f"package_load_error:{type(exc).__name__}")
    return {
        "schema_version": PACKAGE_VALIDATION_SCHEMA_VERSION,
        "claim_classification": "package_validation_not_scientific_evidence",
        "valid": not errors,
        "errors": errors,
        "scientific_claim_ready": False,
    }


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


def _assert_split_isolation(splits: Mapping[str, SplitData]) -> None:
    role_sets = {role: set(data.latent_instance_ids) for role, data in splits.items()}
    roles = list(role_sets)
    for index, left_role in enumerate(roles):
        for right_role in roles[index + 1 :]:
            if role_sets[left_role].intersection(role_sets[right_role]):
                raise ValueError("latent instance IDs overlap across split roles")
    latent_digests = {data.latent_payload_sha256 for data in splits.values()}
    if len(latent_digests) != len(splits):
        raise ValueError("latent semantic payloads must differ across split roles")


def _timing_profile_id(rule: int, query_id: str) -> str:
    return f"timing-rule-{rule}-{query_id}-{FRAME_ID}"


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


def _render_summary(report: Mapping[str, Any]) -> str:
    summary = report["result_summary"]
    gate = report["calibration_gate"]
    lines = [
        "# ECA Reducibility Benchmark v0.2",
        "",
        f"- Claim classification: `{report['claim_classification']}`",
        f"- Trials: {summary['trial_count']}",
        f"- Atlas entries: {summary['atlas_entry_count']}",
        f"- Calibration gate passed: `{str(gate['passed']).lower()}`",
        "- Scientific claim ready: `false`",
        "",
        "## Trial status counts",
        "",
    ]
    for status, count in summary["status_counts"].items():
        lines.append(f"- `{status}`: {count}")
    lines.extend(
        [
            "",
            "## Positive-control gate",
            "",
            (
                "- Rule 204 supported by query at the preregistered "
                f"amortization point: `{json.dumps(gate['positive_control_supported_by_query'], sort_keys=True)}`"
            ),
            (
                "- Longest adjacent supported workload run: "
                f"`{gate['longest_adjacent_supported_workload_run']}`"
            ),
            (
                "- Guardrail supported result count: "
                f"`{len(gate['guardrail_supported_result_ids'])}`"
            ),
            "",
            "## Boundary",
            "",
            (
                "This package calibrates a synthetic positive control only. "
                "It does not prove absolute computational irreducibility and "
                "does not validate neural geometry, SNO, PS, SO, LGD, or OME."
            ),
            "",
        ]
    )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--protocol", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--repo-root", type=Path, required=True)
    args = parser.parse_args(argv)
    output = write_benchmark_package(
        protocol_path=args.protocol,
        output_dir=args.output_dir,
        repo_root=args.repo_root,
    )
    report = load_json_object(output / "benchmark_report.json")
    print(
        json.dumps(
            {
                "output_dir": str(output),
                "claim_classification": REPORT_CLAIM_CLASSIFICATION,
                "calibration_gate_passed": report["calibration_gate"]["passed"],
                "scientific_claim_ready": False,
                "python_executable": sys.executable,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()

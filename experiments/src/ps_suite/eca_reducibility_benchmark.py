"""Synthetic ECA benchmark for observer-relative computational reducibility."""

from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
import hashlib
import json
import math
from pathlib import Path
from time import perf_counter
from typing import Any, Mapping

import numpy as np

from ps_suite.eca_reducibility_protocol import (
    EXPECTED_OUTPUT_FILES,
    FRAME_IDS,
    PROTOCOL_ID,
    QUERY_IDS,
    RECOGNITION_LIBRARY,
    REQUIRED_CONTROLS,
    SPLIT_ROLES,
    load_json_object,
    validate_eca_reducibility_protocol,
)
from ps_suite.reducibility import (
    ControlResult,
    CostModel,
    ReducibilityAtlasEntry,
    ReducibilityQuery,
    ShortcutTrial,
    TrialStatus,
)


REPORT_SCHEMA_VERSION = "so.eca_reducibility_benchmark_report.v0.1"
REPORT_CLAIM_CLASSIFICATION = (
    "synthetic_eca_benchmark_only_not_general_irreducibility_evidence"
)
VALIDATION_SCHEMA_VERSION = "so.eca_reducibility_benchmark_validation.v0.1"
MANIFEST_SCHEMA_VERSION = "so.eca_reducibility_benchmark_manifest.v0.1"
CANDIDATE_FRAME_IDS = FRAME_IDS[:3]


@dataclass(frozen=True)
class SplitData:
    role: str
    latent_instance_ids: tuple[str, ...]
    initial_states: np.ndarray
    observed_states: np.ndarray
    control_tokens: np.ndarray
    latent_payload_sha256: str
    observed_payload_sha256: str


def evolve_eca(
    initial_states: np.ndarray,
    *,
    rule: int,
    steps: int,
) -> np.ndarray:
    """Evolve binary states under a periodic elementary cellular automaton."""

    states = np.asarray(initial_states, dtype=np.uint8).copy()
    if states.ndim == 1:
        states = states[None, :]
    if states.ndim != 2 or states.shape[1] < 1:
        raise ValueError("initial_states must have shape n x width")
    if rule < 0 or rule > 255:
        raise ValueError("rule must be between 0 and 255")
    if steps < 0:
        raise ValueError("steps must be nonnegative")
    if not np.isin(states, (0, 1)).all():
        raise ValueError("initial_states must be binary")

    lookup = np.asarray([(rule >> index) & 1 for index in range(8)], dtype=np.uint8)
    for _ in range(steps):
        left = np.roll(states, 1, axis=1)
        right = np.roll(states, -1, axis=1)
        neighborhood = (left << 2) | (states << 1) | right
        states = lookup[neighborhood]
    return states


def build_split_data(
    *,
    role_spec: Mapping[str, Any],
    width: int,
    instances_per_seed: int,
    observation_noise_probability: float,
    missingness_probability: float,
) -> SplitData:
    """Generate deterministic matched latent and observed ECA instances."""

    role = str(role_spec["role"])
    prefix = str(role_spec["latent_instance_id_prefix"])
    seeds = role_spec["seeds"]
    seed_count = len(seeds["latent_generation"])
    if not all(len(seeds[name]) == seed_count for name in seeds):
        raise ValueError("all seed namespaces must have equal length per split")

    initial_parts: list[np.ndarray] = []
    observed_parts: list[np.ndarray] = []
    control_tokens: list[int] = []
    instance_ids: list[str] = []

    for seed_index in range(seed_count):
        latent_seed = int(seeds["latent_generation"][seed_index])
        noise_seed = int(seeds["observation_noise"][seed_index])
        missingness_seed = int(seeds["missingness"][seed_index])
        control_seed = int(seeds["control_transform"][seed_index])

        latent_rng = np.random.default_rng(latent_seed)
        initial = latent_rng.integers(
            0,
            2,
            size=(instances_per_seed, width),
            dtype=np.uint8,
        )
        observed = initial.copy()
        noise_rng = np.random.default_rng(noise_seed)
        flips = noise_rng.random(observed.shape) < observation_noise_probability
        observed = np.bitwise_xor(observed, flips.astype(np.uint8))
        missingness_rng = np.random.default_rng(missingness_seed)
        missing = missingness_rng.random(observed.shape) < missingness_probability
        observed[missing] = 0

        initial_parts.append(initial)
        observed_parts.append(observed)
        for instance_index in range(instances_per_seed):
            instance_ids.append(
                f"{prefix}-{seed_index:02d}-{instance_index:04d}"
            )
            control_tokens.append(control_seed * 100_000 + instance_index)

    initial_states = np.concatenate(initial_parts, axis=0)
    observed_states = np.concatenate(observed_parts, axis=0)
    ids = tuple(instance_ids)
    return SplitData(
        role=role,
        latent_instance_ids=ids,
        initial_states=initial_states,
        observed_states=observed_states,
        control_tokens=np.asarray(control_tokens, dtype=np.int64),
        latent_payload_sha256=_semantic_array_sha256(ids, initial_states),
        observed_payload_sha256=_semantic_array_sha256(ids, observed_states),
    )


def frame_features(
    observed_states: np.ndarray,
    *,
    frame_spec: Mapping[str, Any],
    control_tokens: np.ndarray,
    matched_dimension: int | None = None,
) -> np.ndarray:
    """Construct features from observed states only."""

    frame_id = frame_spec["frame_id"]
    states = np.asarray(observed_states, dtype=float)
    if frame_id == "raw_identity":
        return states.copy()
    if frame_id == "block_density_8":
        block_width = int(frame_spec["block_width"])
        if states.shape[1] % block_width:
            raise ValueError("state width must be divisible by block_width")
        return states.reshape(states.shape[0], -1, block_width).mean(axis=2)
    if frame_id == "random_projection_16":
        dimension = int(frame_spec["dimension"])
        rng = np.random.default_rng(int(frame_spec["projection_seed"]))
        projection = rng.normal(
            0.0,
            1.0 / math.sqrt(states.shape[1]),
            size=(states.shape[1], dimension),
        )
        return states @ projection
    if frame_id == "no_geometry_match_candidate":
        if matched_dimension is None or matched_dimension < 1:
            raise ValueError("no-geometry features require matched_dimension")
        rows = [
            np.random.default_rng(int(token)).normal(size=matched_dimension)
            for token in control_tokens
        ]
        return np.asarray(rows, dtype=float)
    raise ValueError(f"unsupported executable frame {frame_id!r}")


def fit_ridge(
    features: np.ndarray,
    targets: np.ndarray,
    *,
    alpha: float,
) -> np.ndarray:
    """Fit a deterministic closed-form ridge model with an intercept."""

    x = np.asarray(features, dtype=float)
    y = np.asarray(targets, dtype=float)
    if y.ndim == 1:
        y = y[:, None]
    design = np.column_stack([x, np.ones(x.shape[0])])
    penalty = np.eye(design.shape[1]) * alpha
    penalty[-1, -1] = 0.0
    return np.linalg.pinv(design.T @ design + penalty) @ design.T @ y


def predict_ridge(features: np.ndarray, coefficients: np.ndarray) -> np.ndarray:
    x = np.asarray(features, dtype=float)
    design = np.column_stack([x, np.ones(x.shape[0])])
    prediction = design @ coefficients
    return prediction[:, 0] if prediction.shape[1] == 1 else prediction


def query_targets(
    initial_states: np.ndarray,
    *,
    rule: int,
    query_spec: Mapping[str, Any],
) -> np.ndarray:
    future = evolve_eca(
        initial_states,
        rule=rule,
        steps=int(query_spec["horizon"]),
    )
    kind = query_spec["observable"]["kind"]
    if kind == "mean_cell_density":
        return future.mean(axis=1)
    if kind == "binary_cell_state":
        return future.astype(float)
    raise ValueError(f"unsupported query observable {kind!r}")


def query_error(
    targets: np.ndarray,
    predictions: np.ndarray,
    *,
    error_metric: str,
    binary_threshold: float,
) -> float:
    target = np.asarray(targets, dtype=float)
    predicted = np.asarray(predictions, dtype=float)
    if error_metric == "mean_absolute_error":
        return float(np.mean(np.abs(target - predicted)))
    if error_metric == "cell_error_rate":
        binary_prediction = (predicted >= binary_threshold).astype(float)
        return float(np.mean(binary_prediction != target))
    raise ValueError(f"unsupported error metric {error_metric!r}")


def build_benchmark_report(
    protocol: Mapping[str, Any],
) -> dict[str, Any]:
    validation = validate_eca_reducibility_protocol(protocol)
    if not validation["valid"]:
        raise ValueError(
            "invalid ECA reducibility protocol: "
            + ",".join(validation["errors"])
        )

    protocol_sha256 = validation["protocol_canonical_sha256"]
    systems = protocol["systems"]
    observation_policy = protocol["observation_policy"]
    surrogate_policy = protocol["surrogate_policy"]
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

    frame_specs = {
        frame["frame_id"]: frame
        for frame in protocol["frames"]
    }
    results: list[dict[str, Any]] = []
    atlas_entries: list[dict[str, Any]] = []
    for rule in systems["rules"]:
        for query_spec in protocol["queries"]:
            query_results = _run_query_conditions(
                protocol=protocol,
                protocol_sha256=protocol_sha256,
                splits=splits,
                frame_specs=frame_specs,
                rule=int(rule),
                query_spec=query_spec,
                surrogate_policy=surrogate_policy,
            )
            for result in query_results:
                results.append(result)
                trial = ShortcutTrial.from_record(result["trial"])
                if trial.assess() in {
                    TrialStatus.CANDIDATE_REDUCIBILITY,
                    TrialStatus.SUPPORTED_REDUCIBILITY,
                }:
                    entry = ReducibilityAtlasEntry.from_trial(
                        entry_id=(
                            f"eca-rule-{rule}-{query_spec['query_id']}-"
                            f"{result['frame_id']}"
                        ),
                        trial=trial,
                        region_spec={
                            "rule": rule,
                            "width": systems["width"],
                            "boundary_condition": systems[
                                "boundary_condition"
                            ],
                        },
                        validity_scope=(
                            "Synthetic ECA primary split under the bound "
                            "v0.1 protocol; no neural or global "
                            "irreducibility claim."
                        ),
                        evidence_artifact=(
                            "benchmark_report.json#"
                            f"{result['result_id']}"
                        ),
                    )
                    atlas_entries.append(entry.to_record())

    status_counts = Counter(result["assessment"] for result in results)
    return {
        "schema_version": REPORT_SCHEMA_VERSION,
        "report_id": "eca_reducibility_benchmark_report_v0_1",
        "claim_classification": REPORT_CLAIM_CLASSIFICATION,
        "scientific_claim_ready": False,
        "protocol_binding": {
            "protocol_id": PROTOCOL_ID,
            "protocol_canonical_sha256": protocol_sha256,
        },
        "neural_geometry_alignment": dict(
            protocol["neural_geometry_alignment"]
        ),
        "evidence_boundary": {
            "synthetic_only": True,
            "general_irreducibility_claim_authorized": False,
            "neural_geometry_validation_authorized": False,
            "raw_latent_or_observed_states_written": False,
            "negative_results_preserved": True,
        },
        "split_summaries": [
            {
                "role": role,
                "sample_count": len(splits[role].latent_instance_ids),
                "latent_payload_sha256": splits[
                    role
                ].latent_payload_sha256,
                "observed_payload_sha256": splits[
                    role
                ].observed_payload_sha256,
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
        "results": results,
        "atlas_entries": atlas_entries,
        "limitations": [
            "Wall-clock measurements are single-process and machine-specific.",
            "Tolerances are protocol-fixed synthetic gates, not calibrated scientific thresholds.",
            "Simple ridge surrogates do not exhaust possible shortcut algorithms.",
            "No failed search is evidence of absolute computational irreducibility.",
            "ECA results do not validate neural representation geometry.",
        ],
    }


def _run_query_conditions(
    *,
    protocol: Mapping[str, Any],
    protocol_sha256: str,
    splits: Mapping[str, SplitData],
    frame_specs: Mapping[str, Mapping[str, Any]],
    rule: int,
    query_spec: Mapping[str, Any],
    surrogate_policy: Mapping[str, Any],
) -> list[dict[str, Any]]:
    training = splits["METRIC_TRAINING"]
    primary = splits["PRIMARY_EVALUATION"]
    replication = splits["REPLICATION"]
    alpha = float(surrogate_policy["ridge_alpha"])
    binary_threshold = float(
        surrogate_policy["threshold_for_binary_state"]
    )

    baseline_started = perf_counter()
    primary_targets = query_targets(
        primary.initial_states,
        rule=rule,
        query_spec=query_spec,
    )
    baseline_execution = perf_counter() - baseline_started
    baseline_verify_started = perf_counter()
    baseline_error = query_error(
        primary_targets,
        primary_targets,
        error_metric=query_spec["error_metric"],
        binary_threshold=binary_threshold,
    )
    baseline_verification = perf_counter() - baseline_verify_started
    replication_targets = query_targets(
        replication.initial_states,
        rule=rule,
        query_spec=query_spec,
    )

    results: list[dict[str, Any]] = []
    for frame_id in CANDIDATE_FRAME_IDS:
        frame_spec = frame_specs[frame_id]
        training_started = perf_counter()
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
        training_cost = perf_counter() - training_started

        inference_started = perf_counter()
        primary_features = frame_features(
            primary.observed_states,
            frame_spec=frame_spec,
            control_tokens=primary.control_tokens,
        )
        primary_predictions = predict_ridge(
            primary_features,
            coefficients,
        )
        shortcut_inference = perf_counter() - inference_started
        verification_started = perf_counter()
        shortcut_error = query_error(
            primary_targets,
            primary_predictions,
            error_metric=query_spec["error_metric"],
            binary_threshold=binary_threshold,
        )
        shortcut_verification = perf_counter() - verification_started

        replication_features = frame_features(
            replication.observed_states,
            frame_spec=frame_spec,
            control_tokens=replication.control_tokens,
        )
        replication_predictions = predict_ridge(
            replication_features,
            coefficients,
        )
        replication_error = query_error(
            replication_targets,
            replication_predictions,
            error_metric=query_spec["error_metric"],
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
            predict_ridge(
                no_geometry_primary,
                no_geometry_coefficients,
            ),
            error_metric=query_spec["error_metric"],
            binary_threshold=binary_threshold,
        )

        permutation_rng = np.random.default_rng(
            int(training.control_tokens[0])
        )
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
            error_metric=query_spec["error_metric"],
            binary_threshold=binary_threshold,
        )

        tolerance = float(query_spec["tolerance"])
        controls = (
            ControlResult(
                name="label_permuted",
                passed=shortcut_error < label_permuted_error,
                details=(
                    f"candidate_error={shortcut_error:.12g};"
                    f"control_error={label_permuted_error:.12g}"
                ),
            ),
            ControlResult(
                name="no_geometry",
                passed=shortcut_error < no_geometry_error,
                details=(
                    f"candidate_error={shortcut_error:.12g};"
                    f"control_error={no_geometry_error:.12g}"
                ),
            ),
            ControlResult(
                name="replication_within_tolerance",
                passed=replication_error <= tolerance,
                details=(
                    f"replication_error={replication_error:.12g};"
                    f"tolerance={tolerance:.12g}"
                ),
            ),
        )
        evaluation_count = primary.initial_states.shape[0]
        query = ReducibilityQuery(
            query_id=str(query_spec["query_id"]),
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
                f"perf-counter-rule-{rule}-{query.query_id}-{frame_id}"
            ),
            unit="wall_time_seconds",
            measurement_method="measured",
            evaluation_queries=evaluation_count,
            amortization_queries=evaluation_count,
            baseline_execution=max(baseline_execution, 1e-12),
            baseline_verification=max(baseline_verification, 0.0),
            frame_construction=0.0,
            training=max(training_cost, 1e-12),
            shortcut_inference=max(shortcut_inference, 1e-12),
            shortcut_verification=max(shortcut_verification, 0.0),
        )
        trial = ShortcutTrial(
            trial_id=f"eca-rule-{rule}-{query.query_id}-{frame_id}",
            system_id=f"eca-rule-{rule}-width-{protocol['systems']['width']}",
            frame_id=frame_id,
            algorithm_class=str(
                protocol["surrogate_policy"]["algorithm_class"]
            ),
            query=query,
            cost_model=cost_model,
            baseline_error=baseline_error,
            shortcut_error=shortcut_error,
            baseline_coverage=1.0,
            shortcut_coverage=float(
                np.isfinite(primary_predictions).mean()
            ),
            minimum_coverage=1.0,
            same_query=True,
            same_evaluation_set=True,
            same_error_metric=True,
            same_tolerance=True,
            held_out_evaluation=True,
            required_controls=REQUIRED_CONTROLS,
            controls=controls,
            minimum_log_gain=float(
                protocol["cost_policy"]["minimum_log_gain"]
            ),
        )
        status = trial.assess()
        results.append(
            {
                "result_id": trial.trial_id,
                "rule": rule,
                "query_id": query.query_id,
                "frame_id": frame_id,
                "assessment": status.value,
                "trial": trial.to_record(),
                "replication": {
                    "split_role": "REPLICATION",
                    "error": replication_error,
                    "within_tolerance": replication_error <= tolerance,
                    "reported_separately": True,
                },
                "control_metrics": {
                    "label_permuted_error": label_permuted_error,
                    "no_geometry_error": no_geometry_error,
                },
            }
        )
    return results


def validate_benchmark_report(
    report: Mapping[str, Any],
    *,
    protocol: Mapping[str, Any],
) -> dict[str, Any]:
    errors: list[str] = []
    protocol_validation = validate_eca_reducibility_protocol(protocol)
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
        or boundary.get("general_irreducibility_claim_authorized") is not False
        or boundary.get("neural_geometry_validation_authorized") is not False
        or boundary.get("raw_latent_or_observed_states_written") is not False
        or boundary.get("negative_results_preserved") is not True
    ):
        errors.append("evidence_boundary_must_be_exact")

    results = report.get("results")
    expected_count = len(RECOGNITION_LIBRARY) * len(QUERY_IDS) * len(
        CANDIDATE_FRAME_IDS
    )
    if not isinstance(results, list) or len(results) != expected_count:
        errors.append("trial_matrix_must_be_complete")
        results = []
    observed_ids: set[str] = set()
    for result in results:
        if not isinstance(result, dict):
            errors.append("result_must_be_object")
            continue
        try:
            trial = ShortcutTrial.from_record(result["trial"])
        except (KeyError, TypeError, ValueError) as exc:
            errors.append(f"invalid_trial_record:{type(exc).__name__}")
            continue
        if trial.trial_id in observed_ids:
            errors.append("trial_ids_must_be_unique")
        observed_ids.add(trial.trial_id)
        if result.get("assessment") != trial.assess().value:
            errors.append("trial_assessment_mismatch")
        if trial.frame_id not in CANDIDATE_FRAME_IDS:
            errors.append("noncandidate_frame_emitted_as_trial")
        if tuple(trial.required_controls) != REQUIRED_CONTROLS:
            errors.append("trial_required_controls_mismatch")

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

    prohibited_keys = {
        "initial_states",
        "observed_states",
        "future_states",
        "raw_payload",
    }
    if prohibited_keys.intersection(_iter_keys(report)):
        errors.append("raw_state_payload_key_present")

    return {
        "schema_version": VALIDATION_SCHEMA_VERSION,
        "claim_classification": "synthetic_report_validation_not_scientific_evidence",
        "valid": not errors,
        "errors": errors,
        "trial_count": len(results),
        "atlas_entry_count": len(entries),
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
            "generated report failed validation: "
            + ",".join(validation["errors"])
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
            {
                "path": path.name,
                "sha256": _file_sha256(path),
            }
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
            errors.extend(
                f"report:{error}" for error in report_validation["errors"]
            )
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
        "schema_version": "so.eca_reducibility_package_validation.v0.1",
        "claim_classification": "package_validation_not_scientific_evidence",
        "valid": not errors,
        "errors": errors,
        "scientific_claim_ready": False,
    }


def assert_path_outside_repo(path: Path, repo_root: Path) -> None:
    resolved_path = path.expanduser().resolve()
    resolved_repo = repo_root.expanduser().resolve()
    if resolved_path == resolved_repo or resolved_repo in resolved_path.parents:
        raise RuntimeError(
            f"refuse to write generated artifacts inside repo: {resolved_path}"
        )


def _assert_split_isolation(splits: Mapping[str, SplitData]) -> None:
    role_sets = {
        role: set(data.latent_instance_ids)
        for role, data in splits.items()
    }
    roles = list(role_sets)
    for index, left_role in enumerate(roles):
        for right_role in roles[index + 1 :]:
            if role_sets[left_role].intersection(role_sets[right_role]):
                raise ValueError("latent instance IDs overlap across split roles")
    latent_digests = {
        data.latent_payload_sha256
        for data in splits.values()
    }
    if len(latent_digests) != len(splits):
        raise ValueError("latent semantic payloads must differ across split roles")


def _semantic_array_sha256(
    instance_ids: tuple[str, ...],
    values: np.ndarray,
) -> str:
    hasher = hashlib.sha256()
    hasher.update("\n".join(instance_ids).encode("utf-8"))
    hasher.update(str(values.shape).encode("ascii"))
    hasher.update(str(values.dtype).encode("ascii"))
    hasher.update(np.ascontiguousarray(values).tobytes())
    return hasher.hexdigest()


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
    lines = [
        "# ECA Reducibility Benchmark v0.1",
        "",
        f"- Claim classification: `{report['claim_classification']}`",
        f"- Trials: {summary['trial_count']}",
        f"- Atlas entries: {summary['atlas_entry_count']}",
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
            "## Boundary",
            "",
            "This package is synthetic ECA evidence only. It does not prove "
            "absolute computational irreducibility and does not validate "
            "neural geometry, SNO, PS, SO, LGD, or OME.",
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
    print(
        json.dumps(
            {
                "output_dir": str(output),
                "claim_classification": REPORT_CLAIM_CLASSIFICATION,
                "scientific_claim_ready": False,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()

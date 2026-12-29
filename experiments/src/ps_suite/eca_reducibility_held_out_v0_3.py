"""One-time held-out execution for the frozen ECA reducibility v0.3 protocol.

The production entry point is capability-gated and writes only digest-bound,
aggregate evidence outside Git.  Pure helpers accept already-realized arrays so
the default test suite can exercise the analysis without materializing the
PRIMARY_EVALUATION or REPLICATION fixtures.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import shutil
from collections.abc import Callable, Mapping, Sequence
from itertools import pairwise
from pathlib import Path
from time import perf_counter
from typing import Any

import numpy as np
from ps_suite.eca_reducibility_benchmark import assert_path_outside_repo, evolve_eca
from ps_suite.eca_reducibility_calibration_v0_3 import (
    _machine_metadata,
    _measure_horizon,
    _operation_count_diagnostic,
    _validate_timing_profiles,
    validate_calibration_lock,
    validate_calibration_package,
)
from ps_suite.eca_reducibility_lineage_v0_3 import (
    rule90_power_of_two_shortcut,
    validate_analysis_spec,
    validate_generator_validation,
)
from ps_suite.eca_reducibility_protocol import canonical_json_sha256, load_json_object
from ps_suite.eca_reducibility_protocol_v0_3 import (
    GUARDRAIL_RULES,
    HORIZONS,
    PROTOCOL_ID,
    REQUIRED_CONTROLS,
    WIDTH,
    validate_eca_reducibility_protocol_v0_3,
)
from ps_suite.reducibility import (
    ControlResult,
    CostModel,
    ReducibilityAtlasEntry,
    ReducibilityQuery,
    ShortcutTrial,
    TrialStatus,
)

REPORT_SCHEMA_VERSION = "so.eca_rule90_held_out_execution.v0.3"
VALIDATION_SCHEMA_VERSION = "so.eca_rule90_held_out_execution_validation.v0.3"
MANIFEST_SCHEMA_VERSION = "so.eca_rule90_held_out_manifest.v0.3"
CLAIM_CLASSIFICATION = (
    "synthetic_known_algebraic_shortcut_held_out_evidence_within_declared_scope"
)
AUTHORIZATION_PHRASE = "I_AUTHORIZE_PRIMARY_AND_REPLICATION_ONCE"
HELD_OUT_ROLES = ("PRIMARY_EVALUATION", "REPLICATION")
EXPECTED_PACKAGE_FILES = (
    "generator_validation.json",
    "analysis_spec.json",
    "calibration_lock.json",
    "held_out_report.json",
    "validation.json",
    "summary.md",
    "manifest.json",
)
PROHIBITED_RAW_KEYS = {
    "initial_states",
    "latent_states",
    "realized_states",
    "future_states",
    "raw_payload",
}
REPORT_TOP_LEVEL_KEYS = {
    "schema_version",
    "artifact_id",
    "claim_classification",
    "protocol_binding",
    "generator_validation_binding",
    "analysis_spec_binding",
    "calibration_lock_binding",
    "execution_implementation",
    "access_audit",
    "fixtures",
    "machine_metadata",
    "role_results",
    "trials",
    "admission_gate",
    "atlas_entries",
    "evidence_boundary",
    "bounded_claim",
    "scientific_claim_ready",
}


def evaluate_realized_role(
    realized: np.ndarray,
    *,
    split_role: str,
    control_seeds: Sequence[int],
    seed_slices: Sequence[tuple[int, int]],
    timing_policy: Mapping[str, Any],
    clock: Callable[[], float] = perf_counter,
) -> dict[str, Any]:
    """Evaluate an already-realized role without selecting or generating seeds."""

    realized = np.asarray(realized, dtype=np.uint8)
    if realized.ndim != 2 or realized.shape[1] != WIDTH:
        raise ValueError(f"realized input must have shape (n, {WIDTH})")
    if not np.isin(realized, (0, 1)).all():
        raise ValueError("realized input must be binary")
    if len(control_seeds) != len(seed_slices) or not seed_slices:
        raise ValueError("control seeds and seed slices must be nonempty and matched")
    if seed_slices[0][0] != 0 or seed_slices[-1][1] != realized.shape[0]:
        raise ValueError("seed slices must cover the realized input")
    if any(start >= stop for start, stop in seed_slices):
        raise ValueError("seed slices must be nonempty")
    if any(left[1] != right[0] for left, right in pairwise(seed_slices)):
        raise ValueError("seed slices must be contiguous")

    horizon_records = []
    for horizon in HORIZONS:
        target = evolve_eca(realized, rule=90, steps=horizon)
        candidate = rule90_power_of_two_shortcut(realized, horizon=horizon)
        controls = _control_predictions(
            realized,
            horizon=horizon,
            control_seeds=control_seeds,
            seed_slices=seed_slices,
        )
        candidate_errors = _cell_errors(target, candidate)
        control_records = {
            name: _prediction_record(target, predicted)
            for name, predicted in controls.items()
        }
        guardrails = {}
        for rule in GUARDRAIL_RULES:
            guardrail_target = evolve_eca(realized, rule=rule, steps=horizon)
            guardrails[str(rule)] = _prediction_record(
                guardrail_target,
                candidate,
            )
        horizon_records.append(
            {
                "horizon": horizon,
                "target_digest": _array_digest(target),
                "candidate_prediction_digest": _array_digest(candidate),
                "candidate_cell_error_by_instance": candidate_errors,
                "candidate_cell_error": float(np.mean(candidate_errors)),
                "candidate_exact": bool(
                    all(error == 0.0 for error in candidate_errors)
                ),
                "controls": control_records,
                "guardrail_rules": guardrails,
                "timing_profile": _measure_horizon(
                    realized,
                    horizon=horizon,
                    timing_policy=timing_policy,
                    clock=clock,
                ),
                "operation_count_diagnostic": _operation_count_diagnostic(
                    instance_count=realized.shape[0],
                    horizon=horizon,
                ),
            }
        )
    return {
        "split_role": split_role,
        "instance_count": int(realized.shape[0]),
        "horizons": horizon_records,
    }


def assess_admission_gate(
    role_results: Sequence[Mapping[str, Any]],
    *,
    lineage_valid: bool,
) -> dict[str, Any]:
    """Evaluate the frozen global gate from independently reported roles."""

    by_role = {str(role["split_role"]): role for role in role_results}
    role_gates: dict[str, Any] = {}
    for role_name in HELD_OUT_ROLES:
        role = by_role.get(role_name)
        if role is None:
            role_gates[role_name] = {
                "present": False,
                "candidate_exact_all_horizons": False,
                "destructive_and_no_geometry_controls_reject": False,
                "guardrail_rules_reject": False,
                "positive_timing_by_horizon": {},
                "longest_adjacent_positive_timing_run": 0,
                "passed": False,
            }
            continue
        horizons = role.get("horizons", [])
        positive = {
            str(item.get("horizon")): bool(
                item.get("timing_profile", {})
                .get("gain_summary", {})
                .get("interval_positive", False)
            )
            for item in horizons
            if isinstance(item, dict)
        }
        exact = len(horizons) == len(HORIZONS) and all(
            item.get("candidate_exact") is True for item in horizons
        )
        destructive = len(horizons) == len(HORIZONS) and all(
            all(
                item.get("controls", {}).get(control_id, {}).get("exact") is False
                for control_id in (
                    "single_shift_ablation",
                    "permuted_frame",
                    "independent_bernoulli_no_geometry",
                )
            )
            for item in horizons
        )
        guardrail = len(horizons) == len(HORIZONS) and all(
            all(
                item.get("guardrail_rules", {}).get(str(rule), {}).get("exact") is False
                for rule in GUARDRAIL_RULES
            )
            for item in horizons
        )
        longest = _longest_adjacent_run(
            [bool(positive.get(str(horizon), False)) for horizon in HORIZONS]
        )
        passed = exact and destructive and guardrail and longest >= 3
        role_gates[role_name] = {
            "present": True,
            "candidate_exact_all_horizons": exact,
            "destructive_and_no_geometry_controls_reject": destructive,
            "guardrail_rules_reject": guardrail,
            "positive_timing_by_horizon": positive,
            "longest_adjacent_positive_timing_run": longest,
            "passed": passed,
        }

    replication_exact = all(
        role_gates[role]["candidate_exact_all_horizons"] for role in HELD_OUT_ROLES
    )
    all_passed = (
        lineage_valid
        and replication_exact
        and all(role_gates[role]["passed"] for role in HELD_OUT_ROLES)
    )
    guardrail_supported_entry_count = sum(
        item.get("guardrail_rules", {}).get(str(rule), {}).get("exact") is True
        for role in role_results
        for item in role.get("horizons", [])
        for rule in GUARDRAIL_RULES
    )
    return {
        "gate_id": "eca_v0_3_rule90_nonidentity_shortcut",
        "lineage_valid": bool(lineage_valid),
        "roles": role_gates,
        "replication_exact": replication_exact,
        "out_of_library": {"rule": 54, "decision": "ABSTAIN"},
        "guardrail_supported_entry_count": guardrail_supported_entry_count,
        "passed": all_passed,
        "failure_action": (
            "none_gate_passed"
            if all_passed
            else "preserve_failure_and_stop_without_posthoc_protocol_widening"
        ),
    }


def build_held_out_report(
    protocol: Mapping[str, Any],
    *,
    generator_validation: Mapping[str, Any],
    analysis_spec: Mapping[str, Any],
    calibration_lock: Mapping[str, Any],
    fixtures: Sequence[Mapping[str, Any]],
    role_results: Sequence[Mapping[str, Any]],
) -> dict[str, Any]:
    """Build a digest-bound report from two independently evaluated roles."""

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
    calibration_check = validate_calibration_lock(
        calibration_lock,
        protocol=protocol,
        generator_validation=generator_validation,
        analysis_spec=analysis_spec,
    )
    lineage_valid = all(
        check["valid"]
        for check in (
            protocol_check,
            generator_check,
            analysis_check,
            calibration_check,
        )
    )
    gate = assess_admission_gate(role_results, lineage_valid=lineage_valid)
    trials = _build_trials(
        protocol,
        role_results=role_results,
        gate=gate,
    )
    atlas_entries: list[dict[str, Any]] = []
    if gate["passed"]:
        for record in trials:
            if record["split_role"] != "PRIMARY_EVALUATION":
                continue
            trial = ShortcutTrial.from_record(record["trial"])
            if trial.assess() is not TrialStatus.SUPPORTED_REDUCIBILITY:
                continue
            atlas_entries.append(
                ReducibilityAtlasEntry.from_trial(
                    entry_id=f"eca-v0.3-rule90-h{trial.query.horizon}",
                    trial=trial,
                    region_spec={
                        "system_family": "elementary_cellular_automata",
                        "rule": 90,
                        "width": WIDTH,
                        "boundary_condition": "periodic",
                        "initial_state_distribution": "seeded_binary_with_frozen_nuisance",
                    },
                    validity_scope=(
                        "synthetic Rule 90 exact-state queries on the frozen primary "
                        "and replication distributions for this host and implementation"
                    ),
                    evidence_artifact="held_out_report.json",
                ).to_record()
            )
    core = {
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
        "calibration_lock_binding": {
            "calibration_lock_id": calibration_lock["artifact_id"],
            "calibration_lock_canonical_sha256": canonical_json_sha256(
                calibration_lock
            ),
        },
        "execution_implementation": {
            "module": "ps_suite.eca_reducibility_held_out_v0_3",
            "source_sha256": _module_sha256(),
            "baseline_algorithm": "full_stepwise_eca_rollout",
            "candidate_algorithm": "rule90_power_of_two_xor_shift_v0",
            "fitted_parameters": False,
        },
        "access_audit": {
            "prerequisite_roles": ["METRIC_TRAINING", "CALIBRATION"],
            "measurement_roles": list(HELD_OUT_ROLES),
            "execution_count_by_role": {role: 1 for role in HELD_OUT_ROLES},
            "calibration_reexecuted_during_held_out_stage": False,
            "authorization_phrase_verified_before_fixture_access": True,
        },
        "fixtures": list(fixtures),
        "machine_metadata": _machine_metadata(),
        "role_results": list(role_results),
        "trials": trials,
        "admission_gate": gate,
        "atlas_entries": atlas_entries,
        "evidence_boundary": {
            "synthetic_known_algebraic_shortcut_only": True,
            "host_relative_timing_evidence": True,
            "population_confidence_interval_claim": False,
            "neural_geometry_validation_authorized": False,
            "architecture_independent_complexity_claim_authorized": False,
            "general_reducibility_claim_authorized": False,
            "absolute_irreducibility_claim_authorized": False,
            "raw_latent_or_realized_or_future_states_written": False,
            "raw_repeat_timing_samples_written": True,
            "negative_results_preserved": True,
        },
        "bounded_claim": (
            protocol["admission_gate"]["claim_if_passed"]
            if gate["passed"]
            else analysis_spec["interpretation_plan"]["negative_result_interpretation"]
        ),
        "scientific_claim_ready": False,
    }
    return {
        "schema_version": REPORT_SCHEMA_VERSION,
        "artifact_id": "eca_rule90_held_out_" + canonical_json_sha256(core)[:16],
        "claim_classification": CLAIM_CLASSIFICATION,
        **core,
    }


def validate_held_out_report(
    report: Mapping[str, Any],
    *,
    protocol: Mapping[str, Any],
    generator_validation: Mapping[str, Any],
    analysis_spec: Mapping[str, Any],
    calibration_lock: Mapping[str, Any],
) -> dict[str, Any]:
    """Validate stored arithmetic, split independence, lineage, and claim limits."""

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
    calibration_check = validate_calibration_lock(
        calibration_lock,
        protocol=protocol,
        generator_validation=generator_validation,
        analysis_spec=analysis_spec,
    )
    if report.get("schema_version") != REPORT_SCHEMA_VERSION:
        errors.append("report_schema_version_mismatch")
    if report.get("claim_classification") != CLAIM_CLASSIFICATION:
        errors.append("report_claim_classification_mismatch")
    if report.get("scientific_claim_ready") is not False:
        errors.append("scientific_claim_ready_must_remain_false")
    if set(report) != REPORT_TOP_LEVEL_KEYS:
        errors.append("report_top_level_fields_mismatch")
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
        "calibration_lock_binding": {
            "calibration_lock_id": calibration_lock.get("artifact_id"),
            "calibration_lock_canonical_sha256": canonical_json_sha256(
                calibration_lock
            ),
        },
    }
    for name, expected in expected_bindings.items():
        if report.get(name) != expected:
            errors.append(f"{name}_mismatch")
    if report.get("execution_implementation") != {
        "module": "ps_suite.eca_reducibility_held_out_v0_3",
        "source_sha256": _module_sha256(),
        "baseline_algorithm": "full_stepwise_eca_rollout",
        "candidate_algorithm": "rule90_power_of_two_xor_shift_v0",
        "fitted_parameters": False,
    }:
        errors.append("execution_implementation_mismatch")
    if report.get("access_audit") != {
        "prerequisite_roles": ["METRIC_TRAINING", "CALIBRATION"],
        "measurement_roles": list(HELD_OUT_ROLES),
        "execution_count_by_role": {role: 1 for role in HELD_OUT_ROLES},
        "calibration_reexecuted_during_held_out_stage": False,
        "authorization_phrase_verified_before_fixture_access": True,
    }:
        errors.append("access_audit_mismatch")
    if PROHIBITED_RAW_KEYS.intersection(_iter_keys(report)):
        errors.append("report_contains_prohibited_raw_state_field")

    fixtures = report.get("fixtures")
    if not _valid_fixture_records(fixtures, protocol=protocol):
        errors.append("fixture_records_invalid")
    roles = report.get("role_results")
    if (
        isinstance(fixtures, list)
        and isinstance(roles, list)
        and [role.get("fixture_binding") for role in roles] != fixtures
    ):
        errors.append("role_fixture_bindings_mismatch")
    role_errors = _validate_role_results(roles, protocol=protocol)
    errors.extend(role_errors)
    lineage_valid = all(
        check["valid"]
        for check in (
            protocol_check,
            generator_check,
            analysis_check,
            calibration_check,
        )
    ) and not any(error.endswith("_binding_mismatch") for error in errors)
    if isinstance(roles, list) and not role_errors:
        expected_gate = assess_admission_gate(roles, lineage_valid=lineage_valid)
        if report.get("admission_gate") != expected_gate:
            errors.append("admission_gate_mismatch")
        else:
            expected_trials = _build_trials(
                protocol,
                role_results=roles,
                gate=expected_gate,
            )
            if report.get("trials") != expected_trials:
                errors.append("trial_records_mismatch")
            expected_atlas = _expected_atlas(expected_trials, gate=expected_gate)
            if report.get("atlas_entries") != expected_atlas:
                errors.append("atlas_entries_mismatch")
            expected_claim = (
                protocol["admission_gate"]["claim_if_passed"]
                if expected_gate["passed"]
                else analysis_spec["interpretation_plan"][
                    "negative_result_interpretation"
                ]
            )
            if report.get("bounded_claim") != expected_claim:
                errors.append("bounded_claim_mismatch")
    evidence = report.get("evidence_boundary")
    if evidence != {
        "synthetic_known_algebraic_shortcut_only": True,
        "host_relative_timing_evidence": True,
        "population_confidence_interval_claim": False,
        "neural_geometry_validation_authorized": False,
        "architecture_independent_complexity_claim_authorized": False,
        "general_reducibility_claim_authorized": False,
        "absolute_irreducibility_claim_authorized": False,
        "raw_latent_or_realized_or_future_states_written": False,
        "raw_repeat_timing_samples_written": True,
        "negative_results_preserved": True,
    }:
        errors.append("evidence_boundary_mismatch")
    core = {
        key: value
        for key, value in report.items()
        if key not in {"schema_version", "artifact_id", "claim_classification"}
    }
    expected_id = "eca_rule90_held_out_" + canonical_json_sha256(core)[:16]
    if report.get("artifact_id") != expected_id:
        errors.append("report_artifact_id_mismatch")
    return {
        "schema_version": VALIDATION_SCHEMA_VERSION,
        "valid": not errors,
        "errors": errors,
        "report_canonical_sha256": canonical_json_sha256(report),
        "held_out_payload_read": True,
        "bounded_gate_passed": bool(
            report.get("admission_gate", {}).get("passed", False)
        )
        if not errors
        else False,
        "scientific_claim_ready": False,
    }


def write_held_out_package(
    *,
    protocol_path: Path,
    calibration_dir: Path,
    output_dir: Path,
    repo_root: Path,
    authorization: str,
    fixture_factory: Callable[[Mapping[str, Any], str], Mapping[str, Any]]
    | None = None,
) -> Path:
    """Execute each frozen held-out role once and write the exact package."""

    if authorization != AUTHORIZATION_PHRASE:
        raise PermissionError("exact one-time held-out authorization phrase required")
    assert_path_outside_repo(calibration_dir, repo_root)
    assert_path_outside_repo(output_dir, repo_root)
    if output_dir.exists() and any(output_dir.iterdir()):
        raise RuntimeError("output directory must be absent or empty")
    protocol = load_json_object(protocol_path)
    package_check = validate_calibration_package(
        calibration_dir,
        protocol=protocol,
    )
    if not package_check["valid"]:
        raise ValueError(
            "invalid calibration package: " + ",".join(package_check["errors"])
        )
    generator = load_json_object(calibration_dir / "generator_validation.json")
    analysis = load_json_object(calibration_dir / "analysis_spec.json")
    calibration = load_json_object(calibration_dir / "calibration_lock.json")
    materialize = fixture_factory or _materialize_role
    materialized = [materialize(protocol, role) for role in HELD_OUT_ROLES]
    fixtures = [item["record"] for item in materialized]
    role_results = [
        {
            "fixture_binding": item["record"],
            **evaluate_realized_role(
                item["realized"],
                split_role=role,
                control_seeds=item["control_seeds"],
                seed_slices=item["seed_slices"],
                timing_policy=protocol["timing_policy"],
            ),
        }
        for role, item in zip(HELD_OUT_ROLES, materialized, strict=True)
    ]
    report = build_held_out_report(
        protocol,
        generator_validation=generator,
        analysis_spec=analysis,
        calibration_lock=calibration,
        fixtures=fixtures,
        role_results=role_results,
    )
    validation = validate_held_out_report(
        report,
        protocol=protocol,
        generator_validation=generator,
        analysis_spec=analysis,
        calibration_lock=calibration,
    )
    if not validation["valid"]:
        raise RuntimeError("generated held-out report failed validation")
    return write_held_out_package_from_report(
        protocol=protocol,
        calibration_dir=calibration_dir,
        output_dir=output_dir,
        repo_root=repo_root,
        report=report,
    )


def write_held_out_package_from_report(
    *,
    protocol: Mapping[str, Any],
    calibration_dir: Path,
    output_dir: Path,
    repo_root: Path,
    report: Mapping[str, Any],
) -> Path:
    """Package a prebuilt report without selecting or generating any fixture."""

    assert_path_outside_repo(calibration_dir, repo_root)
    assert_path_outside_repo(output_dir, repo_root)
    if output_dir.exists() and any(output_dir.iterdir()):
        raise RuntimeError("output directory must be absent or empty")
    package_check = validate_calibration_package(
        calibration_dir,
        protocol=protocol,
    )
    if not package_check["valid"]:
        raise ValueError(
            "invalid calibration package: " + ",".join(package_check["errors"])
        )
    generator = load_json_object(calibration_dir / "generator_validation.json")
    analysis = load_json_object(calibration_dir / "analysis_spec.json")
    calibration = load_json_object(calibration_dir / "calibration_lock.json")
    validation = validate_held_out_report(
        report,
        protocol=protocol,
        generator_validation=generator,
        analysis_spec=analysis,
        calibration_lock=calibration,
    )
    if not validation["valid"]:
        raise ValueError("invalid held-out report: " + ",".join(validation["errors"]))
    output_dir.mkdir(parents=True, exist_ok=True)
    for name in (
        "generator_validation.json",
        "analysis_spec.json",
        "calibration_lock.json",
    ):
        shutil.copy2(calibration_dir / name, output_dir / name)
    _write_json(output_dir / "held_out_report.json", dict(report))
    _write_json(output_dir / "validation.json", validation)
    (output_dir / "summary.md").write_text(_render_summary(report), encoding="utf-8")
    manifest = {
        "schema_version": MANIFEST_SCHEMA_VERSION,
        "exact_file_set": list(EXPECTED_PACKAGE_FILES),
        "files": [
            {"path": name, "sha256": _file_sha256(output_dir / name)}
            for name in EXPECTED_PACKAGE_FILES
            if name != "manifest.json"
        ],
        "bounded_gate_passed": report["admission_gate"]["passed"],
        "scientific_claim_ready": False,
    }
    _write_json(output_dir / "manifest.json", manifest)
    return output_dir


def validate_held_out_package(
    output_dir: Path,
    *,
    protocol: Mapping[str, Any],
) -> dict[str, Any]:
    """Read back the exact seven-file package without regenerating fixtures."""

    errors: list[str] = []
    if not output_dir.is_dir():
        errors.append("package_directory_missing")
        return {"valid": False, "errors": errors, "scientific_claim_ready": False}
    names = sorted(path.name for path in output_dir.iterdir())
    if names != sorted(EXPECTED_PACKAGE_FILES):
        errors.append("package_file_set_mismatch")
    try:
        generator = load_json_object(output_dir / "generator_validation.json")
        analysis = load_json_object(output_dir / "analysis_spec.json")
        calibration = load_json_object(output_dir / "calibration_lock.json")
        report = load_json_object(output_dir / "held_out_report.json")
        expected_validation = validate_held_out_report(
            report,
            protocol=protocol,
            generator_validation=generator,
            analysis_spec=analysis,
            calibration_lock=calibration,
        )
        stored_validation = load_json_object(output_dir / "validation.json")
        if stored_validation != expected_validation:
            errors.append("stored_validation_mismatch")
        manifest = load_json_object(output_dir / "manifest.json")
        if manifest.get("schema_version") != MANIFEST_SCHEMA_VERSION:
            errors.append("manifest_schema_mismatch")
        if manifest.get("exact_file_set") != list(EXPECTED_PACKAGE_FILES):
            errors.append("manifest_file_set_mismatch")
        if (
            manifest.get("bounded_gate_passed")
            is not report.get("admission_gate", {}).get("passed")
            or manifest.get("scientific_claim_ready") is not False
        ):
            errors.append("manifest_claim_boundary_mismatch")
        files = manifest.get("files")
        expected_paths = [
            name for name in EXPECTED_PACKAGE_FILES if name != "manifest.json"
        ]
        if (
            not isinstance(files, list)
            or [item.get("path") for item in files] != expected_paths
        ):
            errors.append("manifest_records_mismatch")
            files = []
        for item in files:
            if _file_sha256(output_dir / item["path"]) != item.get("sha256"):
                errors.append(f"manifest_hash_mismatch:{item['path']}")
        if (output_dir / "summary.md").read_text(encoding="utf-8") != _render_summary(
            report
        ):
            errors.append("summary_mismatch")
        errors.extend(expected_validation["errors"])
    except (OSError, KeyError, TypeError, ValueError) as exc:
        errors.append(f"package_load_error:{type(exc).__name__}")
    return {
        "schema_version": "so.eca_rule90_held_out_package_validation.v0.3",
        "valid": not errors,
        "errors": errors,
        "scientific_claim_ready": False,
    }


def _materialize_role(protocol: Mapping[str, Any], role: str) -> dict[str, Any]:
    if role not in HELD_OUT_ROLES:
        raise ValueError("production materializer accepts held-out roles only")
    spec = _role_spec(protocol, role)
    seeds = spec["seeds"]
    count = int(protocol["systems"]["instances_per_seed"])
    latent_parts: list[np.ndarray] = []
    realized_parts: list[np.ndarray] = []
    seed_slices: list[tuple[int, int]] = []
    for index, latent_seed in enumerate(seeds["latent_generation"]):
        latent = np.random.default_rng(int(latent_seed)).integers(
            0,
            2,
            size=(count, WIDTH),
            dtype=np.uint8,
        )
        realized = _realize_state(
            latent,
            noise_seed=int(seeds["observation_noise"][index]),
            missingness_seed=int(seeds["missingness"][index]),
            policy=protocol["initial_state_realization_policy"],
        )
        start = index * count
        seed_slices.append((start, start + count))
        latent_parts.append(latent)
        realized_parts.append(realized)
    latent_all = np.concatenate(latent_parts, axis=0)
    realized_all = np.concatenate(realized_parts, axis=0)
    record = {
        "split_role": role,
        "latent_instance_id_prefix": spec["latent_instance_id_prefix"],
        "seeds": {
            namespace: [int(seed) for seed in values]
            for namespace, values in seeds.items()
        },
        "instance_count": int(realized_all.shape[0]),
        "width": WIDTH,
        "latent_state_digest": _array_digest(latent_all),
        "realized_system_initial_state_digest": _array_digest(realized_all),
        "binary": bool(np.isin(realized_all, (0, 1)).all()),
        "raw_states_written": False,
    }
    return {
        "record": record,
        "realized": realized_all,
        "control_seeds": [int(seed) for seed in seeds["control_transform"]],
        "seed_slices": seed_slices,
    }


def _control_predictions(
    realized: np.ndarray,
    *,
    horizon: int,
    control_seeds: Sequence[int],
    seed_slices: Sequence[tuple[int, int]],
) -> dict[str, np.ndarray]:
    permuted_parts = []
    no_geometry_parts = []
    for control_seed, (start, stop) in zip(
        control_seeds,
        seed_slices,
        strict=True,
    ):
        seed_sequence = np.random.SeedSequence(int(control_seed))
        permutation_seed, no_geometry_seed = seed_sequence.spawn(2)
        permutation = np.random.default_rng(permutation_seed).permutation(WIDTH)
        permuted_parts.append(realized[start:stop, permutation])
        no_geometry_parts.append(
            np.random.default_rng(no_geometry_seed).integers(
                0,
                2,
                size=realized[start:stop].shape,
                dtype=np.uint8,
            )
        )
    permuted = np.concatenate(permuted_parts, axis=0)
    no_geometry = np.concatenate(no_geometry_parts, axis=0)
    return {
        "single_shift_ablation": np.roll(realized, horizon, axis=1),
        "permuted_frame": rule90_power_of_two_shortcut(
            permuted,
            horizon=horizon,
        ),
        "independent_bernoulli_no_geometry": rule90_power_of_two_shortcut(
            no_geometry,
            horizon=horizon,
        ),
    }


def _build_trials(
    protocol: Mapping[str, Any],
    *,
    role_results: Sequence[Mapping[str, Any]],
    gate: Mapping[str, Any],
) -> list[dict[str, Any]]:
    by_role = {str(role["split_role"]): role for role in role_results}
    records: list[dict[str, Any]] = []
    for role_name in HELD_OUT_ROLES:
        role = by_role[role_name]
        by_horizon = {item["horizon"]: item for item in role["horizons"]}
        other_role = (
            "REPLICATION" if role_name == "PRIMARY_EVALUATION" else "PRIMARY_EVALUATION"
        )
        other_by_horizon = {
            item["horizon"]: item for item in by_role[other_role]["horizons"]
        }
        for horizon in HORIZONS:
            item = by_horizon[horizon]
            samples = item["timing_profile"]["samples"]
            baseline_median = float(
                np.median([sample["baseline_seconds"] for sample in samples])
            )
            shortcut_median = float(
                np.median([sample["shortcut_seconds"] for sample in samples])
            )
            destructive_passes = {
                name: item["controls"][name]["exact"] is False
                for name in (
                    "single_shift_ablation",
                    "permuted_frame",
                    "independent_bernoulli_no_geometry",
                )
            }
            controls = tuple(
                [
                    ControlResult(
                        name=name,
                        passed=passed,
                        details="control rejected by frozen zero-error exact-state gate",
                    )
                    for name, passed in destructive_passes.items()
                ]
                + [
                    ControlResult(
                        name="replication_exact",
                        passed=(
                            item["candidate_exact"] is True
                            and other_by_horizon[horizon]["candidate_exact"] is True
                        ),
                        details="matching primary and replication horizons are exact",
                    ),
                    ControlResult(
                        name="timing_interval_positive",
                        passed=item["timing_profile"]["gain_summary"][
                            "interval_positive"
                        ],
                        details="paired empirical lower log-gain quantile exceeds zero",
                    ),
                    ControlResult(
                        name="guardrail_rule_rejection",
                        passed=all(
                            item["guardrail_rules"][str(rule)]["exact"] is False
                            for rule in GUARDRAIL_RULES
                        ),
                        details="fixed Rule 90 formula fails exact fidelity for Rules 30 and 110",
                    ),
                ]
            )
            query_spec = next(
                query for query in protocol["queries"] if query["horizon"] == horizon
            )
            trial = ShortcutTrial(
                trial_id=f"eca-v0.3-rule90-{role_name.lower()}-h{horizon}",
                system_id=f"eca-rule-90-width-{WIDTH}",
                frame_id="raw_identity",
                algorithm_class="declared_closed_form_algebraic_shortcut",
                query=ReducibilityQuery(
                    query_id=query_spec["query_id"],
                    observable=dict(query_spec["observable"]),
                    horizon=horizon,
                    tolerance=float(query_spec["tolerance"]),
                    error_metric=query_spec["error_metric"],
                    evaluation_distribution_id=f"{PROTOCOL_ID}:{role_name}",
                ),
                cost_model=CostModel(
                    cost_model_id=f"perf-counter-v0.3-{role_name.lower()}-h{horizon}",
                    unit="wall_time_seconds",
                    measurement_method="measured",
                    evaluation_queries=int(role["instance_count"]),
                    amortization_queries=1,
                    baseline_execution=baseline_median,
                    baseline_verification=0.0,
                    frame_construction=0.0,
                    training=0.0,
                    shortcut_inference=shortcut_median,
                    shortcut_verification=0.0,
                ),
                baseline_error=0.0,
                shortcut_error=float(item["candidate_cell_error"]),
                baseline_coverage=1.0,
                shortcut_coverage=1.0,
                minimum_coverage=1.0,
                same_query=True,
                same_evaluation_set=True,
                same_error_metric=True,
                same_tolerance=True,
                held_out_evaluation=True,
                required_controls=tuple(REQUIRED_CONTROLS),
                controls=controls,
                minimum_log_gain=float(protocol["timing_policy"]["minimum_log_gain"]),
            )
            records.append(
                {
                    "split_role": role_name,
                    "horizon": horizon,
                    "assessment": trial.assess().value,
                    "globally_atlas_eligible": bool(
                        gate["passed"]
                        and trial.assess() is TrialStatus.SUPPORTED_REDUCIBILITY
                    ),
                    "cost_accounting_note": (
                        "timed algorithm plus verification totals are assigned to "
                        "execution/inference; verification fields are zero to prevent double counting"
                    ),
                    "trial": trial.to_record(),
                }
            )
    return records


def _expected_atlas(
    trial_records: Sequence[Mapping[str, Any]],
    *,
    gate: Mapping[str, Any],
) -> list[dict[str, Any]]:
    if not gate["passed"]:
        return []
    entries = []
    for record in trial_records:
        if record["split_role"] != "PRIMARY_EVALUATION":
            continue
        trial = ShortcutTrial.from_record(record["trial"])
        if trial.assess() is TrialStatus.SUPPORTED_REDUCIBILITY:
            entries.append(
                ReducibilityAtlasEntry.from_trial(
                    entry_id=f"eca-v0.3-rule90-h{trial.query.horizon}",
                    trial=trial,
                    region_spec={
                        "system_family": "elementary_cellular_automata",
                        "rule": 90,
                        "width": WIDTH,
                        "boundary_condition": "periodic",
                        "initial_state_distribution": "seeded_binary_with_frozen_nuisance",
                    },
                    validity_scope=(
                        "synthetic Rule 90 exact-state queries on the frozen primary "
                        "and replication distributions for this host and implementation"
                    ),
                    evidence_artifact="held_out_report.json",
                ).to_record()
            )
    return entries


def _validate_role_results(
    roles: object,
    *,
    protocol: Mapping[str, Any],
) -> list[str]:
    if not isinstance(roles, list) or [
        role.get("split_role") for role in roles
    ] != list(HELD_OUT_ROLES):
        return ["held_out_roles_must_be_independent_and_ordered"]
    errors: list[str] = []
    expected_count = int(protocol["systems"]["instances_per_seed"]) * 2
    for role in roles:
        role_name = role["split_role"]
        if role.get("instance_count") != expected_count:
            errors.append(f"instance_count_mismatch:{role_name}")
        horizons = role.get("horizons")
        if not isinstance(horizons, list) or [
            item.get("horizon") for item in horizons
        ] != list(HORIZONS):
            errors.append(f"horizon_order_mismatch:{role_name}")
            continue
        timing_errors = _validate_timing_profiles(
            [item.get("timing_profile") for item in horizons],
            protocol=protocol,
        )
        errors.extend(f"{role_name}:{error}" for error in timing_errors)
        for item in horizons:
            horizon = item["horizon"]
            if not _is_sha256(item.get("target_digest")) or not _is_sha256(
                item.get("candidate_prediction_digest")
            ):
                errors.append(f"prediction_digest_invalid:{role_name}:{horizon}")
            expected_diagnostic = _operation_count_diagnostic(
                instance_count=expected_count,
                horizon=horizon,
            )
            if item.get("operation_count_diagnostic") != expected_diagnostic:
                errors.append(f"operation_count_mismatch:{role_name}:{horizon}")
            candidate_errors = item.get("candidate_cell_error_by_instance")
            if not _valid_error_vector(candidate_errors, expected_count):
                errors.append(f"candidate_error_vector_invalid:{role_name}:{horizon}")
                continue
            mean_error = float(np.mean(candidate_errors))
            if not math.isclose(
                float(item.get("candidate_cell_error", -1.0)),
                mean_error,
                rel_tol=0.0,
                abs_tol=1e-15,
            ):
                errors.append(f"candidate_error_mean_mismatch:{role_name}:{horizon}")
            if item.get("candidate_exact") is not all(
                error == 0.0 for error in candidate_errors
            ):
                errors.append(f"candidate_exact_mismatch:{role_name}:{horizon}")
            for group, expected_names in (
                (
                    "controls",
                    (
                        "single_shift_ablation",
                        "permuted_frame",
                        "independent_bernoulli_no_geometry",
                    ),
                ),
                ("guardrail_rules", tuple(str(rule) for rule in GUARDRAIL_RULES)),
            ):
                records = item.get(group)
                if not isinstance(records, dict) or set(records) != set(expected_names):
                    errors.append(f"{group}_records_invalid:{role_name}:{horizon}")
                    continue
                for name, record in records.items():
                    if not _is_sha256(record.get("prediction_digest")):
                        errors.append(
                            f"{group}_prediction_digest_invalid:{role_name}:{horizon}:{name}"
                        )
                    vector = record.get("cell_error_by_instance")
                    if not _valid_error_vector(vector, expected_count):
                        errors.append(
                            f"{group}_error_vector_invalid:{role_name}:{horizon}:{name}"
                        )
                        continue
                    expected_exact = all(error == 0.0 for error in vector)
                    if not math.isclose(
                        float(record.get("cell_error", -1.0)),
                        float(np.mean(vector)),
                        rel_tol=0.0,
                        abs_tol=1e-15,
                    ):
                        errors.append(
                            f"{group}_error_mean_mismatch:{role_name}:{horizon}:{name}"
                        )
                    if record.get("exact") is not expected_exact:
                        errors.append(
                            f"{group}_exact_mismatch:{role_name}:{horizon}:{name}"
                        )
    return errors


def _valid_fixture_records(
    fixtures: object,
    *,
    protocol: Mapping[str, Any],
) -> bool:
    if not isinstance(fixtures, list) or [
        item.get("split_role") for item in fixtures
    ] != list(HELD_OUT_ROLES):
        return False
    for item, role_name in zip(fixtures, HELD_OUT_ROLES, strict=True):
        role = _role_spec(protocol, role_name)
        expected_seeds = {
            namespace: [int(seed) for seed in values]
            for namespace, values in role["seeds"].items()
        }
        if (
            item.get("latent_instance_id_prefix") != role["latent_instance_id_prefix"]
            or item.get("seeds") != expected_seeds
            or item.get("instance_count")
            != int(protocol["systems"]["instances_per_seed"]) * 2
            or item.get("width") != WIDTH
            or not _is_sha256(item.get("latent_state_digest"))
            or not _is_sha256(item.get("realized_system_initial_state_digest"))
            or item.get("binary") is not True
            or item.get("raw_states_written") is not False
        ):
            return False
    return True


def _prediction_record(expected: np.ndarray, predicted: np.ndarray) -> dict[str, Any]:
    errors = _cell_errors(expected, predicted)
    return {
        "prediction_digest": _array_digest(predicted),
        "cell_error_by_instance": errors,
        "cell_error": float(np.mean(errors)),
        "exact": bool(all(error == 0.0 for error in errors)),
    }


def _cell_errors(expected: np.ndarray, predicted: np.ndarray) -> list[float]:
    if expected.shape != predicted.shape:
        raise ValueError("expected and predicted shapes must match")
    return [float(value) for value in np.mean(expected != predicted, axis=1)]


def _valid_error_vector(value: object, count: int) -> bool:
    return (
        isinstance(value, list)
        and len(value) == count
        and all(
            isinstance(item, (int, float))
            and not isinstance(item, bool)
            and math.isfinite(float(item))
            and 0.0 <= float(item) <= 1.0
            for item in value
        )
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


def _role_spec(protocol: Mapping[str, Any], role: str) -> Mapping[str, Any]:
    for item in protocol["split_policy"]["roles"]:
        if item["role"] == role:
            return item
    raise ValueError(f"missing split role: {role}")


def _longest_adjacent_run(values: Sequence[bool]) -> int:
    longest = 0
    current = 0
    for value in values:
        current = current + 1 if value else 0
        longest = max(longest, current)
    return longest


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


def _render_summary(report: Mapping[str, Any]) -> str:
    gate = report["admission_gate"]
    lines = [
        "# ECA reducibility v0.3 held-out execution",
        "",
        f"- Artifact: `{report['artifact_id']}`",
        f"- Global gate passed: `{str(gate['passed']).lower()}`",
        f"- Atlas entries: `{len(report['atlas_entries'])}`",
        f"- Scientific claim ready: `{str(report['scientific_claim_ready']).lower()}`",
        f"- Bounded interpretation: `{report['bounded_claim']}`",
        "",
        "## Independent split gates",
        "",
    ]
    for role in HELD_OUT_ROLES:
        role_gate = gate["roles"][role]
        lines.append(
            f"- `{role}`: passed=`{str(role_gate['passed']).lower()}`, "
            f"longest positive timing run=`{role_gate['longest_adjacent_positive_timing_run']}`"
        )
    lines.extend(
        [
            "",
            (
                "This package supports only the frozen synthetic Rule 90 trial. It does "
                "not validate Neural Geometry metrics or establish global reducibility "
                "or irreducibility."
            ),
            "",
        ]
    )
    return "\n".join(lines)


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--protocol", type=Path, required=True)
    parser.add_argument("--calibration-dir", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--repo-root", type=Path, required=True)
    parser.add_argument("--authorize-held-out-once", required=True)
    args = parser.parse_args(argv)
    output = write_held_out_package(
        protocol_path=args.protocol,
        calibration_dir=args.calibration_dir,
        output_dir=args.output_dir,
        repo_root=args.repo_root,
        authorization=args.authorize_held_out_once,
    )
    protocol = load_json_object(args.protocol)
    validation = validate_held_out_package(output, protocol=protocol)
    report = load_json_object(output / "held_out_report.json")
    print(
        json.dumps(
            {
                "output_dir": str(output),
                "valid": validation["valid"],
                "artifact_id": report["artifact_id"],
                "bounded_gate_passed": report["admission_gate"]["passed"],
                "scientific_claim_ready": False,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()

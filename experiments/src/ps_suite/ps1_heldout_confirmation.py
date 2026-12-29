"""Validate the locked PS-1 seed-404 confirmation package without executing it.

This module is deliberately payload-free. It reads contract metadata and
frozen source files only; it neither imports nor invokes the PS-1 experiment.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

CONTRACT_VERSION = "v4.4.4-ps1-heldout-confirmation-contract"
CONTRACT_STATUS = "LOCKED_UNACCESSED"
EXPECTED_PARENT_BINDINGS = {
    "projects/structural-observability-theory/research-monograph/ps1-constructed-collapse-calibration-v0.1/preregistration.json": "f7d55d406dd485203d99e51305db83b915901a6982d6cce54caa6895d9516097",
    "projects/structural-observability-theory/research-monograph/ps1-constructed-collapse-calibration-v0.1/preregistration.lock.json": "3a6ae62ef4ef6e9b2f56d2555c0b0adcfd1167da9762c7bc462fbb88436b94d3",
    "experiments/contracts/ps1_constructed_collapse_v4_4_3_reference.json": "991adf181237843f0ed56e3f1da16425dc07919d58c3c3139532764218969a7c",
    "projects/structural-observability-theory/projection-shadow-formalism/formal-spec.md": "4dc9fe416319e0e9ac7b97b8dba25920ea2e4a7b6e1fba734de68e128a323918",
    "experiments/requirements-v4.4-lock.txt": "d9241823621c7a4eb7c433a992ae6f1edd1a50f5ba507cf7e03f053e5468f5c1",
}
EXPECTED_EXECUTION_BINDING = {
    "path": "experiments/src/ps_suite/ps1_constructed_collapse.py",
    "sha256": "39b056417378aa8edc472ad7f11239d62c392bee76c8048742bff23273d7fc0a",
}
EXPECTED_FRAMES = {
    "full": [0, 1, 2, 3, 4],
    "task_preserving_sham": [0, 1, 2],
    "task_relevant_restricted": [2, 3, 4],
}
EXPECTED_GATES = {
    "minimum_full_observation_distance": 0.05,
    "minimum_sham_observation_distance": 0.05,
    "maximum_restricted_absolute_difference": 1e-12,
    "minimum_full_decoder_accuracy": 0.95,
    "minimum_sham_decoder_accuracy": 0.95,
    "minimum_restricted_pair_collapse_rate": 1.0,
    "minimum_identical_missing_mask_rate": 1.0,
    "required_pair_count": 32,
}
REQUIRED_PACKAGE_FILES = {
    "README.md",
    "access-state.json",
    "manifest.json",
    "preregistration.json",
    "preregistration.lock.json",
}
EXPECTED_MANIFEST_PATHS = {
    "experiments/scripts/validate_ps1_heldout_confirmation.py",
    "experiments/src/ps_suite/ps1_heldout_confirmation.py",
    "experiments/tests/test_ps1_heldout_confirmation.py",
    "projects/structural-observability-theory/research-monograph/ps1-heldout-confirmation-v0.1/README.md",
    "projects/structural-observability-theory/research-monograph/ps1-heldout-confirmation-v0.1/access-state.json",
    "projects/structural-observability-theory/research-monograph/ps1-heldout-confirmation-v0.1/preregistration.json",
    "projects/structural-observability-theory/research-monograph/ps1-heldout-confirmation-v0.1/preregistration.lock.json",
}
PROHIBITED_RESULT_FILES = {
    "heldout-report.json",
    "heldout_report.json",
    "result-summary.json",
    "result_summary.json",
}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _load_object(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"expected JSON object: {path}")
    return value


def _record_error(errors: list[str], condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def validate_confirmation_package(package_dir: Path, repo_root: Path) -> dict[str, Any]:
    """Validate the result-free confirmation lock and its frozen bindings."""

    package_dir = package_dir.resolve()
    repo_root = repo_root.resolve()
    errors: list[str] = []
    missing = sorted(
        name for name in REQUIRED_PACKAGE_FILES if not (package_dir / name).is_file()
    )
    if missing:
        return {
            "valid": False,
            "errors": [f"missing_package_file:{name}" for name in missing],
            "status": "INVALID_UNACCESSED",
            "execution_authorized": False,
            "heldout_seed_accessed": False,
            "heldout_results_exist": False,
            "execution_path_available": False,
        }

    preregistration_path = package_dir / "preregistration.json"
    lock_path = package_dir / "preregistration.lock.json"
    access_path = package_dir / "access-state.json"
    manifest_path = package_dir / "manifest.json"
    preregistration = _load_object(preregistration_path)
    lock = _load_object(lock_path)
    access = _load_object(access_path)
    manifest = _load_object(manifest_path)
    preregistration_sha256 = sha256_file(preregistration_path)
    lock_sha256 = sha256_file(lock_path)

    _record_error(
        errors,
        preregistration.get("version") == CONTRACT_VERSION,
        "contract_version_mismatch",
    )
    _record_error(
        errors,
        preregistration.get("status") == CONTRACT_STATUS,
        "contract_status_mismatch",
    )
    _record_error(
        errors,
        lock.get("preregistration_sha256") == preregistration_sha256,
        "preregistration_lock_mismatch",
    )
    _record_error(
        errors,
        lock.get("status") == CONTRACT_STATUS
        and lock.get("execution_authorized") is False
        and lock.get("execution_started") is False
        and lock.get("heldout_seed_accessed") is False,
        "lock_access_boundary_mismatch",
    )

    parent_bindings = {
        str(item.get("path")): str(item.get("sha256"))
        for item in preregistration.get("parent_bindings", [])
        if isinstance(item, Mapping)
    }
    _record_error(
        errors,
        parent_bindings == EXPECTED_PARENT_BINDINGS,
        "parent_binding_set_mismatch",
    )
    for relative_path, expected_sha256 in EXPECTED_PARENT_BINDINGS.items():
        path = repo_root / relative_path
        _record_error(errors, path.is_file(), f"missing_parent_binding:{relative_path}")
        if path.is_file():
            _record_error(
                errors,
                sha256_file(path) == expected_sha256,
                f"parent_binding_hash_mismatch:{relative_path}",
            )

    execution_binding = preregistration.get("frozen_execution_binding", {})
    _record_error(
        errors,
        execution_binding.get("path") == EXPECTED_EXECUTION_BINDING["path"]
        and execution_binding.get("sha256") == EXPECTED_EXECUTION_BINDING["sha256"]
        and execution_binding.get("changes_permitted_after_lock") == [],
        "frozen_execution_binding_mismatch",
    )
    execution_source = repo_root / EXPECTED_EXECUTION_BINDING["path"]
    _record_error(errors, execution_source.is_file(), "missing_frozen_execution_source")
    if execution_source.is_file():
        _record_error(
            errors,
            sha256_file(execution_source) == EXPECTED_EXECUTION_BINDING["sha256"],
            "frozen_execution_source_hash_mismatch",
        )

    dataset = preregistration.get("dataset", {})
    _record_error(errors, dataset.get("base_seed") == 404, "heldout_seed_mismatch")
    _record_error(errors, dataset.get("expected_pairs") == 32, "pair_count_mismatch")
    _record_error(
        errors,
        dataset.get("pairs_per_configuration") == 4,
        "pairs_per_configuration_mismatch",
    )
    _record_error(
        errors,
        dataset.get("accessed_before_or_during_this_contract_slice") is False,
        "preregistration_records_heldout_access",
    )
    _record_error(
        errors,
        dataset.get("future_heldout_base_seed") == 505
        and dataset.get("future_heldout_accessed_in_this_slice") is False,
        "frozen_suite_future_seed_contract_mismatch",
    )
    construction = preregistration.get("paired_world_construction", {})
    _record_error(
        errors,
        construction.get("signature_metric_indices") == [0, 1]
        and construction.get("signature_amplitude") == 6.0,
        "constructed_signature_mismatch",
    )
    frames = preregistration.get("frames", {})
    observed_frames = {
        name: frames.get(name, {}).get("retained_metric_indices")
        for name in EXPECTED_FRAMES
    }
    _record_error(errors, observed_frames == EXPECTED_FRAMES, "frame_contract_mismatch")
    gates = preregistration.get("decision_gates", {})
    _record_error(
        errors,
        all(gates.get(name) == value for name, value in EXPECTED_GATES.items()),
        "decision_gate_mismatch",
    )

    expected_access = {
        "status": CONTRACT_STATUS,
        "preregistration_sha256": preregistration_sha256,
        "preregistration_lock_sha256": lock_sha256,
        "heldout_base_seed": 404,
        "execution_authorized": False,
        "execution_started": False,
        "heldout_seed_accessed": False,
        "heldout_results_exist": False,
        "execution_interface_present": False,
    }
    _record_error(
        errors,
        all(access.get(key) == value for key, value in expected_access.items()),
        "access_state_mismatch",
    )
    prereg_access = preregistration.get("access_boundary", {})
    _record_error(
        errors,
        all(
            prereg_access.get(key) is False
            for key in (
                "execution_authorized",
                "execution_started",
                "heldout_seed_accessed",
                "heldout_results_exist",
                "execution_interface_included_in_this_slice",
            )
        ),
        "preregistration_access_boundary_mismatch",
    )
    execution_adapter = preregistration.get("future_execution_adapter", {})
    _record_error(
        errors,
        execution_adapter.get("frozen_callable")
        == "ps_suite.ps1_constructed_collapse.run_calibration_suite"
        and execution_adapter.get("permitted_measurement_changes") == []
        and execution_adapter.get("current_slice_imported_or_called_frozen_callable")
        is False,
        "future_execution_adapter_mismatch",
    )

    present_results = sorted(
        name for name in PROHIBITED_RESULT_FILES if (package_dir / name).exists()
    )
    if present_results:
        errors.extend(f"prohibited_result_file:{name}" for name in present_results)
    _record_error(
        errors,
        not (
            repo_root / "experiments/scripts/run_ps1_heldout_confirmation.py"
        ).exists(),
        "heldout_execution_interface_present",
    )

    non_claims = " ".join(
        str(value).lower()
        for value in preregistration.get("interpretation_plan", {}).get(
            "non_claims", []
        )
    )
    for required_phrase in ("ps-3", "superior", "external", "real-incident"):
        _record_error(
            errors,
            required_phrase in non_claims,
            f"missing_claim_boundary:{required_phrase}",
        )
    _record_error(
        errors,
        preregistration.get("fault_disposition", {}).get("PS3-FINDING-DESIGN-03")
        == "OPEN_BLOCKING",
        "ps3_design_fault_not_open",
    )

    manifest_files = {
        str(item.get("path")): str(item.get("sha256"))
        for item in manifest.get("files", [])
        if isinstance(item, Mapping)
    }
    _record_error(
        errors,
        manifest.get("artifact") == "ps1-heldout-confirmation-manifest-v0.1"
        and manifest.get("status") == CONTRACT_STATUS,
        "manifest_identity_mismatch",
    )
    _record_error(
        errors,
        set(manifest_files) == EXPECTED_MANIFEST_PATHS,
        "manifest_file_set_mismatch",
    )
    for relative_path, expected_sha256 in manifest_files.items():
        path = repo_root / relative_path
        _record_error(errors, path.is_file(), f"missing_manifest_file:{relative_path}")
        if path.is_file():
            _record_error(
                errors,
                sha256_file(path) == expected_sha256,
                f"manifest_hash_mismatch:{relative_path}",
            )

    return {
        "valid": not errors,
        "errors": errors,
        "status": CONTRACT_STATUS if not errors else "INVALID_UNACCESSED",
        "execution_authorized": False,
        "heldout_seed_accessed": False,
        "heldout_results_exist": False,
        "execution_path_available": False,
        "ps3_causal_gate_status": "OPEN_BLOCKING",
    }

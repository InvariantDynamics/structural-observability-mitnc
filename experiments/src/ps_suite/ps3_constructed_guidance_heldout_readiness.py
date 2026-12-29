"""Validate seed-606 execution readiness without accessing the seed."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

READINESS_STATUS = "EXECUTION_READY_UNACCESSED"
EXPECTED_BASE_SEED = 606
EXPECTED_CONTRACT_PREREGISTRATION_SHA256 = (
    "50de7029bd7c3fc76df6d7793aa88bd99558c49eb375fc2e56b982b17a4b1212"
)
EXPECTED_CONTRACT_LOCK_SHA256 = (
    "49de6bebbe970cc44c1737e0c34f1436ac46e2904d757ee953d5ae27d548efa9"
)
REQUIRED_PACKAGE_FILES = {
    "README.md",
    "access-state.json",
    "fault-findings.jsonl",
    "implementation-lock.json",
    "manifest.json",
    "resolution-events.jsonl",
}
EXPECTED_IMPLEMENTATION_PATHS = {
    "experiments/src/ps_suite/ps3_constructed_guidance_heldout_execution.py",
    "experiments/scripts/execute_ps3_guidance_seed606_once.py",
    "experiments/tests/test_ps3_constructed_guidance_heldout_execution.py",
}
EXPECTED_MANIFEST_PATHS = {
    *EXPECTED_IMPLEMENTATION_PATHS,
    "experiments/src/ps_suite/ps3_constructed_guidance_heldout_readiness.py",
    "experiments/scripts/validate_ps3_constructed_guidance_heldout_readiness.py",
    "experiments/tests/test_ps3_constructed_guidance_heldout_readiness.py",
    "projects/structural-observability-theory/research-monograph/ps3-constructed-guidance-heldout-execution-readiness-v0.1/README.md",
    "projects/structural-observability-theory/research-monograph/ps3-constructed-guidance-heldout-execution-readiness-v0.1/access-state.json",
    "projects/structural-observability-theory/research-monograph/ps3-constructed-guidance-heldout-execution-readiness-v0.1/fault-findings.jsonl",
    "projects/structural-observability-theory/research-monograph/ps3-constructed-guidance-heldout-execution-readiness-v0.1/implementation-lock.json",
    "projects/structural-observability-theory/research-monograph/ps3-constructed-guidance-heldout-execution-readiness-v0.1/resolution-events.jsonl",
}
PROHIBITED_RESULT_FILES = {
    "constructed-guidance-report.json",
    "constructed-guidance-report.md",
    "execution-state.json",
    "preaccess-validation.json",
    "result-summary.json",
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


def _error(errors: list[str], condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def validate_readiness(package_dir: Path, repo_root: Path) -> dict[str, Any]:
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
            "seed_606_accessed": False,
            "results_exist": False,
        }

    access = _load_object(package_dir / "access-state.json")
    implementation_lock = _load_object(package_dir / "implementation-lock.json")
    manifest = _load_object(package_dir / "manifest.json")
    expected_access = {
        "status": READINESS_STATUS,
        "base_seed": EXPECTED_BASE_SEED,
        "execution_interface_present": True,
        "execution_authorized": False,
        "execution_started": False,
        "seed_606_accessed": False,
        "results_exist": False,
        "rerun_authorized": False,
    }
    _error(
        errors,
        all(access.get(name) == value for name, value in expected_access.items()),
        "access_state_mismatch",
    )

    contract_package = (
        repo_root / "projects/structural-observability-theory/research-monograph/"
        "ps3-constructed-guidance-heldout-v0.1"
    )
    contract_preregistration = contract_package / "preregistration.json"
    contract_lock = contract_package / "preregistration.lock.json"
    _error(
        errors,
        contract_preregistration.is_file()
        and sha256_file(contract_preregistration)
        == EXPECTED_CONTRACT_PREREGISTRATION_SHA256,
        "contract_preregistration_binding_mismatch",
    )
    _error(
        errors,
        contract_lock.is_file()
        and sha256_file(contract_lock) == EXPECTED_CONTRACT_LOCK_SHA256,
        "contract_lock_binding_mismatch",
    )
    _error(
        errors,
        implementation_lock.get("artifact")
        == "ps3-constructed-guidance-seed606-implementation-lock-v0.1"
        and implementation_lock.get("status") == READINESS_STATUS
        and implementation_lock.get("base_seed") == EXPECTED_BASE_SEED
        and implementation_lock.get("execution_authorized") is False
        and implementation_lock.get("seed_606_accessed") is False,
        "implementation_lock_identity_or_access_mismatch",
    )
    _error(
        errors,
        implementation_lock.get("contract_preregistration_sha256")
        == EXPECTED_CONTRACT_PREREGISTRATION_SHA256
        and implementation_lock.get("contract_lock_sha256")
        == EXPECTED_CONTRACT_LOCK_SHA256,
        "implementation_contract_binding_mismatch",
    )

    implementation_files = {
        str(item.get("path")): str(item.get("sha256"))
        for item in implementation_lock.get("implementation_files", [])
        if isinstance(item, Mapping)
    }
    _error(
        errors,
        set(implementation_files) == EXPECTED_IMPLEMENTATION_PATHS,
        "implementation_file_set_mismatch",
    )
    for relative_path, expected_sha256 in implementation_files.items():
        path = repo_root / relative_path
        _error(errors, path.is_file(), f"missing_implementation_file:{relative_path}")
        if path.is_file():
            _error(
                errors,
                sha256_file(path) == expected_sha256,
                f"implementation_hash_mismatch:{relative_path}",
            )

    manifest_files = {
        str(item.get("path")): str(item.get("sha256"))
        for item in manifest.get("files", [])
        if isinstance(item, Mapping)
    }
    _error(
        errors,
        manifest.get("artifact")
        == "ps3-constructed-guidance-heldout-execution-readiness-manifest-v0.1"
        and manifest.get("status") == READINESS_STATUS,
        "manifest_identity_mismatch",
    )
    _error(
        errors,
        set(manifest_files) == EXPECTED_MANIFEST_PATHS,
        "manifest_file_set_mismatch",
    )
    for relative_path, expected_sha256 in manifest_files.items():
        path = repo_root / relative_path
        _error(errors, path.is_file(), f"missing_manifest_file:{relative_path}")
        if path.is_file():
            _error(
                errors,
                sha256_file(path) == expected_sha256,
                f"manifest_hash_mismatch:{relative_path}",
            )

    for name in PROHIBITED_RESULT_FILES:
        _error(errors, not (package_dir / name).exists(), f"result_file_present:{name}")
    return {
        "valid": not errors,
        "errors": errors,
        "status": READINESS_STATUS if not errors else "INVALID_UNACCESSED",
        "base_seed": EXPECTED_BASE_SEED,
        "execution_interface_present": True,
        "execution_authorized": False,
        "seed_606_accessed": False,
        "results_exist": False,
        "separate_explicit_authorization_required": True,
    }

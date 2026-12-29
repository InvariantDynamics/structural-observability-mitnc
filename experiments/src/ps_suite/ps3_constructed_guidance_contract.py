"""Validate the result-free PS-3 constructed-guidance contract."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

CONTRACT_VERSION = "v4.4.5-ps3-constructed-guidance-attribution-contract"
CONTRACT_STATUS = "LOCKED_UNACCESSED"
EXPECTED_BINDINGS = {
    "projects/structural-observability-theory/projection-shadow-formalism/formal-spec.md": "4dc9fe416319e0e9ac7b97b8dba25920ea2e4a7b6e1fba734de68e128a323918",
    "projects/structural-observability-theory/research-monograph/paired-attribution-ps-v4-4-2-v0.1/preregistration.json": "abaf11b03f2319c13a6064be8c9f8d2220d344e37ffb0f6672f76ff10ae04aa2",
    "projects/structural-observability-theory/research-monograph/paired-attribution-ps-v4-4-2-v0.1/result-summary.json": "91be2fc009a0b6302043c03842fdc6bb492997a5a84cb7a68454598c578c9975",
    "experiments/contracts/ps3_paired_attribution_v4_4_2_reference.json": "498e313e3a983cd7104387e07b2274bc0f4cb60d5a94f8fc07c4a5a89d3f463a",
    "projects/structural-observability-theory/research-monograph/ps1-heldout-confirmation-execution-v0.1/result-summary.json": "bbfeb419392e37261e4d5f86aabcbca8294a7696f90e4faa1e189e86a2b2fc4e",
    "projects/structural-observability-theory/research-monograph/ps1-heldout-confirmation-execution-v0.1/manifest.json": "8f5afb17d9e6d6af62d35a809db15c5bf5e49c199f05c29579d1135a27203d01",
    "experiments/contracts/ps1_heldout_confirmation_v4_4_4_reference.json": "4d3f5ecf1b4404d8ff5e5be38549afa1b97d902b7e50ca761f0d652aeb703d59",
    "experiments/src/ps_suite/ps1_constructed_collapse.py": "39b056417378aa8edc472ad7f11239d62c392bee76c8048742bff23273d7fc0a",
}
EXPECTED_ARMS = {
    "full": [0, 1, 2, 3, 4],
    "task_preserving_sham": [0, 1, 2],
    "task_relevant_restricted": [2, 3, 4],
}
EXPECTED_GATES = {
    "required_paired_world_units": 32,
    "minimum_identical_missing_mask_rate": 1.0,
    "minimum_ps1_full_distinction_rate": 0.95,
    "minimum_ps1_sham_preservation_rate": 0.95,
    "minimum_ps1_restricted_collapse_rate": 1.0,
    "maximum_sham_minus_full_loss_upper_bound": 0.05,
    "minimum_primary_effect_lower_bound": 0.45,
    "minimum_guidance_divergence_lower_bound": 0.45,
}
REQUIRED_PACKAGE_FILES = {
    "README.md",
    "access-state.json",
    "manifest.json",
    "preregistration.json",
    "preregistration.lock.json",
}
EXPECTED_MANIFEST_PATHS = {
    "experiments/scripts/validate_ps3_constructed_guidance_contract.py",
    "experiments/src/ps_suite/ps3_constructed_guidance_contract.py",
    "experiments/tests/test_ps3_constructed_guidance_contract.py",
    "projects/structural-observability-theory/research-monograph/ps3-constructed-guidance-attribution-v0.1/README.md",
    "projects/structural-observability-theory/research-monograph/ps3-constructed-guidance-attribution-v0.1/access-state.json",
    "projects/structural-observability-theory/research-monograph/ps3-constructed-guidance-attribution-v0.1/preregistration.json",
    "projects/structural-observability-theory/research-monograph/ps3-constructed-guidance-attribution-v0.1/preregistration.lock.json",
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


def _declared_bindings(preregistration: Mapping[str, Any]) -> dict[str, str]:
    lineage = preregistration.get("evidence_lineage", {})
    prior = lineage.get("failed_prior_ps3_attempt", {})
    confirmed = lineage.get("confirmed_ps1_measurement", {})
    formal = lineage.get("formal_contract", {})
    measurement = preregistration.get("frozen_measurement_binding", {})
    return {
        str(formal.get("path")): str(formal.get("sha256")),
        str(prior.get("preregistration_path")): str(
            prior.get("preregistration_sha256")
        ),
        str(prior.get("result_path")): str(prior.get("result_sha256")),
        str(prior.get("reference_path")): str(prior.get("reference_sha256")),
        str(confirmed.get("result_path")): str(confirmed.get("result_sha256")),
        str(confirmed.get("manifest_path")): str(confirmed.get("manifest_sha256")),
        str(confirmed.get("reference_path")): str(confirmed.get("reference_sha256")),
        str(measurement.get("path")): str(measurement.get("sha256")),
    }


def validate_contract(package_dir: Path, repo_root: Path) -> dict[str, Any]:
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
            "seed_505_accessed": False,
            "results_exist": False,
            "ps3_design_fault_status": "OPEN_BLOCKING",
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

    _error(
        errors,
        preregistration.get("version") == CONTRACT_VERSION,
        "contract_version_mismatch",
    )
    _error(
        errors,
        preregistration.get("status") == CONTRACT_STATUS,
        "contract_status_mismatch",
    )
    _error(
        errors,
        lock.get("preregistration_sha256") == preregistration_sha256,
        "preregistration_lock_mismatch",
    )
    _error(
        errors,
        lock.get("status") == CONTRACT_STATUS
        and lock.get("execution_authorized") is False
        and lock.get("execution_started") is False
        and lock.get("seed_505_accessed") is False,
        "lock_access_boundary_mismatch",
    )

    declared_bindings = _declared_bindings(preregistration)
    _error(
        errors,
        declared_bindings == EXPECTED_BINDINGS,
        "binding_set_mismatch",
    )
    for relative_path, expected_sha256 in EXPECTED_BINDINGS.items():
        path = repo_root / relative_path
        _error(errors, path.is_file(), f"missing_binding:{relative_path}")
        if path.is_file():
            _error(
                errors,
                sha256_file(path) == expected_sha256,
                f"binding_hash_mismatch:{relative_path}",
            )

    dataset = preregistration.get("dataset", {})
    _error(errors, dataset.get("base_seed") == 505, "seed_505_mismatch")
    _error(
        errors,
        dataset.get("expected_paired_world_units") == 32
        and dataset.get("world_decisions_per_arm") == 64,
        "sample_contract_mismatch",
    )
    _error(
        errors,
        dataset.get("accessed_before_or_during_this_contract_slice") is False
        and dataset.get("future_unread_seed_accessed") is False,
        "dataset_access_boundary_mismatch",
    )
    construction = preregistration.get("paired_world_construction", {})
    _error(
        errors,
        construction.get("signature_metric_indices") == [0, 1]
        and construction.get("signature_amplitude") == 6.0,
        "constructed_signature_mismatch",
    )
    arms = preregistration.get("arms", {})
    observed_arms = {
        name: arms.get(name, {}).get("retained_metric_indices")
        for name in EXPECTED_ARMS
    }
    _error(errors, observed_arms == EXPECTED_ARMS, "arm_contract_mismatch")
    _error(
        errors,
        preregistration.get("decision_policy", {}).get("shared_across_arms") is True
        and preregistration.get("decision_policy", {}).get("learned_or_tuned") is False,
        "decision_policy_mismatch",
    )
    _error(
        errors,
        preregistration.get("analysis", {}).get("primary_unit")
        == "paired-world unit; the two world decisions are not treated as independent samples"
        and preregistration.get("analysis", {}).get("exclusions_after_access") == [],
        "analysis_unit_or_exclusion_mismatch",
    )
    gates = preregistration.get("decision_gates", {})
    _error(
        errors,
        all(gates.get(name) == value for name, value in EXPECTED_GATES.items()),
        "decision_gate_mismatch",
    )

    access_boundary = preregistration.get("access_boundary", {})
    _error(
        errors,
        all(
            access_boundary.get(name) is False
            for name in (
                "execution_authorized",
                "execution_started",
                "seed_505_accessed",
                "results_exist",
                "execution_interface_included_in_this_slice",
            )
        ),
        "preregistration_access_boundary_mismatch",
    )
    expected_access = {
        "status": CONTRACT_STATUS,
        "preregistration_sha256": preregistration_sha256,
        "preregistration_lock_sha256": lock_sha256,
        "base_seed": 505,
        "execution_authorized": False,
        "execution_started": False,
        "seed_505_accessed": False,
        "results_exist": False,
        "execution_interface_present": False,
    }
    _error(
        errors,
        all(access.get(name) == value for name, value in expected_access.items()),
        "access_state_mismatch",
    )
    _error(
        errors,
        not (
            repo_root / "experiments/scripts/execute_ps3_constructed_guidance_once.py"
        ).exists(),
        "execution_interface_present",
    )

    non_claims = " ".join(
        str(value).lower()
        for value in preregistration.get("interpretation_plan", {}).get(
            "non_claims", []
        )
    )
    for phrase in (
        "superior",
        "natural observer frames",
        "external replication",
        "prior negative",
        "empirical ps-3",
    ):
        _error(errors, phrase in non_claims, f"missing_claim_boundary:{phrase}")
    _error(
        errors,
        preregistration.get("fault_disposition_before_execution", {}).get(
            "PS3-FINDING-DESIGN-03"
        )
        == "OPEN_BLOCKING; prospective constructed repair designed but not executed",
        "ps3_design_fault_not_open",
    )

    manifest_files = {
        str(item.get("path")): str(item.get("sha256"))
        for item in manifest.get("files", [])
        if isinstance(item, Mapping)
    }
    _error(
        errors,
        manifest.get("artifact") == "ps3-constructed-guidance-attribution-manifest-v0.1"
        and manifest.get("status") == CONTRACT_STATUS,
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

    return {
        "valid": not errors,
        "errors": errors,
        "status": CONTRACT_STATUS if not errors else "INVALID_UNACCESSED",
        "execution_authorized": False,
        "seed_505_accessed": False,
        "results_exist": False,
        "ps3_design_fault_status": "OPEN_BLOCKING",
        "prior_negative_result_preserved": True,
    }

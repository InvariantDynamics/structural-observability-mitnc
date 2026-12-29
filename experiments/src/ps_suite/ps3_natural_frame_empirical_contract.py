"""Validate the result-free PS-3 natural-frame empirical design skeleton."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

CONTRACT_VERSION = "v4.5.0-ps3-natural-frame-empirical-design"
CONTRACT_STATUS = "DESIGN_LOCKED_DATASET_UNBOUND_EXECUTION_BLOCKED"
EXPECTED_CONTRACT_SHA256 = (
    "8d33d2c7c8a5345a77c6574822e15f7d968bc4a55e7b666a54de0cbd2f36984f"
)
EXPECTED_LOCK_SHA256 = (
    "96a1d154d7639951e9e0c1a0caf4df216fb17204af92cf89bb57bb20b5e47238"
)
PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-empirical-design-v0.1"
)
REQUIRED_PACKAGE_FILES = {
    "README.md",
    "access-state.json",
    "design-contract.json",
    "design.lock.json",
    "fault-findings.jsonl",
    "manifest.json",
    "resolution-events.jsonl",
}
EXPECTED_MANIFEST_PATHS = {
    "experiments/scripts/validate_ps3_natural_frame_empirical_contract.py",
    "experiments/src/ps_suite/ps3_natural_frame_empirical_contract.py",
    "experiments/tests/test_ps3_natural_frame_empirical_contract.py",
    f"{PACKAGE_RELATIVE}/README.md",
    f"{PACKAGE_RELATIVE}/access-state.json",
    f"{PACKAGE_RELATIVE}/design-contract.json",
    f"{PACKAGE_RELATIVE}/design.lock.json",
    f"{PACKAGE_RELATIVE}/fault-findings.jsonl",
    f"{PACKAGE_RELATIVE}/resolution-events.jsonl",
}
EXPECTED_SOURCE_BINDINGS = {
    "projects/structural-observability-theory/projection-shadow-formalism/formal-spec.md": (
        "4dc9fe416319e0e9ac7b97b8dba25920ea2e4a7b6e1fba734de68e128a323918"
    ),
    "projects/structural-observability-theory/research-monograph/critical-band-empirical-gate-ps-3-v0.1/gate-report.md": (
        "f5e8b319bd204cbafd4d14db1a3843d12a4126a58a548973ed46dd7f1c493862"
    ),
    "projects/structural-observability-theory/research-monograph/ps3-constructed-guidance-heldout-execution-v0.1/result-summary.json": (
        "2eac61db20fdb474d89ec53fb1a815d6dce3b57314e30d45ed11f13e11732c1d"
    ),
    "projects/structural-observability-theory/research-monograph/ps3-constructed-guidance-heldout-execution-v0.1/manifest.json": (
        "e5253f8a8be7485e01b0dbe92b70c835bc7678c93bf16b1dc391cc7841839161"
    ),
    "projects/perceptual-shadows/papers/v4/sections/01_introduction.tex": (
        "d6e297f1ed8df5e89dec44ab97c455dd8aecf2badbc6a1cdc1b382b9792be546"
    ),
    "projects/perceptual-shadows/papers/v4/sections/04_perceptual_shadow_projection.tex": (
        "dc1c149e9362bb98a0baf50d6a9ca2d7735ca96cac7331fd721791cad4a797e8"
    ),
    "projects/perceptual-shadows/papers/v4/sections/08_discussion_limits.tex": (
        "ebf66a9ff6be915f9e8b407fa9e1535b738f45b0598e28b539b9cdc797c9101d"
    ),
    "projects/perceptual-shadows/papers/v4/sections/09_conclusion.tex": (
        "d556beb4d6c92bc8f9766410cedb4898e4cb838ceb2d1d84183f8f353b7153d6"
    ),
}
PROHIBITED_RESULT_FILES = {
    "execution-receipt.json",
    "result-summary.json",
    "results.json",
    "results.md",
}
PROHIBITED_IMPLEMENTATION_PATHS = {
    "experiments/scripts/run_ps3_natural_frame_once.py",
    "experiments/src/ps_suite/ps3_natural_frame_execution.py",
}
UNBOUND_DATASET_FIELDS = {
    "dataset_id",
    "domain",
    "task",
    "action_space",
    "outcome_definition",
    "loss_function",
    "case_count",
    "cluster_definition",
    "time_range",
    "dataset_hash",
    "license_and_use_authority",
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


def _declared_source_bindings(contract: Mapping[str, Any]) -> dict[str, str]:
    lineage = contract.get("evidence_lineage", {})
    formal = lineage.get("formal_ps3_contract", {})
    gate = lineage.get("legacy_empirical_gate", {})
    calibration = lineage.get("constructed_calibration", {})
    paper = lineage.get("perceptual_shadows_v4", {})
    return {
        str(formal.get("path")): str(formal.get("sha256")),
        str(gate.get("path")): str(gate.get("sha256")),
        str(calibration.get("result_path")): str(
            calibration.get("result_sha256")
        ),
        str(calibration.get("manifest_path")): str(
            calibration.get("manifest_sha256")
        ),
        str(paper.get("introduction_path")): str(
            paper.get("introduction_sha256")
        ),
        str(paper.get("projection_path")): str(paper.get("projection_sha256")),
        str(paper.get("limits_path")): str(paper.get("limits_sha256")),
        str(paper.get("conclusion_path")): str(paper.get("conclusion_sha256")),
    }


def _manifest_path(
    relative_path: str,
    package_dir: Path,
    repo_root: Path,
) -> Path:
    path = Path(relative_path)
    try:
        package_child = path.relative_to(PACKAGE_RELATIVE)
    except ValueError:
        return repo_root / path
    return package_dir / package_child


def _jsonl_objects(path: Path) -> list[dict[str, Any]]:
    values: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        value = json.loads(line)
        if not isinstance(value, dict):
            raise ValueError(f"expected JSON object per line: {path}")
        values.append(value)
    return values


def validate_contract(package_dir: Path, repo_root: Path) -> dict[str, Any]:
    """Return a fail-closed validation report without reading any dataset."""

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
            "status": "INVALID_DATASET_UNBOUND",
            "dataset_selected": False,
            "dataset_access_authorized": False,
            "dataset_accessed": False,
            "execution_authorized": False,
            "results_exist": False,
            "natural_frame_fault_status": "OPEN_BLOCKING",
        }

    contract_path = package_dir / "design-contract.json"
    lock_path = package_dir / "design.lock.json"
    access_path = package_dir / "access-state.json"
    manifest_path = package_dir / "manifest.json"
    contract = _load_object(contract_path)
    lock = _load_object(lock_path)
    access = _load_object(access_path)
    manifest = _load_object(manifest_path)
    contract_sha256 = sha256_file(contract_path)
    lock_sha256 = sha256_file(lock_path)

    _error(
        errors,
        contract.get("version") == CONTRACT_VERSION,
        "contract_version_mismatch",
    )
    _error(
        errors,
        contract.get("status") == CONTRACT_STATUS,
        "contract_status_mismatch",
    )
    _error(
        errors,
        contract_sha256 == EXPECTED_CONTRACT_SHA256,
        "unexpected_design_contract_hash",
    )
    _error(errors, lock_sha256 == EXPECTED_LOCK_SHA256, "unexpected_lock_hash")
    _error(
        errors,
        lock.get("design_contract_sha256") == contract_sha256,
        "design_lock_mismatch",
    )

    false_boundary_fields = (
        "dataset_selected",
        "dataset_access_authorized",
        "dataset_accessed",
        "evaluation_partition_accessed",
        "implementation_included",
        "execution_authorized",
        "execution_started",
        "results_exist",
    )
    _error(
        errors,
        lock.get("status") == CONTRACT_STATUS
        and all(lock.get(name) is False for name in false_boundary_fields)
        and lock.get("fault_status") == "OPEN_BLOCKING",
        "lock_boundary_mismatch",
    )

    declared_bindings = _declared_source_bindings(contract)
    _error(
        errors,
        declared_bindings == EXPECTED_SOURCE_BINDINGS,
        "source_binding_set_mismatch",
    )
    for relative_path, expected_sha256 in EXPECTED_SOURCE_BINDINGS.items():
        path = repo_root / relative_path
        _error(errors, path.is_file(), f"missing_source_binding:{relative_path}")
        if path.is_file():
            _error(
                errors,
                sha256_file(path) == expected_sha256,
                f"source_binding_hash_mismatch:{relative_path}",
            )

    taxonomy = contract.get("reference_taxonomy", {})
    outcome = contract.get("independent_outcome_contract", {})
    _error(
        errors,
        outcome.get("reference_class") == "R2_REALIZED_EMPIRICAL"
        and outcome.get("oracle_claim_permitted") is False,
        "realized_empirical_reference_mismatch",
    )
    _error(
        errors,
        "not oracle" in str(taxonomy.get("realized_empirical_reference", "")).lower()
        and "may not be relabeled as oracle" in str(
            taxonomy.get("prohibited_reference_substitution", "")
        ).lower(),
        "oracle_substitution_boundary_missing",
    )
    _error(
        errors,
        "not supplied to the tested decision policy"
        in str(outcome.get("required_source", "")).lower()
        and "may not leak" in str(outcome.get("time_rule", "")).lower()
        and "not know" in str(outcome.get("adjudicator_independence", "")).lower(),
        "independent_outcome_or_blinding_missing",
    )

    study_unit = contract.get("study_unit", {})
    _error(
        errors,
        study_unit.get("primary_unit") == "operational case or incident"
        and "not be counted as independent" in str(
            study_unit.get("independence_rule", "")
        ),
        "independent_case_unit_mismatch",
    )
    frame = contract.get("frame_contract", {})
    natural = frame.get("natural_restricted", {})
    sham = frame.get("task_preserving_sham", {})
    policy = frame.get("shared_policy", {})
    natural_text = " ".join(str(value).lower() for value in natural.values())
    sham_text = " ".join(str(value).lower() for value in sham.values())
    _error(
        errors,
        "existed before outcome" in natural_text
        and "no channel may be removed after inspecting" in natural_text
        and "no synthetic mask" in natural_text,
        "natural_frame_provenance_mismatch",
    )
    _error(
        errors,
        all(
            phrase in sham_text
            for phrase in (
                "outcome-blind",
                "same declared evidence budget",
                "preserving the task-relevant distinction",
                "resource parity",
            )
        ),
        "matched_sham_contract_mismatch",
    )
    _error(
        errors,
        "one fixed" in str(policy.get("rule", "")).lower()
        and "no per-arm retraining" in str(
            policy.get("learning_boundary", "")
        ).lower(),
        "shared_policy_contract_mismatch",
    )

    endpoints = contract.get("endpoint_skeleton", {})
    _error(
        errors,
        endpoints.get("primary_estimand")
        == "Mean paired case-level loss under natural restricted frame minus mean paired case-level loss under task-preserving sham.",
        "primary_estimand_mismatch",
    )
    _error(
        errors,
        "reference observation preserves" in str(endpoints.get("ps1_gate", "")).lower()
        and "natural restricted frame changes" in str(
            endpoints.get("downstream_gate", "")
        ).lower(),
        "ps1_or_downstream_gate_missing",
    )

    analysis = contract.get("analysis_skeleton", {})
    expected_unbound_analysis = {
        "minimum_practically_important_difference": (
            "UNBOUND_REQUIRES_DOMAIN_CONSEQUENCE_JUSTIFICATION"
        ),
        "sample_size_and_power": (
            "UNBOUND_REQUIRES_EFFECT_SCALE_BASE_RATE_CLUSTERING_AND_MISSINGNESS"
        ),
        "confidence_level": "UNBOUND_BEFORE_EVALUATION_ACCESS",
        "resampling_or_model": "UNBOUND_BEFORE_EVALUATION_ACCESS",
        "multiplicity": "UNBOUND_BEFORE_EVALUATION_ACCESS",
    }
    _error(
        errors,
        all(analysis.get(name) == value for name, value in expected_unbound_analysis.items()),
        "analysis_binding_premature_or_mismatched",
    )
    _error(
        errors,
        "repeated timepoints are not resampled as independent" in str(
            analysis.get("primary_uncertainty", "")
        ).lower(),
        "cluster_uncertainty_boundary_missing",
    )

    dataset = contract.get("dataset_admission_contract", {})
    _error(
        errors,
        all(dataset.get(name) == "UNBOUND" for name in UNBOUND_DATASET_FIELDS),
        "dataset_or_domain_prematurely_bound",
    )
    _error(
        errors,
        dataset.get("accessed") is False and dataset.get("selection_started") is False,
        "dataset_selection_or_access_started",
    )
    required_evidence = " ".join(
        str(value).lower()
        for value in dataset.get("required_admission_evidence", [])
    )
    rejection = " ".join(
        str(value).lower() for value in dataset.get("rejection_conditions", [])
    )
    for phrase in (
        "independently collected operational cases",
        "timestamped records",
        "outcome or state adjudication source independent",
        "temporal separation",
        "license, privacy, consent",
    ):
        _error(
            errors,
            phrase in required_evidence,
            f"missing_dataset_admission_rule:{phrase}",
        )
    for phrase in (
        "after viewing outcomes",
        "evaluation set was used",
        "same-generator",
        "resource parity",
    ):
        _error(
            errors,
            phrase in rejection,
            f"missing_dataset_rejection_rule:{phrase}",
        )

    controls = " ".join(
        str(value).lower() for value in contract.get("required_controls", [])
    )
    for phrase in (
        "equal evidence budget",
        "outcome-blind sham",
        "task-preserving abstraction",
        "null-direction",
        "negative-control outcome",
        "fixed shared decision policy",
        "cluster-aware uncertainty",
        "preserved excluded",
    ):
        _error(errors, phrase in controls, f"missing_required_control:{phrase}")

    access_boundary = contract.get("access_boundary", {})
    expected_access_fields = (
        "dataset_selected",
        "dataset_access_authorized",
        "dataset_accessed",
        "evaluation_partition_defined",
        "evaluation_partition_accessed",
        "implementation_included",
        "execution_authorized",
        "execution_started",
        "results_exist",
    )
    _error(
        errors,
        all(access_boundary.get(name) is False for name in expected_access_fields),
        "contract_access_boundary_mismatch",
    )
    expected_access = {
        "status": CONTRACT_STATUS,
        "design_contract_sha256": contract_sha256,
        "design_lock_sha256": lock_sha256,
        "dataset_id": "UNBOUND",
        "domain": "UNBOUND",
        "task": "UNBOUND",
        "dataset_selected": False,
        "selection_started": False,
        "dataset_access_authorized": False,
        "dataset_accessed": False,
        "development_partition_accessed": False,
        "evaluation_partition_defined": False,
        "evaluation_partition_accessed": False,
        "implementation_included": False,
        "execution_authorized": False,
        "execution_started": False,
        "results_exist": False,
        "raw_artifact_locator": "UNBOUND",
    }
    _error(
        errors,
        all(access.get(name) == value for name, value in expected_access.items()),
        "access_state_mismatch",
    )

    non_claims = " ".join(
        str(value).lower()
        for value in contract.get("interpretation_plan", {}).get("non_claims", [])
    )
    for phrase in (
        "structural observability is superior",
        "complete telemetry is a defeated baseline",
        "domain-general",
        "prior negative",
        "oracle-truth",
        "intervention",
        "no scientific result",
    ):
        _error(errors, phrase in non_claims, f"missing_claim_boundary:{phrase}")
    paper_alignment = " ".join(
        str(value).lower()
        for value in contract.get("paper_alignment", {}).values()
    )
    _error(
        errors,
        "synthetic mechanism and measurement calibration" in paper_alignment
        and "does not establish" in paper_alignment
        and "broad empirical wording must be narrowed" in paper_alignment,
        "paper_alignment_boundary_missing",
    )

    fault = contract.get("fault_state", {})
    _error(
        errors,
        str(fault.get("PS3-FINDING-NATURAL-FRAME-07", "")).startswith(
            "OPEN_BLOCKING"
        ),
        "natural_frame_fault_not_open",
    )
    findings = _jsonl_objects(package_dir / "fault-findings.jsonl")
    events = _jsonl_objects(package_dir / "resolution-events.jsonl")
    _error(
        errors,
        len(findings) == 1
        and findings[0].get("finding_id") == "PS3-FINDING-NATURAL-FRAME-07"
        and findings[0].get("status") == "OPEN_BLOCKING",
        "fault_ledger_mismatch",
    )
    _error(
        errors,
        len(events) == 1
        and events[0].get("finding_id") == "PS3-FINDING-NATURAL-FRAME-07"
        and events[0].get("new_status") == "OPEN_BLOCKING",
        "resolution_event_mismatch",
    )

    for name in PROHIBITED_RESULT_FILES:
        _error(errors, not (package_dir / name).exists(), f"result_file_present:{name}")
    for relative_path in PROHIBITED_IMPLEMENTATION_PATHS:
        _error(
            errors,
            not (repo_root / relative_path).exists(),
            f"execution_implementation_present:{relative_path}",
        )

    manifest_files = {
        str(item.get("path")): str(item.get("sha256"))
        for item in manifest.get("files", [])
        if isinstance(item, Mapping)
    }
    _error(
        errors,
        manifest.get("artifact")
        == "ps3-natural-frame-empirical-design-manifest-v0.1"
        and manifest.get("status") == CONTRACT_STATUS,
        "manifest_identity_mismatch",
    )
    _error(
        errors,
        set(manifest_files) == EXPECTED_MANIFEST_PATHS,
        "manifest_file_set_mismatch",
    )
    for relative_path, expected_sha256 in manifest_files.items():
        path = _manifest_path(relative_path, package_dir, repo_root)
        _error(errors, path.is_file(), f"missing_manifest_file:{relative_path}")
        if path.is_file():
            _error(
                errors,
                sha256_file(path) == expected_sha256,
                f"manifest_hash_mismatch:{relative_path}",
            )

    valid = not errors
    return {
        "valid": valid,
        "errors": sorted(set(errors)),
        "status": CONTRACT_STATUS if valid else "INVALID_DATASET_UNBOUND",
        "design_contract_sha256": contract_sha256,
        "design_lock_sha256": lock_sha256,
        "dataset_selected": bool(access.get("dataset_selected", False)),
        "dataset_access_authorized": bool(
            access.get("dataset_access_authorized", False)
        ),
        "dataset_accessed": bool(access.get("dataset_accessed", False)),
        "implementation_included": bool(access.get("implementation_included", False)),
        "execution_authorized": bool(access.get("execution_authorized", False)),
        "results_exist": bool(access.get("results_exist", False)),
        "natural_frame_fault_status": "OPEN_BLOCKING",
        "next_gate": (
            "dataset_metadata_and_development_only_binding"
            if valid
            else "repair_design_contract_before_any_dataset_work"
        ),
        "claim_boundary": (
            "A valid result-free design is not scientific evidence and grants no "
            "dataset access, execution, superiority, operational, or intervention authority."
        ),
    }

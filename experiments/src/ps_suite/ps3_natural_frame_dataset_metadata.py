"""Validate the documentation-only PS-3 natural-frame dataset assessment."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

ASSESSMENT_VERSION = "v4.5.1-ps3-natural-frame-dataset-metadata-assessment"
ASSESSMENT_STATUS = (
    "METADATA_REVIEW_COMPLETE_NO_DATASET_SELECTED_DATA_ACCESS_BLOCKED"
)
EXPECTED_ASSESSMENT_SHA256 = (
    "c3e087c0dc19a17518b12ad8933bfa26a5c13d94c5575628eab6b456243987bb"
)
EXPECTED_LOCK_SHA256 = (
    "df54019f0fa7a7786d020e9aca514d69422ccf9d580e1230f94f5c8672022bd0"
)
PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-dataset-metadata-assessment-v0.1"
)
PARENT_BINDINGS = {
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-empirical-design-v0.1/design-contract.json": (
        "8d33d2c7c8a5345a77c6574822e15f7d968bc4a55e7b666a54de0cbd2f36984f"
    ),
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-empirical-design-v0.1/design.lock.json": (
        "96a1d154d7639951e9e0c1a0caf4df216fb17204af92cf89bb57bb20b5e47238"
    ),
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-empirical-design-v0.1/manifest.json": (
        "50eb84feea7950f92da6a51dfd844bfbe179f9336215f4ef994f83c7b7f2f21d"
    ),
}
EXPECTED_CANDIDATES = {
    "NF-CAND-01-OPENRCA": (
        1,
        "METADATA_PROMISING_NATURAL_FRAME_INELIGIBLE_AS_DOCUMENTED",
    ),
    "NF-CAND-02-AIOPS2020": (
        2,
        "METADATA_PROMISING_NATURAL_FRAME_INELIGIBLE_AS_DOCUMENTED",
    ),
    "NF-CAND-03-ICASSP5G": (
        3,
        "METADATA_PROMISING_NATURAL_FRAME_INELIGIBLE_AS_DOCUMENTED",
    ),
    "NF-CAND-04-RCAEVAL": (
        4,
        "PRIMARY_NATURAL_FRAME_INELIGIBLE_ENGINEERING_CONTROL_ONLY",
    ),
    "NF-CAND-05-GAIA": (
        5,
        "PRIMARY_NATURAL_FRAME_INELIGIBLE_ENGINEERING_CONTROL_ONLY",
    ),
}
EXPECTED_SOURCE_IDS = {f"NF-SRC-{index:02d}" for index in range(1, 8)}
REQUIRED_PACKAGE_FILES = {
    "README.md",
    "access-state.json",
    "assessment.lock.json",
    "candidate-assessment.json",
    "fault-findings.jsonl",
    "manifest.json",
    "resolution-events.jsonl",
    "source-register.jsonl",
}
EXPECTED_MANIFEST_PATHS = {
    "experiments/scripts/validate_ps3_natural_frame_dataset_metadata.py",
    "experiments/src/ps_suite/ps3_natural_frame_dataset_metadata.py",
    "experiments/tests/test_ps3_natural_frame_dataset_metadata.py",
    f"{PACKAGE_RELATIVE}/README.md",
    f"{PACKAGE_RELATIVE}/access-state.json",
    f"{PACKAGE_RELATIVE}/assessment.lock.json",
    f"{PACKAGE_RELATIVE}/candidate-assessment.json",
    f"{PACKAGE_RELATIVE}/fault-findings.jsonl",
    f"{PACKAGE_RELATIVE}/resolution-events.jsonl",
    f"{PACKAGE_RELATIVE}/source-register.jsonl",
}
PROHIBITED_PACKAGE_PATHS = {
    "data",
    "dataset",
    "development",
    "evaluation",
    "result-summary.json",
    "results.json",
    "results.md",
    "execution-receipt.json",
}
PROHIBITED_IMPLEMENTATION_PATHS = {
    "experiments/scripts/run_ps3_natural_frame_once.py",
    "experiments/src/ps_suite/ps3_natural_frame_execution.py",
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


def _error(errors: list[str], condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def _declared_parent_bindings(assessment: Mapping[str, Any]) -> dict[str, str]:
    parent = assessment.get("parent_design_binding", {})
    return {
        str(parent.get("design_contract_path")): str(
            parent.get("design_contract_sha256")
        ),
        str(parent.get("design_lock_path")): str(parent.get("design_lock_sha256")),
        str(parent.get("manifest_path")): str(parent.get("manifest_sha256")),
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


def validate_assessment(package_dir: Path, repo_root: Path) -> dict[str, Any]:
    """Validate the frozen assessment without touching a dataset."""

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
            "status": "INVALID_NO_DATASET_SELECTED",
            "candidate_count": 0,
            "primary_admissible_count": 0,
            "primary_candidate_selected": "NONE",
            "development_candidate_selected": "NONE",
            "dataset_accessed": False,
            "results_exist": False,
            "fault_status": "OPEN_BLOCKING",
        }

    assessment_path = package_dir / "candidate-assessment.json"
    lock_path = package_dir / "assessment.lock.json"
    access_path = package_dir / "access-state.json"
    manifest_path = package_dir / "manifest.json"
    assessment = _load_object(assessment_path)
    lock = _load_object(lock_path)
    access = _load_object(access_path)
    manifest = _load_object(manifest_path)
    assessment_sha256 = sha256_file(assessment_path)
    lock_sha256 = sha256_file(lock_path)

    _error(
        errors,
        assessment.get("version") == ASSESSMENT_VERSION,
        "assessment_version_mismatch",
    )
    _error(
        errors,
        assessment.get("status") == ASSESSMENT_STATUS,
        "assessment_status_mismatch",
    )
    _error(
        errors,
        assessment_sha256 == EXPECTED_ASSESSMENT_SHA256,
        "unexpected_assessment_hash",
    )
    _error(errors, lock_sha256 == EXPECTED_LOCK_SHA256, "unexpected_lock_hash")
    _error(
        errors,
        lock.get("candidate_assessment_sha256") == assessment_sha256,
        "assessment_lock_mismatch",
    )
    _error(
        errors,
        lock.get("status") == ASSESSMENT_STATUS
        and lock.get("candidate_count") == 5
        and lock.get("primary_admissible_count") == 0
        and lock.get("primary_candidate_selected") == "NONE"
        and lock.get("development_candidate_selected") == "NONE"
        and lock.get("fault_status") == "OPEN_BLOCKING"
        and lock.get("next_gate")
        == "NATURAL_FRAME_CAPTURE_REQUIREMENTS_AND_PROVENANCE_PACKET",
        "lock_identity_or_disposition_mismatch",
    )
    for name in (
        "dataset_archive_opened",
        "dataset_access_authorized",
        "development_partition_accessed",
        "evaluation_partition_accessed",
        "implementation_included",
        "execution_authorized",
        "results_exist",
    ):
        _error(errors, lock.get(name) is False, f"lock_access_boundary_mismatch:{name}")

    declared_parents = _declared_parent_bindings(assessment)
    _error(
        errors,
        declared_parents == PARENT_BINDINGS,
        "parent_binding_set_mismatch",
    )
    for relative_path, expected_sha256 in PARENT_BINDINGS.items():
        path = repo_root / relative_path
        _error(errors, path.is_file(), f"missing_parent_binding:{relative_path}")
        if path.is_file():
            _error(
                errors,
                sha256_file(path) == expected_sha256,
                f"parent_binding_hash_mismatch:{relative_path}",
            )

    method = assessment.get("review_method", {})
    prohibited = " ".join(
        str(value).lower() for value in method.get("prohibited_and_not_done", [])
    )
    for phrase in (
        "no dataset download",
        "no dataset viewer",
        "no train, development, or evaluation partition",
        "no dataset selection",
        "real-world telemetry automatically records a natural observer frame",
    ):
        _error(errors, phrase in prohibited, f"review_boundary_missing:{phrase}")

    candidates = assessment.get("candidates", [])
    observed_candidates = {
        str(item.get("candidate_id")): (
            item.get("documentation_priority"),
            item.get("disposition"),
        )
        for item in candidates
        if isinstance(item, Mapping)
    }
    _error(
        errors,
        observed_candidates == EXPECTED_CANDIDATES,
        "candidate_set_or_disposition_mismatch",
    )
    _error(
        errors,
        len(candidates) == 5
        and all(item.get("primary_admissible") is False for item in candidates)
        and all(item.get("dataset_selected") is False for item in candidates),
        "candidate_admission_or_selection_mismatch",
    )
    for item in candidates:
        candidate_id = str(item.get("candidate_id"))
        _error(
            errors,
            bool(item.get("documented_strengths"))
            and bool(item.get("blocking_gaps"))
            and bool(item.get("allowed_future_role"))
            and bool(item.get("primary_sources")),
            f"candidate_evidence_incomplete:{candidate_id}",
        )
    candidate_text = {
        str(item.get("candidate_id")): " ".join(
            str(value).lower() for value in item.get("blocking_gaps", [])
        )
        for item in candidates
    }
    _error(
        errors,
        "observer's restricted access" in candidate_text.get("NF-CAND-01-OPENRCA", "")
        and "resource-matched" in candidate_text.get("NF-CAND-01-OPENRCA", ""),
        "openrca_natural_frame_gap_missing",
    )
    _error(
        errors,
        "named observer" in candidate_text.get("NF-CAND-02-AIOPS2020", "")
        and "root-cause label adjudication" in candidate_text.get(
            "NF-CAND-02-AIOPS2020", ""
        ),
        "aiops2020_provenance_gap_missing",
    )
    _error(
        errors,
        "live 5g" in " ".join(
            str(value).lower()
            for value in candidates[2].get("documented_strengths", [])
        )
        and "observer role" in candidate_text.get("NF-CAND-03-ICASSP5G", ""),
        "icassp5g_evidence_or_gap_missing",
    )
    _error(
        errors,
        "controlled benchmark design" in candidate_text.get("NF-CAND-04-RCAEVAL", "")
        and "construction truth" in candidate_text.get("NF-CAND-04-RCAEVAL", ""),
        "rcaeval_control_boundary_missing",
    )
    _error(
        errors,
        "simulated" in candidate_text.get("NF-CAND-05-GAIA", "")
        and "independently adjudicated" in candidate_text.get("NF-CAND-05-GAIA", ""),
        "gaia_control_boundary_missing",
    )

    gate = assessment.get("gate_result", {})
    _error(
        errors,
        gate.get("candidate_count") == 5
        and gate.get("primary_admissible_count") == 0
        and gate.get("primary_candidate_selected") == "NONE"
        and gate.get("development_candidate_selected") == "NONE"
        and gate.get("result")
        == "NO_PUBLIC_CANDIDATE_PASSES_NATURAL_FRAME_METADATA_GATE",
        "gate_result_mismatch",
    )
    _error(
        errors,
        "not a ps-3 experiment" in str(gate.get("not_a_result", "")).lower(),
        "metadata_not_result_boundary_missing",
    )

    next_gate = assessment.get("recommended_next_gate", {})
    _error(
        errors,
        next_gate.get("name")
        == "NATURAL_FRAME_CAPTURE_REQUIREMENTS_AND_PROVENANCE_PACKET"
        and "observer identity and role" in str(next_gate.get("scope", "")).lower(),
        "next_gate_mismatch",
    )
    still_prohibited = " ".join(
        str(value).lower() for value in next_gate.get("still_prohibited", [])
    )
    _error(
        errors,
        "no external outreach" in still_prohibited
        and "no public dataset download" in still_prohibited
        and "no evaluation implementation" in still_prohibited,
        "next_gate_scope_expansion",
    )

    false_access_fields = (
        "primary_candidate_selected",
        "development_candidate_selected",
        "dataset_archive_opened",
        "dataset_metadata_api_called",
        "sample_or_schema_payload_viewed",
        "case_index_viewed",
        "label_row_viewed",
        "development_partition_defined",
        "development_partition_accessed",
        "evaluation_partition_defined",
        "evaluation_partition_accessed",
        "implementation_included",
        "execution_authorized",
        "execution_started",
        "results_exist",
    )
    assessment_access = assessment.get("access_boundary", {})
    _error(
        errors,
        all(assessment_access.get(name) is False for name in false_access_fields),
        "assessment_access_boundary_mismatch",
    )
    expected_access = {
        "status": ASSESSMENT_STATUS,
        "candidate_assessment_sha256": assessment_sha256,
        "assessment_lock_sha256": lock_sha256,
        "documentation_review_started": True,
        "documentation_review_completed": True,
        "candidate_count": 5,
        "primary_admissible_count": 0,
        "primary_candidate_selected": "NONE",
        "development_candidate_selected": "NONE",
        "dataset_archive_opened": False,
        "dataset_metadata_api_called": False,
        "sample_or_schema_payload_viewed": False,
        "case_index_viewed": False,
        "label_row_viewed": False,
        "dataset_access_authorized": False,
        "development_partition_defined": False,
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

    sources = _jsonl_objects(package_dir / "source-register.jsonl")
    observed_source_ids = {str(item.get("source_id")) for item in sources}
    source_urls = {str(item.get("url")) for item in sources}
    candidate_urls = {
        str(url)
        for item in candidates
        for url in item.get("primary_sources", [])
    }
    _error(
        errors,
        len(sources) == 7 and observed_source_ids == EXPECTED_SOURCE_IDS,
        "source_register_set_mismatch",
    )
    _error(
        errors,
        all(
            item.get("dataset_or_payload_accessed") is False
            and item.get("reviewed_on") == "2026-08-23"
            and str(item.get("url", "")).startswith("https://")
            for item in sources
        ),
        "source_register_access_or_identity_mismatch",
    )
    _error(
        errors,
        candidate_urls.issubset(source_urls),
        "candidate_source_not_registered",
    )

    non_claims = " ".join(
        str(value).lower()
        for value in assessment.get("claim_boundary", {}).get("non_claims", [])
    )
    for phrase in (
        "scientifically poor",
        "absence of observer-frame documentation proves",
        "structural observability is superior",
        "intervention",
        "no scientific ps-3 result",
    ):
        _error(errors, phrase in non_claims, f"missing_claim_boundary:{phrase}")
    fault = assessment.get("fault_state", {})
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

    for name in PROHIBITED_PACKAGE_PATHS:
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")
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
        == "ps3-natural-frame-dataset-metadata-manifest-v0.1"
        and manifest.get("status") == ASSESSMENT_STATUS,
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
        "status": ASSESSMENT_STATUS if valid else "INVALID_NO_DATASET_SELECTED",
        "assessment_sha256": assessment_sha256,
        "lock_sha256": lock_sha256,
        "candidate_count": len(candidates),
        "primary_admissible_count": sum(
            1 for item in candidates if item.get("primary_admissible") is True
        ),
        "primary_candidate_selected": str(
            gate.get("primary_candidate_selected", "NONE")
        ),
        "development_candidate_selected": str(
            gate.get("development_candidate_selected", "NONE")
        ),
        "dataset_accessed": bool(
            access.get("dataset_archive_opened", False)
            or access.get("sample_or_schema_payload_viewed", False)
            or access.get("case_index_viewed", False)
            or access.get("label_row_viewed", False)
            or access.get("development_partition_accessed", False)
            or access.get("evaluation_partition_accessed", False)
        ),
        "results_exist": bool(access.get("results_exist", False)),
        "fault_status": "OPEN_BLOCKING",
        "next_gate": (
            "natural_frame_capture_requirements_and_provenance_packet"
            if valid
            else "repair_metadata_assessment_before_further_dataset_work"
        ),
        "claim_boundary": (
            "This documentation-only admission decision is not a PS-3 result, "
            "dataset selection, or authorization to access data."
        ),
    }


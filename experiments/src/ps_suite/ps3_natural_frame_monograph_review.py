"""Validate the result-free PS-3 natural-frame monograph review package."""

from __future__ import annotations

import csv
from datetime import datetime
import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

REVIEW_STATUS = "READY_FOR_HUMAN_REVIEW_NOT_REVIEWED"
EXPECTED_REVIEW_CONTRACT_SHA256 = (
    "54417e8ae8f1ef9470ee68b5b3be40637c7f3623571c552c39dcd0536d24cdff"
)
EXPECTED_DECISION_SCHEMA_SHA256 = (
    "7794862f5c9304a12ce3e6bce4adfca0e780f7a09e0b30a704bb2d228266a930"
)
EXPECTED_DECISION_TEMPLATE_SHA256 = (
    "d57f1a4bfcb3607705b5f9d9bc5905ca4c1aee52139fb43759661b066dc0afdf"
)
EXPECTED_REVIEW_LOCK_SHA256 = (
    "8a834b341c05a7a400701007ef4bf1094c7f401068085a595c47285a1e5fd888"
)
CAPTURE_CONTRACT_SHA256 = (
    "f6249a8095ca20682875ca18993b0cd72b3cca819c16b2d5d09fa4c2a9e97901"
)
CASE_PACKET_SCHEMA_SHA256 = (
    "f0b6851390726c55e14d491c929339505f60ed2067bf89a6c1c22ad288087700"
)
PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-capture-provenance-review-v0.1"
)
REVIEW_ITEM_IDS = {f"REV-{number:02d}" for number in range(1, 13)}
ITEM_DISPOSITIONS = {"PENDING", "ACCEPT", "REVISE", "REJECT"}
OVERALL_DISPOSITIONS = {
    "PENDING",
    "ACCEPT_PROPOSED_MONOGRAPH_INTEGRATION",
    "REVISE_PROPOSED_MONOGRAPH_INTEGRATION",
    "REJECT_PROPOSED_MONOGRAPH_INTEGRATION",
}
PARENT_SPECIFICATION_BINDINGS = {
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-capture-provenance-spec-v0.1/capture-contract.json": CAPTURE_CONTRACT_SHA256,
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-capture-provenance-spec-v0.1/case-packet.schema.json": CASE_PACKET_SCHEMA_SHA256,
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-capture-provenance-spec-v0.1/capture.lock.json": "a650958c808e6f3b8602523f0637076815ae5e1be9b3213be0ce40728a17300a",
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-capture-provenance-spec-v0.1/manifest.json": "228e20cec0b6ffafa80270bb496d1cb85cda65b8bacf186952350ab591b04c0d",
}
MONOGRAPH_LINEAGE_BINDINGS = {
    "projects/structural-observability-theory/research-monograph/README.md": "6ed17fcafe64a4f8bf94b0d779bc12dd7982556916b183f7dc799d2ed4e976e8",
    "projects/structural-observability-theory/research-monograph/epistemic-array-evidence-seed-v0.2/artifacts/claim-graph-spine-data.json": "db8e62055a0a7802c37b525be3bc82e97536789fa6b316c61fa9b631e4aa3479",
    "projects/structural-observability-theory/research-monograph/epistemic-array-evidence-seed-v0.2/artifacts/manifest-v0.2.json": "83cd982202fd0fffbaf438b8c79ae27e580f2f84d63117ca5bb75e0aa799a3d7",
    "projects/structural-observability-theory/research-monograph/critical-band-review-prj-1-psh-1-v0.1/manifest.json": "c1211a4ebe9c285060ca5fc1658e740cc67a3d98851d9a00dcc071436b726099",
    "projects/structural-observability-theory/research-monograph/critical-band-empirical-gate-ps-3-v0.1/manifest.json": "021bac787a6bbc662f876012dee654657ef3e2ad28fc6ab2b64937065c2a637c",
    "projects/structural-observability-theory/research-monograph/ps3-constructed-guidance-heldout-execution-v0.1/manifest.json": "e5253f8a8be7485e01b0dbe92b70c835bc7678c93bf16b1dc391cc7841839161",
}
REQUIRED_PACKAGE_FILES = {
    "README.md",
    "decision-record.schema.json",
    "decision-record.template.json",
    "manifest.json",
    "monograph-integration-map.md",
    "proposed-monograph-insertion.md",
    "review-brief.md",
    "review-checklist.md",
    "review-contract.json",
    "review-state.json",
    "review.lock.json",
    "traceability-matrix.csv",
}
EXPECTED_MANIFEST_PATHS = {
    "experiments/scripts/validate_ps3_natural_frame_monograph_review.py",
    "experiments/src/ps_suite/ps3_natural_frame_monograph_review.py",
    "experiments/tests/test_ps3_natural_frame_monograph_review.py",
    *(f"{PACKAGE_RELATIVE}/{name}" for name in REQUIRED_PACKAGE_FILES if name != "manifest.json"),
}
PROHIBITED_PACKAGE_PATHS = {
    "decision-record.json",
    "approved.json",
    "adoption-receipt.json",
    "monograph-integration.patch",
    "publication-receipt.json",
    "source-shortlist.csv",
    "outreach-draft.md",
    "data",
    "dataset",
    "case-packet.json",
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


def _mapping(value: Any) -> Mapping[str, Any]:
    return value if isinstance(value, Mapping) else {}


def _sequence(value: Any) -> list[Any]:
    return list(value) if isinstance(value, list) else []


def _timestamp(value: Any) -> datetime | None:
    if not isinstance(value, str):
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    return parsed if parsed.tzinfo is not None else None


def _error(errors: list[str], condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def _manifest_path(relative_path: str, package_dir: Path, repo_root: Path) -> Path:
    path = Path(relative_path)
    try:
        package_child = path.relative_to(PACKAGE_RELATIVE)
    except ValueError:
        return repo_root / path
    return package_dir / package_child


def _declared_parent_bindings(contract: Mapping[str, Any]) -> dict[str, str]:
    parent = _mapping(contract.get("parent_specification_bindings"))
    return {
        str(parent.get("capture_contract_path")): str(
            parent.get("capture_contract_sha256")
        ),
        str(parent.get("case_packet_schema_path")): str(
            parent.get("case_packet_schema_sha256")
        ),
        str(parent.get("capture_lock_path")): str(parent.get("capture_lock_sha256")),
        str(parent.get("capture_manifest_path")): str(
            parent.get("capture_manifest_sha256")
        ),
    }


def _declared_lineage_bindings(contract: Mapping[str, Any]) -> dict[str, str]:
    return {
        str(_mapping(item).get("path")): str(_mapping(item).get("sha256"))
        for item in _sequence(contract.get("monograph_lineage_bindings"))
    }


def _decision_result(status: str, errors: list[str]) -> dict[str, Any]:
    return {
        "status": status,
        "errors": errors,
        "review_completed": status in OVERALL_DISPOSITIONS - {"PENDING"},
        "eligible_for_separate_monograph_integration_edit": (
            status == "ACCEPT_PROPOSED_MONOGRAPH_INTEGRATION"
        ),
        "monograph_edited": False,
        "publication_authorized": False,
        "node_warrant_changed": False,
        "fault_closed": False,
        "source_selected": False,
        "outreach_authorized": False,
        "data_access_authorized": False,
        "execution_authorized": False,
        "scientific_result_created": False,
        "claim_boundary": (
            "Review disposition only; no monograph edit, publication, warrant, "
            "fault closure, source, access, execution, or scientific authority."
        ),
    }


def assess_review_decision(record: Mapping[str, Any]) -> dict[str, Any]:
    """Assess an in-memory review record without applying its disposition."""

    if (
        record.get("artifact")
        != "ps3-natural-frame-monograph-review-decision-v0.1"
        or record.get("version") != "v0.1"
    ):
        return _decision_result("INVALID_REVIEW_RECORD", ["identity_mismatch"])

    parent = _mapping(record.get("parent_bindings"))
    if (
        parent.get("review_contract_sha256") != EXPECTED_REVIEW_CONTRACT_SHA256
        or parent.get("capture_contract_sha256") != CAPTURE_CONTRACT_SHA256
        or parent.get("case_packet_schema_sha256") != CASE_PACKET_SCHEMA_SHA256
    ):
        return _decision_result(
            "INVALID_REVIEW_RECORD",
            ["parent_binding_mismatch"],
        )

    authority = _mapping(record.get("authority_boundary"))
    if not authority or any(value is not False for value in authority.values()):
        return _decision_result(
            "INVALID_REVIEW_RECORD",
            ["review_exceeds_authority"],
        )

    items = [_mapping(item) for item in _sequence(record.get("review_items"))]
    item_ids = {str(item.get("id")) for item in items}
    if len(items) != 12 or item_ids != REVIEW_ITEM_IDS:
        return _decision_result(
            "INVALID_REVIEW_RECORD",
            ["review_item_set_mismatch"],
        )
    if any(item.get("disposition") not in ITEM_DISPOSITIONS for item in items):
        return _decision_result(
            "INVALID_REVIEW_RECORD",
            ["invalid_item_disposition"],
        )

    record_status = record.get("record_status")
    overall = record.get("overall_disposition")
    reviewer = _mapping(record.get("reviewer"))
    attestation = _mapping(record.get("attestation"))
    if record_status == "DRAFT_REVIEW_RECORD":
        draft_ok = bool(
            overall == "PENDING"
            and all(item.get("disposition") == "PENDING" for item in items)
            and reviewer.get("reviewer_id") is None
            and reviewer.get("reviewed_at") is None
            and attestation.get("reviewer_signature") is None
            and all(
                value is False
                for key, value in attestation.items()
                if key != "reviewer_signature"
            )
        )
        return _decision_result(
            "PENDING_REVIEW" if draft_ok else "INVALID_REVIEW_RECORD",
            [] if draft_ok else ["draft_record_not_pristine"],
        )

    if record_status != "REVIEW_COMPLETE" or overall not in (
        OVERALL_DISPOSITIONS - {"PENDING"}
    ):
        return _decision_result(
            "INVALID_REVIEW_RECORD",
            ["completion_status_mismatch"],
        )
    if (
        not reviewer.get("reviewer_id")
        or _timestamp(reviewer.get("reviewed_at")) is None
        or not attestation.get("reviewer_signature")
        or not all(
            value is True
            for key, value in attestation.items()
            if key != "reviewer_signature"
        )
    ):
        return _decision_result(
            "INVALID_REVIEW_RECORD",
            ["reviewer_or_attestation_incomplete"],
        )
    if any(item.get("disposition") == "PENDING" for item in items):
        return _decision_result(
            "INVALID_REVIEW_RECORD",
            ["pending_item_in_completed_review"],
        )
    if any(
        item.get("disposition") == "REVISE"
        and not _sequence(item.get("change_requests"))
        for item in items
    ):
        return _decision_result(
            "INVALID_REVIEW_RECORD",
            ["revision_without_change_request"],
        )
    if any(
        item.get("disposition") == "REJECT" and not item.get("notes")
        for item in items
    ):
        return _decision_result(
            "INVALID_REVIEW_RECORD",
            ["rejection_without_rationale"],
        )

    item_dispositions = {str(item.get("disposition")) for item in items}
    expected_overall = (
        "REJECT_PROPOSED_MONOGRAPH_INTEGRATION"
        if "REJECT" in item_dispositions
        else "REVISE_PROPOSED_MONOGRAPH_INTEGRATION"
        if "REVISE" in item_dispositions
        else "ACCEPT_PROPOSED_MONOGRAPH_INTEGRATION"
    )
    if overall != expected_overall or not record.get("overall_rationale"):
        return _decision_result(
            "INVALID_REVIEW_RECORD",
            ["overall_disposition_or_rationale_mismatch"],
        )
    return _decision_result(str(overall), [])


def validate_review_package(package_dir: Path, repo_root: Path) -> dict[str, Any]:
    """Validate a frozen review-ready package with no recorded decision."""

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
            "status": "INVALID_MONOGRAPH_REVIEW_PACKAGE",
            "review_completed": False,
            "monograph_edited": False,
            "scientific_result_created": False,
            "fault_status": "OPEN_BLOCKING",
        }

    contract_path = package_dir / "review-contract.json"
    schema_path = package_dir / "decision-record.schema.json"
    template_path = package_dir / "decision-record.template.json"
    lock_path = package_dir / "review.lock.json"
    state_path = package_dir / "review-state.json"
    manifest_path = package_dir / "manifest.json"
    contract = _load_object(contract_path)
    schema = _load_object(schema_path)
    template = _load_object(template_path)
    lock = _load_object(lock_path)
    state = _load_object(state_path)
    manifest = _load_object(manifest_path)

    contract_sha256 = sha256_file(contract_path)
    schema_sha256 = sha256_file(schema_path)
    template_sha256 = sha256_file(template_path)
    lock_sha256 = sha256_file(lock_path)
    _error(
        errors,
        contract_sha256 == EXPECTED_REVIEW_CONTRACT_SHA256,
        "unexpected_review_contract_hash",
    )
    _error(
        errors,
        schema_sha256 == EXPECTED_DECISION_SCHEMA_SHA256,
        "unexpected_decision_schema_hash",
    )
    _error(
        errors,
        template_sha256 == EXPECTED_DECISION_TEMPLATE_SHA256,
        "unexpected_decision_template_hash",
    )
    _error(
        errors,
        lock_sha256 == EXPECTED_REVIEW_LOCK_SHA256,
        "unexpected_review_lock_hash",
    )

    _error(
        errors,
        contract.get("artifact")
        == "ps3-natural-frame-monograph-review-contract-v0.1"
        and contract.get("status") == REVIEW_STATUS
        and contract.get("next_gate") == "HUMAN_MONOGRAPH_REVIEW_DECISION",
        "review_contract_identity_or_gate_mismatch",
    )
    contract_items = [_mapping(item) for item in _sequence(contract.get("review_items"))]
    _error(
        errors,
        len(contract_items) == 12
        and {str(item.get("id")) for item in contract_items} == REVIEW_ITEM_IDS,
        "review_contract_item_set_mismatch",
    )
    _error(
        errors,
        set(_sequence(contract.get("allowed_item_dispositions")))
        == ITEM_DISPOSITIONS
        and set(_sequence(contract.get("allowed_overall_dispositions")))
        == OVERALL_DISPOSITIONS,
        "review_disposition_set_mismatch",
    )
    authority = _mapping(contract.get("authority_boundary"))
    _error(
        errors,
        bool(authority) and all(value is False for value in authority.values()),
        "review_contract_authority_boundary_mismatch",
    )
    _error(
        errors,
        _mapping(contract.get("fault_state")).get(
            "PS3-FINDING-NATURAL-FRAME-07"
        )
        == "OPEN_BLOCKING",
        "review_contract_fault_mismatch",
    )

    declared_parent = _declared_parent_bindings(contract)
    declared_lineage = _declared_lineage_bindings(contract)
    _error(
        errors,
        declared_parent == PARENT_SPECIFICATION_BINDINGS,
        "parent_specification_binding_set_mismatch",
    )
    _error(
        errors,
        declared_lineage == MONOGRAPH_LINEAGE_BINDINGS,
        "monograph_lineage_binding_set_mismatch",
    )
    for relative_path, expected_sha256 in {
        **PARENT_SPECIFICATION_BINDINGS,
        **MONOGRAPH_LINEAGE_BINDINGS,
    }.items():
        path = repo_root / relative_path
        _error(errors, path.is_file(), f"missing_lineage_binding:{relative_path}")
        if path.is_file():
            _error(
                errors,
                sha256_file(path) == expected_sha256,
                f"lineage_binding_hash_mismatch:{relative_path}",
            )

    schema_properties = _mapping(schema.get("properties"))
    schema_items = _mapping(schema_properties.get("review_items"))
    _error(
        errors,
        schema.get("$id")
        == "https://invariantdynamics.io/schemas/research/ps3-natural-frame-monograph-review-decision.v0.1.schema.json"
        and schema.get("additionalProperties") is False
        and schema_items.get("minItems") == 12
        and schema_items.get("maxItems") == 12,
        "decision_schema_root_mismatch",
    )
    template_result = assess_review_decision(template)
    _error(
        errors,
        template_result.get("status") == "PENDING_REVIEW"
        and template_result.get("errors") == [],
        "decision_template_not_pristine",
    )

    expected_state_false = (
        "completed_decision_record_present",
        "reviewer_assigned",
        "proposed_monograph_insertion_adopted",
        "canonical_monograph_edited",
        "publication_authorized",
        "node_warrant_changed",
        "fault_closed",
        "external_methods_literature_appraised_in_this_slice",
        "source_matching_authorized",
        "outreach_authorized",
        "data_request_authorized",
        "data_access_authorized",
        "execution_authorized",
        "scientific_result_created",
    )
    _error(
        errors,
        state.get("status") == REVIEW_STATUS
        and state.get("review_contract_sha256") == contract_sha256
        and state.get("decision_record_schema_sha256") == schema_sha256
        and state.get("decision_template_present") is True
        and state.get("review_item_count") == 12
        and set(_sequence(state.get("pending_review_item_ids"))) == REVIEW_ITEM_IDS
        and state.get("overall_disposition") == "PENDING"
        and all(state.get(name) is False for name in expected_state_false)
        and state.get("fault_status") == "OPEN_BLOCKING"
        and state.get("next_gate") == "HUMAN_MONOGRAPH_REVIEW_DECISION",
        "review_state_mismatch",
    )

    locked_files = {
        str(name): str(value)
        for name, value in _mapping(lock.get("review_files_sha256")).items()
    }
    expected_locked_names = REQUIRED_PACKAGE_FILES - {"manifest.json", "review.lock.json"}
    _error(
        errors,
        lock.get("artifact") == "ps3-natural-frame-monograph-review-lock-v0.1"
        and lock.get("status") == REVIEW_STATUS
        and set(locked_files) == expected_locked_names
        and lock.get("completed_decision_record_present") is False
        and lock.get("review_item_count") == 12
        and lock.get("pending_review_item_count") == 12
        and lock.get("overall_disposition") == "PENDING"
        and lock.get("proposed_monograph_insertion_adopted") is False
        and lock.get("canonical_monograph_edited") is False
        and lock.get("publication_authorized") is False
        and lock.get("node_warrant_changed") is False
        and lock.get("fault_status") == "OPEN_BLOCKING"
        and lock.get("next_gate") == "HUMAN_MONOGRAPH_REVIEW_DECISION",
        "review_lock_state_mismatch",
    )
    for name, expected_sha256 in locked_files.items():
        path = package_dir / name
        _error(errors, path.is_file(), f"missing_locked_review_file:{name}")
        if path.is_file():
            _error(
                errors,
                sha256_file(path) == expected_sha256,
                f"locked_review_file_hash_mismatch:{name}",
            )

    readme = (package_dir / "README.md").read_text(encoding="utf-8").lower()
    brief = (package_dir / "review-brief.md").read_text(encoding="utf-8").lower()
    checklist = (package_dir / "review-checklist.md").read_text(
        encoding="utf-8"
    )
    insertion = (package_dir / "proposed-monograph-insertion.md").read_text(
        encoding="utf-8"
    )
    integration = (package_dir / "monograph-integration-map.md").read_text(
        encoding="utf-8"
    )
    readme_normalized = " ".join(readme.split())
    brief_normalized = " ".join(brief.split())
    insertion_normalized = " ".join(insertion.lower().split())
    integration_normalized = " ".join(integration.lower().split())
    _error(
        errors,
        "monograph review" in readme_normalized
        and "would not itself edit or publish the monograph" in readme_normalized,
        "readme_monograph_boundary_missing",
    )
    for phrase in (
        "e0; decisive experiment required",
        "source-facing requirement",
        "does not determine whether structural observability outperforms",
    ):
        _error(
            errors,
            phrase in brief_normalized,
            f"review_brief_boundary_missing:{phrase}",
        )
    for review_id in REVIEW_ITEM_IDS:
        _error(errors, review_id in checklist, f"checklist_item_missing:{review_id}")
    for phrase in (
        "decisiontimecomparisonnotoracle",
        "r2realizedempirical",
        "eligibleforpreregistrationbinding",
        "does not select a dataset",
        "richer or more complete telemetry is a calibration and comparison reference",
        "current constructed seed-606 result is an internal same-generator candidate",
    ):
        _error(
            errors,
            phrase in insertion_normalized,
            f"proposed_insertion_boundary_missing:{phrase}",
        )
    for node_id in (
        "PS-3",
        "PSH-1",
        "OBS-2",
        "OBS-3",
        "OBS-4",
        "OBS-6",
        "CMP-1",
        "REF-1",
        "REF-3",
        "REF-10",
        "PRJ-1",
        "DUAL-1",
    ):
        _error(errors, node_id in integration, f"integration_node_missing:{node_id}")
    _error(
        errors,
        "search targets, not citations and not scientific support"
        in integration_normalized
        and "open_blocking" in integration_normalized,
        "integration_evidence_or_fault_boundary_missing",
    )

    with (package_dir / "traceability-matrix.csv").open(
        "r", encoding="utf-8", newline=""
    ) as handle:
        trace_rows = list(csv.DictReader(handle))
    _error(
        errors,
        len(trace_rows) == 12
        and {str(row.get("review_id")) for row in trace_rows} == REVIEW_ITEM_IDS,
        "traceability_row_set_mismatch",
    )

    for name in PROHIBITED_PACKAGE_PATHS:
        _error(
            errors,
            not (package_dir / name).exists(),
            f"prohibited_review_path_present:{name}",
        )

    manifest_files = {
        str(item.get("path")): str(item.get("sha256"))
        for item in _sequence(manifest.get("files"))
        if isinstance(item, Mapping)
    }
    _error(
        errors,
        manifest.get("artifact")
        == "ps3-natural-frame-monograph-review-manifest-v0.1"
        and manifest.get("status") == REVIEW_STATUS,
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
        "status": REVIEW_STATUS if valid else "INVALID_MONOGRAPH_REVIEW_PACKAGE",
        "review_contract_sha256": contract_sha256,
        "decision_record_schema_sha256": schema_sha256,
        "decision_record_template_sha256": template_sha256,
        "review_lock_sha256": lock_sha256,
        "review_item_count": 12,
        "pending_review_item_count": 12,
        "review_completed": False,
        "overall_disposition": "PENDING",
        "monograph_edited": False,
        "publication_authorized": False,
        "node_warrant_changed": False,
        "fault_status": "OPEN_BLOCKING",
        "source_matching_authorized": False,
        "outreach_authorized": False,
        "data_access_authorized": False,
        "scientific_result_created": False,
        "next_gate": (
            "human_monograph_review_decision"
            if valid
            else "repair_monograph_review_package"
        ),
        "claim_boundary": (
            "Review-ready means prepared for human monograph judgment only; "
            "it is not an adopted edit, publication, warrant, fault closure, "
            "source action, data access, execution, or scientific result."
        ),
    }

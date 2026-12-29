"""Fail-closed validation for the completed REF-5 / REF-8 edge review."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

from ps_suite.critical_band_ref58_typed_edge_proposals import (
    validate_critical_band_ref58_typed_edge_proposals,
)


STATUS = "REF58_TYPED_SOURCE_EDGE_REVIEW_COMPLETE_ONE_REVISION_REQUIRED"
NEXT_GATE = "BUILD_REVISED_REF58_EDGE_PROPOSAL_0002"
DECISION_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-review-decision-ref-5-ref-8-v0.1"
)
PARENT_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-proposals-ref-5-ref-8-v0.1"
)
DECISION_LOCK_SHA256 = "395d568f76b6c63d0d1e2d68df951d03ccfa3b9a1a53d43a35e6c315e86e666f"
PARENT_BINDINGS = {
    "manifest_sha256": (
        f"{PARENT_PACKAGE_RELATIVE}/manifest.json",
        "d2ce3eacabe54c8f860fb48ccdee5dc16a0e8ddf7e8c3a8c38e6a8296107753c",
    ),
    "edge_proposals_lock_sha256": (
        f"{PARENT_PACKAGE_RELATIVE}/edge-proposals.lock.json",
        "236c99ce962a5f74bf4c663a46ab3aa80d3a959fd81e467fe91198f60234bfbd",
    ),
    "edge_proposal_contract_sha256": (
        f"{PARENT_PACKAGE_RELATIVE}/edge-proposal-contract.json",
        "4ff2cacc84f1a0a9b50bd5275fc785fd0560b030b19f30379b3ba8708efe7841",
    ),
    "decision_template_sha256": (
        f"{PARENT_PACKAGE_RELATIVE}/decision-record.template.json",
        "4280338198c61b84cdf9ab7b762a079bacd3a27c52de3d29b2cabba78c52a811",
    ),
    "review_items_sha256": (
        f"{PARENT_PACKAGE_RELATIVE}/review-items.jsonl",
        "b712945d48b5ae29c4f1f478f98f3c7c9cb0df620ef92506c3346f93e8ba75f9",
    ),
    "review_checklist_sha256": (
        f"{PARENT_PACKAGE_RELATIVE}/review-checklist.md",
        "bfaa8e56f9bd1ceae88cc69d0d98d00cc86849c91f6d11a3e83197cd846e7857",
    ),
    "claim_fragments_sha256": (
        f"{PARENT_PACKAGE_RELATIVE}/claim-fragments.jsonl",
        "2fee0d1a6ea47d1a791a9711a51ec711b35ce829f610ce019da21972c420b110",
    ),
    "typed_source_edge_proposals_sha256": (
        f"{PARENT_PACKAGE_RELATIVE}/typed-source-edge-proposals.jsonl",
        "95956b8d890f8315572d8800c61e795d8feb9413f72bd80f3373e47b397510a2",
    ),
    "deferred_no_edge_routes_sha256": (
        f"{PARENT_PACKAGE_RELATIVE}/deferred-no-edge-routes.jsonl",
        "8ac0868c0a3eb84499add825c3b5fb0e126b839aff4374feba39e604b0d6dd74",
    ),
    "fault_routing_readback_sha256": (
        f"{PARENT_PACKAGE_RELATIVE}/fault-routing-readback.jsonl",
        "988973c132646abb3ad636b7a9057ec84a7632afabff69947406a3ef8971b1e3",
    ),
}
CONTENT_FILES = {
    "README.md",
    "decision-record.json",
    "revision-specification.json",
    "reviewer-completed-checklist.md",
}
EXPECTED_REVIEW_IDS = {f"REF58-TEDGE-REV-{value:02d}" for value in range(1, 13)}
EXPECTED_ACCEPTED_IDS = EXPECTED_REVIEW_IDS - {"REF58-TEDGE-REV-02"}
EXPECTED_MANIFEST_PATHS = {
    "experiments/src/ps_suite/critical_band_ref58_typed_edge_review_decision.py",
    "experiments/scripts/validate_critical_band_ref58_typed_edge_review_decision.py",
    "experiments/tests/test_critical_band_ref58_typed_edge_review_decision.py",
    *(f"{DECISION_PACKAGE_RELATIVE}/{name}" for name in CONTENT_FILES),
    f"{DECISION_PACKAGE_RELATIVE}/decision.lock.json",
}
PROHIBITED_PATHS = {
    "typed-source-edges.jsonl",
    "typed-edges.jsonl",
    "edge-warrants.jsonl",
    "node-warrants.jsonl",
    "brittleness-recalculation.json",
    "fault-status-updates.jsonl",
    "integration.lock.json",
    "publication-package.json",
}
OLD_CLAIM = "A reference is not feasible, safe, or admissible merely because it is desired."
REVISED_CLAIM = (
    "A desired reference command is not necessarily admissible under the declared "
    "state and control constraints."
)
REVISED_LIMITATION = (
    "This is a control-domain admissibility boundary. Feasibility and safety remain "
    "separate questions and cannot be inferred from desire alone."
)
REQUIRED_PROHIBITED_INFERENCE = (
    "The source establishes a general feasibility or safety theorem."
)
EXPECTED_RECORD_AUTHORITY = {
    "human_edge_review_completed": True,
    "revision_materialized": False,
    "typed_edge_integration_authorized": False,
    "typed_source_edges_created": False,
    "external_source_warrant_granted": False,
    "node_warrant_changed": False,
    "brittleness_recalculated": False,
    "fault_statuses_changed": False,
    "faults_closed": False,
    "claim_graph_seed_modified": False,
    "monograph_edited": False,
    "publication_authorized": False,
    "commit_created": False,
    "pushed": False,
}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _object(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"expected object: {path}")
    return value


def _jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            value = json.loads(line)
            if not isinstance(value, dict):
                raise ValueError(f"expected object line: {path}")
            rows.append(value)
    return rows


def _mapping(value: Any) -> Mapping[str, Any]:
    return value if isinstance(value, Mapping) else {}


def _sequence(value: Any) -> list[Any]:
    return list(value) if isinstance(value, list) else []


def _error(errors: list[str], condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def assess_ref58_typed_edge_review_decision(record: Mapping[str, Any]) -> dict[str, Any]:
    """Assess the human decision without applying the requested revision or edges."""

    items = [_mapping(item) for item in _sequence(record.get("items"))]
    accepted = [item for item in items if item.get("disposition") == "ACCEPT_PROPOSED"]
    revised = [item for item in items if item.get("disposition") == "REVISE"]
    authority = _mapping(record.get("authority"))
    revision_state = _mapping(record.get("revision_state"))
    accepted_ids = {str(item.get("review_item_id")) for item in accepted}
    revised_ids = {str(item.get("review_item_id")) for item in revised}
    complete = (
        record.get("record_status") == "REVIEW_COMPLETE_ONE_REVISION_REQUIRED"
        and record.get("overall_disposition") == "ACCEPT_ELEVEN_REVISE_ONE"
        and len(items) == 12
        and accepted_ids == EXPECTED_ACCEPTED_IDS
        and revised_ids == {"REF58-TEDGE-REV-02"}
        and revision_state.get("required_revision_count") == 1
        and revision_state.get("revisions_materialized") is False
        and revision_state.get("typed_edge_integration_authorized") is False
        and revision_state.get("next_gate") == NEXT_GATE
        and authority.get("human_edge_review_completed") is True
        and authority.get("revision_materialized") is False
        and authority.get("typed_edge_integration_authorized") is False
        and authority.get("typed_source_edges_created") is False
        and authority.get("external_source_warrant_granted") is False
        and authority.get("node_warrant_changed") is False
        and authority.get("brittleness_recalculated") is False
        and authority.get("fault_statuses_changed") is False
        and authority.get("faults_closed") is False
    )
    return {
        "status": STATUS if complete else "INVALID_OR_INCOMPLETE_REVIEW_DECISION",
        "review_complete": complete,
        "review_item_count": len(items),
        "accepted_as_proposed_count": len(accepted),
        "revised_count": len(revised),
        "typed_edge_integration_authorized": False,
        "typed_edge_count": 0,
        "edge_warrant_count": 0,
        "next_gate": NEXT_GATE,
    }


def validate_ref58_typed_edge_review_decision_package(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate the accepted eleven-plus-one review and its closed integration gate."""

    errors: list[str] = []
    required = CONTENT_FILES | {"decision.lock.json", "manifest.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_decision_file:{name}")
    if errors:
        return {
            "valid": False,
            "status": "INVALID_REF58_TYPED_EDGE_REVIEW_DECISION_PACKAGE",
            "errors": errors,
        }

    parent_package = repo_root / PARENT_PACKAGE_RELATIVE
    parent_validation = validate_critical_band_ref58_typed_edge_proposals(
        parent_package,
        repo_root,
    )
    _error(errors, parent_validation.get("valid") is True, "parent_proposal_package_invalid")

    lock = _object(package_dir / "decision.lock.json")
    manifest = _object(package_dir / "manifest.json")
    record = _object(package_dir / "decision-record.json")
    revision = _object(package_dir / "revision-specification.json")

    _error(
        errors,
        sha256_file(package_dir / "decision.lock.json") == DECISION_LOCK_SHA256,
        "unexpected_decision_lock_hash",
    )
    _error(errors, lock.get("status") == STATUS, "decision_lock_status_mismatch")
    _error(errors, lock.get("next_gate") == NEXT_GATE, "decision_lock_next_gate_mismatch")
    locked_files = _mapping(lock.get("files_sha256"))
    _error(errors, set(locked_files) == CONTENT_FILES, "decision_lock_file_set_mismatch")
    for name in sorted(CONTENT_FILES):
        _error(
            errors,
            locked_files.get(name) == sha256_file(package_dir / name),
            f"locked_decision_file_hash_mismatch:{name}",
        )

    parent_bindings = _mapping(lock.get("parent_bindings"))
    _error(errors, set(parent_bindings) == set(PARENT_BINDINGS), "parent_binding_set_mismatch")
    for name, (relative, expected) in PARENT_BINDINGS.items():
        parent_path = repo_root / relative
        _error(errors, parent_path.is_file(), f"missing_parent_binding:{relative}")
        _error(errors, parent_bindings.get(name) == expected, f"parent_binding_value_mismatch:{name}")
        if parent_path.is_file():
            _error(errors, sha256_file(parent_path) == expected, f"parent_binding_hash_mismatch:{relative}")

    assessment = assess_ref58_typed_edge_review_decision(record)
    _error(errors, assessment.get("review_complete") is True, "decision_assessment_mismatch")
    _error(errors, record.get("parent_manifest_sha256") == PARENT_BINDINGS["manifest_sha256"][1], "decision_parent_manifest_mismatch")
    reviewer = _mapping(record.get("reviewer"))
    _error(errors, reviewer.get("reviewer_id") == "zac-nickens", "reviewer_identity_mismatch")
    _error(errors, reviewer.get("confirmation") == "agreed. proceed", "reviewer_confirmation_mismatch")
    _error(errors, str(reviewer.get("reviewed_at", "")).startswith("2026-08-26T"), "review_timestamp_mismatch")
    _error(errors, _mapping(record.get("authority")) == EXPECTED_RECORD_AUTHORITY, "decision_authority_mismatch")
    attestation = _mapping(record.get("attestation"))
    for key in (
        "all_twelve_items_reviewed",
        "exact_internal_anchors_and_source_appraisals_considered",
        "negative_and_boundary_evidence_preserved",
        "three_no_edge_deferrals_preserved",
        "item_02_revision_explicit",
        "no_edge_or_warrant_created",
    ):
        _error(errors, attestation.get(key) is True, f"decision_attestation_missing:{key}")
    _error(errors, "agreed. proceed" in str(attestation.get("reviewer_signature", "")), "decision_signature_mismatch")

    parent_items = {
        row["review_item_id"]: row
        for row in _jsonl(parent_package / "review-items.jsonl")
    }
    items = [_mapping(item) for item in _sequence(record.get("items"))]
    _error(errors, {str(item.get("review_item_id")) for item in items} == EXPECTED_REVIEW_IDS, "decision_item_roster_mismatch")
    for item in items:
        review_id = str(item.get("review_item_id"))
        _error(errors, review_id in parent_items, f"decision_unknown_review_item:{review_id}")
        _error(errors, bool(item.get("notes")), f"decision_item_missing_notes:{review_id}")
        parent_item = parent_items.get(review_id, {})
        if parent_item.get("item_type") == "ACTIVE_EDGE_PROPOSAL":
            _error(errors, item.get("proposal_id") == parent_item.get("proposal_id"), f"decision_proposal_binding_mismatch:{review_id}")
        elif parent_item.get("item_type") == "DEFERRED_NO_EDGE":
            _error(errors, item.get("deferred_id") == parent_item.get("deferred_id"), f"decision_deferred_binding_mismatch:{review_id}")
        if review_id == "REF58-TEDGE-REV-02":
            _error(errors, item.get("disposition") == "REVISE", "item_02_not_revised")
            changes = [_mapping(change) for change in _sequence(item.get("change_requests"))]
            claim_change = next((change for change in changes if change.get("field") == "claim_fragment_text"), {})
            limit_change = next((change for change in changes if change.get("field") == "limitation"), {})
            inference_change = next((change for change in changes if change.get("field") == "prohibited_inferences"), {})
            _error(errors, claim_change.get("from") == OLD_CLAIM and claim_change.get("to") == REVISED_CLAIM, "item_02_claim_revision_mismatch")
            _error(errors, limit_change.get("to") == REVISED_LIMITATION, "item_02_limitation_revision_mismatch")
            _error(errors, inference_change.get("to") == REQUIRED_PROHIBITED_INFERENCE, "item_02_prohibited_inference_mismatch")
        else:
            _error(errors, item.get("disposition") == "ACCEPT_PROPOSED", f"accepted_item_disposition_mismatch:{review_id}")
            _error(errors, not _sequence(item.get("change_requests")), f"accepted_item_has_change_request:{review_id}")

    parent_fragments = {
        row["claim_fragment_id"]: row
        for row in _jsonl(parent_package / "claim-fragments.jsonl")
    }
    parent_proposals = {
        row["proposal_id"]: row
        for row in _jsonl(parent_package / "typed-source-edge-proposals.jsonl")
    }
    parent_item_02 = parent_items.get("REF58-TEDGE-REV-02", {})
    parent_proposal_02 = parent_proposals.get("REF58-EDGE-PROP-0002", {})
    parent_fragment_02 = parent_fragments.get("REF5-FRAGMENT-02", {})
    _error(errors, parent_item_02.get("proposal_id") == "REF58-EDGE-PROP-0002", "item_02_parent_proposal_mismatch")
    _error(errors, parent_proposal_02.get("claim_fragment_text") == OLD_CLAIM, "item_02_parent_claim_drift")
    _error(errors, parent_fragment_02.get("text") == OLD_CLAIM, "item_02_parent_fragment_drift")

    _error(errors, revision.get("revision_id") == "REF58-REVISION-0001", "revision_id_mismatch")
    _error(errors, revision.get("status") == "HUMAN_ACCEPTED_REVISION_NOT_MATERIALIZED", "revision_status_mismatch")
    _error(errors, revision.get("review_item_id") == "REF58-TEDGE-REV-02", "revision_review_item_mismatch")
    _error(errors, revision.get("proposal_id") == "REF58-EDGE-PROP-0002", "revision_proposal_mismatch")
    _error(errors, revision.get("claim_fragment_id") == "REF5-FRAGMENT-02", "revision_fragment_mismatch")
    _error(errors, revision.get("old_claim_fragment_text") == OLD_CLAIM, "revision_old_claim_mismatch")
    _error(errors, revision.get("required_claim_fragment_text") == REVISED_CLAIM, "revision_new_claim_mismatch")
    _error(errors, revision.get("required_limitation") == REVISED_LIMITATION, "revision_limitation_mismatch")
    _error(errors, revision.get("required_prohibited_inference") == REQUIRED_PROHIBITED_INFERENCE, "revision_prohibited_inference_mismatch")
    revision_authority = _mapping(revision.get("authority"))
    _error(errors, revision_authority.get("revision_approved_by_human") is True, "revision_not_human_approved")
    for key in ("revision_materialized", "typed_edge_created", "edge_warrant_created", "node_warrant_changed", "fault_status_changed"):
        _error(errors, revision_authority.get(key) is False, f"revision_authority_promoted:{key}")

    checklist = (package_dir / "reviewer-completed-checklist.md").read_text(encoding="utf-8")
    _error(errors, checklist.count("- [x] `REF58-TEDGE-REV-") == 12, "completed_item_checklist_count_mismatch")
    _error(errors, checklist.count("- [x]") == 20, "completed_checklist_total_mismatch")
    _error(errors, "`REF58-TEDGE-REV-02` — `REVISE`" in checklist, "completed_checklist_revision_missing")

    _error(
        errors,
        lock.get("review_item_count") == 12
        and lock.get("accepted_as_proposed_count") == 11
        and lock.get("revised_item_count") == 1
        and lock.get("accepted_active_proposal_count") == 8
        and lock.get("revised_active_proposal_count") == 1
        and lock.get("accepted_deferred_no_edge_count") == 3
        and lock.get("typed_edge_count") == 0
        and lock.get("edge_warrant_count") == 0
        and lock.get("revision_materialized") is False
        and lock.get("typed_edge_integration_authorized") is False
        and lock.get("fault_statuses") == {"F04": "In Review", "F18": "Backlog", "F33": "Backlog"}
        and lock.get("fault_closure_count") == 0
        and lock.get("node_warrant_changed") is False
        and lock.get("brittleness_recalculated") is False
        and lock.get("claim_graph_seed_modified") is False
        and lock.get("monograph_edited") is False
        and lock.get("publication_authorized") is False
        and lock.get("commit_created") is False
        and lock.get("pushed") is False,
        "decision_gate_state_mismatch",
    )
    _error(
        errors,
        _mapping(lock.get("review_evidence"))
        == {
            "reviewer_id": "zac-nickens",
            "reviewer_confirmation": "agreed. proceed",
            "reviewed_at": "2026-08-26T07:25:10-05:00",
            "all_twelve_items_reviewed": True,
            "item_02_exact_revision_approved": True,
            "overall_authority_boundary_accepted": True,
        },
        "decision_review_evidence_mismatch",
    )

    _error(errors, manifest.get("status") == STATUS, "manifest_status_mismatch")
    _error(errors, manifest.get("next_gate") == NEXT_GATE, "manifest_next_gate_mismatch")
    manifest_files = {
        str(_mapping(item).get("path")): str(_mapping(item).get("sha256"))
        for item in _sequence(manifest.get("files"))
    }
    _error(errors, set(manifest_files) == EXPECTED_MANIFEST_PATHS, "manifest_file_roster_mismatch")
    for relative, expected in manifest_files.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_manifest_file:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"manifest_file_hash_mismatch:{relative}")

    gate_result = _mapping(manifest.get("gate_result"))
    _error(
        errors,
        gate_result.get("review_item_count") == 12
        and gate_result.get("accepted_as_proposed_count") == 11
        and gate_result.get("revised_item_count") == 1
        and gate_result.get("typed_edge_count") == 0
        and gate_result.get("edge_warrant_count") == 0
        and gate_result.get("typed_edge_integration_authorized") is False
        and gate_result.get("next_gate") == NEXT_GATE,
        "manifest_gate_result_mismatch",
    )

    for name in sorted(PROHIBITED_PATHS):
        _error(errors, not (package_dir / name).exists(), f"prohibited_integration_path_present:{name}")

    return {
        "valid": not errors,
        "status": STATUS if not errors else "INVALID_REF58_TYPED_EDGE_REVIEW_DECISION_PACKAGE",
        "errors": sorted(set(errors)),
        "review_item_count": 12,
        "accepted_as_proposed_count": 11,
        "revised_item_count": 1,
        "accepted_active_proposal_count": 8,
        "accepted_deferred_no_edge_count": 3,
        "revision_materialized": False,
        "typed_edge_integration_authorized": False,
        "typed_edge_count": 0,
        "edge_warrant_count": 0,
        "node_warrant_changed": False,
        "brittleness_recalculated": False,
        "fault_status_changes": 0,
        "fault_closures": 0,
        "next_gate": NEXT_GATE,
    }

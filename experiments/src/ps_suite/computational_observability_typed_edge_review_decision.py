"""Validate the accepted computational-observability typed-edge review."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

from ps_suite.computational_observability_typed_edge_proposals import (
    PACKAGE_RELATIVE as PARENT_PACKAGE_RELATIVE,
    validate_computational_observability_typed_edge_proposals,
)


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-review-decision-v0.1"
)
STATUS = "COMPOBS_TYPED_SOURCE_EDGE_REVIEW_COMPLETE_ALL_25_ACCEPTED"
NEXT_GATE = "BUILD_COMPOBS_1_TYPED_SOURCE_EDGE_INTEGRATION_OVERLAY"
REVIEWED_AT = "2026-08-26T19:02:13-05:00"
PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/manifest.json":
        "be5aa180ecef8c186801b952fea0cee19582e65ad5101d81e8d2f2cfa156b485",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/edge-proposals.lock.json":
        "db5e3aba9ba133db3ff65a3b92ef90c37c92109ef640136ff839e541cf305c24",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/edge-proposal-contract.json":
        "b9f75a2233be5f49f300eea064fb171b8321263e8d72b7ba108a0be6fc6a85b2",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/decision-record.template.json":
        "f8ec56529dafb3a023a0323f00ac3c6fb7674e69b5574e5cdf8ae2bd58d2ff01",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/review-items.jsonl":
        "6b61f793997263bd1f1c470c2a8adcdd38912647b9ce0549bc17da9a92546bdf",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/review-checklist.md":
        "88341ecb4b01d73e6b9e93c41ff5eb39f569c3f41d127605ed183237c16f3d6f",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/claim-fragments.jsonl":
        "dd8409feaee5769369738502616a9a76072375477013b41bd4fc294a508b2c07",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/typed-source-edge-proposals.jsonl":
        "4bd89f026ef44aca77e7cfd8ad13ff7fa4740b3adf530494256af740e1a2b9a2",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/deferred-no-edge-routes.jsonl":
        "207c5eebcb4f7df8a5a8147443459f4f0c1f2c994eec1472a1bc3dd7db069769",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/boundary-coverage.jsonl":
        "e2b0147ae68001f832c95a949985e44be6a91b3b9d50a98ce0b14f73344d5181",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/source-appraisal-readback.jsonl":
        "5bbeb2ce6a14d3ee459fea70b05e23e317b6f9364e7f8e8f85813fbe8f9275ac",
}
CONTENT_FILES = {
    "README.md",
    "decision-record.json",
    "decision-state.json",
    "decision-summary.md",
    "reviewer-completed-checklist.md",
}
EXPECTED_COUNTS = {
    "review_items": 25,
    "accepted_items": 25,
    "accepted_active_proposals": 13,
    "accepted_positive_bounded_proposals": 7,
    "accepted_non_positive_boundary_proposals": 6,
    "accepted_deferred_no_edge_routes": 12,
    "revisions_requested": 0,
    "rejections": 0,
    "typed_edges": 0,
    "edge_warrants": 0,
    "node_warrant_changes": 0,
    "graph_mutations": 0,
    "score_changes": 0,
    "brittleness_recalculations": 0,
    "fault_status_changes": 0,
    "fault_closures": 0,
}
EXPECTED_AUTHORITY = {
    "human_edge_review_completed": True,
    "all_review_items_accepted_as_proposed": True,
    "eligible_for_separate_typed_edge_integration": True,
    "typed_edge_integration_executed": False,
    "typed_source_edges_created": False,
    "external_source_selected_as_support": False,
    "edge_warrants_created": False,
    "node_warrants_changed": False,
    "claim_graph_modified": False,
    "scores_changed": False,
    "brittleness_recalculated": False,
    "fault_statuses_changed": False,
    "faults_closed": False,
    "monograph_edited": False,
    "publication_authorized": False,
    "commit_created": False,
    "pushed": False,
}
PROHIBITED_PATHS = {
    "typed-source-edges.jsonl",
    "typed-edges.jsonl",
    "edge-warrants.jsonl",
    "node-warrants.jsonl",
    "claim-graph-mutation.json",
    "score-changes.jsonl",
    "brittleness-recalculation.json",
    "fault-status-updates.jsonl",
    "monograph-patch.md",
    "integration.lock.json",
    "publication-package.json",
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


def assess_computational_observability_typed_edge_review_decision(
    record: Mapping[str, Any],
) -> dict[str, Any]:
    """Assess acceptance without treating it as edge integration."""

    items = [_mapping(item) for item in _sequence(record.get("items"))]
    accepted = [item for item in items if item.get("disposition") == "ACCEPT_PROPOSED"]
    active = [item for item in accepted if item.get("item_type") == "ACTIVE_EDGE_PROPOSAL"]
    deferred = [item for item in accepted if item.get("item_type") == "DEFERRED_NO_EDGE"]
    authority = _mapping(record.get("authority"))
    integration = _mapping(record.get("integration_state"))
    complete = (
        record.get("record_status") == STATUS
        and record.get("overall_disposition") == "ACCEPT_ALL_25_AS_PROPOSED"
        and len(items) == 25
        and len(accepted) == 25
        and len(active) == 13
        and len(deferred) == 12
        and integration.get("eligible_for_separate_typed_edge_integration") is True
        and integration.get("typed_edge_integration_executed") is False
        and integration.get("next_gate") == NEXT_GATE
        and authority == EXPECTED_AUTHORITY
    )
    return {
        "status": STATUS if complete else "INVALID_OR_INCOMPLETE_COMPOBS_REVIEW_DECISION",
        "review_complete": complete,
        "review_item_count": len(items),
        "accepted_item_count": len(accepted),
        "accepted_active_proposal_count": len(active),
        "accepted_deferred_no_edge_count": len(deferred),
        "eligible_for_separate_typed_edge_integration": complete,
        "typed_edge_count": 0,
        "edge_warrant_count": 0,
        "next_gate": NEXT_GATE,
    }


def validate_computational_observability_typed_edge_review_decision(
    package_dir: Path, repo_root: Path
) -> dict[str, Any]:
    """Validate all 25 accepted dispositions while keeping integration closed."""

    errors: list[str] = []
    required = CONTENT_FILES | {"manifest.json", "decision.lock.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    if errors:
        return {"valid": False, "errors": errors}

    parent_package = repo_root / PARENT_PACKAGE_RELATIVE
    parent_result = validate_computational_observability_typed_edge_proposals(
        parent_package, repo_root
    )
    _error(errors, parent_result.get("valid") is True, "parent_proposal_package_invalid")
    _error(errors, _mapping(parent_result.get("counts")).get("pending_review_items") == 25, "parent_pending_count_changed")
    _error(errors, _mapping(parent_result.get("counts")).get("typed_edges") == 0, "parent_edge_state_changed")

    manifest = _object(package_dir / "manifest.json")
    lock = _object(package_dir / "decision.lock.json")
    state = _object(package_dir / "decision-state.json")
    record = _object(package_dir / "decision-record.json")

    for name, obj in (("manifest", manifest), ("lock", lock), ("state", state)):
        _error(errors, obj.get("status") == STATUS, f"status_mismatch:{name}")
        _error(errors, obj.get("next_gate") == NEXT_GATE, f"next_gate_mismatch:{name}")
    _error(errors, state.get("overall_disposition") == "ACCEPT_ALL_25_AS_PROPOSED", "state_disposition_mismatch")
    _error(errors, state.get("reviewed_at") == REVIEWED_AT, "state_review_timestamp_mismatch")
    _error(errors, _mapping(state.get("counts")) == EXPECTED_COUNTS, "state_counts_mismatch")
    _error(errors, _mapping(manifest.get("counts")) == EXPECTED_COUNTS, "manifest_counts_mismatch")
    _error(errors, _mapping(lock.get("counts")) == EXPECTED_COUNTS, "lock_counts_mismatch")
    _error(errors, _mapping(state.get("authority")) == EXPECTED_AUTHORITY, "state_authority_mismatch")
    _error(errors, _mapping(manifest.get("authority")) == EXPECTED_AUTHORITY, "manifest_authority_mismatch")
    _error(errors, _mapping(lock.get("authority")) == EXPECTED_AUTHORITY, "lock_authority_mismatch")

    _error(errors, lock.get("locked") is True, "lock_not_locked")
    _error(errors, lock.get("manifest_sha256") == sha256_file(package_dir / "manifest.json"), "lock_manifest_hash_mismatch")
    manifest_files = _mapping(manifest.get("files"))
    lock_files = _mapping(lock.get("files_sha256"))
    _error(errors, set(manifest_files) == CONTENT_FILES, "manifest_file_roster_mismatch")
    _error(errors, set(lock_files) == CONTENT_FILES, "lock_file_roster_mismatch")
    for name in sorted(CONTENT_FILES):
        expected = sha256_file(package_dir / name)
        _error(errors, manifest_files.get(name) == expected, f"manifest_hash_mismatch:{name}")
        _error(errors, lock_files.get(name) == expected, f"lock_hash_mismatch:{name}")

    for relative, expected in PARENT_HASHES.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_hash_mismatch:{relative}")
    for name, obj in (("manifest", manifest), ("lock", lock)):
        _error(errors, _mapping(obj.get("parent_hashes")) == PARENT_HASHES, f"parent_binding_mismatch:{name}")

    assessment = assess_computational_observability_typed_edge_review_decision(record)
    _error(errors, assessment.get("review_complete") is True, "decision_assessment_mismatch")
    _error(errors, record.get("parent_manifest_sha256") == PARENT_HASHES[next(iter(PARENT_HASHES))], "decision_parent_manifest_mismatch")
    reviewer = _mapping(record.get("reviewer"))
    _error(errors, reviewer.get("reviewer_id") == "zac-nickens", "reviewer_identity_mismatch")
    _error(errors, reviewer.get("confirmation") == "agreed. accepted", "reviewer_confirmation_mismatch")
    _error(errors, reviewer.get("reviewed_at") == REVIEWED_AT, "reviewer_timestamp_mismatch")

    parent_items = {row["review_item_id"]: row for row in _jsonl(parent_package / "review-items.jsonl")}
    parent_proposals = {row["proposal_id"]: row for row in _jsonl(parent_package / "typed-source-edge-proposals.jsonl")}
    parent_deferred = {row["deferred_id"]: row for row in _jsonl(parent_package / "deferred-no-edge-routes.jsonl")}
    items = [_mapping(item) for item in _sequence(record.get("items"))]
    expected_ids = {f"COMPOBS-TEDGE-REV-{index:02d}" for index in range(1, 26)}
    _error(errors, {str(item.get("review_item_id")) for item in items} == expected_ids, "decision_item_roster_mismatch")
    for item in items:
        review_id = str(item.get("review_item_id"))
        parent_item = parent_items.get(review_id, {})
        _error(errors, bool(parent_item), f"decision_unknown_item:{review_id}")
        _error(errors, item.get("disposition") == "ACCEPT_PROPOSED", f"decision_item_not_accepted:{review_id}")
        _error(errors, bool(item.get("notes")), f"decision_item_missing_notes:{review_id}")
        _error(errors, not _sequence(item.get("change_requests")), f"decision_item_has_change_request:{review_id}")
        _error(errors, item.get("typed_edge_created") is False, f"decision_item_edge_created:{review_id}")
        _error(errors, item.get("edge_warrant_created") is False, f"decision_item_warrant_created:{review_id}")
        _error(errors, item.get("item_type") == parent_item.get("item_type"), f"decision_item_type_mismatch:{review_id}")
        _error(errors, item.get("source_id") == parent_item.get("source_id"), f"decision_source_binding_mismatch:{review_id}")
        if parent_item.get("item_type") == "ACTIVE_EDGE_PROPOSAL":
            proposal_id = parent_item.get("proposal_id")
            proposal = parent_proposals.get(proposal_id, {})
            _error(errors, item.get("proposal_id") == proposal_id, f"decision_proposal_binding_mismatch:{review_id}")
            _error(errors, item.get("boundary_id") == proposal.get("boundary_id"), f"decision_boundary_binding_mismatch:{review_id}")
            _error(errors, item.get("claim_fragment_id") == proposal.get("claim_fragment_id"), f"decision_fragment_binding_mismatch:{review_id}")
            _error(errors, item.get("accepted_relation_type") == proposal.get("proposed_relation_type"), f"decision_relation_binding_mismatch:{review_id}")
            _error(errors, item.get("accepted_polarity") == proposal.get("polarity"), f"decision_polarity_binding_mismatch:{review_id}")
        elif parent_item.get("item_type") == "DEFERRED_NO_EDGE":
            deferred_id = parent_item.get("deferred_id")
            _error(errors, item.get("deferred_id") == deferred_id, f"decision_deferred_binding_mismatch:{review_id}")
            _error(errors, item.get("accepted_outcome") == "DEFERRED_NO_EDGE", f"decision_deferred_promotion:{review_id}")
            _error(errors, parent_deferred.get(deferred_id, {}).get("proposed_relation_type") == "DEFERRED_NO_EDGE", f"parent_deferred_state_mismatch:{review_id}")

    attestation = _mapping(record.get("attestation"))
    for key in (
        "all_twenty_five_items_reviewed",
        "all_thirteen_active_proposals_accepted_exactly_as_written",
        "all_twelve_no_edge_routes_preserved",
        "six_non_positive_boundaries_preserved",
        "cb_compobs_009_preserved_without_external_edge",
        "subalgebra_terminology_remains_withheld",
        "no_edge_or_warrant_created",
    ):
        _error(errors, attestation.get(key) is True, f"attestation_missing:{key}")
    _error(errors, attestation.get("reviewer_signature") == "zac-nickens: agreed. accepted", "attestation_signature_mismatch")

    checklist = (package_dir / "reviewer-completed-checklist.md").read_text(encoding="utf-8")
    _error(errors, checklist.count("- [x] `COMPOBS-TEDGE-REV-") == 25, "completed_item_count_mismatch")
    _error(errors, checklist.count("- [x]") == 31, "completed_checklist_total_mismatch")
    _error(errors, checklist.count("preserves `DEFERRED_NO_EDGE`") == 12, "completed_deferred_count_mismatch")

    evidence = _mapping(lock.get("review_evidence"))
    _error(
        errors,
        evidence
        == {
            "reviewer_id": "zac-nickens",
            "reviewer_confirmation": "agreed. accepted",
            "reviewed_at": REVIEWED_AT,
            "all_twenty_five_items_reviewed": True,
            "overall_authority_boundary_accepted": True,
        },
        "lock_review_evidence_mismatch",
    )

    for name in sorted(PROHIBITED_PATHS):
        _error(errors, not (package_dir / name).exists(), f"prohibited_integration_path_present:{name}")

    return {
        "valid": not errors,
        "errors": sorted(set(errors)),
        "status": state.get("status"),
        "next_gate": state.get("next_gate"),
        "counts": state.get("counts"),
        "eligible_for_separate_typed_edge_integration": not errors,
    }

"""Validate the accepted MOF-family typed source-edge review decision."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

from ps_suite.critical_band_mof123_typed_edge_proposals import (
    PACKAGE_RELATIVE as PARENT_PACKAGE_RELATIVE,
    validate_critical_band_mof123_typed_edge_proposals,
)


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-review-decision-mof-1-mof-2-mof-3-v0.1"
)
STATUS = "MOF123_TYPED_SOURCE_EDGE_REVIEW_COMPLETE_ALL_14_ACCEPTED"
NEXT_GATE = "BUILD_MOF_1_MOF_2_MOF_3_TYPED_SOURCE_EDGE_INTEGRATION_OVERLAY"
REVIEWED_AT = "2026-08-27T20:19:37-05:00"
CONFIRMATION = "I accept all 14 MOF typed source-edge review items as proposed"
PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/manifest.json":
        "5bdac5a005ab8c1d2595e8326bcf82d7c07545fe20da91ce4e7d97688d2cd9fb",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/edge-proposals.lock.json":
        "376a47549dd3d2c20870e50657fc530189439f7c223f8a34e5615cb7d85091d0",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/edge-proposal-contract.json":
        "ae89ec42d08e99891702bacc0aba4f284e53fd56bcde8040656bb1dbc1136b7e",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/decision-record.template.json":
        "7bdfdd89d0bceba8b637eeaf34ba82e55f1256812ad0978369f91bee920e651c",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/review-items.jsonl":
        "ef398dfc077a3398ad348d2f4084bf8ed75dd4bc865df5b7be6a50582f50b8ff",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/review-checklist.md":
        "b08b5a2f292da7c30b4aa5543788d66c808f6f9c10370b29ae6497131ce3e5dd",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/claim-fragments.jsonl":
        "020c90d5b1d3c6e88f24b0bf3600aec3430ca52b230fbc433a5266588090ad71",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/typed-source-edge-proposals.jsonl":
        "8cf5f37cea7ed7bedf2aa5334200549fec22fc00bed49e1692ae9040b45b7ae2",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/deferred-no-edge-routes.jsonl":
        "9c8948c2d46284b924e0739f9bbb08e977baab56a2d2248bc9ebb432fad435b8",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/source-appraisal-readback.jsonl":
        "c63db7d5c5a6e6ba4f165549d61d756e2a20fd30e3605ed600bbe0a6a519b138",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/fault-routing-readback.jsonl":
        "9684ad079b73df0c2a7e7dc721a2a334090f5e46f4cd31a026b4332045a19cb2",
}
CONTENT_FILES = {
    "README.md",
    "decision-record.json",
    "decision-state.json",
    "decision-summary.md",
    "reviewer-completed-checklist.md",
}
EXPECTED_COUNTS = {
    "review_items": 14,
    "accepted_items": 14,
    "accepted_active_proposals": 11,
    "accepted_positive_bounded_proposals": 9,
    "accepted_non_positive_boundary_proposals": 2,
    "accepted_deferred_no_edge_routes": 3,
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
EXPECTED_REVIEW_IDS = {f"MOF123-TEDGE-REV-{value:02d}" for value in range(1, 15)}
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


def assess_critical_band_mof123_typed_edge_review_decision(record: Mapping[str, Any]) -> dict[str, Any]:
    """Assess complete acceptance without treating it as edge integration."""

    items = [_mapping(item) for item in _sequence(record.get("items"))]
    accepted = [item for item in items if item.get("disposition") == "ACCEPT_PROPOSED"]
    active = [item for item in accepted if item.get("item_type") == "ACTIVE_EDGE_PROPOSAL"]
    deferred = [item for item in accepted if item.get("item_type") == "DEFERRED_NO_EDGE"]
    authority = _mapping(record.get("authority"))
    integration = _mapping(record.get("integration_state"))
    complete = (
        record.get("record_status") == STATUS
        and record.get("overall_disposition") == "ACCEPT_ALL_14_AS_PROPOSED"
        and len(items) == 14
        and len(accepted) == 14
        and len(active) == 11
        and len(deferred) == 3
        and integration.get("eligible_for_separate_typed_edge_integration") is True
        and integration.get("typed_edge_integration_executed") is False
        and integration.get("next_gate") == NEXT_GATE
        and authority == EXPECTED_AUTHORITY
    )
    return {
        "status": STATUS if complete else "INVALID_OR_INCOMPLETE_MOF123_REVIEW_DECISION",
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


def validate_critical_band_mof123_typed_edge_review_decision(package_dir: Path, repo_root: Path) -> dict[str, Any]:
    """Validate all accepted dispositions while keeping integration unexecuted."""

    errors: list[str] = []
    required = CONTENT_FILES | {"manifest.json", "decision.lock.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    actual = {path.name for path in package_dir.iterdir() if path.is_file()} if package_dir.is_dir() else set()
    _error(errors, actual == required, "package_file_roster_mismatch")
    if any(error.startswith("missing_file:") for error in errors):
        return {"valid": False, "errors": errors}

    parent_package = repo_root / PARENT_PACKAGE_RELATIVE
    parent_result = validate_critical_band_mof123_typed_edge_proposals(parent_package, repo_root)
    _error(errors, parent_result.get("valid") is True, "parent_proposal_package_invalid")
    _error(errors, _mapping(parent_result.get("counts")).get("pending_review_items") == 14, "parent_pending_count_changed")
    _error(errors, _mapping(parent_result.get("counts")).get("typed_edges") == 0, "parent_edge_state_changed")

    manifest = _object(package_dir / "manifest.json")
    lock = _object(package_dir / "decision.lock.json")
    state = _object(package_dir / "decision-state.json")
    record = _object(package_dir / "decision-record.json")
    for name, obj in (("manifest", manifest), ("lock", lock), ("state", state)):
        _error(errors, obj.get("status") == STATUS, f"status_mismatch:{name}")
        _error(errors, obj.get("next_gate") == NEXT_GATE, f"next_gate_mismatch:{name}")
    _error(errors, state.get("overall_disposition") == "ACCEPT_ALL_14_AS_PROPOSED", "state_disposition_mismatch")
    _error(errors, state.get("reviewed_at") == REVIEWED_AT, "state_review_timestamp_mismatch")
    _error(errors, state.get("mof1_status") == "E0_DEFINITION_FULL_TYPED_RELATION_UNSUPPORTED", "mof1_status_promoted")
    _error(errors, state.get("mof2_status") == "E0_MULTIPLE_DISTANCE_CONSTRUCTIONS_NOT_PROVEN_EQUIVALENT", "mof2_formula_equivalence_promoted")
    _error(errors, state.get("mof3_status") == "GENERAL_CLAIM_E0_INTERNAL_E2_PROXY_LINK_UNRESOLVED", "mof3_status_promoted")
    for obj_name, obj in (("state", state), ("manifest", manifest), ("lock", lock)):
        _error(errors, _mapping(obj.get("counts")) == EXPECTED_COUNTS, f"counts_mismatch:{obj_name}")
        _error(errors, _mapping(obj.get("authority")) == EXPECTED_AUTHORITY, f"authority_mismatch:{obj_name}")

    _error(errors, lock.get("locked") is True, "lock_not_locked")
    _error(errors, lock.get("manifest_sha256") == sha256_file(package_dir / "manifest.json"), "lock_manifest_hash_mismatch")
    manifest_files = _mapping(manifest.get("files"))
    lock_files = _mapping(lock.get("files_sha256"))
    _error(errors, set(manifest_files) == CONTENT_FILES, "manifest_file_roster_mismatch")
    _error(errors, set(lock_files) == CONTENT_FILES, "lock_file_roster_mismatch")
    for name in sorted(CONTENT_FILES):
        digest = sha256_file(package_dir / name)
        _error(errors, manifest_files.get(name) == digest, f"manifest_hash_mismatch:{name}")
        _error(errors, lock_files.get(name) == digest, f"lock_hash_mismatch:{name}")

    for relative, expected in PARENT_HASHES.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_hash_mismatch:{relative}")
    for name, obj in (("manifest", manifest), ("lock", lock)):
        _error(errors, _mapping(obj.get("parent_hashes")) == PARENT_HASHES, f"parent_binding_mismatch:{name}")

    assessment = assess_critical_band_mof123_typed_edge_review_decision(record)
    _error(errors, assessment.get("review_complete") is True, "decision_assessment_mismatch")
    _error(errors, record.get("parent_manifest_sha256") == next(iter(PARENT_HASHES.values())), "decision_parent_manifest_mismatch")
    reviewer = _mapping(record.get("reviewer"))
    _error(errors, reviewer.get("reviewer_id") == "zac-nickens", "reviewer_identity_mismatch")
    _error(errors, reviewer.get("confirmation") == CONFIRMATION, "reviewer_confirmation_mismatch")
    _error(errors, reviewer.get("reviewed_at") == REVIEWED_AT, "reviewer_timestamp_mismatch")

    parent_items = {row["review_item_id"]: row for row in _jsonl(parent_package / "review-items.jsonl")}
    parent_proposals = {row["proposal_id"]: row for row in _jsonl(parent_package / "typed-source-edge-proposals.jsonl")}
    parent_deferred = {row["deferred_id"]: row for row in _jsonl(parent_package / "deferred-no-edge-routes.jsonl")}
    items = [_mapping(item) for item in _sequence(record.get("items"))]
    _error(errors, {str(item.get("review_item_id")) for item in items} == EXPECTED_REVIEW_IDS, "decision_item_roster_mismatch")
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
        _error(errors, item.get("node_id") == parent_item.get("node_id"), f"decision_node_binding_mismatch:{review_id}")
        _error(errors, item.get("source_id") == parent_item.get("source_id"), f"decision_source_binding_mismatch:{review_id}")
        if parent_item.get("item_type") == "ACTIVE_EDGE_PROPOSAL":
            proposal_id = parent_item.get("proposal_id")
            proposal = parent_proposals.get(proposal_id, {})
            _error(errors, item.get("proposal_id") == proposal_id, f"decision_proposal_binding_mismatch:{review_id}")
            _error(errors, item.get("claim_fragment_id") == proposal.get("claim_fragment_id"), f"decision_fragment_binding_mismatch:{review_id}")
            _error(errors, item.get("accepted_relation_type") == proposal.get("proposed_relation_type"), f"decision_relation_binding_mismatch:{review_id}")
            _error(errors, item.get("accepted_polarity") == proposal.get("polarity"), f"decision_polarity_binding_mismatch:{review_id}")
        elif parent_item.get("item_type") == "DEFERRED_NO_EDGE":
            deferred_id = parent_item.get("deferred_id")
            _error(errors, item.get("deferred_id") == deferred_id, f"decision_deferred_binding_mismatch:{review_id}")
            _error(errors, item.get("accepted_outcome") == "DEFERRED_NO_EDGE", f"decision_deferred_promotion:{review_id}")
            _error(errors, parent_deferred.get(deferred_id, {}).get("proposed_relation_type") == "DEFERRED_NO_EDGE", f"parent_deferred_route_drift:{review_id}")

    attestation = _mapping(record.get("attestation"))
    for key in (
        "all_fourteen_items_reviewed",
        "all_eleven_active_proposals_accepted_exactly_as_written",
        "all_three_no_edge_routes_preserved",
        "all_nine_positive_relations_remain_bounded",
        "both_non_positive_boundaries_preserved",
        "mof_world_and_formation_remain_distinct",
        "mof2_formula_equivalence_remains_unproven",
        "mof3_general_claim_remains_e0_and_proxy_link_unresolved",
        "no_edge_or_warrant_created",
    ):
        _error(errors, attestation.get(key) is True, f"decision_attestation_missing:{key}")
    _error(errors, CONFIRMATION in str(attestation.get("reviewer_signature", "")), "decision_signature_mismatch")

    checklist = (package_dir / "reviewer-completed-checklist.md").read_text(encoding="utf-8")
    _error(errors, checklist.count("- [x] `MOF123-TEDGE-REV-") == 14, "completed_item_checklist_count_mismatch")
    _error(errors, checklist.count("DEFERRED_NO_EDGE") >= 4, "completed_no_edge_boundary_missing")
    _error(errors, "general MOF-3 claim remains E0" in checklist, "completed_mof3_boundary_missing")

    for name in sorted(PROHIBITED_PATHS):
        _error(errors, not (package_dir / name).exists(), f"prohibited_integration_path_present:{name}")

    return {
        "valid": not errors,
        "errors": errors,
        "status": state.get("status"),
        "next_gate": state.get("next_gate"),
        "counts": state.get("counts"),
        "eligible_for_separate_typed_edge_integration": assessment.get("eligible_for_separate_typed_edge_integration"),
    }

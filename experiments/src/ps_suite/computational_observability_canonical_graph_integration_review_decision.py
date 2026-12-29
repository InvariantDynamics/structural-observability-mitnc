"""Validate the accepted COMPOBS-1 canonical graph-integration decision."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

from ps_suite.computational_observability_canonical_graph_integration_review import (
    validate_computational_observability_canonical_graph_integration_review,
)


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-canonical-graph-integration-review-decision-v0.1"
)
REVIEW_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-canonical-graph-integration-review-v0.1"
)
STATUS = "COMPOBS_1_CANONICAL_GRAPH_INTEGRATION_REVIEW_ACCEPTED_INTEGRATION_NOT_EXECUTED"
NEXT_GATE = "BUILD_COMPOBS_1_CANONICAL_GRAPH_INTEGRATION_V0_5_ARTIFACT"
REVIEWED_AT = "2026-08-27T15:46:40-05:00"
REVIEWER_CONFIRMATION = "I accept all eight COMPOBS-1 recommendations as proposed."
EXPECTED_MANIFEST_SHA256 = "2f5efbeacfe04eb5d561619fb9735dca5fc6f66a5f58ccbf1fb70368ee867862"
EXPECTED_DECISION_LOCK_SHA256 = "393f56c0e837c156d76d7a6c424ee63963eb0039c1b12608dc04311c1597ed09"
EXPECTED_PARENT_HASHES = {
    f"{REVIEW_PACKAGE_RELATIVE}/manifest.json": "1860d01379673c0da076315fd02ccda02ef3a5a370dabd802ebd7ddcb6be4c13",
    f"{REVIEW_PACKAGE_RELATIVE}/review.lock.json": "c649cd14979db62d3351dc93bd76e1ff6581e9de9209b48a1fe6338f769c091b",
    f"{REVIEW_PACKAGE_RELATIVE}/review-contract.json": "6be28fef84f7888acc30b75bbc906ed69e755385566e9fb0fb45c8d4923e9bf8",
    f"{REVIEW_PACKAGE_RELATIVE}/decision-record.schema.json": "61f00d5853c0ed87be7e28e6a849aaeae464da08a3b843f4598a188bd57e877c",
    f"{REVIEW_PACKAGE_RELATIVE}/decision-record.template.json": "5ebf5bc9398901dd6bda3c287ba4272701f0d2f2789b308aa7c4341b7c04137f",
    f"{REVIEW_PACKAGE_RELATIVE}/graph-integration-proposals.jsonl": "5e0f4a370320690cc044e335e747d474b23b5c84a9a6aa9444b3f5ea902e2d9d",
    f"{REVIEW_PACKAGE_RELATIVE}/proposed-node.json": "db363f73f3d0aa8d3fa26056c367f2124f228aa5aa7e2be55e0c0e791e0cb635",
    f"{REVIEW_PACKAGE_RELATIVE}/proposed-brittleness-baseline.json": "aa9f5c83c7ee9266dca9ca75a30fbba685ae85fdc6c58fa8eea1a898e044ad3d",
    f"{REVIEW_PACKAGE_RELATIVE}/overlay-import-plan.json": "b5d64b18ccb1e147beb2cf756000cd96907eb91ad83c43f03d27c5b0d0eed07e",
    f"{REVIEW_PACKAGE_RELATIVE}/boundary-preservation-readback.jsonl": "1a9474118177ed418270ed36abd48966417221dcb1f10525b5ebb437592ea2bd",
    f"{REVIEW_PACKAGE_RELATIVE}/fault-routing-readback.json": "6b0653bb3352f2181b405b10d0728929c7e18314ed5e90dd3af2395de8189791",
    f"{REVIEW_PACKAGE_RELATIVE}/review-state.json": "d33930a4f53147592c8d94ca3f4f9a275ba8155b66a1e3ff69df8b592fb09eb5",
    f"{REVIEW_PACKAGE_RELATIVE}/review-checklist.md": "53590d3007398df19398f0c65d84d214e1d8513a170557cf5a1b3676a66f046a",
    f"{REVIEW_PACKAGE_RELATIVE}/review-brief.md": "181ff08617df985ed71c77b7106103546809c3c9bf05c2ffd2ec323ba3840b4f",
    f"{REVIEW_PACKAGE_RELATIVE}/resolution-events.jsonl": "2bff8593456add569d88b6e2bc332dd7629404815957ce8409ce2673cb955a56",
}
EXPECTED_CONTENT_HASHES = {
    "README.md": "b581cc989cf05f085ea32e47f3a2e6b748334528156b18c05079bdf79a4ed908",
    "reviewer-instruction.md": "97e8bcc62e8071de78f2e8e69cfed9bb43d03bf3f55711e10a214b9e9670bec1",
    "decision-record.json": "bf4f10dd87cb516fd7dd38a7d59b21c1ec9d56f00e746e75502d1252a5eeceb3",
    "decision-state.json": "21edfdad32feb483a1d85c1284ed493689e194db870f27af6226025746db70af",
    "decision-summary.md": "88b03bcad44811232081ad466abbac34936c8983224e982ee3f99447fd7e9460",
}
EXPECTED_COUNTS = {
    "review_item_count": 8,
    "accepted_item_count": 8,
    "accepted_canonical_identity_recommendation_count": 1,
    "accepted_node_admission_recommendation_count": 1,
    "accepted_semantic_boundary_set_count": 1,
    "accepted_internal_anchor_import_recommendation_count": 16,
    "accepted_typed_edge_import_recommendation_count": 13,
    "accepted_edge_warrant_import_recommendation_count": 13,
    "accepted_bounded_claim_warrant_import_recommendation_count": 4,
    "accepted_claim_warrant_withholding_count": 9,
    "accepted_node_warrant_withholding_count": 1,
    "accepted_initial_brittleness_baseline_recommendation_count": 1,
    "accepted_initial_brittleness_score": 0,
    "accepted_non_positive_boundary_count": 6,
    "graph_mutation_count": 0,
    "score_change_count": 0,
    "fault_status_change_count": 0,
    "fault_closure_count": 0,
}
EXPECTED_AUTHORITY = {
    "human_graph_integration_review_completed": True,
    "eligible_for_separate_v0_5_integration": True,
    "integration_executed": False,
    "canonical_node_admitted": False,
    "canonical_node_id_changed": False,
    "internal_anchors_imported": False,
    "typed_edges_imported": False,
    "edge_warrants_imported": False,
    "claim_warrant_overlay_imported": False,
    "node_warrant_changed": False,
    "brittleness_baseline_created": False,
    "score_changed": False,
    "claim_graph_modified": False,
    "base_array_seed_modified": False,
    "fault_mapping_created": False,
    "fault_statuses_changed": False,
    "faults_closed": False,
    "monograph_edited": False,
    "scientific_result_created": False,
    "action_authority_granted": False,
    "publication_authorized": False,
    "commit_created": False,
    "pushed": False,
}
REVIEW_IDS = {f"COMPOBS-GRAPH-REV-{index:02d}" for index in range(1, 9)}
PROHIBITED_PATHS = {
    "canonical-node.json",
    "claim-graph-spine-data.json",
    "node-brittleness.jsonl",
    "node-warrant-status.jsonl",
    "claim-warrant-status.jsonl",
    "typed-source-edges.jsonl",
    "edge-warrants.jsonl",
    "epistemic-array-import-v0.5.jsonl",
    "epistemic-array-evidence-seed-v0.5.xlsx",
    "fault-status-changes.jsonl",
    "fault-closures.jsonl",
    "monograph-patch.md",
    "publication-package.json",
    "commit-receipt.json",
    "push-receipt.json",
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


def _error(errors: list[str], condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def validate_computational_observability_canonical_graph_integration_review_decision(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate all eight acceptances while proving integration was not executed."""

    errors: list[str] = []
    required = set(EXPECTED_CONTENT_HASHES) | {"manifest.json", "decision.lock.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    if errors:
        return {
            "valid": False,
            "status": "INVALID_COMPOBS_1_CANONICAL_GRAPH_INTEGRATION_REVIEW_DECISION",
            "errors": errors,
        }

    review_dir = repo_root / REVIEW_PACKAGE_RELATIVE
    parent = validate_computational_observability_canonical_graph_integration_review(
        review_dir,
        repo_root,
    )
    _error(
        errors,
        parent.get("valid") is True
        and parent.get("review_item_count") == 8
        and parent.get("pending_review_item_count") == 8
        and parent.get("claim_graph_modified") is False
        and parent.get("score_changed") is False,
        "parent_review_invalid",
    )

    manifest = _object(package_dir / "manifest.json")
    lock = _object(package_dir / "decision.lock.json")
    decision = _object(package_dir / "decision-record.json")
    state = _object(package_dir / "decision-state.json")
    schema = _object(review_dir / "decision-record.schema.json")
    proposals = _jsonl(review_dir / "graph-integration-proposals.jsonl")

    _error(errors, sha256_file(package_dir / "manifest.json") == EXPECTED_MANIFEST_SHA256, "unexpected_manifest_hash")
    _error(errors, sha256_file(package_dir / "decision.lock.json") == EXPECTED_DECISION_LOCK_SHA256, "unexpected_decision_lock_hash")
    for name, expected in EXPECTED_CONTENT_HASHES.items():
        _error(errors, sha256_file(package_dir / name) == expected, f"locked_decision_hash_mismatch:{name}")
    _error(errors, dict(_mapping(manifest.get("files"))) == EXPECTED_CONTENT_HASHES, "manifest_file_roster_mismatch")
    _error(errors, dict(_mapping(lock.get("decision_files_sha256"))) == EXPECTED_CONTENT_HASHES, "lock_file_roster_mismatch")
    _error(errors, lock.get("manifest_sha256") == EXPECTED_MANIFEST_SHA256, "lock_manifest_hash_mismatch")
    _error(errors, lock.get("locked") is True, "decision_not_locked")

    for name, obj in (("manifest", manifest), ("state", state), ("lock", lock)):
        _error(errors, obj.get("status") == STATUS, f"status_mismatch:{name}")
        _error(errors, obj.get("next_gate") == NEXT_GATE, f"next_gate_mismatch:{name}")
        _error(errors, dict(_mapping(obj.get("counts"))) == EXPECTED_COUNTS, f"counts_mismatch:{name}")
        _error(errors, dict(_mapping(obj.get("authority"))) == EXPECTED_AUTHORITY, f"authority_mismatch:{name}")
    for name, obj in (("manifest", manifest), ("lock", lock)):
        _error(errors, dict(_mapping(obj.get("parent_hashes"))) == EXPECTED_PARENT_HASHES, f"parent_roster_mismatch:{name}")
    for relative, expected in EXPECTED_PARENT_HASHES.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_hash_mismatch:{relative}")

    decision_errors = list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(decision))
    _error(errors, not decision_errors, "decision_schema_invalid")
    decision_items = decision.get("review_items", [])
    decisions_by_id = {str(item.get("id")): item for item in decision_items}
    proposals_by_id = {str(item.get("review_item_id")): item for item in proposals}
    _error(errors, len(decision_items) == 8 and set(decisions_by_id) == REVIEW_IDS, "decision_roster_mismatch")
    _error(errors, set(proposals_by_id) == REVIEW_IDS, "proposal_roster_mismatch")
    for review_id, proposal in proposals_by_id.items():
        item = _mapping(decisions_by_id.get(review_id))
        expected_note = (
            f"Accepted exactly as proposed: {proposal.get('proposed_outcome')}. "
            "No recommendation is applied by this decision package."
        )
        _error(
            errors,
            item.get("disposition") == "ACCEPT_PROPOSED"
            and item.get("notes") == expected_note
            and item.get("change_requests") == [],
            f"decision_item_mismatch:{review_id}",
        )
    attestation = _mapping(decision.get("attestation"))
    _error(
        errors,
        decision.get("record_status") == "REVIEW_COMPLETE"
        and decision.get("reviewer") == {"reviewer_id": "zac-nickens", "reviewed_at": REVIEWED_AT}
        and decision.get("overall_disposition") == "ACCEPT_COMPOBS_1_GRAPH_INTEGRATION_REVIEW"
        and all(attestation.get(key) is True for key in attestation if key != "reviewer_signature")
        and REVIEWER_CONFIRMATION in str(attestation.get("reviewer_signature")),
        "decision_completion_mismatch",
    )
    review_evidence = _mapping(lock.get("review_evidence"))
    _error(
        errors,
        lock.get("review_item_ids") == [f"COMPOBS-GRAPH-REV-{index:02d}" for index in range(1, 9)]
        and lock.get("overall_disposition") == decision.get("overall_disposition")
        and review_evidence
        == {
            "reviewer_id": "zac-nickens",
            "reviewer_confirmation": REVIEWER_CONFIRMATION,
            "reviewed_at": REVIEWED_AT,
            "all_eight_items_reviewed": True,
        },
        "locked_review_evidence_mismatch",
    )
    placement = _mapping(state.get("accepted_node_placement"))
    baseline = _mapping(state.get("accepted_initial_brittleness_baseline"))
    _error(
        errors,
        state.get("overall_disposition") == decision.get("overall_disposition")
        and state.get("reviewer_confirmation") == REVIEWER_CONFIRMATION
        and state.get("accepted_canonical_node_id") == "COMPOBS-1"
        and placement
        == {
            "priority_tier": "T1 - kill-gate support",
            "review_stream": "K1 - recoverability",
            "node_warrant_status": "NO_NODE_WARRANT",
        }
        and baseline.get("score") == 0
        and baseline.get("band") == "Low"
        and baseline.get("prior_score") is None
        and baseline.get("score_change") is None
        and "not truth" in str(baseline.get("interpretation"))
        and state.get("fault_mapping_status") == "NO_DIRECT_FAULT_BINDING_IDENTIFIED",
        "accepted_boundary_state_mismatch",
    )

    for name in sorted(PROHIBITED_PATHS):
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")

    return {
        "valid": not errors,
        "status": STATUS if not errors else "INVALID_COMPOBS_1_CANONICAL_GRAPH_INTEGRATION_REVIEW_DECISION",
        "errors": sorted(set(errors)),
        "next_gate": NEXT_GATE,
        "review_item_count": len(decision_items),
        "accepted_item_count": sum(item.get("disposition") == "ACCEPT_PROPOSED" for item in decision_items),
        "accepted_canonical_node_id": state.get("accepted_canonical_node_id"),
        "accepted_initial_brittleness_score": baseline.get("score"),
        "accepted_initial_brittleness_band": baseline.get("band"),
        "node_warrant_granted": False,
        "canonical_node_admitted": False,
        "integration_executed": False,
        "claim_graph_modified": False,
        "base_array_seed_modified": False,
        "score_changed": False,
        "mapped_fault_count": 0,
    }

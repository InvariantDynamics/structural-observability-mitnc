"""Validate the accepted MOF-1/MOF-2/MOF-3 review decision."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker

from ps_suite.critical_band_mof123_node_warrant_brittleness_review import (
    assess_mof123_node_warrant_brittleness_review_decision,
    validate_mof123_node_warrant_brittleness_review_package,
)


STATUS = "MOF_1_MOF_2_MOF_3_NODE_WARRANT_BRITTLENESS_REVIEW_ACCEPTED_INTEGRATION_NOT_EXECUTED"
NEXT_GATE = "BUILD_MOF_1_MOF_2_MOF_3_CLAIM_NODE_STATUS_AND_BRITTLENESS_INTEGRATION_OVERLAY"
MONOGRAPH = Path("projects/structural-observability-theory/research-monograph")
PACKAGE_RELATIVE = MONOGRAPH / "critical-band-node-warrant-brittleness-review-decision-mof-1-mof-2-mof-3-v0.1"
REVIEW_RELATIVE = MONOGRAPH / "critical-band-node-warrant-brittleness-review-mof-1-mof-2-mof-3-v0.1"
REVIEW_IDS = {f"MOF123-NWB-REV-{index:02d}" for index in range(1, 18)}
GRANT_FRAGMENT_IDS = {
    "MOF1-FRAGMENT-01", "MOF1-FRAGMENT-02",
    "MOF2-FRAGMENT-01", "MOF2-FRAGMENT-02", "MOF2-FRAGMENT-03",
    "MOF3-FRAGMENT-01", "MOF3-FRAGMENT-02", "MOF3-FRAGMENT-04", "MOF3-FRAGMENT-05",
}
EXPECTED_SCORES = {
    "MOF-1": (90, "Critical", 50, "High", -40),
    "MOF-2": (75, "Critical", 25, "Medium", -50),
    "MOF-3": (97, "Critical", 25, "Medium", -72),
}
EXPECTED_COUNTS = {
    "review_item_count": 17, "accepted_item_count": 17,
    "accepted_bounded_standalone_claim_warrant_recommendation_count": 9,
    "accepted_standalone_claim_warrant_withholding_count": 2,
    "accepted_node_warrant_withholding_count": 3,
    "accepted_brittleness_recalculation_count": 3,
    "accepted_non_positive_boundary_count": 2,
    "standalone_claim_warrant_change_count": 0, "node_warrant_change_count": 0,
    "numeric_brittleness_change_count": 0, "score_change_count": 0,
    "fault_status_change_count": 0, "fault_closure_count": 0,
}
EXPECTED_DECISION_HASHES = {
    "README.md": "1fed02ea91f19846f9816d5320222ea08a9d30795511e552f11327315f149d73",
    "decision-record.json": "5f2d043054eada28577b75f0c03574db0caf8b8e261ccf6eb3c37cb3d3a8d622",
    "decision-state.json": "90928ca1886ccdae20693470454a5042ad8753b628931855789fec8b200c0404",
    "decision-summary.md": "a91784bc71c7a8dbae3da77bf8ea0ab26c473c094a72be20d05824b062396381",
    "reviewer-instruction.md": "8189a33869e2393131a28631bff3d9d1050a9c1d46dc0c3c9d7ef427ba3449f6",
}
EXPECTED_MANIFEST_HASH = "cc6780411f43b5007cf209f87523b13f9b70ab5943a1866f397ca38f6b4fcb57"
EXPECTED_LOCK_HASH = "32272c07fce89c4d43f912cd841d769be9dcacf7e3d6886f1ef39ce779c0bb78"
PROHIBITED_PATHS = {
    "standalone-claim-warrants.jsonl", "claim-warrant-status.jsonl",
    "node-warrants.jsonl", "node-warrant-status.jsonl",
    "node-brittleness-overlay.jsonl", "brittleness-recalculation.json",
    "claim-graph-mutation.json", "array-seed-mutation.json",
    "fault-status-changes.jsonl", "fault-closure.json", "monograph-patch.md",
    "commit-receipt.json", "push-receipt.json",
}


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _object(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"expected object: {path}")
    return value


def _jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def validate_mof123_node_warrant_brittleness_review_decision_package(package_dir: Path, repo_root: Path) -> dict[str, Any]:
    errors: list[str] = []

    def check(condition: bool, error: str) -> None:
        if not condition:
            errors.append(error)

    required = set(EXPECTED_DECISION_HASHES) | {"manifest.json", "decision.lock.json"}
    for name in required:
        check((package_dir / name).is_file(), f"missing_file:{name}")
    for name in PROHIBITED_PATHS:
        check(not (package_dir / name).exists(), f"prohibited_path_present:{name}")
    if errors:
        return {"valid": False, "status": "INVALID", "errors": errors}

    review_dir = repo_root / REVIEW_RELATIVE
    parent_result = validate_mof123_node_warrant_brittleness_review_package(review_dir, repo_root)
    check(parent_result.get("valid") is True and parent_result.get("pending_review_item_count") == 17 and parent_result.get("proposed_standalone_claim_warrant_grant_count") == 9 and parent_result.get("proposed_node_warrant_grant_count") == 0 and parent_result.get("brittleness_recalculated") is False, "parent_review_invalid")

    for name, expected in EXPECTED_DECISION_HASHES.items():
        check(_sha256(package_dir / name) == expected, f"locked_decision_file_hash_mismatch:{name}")
    check(_sha256(package_dir / "manifest.json") == EXPECTED_MANIFEST_HASH, "unexpected_manifest_hash")
    check(_sha256(package_dir / "decision.lock.json") == EXPECTED_LOCK_HASH, "unexpected_decision_lock_hash")

    decision = _object(package_dir / "decision-record.json")
    state = _object(package_dir / "decision-state.json")
    manifest = _object(package_dir / "manifest.json")
    lock = _object(package_dir / "decision.lock.json")
    schema = _object(review_dir / "decision-record.schema.json")
    register = _jsonl(review_dir / "node-warrant-review-register.jsonl")
    brittleness = _jsonl(review_dir / "brittleness-recalculation-proposals.jsonl")

    check(manifest.get("package_id") == lock.get("package_id") == state.get("package_id") == PACKAGE_RELATIVE.name, "package_identity_mismatch")
    check(manifest.get("status") == lock.get("status") == state.get("status") == STATUS, "decision_status_mismatch")
    check(manifest.get("next_gate") == lock.get("next_gate") == state.get("next_gate") == NEXT_GATE, "decision_next_gate_mismatch")
    check(manifest.get("counts") == lock.get("counts") == state.get("counts") == EXPECTED_COUNTS, "decision_count_mismatch")
    check(manifest.get("files") == lock.get("decision_files_sha256") == EXPECTED_DECISION_HASHES, "decision_hash_roster_mismatch")
    check(lock.get("manifest_sha256") == EXPECTED_MANIFEST_HASH, "manifest_lock_binding_mismatch")
    for name, expected in manifest.get("files", {}).items():
        check(_sha256(package_dir / name) == expected, f"manifest_file_hash_mismatch:{name}")

    parent_hashes = manifest.get("parent_hashes")
    check(parent_hashes == lock.get("parent_hashes"), "parent_hash_roster_mismatch")
    if isinstance(parent_hashes, dict):
        for relative, expected in parent_hashes.items():
            path = repo_root / relative
            check(path.is_file(), f"missing_parent:{relative}")
            if path.is_file():
                check(_sha256(path) == expected, f"parent_hash_mismatch:{relative}")

    try:
        Draft202012Validator.check_schema(schema)
    except Exception:
        errors.append("invalid_decision_schema")
    schema_errors = list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(decision))
    check(not schema_errors, "decision_record_schema_invalid")
    assessment = assess_mof123_node_warrant_brittleness_review_decision(decision)
    check(assessment.get("status") == "ACCEPT_MOF_1_MOF_2_MOF_3_NODE_WARRANT_BRITTLENESS_REVIEW" and assessment.get("eligible_for_separate_integration") is True and assessment.get("standalone_claim_warrant_changed") is False and assessment.get("node_warrant_changed") is False and assessment.get("brittleness_recalculated") is False and assessment.get("score_changed") is False, "decision_assessment_mismatch")

    recommendations = {row["review_item_id"]: row for row in [*register, *brittleness]}
    decisions = {row.get("id"): row for row in decision.get("review_items", []) if isinstance(row, dict)}
    check(set(recommendations) == set(decisions) == REVIEW_IDS, "review_item_identity_roster_mismatch")
    for review_id in REVIEW_IDS:
        proposal = recommendations[review_id]
        item = decisions[review_id]
        check(proposal.get("recommended_human_disposition") == "ACCEPT_PROPOSED" and item.get("disposition") == "ACCEPT_PROPOSED" and bool(item.get("notes")) and item.get("change_requests") == [], f"accepted_review_item_mismatch:{review_id}")

    claim_rows = [row for row in register if row.get("review_item_type") == "STANDALONE_CLAIM_WARRANT"]
    grant_rows = [row for row in claim_rows if row.get("bounded_standalone_claim_warrant_proposed") is True]
    boundary_rows = [row for row in claim_rows if row.get("boundary_edge_warrant_count") == 1]
    node_rows = [row for row in register if row.get("review_item_type") == "NODE_WARRANT"]
    check({row.get("claim_fragment_id") for row in grant_rows} == GRANT_FRAGMENT_IDS and len(boundary_rows) == 2 and len(node_rows) == 3, "accepted_recommendation_roster_mismatch")
    check(all(row.get("positive_edge_warrant_count") == 0 and row.get("bounded_standalone_claim_warrant_proposed") is False for row in boundary_rows), "accepted_boundary_polarity_mismatch")
    check(all(row.get("proposed_outcome", "").startswith("WITHHOLD_MOF_") for row in node_rows), "accepted_node_withholding_mismatch")

    score_state = state.get("accepted_proposed_scores", {})
    check(set(score_state) == set(EXPECTED_SCORES) and len(brittleness) == 3, "accepted_score_roster_mismatch")
    for row in brittleness:
        node_id = row["node_id"]
        raw_score, raw_band, proposed_score, proposed_band, delta = EXPECTED_SCORES[node_id]
        check((row.get("raw_score"), row.get("raw_band"), row.get("proposed_score"), row.get("proposed_band"), row.get("score_change")) == (raw_score, raw_band, proposed_score, proposed_band, delta), f"accepted_score_mismatch:{node_id}")
        accepted = score_state[node_id]
        check((accepted.get("raw_score"), accepted.get("raw_band"), accepted.get("proposed_score"), accepted.get("proposed_band"), accepted.get("score_change")) == (raw_score, raw_band, proposed_score, proposed_band, delta), f"decision_score_state_mismatch:{node_id}")
        check(row.get("score_modified") is False and row.get("warrant_status_modified") is False, f"score_applied_in_parent:{node_id}")

    check(decision.get("reviewer", {}).get("reviewer_id") == "zac-nickens" and decision.get("overall_disposition") == "ACCEPT_MOF_1_MOF_2_MOF_3_NODE_WARRANT_BRITTLENESS_REVIEW" and "'accepted'" in decision.get("attestation", {}).get("reviewer_signature", ""), "reviewer_evidence_mismatch")
    check(state.get("reviewer_confirmation") == "accepted" and lock.get("review_evidence", {}).get("reviewer_confirmation") == "accepted" and lock.get("review_evidence", {}).get("all_seventeen_items_reviewed") is True, "review_confirmation_mismatch")

    authority = state.get("authority", {})
    expected_true = {"edge_warrants_integrated_by_parent", "human_node_warrant_review_completed", "eligible_for_separate_integration"}
    check(isinstance(authority, dict) and all(value is (key in expected_true) for key, value in authority.items()), "decision_authority_boundary_mismatch")
    check(manifest.get("authority") == lock.get("authority") == authority, "decision_authority_roster_mismatch")

    return {
        "valid": not errors, "status": "PASS" if not errors else "INVALID", "errors": errors,
        "review_completed": not errors, "eligible_for_separate_integration": not errors,
        "accepted_item_count": len(decisions),
        "accepted_bounded_claim_warrant_recommendation_count": len(grant_rows),
        "accepted_standalone_claim_withholding_count": len(boundary_rows),
        "accepted_node_withholding_count": len(node_rows),
        "accepted_brittleness_recalculation_count": len(brittleness),
        "accepted_proposed_scores": {node_id: values[2] for node_id, values in EXPECTED_SCORES.items()},
        "standalone_claim_warrant_change_count": 0, "node_warrant_change_count": 0,
        "brittleness_recalculated": False, "score_change_count": 0,
        "fault_status_change_count": 0, "fault_closure_count": 0,
        "next_gate": NEXT_GATE,
    }

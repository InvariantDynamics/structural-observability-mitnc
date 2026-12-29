"""Validate the pending MOF-1/MOF-2/MOF-3 node-warrant and brittleness review."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


PACKAGE_NAME = "critical-band-node-warrant-brittleness-review-mof-1-mof-2-mof-3-v0.1"
MONOGRAPH_RELATIVE = Path("projects/structural-observability-theory/research-monograph")
ARRAY_RELATIVE = MONOGRAPH_RELATIVE / "epistemic-array-evidence-seed-v0.5/artifacts"
NODE_IDS = {"MOF-1", "MOF-2", "MOF-3"}
GRANT_FRAGMENT_IDS = {
    "MOF1-FRAGMENT-01", "MOF1-FRAGMENT-02",
    "MOF2-FRAGMENT-01", "MOF2-FRAGMENT-02", "MOF2-FRAGMENT-03",
    "MOF3-FRAGMENT-01", "MOF3-FRAGMENT-02", "MOF3-FRAGMENT-04", "MOF3-FRAGMENT-05",
}
BOUNDARY_FRAGMENT_IDS = {"MOF2-FRAGMENT-04", "MOF3-FRAGMENT-03"}
REVIEW_IDS = {f"MOF123-NWB-REV-{index:02d}" for index in range(1, 18)}
EXPECTED_SCORES = {
    "MOF-1": (90, "Critical", 50, "High", -40),
    "MOF-2": (75, "Critical", 25, "Medium", -50),
    "MOF-3": (97, "Critical", 25, "Medium", -72),
}
COMPONENT_KEYS = {
    "internal_grounding_gap", "citation_resolution_gap", "direct_external_gap", "method_gap",
    "rival_gap", "role_diversity_gap", "candidate_volume_gap", "inherited_provenance_gap",
}
EXPECTED_COUNTS = {
    "claim_review_count": 11, "node_review_count": 3, "brittleness_review_count": 3,
    "total_review_item_count": 17, "pending_review_item_count": 17,
    "recommended_accept_proposed_count": 17,
    "proposed_bounded_standalone_claim_warrant_grant_count": 9,
    "proposed_standalone_claim_warrant_withhold_count": 2,
    "proposed_node_warrant_grant_count": 0,
    "proposed_numeric_brittleness_change_count": 3,
    "positive_edge_warrant_count": 9, "non_positive_boundary_warrant_count": 2,
    "deferred_ineligible_source_count": 3, "mapped_fault_count": 0,
}
EXPECTED_PACKAGE_HASHES = {
    "README.md": "078a990f8ae481c7ce3b9cf3d3d2878bdf0f85a0561d594b41d42fc3d68b4271",
    "brittleness-recalculation-proposals.jsonl": "88089b715252b7503eccf369404d99f5582c0e757c4e2c0fe762db3ddb67e7b8",
    "decision-record.schema.json": "d91051defec0a5e8bbf981a6ba429fc891b31f69717668fcfef505cb2ad8fa3f",
    "decision-record.template.json": "8cdf99784d0558d23c85f8d7add87c560c7f7bc66905bfc6d6c4fb40baa87547",
    "fault-routing-readback.jsonl": "5a961afef5fd640937414a48bb9593877664420df8b88200d2a1ba4cd7869b91",
    "manifest.json": "2d898b68766824f418e7e7aaf14b0dbe51889f9f2aea5bdc836d65b92ce006a9",
    "node-warrant-review-register.jsonl": "6b5d26043f90f3f23e81793c9301909c89ba8ab7cf8cf257fce9d0d62cfe353a",
    "resolution-events.jsonl": "6daccb9d0d67cf47eb4b948febfc41f6b2854ed55b6ece35edcf9a4b71ada945",
    "review-brief.md": "a812275aaba7b055c073a6929d237a0e49b237b4203c6105586ddf500d92b07a",
    "review-checklist.md": "b4b9efcb9d7adfd9a9dbe687d45725d7aa52ae437609d682834ed4e9f0df63f0",
    "review-contract.json": "71c66d9eb19ffbbe3c08fb70706ac037e303392d2b4b1485fbf3906f8c977533",
    "review-state.json": "2e67aaf674dfd9411f4ccbee0e798bd5da982dadcca6d106a8db197f02f1dd1e",
    "review.lock.json": "55cd07e615f8f739c1f5c36466fd4c992b125e7822bcc810658a53330f755bd8",
}
PROHIBITED_PATHS = {
    "claim-warrant-status.jsonl", "node-warrant-status.jsonl", "brittleness-recalculation.json",
    "brittleness-overlay.jsonl", "claim-graph-integration.json", "fault-status-updates.jsonl",
}


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"expected object: {path}")
    return value


def _jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def _authority_is_unapplied(authority: dict[str, Any]) -> bool:
    allowed_true = {"edge_warrants_integrated_by_parent"}
    return all(value is (key in allowed_true) for key, value in authority.items())


def assess_mof123_node_warrant_brittleness_review_decision(record: dict[str, Any]) -> dict[str, Any]:
    base = {
        "standalone_claim_warrant_changed": False, "node_warrant_changed": False,
        "brittleness_recalculated": False, "score_changed": False,
        "claim_graph_modified": False, "fault_statuses_changed": False,
    }
    if record.get("artifact") != "mof123-node-warrant-brittleness-review-decision-v0.1":
        return {"status": "INVALID_DECISION", "eligible_for_separate_integration": False, **base}
    items = record.get("review_items")
    if record.get("record_status") == "DRAFT_REVIEW_RECORD" and record.get("overall_disposition") == "PENDING":
        pending = isinstance(items, list) and {item.get("id") for item in items if isinstance(item, dict)} == REVIEW_IDS and all(item.get("disposition") == "PENDING" for item in items)
        return {"status": "PENDING_REVIEW" if pending else "INVALID_DECISION", "eligible_for_separate_integration": False, **base}
    accepted = (
        record.get("record_status") == "REVIEW_COMPLETE"
        and record.get("overall_disposition") == "ACCEPT_MOF_1_MOF_2_MOF_3_NODE_WARRANT_BRITTLENESS_REVIEW"
        and isinstance(items, list)
        and {item.get("id") for item in items if isinstance(item, dict)} == REVIEW_IDS
        and all(item.get("disposition") == "ACCEPT_PROPOSED" for item in items)
        and isinstance(record.get("attestation"), dict)
        and all(value for key, value in record["attestation"].items() if key != "reviewer_signature")
        and bool(record["attestation"].get("reviewer_signature"))
    )
    return {"status": record.get("overall_disposition") if accepted else "REVIEW_COMPLETE_NOT_ACCEPTED_AS_PROPOSED", "eligible_for_separate_integration": accepted, **base}


def validate_mof123_node_warrant_brittleness_review_package(package_dir: Path, repo_root: Path) -> dict[str, Any]:
    errors: list[str] = []

    def check(condition: bool, error: str) -> None:
        if not condition:
            errors.append(error)

    for name, expected in EXPECTED_PACKAGE_HASHES.items():
        path = package_dir / name
        check(path.is_file(), f"missing_package_file:{name}")
        if path.is_file():
            check(_sha256(path) == expected, f"locked_review_hash_mismatch:{name}")
    for name in PROHIBITED_PATHS:
        check(not (package_dir / name).exists(), f"prohibited_path_present:{name}")
    if errors:
        return {"valid": False, "status": "INVALID", "errors": errors}

    manifest = _json(package_dir / "manifest.json")
    lock = _json(package_dir / "review.lock.json")
    contract = _json(package_dir / "review-contract.json")
    state = _json(package_dir / "review-state.json")
    template = _json(package_dir / "decision-record.template.json")
    schema = _json(package_dir / "decision-record.schema.json")
    register = _jsonl(package_dir / "node-warrant-review-register.jsonl")
    brittleness = _jsonl(package_dir / "brittleness-recalculation-proposals.jsonl")
    faults = _jsonl(package_dir / "fault-routing-readback.jsonl")
    events = _jsonl(package_dir / "resolution-events.jsonl")

    check(manifest.get("package_id") == PACKAGE_NAME == lock.get("package_id") == state.get("package_id"), "package_identity_mismatch")
    check(manifest.get("status") == lock.get("status") == state.get("status"), "package_status_mismatch")
    check(manifest.get("next_gate") == lock.get("next_gate") == state.get("next_gate"), "package_next_gate_mismatch")
    check(manifest.get("counts") == lock.get("counts") == state.get("counts") == contract.get("review_counts") == EXPECTED_COUNTS, "review_count_contract_mismatch")
    check(_sha256(package_dir / "manifest.json") == lock.get("manifest_sha256"), "manifest_lock_hash_mismatch")
    check(manifest.get("files") == lock.get("review_files_sha256"), "manifest_lock_file_roster_mismatch")
    for name, expected in manifest.get("files", {}).items():
        check((package_dir / name).is_file() and _sha256(package_dir / name) == expected, f"manifest_content_hash_mismatch:{name}")

    parent_hashes = contract.get("parent_hashes")
    check(parent_hashes == manifest.get("parent_hashes") == lock.get("parent_hashes"), "contract_parent_binding_roster_mismatch")
    if isinstance(parent_hashes, dict):
        for relative, expected in parent_hashes.items():
            path = repo_root / relative
            check(path.is_file(), f"missing_parent:{relative}")
            if path.is_file():
                check(_sha256(path) == expected, f"parent_hash_mismatch:{relative}")

    claim_rows = [row for row in register if row.get("review_item_type") == "STANDALONE_CLAIM_WARRANT"]
    node_rows = [row for row in register if row.get("review_item_type") == "NODE_WARRANT"]
    check(len(claim_rows) == 11 and len(node_rows) == 3 and len(register) == 14, "review_register_count_mismatch")
    check({row.get("claim_fragment_id") for row in claim_rows} == GRANT_FRAGMENT_IDS | BOUNDARY_FRAGMENT_IDS, "claim_fragment_roster_mismatch")
    check({row.get("node_id") for row in node_rows} == NODE_IDS, "node_review_roster_mismatch")
    review_item_ids = {row.get("review_item_id") for row in register} | {row.get("review_item_id") for row in brittleness}
    check(review_item_ids == REVIEW_IDS, "review_item_identity_roster_mismatch")
    grant_rows = [row for row in claim_rows if row.get("bounded_standalone_claim_warrant_proposed") is True]
    boundary_rows = [row for row in claim_rows if row.get("claim_fragment_id") in BOUNDARY_FRAGMENT_IDS]
    check({row.get("claim_fragment_id") for row in grant_rows} == GRANT_FRAGMENT_IDS, "bounded_claim_grant_roster_mismatch")
    check(all(row.get("proposed_outcome") == "GRANT_BOUNDED_STANDALONE_CLAIM_WARRANT_RETAIN_SOURCE_LIMITS" and row.get("positive_edge_warrant_count") == 1 and row.get("source_assumptions_binding") is True for row in grant_rows), "bounded_claim_grant_scope_mismatch")
    check(all(row.get("proposed_outcome") == "WITHHOLD_STANDALONE_CLAIM_WARRANT_RETAIN_NON_POSITIVE_BOUNDARY" and row.get("positive_edge_warrant_count") == 0 and row.get("boundary_edge_warrant_count") == 1 and row.get("bounded_standalone_claim_warrant_proposed") is False for row in boundary_rows), "boundary_claim_treatment_mismatch")
    check(all(row.get("proposed_outcome", "").startswith("WITHHOLD_MOF_") and row.get("node_warrant_changed") is False for row in node_rows), "node_warrant_recommendation_mismatch")
    check(all(row.get("review_status") == "PENDING" and row.get("recommended_human_disposition") == "ACCEPT_PROPOSED" for row in register), "review_register_not_pending")
    check(all(row.get(key) is False for row in register for key in ("external_source_warrant_changed", "standalone_claim_warrant_changed", "node_warrant_changed", "brittleness_recalculated", "score_changed")), "review_register_applied_change_detected")

    raw_rows = {row["node_id"]: row for row in _jsonl(repo_root / ARRAY_RELATIVE / "node-brittleness.jsonl") if row.get("node_id") in NODE_IDS}
    check(len(brittleness) == 3 and {row.get("node_id") for row in brittleness} == NODE_IDS, "brittleness_review_roster_mismatch")
    for row in brittleness:
        node_id = row.get("node_id")
        raw_score, raw_band, proposed_score, proposed_band, delta = EXPECTED_SCORES[node_id]
        raw_components = row.get("raw_components", {})
        proposed_components = row.get("proposed_components", {})
        check(set(raw_components) == COMPONENT_KEYS and sum(raw_components.values()) == raw_score, f"raw_component_mismatch:{node_id}")
        check(set(proposed_components) == COMPONENT_KEYS and sum(proposed_components.values()) == proposed_score, f"proposed_component_mismatch:{node_id}")
        check((row.get("raw_score"), row.get("raw_band"), row.get("proposed_score"), row.get("proposed_band"), row.get("score_change")) == (raw_score, raw_band, proposed_score, proposed_band, delta), f"brittleness_score_mismatch:{node_id}")
        check(raw_rows[node_id].get("brittleness_score") == raw_score and raw_rows[node_id].get("brittleness_band") == raw_band, f"canonical_raw_score_changed:{node_id}")
        check(proposed_components.get("internal_grounding_gap") == 0 and proposed_components.get("citation_resolution_gap") == 25 and proposed_components.get("direct_external_gap") == 0, f"core_component_boundary_mismatch:{node_id}")
        if node_id == "MOF-1":
            check((proposed_components.get("method_gap"), proposed_components.get("rival_gap"), proposed_components.get("role_diversity_gap")) == (10, 10, 5), "mof1_retained_gap_mismatch")
        else:
            check(all(proposed_components.get(key) == 0 for key in COMPONENT_KEYS - {"citation_resolution_gap"}), f"mof23_component_mismatch:{node_id}")
        check(row.get("score_modified") is False and row.get("warrant_status_modified") is False and "not truth" in row.get("interpretation_boundary", ""), f"brittleness_authority_boundary_mismatch:{node_id}")

    check(len(faults) == 1 and faults[0].get("mapped_fault_count", 0) == 0 and faults[0].get("fault_status_changed") is False and faults[0].get("fault_closed") is False, "fault_boundary_mismatch")
    check(len(events) == 1 and events[0].get("pending_review_item_count") == 17 and events[0].get("proposed_brittleness_change_count") == 3 and events[0].get("brittleness_recalculated") is False, "resolution_event_mismatch")
    for container in (manifest, lock, state, contract):
        authority = container.get("authority") if "authority" in container else container.get("authority_boundary")
        check(isinstance(authority, dict) and _authority_is_unapplied(authority), "authority_boundary_mismatch")

    decision_result = assess_mof123_node_warrant_brittleness_review_decision(template)
    check(decision_result.get("status") == "PENDING_REVIEW", "decision_template_not_pending")
    check(template.get("parent_contract_sha256") == _sha256(package_dir / "review-contract.json"), "decision_parent_contract_mismatch")
    check(schema.get("properties", {}).get("parent_contract_sha256", {}).get("const") == _sha256(package_dir / "review-contract.json"), "decision_schema_parent_contract_mismatch")

    return {
        "valid": not errors, "status": "PASS" if not errors else "INVALID", "errors": errors,
        "claim_review_count": len(claim_rows), "node_review_count": len(node_rows),
        "brittleness_review_count": len(brittleness), "pending_review_item_count": len(review_item_ids),
        "proposed_standalone_claim_warrant_grant_count": len(grant_rows),
        "proposed_node_warrant_grant_count": 0,
        "proposed_scores": {node_id: EXPECTED_SCORES[node_id][2] for node_id in sorted(NODE_IDS)},
        "fault_status_change_count": 0, "fault_closure_count": 0,
        "node_warrant_changed": False, "brittleness_recalculated": False, "score_changed": False,
        "next_gate": manifest.get("next_gate"),
    }

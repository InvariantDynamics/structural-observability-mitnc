"""Validate the accepted COMPOBS-1 node-warrant and brittleness decision."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

from ps_suite.computational_observability_node_warrant_brittleness_review import (
    assess_computational_observability_node_warrant_brittleness_review_decision,
    validate_computational_observability_node_warrant_brittleness_review,
)


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-node-warrant-brittleness-review-decision-v0.1"
)
REVIEW_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-node-warrant-brittleness-review-v0.1"
)
STATUS = "COMPOBS_1_NODE_WARRANT_BRITTLENESS_REVIEW_ACCEPTED_INTEGRATION_NOT_EXECUTED"
NEXT_GATE = "BUILD_COMPOBS_1_NODE_WARRANT_BRITTLENESS_INTEGRATION_ARTIFACT"
REVIEWED_AT = "2026-08-27T08:04:31-05:00"
DECISION_LOCK_SHA256 = "45ee28441b1a9c0f0dddb93b0a29dea0bc4996f922fcb62703a46229fd5f1ee9"
EXPECTED_PARENT_HASHES = {
    f"{REVIEW_PACKAGE_RELATIVE}/manifest.json": "5b0688788aeef52356223e5ca7f723746c6ff52809284afb6bf46eeda14ffe4a",
    f"{REVIEW_PACKAGE_RELATIVE}/review.lock.json": "c5e2aa39752a97e47e846442b7d58b1e61496b706fff9fce7af269f80e5f5216",
    f"{REVIEW_PACKAGE_RELATIVE}/review-contract.json": "1af236708d6e2118fbf212c61d9dc3bd98e2010a2917b4b93f0f3b07291b4897",
    f"{REVIEW_PACKAGE_RELATIVE}/decision-record.schema.json": "7fb1d1eb0700a658f054d485799de0aace84c8c479644443eee38f1d5c8b1f62",
    f"{REVIEW_PACKAGE_RELATIVE}/decision-record.template.json": "8f9739dcd3fd40b994750be3b7b66e7f1b187c761c7adc97fe35d78a98a72a2f",
    f"{REVIEW_PACKAGE_RELATIVE}/node-warrant-review-register.jsonl": "6b9cf075662c5f19f72ca3153fcab5926cf80803118189752eb374ea45c77d02",
    f"{REVIEW_PACKAGE_RELATIVE}/brittleness-eligibility-review.jsonl": "8ea007016d2f7a3c984dfe53edd108a94d3bef302e5082916aea63306a3732aa",
    f"{REVIEW_PACKAGE_RELATIVE}/boundary-coverage-readback.jsonl": "57572d7843bd96647ba31472181715d378fe56613334d61b5f7ad37fc4a8bf71",
    f"{REVIEW_PACKAGE_RELATIVE}/review-checklist.md": "32ee42ab91680c77386d59703735d2ef2f0f2ba0d46ec6153435f220ba6e4397",
    f"{REVIEW_PACKAGE_RELATIVE}/review-state.json": "d66fec0d5194098f62d433d53622ce368f159f01a2e81e70a390a891838aa203",
    f"{REVIEW_PACKAGE_RELATIVE}/fault-routing-readback.json": "70c65395bdd69d1a07ece34491fe5ac0b1dfa9b4d90ff5681c4da1823bd23216",
}
EXPECTED_CONTENT_HASHES = {
    "README.md": "02f896d2854aba208dfd9c2d1a7f7403ae14b0595c72e4ca3c794ea6e339cc14",
    "reviewer-instruction.md": "c7f49fe850ce6ba890f826e783847545de76df0ba19e6f528f4b054e63285043",
    "decision-record.json": "8c5ba11c0e211b39d09a0b217771935a061b0afd6d534760c9b139f62dfd38d5",
    "decision-state.json": "c1b7c60742093c9a07aaab034b30d1d0d2d3287d7b41a9773f2045e434673df2",
    "decision-summary.md": "7a9c85486b2e35503e649850ea08cb3c93ea8c4fc0bf37faccdea8a2ea239fcd",
}
EXPECTED_COUNTS = {
    "review_item_count": 15,
    "accepted_item_count": 15,
    "accepted_bounded_standalone_claim_warrant_recommendation_count": 4,
    "accepted_standalone_claim_warrant_withholding_count": 9,
    "accepted_node_warrant_withholding_count": 1,
    "accepted_brittleness_deferral_count": 1,
    "accepted_non_positive_boundary_count": 6,
    "standalone_claim_warrant_change_count": 0,
    "node_warrant_change_count": 0,
    "numeric_brittleness_change_count": 0,
    "score_change_count": 0,
    "fault_status_change_count": 0,
    "fault_closure_count": 0,
}
EXPECTED_AUTHORITY = {
    "edge_warrants_integrated_by_parent": True,
    "human_node_warrant_review_completed": True,
    "eligible_for_separate_integration": True,
    "integration_executed": False,
    "external_source_warrant_changed": False,
    "standalone_claim_warrant_changed": False,
    "node_warrant_changed": False,
    "brittleness_recalculated": False,
    "score_changed": False,
    "claim_graph_modified": False,
    "base_array_seed_modified": False,
    "fault_statuses_changed": False,
    "faults_closed": False,
    "monograph_edited": False,
    "scientific_result_created": False,
    "action_authority_granted": False,
    "publication_authorized": False,
    "commit_created": False,
    "pushed": False,
}
REVIEW_IDS = {f"COMPOBS-NWB-REV-{index:02d}" for index in range(1, 16)}
GRANT_FRAGMENT_IDS = {
    "COMPOBS-FRAGMENT-02",
    "COMPOBS-FRAGMENT-09",
    "COMPOBS-FRAGMENT-10",
    "COMPOBS-FRAGMENT-12",
}
PROHIBITED_PATHS = {
    "external-source-warrants.jsonl",
    "standalone-claim-warrants.jsonl",
    "claim-warrant-changes.jsonl",
    "node-warrants.jsonl",
    "node-warrant-changes.jsonl",
    "node-warrant-status.jsonl",
    "brittleness-recalculation.json",
    "brittleness-overlay.jsonl",
    "score-changes.jsonl",
    "claim-graph-mutation.json",
    "array-seed-mutation.json",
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


def validate_computational_observability_node_warrant_brittleness_review_decision(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate all fifteen acceptances without applying their proposals."""

    errors: list[str] = []
    required = set(EXPECTED_CONTENT_HASHES) | {"manifest.json", "decision.lock.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    if errors:
        return {
            "valid": False,
            "status": "INVALID_COMPOBS_1_NODE_WARRANT_BRITTLENESS_REVIEW_DECISION",
            "errors": errors,
        }

    review_dir = repo_root / REVIEW_PACKAGE_RELATIVE
    parent = validate_computational_observability_node_warrant_brittleness_review(
        review_dir,
        repo_root,
    )
    _error(
        errors,
        parent.get("valid") is True
        and parent.get("claim_review_count") == 13
        and parent.get("node_review_count") == 1
        and parent.get("brittleness_eligibility_review_count") == 1
        and parent.get("pending_review_item_count") == 15
        and parent.get("standalone_claim_warrant_change_count") == 0
        and parent.get("node_warrant_change_count") == 0
        and parent.get("brittleness_recalculated") is False,
        "parent_review_invalid",
    )

    lock = _object(package_dir / "decision.lock.json")
    manifest = _object(package_dir / "manifest.json")
    state = _object(package_dir / "decision-state.json")
    decision = _object(package_dir / "decision-record.json")
    schema = _object(review_dir / "decision-record.schema.json")
    recommendations = {
        item["review_item_id"]: item
        for item in [
            *_jsonl(review_dir / "node-warrant-review-register.jsonl"),
            *_jsonl(review_dir / "brittleness-eligibility-review.jsonl"),
        ]
    }

    _error(errors, sha256_file(package_dir / "decision.lock.json") == DECISION_LOCK_SHA256, "unexpected_decision_lock_hash")
    _error(errors, lock.get("locked") is True, "decision_not_locked")
    for name, obj in (("lock", lock), ("manifest", manifest), ("state", state)):
        _error(errors, obj.get("status") == STATUS, f"status_mismatch:{name}")
        _error(errors, obj.get("next_gate") == NEXT_GATE, f"next_gate_mismatch:{name}")
        _error(errors, dict(_mapping(obj.get("counts"))) == EXPECTED_COUNTS, f"counts_mismatch:{name}")
        _error(errors, dict(_mapping(obj.get("authority"))) == EXPECTED_AUTHORITY, f"authority_mismatch:{name}")
        _error(
            errors,
            set(obj.get("accepted_bounded_claim_warrant_fragment_ids", [])) == GRANT_FRAGMENT_IDS,
            f"accepted_claim_grant_roster_mismatch:{name}",
        )
    _error(errors, lock.get("manifest_sha256") == sha256_file(package_dir / "manifest.json"), "manifest_hash_mismatch")
    _error(errors, dict(_mapping(lock.get("decision_files_sha256"))) == EXPECTED_CONTENT_HASHES, "lock_file_roster_mismatch")
    _error(errors, dict(_mapping(manifest.get("files"))) == EXPECTED_CONTENT_HASHES, "manifest_file_roster_mismatch")
    for name, expected in EXPECTED_CONTENT_HASHES.items():
        _error(errors, sha256_file(package_dir / name) == expected, f"locked_decision_hash_mismatch:{name}")

    for name, obj in (("lock", lock), ("manifest", manifest)):
        _error(errors, dict(_mapping(obj.get("parent_hashes"))) == EXPECTED_PARENT_HASHES, f"parent_roster_mismatch:{name}")
    for relative, expected in EXPECTED_PARENT_HASHES.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_hash_mismatch:{relative}")

    try:
        Draft202012Validator.check_schema(schema)
    except Exception:
        errors.append("invalid_decision_schema")
    schema_errors = list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(decision))
    _error(errors, not schema_errors, "decision_record_schema_invalid")
    assessment = assess_computational_observability_node_warrant_brittleness_review_decision(decision)
    _error(
        errors,
        assessment.get("status") == "ACCEPT_COMPOBS_1_NODE_WARRANT_BRITTLENESS_REVIEW"
        and assessment.get("review_completed") is True
        and assessment.get("eligible_for_separate_integration") is True
        and assessment.get("standalone_claim_warrant_changed") is False
        and assessment.get("node_warrant_changed") is False
        and assessment.get("brittleness_recalculated") is False
        and assessment.get("score_changed") is False
        and assessment.get("claim_graph_modified") is False,
        "decision_assessment_mismatch",
    )

    decisions = {
        str(_mapping(item).get("id")): _mapping(item)
        for item in decision.get("review_items", [])
        if isinstance(item, Mapping)
    }
    _error(errors, len(decisions) == 15 and set(decisions) == REVIEW_IDS and set(recommendations) == REVIEW_IDS, "review_identity_roster_mismatch")
    accepted_grants: set[str] = set()
    accepted_withholds = 0
    accepted_boundary_count = 0
    for review_id in sorted(REVIEW_IDS):
        item = decisions.get(review_id, {})
        proposal = recommendations.get(review_id, {})
        proposed_outcome = str(proposal.get("proposed_outcome", ""))
        expected_notes = (
            f"Accepted exactly as proposed: {proposed_outcome}. "
            "No recommendation is applied by this decision package."
        )
        _error(
            errors,
            proposal.get("recommended_human_disposition") == "ACCEPT_PROPOSED"
            and item.get("disposition") == "ACCEPT_PROPOSED"
            and item.get("notes") == expected_notes
            and not item.get("change_requests"),
            f"accepted_item_mismatch:{review_id}",
        )
        if proposal.get("bounded_standalone_claim_warrant_proposed") is True:
            accepted_grants.add(str(proposal.get("claim_fragment_id")))
        if proposed_outcome.startswith("WITHHOLD_STANDALONE_CLAIM_WARRANT"):
            accepted_withholds += 1
        if proposal.get("review_item_type") == "STANDALONE_CLAIM_WARRANT":
            accepted_boundary_count += int(proposal.get("boundary_edge_warrant_count", 0))
    _error(errors, accepted_grants == GRANT_FRAGMENT_IDS, "accepted_claim_grant_roster_mismatch")
    _error(errors, accepted_withholds == 9, "accepted_claim_withholding_count_mismatch")
    _error(errors, accepted_boundary_count == 6, "accepted_boundary_count_mismatch")
    _error(
        errors,
        recommendations.get("COMPOBS-NWB-REV-14", {}).get("proposed_outcome")
        == "WITHHOLD_COMPOBS_1_NODE_WARRANT_RETAIN_RELATION_AND_BOUNDED_CLAIM_RECOMMENDATIONS"
        and recommendations.get("COMPOBS-NWB-REV-15", {}).get("proposed_outcome")
        == "DEFER_COMPOBS_1_BRITTLENESS_SCORING_UNTIL_SEPARATE_GRAPH_INTEGRATION_REVIEW",
        "node_or_brittleness_acceptance_mismatch",
    )

    instruction = (package_dir / "reviewer-instruction.md").read_text(encoding="utf-8")
    attestation = _mapping(decision.get("attestation"))
    _error(
        errors,
        "> Accepted." in instruction
        and "'Accepted.'" in str(attestation.get("reviewer_signature"))
        and all(value is True for key, value in attestation.items() if key != "reviewer_signature"),
        "reviewer_instruction_or_attestation_mismatch",
    )
    _error(
        errors,
        _mapping(decision.get("reviewer")).get("reviewer_id") == "zac-nickens"
        and _mapping(decision.get("reviewer")).get("reviewed_at") == REVIEWED_AT
        and decision.get("overall_disposition") == "ACCEPT_COMPOBS_1_NODE_WARRANT_BRITTLENESS_REVIEW"
        and bool(decision.get("overall_rationale")),
        "reviewer_or_overall_decision_mismatch",
    )
    _error(
        errors,
        _mapping(lock.get("review_evidence"))
        == {
            "reviewer_id": "zac-nickens",
            "reviewer_confirmation": "Accepted.",
            "reviewed_at": REVIEWED_AT,
            "all_fifteen_items_reviewed": True,
        },
        "lock_review_evidence_mismatch",
    )
    _error(errors, set(lock.get("review_item_ids", [])) == REVIEW_IDS, "lock_review_roster_mismatch")
    _error(errors, lock.get("overall_disposition") == "ACCEPT_COMPOBS_1_NODE_WARRANT_BRITTLENESS_REVIEW", "lock_disposition_mismatch")
    _error(errors, state.get("reviewer_confirmation") == "Accepted.", "state_reviewer_confirmation_mismatch")

    for name in sorted(PROHIBITED_PATHS):
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")

    return {
        "valid": not errors,
        "status": STATUS if not errors else "INVALID_COMPOBS_1_NODE_WARRANT_BRITTLENESS_REVIEW_DECISION",
        "errors": sorted(set(errors)),
        "next_gate": NEXT_GATE,
        "review_item_count": len(decisions),
        "accepted_item_count": sum(item.get("disposition") == "ACCEPT_PROPOSED" for item in decisions.values()),
        "accepted_bounded_standalone_claim_warrant_recommendation_count": len(accepted_grants),
        "accepted_standalone_claim_warrant_withholding_count": accepted_withholds,
        "accepted_node_warrant_withholding_count": 1,
        "accepted_brittleness_deferral_count": 1,
        "accepted_non_positive_boundary_count": accepted_boundary_count,
        "review_completed": assessment.get("review_completed") is True,
        "eligible_for_separate_integration": assessment.get("eligible_for_separate_integration") is True,
        "standalone_claim_warrant_change_count": 0,
        "node_warrant_change_count": 0,
        "brittleness_recalculated": False,
        "score_change_count": 0,
        "claim_graph_modified": False,
        "fault_status_change_count": 0,
    }

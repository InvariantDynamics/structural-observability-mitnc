"""Validate the accepted COMPOBS-1 edge-warrant review decision."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

from ps_suite.computational_observability_edge_warrant_review import (
    assess_computational_observability_edge_warrant_review_decision,
    validate_computational_observability_edge_warrant_review,
)


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-warrant-review-decision-v0.1"
)
REVIEW_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-warrant-review-v0.1"
)
STATUS = "COMPOBS_EDGE_WARRANT_REVIEW_ACCEPTED_INTEGRATION_NOT_EXECUTED"
NEXT_GATE = "BUILD_COMPOBS_1_TYPED_SOURCE_EDGE_WARRANT_INTEGRATION_ARTIFACT"
REVIEWED_AT = "2026-08-27T05:18:30-05:00"
DECISION_LOCK_SHA256 = "5f3e883236357e833d93e84cc96e55edf532192d7d5989e8593b8e5ef06206e7"
EXPECTED_PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-warrant-review-v0.1/warrant-review-contract.json":
        "7819cfee4d9dbd4b81a89f63f07e67db3ed603e457b38a6f73fc678040771248",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-warrant-review-v0.1/review.lock.json":
        "12aea9468e4e7aacf76f5d646385948c86391d064aeb5722c87cac816adfe7ed",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-warrant-review-v0.1/manifest.json":
        "ddeda009b80dd99f57ef1d80ee69d4aae500929fd94fe62e8e7d6d4806827310",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-warrant-review-v0.1/decision-record.schema.json":
        "032522a77269df5fab1bfddd6533a7c9ff3ad87890b90c87e3da379e4570bb00",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-warrant-review-v0.1/decision-record.template.json":
        "635b4af22ed809e39ff6198382ca0c312d10da19a40050ebc16ef709730f69e6",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-warrant-review-v0.1/warrant-review-register.jsonl":
        "9920ee2094353b8b82886cd0b6d9681a348dd3560460fe2ecc1d3463b6e0d8d3",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-warrant-review-v0.1/review-checklist.md":
        "43ab451f7902953720cb24dada71b6f317a9cf00fc9ef456d30d00b901b1ea79",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-warrant-review-v0.1/deferred-warrant-gaps.jsonl":
        "bb6c685336e2be92801a850a4195e61cfff259bb4b1b7880835f786e9af197a2",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-warrant-review-v0.1/review-state.json":
        "e4c67e6f37d9636f974d28fa9f6d7d86b95059325f6b6bb019fd3ddbec21be09",
}
EXPECTED_CONTENT_HASHES = {
    "README.md": "827a0bb7837871ca82c4bad84da7c95ea1ea6aa6bdd6a3cb22b9e86073ebbca7",
    "reviewer-instruction.md": "2c912565410c7c858b035fa3e172dad701bf86d9e1414339cf47c2501d548ca2",
    "decision-record.json": "f86aa6fea3a2ff23024afab72cb4a5304811b412d51e03f707242f72223f901a",
    "decision-state.json": "fb3f53e06a48c9fd2ca49ad9a48c6958f544c2d9ef9c7c558283cc3074fd2405",
    "decision-summary.md": "b0a2ddd8b32f4614d68ae8b4c3a600f58bb0f21f345902db8b576c9e47b63fd4",
}
EXPECTED_COUNTS = {
    "review_items": 13,
    "accepted_items": 13,
    "accepted_bounded_formal_warrants": 4,
    "accepted_bounded_method_warrants": 2,
    "accepted_bounded_engineering_warrants": 1,
    "accepted_boundary_relation_warrants": 6,
    "accepted_positive_support_relations": 7,
    "accepted_non_positive_boundary_relations": 6,
    "deferred_ineligible_sources": 12,
    "edge_warrants": 0,
    "node_warrant_changes": 0,
    "graph_mutations": 0,
    "score_changes": 0,
    "brittleness_recalculations": 0,
    "fault_status_changes": 0,
    "fault_closures": 0,
}
EXPECTED_AUTHORITY = {
    "typed_relations_integrated_by_parent": True,
    "human_edge_warrant_review_completed": True,
    "eligible_for_separate_warrant_integration": True,
    "warrant_integration_executed": False,
    "external_source_warrants_granted": False,
    "edge_warrants_granted": False,
    "full_node_claim_supported": False,
    "node_warrants_changed": False,
    "claim_graph_modified": False,
    "scores_changed": False,
    "brittleness_recalculated": False,
    "fault_statuses_changed": False,
    "faults_closed": False,
    "monograph_edited": False,
    "scientific_result_created": False,
    "publication_authorized": False,
    "commit_created": False,
    "pushed": False,
}
REVIEW_IDS = {f"COMPOBS-EWARRANT-REV-{index:02d}" for index in range(1, 14)}
EDGE_IDS = {f"COMPOBS-TYPED-EDGE-{index:04d}" for index in range(1, 14)}
PROHIBITED_PATHS = {
    "external-source-warrants.jsonl",
    "edge-warrants.jsonl",
    "node-warrants.jsonl",
    "node-warrant-changes.jsonl",
    "claim-graph-mutation.json",
    "score-changes.jsonl",
    "brittleness-recalculation.json",
    "fault-status-changes.jsonl",
    "fault-closures.jsonl",
    "monograph-patch.md",
    "warrant-integration.lock.json",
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


def _error(errors: list[str], condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def validate_computational_observability_edge_warrant_review_decision(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate acceptance while proving that warrant integration did not occur."""

    errors: list[str] = []
    required = set(EXPECTED_CONTENT_HASHES) | {"manifest.json", "decision.lock.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    if errors:
        return {"valid": False, "status": "INVALID_COMPOBS_EDGE_WARRANT_REVIEW_DECISION", "errors": errors}

    review_dir = repo_root / REVIEW_PACKAGE_RELATIVE
    parent = validate_computational_observability_edge_warrant_review(review_dir, repo_root)
    _error(
        errors,
        parent.get("valid") is True
        and parent.get("warrant_review_item_count") == 13
        and parent.get("pending_warrant_review_item_count") == 13
        and parent.get("edge_warrant_count") == 0,
        "parent_review_invalid",
    )

    lock = _object(package_dir / "decision.lock.json")
    manifest = _object(package_dir / "manifest.json")
    decision = _object(package_dir / "decision-record.json")
    state = _object(package_dir / "decision-state.json")
    schema = _object(review_dir / "decision-record.schema.json")
    register = _jsonl(review_dir / "warrant-review-register.jsonl")
    deferred = _jsonl(review_dir / "deferred-warrant-gaps.jsonl")

    _error(errors, sha256_file(package_dir / "decision.lock.json") == DECISION_LOCK_SHA256, "unexpected_decision_lock_hash")
    _error(errors, lock.get("locked") is True, "decision_not_locked")
    _error(errors, all(obj.get("status") == STATUS for obj in (lock, manifest, state)), "decision_status_mismatch")
    _error(errors, all(obj.get("next_gate") == NEXT_GATE for obj in (lock, manifest, state)), "next_gate_mismatch")
    _error(errors, lock.get("manifest_sha256") == sha256_file(package_dir / "manifest.json"), "manifest_hash_mismatch")
    _error(errors, dict(_mapping(lock.get("files_sha256"))) == EXPECTED_CONTENT_HASHES, "lock_file_roster_mismatch")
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
    assessment = assess_computational_observability_edge_warrant_review_decision(decision)
    _error(
        errors,
        assessment.get("status") == "ACCEPT_COMPOBS_EDGE_WARRANT_REVIEW"
        and assessment.get("review_completed") is True
        and assessment.get("eligible_for_separate_warrant_integration") is True
        and assessment.get("external_source_warrant_granted") is False
        and assessment.get("edge_warrant_granted") is False
        and assessment.get("full_node_claim_supported") is False
        and assessment.get("node_warrant_changed") is False
        and assessment.get("brittleness_recalculated") is False,
        "decision_assessment_mismatch",
    )

    decisions = {
        str(_mapping(item).get("id")): _mapping(item)
        for item in decision.get("review_items", [])
        if isinstance(item, Mapping)
    }
    proposals = {str(item.get("warrant_review_id")): item for item in register}
    _error(errors, len(decisions) == 13 and set(decisions) == REVIEW_IDS and set(proposals) == REVIEW_IDS, "review_identity_roster_mismatch")
    _error(errors, {str(item.get("edge_id")) for item in decisions.values()} == EDGE_IDS, "decision_edge_roster_mismatch")
    for review_id in sorted(REVIEW_IDS):
        item = decisions.get(review_id, {})
        proposal = proposals.get(review_id, {})
        _error(
            errors,
            item.get("edge_id") == proposal.get("edge_id")
            and proposal.get("recommended_human_disposition") == "ACCEPT_PROPOSED"
            and item.get("disposition") == "ACCEPT_PROPOSED"
            and bool(item.get("notes"))
            and not item.get("change_requests"),
            f"accepted_item_mismatch:{review_id}",
        )

    class_counts = {
        name: sum(item.get("proposed_warrant_class") == name for item in register)
        for name in (
            "BOUNDED_FORMAL_WARRANT",
            "BOUNDED_METHOD_WARRANT",
            "BOUNDED_ENGINEERING_WARRANT",
            "BOUNDARY_RELATION_WARRANT",
        )
    }
    _error(
        errors,
        class_counts
        == {
            "BOUNDED_FORMAL_WARRANT": 4,
            "BOUNDED_METHOD_WARRANT": 2,
            "BOUNDED_ENGINEERING_WARRANT": 1,
            "BOUNDARY_RELATION_WARRANT": 6,
        },
        "accepted_warrant_class_counts_mismatch",
    )
    boundary = [item for item in register if item.get("proposed_warrant_class") == "BOUNDARY_RELATION_WARRANT"]
    _error(errors, len(boundary) == 6 and all(item.get("positive_support_counting") is False for item in boundary), "boundary_warrant_polarity_mismatch")
    _error(
        errors,
        len(deferred) == 12
        and all(item.get("warrant_review_eligible") is False for item in deferred)
        and all(item.get("edge_warrant_granted") is False for item in deferred),
        "deferred_ineligible_mismatch",
    )

    _error(errors, decision.get("overall_disposition") == "ACCEPT_COMPOBS_EDGE_WARRANT_REVIEW", "overall_disposition_mismatch")
    _error(errors, _mapping(decision.get("reviewer")).get("reviewer_id") == "zac-nickens" and _mapping(decision.get("reviewer")).get("reviewed_at") == REVIEWED_AT, "reviewer_evidence_mismatch")
    _error(errors, "accepted" in str(_mapping(decision.get("attestation")).get("reviewer_signature")), "reviewer_signature_missing_instruction")
    instruction = (package_dir / "reviewer-instruction.md").read_text(encoding="utf-8")
    _error(errors, "> accepted" in instruction, "verbatim_instruction_missing")
    _error(
        errors,
        _mapping(lock.get("review_evidence"))
        == {
            "reviewer_id": "zac-nickens",
            "reviewer_confirmation": "accepted",
            "reviewed_at": REVIEWED_AT,
            "all_thirteen_items_reviewed": True,
        },
        "lock_review_evidence_mismatch",
    )

    for name, obj in (("lock", lock), ("manifest", manifest), ("state", state)):
        _error(errors, dict(_mapping(obj.get("counts"))) == EXPECTED_COUNTS, f"counts_mismatch:{name}")
        _error(errors, dict(_mapping(obj.get("authority"))) == EXPECTED_AUTHORITY, f"authority_mismatch:{name}")
    _error(errors, lock.get("overall_disposition") == "ACCEPT_COMPOBS_EDGE_WARRANT_REVIEW", "lock_disposition_mismatch")
    _error(errors, state.get("overall_disposition") == "ACCEPT_COMPOBS_EDGE_WARRANT_REVIEW", "state_disposition_mismatch")

    for name in sorted(PROHIBITED_PATHS):
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")

    return {
        "valid": not errors,
        "status": STATUS if not errors else "INVALID_COMPOBS_EDGE_WARRANT_REVIEW_DECISION",
        "errors": sorted(set(errors)),
        "next_gate": NEXT_GATE,
        "review_item_count": len(decisions),
        "accepted_item_count": sum(item.get("disposition") == "ACCEPT_PROPOSED" for item in decisions.values()),
        "accepted_bounded_formal_warrant_count": class_counts["BOUNDED_FORMAL_WARRANT"],
        "accepted_bounded_method_warrant_count": class_counts["BOUNDED_METHOD_WARRANT"],
        "accepted_bounded_engineering_warrant_count": class_counts["BOUNDED_ENGINEERING_WARRANT"],
        "accepted_boundary_relation_warrant_count": class_counts["BOUNDARY_RELATION_WARRANT"],
        "accepted_positive_support_count": 7,
        "accepted_non_positive_boundary_count": len(boundary),
        "deferred_ineligible_count": len(deferred),
        "review_completed": assessment.get("review_completed") is True,
        "eligible_for_separate_warrant_integration": assessment.get("eligible_for_separate_warrant_integration") is True,
        "external_source_warrant_count": 0,
        "edge_warrant_count": 0,
        "node_warrant_change_count": 0,
        "claim_graph_modified": False,
        "brittleness_recalculated": False,
        "fault_status_change_count": 0,
    }

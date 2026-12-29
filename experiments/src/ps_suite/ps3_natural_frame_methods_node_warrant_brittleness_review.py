"""Validate the pending PS-3 node-warrant and brittleness review package."""

from __future__ import annotations

from datetime import datetime
import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

from ps_suite.ps3_natural_frame_methods_edge_warrant_integration import (
    validate_edge_warrant_integration,
)
from ps_suite.ps3_natural_frame_methods_typed_edge_review import sha256_file

REVIEW_STATUS = "READY_FOR_HUMAN_NODE_WARRANT_AND_BRITTLENESS_REVIEW_NOT_REVIEWED"
PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-node-warrant-brittleness-review-v0.1"
)
EDGE_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-edge-warrant-integration-v0.1"
)
ARRAY_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.2/artifacts"
)
ADDENDUM_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-monograph-method-addendum-v0.1"
)
CONTRACT_SHA256 = "76fef0613cf3483ba73e7e73761c25b445c92005fd71b782063c358cf99114e2"
LOCK_SHA256 = "1176bd7b8da950a6c27db97abf3f9df85db906b237d013ef6cc62070ef7f4117"
EXPECTED_PARENT_BINDINGS = {
    f"{EDGE_PACKAGE_RELATIVE}/manifest.json": "7554e4dcaf6b4005e4ffeb2db6814519c0d1877f1cff837e08050d7f878af71b",
    f"{EDGE_PACKAGE_RELATIVE}/integration.lock.json": "2cb26d12d8ecec6f8122ca841b9cfb79c7b72a5de5905174cbbee808a2f60947",
    f"{EDGE_PACKAGE_RELATIVE}/edge-warrants.jsonl": "fa9a66eba67c8013d2dfb04007ed5e1b26abe3ad32aec06706fea41c1a9ab616",
    f"{EDGE_PACKAGE_RELATIVE}/claim-edge-warrant-summary.jsonl": "f0d281667813ea0157f59ba83550e229422c91358074ee5b1e432ab72c50a27f",
    f"{ARRAY_RELATIVE}/manifest-v0.2.json": "83cd982202fd0fffbaf438b8c79ae27e580f2f84d63117ca5bb75e0aa799a3d7",
    f"{ARRAY_RELATIVE}/claim-graph-spine-data.json": "db8e62055a0a7802c37b525be3bc82e97536789fa6b316c61fa9b631e4aa3479",
    f"{ARRAY_RELATIVE}/node-brittleness.jsonl": "126b3bf8cf415eca46eb9a9b3c70a182fc520a432c6948f4b4dbb127c24d988c",
    f"{ARRAY_RELATIVE}/node-external-coverage.jsonl": "8055f07cf4b05d0950c1444dbc59da5687f9ca2421845d38e8bdbf7c8646a7fa",
    f"{ADDENDUM_RELATIVE}/manifest.json": "780c9e3527d1ee8a99e60bb3bba6b695be7f36d2a5b7a321cfe900a2f388bea2",
    f"{ADDENDUM_RELATIVE}/natural-frame-empirical-qualification.md": "6ce1210c6d0eb2b0734e5ba5117eda2b2862f8e8ddf588a2cde4c66df8824bee",
}
EXPECTED_LOCK_PARENT_BINDINGS = {
    "edge_warrant_manifest_sha256": "7554e4dcaf6b4005e4ffeb2db6814519c0d1877f1cff837e08050d7f878af71b",
    "edge_warrant_lock_sha256": "2cb26d12d8ecec6f8122ca841b9cfb79c7b72a5de5905174cbbee808a2f60947",
    "edge_warrants_sha256": "fa9a66eba67c8013d2dfb04007ed5e1b26abe3ad32aec06706fea41c1a9ab616",
    "claim_edge_summary_sha256": "f0d281667813ea0157f59ba83550e229422c91358074ee5b1e432ab72c50a27f",
    "array_manifest_sha256": "83cd982202fd0fffbaf438b8c79ae27e580f2f84d63117ca5bb75e0aa799a3d7",
    "claim_graph_spine_sha256": "db8e62055a0a7802c37b525be3bc82e97536789fa6b316c61fa9b631e4aa3479",
    "node_brittleness_sha256": "126b3bf8cf415eca46eb9a9b3c70a182fc520a432c6948f4b4dbb127c24d988c",
    "node_external_coverage_sha256": "8055f07cf4b05d0950c1444dbc59da5687f9ca2421845d38e8bdbf7c8646a7fa",
    "method_addendum_manifest_sha256": "780c9e3527d1ee8a99e60bb3bba6b695be7f36d2a5b7a321cfe900a2f388bea2",
    "method_addendum_text_sha256": "6ce1210c6d0eb2b0734e5ba5117eda2b2862f8e8ddf588a2cde4c66df8824bee",
}
EXPECTED_REVIEW_HASHES = {
    "README.md": "04ca7a2899e9cf37114a5970747f94a080cb7c8fcfcd9dccd0a56971fd3fa7a8",
    "review-contract.json": CONTRACT_SHA256,
    "node-warrant-review-register.jsonl": "8891afd1183c6e044f82a3fd94771a46c02a122aa6725d008b99173d8e772bcd",
    "brittleness-recalculation-proposals.jsonl": "e3693f755ec417f8c57314819c134f95f8f73a3a18b8c85e9da0e7961fe33ab7",
    "review-brief.md": "b41d7dde58d75526ac8c4d90d89186f4eaf7d27416ae5aba0ba7de82d25bc8b6",
    "review-checklist.md": "4b7b6b812b76b9fa2727587163842db82c7f21a0ce92da3c00a1bb0ba3013746",
    "decision-record.schema.json": "2130e8b6f6a174f10dd75ec6da09cf5f16b57191a3168e24ba850e28aeba0dc5",
    "decision-record.template.json": "df41608df162ea65aaa236b9c7822720332d27f0517753d272fff4b95435a07f",
    "review-state.json": "fb913097dba842201cc90dd8bbd3e002144b3a84db3c1fa84dbb74a3ab496334",
    "fault-findings.jsonl": "1d679523fe96bdb9e7c90d7ac46b2e9ad9fafe2f3afee5b5e59418b0fac6b2e1",
    "resolution-events.jsonl": "e3ccdf46335e2d5206b2f8bd774a7689f4781bf31b89ef9f37a3d9ed37ddae1e",
}
REVIEW_IDS = {f"NWB-REV-{number:02d}" for number in range(1, 10)}
CLAIM_IDS = {f"NF-METHOD-CLAIM-R2-{number:02d}" for number in range(1, 6)}
NODE_IDS = {"PS-3", "REF-3"}
EXPECTED_MANIFEST_PATHS = {
    "experiments/src/ps_suite/ps3_natural_frame_methods_node_warrant_brittleness_review.py",
    "experiments/scripts/validate_ps3_natural_frame_methods_node_warrant_brittleness_review.py",
    "experiments/tests/test_ps3_natural_frame_methods_node_warrant_brittleness_review.py",
    *{f"{PACKAGE_RELATIVE}/{name}" for name in EXPECTED_REVIEW_HASHES},
    f"{PACKAGE_RELATIVE}/review.lock.json",
}
PROHIBITED_PATHS = {
    "decision-record.json",
    "node-source-warrants.jsonl",
    "claim-warrants.jsonl",
    "node-warrant-changes.jsonl",
    "brittleness-recalculation.json",
    "claim-graph-seed.jsonl",
    "base-array-seed.jsonl",
    "fault-closure.json",
    "publication-package.json",
}


def _object(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"expected JSON object: {path}")
    return value


def _jsonl(path: Path) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        value = json.loads(line)
        if not isinstance(value, dict):
            raise ValueError(f"expected JSON object line: {path}")
        records.append(value)
    return records


def _mapping(value: Any) -> Mapping[str, Any]:
    return value if isinstance(value, Mapping) else {}


def _sequence(value: Any) -> list[Any]:
    return list(value) if isinstance(value, list) else []


def _error(errors: list[str], condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def _timestamp(value: Any) -> datetime | None:
    if not isinstance(value, str):
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    return parsed if parsed.tzinfo is not None else None


def _decision_result(status: str, errors: list[str]) -> dict[str, Any]:
    return {
        "status": status,
        "errors": errors,
        "review_completed": status
        in {
            "ACCEPT_NODE_WARRANT_BRITTLENESS_REVIEW",
            "REVISE_NODE_WARRANT_BRITTLENESS_REVIEW",
            "REJECT_NODE_WARRANT_BRITTLENESS_REVIEW",
        },
        "eligible_for_separate_integration": status
        == "ACCEPT_NODE_WARRANT_BRITTLENESS_REVIEW",
        "claim_warrant_changed": False,
        "node_warrant_changed": False,
        "brittleness_recalculated": False,
        "claim_graph_seed_modified": False,
        "base_array_seed_modified": False,
        "fault_closed": False,
        "publication_authorized": False,
    }


def assess_node_warrant_brittleness_review_decision(
    record: Mapping[str, Any],
) -> dict[str, Any]:
    """Assess a review record without applying any proposed change."""

    if record.get("artifact") != "ps3-natural-frame-methods-node-warrant-brittleness-review-decision-v0.1":
        return _decision_result("INVALID_REVIEW_RECORD", ["identity_mismatch"])
    if record.get("parent_contract_sha256") != CONTRACT_SHA256:
        return _decision_result("INVALID_REVIEW_RECORD", ["parent_binding_mismatch"])
    authority = _mapping(record.get("authority_boundary"))
    if (
        set(authority)
        != {
            "edge_warrants_integrated_by_parent",
            "claim_warrant_changed",
            "node_warrant_changed",
            "brittleness_recalculated",
            "claim_graph_seed_modified",
            "base_array_seed_modified",
            "scientific_result_created",
            "fault_closed",
            "publication_authorized",
        }
        or authority.get("edge_warrants_integrated_by_parent") is not True
        or any(
            value is not False
            for key, value in authority.items()
            if key != "edge_warrants_integrated_by_parent"
        )
    ):
        return _decision_result("INVALID_REVIEW_RECORD", ["review_exceeds_authority"])
    items = [_mapping(item) for item in _sequence(record.get("review_items"))]
    if len(items) != 9 or {str(item.get("id")) for item in items} != REVIEW_IDS:
        return _decision_result("INVALID_REVIEW_RECORD", ["review_item_set_mismatch"])
    dispositions = [item.get("disposition") for item in items]
    if any(value not in {"PENDING", "ACCEPT_PROPOSED", "REVISE", "REJECT"} for value in dispositions):
        return _decision_result("INVALID_REVIEW_RECORD", ["invalid_item_disposition"])
    if record.get("record_status") == "DRAFT_REVIEW_RECORD":
        reviewer = _mapping(record.get("reviewer"))
        attestation = _mapping(record.get("attestation"))
        pristine = (
            record.get("overall_disposition") == "PENDING"
            and record.get("overall_rationale") is None
            and all(value == "PENDING" for value in dispositions)
            and all(item.get("notes") is None and not item.get("change_requests") for item in items)
            and reviewer.get("reviewer_id") is None
            and reviewer.get("reviewed_at") is None
            and attestation.get("reviewer_signature") is None
            and all(value is False for key, value in attestation.items() if key != "reviewer_signature")
        )
        return _decision_result(
            "PENDING_REVIEW" if pristine else "INVALID_REVIEW_RECORD",
            [] if pristine else ["draft_record_not_pristine"],
        )
    errors: list[str] = []
    if record.get("record_status") != "REVIEW_COMPLETE" or "PENDING" in dispositions:
        errors.append("completion_status_mismatch")
    if any(item.get("disposition") == "REVISE" and not item.get("change_requests") for item in items):
        errors.append("revision_without_change_request")
    if any(item.get("disposition") == "REJECT" and not item.get("notes") for item in items):
        errors.append("rejection_without_rationale")
    expected_overall = (
        "REJECT_NODE_WARRANT_BRITTLENESS_REVIEW"
        if "REJECT" in dispositions
        else "REVISE_NODE_WARRANT_BRITTLENESS_REVIEW"
        if "REVISE" in dispositions
        else "ACCEPT_NODE_WARRANT_BRITTLENESS_REVIEW"
    )
    if record.get("overall_disposition") != expected_overall or not record.get("overall_rationale"):
        errors.append("overall_disposition_or_rationale_mismatch")
    reviewer = _mapping(record.get("reviewer"))
    attestation = _mapping(record.get("attestation"))
    if (
        not reviewer.get("reviewer_id")
        or _timestamp(reviewer.get("reviewed_at")) is None
        or not attestation.get("reviewer_signature")
        or not all(value is True for key, value in attestation.items() if key != "reviewer_signature")
    ):
        errors.append("reviewer_or_attestation_incomplete")
    return _decision_result(
        "INVALID_REVIEW_RECORD" if errors else expected_overall,
        sorted(set(errors)),
    )


def _band(score: int) -> str:
    return "Critical" if score >= 75 else "High" if score >= 50 else "Medium" if score >= 25 else "Low"


def _manifest_path(relative: str, package_dir: Path, repo_root: Path) -> Path:
    path = Path(relative)
    try:
        child = path.relative_to(PACKAGE_RELATIVE)
    except ValueError:
        return repo_root / path
    return package_dir / child


def validate_node_warrant_brittleness_review_package(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate pending recommendations and prove that no proposal was applied."""

    errors: list[str] = []
    required = set(EXPECTED_REVIEW_HASHES) | {"review.lock.json", "manifest.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_package_file:{name}")
    if errors:
        return {"valid": False, "status": "INVALID_NODE_WARRANT_BRITTLENESS_REVIEW_PACKAGE", "errors": errors}

    edge_package = repo_root / EDGE_PACKAGE_RELATIVE
    array_dir = repo_root / ARRAY_RELATIVE
    addendum_dir = repo_root / ADDENDUM_RELATIVE
    edge_validation = validate_edge_warrant_integration(edge_package, repo_root)
    _error(
        errors,
        edge_validation.get("valid") is True
        and edge_validation.get("edge_warrant_count") == 8
        and edge_validation.get("claim_warrant_count") == 0
        and edge_validation.get("node_warrant_change_count") == 0,
        "parent_edge_warrant_integration_invalid",
    )
    contract = _object(package_dir / "review-contract.json")
    lock = _object(package_dir / "review.lock.json")
    state = _object(package_dir / "review-state.json")
    schema = _object(package_dir / "decision-record.schema.json")
    template = _object(package_dir / "decision-record.template.json")
    manifest = _object(package_dir / "manifest.json")
    warrant_reviews = _jsonl(package_dir / "node-warrant-review-register.jsonl")
    brittleness = _jsonl(package_dir / "brittleness-recalculation-proposals.jsonl")
    findings = _jsonl(package_dir / "fault-findings.jsonl")
    events = _jsonl(package_dir / "resolution-events.jsonl")

    for name, expected in EXPECTED_REVIEW_HASHES.items():
        _error(errors, sha256_file(package_dir / name) == expected, f"locked_review_file_hash_mismatch:{name}")
    _error(errors, sha256_file(package_dir / "review.lock.json") == LOCK_SHA256, "unexpected_review_lock_hash")
    _error(errors, _mapping(lock.get("review_files_sha256")) == EXPECTED_REVIEW_HASHES, "lock_review_hash_set_mismatch")
    contract_parents = {
        str(_mapping(item).get("path")): str(_mapping(item).get("sha256"))
        for item in _sequence(contract.get("parent_bindings"))
    }
    _error(errors, contract_parents == EXPECTED_PARENT_BINDINGS, "parent_binding_set_mismatch")
    _error(errors, _mapping(lock.get("parent_bindings")) == EXPECTED_LOCK_PARENT_BINDINGS, "lock_parent_binding_set_mismatch")
    for relative, expected in EXPECTED_PARENT_BINDINGS.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent_binding:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_binding_hash_mismatch:{relative}")

    try:
        Draft202012Validator.check_schema(schema)
    except Exception:
        errors.append("invalid_decision_schema")
    decision_errors = list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(template))
    _error(errors, not decision_errors, "decision_template_schema_invalid")
    _error(errors, assess_node_warrant_brittleness_review_decision(template).get("status") == "PENDING_REVIEW", "decision_template_not_pending")

    claim_summary = {
        str(item.get("claim_id")): item
        for item in _jsonl(edge_package / "claim-edge-warrant-summary.jsonl")
    }
    claim_reviews = [item for item in warrant_reviews if item.get("review_item_type") == "CLAIM_WARRANT"]
    node_reviews = [item for item in warrant_reviews if item.get("review_item_type") == "NODE_WARRANT"]
    _error(
        errors,
        len(claim_reviews) == 5
        and {str(item.get("claim_id")) for item in claim_reviews} == CLAIM_IDS
        and len(node_reviews) == 2
        and {str(item.get("node_id")) for item in node_reviews} == NODE_IDS
        and {str(item.get("review_item_id")) for item in warrant_reviews} == {f"NWB-REV-{number:02d}" for number in range(1, 8)},
        "warrant_review_identity_set_mismatch",
    )
    for item in claim_reviews:
        claim_id = str(item.get("claim_id"))
        parent = claim_summary.get(claim_id, {})
        _error(
            errors,
            item.get("edge_warrant_ids") == parent.get("edge_warrant_ids")
            and item.get("positive_edge_warrant_count") == parent.get("positive_support_edge_count")
            and item.get("boundary_edge_warrant_count") == parent.get("non_positive_boundary_count")
            and item.get("deferred_ineligible_count") == parent.get("deferred_ineligible_count")
            and item.get("remaining_gap") == parent.get("remaining_gap")
            and str(item.get("proposed_outcome")).startswith("WITHHOLD_FULL_CLAIM_WARRANT")
            and item.get("recommended_human_disposition") == "ACCEPT_PROPOSED"
            and item.get("review_status") == "PENDING"
            and item.get("claim_warrant_changed") is False
            and item.get("node_warrant_changed") is False
            and item.get("brittleness_recalculated") is False,
            f"claim_warrant_review_binding_mismatch:{claim_id}",
        )
    for item in node_reviews:
        node_id = str(item.get("node_id"))
        _error(
            errors,
            set(_sequence(item.get("claim_ids"))) == CLAIM_IDS
            and item.get("edge_warrant_count") == 8
            and item.get("full_claim_warrant_count") == 0
            and item.get("natural_frame_empirical_result_count") == 0
            and str(item.get("proposed_outcome")).startswith("WITHHOLD_")
            and item.get("recommended_human_disposition") == "ACCEPT_PROPOSED"
            and item.get("review_status") == "PENDING"
            and item.get("claim_warrant_changed") is False
            and item.get("node_warrant_changed") is False
            and item.get("brittleness_recalculated") is False,
            f"node_warrant_review_boundary_mismatch:{node_id}",
        )

    raw_nodes = {
        str(item.get("node_id")): item
        for item in _jsonl(array_dir / "node-brittleness.jsonl")
        if item.get("node_id") in NODE_IDS
    }
    proposals = {str(item.get("node_id")): item for item in brittleness}
    _error(
        errors,
        len(brittleness) == 2
        and set(proposals) == NODE_IDS
        and {str(item.get("review_item_id")) for item in brittleness} == {"NWB-REV-08", "NWB-REV-09"},
        "brittleness_review_identity_set_mismatch",
    )
    expected_scores = {"PS-3": (62, "High", 25, "Medium", -37), "REF-3": (65, "High", 25, "Medium", -40)}
    component_keys = {
        "internal_grounding_gap",
        "citation_resolution_gap",
        "direct_external_gap",
        "method_gap",
        "rival_gap",
        "role_diversity_gap",
        "candidate_volume_gap",
        "inherited_provenance_gap",
    }
    for node_id, proposal in proposals.items():
        raw = raw_nodes.get(node_id, {})
        raw_score, raw_band, proposed_score, proposed_band, score_change = expected_scores[node_id]
        raw_components = _mapping(proposal.get("raw_components"))
        proposed_components = _mapping(proposal.get("proposed_components"))
        _error(
            errors,
            set(raw_components) == component_keys
            and set(proposed_components) == component_keys
            and sum(raw_components.values()) == raw_score
            and sum(proposed_components.values()) == proposed_score
            and raw.get("brittleness_score") == proposal.get("raw_score") == raw_score
            and raw.get("brittleness_band") == proposal.get("raw_band") == raw_band
            and proposal.get("proposed_score") == proposed_score
            and proposal.get("proposed_band") == proposed_band == _band(proposed_score)
            and proposal.get("score_change") == score_change == proposed_score - raw_score
            and proposal.get("recommended_human_disposition") == "ACCEPT_PROPOSED"
            and proposal.get("review_status") == "PENDING"
            and proposal.get("score_modified") is False
            and proposal.get("warrant_status_modified") is False,
            f"brittleness_score_or_boundary_mismatch:{node_id}",
        )
        inputs = _mapping(proposal.get("new_evidence_inputs"))
        _error(
            errors,
            inputs == {
                "appraised_source_count": 6,
                "warranted_edge_count": 8,
                "bounded_method_warrant_count": 5,
                "boundary_relation_warrant_count": 3,
            },
            f"brittleness_evidence_input_mismatch:{node_id}",
        )
    ref_anchor = _mapping(proposals.get("REF-3", {}).get("internal_anchor_proposal"))
    anchor_text = (addendum_dir / "natural-frame-empirical-qualification.md").read_text(encoding="utf-8").splitlines()[72:88]
    _error(
        errors,
        ref_anchor.get("line_start") == 73
        and ref_anchor.get("line_end") == 88
        and ref_anchor.get("proposed_strength") == "Exact phrase candidate"
        and any("Independent realized empirical reference" in line for line in anchor_text)
        and any("R2RealizedEmpirical" in line for line in anchor_text)
        and any("abstention" in line for line in anchor_text)
        and proposals.get("REF-3", {}).get("contingent_score_if_anchor_rejected") == 50
        and proposals.get("REF-3", {}).get("contingent_band_if_anchor_rejected") == "High",
        "ref3_anchor_or_contingency_mismatch",
    )

    expected_counts = {
        "claim_review_count": 5,
        "node_review_count": 2,
        "brittleness_review_count": 2,
        "total_review_item_count": 9,
        "pending_review_item_count": 9,
        "recommended_accept_proposed_count": 9,
        "proposed_claim_warrant_grant_count": 0,
        "proposed_node_warrant_grant_count": 0,
        "proposed_brittleness_change_count": 2,
    }
    _error(errors, _mapping(contract.get("review_counts")) == expected_counts, "contract_review_count_mismatch")
    for key, value in expected_counts.items():
        _error(errors, state.get(key) == value and lock.get(key) == value, f"state_or_lock_count_mismatch:{key}")
    authority = _mapping(contract.get("authority_boundary"))
    _error(
        errors,
        authority.get("edge_warrants_integrated_by_parent") is True
        and all(value is False for key, value in authority.items() if key != "edge_warrants_integrated_by_parent"),
        "contract_authority_boundary_mismatch",
    )
    _error(
        errors,
        contract.get("status") == state.get("status") == lock.get("status") == REVIEW_STATUS
        and state.get("claim_warrant_change_count") == lock.get("claim_warrant_change_count") == 0
        and state.get("node_warrant_change_count") == lock.get("node_warrant_change_count") == 0
        and state.get("brittleness_recalculated") is lock.get("brittleness_recalculated") is False
        and state.get("fault_status") == lock.get("fault_status") == contract.get("fault_status") == "OPEN_BLOCKING"
        and state.get("fault_closed") is lock.get("fault_closed") is False
        and state.get("publication_authorized") is lock.get("publication_authorized") is False
        and state.get("next_gate") == lock.get("next_gate") == contract.get("next_gate") == "HUMAN_NODE_WARRANT_AND_BRITTLENESS_REVIEW_DECISION",
        "review_state_boundary_mismatch",
    )
    _error(
        errors,
        len(findings) == 1
        and findings[0].get("status") == "OPEN_BLOCKING"
        and findings[0].get("closed") is False
        and findings[0].get("claim_warrant_effect") == "NONE"
        and findings[0].get("node_warrant_effect") == "NONE"
        and findings[0].get("brittleness_effect") == "TWO_UNAPPLIED_RECALCULATION_PROPOSALS",
        "fault_state_mismatch",
    )
    _error(
        errors,
        len(events) == 1
        and events[0].get("human_review_completed") is False
        and events[0].get("claim_warrant_changed") is False
        and events[0].get("node_warrant_changed") is False
        and events[0].get("brittleness_recalculated") is False
        and events[0].get("fault_status_after") == "OPEN_BLOCKING",
        "resolution_event_mismatch",
    )

    manifest_files = {
        str(_mapping(item).get("path")): str(_mapping(item).get("sha256"))
        for item in _sequence(manifest.get("files"))
    }
    _error(errors, set(manifest_files) == EXPECTED_MANIFEST_PATHS, "manifest_file_set_mismatch")
    for relative, expected in manifest_files.items():
        path = _manifest_path(relative, package_dir, repo_root)
        _error(errors, path.is_file(), f"missing_manifest_file:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"manifest_file_hash_mismatch:{relative}")
    for name in PROHIBITED_PATHS:
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")

    return {
        "valid": not errors,
        "status": REVIEW_STATUS if not errors else "INVALID_NODE_WARRANT_BRITTLENESS_REVIEW_PACKAGE",
        "errors": sorted(set(errors)),
        "claim_review_count": len(claim_reviews),
        "node_review_count": len(node_reviews),
        "brittleness_review_count": len(brittleness),
        "pending_review_item_count": 9,
        "proposed_claim_warrant_grant_count": 0,
        "proposed_node_warrant_grant_count": 0,
        "proposed_brittleness_change_count": 2,
        "claim_warrant_change_count": 0,
        "node_warrant_change_count": 0,
        "brittleness_recalculated": False,
        "fault_status": "OPEN_BLOCKING",
        "next_gate": "HUMAN_NODE_WARRANT_AND_BRITTLENESS_REVIEW_DECISION",
    }

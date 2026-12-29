"""Validate the pending COMPOBS-1 edge-warrant review package."""

from __future__ import annotations

from datetime import datetime
import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

from ps_suite.computational_observability_typed_edge_integration import (
    PACKAGE_RELATIVE as INTEGRATION_PACKAGE_RELATIVE,
    validate_computational_observability_typed_edge_integration,
)


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-warrant-review-v0.1"
)
STATUS = "READY_FOR_HUMAN_COMPOBS_EDGE_WARRANT_REVIEW_NOT_REVIEWED"
NEXT_GATE = "HUMAN_COMPOBS_1_TYPED_SOURCE_EDGE_WARRANT_REVIEW_DECISION"
CONTRACT_SHA256 = "7819cfee4d9dbd4b81a89f63f07e67db3ed603e457b38a6f73fc678040771248"
REVIEW_LOCK_SHA256 = "12aea9468e4e7aacf76f5d646385948c86391d064aeb5722c87cac816adfe7ed"
EXPECTED_PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-integration-v0.1/manifest.json":
        "4ac4d16ece8863edbdc7cd40c370622cee96fdcc62476279393eecec14a5f408",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-integration-v0.1/integration.lock.json":
        "be42119e19c562e55995dd70c337142d605949c15785169eaaeb1e8f9a2115ef",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-integration-v0.1/typed-source-edges.jsonl":
        "ce08e3a564a3584c7db2c9fda07660b3a7ef40159418bd95efbbe027d2db62dc",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-integration-v0.1/deferred-no-edge-readback.jsonl":
        "290a929719e72752f774153f8dfa5fee79b49c2a10447efbe9ff70320dee0c1c",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-integration-v0.1/boundary-edge-summary.jsonl":
        "0930c5c9db408ec7175bb1c6b8d6f980515dc39d57ca8aacbb7d2d314c876c00",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-integration-v0.1/typed-source-edge.schema.json":
        "7fae51bcc10de98ea646a312dd50ba67409481fd083e3972dc86dab62304b15a",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-integration-v0.1/integration-state.json":
        "e6b5d2907751d672db0cdd74aa7865a1174360a9203e90d849412ff8b8066c79",
}
EXPECTED_CONTENT_HASHES = {
    "README.md": "b806d1882cfeed3dc2788948a3a271ba0d4d68a435e10218c371efe49ceb66b1",
    "warrant-review-contract.json": "7819cfee4d9dbd4b81a89f63f07e67db3ed603e457b38a6f73fc678040771248",
    "warrant-review-register.jsonl": "9920ee2094353b8b82886cd0b6d9681a348dd3560460fe2ecc1d3463b6e0d8d3",
    "deferred-warrant-gaps.jsonl": "bb6c685336e2be92801a850a4195e61cfff259bb4b1b7880835f786e9af197a2",
    "decision-record.schema.json": "032522a77269df5fab1bfddd6533a7c9ff3ad87890b90c87e3da379e4570bb00",
    "decision-record.template.json": "635b4af22ed809e39ff6198382ca0c312d10da19a40050ebc16ef709730f69e6",
    "review-brief.md": "94bb2ff79d63cfaa15f4a948f8fad695539dce5288b3528bf4dcc82419ddc98f",
    "review-checklist.md": "43ab451f7902953720cb24dada71b6f317a9cf00fc9ef456d30d00b901b1ea79",
    "review-state.json": "e4c67e6f37d9636f974d28fa9f6d7d86b95059325f6b6bb019fd3ddbec21be09",
    "resolution-events.jsonl": "972758f8e6f07fdeda37ef60b603b35f981e724d66c0594da0c992b8166eaeea",
}
EXPECTED_COUNTS = {
    "warrant_review_items": 13,
    "pending_warrant_review_items": 13,
    "recommended_accept_proposed": 13,
    "proposed_bounded_formal_warrants": 4,
    "proposed_bounded_method_warrants": 2,
    "proposed_bounded_engineering_warrants": 1,
    "proposed_boundary_relation_warrants": 6,
    "proposed_positive_support_relations": 7,
    "proposed_non_positive_boundary_relations": 6,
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
    "human_edge_warrant_review_completed": False,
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
EXPECTED_DECISION_AUTHORITY = {
    key: value
    for key, value in EXPECTED_AUTHORITY.items()
    if key != "human_edge_warrant_review_completed"
}
WARRANT_CLASS_BY_RELATION = {
    "BOUNDED_FORMAL_PRECEDENT": "BOUNDED_FORMAL_WARRANT",
    "BOUNDED_METHOD_SUPPORT": "BOUNDED_METHOD_WARRANT",
    "BOUNDED_ENGINEERING_PRECEDENT": "BOUNDED_ENGINEERING_WARRANT",
    "BOUNDARY_OR_LIMITATION": "BOUNDARY_RELATION_WARRANT",
    "RIVAL_OR_NULL_BOUNDARY": "BOUNDARY_RELATION_WARRANT",
    "BACKGROUND_CONTEXT_BOUNDARY": "BOUNDARY_RELATION_WARRANT",
}
POSITIVE_WARRANT_CLASSES = {
    "BOUNDED_FORMAL_WARRANT",
    "BOUNDED_METHOD_WARRANT",
    "BOUNDED_ENGINEERING_WARRANT",
}
REVIEW_IDS = {f"COMPOBS-EWARRANT-REV-{index:02d}" for index in range(1, 14)}
EDGE_IDS = {f"COMPOBS-TYPED-EDGE-{index:04d}" for index in range(1, 14)}
DEFERRED_IDS = {f"COMPOBS-NOEDGE-{index:04d}" for index in range(1, 13)}
PROHIBITED_PATHS = {
    "decision-record.json",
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
        "review_completed": status in {
            "ACCEPT_COMPOBS_EDGE_WARRANT_REVIEW",
            "REVISE_COMPOBS_EDGE_WARRANT_REVIEW",
            "REJECT_COMPOBS_EDGE_WARRANT_REVIEW",
        },
        "eligible_for_separate_warrant_integration": status == "ACCEPT_COMPOBS_EDGE_WARRANT_REVIEW",
        "external_source_warrant_granted": False,
        "edge_warrant_granted": False,
        "full_node_claim_supported": False,
        "node_warrant_changed": False,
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


def assess_computational_observability_edge_warrant_review_decision(
    record: Mapping[str, Any],
) -> dict[str, Any]:
    """Assess review completeness without treating acceptance as a warrant."""

    if record.get("artifact") != "computational-observability-edge-warrant-review-decision-v0.1":
        return _decision_result("INVALID_REVIEW_RECORD", ["identity_mismatch"])
    if record.get("parent_contract_sha256") != CONTRACT_SHA256:
        return _decision_result("INVALID_REVIEW_RECORD", ["parent_binding_mismatch"])
    if _mapping(record.get("authority_boundary")) != EXPECTED_DECISION_AUTHORITY:
        return _decision_result("INVALID_REVIEW_RECORD", ["review_exceeds_authority"])

    items = [_mapping(item) for item in _sequence(record.get("review_items"))]
    if (
        len(items) != 13
        or {str(item.get("id")) for item in items} != REVIEW_IDS
        or {str(item.get("edge_id")) for item in items} != EDGE_IDS
    ):
        return _decision_result("INVALID_REVIEW_RECORD", ["review_item_set_mismatch"])
    dispositions = [item.get("disposition") for item in items]
    if any(value not in {"PENDING", "ACCEPT_PROPOSED", "REVISE", "REJECT"} for value in dispositions):
        return _decision_result("INVALID_REVIEW_RECORD", ["invalid_item_disposition"])

    reviewer = _mapping(record.get("reviewer"))
    attestation = _mapping(record.get("attestation"))
    if record.get("record_status") == "DRAFT_REVIEW_RECORD":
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
        return _decision_result("PENDING_REVIEW" if pristine else "INVALID_REVIEW_RECORD", [] if pristine else ["draft_record_not_pristine"])

    errors: list[str] = []
    if record.get("record_status") != "REVIEW_COMPLETE" or "PENDING" in dispositions:
        errors.append("completion_status_mismatch")
    if any(item.get("disposition") == "REVISE" and not item.get("change_requests") for item in items):
        errors.append("revision_without_change_request")
    if any(item.get("disposition") == "REJECT" and not item.get("notes") for item in items):
        errors.append("rejection_without_rationale")
    expected_overall = (
        "REJECT_COMPOBS_EDGE_WARRANT_REVIEW"
        if "REJECT" in dispositions
        else "REVISE_COMPOBS_EDGE_WARRANT_REVIEW"
        if "REVISE" in dispositions
        else "ACCEPT_COMPOBS_EDGE_WARRANT_REVIEW"
    )
    if record.get("overall_disposition") != expected_overall or not record.get("overall_rationale"):
        errors.append("overall_disposition_or_rationale_mismatch")
    if (
        not reviewer.get("reviewer_id")
        or _timestamp(reviewer.get("reviewed_at")) is None
        or not attestation.get("reviewer_signature")
        or not all(value is True for key, value in attestation.items() if key != "reviewer_signature")
    ):
        errors.append("reviewer_or_attestation_incomplete")
    return _decision_result("INVALID_REVIEW_RECORD" if errors else expected_overall, sorted(set(errors)))


def validate_computational_observability_edge_warrant_review(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate the frozen review package and fail closed on warrant grants."""

    errors: list[str] = []
    required = set(EXPECTED_CONTENT_HASHES) | {"manifest.json", "review.lock.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    if errors:
        return {"valid": False, "status": "INVALID_COMPOBS_EDGE_WARRANT_REVIEW", "errors": errors}

    contract = _object(package_dir / "warrant-review-contract.json")
    lock = _object(package_dir / "review.lock.json")
    manifest = _object(package_dir / "manifest.json")
    state = _object(package_dir / "review-state.json")
    schema = _object(package_dir / "decision-record.schema.json")
    template = _object(package_dir / "decision-record.template.json")
    register = _jsonl(package_dir / "warrant-review-register.jsonl")
    deferred = _jsonl(package_dir / "deferred-warrant-gaps.jsonl")
    events = _jsonl(package_dir / "resolution-events.jsonl")

    _error(errors, sha256_file(package_dir / "warrant-review-contract.json") == CONTRACT_SHA256, "unexpected_contract_hash")
    _error(errors, sha256_file(package_dir / "review.lock.json") == REVIEW_LOCK_SHA256, "unexpected_review_lock_hash")
    _error(errors, lock.get("locked") is True, "review_not_locked")
    _error(errors, all(obj.get("status") == STATUS for obj in (contract, lock, manifest, state)), "review_status_mismatch")
    _error(errors, all(obj.get("next_gate") == NEXT_GATE for obj in (contract, lock, manifest, state)), "next_gate_mismatch")
    _error(errors, lock.get("manifest_sha256") == sha256_file(package_dir / "manifest.json"), "manifest_hash_mismatch")
    _error(errors, lock.get("contract_sha256") == CONTRACT_SHA256, "lock_contract_hash_mismatch")
    _error(errors, dict(_mapping(lock.get("review_files_sha256"))) == EXPECTED_CONTENT_HASHES, "lock_file_roster_mismatch")
    _error(errors, dict(_mapping(manifest.get("files"))) == EXPECTED_CONTENT_HASHES, "manifest_file_roster_mismatch")
    for name, expected in EXPECTED_CONTENT_HASHES.items():
        _error(errors, sha256_file(package_dir / name) == expected, f"locked_review_hash_mismatch:{name}")

    for name, obj in (("contract", contract), ("lock", lock), ("manifest", manifest)):
        _error(errors, dict(_mapping(obj.get("parent_hashes"))) == EXPECTED_PARENT_HASHES, f"parent_roster_mismatch:{name}")
    for relative, expected in EXPECTED_PARENT_HASHES.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_hash_mismatch:{relative}")
    integration = validate_computational_observability_typed_edge_integration(
        repo_root / INTEGRATION_PACKAGE_RELATIVE,
        repo_root,
    )
    _error(errors, integration.get("valid") is True and integration.get("typed_edge_count") == 13 and integration.get("edge_warrant_count") == 0, "integration_parent_invalid")

    try:
        Draft202012Validator.check_schema(schema)
    except Exception:
        errors.append("invalid_decision_schema")
    decision_errors = list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(template))
    _error(errors, not decision_errors, "decision_template_schema_invalid")
    _error(errors, assess_computational_observability_edge_warrant_review_decision(template).get("status") == "PENDING_REVIEW", "decision_template_not_pristine_pending")

    parent_edges = {str(item.get("edge_id")): item for item in _jsonl(repo_root / INTEGRATION_PACKAGE_RELATIVE / "typed-source-edges.jsonl")}
    review_ids = {str(item.get("warrant_review_id")) for item in register}
    edge_ids = {str(item.get("edge_id")) for item in register}
    _error(errors, len(register) == 13 and review_ids == REVIEW_IDS and edge_ids == EDGE_IDS, "review_identity_roster_mismatch")
    parent_fields = {
        "proposal_id": "proposal_id",
        "claim_fragment_id": "claim_fragment_id",
        "node_id": "node_id",
        "boundary_id": "boundary_id",
        "exact_internal_claim": "claim_fragment_text",
        "internal_anchor_ids": "internal_anchor_ids",
        "external_source_id": "external_source_id",
        "source_excerpt_id": "source_excerpt_id",
        "source_locator": "source_locator",
        "relation_type": "relation_type",
        "polarity": "polarity",
        "scope_statement": "scope_statement",
        "limitation": "limitation",
        "prohibited_inferences": "prohibited_inferences",
        "rejection_conditions": "rejection_conditions",
    }
    for item in register:
        review_id = str(item.get("warrant_review_id"))
        edge = _mapping(parent_edges.get(str(item.get("edge_id"))))
        _error(errors, bool(edge), f"missing_edge_binding:{review_id}")
        for review_field, edge_field in parent_fields.items():
            _error(errors, item.get(review_field) == edge.get(edge_field), f"edge_field_mismatch:{review_id}:{review_field}")
        citation = _mapping(edge.get("source_identity")).get("citation")
        _error(errors, item.get("source_citation") == citation, f"source_citation_mismatch:{review_id}")
        expected_class = WARRANT_CLASS_BY_RELATION.get(str(item.get("relation_type")))
        expected_positive = expected_class in POSITIVE_WARRANT_CLASSES
        _error(errors, item.get("proposed_warrant_class") == expected_class, f"warrant_class_mismatch:{review_id}")
        _error(errors, item.get("positive_support_counting") is expected_positive, f"positive_counting_mismatch:{review_id}")
        _error(errors, item.get("exact_internal_claim") in str(item.get("warrant_scope")), f"warrant_scope_not_fragment_bound:{review_id}")
        _error(
            errors,
            item.get("recommended_human_disposition") == "ACCEPT_PROPOSED"
            and item.get("review_status") == "PENDING"
            and item.get("external_source_warrant_granted") is False
            and item.get("edge_warrant_granted") is False
            and item.get("full_node_claim_supported") is False
            and item.get("node_warrant_changed") is False
            and item.get("brittleness_recalculated") is False,
            f"review_item_authority_mismatch:{review_id}",
        )

    parent_deferred = {str(item.get("deferred_id")): item for item in _jsonl(repo_root / INTEGRATION_PACKAGE_RELATIVE / "deferred-no-edge-readback.jsonl")}
    _error(errors, len(deferred) == 12 and {str(item.get("deferred_id")) for item in deferred} == DEFERRED_IDS, "deferred_roster_mismatch")
    for item in deferred:
        deferred_id = str(item.get("deferred_id"))
        parent = parent_deferred.get(deferred_id, {})
        for key, value in parent.items():
            _error(errors, item.get(key) == value, f"deferred_parent_mismatch:{deferred_id}:{key}")
        _error(
            errors,
            item.get("warrant_review_eligible") is False
            and item.get("external_source_warrant_granted") is False
            and item.get("edge_warrant_granted") is False
            and item.get("node_warrant_changed") is False,
            f"deferred_warrant_promotion:{deferred_id}",
        )

    warrant_classes = _mapping(contract.get("warrant_classes"))
    _error(errors, set(warrant_classes) == POSITIVE_WARRANT_CLASSES | {"BOUNDARY_RELATION_WARRANT"}, "warrant_class_roster_mismatch")
    for name in POSITIVE_WARRANT_CLASSES:
        _error(errors, _mapping(warrant_classes.get(name)).get("positive_support") is True, f"positive_warrant_class_mismatch:{name}")
    _error(errors, _mapping(warrant_classes.get("BOUNDARY_RELATION_WARRANT")).get("positive_support") is False, "boundary_warrant_positive")
    for name, definition in warrant_classes.items():
        definition = _mapping(definition)
        _error(errors, definition.get("may_warrant_full_node_claim") is False, f"class_full_node_promotion:{name}")
        _error(errors, definition.get("may_change_node_warrant") is False, f"class_node_warrant_promotion:{name}")
        _error(errors, definition.get("may_trigger_brittleness_recalculation_in_this_review") is False, f"class_brittleness_promotion:{name}")

    for name, obj in (("contract", contract), ("lock", lock), ("manifest", manifest), ("state", state)):
        counts = _mapping(obj.get("current_state")) if name == "contract" else _mapping(obj.get("counts"))
        if name == "contract":
            counts = {key: value for key, value in counts.items() if key != "overall_disposition"}
        _error(errors, dict(counts) == EXPECTED_COUNTS, f"counts_mismatch:{name}")
        _error(errors, dict(_mapping(obj.get("authority"))) == EXPECTED_AUTHORITY, f"authority_mismatch:{name}")
    _error(errors, state.get("overall_disposition") == "PENDING", "review_state_promoted")
    _error(errors, set(lock.get("warrant_review_ids", [])) == REVIEW_IDS, "lock_review_roster_mismatch")
    _error(errors, set(lock.get("edge_ids", [])) == EDGE_IDS, "lock_edge_roster_mismatch")
    _error(errors, set(lock.get("deferred_ineligible_ids", [])) == DEFERRED_IDS, "lock_deferred_roster_mismatch")

    checklist = (package_dir / "review-checklist.md").read_text(encoding="utf-8")
    _error(errors, checklist.count("- [ ] `COMPOBS-EWARRANT-REV-") == 13, "checklist_item_count_mismatch")
    _error(errors, checklist.count("- [ ]") == 18, "checklist_total_count_mismatch")
    _error(
        errors,
        len(events) == 1
        and events[0].get("warrant_review_item_count") == 13
        and events[0].get("pending_warrant_review_item_count") == 13
        and events[0].get("edge_warrant_granted") is False
        and events[0].get("node_warrant_changed") is False
        and events[0].get("brittleness_recalculated") is False
        and events[0].get("fault_status_changed") is False
        and events[0].get("claim_graph_modified") is False,
        "resolution_event_mismatch",
    )
    for name in sorted(PROHIBITED_PATHS):
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")

    return {
        "valid": not errors,
        "status": STATUS if not errors else "INVALID_COMPOBS_EDGE_WARRANT_REVIEW",
        "errors": sorted(set(errors)),
        "next_gate": NEXT_GATE,
        "warrant_review_item_count": len(register),
        "pending_warrant_review_item_count": sum(item.get("review_status") == "PENDING" for item in register),
        "proposed_bounded_formal_warrant_count": sum(item.get("proposed_warrant_class") == "BOUNDED_FORMAL_WARRANT" for item in register),
        "proposed_bounded_method_warrant_count": sum(item.get("proposed_warrant_class") == "BOUNDED_METHOD_WARRANT" for item in register),
        "proposed_bounded_engineering_warrant_count": sum(item.get("proposed_warrant_class") == "BOUNDED_ENGINEERING_WARRANT" for item in register),
        "proposed_boundary_relation_warrant_count": sum(item.get("proposed_warrant_class") == "BOUNDARY_RELATION_WARRANT" for item in register),
        "deferred_ineligible_count": len(deferred),
        "edge_warrant_count": 0,
        "node_warrant_change_count": 0,
        "claim_graph_modified": False,
        "brittleness_recalculated": False,
        "fault_status_change_count": 0,
    }

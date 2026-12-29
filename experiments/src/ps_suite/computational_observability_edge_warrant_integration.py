"""Validate the accepted COMPOBS-1 relation-warrant integration artifact."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

from ps_suite.computational_observability_edge_warrant_review_decision import (
    validate_computational_observability_edge_warrant_review_decision,
)
from ps_suite.computational_observability_typed_edge_integration import (
    validate_computational_observability_typed_edge_integration,
)


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-warrant-integration-v0.1"
)
TYPED_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-integration-v0.1"
)
REVIEW_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-warrant-review-v0.1"
)
DECISION_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-warrant-review-decision-v0.1"
)
STATUS = "COMPOBS_EDGE_WARRANTS_INTEGRATED_NODE_AND_BRITTLENESS_UNCHANGED"
NEXT_GATE = "BUILD_COMPOBS_1_NODE_WARRANT_BRITTLENESS_REVIEW_PACKAGE"
CREATED_AT = "2026-08-27T05:33:26-05:00"
INTEGRATION_LOCK_SHA256 = "7d0ed5005a91a5deae57d1cc39643dd42081c00e049516603dd0e89a785527f3"
EXPECTED_PARENT_HASHES = {
    f"{TYPED_PACKAGE_RELATIVE}/manifest.json": "4ac4d16ece8863edbdc7cd40c370622cee96fdcc62476279393eecec14a5f408",
    f"{TYPED_PACKAGE_RELATIVE}/integration.lock.json": "be42119e19c562e55995dd70c337142d605949c15785169eaaeb1e8f9a2115ef",
    f"{TYPED_PACKAGE_RELATIVE}/typed-source-edges.jsonl": "ce08e3a564a3584c7db2c9fda07660b3a7ef40159418bd95efbbe027d2db62dc",
    f"{TYPED_PACKAGE_RELATIVE}/deferred-no-edge-readback.jsonl": "290a929719e72752f774153f8dfa5fee79b49c2a10447efbe9ff70320dee0c1c",
    f"{TYPED_PACKAGE_RELATIVE}/boundary-edge-summary.jsonl": "0930c5c9db408ec7175bb1c6b8d6f980515dc39d57ca8aacbb7d2d314c876c00",
    f"{REVIEW_PACKAGE_RELATIVE}/manifest.json": "ddeda009b80dd99f57ef1d80ee69d4aae500929fd94fe62e8e7d6d4806827310",
    f"{REVIEW_PACKAGE_RELATIVE}/review.lock.json": "12aea9468e4e7aacf76f5d646385948c86391d064aeb5722c87cac816adfe7ed",
    f"{REVIEW_PACKAGE_RELATIVE}/warrant-review-register.jsonl": "9920ee2094353b8b82886cd0b6d9681a348dd3560460fe2ecc1d3463b6e0d8d3",
    f"{REVIEW_PACKAGE_RELATIVE}/deferred-warrant-gaps.jsonl": "bb6c685336e2be92801a850a4195e61cfff259bb4b1b7880835f786e9af197a2",
    f"{DECISION_PACKAGE_RELATIVE}/manifest.json": "b58408fde0fa0fa6daa88c18304c1ad9d3118755d06953e2bb69b24bd924a929",
    f"{DECISION_PACKAGE_RELATIVE}/decision.lock.json": "5f3e883236357e833d93e84cc96e55edf532192d7d5989e8593b8e5ef06206e7",
    f"{DECISION_PACKAGE_RELATIVE}/decision-record.json": "f86aa6fea3a2ff23024afab72cb4a5304811b412d51e03f707242f72223f901a",
}
EXPECTED_CONTENT_HASHES = {
    "README.md": "57dbc4ac707915a6b2dea3b33432ed65da11af63a61ee0a2316e99f215b68599",
    "integration-contract.json": "5884e8ad7cdd41e30aee597be857b2755c99e21903b2181c517b18f73cfa656a",
    "edge-warrant.schema.json": "37f7b2abd57bd4e8b894e2a552953eb64e2d9494d94efaeec094124cbfdc53bd",
    "edge-warrants.jsonl": "3c8ead9e2e6cf7ecc8e7f6f2c34075e372b372a846e8a7fac66f25918bcee114",
    "deferred-no-edge-readback.jsonl": "9e5e67468a236cc917cd66415165afc7f6aaed23da0775889694bf0bf58320d1",
    "boundary-edge-warrant-summary.jsonl": "50bd69dc52383d939a614e792c5fb70a6c86dd969cfa5c04f112e95465afda44",
    "integration-state.json": "8640fbae757d6366c35913e8391fb717ee223861ea5bd4183f9f537d2aea9803",
    "resolution-events.jsonl": "d648e0b01096a781e9c164d0c12e07c8b507e2450493e9e5d0b021e2906f978a",
}
EXPECTED_COUNTS = {
    "selected_nodes": 1,
    "claim_fragments": 13,
    "distinct_active_external_sources": 13,
    "edge_warrants": 13,
    "bounded_formal_warrants": 4,
    "bounded_method_warrants": 2,
    "bounded_engineering_warrants": 1,
    "boundary_relation_warrants": 6,
    "positive_support_edge_warrants": 7,
    "non_positive_boundary_warrants": 6,
    "deferred_ineligible_sources": 12,
    "external_source_warrants": 0,
    "full_node_claim_warrants": 0,
    "node_warrant_changes": 0,
    "graph_mutations": 0,
    "score_changes": 0,
    "brittleness_recalculations": 0,
    "fault_status_changes": 0,
    "fault_closures": 0,
}
EXPECTED_AUTHORITY = {
    "typed_relations_integrated_by_parent": True,
    "human_edge_warrant_review_completed_by_parent": True,
    "edge_warrants_integrated": True,
    "external_source_warrants_granted": False,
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
EXPECTED_EDGE_AUTHORITY_BASE = {
    "typed_edge_already_present": True,
    "edge_warrant_granted": True,
    "external_source_warrant_granted": False,
    "full_node_claim_supported": False,
    "node_warrant_changed": False,
    "claim_graph_modified": False,
    "score_changed": False,
    "brittleness_recalculated": False,
    "fault_status_changed": False,
    "fault_closed": False,
    "monograph_edited": False,
    "scientific_result_created": False,
    "publication_authorized": False,
}
CLASS_BY_RELATION = {
    "BOUNDED_FORMAL_PRECEDENT": "BOUNDED_FORMAL_WARRANT",
    "BOUNDED_METHOD_SUPPORT": "BOUNDED_METHOD_WARRANT",
    "BOUNDED_ENGINEERING_PRECEDENT": "BOUNDED_ENGINEERING_WARRANT",
    "BOUNDARY_OR_LIMITATION": "BOUNDARY_RELATION_WARRANT",
    "RIVAL_OR_NULL_BOUNDARY": "BOUNDARY_RELATION_WARRANT",
    "BACKGROUND_CONTEXT_BOUNDARY": "BOUNDARY_RELATION_WARRANT",
}
POSITIVE_RELATIONS = {
    "BOUNDED_FORMAL_PRECEDENT",
    "BOUNDED_METHOD_SUPPORT",
    "BOUNDED_ENGINEERING_PRECEDENT",
}
WARRANT_IDS = {f"COMPOBS-EDGE-WARRANT-{index:04d}" for index in range(1, 14)}
EDGE_IDS = {f"COMPOBS-TYPED-EDGE-{index:04d}" for index in range(1, 14)}
REVIEW_IDS = {f"COMPOBS-EWARRANT-REV-{index:02d}" for index in range(1, 14)}
DEFERRED_IDS = {f"COMPOBS-NOEDGE-{index:04d}" for index in range(1, 13)}
BOUNDARY_IDS = {f"CB-COMPOBS-{index:03d}" for index in range(1, 10)}
PROHIBITED_PATHS = {
    "external-source-warrants.jsonl",
    "node-warrants.jsonl",
    "node-warrant-changes.jsonl",
    "claim-graph-mutation.json",
    "score-changes.jsonl",
    "brittleness-recalculation.json",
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


def _edge_authority(positive: bool) -> dict[str, bool]:
    return {**EXPECTED_EDGE_AUTHORITY_BASE, "positive_support_allowed": positive}


def validate_computational_observability_edge_warrant_integration(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate exact relation warrants while proving later gates remain closed."""

    errors: list[str] = []
    required = set(EXPECTED_CONTENT_HASHES) | {"manifest.json", "integration.lock.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    if errors:
        return {
            "valid": False,
            "status": "INVALID_COMPOBS_EDGE_WARRANT_INTEGRATION",
            "errors": errors,
        }

    lock = _object(package_dir / "integration.lock.json")
    manifest = _object(package_dir / "manifest.json")
    contract = _object(package_dir / "integration-contract.json")
    state = _object(package_dir / "integration-state.json")
    schema = _object(package_dir / "edge-warrant.schema.json")
    warrants = _jsonl(package_dir / "edge-warrants.jsonl")
    deferred = _jsonl(package_dir / "deferred-no-edge-readback.jsonl")
    summaries = _jsonl(package_dir / "boundary-edge-warrant-summary.jsonl")
    events = _jsonl(package_dir / "resolution-events.jsonl")

    _error(errors, sha256_file(package_dir / "integration.lock.json") == INTEGRATION_LOCK_SHA256, "unexpected_integration_lock_hash")
    _error(errors, lock.get("locked") is True, "integration_not_locked")
    for name, obj in (("lock", lock), ("manifest", manifest), ("contract", contract), ("state", state)):
        _error(errors, obj.get("status") == STATUS, f"status_mismatch:{name}")
        _error(errors, obj.get("next_gate") == NEXT_GATE, f"next_gate_mismatch:{name}")
        _error(errors, dict(_mapping(obj.get("counts"))) == EXPECTED_COUNTS, f"counts_mismatch:{name}")
        _error(errors, dict(_mapping(obj.get("authority"))) == EXPECTED_AUTHORITY, f"authority_mismatch:{name}")
    _error(errors, lock.get("manifest_sha256") == sha256_file(package_dir / "manifest.json"), "manifest_hash_mismatch")
    _error(errors, dict(_mapping(lock.get("integration_files_sha256"))) == EXPECTED_CONTENT_HASHES, "integration_file_roster_mismatch")
    _error(errors, dict(_mapping(manifest.get("files"))) == EXPECTED_CONTENT_HASHES, "manifest_file_roster_mismatch")
    for name, expected in EXPECTED_CONTENT_HASHES.items():
        _error(errors, sha256_file(package_dir / name) == expected, f"locked_integration_hash_mismatch:{name}")

    for name, obj in (("lock", lock), ("manifest", manifest), ("contract", contract)):
        _error(errors, dict(_mapping(obj.get("parent_hashes"))) == EXPECTED_PARENT_HASHES, f"parent_roster_mismatch:{name}")
    for relative, expected in EXPECTED_PARENT_HASHES.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_hash_mismatch:{relative}")

    typed_result = validate_computational_observability_typed_edge_integration(
        repo_root / TYPED_PACKAGE_RELATIVE,
        repo_root,
    )
    _error(
        errors,
        typed_result.get("valid") is True
        and typed_result.get("typed_edge_count") == 13
        and typed_result.get("edge_warrant_count") == 0,
        "parent_typed_edge_integration_invalid",
    )
    decision_result = validate_computational_observability_edge_warrant_review_decision(
        repo_root / DECISION_PACKAGE_RELATIVE,
        repo_root,
    )
    _error(
        errors,
        decision_result.get("valid") is True
        and decision_result.get("accepted_item_count") == 13
        and decision_result.get("eligible_for_separate_warrant_integration") is True
        and decision_result.get("edge_warrant_count") == 0,
        "parent_warrant_review_decision_invalid",
    )

    try:
        Draft202012Validator.check_schema(schema)
    except Exception:
        errors.append("invalid_edge_warrant_schema")
    warrant_validator = Draft202012Validator(schema, format_checker=FormatChecker())
    for warrant in warrants:
        warrant_id = str(warrant.get("warrant_id"))
        _error(errors, not list(warrant_validator.iter_errors(warrant)), f"edge_warrant_schema_invalid:{warrant_id}")

    typed_dir = repo_root / TYPED_PACKAGE_RELATIVE
    review_dir = repo_root / REVIEW_PACKAGE_RELATIVE
    decision_dir = repo_root / DECISION_PACKAGE_RELATIVE
    edges = {item["edge_id"]: item for item in _jsonl(typed_dir / "typed-source-edges.jsonl")}
    typed_deferred = {item["deferred_id"]: item for item in _jsonl(typed_dir / "deferred-no-edge-readback.jsonl")}
    typed_summaries = {item["boundary_id"]: item for item in _jsonl(typed_dir / "boundary-edge-summary.jsonl")}
    proposals = {item["warrant_review_id"]: item for item in _jsonl(review_dir / "warrant-review-register.jsonl")}
    review_deferred = {item["deferred_id"]: item for item in _jsonl(review_dir / "deferred-warrant-gaps.jsonl")}
    decision = _object(decision_dir / "decision-record.json")
    decisions = {
        str(item.get("id")): item
        for item in decision.get("review_items", [])
        if isinstance(item, Mapping)
    }

    warrants_by_id = {str(item.get("warrant_id")): item for item in warrants}
    warrants_by_edge = {str(item.get("edge_id")): item for item in warrants}
    _error(errors, len(warrants) == 13 and set(warrants_by_id) == WARRANT_IDS, "warrant_identity_roster_mismatch")
    _error(errors, set(warrants_by_edge) == EDGE_IDS and len(warrants_by_edge) == 13, "warrant_edge_roster_mismatch")
    _error(errors, {str(item.get("warrant_review_id")) for item in warrants} == REVIEW_IDS, "warrant_review_roster_mismatch")
    _error(errors, len({item.get("external_source_id") for item in warrants}) == 13, "warrant_source_not_one_to_one")

    for index in range(1, 14):
        warrant_id = f"COMPOBS-EDGE-WARRANT-{index:04d}"
        edge_id = f"COMPOBS-TYPED-EDGE-{index:04d}"
        review_id = f"COMPOBS-EWARRANT-REV-{index:02d}"
        warrant = warrants_by_id.get(warrant_id, {})
        edge = edges.get(edge_id, {})
        proposal = proposals.get(review_id, {})
        accepted = decisions.get(review_id, {})
        expected_positive = edge.get("relation_type") in POSITIVE_RELATIONS
        expected_class = CLASS_BY_RELATION.get(str(edge.get("relation_type")))
        expected_fields = {
            "warrant_review_id": review_id,
            "edge_id": edge_id,
            "proposal_id": edge.get("proposal_id"),
            "claim_fragment_id": edge.get("claim_fragment_id"),
            "node_id": edge.get("node_id"),
            "boundary_id": edge.get("boundary_id"),
            "exact_internal_claim": edge.get("claim_fragment_text"),
            "internal_anchor_ids": edge.get("internal_anchor_ids"),
            "external_source_id": edge.get("external_source_id"),
            "source_excerpt_id": edge.get("source_excerpt_id"),
            "source_locator": edge.get("source_locator"),
            "source_citation": _mapping(edge.get("source_identity")).get("citation"),
            "relation_type": edge.get("relation_type"),
            "polarity": edge.get("polarity"),
            "warrant_class": proposal.get("proposed_warrant_class"),
            "positive_support_counting": proposal.get("positive_support_counting"),
            "warrant_scope": proposal.get("warrant_scope"),
            "scope_statement": edge.get("scope_statement"),
            "limitation": edge.get("limitation"),
            "prohibited_inferences": edge.get("prohibited_inferences"),
            "rejection_conditions": edge.get("rejection_conditions"),
        }
        _error(errors, bool(edge) and bool(proposal) and bool(accepted), f"missing_warrant_parent:{warrant_id}")
        for key, expected in expected_fields.items():
            _error(errors, warrant.get(key) == expected, f"warrant_field_mismatch:{warrant_id}:{key}")
        _error(
            errors,
            proposal.get("edge_id") == edge_id
            and proposal.get("recommended_human_disposition") == "ACCEPT_PROPOSED"
            and accepted.get("edge_id") == edge_id
            and accepted.get("disposition") == "ACCEPT_PROPOSED"
            and not accepted.get("change_requests"),
            f"accepted_review_binding_mismatch:{warrant_id}",
        )
        _error(errors, expected_class == proposal.get("proposed_warrant_class") == warrant.get("warrant_class"), f"warrant_class_mismatch:{warrant_id}")
        _error(errors, warrant.get("positive_support_counting") is expected_positive, f"positive_support_mismatch:{warrant_id}")
        _error(errors, warrant.get("polarity") == ("POSITIVE_BOUNDED" if expected_positive else "NON_POSITIVE_BOUNDARY"), f"polarity_mismatch:{warrant_id}")
        _error(
            errors,
            warrant.get("warrant_status")
            == (
                "GRANTED_FOR_BOUNDED_POSITIVE_RELATION_ONLY"
                if expected_positive
                else "GRANTED_AS_NON_POSITIVE_BOUNDARY_ONLY"
            ),
            f"warrant_status_mismatch:{warrant_id}",
        )
        _error(errors, warrant.get("authority_boundary") == _edge_authority(expected_positive), f"warrant_authority_mismatch:{warrant_id}")
        _error(
            errors,
            warrant.get("typed_edge_binding")
            == {
                "path": f"{TYPED_PACKAGE_RELATIVE}/typed-source-edges.jsonl",
                "sha256": EXPECTED_PARENT_HASHES[f"{TYPED_PACKAGE_RELATIVE}/typed-source-edges.jsonl"],
                "edge_id": edge_id,
            },
            f"typed_edge_binding_mismatch:{warrant_id}",
        )
        _error(
            errors,
            warrant.get("review_decision_binding")
            == {
                "path": f"{DECISION_PACKAGE_RELATIVE}/decision-record.json",
                "sha256": EXPECTED_PARENT_HASHES[f"{DECISION_PACKAGE_RELATIVE}/decision-record.json"],
                "warrant_review_id": review_id,
                "disposition": "ACCEPT_PROPOSED",
            },
            f"review_decision_binding_mismatch:{warrant_id}",
        )

    current_deferred = {str(item.get("deferred_id")): item for item in deferred}
    _error(errors, len(deferred) == 12 and set(current_deferred) == DEFERRED_IDS, "deferred_identity_roster_mismatch")
    for deferred_id in sorted(DEFERRED_IDS):
        typed_item = typed_deferred.get(deferred_id, {})
        review_item = review_deferred.get(deferred_id, {})
        expected = {
            **typed_item,
            "warrant_review_eligible": review_item.get("warrant_review_eligible"),
            "ineligibility_reason": review_item.get("ineligibility_reason"),
            "integration_status": "PRESERVED_NO_EDGE_WARRANT_INELIGIBLE",
            "external_source_warrant_granted": False,
            "edge_warrant_granted": False,
            "node_warrant_changed": False,
        }
        _error(errors, current_deferred.get(deferred_id) == expected, f"deferred_binding_mismatch:{deferred_id}")
        _error(
            errors,
            current_deferred.get(deferred_id, {}).get("warrant_review_eligible") is False
            and current_deferred.get(deferred_id, {}).get("edge_warrant_granted") is False,
            f"deferred_warrant_promotion:{deferred_id}",
        )

    summaries_by_boundary = {str(item.get("boundary_id")): item for item in summaries}
    _error(errors, len(summaries) == 9 and set(summaries_by_boundary) == BOUNDARY_IDS, "boundary_summary_roster_mismatch")
    for boundary_id in sorted(BOUNDARY_IDS):
        summary = summaries_by_boundary.get(boundary_id, {})
        parent = typed_summaries.get(boundary_id, {})
        boundary_warrants = [item for item in warrants if item.get("boundary_id") == boundary_id]
        expected = {
            "boundary_id": boundary_id,
            "node_id": parent.get("node_id"),
            "parent_formulation": parent.get("parent_formulation"),
            "parent_decision": parent.get("parent_decision"),
            "edge_ids": [item.get("edge_id") for item in boundary_warrants],
            "warrant_ids": [item.get("warrant_id") for item in boundary_warrants],
            "relation_warrant_count": len(boundary_warrants),
            "positive_relation_warrant_count": sum(bool(item.get("positive_support_counting")) for item in boundary_warrants),
            "boundary_relation_warrant_count": sum(not bool(item.get("positive_support_counting")) for item in boundary_warrants),
            "full_node_claim_supported": False,
            "node_warrant_changed": False,
            "claim_graph_modified": False,
            "brittleness_recalculated": False,
        }
        _error(errors, summary == expected, f"boundary_summary_mismatch:{boundary_id}")
    _error(
        errors,
        summaries_by_boundary.get("CB-COMPOBS-009", {}).get("relation_warrant_count") == 0
        and not summaries_by_boundary.get("CB-COMPOBS-009", {}).get("warrant_ids"),
        "cb_compobs_009_warrant_created",
    )

    expected_event = {
        "event_id": "COMPOBS-EDGE-WARRANT-INTEGRATION-0001",
        "event_type": "EDGE_WARRANTS_INTEGRATED_FOR_EXACT_RELATIONS_ONLY",
        "created_at": CREATED_AT,
        "edge_warrant_count": 13,
        "positive_support_edge_warrant_count": 7,
        "non_positive_boundary_warrant_count": 6,
        "external_source_warrant_count": 0,
        "full_node_claim_warrant_count": 0,
        "node_warrant_changed": False,
        "claim_graph_modified": False,
        "brittleness_recalculated": False,
        "fault_status_changed": False,
        "fault_closed": False,
    }
    _error(errors, events == [expected_event], "resolution_event_mismatch")
    _error(errors, set(lock.get("warrant_ids", [])) == WARRANT_IDS, "lock_warrant_roster_mismatch")
    _error(errors, set(lock.get("edge_ids", [])) == EDGE_IDS, "lock_edge_roster_mismatch")
    _error(errors, set(lock.get("deferred_ineligible_ids", [])) == DEFERRED_IDS, "lock_deferred_roster_mismatch")

    class_counts = {
        warrant_class: sum(item.get("warrant_class") == warrant_class for item in warrants)
        for warrant_class in {
            "BOUNDED_FORMAL_WARRANT",
            "BOUNDED_METHOD_WARRANT",
            "BOUNDED_ENGINEERING_WARRANT",
            "BOUNDARY_RELATION_WARRANT",
        }
    }
    positive_count = sum(item.get("positive_support_counting") is True for item in warrants)
    boundary_count = sum(item.get("positive_support_counting") is False for item in warrants)
    _error(
        errors,
        class_counts
        == {
            "BOUNDED_FORMAL_WARRANT": 4,
            "BOUNDED_METHOD_WARRANT": 2,
            "BOUNDED_ENGINEERING_WARRANT": 1,
            "BOUNDARY_RELATION_WARRANT": 6,
        },
        "warrant_class_counts_mismatch",
    )
    _error(errors, positive_count == 7 and boundary_count == 6, "warrant_polarity_counts_mismatch")

    for name in sorted(PROHIBITED_PATHS):
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")

    return {
        "valid": not errors,
        "status": STATUS if not errors else "INVALID_COMPOBS_EDGE_WARRANT_INTEGRATION",
        "errors": sorted(set(errors)),
        "next_gate": NEXT_GATE,
        "edge_warrant_count": len(warrants),
        "bounded_formal_warrant_count": class_counts["BOUNDED_FORMAL_WARRANT"],
        "bounded_method_warrant_count": class_counts["BOUNDED_METHOD_WARRANT"],
        "bounded_engineering_warrant_count": class_counts["BOUNDED_ENGINEERING_WARRANT"],
        "boundary_relation_warrant_count": class_counts["BOUNDARY_RELATION_WARRANT"],
        "positive_support_edge_warrant_count": positive_count,
        "non_positive_boundary_warrant_count": boundary_count,
        "deferred_ineligible_count": len(deferred),
        "external_source_warrant_count": 0,
        "full_node_claim_warrant_count": 0,
        "node_warrant_change_count": 0,
        "claim_graph_modified": False,
        "score_change_count": 0,
        "brittleness_recalculated": False,
        "fault_status_change_count": 0,
    }

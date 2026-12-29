"""Fail-closed validation for REF-5 / REF-8 edge-warrant integration."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

from ps_suite.critical_band_ref58_edge_warrant_review_decision import (
    validate_ref58_edge_warrant_review_decision_package,
)
from ps_suite.critical_band_ref58_typed_edge_integration import (
    validate_ref58_typed_edge_integration_package,
)
from ps_suite.critical_band_ref58_typed_edge_proposals import sha256_file


STATUS = "REF58_EDGE_WARRANTS_INTEGRATED_NODE_AND_BRITTLENESS_UNCHANGED"
NEXT_GATE = "BUILD_REF58_NODE_WARRANT_BRITTLENESS_REVIEW_PACKAGE"
PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-warrant-integration-ref-5-ref-8-v0.1"
)
TYPED_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-integration-ref-5-ref-8-v0.1"
)
REVIEW_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-warrant-review-ref-5-ref-8-v0.1"
)
DECISION_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-warrant-review-decision-ref-5-ref-8-v0.1"
)

EXPECTED_PARENT_BINDINGS = {
    f"{TYPED_PACKAGE_RELATIVE}/manifest.json": "7e4371cf3a03ed9c0bc860b417a01b88072702c7b6cfffc424c5f12f8ac133ca",
    f"{TYPED_PACKAGE_RELATIVE}/integration.lock.json": "cde82e020ad6c737194b12e15cee6bd3f288c5869c2eaab41f05e9e3220d9bc6",
    f"{TYPED_PACKAGE_RELATIVE}/typed-source-edges.jsonl": "c1306a049c65788f0d710ceecb9c4f4c0dc2eb7be459e8426ccab8298a54fcb6",
    f"{TYPED_PACKAGE_RELATIVE}/deferred-no-edge-readback.jsonl": "7365f0fabb38ad09a06c8d01535f565c2722ca8caebba569e2ae3c36ed0cbf98",
    f"{REVIEW_PACKAGE_RELATIVE}/manifest.json": "4ec440ef7307f9f69e01bc4a0b537f29b5cd8f24e509b4fb7265e2d0812ac472",
    f"{REVIEW_PACKAGE_RELATIVE}/review.lock.json": "98b66a896703ee00097472a7bb80cc90aacb11103b739614fd73482aa8c7eb34",
    f"{REVIEW_PACKAGE_RELATIVE}/warrant-review-register.jsonl": "f0b9041022158d8e39109c3d02be93aff810574a48b71121ea6cc66f891825d0",
    f"{REVIEW_PACKAGE_RELATIVE}/deferred-warrant-gaps.jsonl": "60f9f3c79eee4e5552ee925d632e0d40bf7e0b699acac8c76bb9712aa653c7d1",
    f"{DECISION_PACKAGE_RELATIVE}/manifest.json": "cfd9da637277219b0ed7f9764a04759461701eec556fac761a5fd312d44e5e9b",
    f"{DECISION_PACKAGE_RELATIVE}/decision.lock.json": "3b49152656788c65d233d46b029600c03eac1df5ccd0029699ff50017bb9a5a9",
    f"{DECISION_PACKAGE_RELATIVE}/decision-record.json": "5ac98fb395dae55ad4c7e9769aa3b6132ec3c076b2790b5d41bc92d9304c50cc",
}
EXPECTED_LOCK_PARENT_BINDINGS = {
    "typed_edge_manifest_sha256": "7e4371cf3a03ed9c0bc860b417a01b88072702c7b6cfffc424c5f12f8ac133ca",
    "typed_edge_lock_sha256": "cde82e020ad6c737194b12e15cee6bd3f288c5869c2eaab41f05e9e3220d9bc6",
    "typed_edges_sha256": "c1306a049c65788f0d710ceecb9c4f4c0dc2eb7be459e8426ccab8298a54fcb6",
    "typed_deferred_sha256": "7365f0fabb38ad09a06c8d01535f565c2722ca8caebba569e2ae3c36ed0cbf98",
    "warrant_review_manifest_sha256": "4ec440ef7307f9f69e01bc4a0b537f29b5cd8f24e509b4fb7265e2d0812ac472",
    "warrant_review_lock_sha256": "98b66a896703ee00097472a7bb80cc90aacb11103b739614fd73482aa8c7eb34",
    "warrant_review_register_sha256": "f0b9041022158d8e39109c3d02be93aff810574a48b71121ea6cc66f891825d0",
    "warrant_review_deferred_sha256": "60f9f3c79eee4e5552ee925d632e0d40bf7e0b699acac8c76bb9712aa653c7d1",
    "review_decision_manifest_sha256": "cfd9da637277219b0ed7f9764a04759461701eec556fac761a5fd312d44e5e9b",
    "review_decision_lock_sha256": "3b49152656788c65d233d46b029600c03eac1df5ccd0029699ff50017bb9a5a9",
    "review_decision_record_sha256": "5ac98fb395dae55ad4c7e9769aa3b6132ec3c076b2790b5d41bc92d9304c50cc",
}
EXPECTED_CONTENT_HASHES = {
    "README.md": "39c8d8bbba681f7ea53f58c6243422f1e2d5e7ae3e04eee0cbf77ed5e284633a",
    "integration-contract.json": "6819445ccddf106017a270d3511d60a1100c2f36aa4a3319cbce7830703770b8",
    "edge-warrant.schema.json": "9b9252e1fcb7ec3c2ea1501d29e5f47d0e5ef2c7ae52e09764aa9006f6586344",
    "edge-warrants.jsonl": "7918d5147abf79557aceb67cd700c7a48724442091a39aa60e535b646a3fc173",
    "deferred-no-edge-readback.jsonl": "ac6018a6cb374e1fdac31fd20d78950d049b1ea29fb36737a52255e0c04831ea",
    "claim-edge-warrant-summary.jsonl": "ef81dfd6d5266c4b82fc278db3aaa1bb821a94cf76dc0d433d4842544765c100",
    "integration-state.json": "ca4c1e8c0d9dcebf70e43c77ca3c3c1f1d25be182ed4326b9cdb65b014835492",
    "fault-routing-readback.jsonl": "eece709be4990c1e36826ef809c1c044249d02d92908ef4db592af709e79b438",
    "resolution-events.jsonl": "039b619572d35bc8d8b81640ed6750ab0a8033fb0858a7e0ba5f28492edf71b9",
}
LOCK_SHA256 = "d01434ec0ec498b58f3550417318d7daeb564d869f3ac33aee44e35fd63a7257"

EXPECTED_EDGE_IDS = {f"REF58-TYPED-EDGE-{value:04d}" for value in range(1, 10)}
EXPECTED_WARRANT_IDS = {f"REF58-EDGE-WARRANT-{value:04d}" for value in range(1, 10)}
EXPECTED_REVIEW_IDS = {f"REF58-EWARRANT-REV-{value:02d}" for value in range(1, 10)}
EXPECTED_FRAGMENT_IDS = {
    *(f"REF5-FRAGMENT-{value:02d}" for value in range(1, 5)),
    *(f"REF8-FRAGMENT-{value:02d}" for value in range(1, 6)),
}
EXPECTED_DEFERRED_IDS = {f"REF58-NOEDGE-{value:04d}" for value in range(1, 4)}
EXPECTED_CLASS_COUNTS = {
    "BOUNDED_CONCEPTUAL_WARRANT": 1,
    "BOUNDED_ARCHITECTURE_WARRANT": 1,
    "BOUNDED_METHOD_WARRANT": 5,
    "BOUNDARY_RELATION_WARRANT": 2,
}
RELATION_CLASS = {
    "BOUNDED_CONCEPTUAL_PRECEDENT": "BOUNDED_CONCEPTUAL_WARRANT",
    "BOUNDED_ARCHITECTURE_PRECEDENT": "BOUNDED_ARCHITECTURE_WARRANT",
    "BOUNDED_METHOD_SUPPORT": "BOUNDED_METHOD_WARRANT",
    "BOUNDARY_OR_LIMITATION": "BOUNDARY_RELATION_WARRANT",
    "GOVERNANCE_BOUNDARY": "BOUNDARY_RELATION_WARRANT",
}
EXPECTED_CONTRACT_COUNTS = {
    "selected_nodes": 2,
    "claim_fragments": 9,
    "distinct_active_external_sources": 7,
    "edge_warrant_count": 9,
    "bounded_conceptual_warrant_count": 1,
    "bounded_architecture_warrant_count": 1,
    "bounded_method_warrant_count": 5,
    "boundary_relation_warrant_count": 2,
    "positive_support_edge_count": 7,
    "non_positive_boundary_count": 2,
    "deferred_ineligible_count": 3,
    "external_source_warrant_count": 0,
    "full_claim_warrant_count": 0,
    "node_warrant_change_count": 0,
    "brittleness_recalculation_count": 0,
    "fault_status_change_count": 0,
    "fault_closure_count": 0,
}
EXPECTED_STATE_COUNTS = {
    "selected_nodes": 2,
    "claim_fragments": 9,
    "distinct_active_external_sources": 7,
    "edge_warrants": 9,
    "bounded_conceptual_warrants": 1,
    "bounded_architecture_warrants": 1,
    "bounded_method_warrants": 5,
    "boundary_relation_warrants": 2,
    "positive_support_edges": 7,
    "non_positive_boundaries": 2,
    "deferred_ineligible_sources": 3,
    "external_source_warrants": 0,
    "full_claim_warrants": 0,
    "node_warrant_changes": 0,
    "brittleness_recalculations": 0,
    "fault_status_changes": 0,
    "fault_closures": 0,
}
EXPECTED_FAULT_STATUSES = {"F04": "In Review", "F18": "Backlog", "F33": "Backlog"}
EXPECTED_AUTHORITY = {
    "typed_relations_integrated_by_parent": True,
    "human_edge_warrant_review_completed_by_parent": True,
    "edge_warrants_integrated": True,
    "external_source_warrant_granted": False,
    "full_claim_warrant_granted": False,
    "node_warrant_changed": False,
    "brittleness_recalculated": False,
    "fault_statuses_changed": False,
    "faults_closed": False,
    "claim_graph_seed_modified": False,
    "base_array_seed_modified": False,
    "monograph_edited": False,
    "scientific_result_created": False,
    "action_authority_granted": False,
    "publication_authorized": False,
    "commit_created": False,
    "pushed": False,
}
EXPECTED_MANIFEST_PATHS = {
    "experiments/src/ps_suite/critical_band_ref58_edge_warrant_integration.py",
    "experiments/scripts/validate_critical_band_ref58_edge_warrant_integration.py",
    "experiments/tests/test_critical_band_ref58_edge_warrant_integration.py",
    *{f"{PACKAGE_RELATIVE}/{name}" for name in EXPECTED_CONTENT_HASHES},
    f"{PACKAGE_RELATIVE}/integration.lock.json",
}
PROHIBITED_PATHS = {
    "external-source-warrants.jsonl",
    "full-claim-warrants.jsonl",
    "node-warrants.jsonl",
    "node-warrant-changes.jsonl",
    "brittleness-recalculation.json",
    "fault-status-changes.jsonl",
    "fault-closure.json",
    "claim-graph-mutation.json",
    "array-seed-mutation.json",
    "monograph-patch.md",
    "publication-package.json",
    "commit-receipt.json",
    "push-receipt.json",
}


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


def _manifest_path(relative: str, package_dir: Path, repo_root: Path) -> Path:
    path = Path(relative)
    try:
        child = path.relative_to(PACKAGE_RELATIVE)
    except ValueError:
        return repo_root / path
    return package_dir / child


def _edge_authority(positive: bool) -> dict[str, bool]:
    return {
        "typed_edge_already_present": True,
        "edge_warrant_granted": True,
        "positive_support_allowed": positive,
        "external_source_warrant_granted": False,
        "full_claim_warrant_granted": False,
        "node_warrant_changed": False,
        "brittleness_recalculated": False,
        "fault_status_changed": False,
        "fault_closed": False,
        "claim_graph_seed_modified": False,
        "base_array_seed_modified": False,
        "monograph_edited": False,
        "scientific_result_created": False,
        "action_authority_granted": False,
        "publication_authorized": False,
        "commit_created": False,
        "pushed": False,
    }


def validate_ref58_edge_warrant_integration_package(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate exact relation warrants and fail closed on broader promotion."""

    errors: list[str] = []
    required = set(EXPECTED_CONTENT_HASHES) | {"integration.lock.json", "manifest.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    if errors:
        return {"valid": False, "status": "INVALID_REF58_EDGE_WARRANT_INTEGRATION", "errors": errors}

    typed_package = repo_root / TYPED_PACKAGE_RELATIVE
    review_package = repo_root / REVIEW_PACKAGE_RELATIVE
    decision_package = repo_root / DECISION_PACKAGE_RELATIVE
    typed_result = validate_ref58_typed_edge_integration_package(typed_package, repo_root)
    decision_result = validate_ref58_edge_warrant_review_decision_package(decision_package, repo_root)
    _error(
        errors,
        typed_result.get("valid") is True
        and typed_result.get("typed_edge_count") == 9
        and typed_result.get("edge_warrant_count") == 0,
        "parent_typed_edge_integration_invalid",
    )
    _error(
        errors,
        decision_result.get("valid") is True
        and decision_result.get("accepted_item_count") == 9
        and decision_result.get("eligible_for_separate_warrant_integration") is True
        and decision_result.get("edge_warrant_count") == 0,
        "parent_warrant_review_decision_invalid",
    )

    contract = _object(package_dir / "integration-contract.json")
    schema = _object(package_dir / "edge-warrant.schema.json")
    state = _object(package_dir / "integration-state.json")
    lock = _object(package_dir / "integration.lock.json")
    manifest = _object(package_dir / "manifest.json")
    warrants = _jsonl(package_dir / "edge-warrants.jsonl")
    deferred = _jsonl(package_dir / "deferred-no-edge-readback.jsonl")
    summaries = _jsonl(package_dir / "claim-edge-warrant-summary.jsonl")
    faults = _jsonl(package_dir / "fault-routing-readback.jsonl")
    events = _jsonl(package_dir / "resolution-events.jsonl")

    for name, expected in EXPECTED_CONTENT_HASHES.items():
        _error(errors, sha256_file(package_dir / name) == expected, f"locked_integration_hash_mismatch:{name}")
    _error(errors, sha256_file(package_dir / "integration.lock.json") == LOCK_SHA256, "unexpected_integration_lock_hash")
    _error(errors, _mapping(lock.get("integration_files_sha256")) == EXPECTED_CONTENT_HASHES, "integration_file_lock_roster_mismatch")
    _error(errors, _mapping(lock.get("parent_bindings")) == EXPECTED_LOCK_PARENT_BINDINGS, "lock_parent_binding_roster_mismatch")
    contract_parents = {
        str(_mapping(item).get("path")): str(_mapping(item).get("sha256"))
        for item in _sequence(contract.get("parent_bindings"))
    }
    _error(errors, contract_parents == EXPECTED_PARENT_BINDINGS, "contract_parent_binding_roster_mismatch")
    for relative, expected in EXPECTED_PARENT_BINDINGS.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent_binding:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_binding_hash_mismatch:{relative}")

    try:
        Draft202012Validator.check_schema(schema)
    except Exception:
        errors.append("invalid_edge_warrant_schema")
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    for warrant in warrants:
        _error(errors, not list(validator.iter_errors(warrant)), f"edge_warrant_schema_invalid:{warrant.get('warrant_id')}")

    typed_edges = {str(row.get("edge_id")): row for row in _jsonl(typed_package / "typed-source-edges.jsonl")}
    proposals = {str(row.get("warrant_review_id")): row for row in _jsonl(review_package / "warrant-review-register.jsonl")}
    decisions = {
        str(_mapping(row).get("id")): _mapping(row)
        for row in _sequence(_object(decision_package / "decision-record.json").get("review_items"))
    }
    warrants_by_edge = {str(row.get("edge_id")): row for row in warrants}
    _error(
        errors,
        len(warrants) == 9
        and {str(row.get("warrant_id")) for row in warrants} == EXPECTED_WARRANT_IDS
        and set(warrants_by_edge) == set(typed_edges) == EXPECTED_EDGE_IDS
        and set(proposals) == set(decisions) == EXPECTED_REVIEW_IDS,
        "edge_warrant_identity_roster_mismatch",
    )

    typed_fields = (
        "proposal_id", "proposal_revision_id", "claim_fragment_id", "node_id",
        "exact_internal_claim", "internal_anchor_ids", "external_source_id",
        "source_excerpt_id", "source_locator", "relation_type", "polarity",
        "scope_statement", "limitation", "prohibited_inferences", "rejection_conditions",
    )
    for edge_id in sorted(EXPECTED_EDGE_IDS):
        typed = _mapping(typed_edges.get(edge_id))
        warrant = _mapping(warrants_by_edge.get(edge_id))
        review_id = str(warrant.get("warrant_review_id"))
        proposal = _mapping(proposals.get(review_id))
        decision = _mapping(decisions.get(review_id))
        expected_class = RELATION_CLASS.get(str(typed.get("relation_type")))
        expected_positive = expected_class != "BOUNDARY_RELATION_WARRANT"
        expected_status = (
            "GRANTED_FOR_BOUNDED_POSITIVE_RELATION_ONLY"
            if expected_positive
            else "GRANTED_AS_NON_POSITIVE_BOUNDARY_ONLY"
        )
        _error(
            errors,
            all(warrant.get(field) == typed.get(field) for field in typed_fields)
            and warrant.get("proposal_id") == proposal.get("proposal_id")
            and warrant.get("claim_fragment_id") == proposal.get("claim_fragment_id")
            and warrant.get("node_id") == proposal.get("node_id")
            and warrant.get("exact_internal_claim") == proposal.get("exact_internal_claim")
            and warrant.get("internal_anchor_ids") == proposal.get("internal_anchor_ids")
            and warrant.get("external_source_id") == proposal.get("external_source_id")
            and warrant.get("source_excerpt_id") == proposal.get("source_excerpt_id")
            and warrant.get("source_locator") == proposal.get("source_locator")
            and warrant.get("relation_type") == proposal.get("relation_type")
            and warrant.get("polarity") == proposal.get("polarity"),
            f"edge_relation_binding_mismatch:{edge_id}",
        )
        _error(
            errors,
            warrant.get("warrant_class") == proposal.get("proposed_warrant_class") == expected_class
            and warrant.get("positive_support_counting") is proposal.get("positive_support_counting") is expected_positive
            and warrant.get("warrant_scope") == proposal.get("warrant_scope")
            and warrant.get("scope_statement") == proposal.get("scope_statement")
            and warrant.get("limitation") == proposal.get("limitation")
            and warrant.get("prohibited_inferences") == proposal.get("prohibited_inferences")
            and warrant.get("rejection_conditions") == proposal.get("rejection_conditions")
            and warrant.get("warrant_status") == expected_status,
            f"edge_warrant_scope_class_or_polarity_mismatch:{edge_id}",
        )
        typed_binding = _mapping(warrant.get("typed_edge_binding"))
        decision_binding = _mapping(warrant.get("review_decision_binding"))
        _error(
            errors,
            typed_binding == {
                "path": f"{TYPED_PACKAGE_RELATIVE}/typed-source-edges.jsonl",
                "sha256": EXPECTED_PARENT_BINDINGS[f"{TYPED_PACKAGE_RELATIVE}/typed-source-edges.jsonl"],
                "edge_id": edge_id,
            }
            and decision_binding == {
                "path": f"{DECISION_PACKAGE_RELATIVE}/decision-record.json",
                "sha256": EXPECTED_PARENT_BINDINGS[f"{DECISION_PACKAGE_RELATIVE}/decision-record.json"],
                "warrant_review_id": review_id,
                "disposition": "ACCEPT_PROPOSED",
            }
            and decision.get("disposition") == "ACCEPT_PROPOSED",
            f"edge_warrant_decision_binding_mismatch:{edge_id}",
        )
        _error(errors, _mapping(warrant.get("authority_boundary")) == _edge_authority(expected_positive), f"edge_warrant_authority_mismatch:{edge_id}")

    class_counts = {
        warrant_class: sum(row.get("warrant_class") == warrant_class for row in warrants)
        for warrant_class in EXPECTED_CLASS_COUNTS
    }
    _error(errors, class_counts == EXPECTED_CLASS_COUNTS, "warrant_class_count_mismatch")
    positive = [row for row in warrants if row.get("positive_support_counting") is True]
    boundary = [row for row in warrants if row.get("positive_support_counting") is False]
    _error(errors, len(positive) == 7, "positive_support_edge_count_mismatch")
    _error(
        errors,
        len(boundary) == 2
        and all(row.get("warrant_class") == "BOUNDARY_RELATION_WARRANT" for row in boundary)
        and all(_mapping(row.get("authority_boundary")).get("positive_support_allowed") is False for row in boundary),
        "boundary_warrant_count_or_polarity_mismatch",
    )
    item_two = _mapping(warrants_by_edge.get("REF58-TYPED-EDGE-0002"))
    _error(
        errors,
        item_two.get("proposal_revision_id") == "REF58-EDGE-PROP-0002-R1"
        and item_two.get("warrant_class") == "BOUNDARY_RELATION_WARRANT"
        and item_two.get("positive_support_counting") is False
        and "Feasibility and safety remain separate questions" in str(item_two.get("limitation")),
        "item_02_constraint_admissibility_narrowing_mismatch",
    )
    item_nine = _mapping(warrants_by_edge.get("REF58-TYPED-EDGE-0009"))
    _error(
        errors,
        item_nine.get("relation_type") == "GOVERNANCE_BOUNDARY"
        and item_nine.get("warrant_class") == "BOUNDARY_RELATION_WARRANT"
        and item_nine.get("positive_support_counting") is False
        and "not scientific support" in str(item_nine.get("limitation")),
        "item_09_governance_boundary_mismatch",
    )

    typed_deferred = {str(row.get("deferred_id")): row for row in _jsonl(typed_package / "deferred-no-edge-readback.jsonl")}
    review_deferred = {str(row.get("deferred_id")): row for row in _jsonl(review_package / "deferred-warrant-gaps.jsonl")}
    deferred_by_id = {str(row.get("deferred_id")): row for row in deferred}
    _error(
        errors,
        len(deferred) == 3
        and set(deferred_by_id) == set(typed_deferred) == set(review_deferred) == EXPECTED_DEFERRED_IDS,
        "deferred_ineligible_identity_roster_mismatch",
    )
    for deferred_id, item in deferred_by_id.items():
        typed = _mapping(typed_deferred.get(deferred_id))
        review = _mapping(review_deferred.get(deferred_id))
        _error(
            errors,
            item.get("review_item_id") == typed.get("review_item_id") == review.get("review_item_id")
            and item.get("node_id") == typed.get("node_id") == review.get("node_id")
            and item.get("external_source_id") == typed.get("external_source_id") == review.get("external_source_id")
            and item.get("reason") == review.get("reason")
            and item.get("future_activation_condition") == typed.get("future_activation_condition")
            and item.get("status") == "DEFERRED_INELIGIBLE_NO_TYPED_EDGE_NO_WARRANT"
            and item.get("warrant_review_eligible") is False
            and item.get("typed_edge_created") is False
            and item.get("edge_warrant_granted") is False
            and item.get("external_source_warrant_granted") is False
            and item.get("full_claim_warrant_granted") is False
            and item.get("node_warrant_changed") is False
            and item.get("brittleness_recalculated") is False
            and item.get("fault_statuses_changed") is False
            and item.get("fault_closed") is False,
            f"deferred_ineligible_binding_mismatch:{deferred_id}",
        )
        _error(
            errors,
            _mapping(item.get("typed_edge_readback_binding"))
            == {
                "path": f"{TYPED_PACKAGE_RELATIVE}/deferred-no-edge-readback.jsonl",
                "sha256": EXPECTED_PARENT_BINDINGS[f"{TYPED_PACKAGE_RELATIVE}/deferred-no-edge-readback.jsonl"],
                "deferred_id": deferred_id,
            }
            and _mapping(item.get("warrant_review_binding"))
            == {
                "path": f"{REVIEW_PACKAGE_RELATIVE}/deferred-warrant-gaps.jsonl",
                "sha256": EXPECTED_PARENT_BINDINGS[f"{REVIEW_PACKAGE_RELATIVE}/deferred-warrant-gaps.jsonl"],
                "deferred_id": deferred_id,
            },
            f"deferred_parent_binding_mismatch:{deferred_id}",
        )

    summaries_by_fragment = {str(row.get("claim_fragment_id")): row for row in summaries}
    _error(
        errors,
        len(summaries) == 9 and set(summaries_by_fragment) == EXPECTED_FRAGMENT_IDS,
        "claim_summary_identity_roster_mismatch",
    )
    for fragment_id, summary in summaries_by_fragment.items():
        fragment_warrants = [row for row in warrants if row.get("claim_fragment_id") == fragment_id]
        expected_classes = sorted(str(row.get("warrant_class")) for row in fragment_warrants)
        _error(
            errors,
            len(fragment_warrants) == 1
            and summary.get("edge_warrant_ids") == sorted(str(row.get("warrant_id")) for row in fragment_warrants)
            and summary.get("warrant_classes") == expected_classes
            and summary.get("positive_support_edge_count") == sum(row.get("positive_support_counting") is True for row in fragment_warrants)
            and summary.get("non_positive_boundary_count") == sum(row.get("positive_support_counting") is False for row in fragment_warrants)
            and summary.get("external_source_warrant_status") == "NO_SOURCE_WIDE_WARRANT"
            and summary.get("standalone_claim_warrant_status") == "NO_STANDALONE_CLAIM_WARRANT_EDGE_SCOPE_ONLY"
            and bool(summary.get("remaining_gap"))
            and summary.get("node_warrant_changed") is False
            and summary.get("brittleness_recalculated") is False,
            f"claim_summary_count_or_authority_mismatch:{fragment_id}",
        )

    _error(errors, _mapping(contract.get("integrated_counts")) == EXPECTED_CONTRACT_COUNTS, "contract_count_mismatch")
    _error(errors, _mapping(state.get("counts")) == EXPECTED_STATE_COUNTS, "state_count_mismatch")
    _error(errors, _mapping(lock.get("counts")) == EXPECTED_STATE_COUNTS, "lock_count_mismatch")
    _error(errors, _mapping(contract.get("fault_statuses")) == EXPECTED_FAULT_STATUSES, "contract_fault_status_mismatch")
    _error(errors, _mapping(state.get("fault_statuses")) == EXPECTED_FAULT_STATUSES, "state_fault_status_mismatch")
    _error(errors, _mapping(lock.get("fault_statuses")) == EXPECTED_FAULT_STATUSES, "lock_fault_status_mismatch")
    _error(errors, _mapping(contract.get("authority_boundary")) == EXPECTED_AUTHORITY, "contract_authority_boundary_mismatch")
    _error(errors, _mapping(state.get("authority")) == EXPECTED_AUTHORITY, "state_authority_boundary_mismatch")
    _error(errors, _mapping(lock.get("authority")) == EXPECTED_AUTHORITY, "lock_authority_boundary_mismatch")
    _error(
        errors,
        contract.get("status") == state.get("status") == lock.get("status") == STATUS
        and contract.get("next_gate") == state.get("next_gate") == lock.get("next_gate") == NEXT_GATE,
        "integration_state_or_next_gate_mismatch",
    )

    faults_by_id = {str(row.get("fault_id")): row for row in faults}
    _error(errors, len(faults) == 3 and set(faults_by_id) == set(EXPECTED_FAULT_STATUSES), "fault_readback_identity_roster_mismatch")
    for fault_id, expected_status in EXPECTED_FAULT_STATUSES.items():
        fault = _mapping(faults_by_id.get(fault_id))
        _error(
            errors,
            fault.get("status_before") == expected_status
            and fault.get("status_after") == expected_status
            and fault.get("full_claim_warrant_effect") == "NONE"
            and fault.get("node_warrant_effect") == "NONE"
            and fault.get("brittleness_effect") == "NOT_RECALCULATED"
            and fault.get("status_change_authorized") is False
            and fault.get("fault_closed") is False
            and fault.get("next_gate") == NEXT_GATE,
            f"fault_state_mismatch:{fault_id}",
        )
    _error(
        errors,
        len(events) == 1
        and events[0].get("edge_warrant_count_after") == 9
        and events[0].get("positive_support_edge_count_after") == 7
        and events[0].get("non_positive_boundary_count_after") == 2
        and events[0].get("deferred_ineligible_count_after") == 3
        and events[0].get("external_source_warrant_count_after") == 0
        and events[0].get("full_claim_warrant_count_after") == 0
        and all(
            events[0].get(key) is False
            for key in (
                "node_warrant_changed", "brittleness_recalculated", "fault_statuses_changed",
                "fault_closed", "claim_graph_seed_modified", "base_array_seed_modified",
                "monograph_edited", "scientific_result_created", "action_authority_granted",
                "publication_authorized", "commit_created", "pushed",
            )
        ),
        "resolution_event_mismatch",
    )

    manifest_files = {
        str(_mapping(item).get("path")): str(_mapping(item).get("sha256"))
        for item in _sequence(manifest.get("files"))
    }
    _error(errors, set(manifest_files) == EXPECTED_MANIFEST_PATHS, "manifest_file_roster_mismatch")
    for relative, expected in manifest_files.items():
        path = _manifest_path(relative, package_dir, repo_root)
        _error(errors, path.is_file(), f"missing_manifest_file:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"manifest_file_hash_mismatch:{relative}")
    for name in PROHIBITED_PATHS:
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")

    return {
        "valid": not errors,
        "status": STATUS if not errors else "INVALID_REF58_EDGE_WARRANT_INTEGRATION",
        "errors": sorted(set(errors)),
        "edge_warrant_count": len(warrants),
        "bounded_conceptual_warrant_count": class_counts.get("BOUNDED_CONCEPTUAL_WARRANT", 0),
        "bounded_architecture_warrant_count": class_counts.get("BOUNDED_ARCHITECTURE_WARRANT", 0),
        "bounded_method_warrant_count": class_counts.get("BOUNDED_METHOD_WARRANT", 0),
        "boundary_relation_warrant_count": class_counts.get("BOUNDARY_RELATION_WARRANT", 0),
        "positive_support_edge_count": len(positive),
        "non_positive_boundary_count": len(boundary),
        "deferred_ineligible_count": len(deferred),
        "external_source_warrant_count": 0,
        "full_claim_warrant_count": 0,
        "node_warrant_change_count": 0,
        "brittleness_recalculated": False,
        "fault_statuses": EXPECTED_FAULT_STATUSES,
        "fault_status_change_count": 0,
        "fault_closure_count": 0,
        "next_gate": NEXT_GATE,
    }

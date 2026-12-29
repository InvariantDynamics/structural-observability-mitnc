"""Validate the accepted COMPOBS-1 claim-warrant integration overlay."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

from ps_suite.computational_observability_node_warrant_brittleness_review_decision import (
    validate_computational_observability_node_warrant_brittleness_review_decision,
)


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-node-warrant-brittleness-integration-v0.1"
)
DECISION_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-node-warrant-brittleness-review-decision-v0.1"
)
REVIEW_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-node-warrant-brittleness-review-v0.1"
)
EDGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-warrant-integration-v0.1"
)
ARRAY_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.4/artifacts"
)
STATUS = "COMPOBS_1_FOUR_BOUNDED_CLAIM_WARRANTS_INTEGRATED_NODE_WITHHELD_BRITTLENESS_DEFERRED"
NEXT_GATE = "PREPARE_COMPOBS_1_CANONICAL_GRAPH_INTEGRATION_REVIEW"
GRANTED_FRAGMENT_IDS = {
    "COMPOBS-FRAGMENT-02",
    "COMPOBS-FRAGMENT-09",
    "COMPOBS-FRAGMENT-10",
    "COMPOBS-FRAGMENT-12",
}
CLAIM_WARRANT_IDS = {
    "COMPOBS-FRAGMENT-02": "COMPOBS-CLAIM-WARRANT-0001",
    "COMPOBS-FRAGMENT-09": "COMPOBS-CLAIM-WARRANT-0002",
    "COMPOBS-FRAGMENT-10": "COMPOBS-CLAIM-WARRANT-0003",
    "COMPOBS-FRAGMENT-12": "COMPOBS-CLAIM-WARRANT-0004",
}
CLAIM_IDS = {f"COMPOBS-FRAGMENT-{index:02d}" for index in range(1, 14)}
EDGE_IDS = {f"COMPOBS-EDGE-WARRANT-{index:04d}" for index in range(1, 14)}
BOUNDARY_CLAIM_IDS = {
    "COMPOBS-FRAGMENT-03",
    "COMPOBS-FRAGMENT-04",
    "COMPOBS-FRAGMENT-05",
    "COMPOBS-FRAGMENT-06",
    "COMPOBS-FRAGMENT-07",
    "COMPOBS-FRAGMENT-11",
}
EXPECTED_PARENT_HASHES = {
    f"{DECISION_RELATIVE}/manifest.json": "317d1fbbae57353e8fa6934fcfd0ec94f08bc001e056f5d036ef0b9a87e727b4",
    f"{DECISION_RELATIVE}/decision.lock.json": "45ee28441b1a9c0f0dddb93b0a29dea0bc4996f922fcb62703a46229fd5f1ee9",
    f"{DECISION_RELATIVE}/decision-record.json": "8c5ba11c0e211b39d09a0b217771935a061b0afd6d534760c9b139f62dfd38d5",
    f"{REVIEW_RELATIVE}/node-warrant-review-register.jsonl": "6b9cf075662c5f19f72ca3153fcab5926cf80803118189752eb374ea45c77d02",
    f"{REVIEW_RELATIVE}/brittleness-eligibility-review.jsonl": "8ea007016d2f7a3c984dfe53edd108a94d3bef302e5082916aea63306a3732aa",
    f"{REVIEW_RELATIVE}/boundary-coverage-readback.jsonl": "57572d7843bd96647ba31472181715d378fe56613334d61b5f7ad37fc4a8bf71",
    f"{REVIEW_RELATIVE}/fault-routing-readback.json": "70c65395bdd69d1a07ece34491fe5ac0b1dfa9b4d90ff5681c4da1823bd23216",
    f"{EDGE_RELATIVE}/edge-warrants.jsonl": "3c8ead9e2e6cf7ecc8e7f6f2c34075e372b372a846e8a7fac66f25918bcee114",
    f"{ARRAY_RELATIVE}/manifest-v0.4.json": "90140549a475405d32d5e006792ddaf863c4fb44ef955a0e4fd0fedd28d5cf81",
    f"{ARRAY_RELATIVE}/seed.lock.json": "3dfb27987429dd18cb21dd4a409b12237145a095ce5a6a70ee253d1074023f5b",
    f"{ARRAY_RELATIVE}/claim-graph-spine-data.json": "db8e62055a0a7802c37b525be3bc82e97536789fa6b316c61fa9b631e4aa3479",
    f"{ARRAY_RELATIVE}/node-brittleness.jsonl": "3808cb358589588bf163c311ccebbeca8f6a47186b84a88174dd59495d4b33f1",
    f"{ARRAY_RELATIVE}/node-warrant-status.jsonl": "f111e93f571fdba09f9b03f3ecaf1331b48499c567e0fcae23efb7c17f02df06",
    f"{ARRAY_RELATIVE}/claim-warrant-status.jsonl": "845d12aa6afd17fe77a74fc15faa893f9c6b84cadd0e713e261ff5aedfdfa415",
}
EXPECTED_CONTENT_HASHES = {
    "README.md": "04811cd3eacdd5b0d46d966c3f28d999cd07655130a913a9cca7a0031f6dbc9d",
    "integration-contract.json": "9bba76278189b53ccbf944487dc2381395f19345400b53aaab3dd227cfd6097a",
    "claim-warrant.schema.json": "ca7a16928a6bde04ab9ad222e329f6fe8439c3ea80eb985995165ca289704b6b",
    "claim-warrant-status.jsonl": "8046045e8838cd381f37db21187be964b46e9c7c94bbe2dd4b476fdc7cf7e690",
    "node-warrant-status.jsonl": "5667dde8ecad883ae41874d4e98f5dca297c74937fe2db270cb31720e6b0d230",
    "brittleness-eligibility-state.json": "ff7ddb1a7fbc37d8e8ea19c613f5819fb248d3cad4ee8f9048fcf38f320c13d0",
    "non-positive-boundary-status.jsonl": "5ab4dd0e42f05d83e20549f36cf8c38144a2472d354acc86a3bd59254fd93167",
    "fault-routing-readback.json": "24060154ec369813b5fff553c567f9fc4416fa8170c42820837cdedac2fe1029",
    "resolution-events.jsonl": "945301c94be725492fc1065d30cb9864637bf6f49d2cfa0f4e53e800f37ff549",
    "integration-state.json": "4498190b96b7aba6c950e9ef5f0ce6e2bc90231990717ead163662242c7b8ab3",
}
EXPECTED_MANIFEST_SHA256 = "c188f2042aa847a52891b7ab253cd8772c1fbc19b0ee8a1a0639efbfabcb02e0"
EXPECTED_LOCK_SHA256 = "7ae6fc463721069b1463cadffb62f0c43d09ab0c667910720bf70012ac0c287a"
EXPECTED_COUNTS = {
    "review_item_count": 15,
    "claim_fragment_count": 13,
    "bounded_standalone_claim_warrant_grant_count": 4,
    "standalone_claim_warrant_withhold_count": 9,
    "node_warrant_withhold_count": 1,
    "brittleness_deferral_count": 1,
    "edge_warrant_preserved_count": 13,
    "positive_edge_warrant_preserved_count": 7,
    "non_positive_boundary_preserved_count": 6,
    "numeric_brittleness_change_count": 0,
    "score_change_count": 0,
    "fault_status_change_count": 0,
    "fault_closure_count": 0,
}
EXPECTED_AUTHORITY = {
    "human_review_completed_by_parent": True,
    "claim_warrant_overlay_integrated": True,
    "four_bounded_standalone_claim_warrants_granted": True,
    "nine_standalone_claim_warrants_withheld": True,
    "node_warrant_withheld": True,
    "brittleness_scoring_deferred": True,
    "edge_warrants_preserved": True,
    "non_positive_boundaries_preserved": True,
    "external_source_warrant_changed": False,
    "node_warrant_changed": False,
    "brittleness_recalculated": False,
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
PROHIBITED_PATHS = {
    "external-source-warrants.jsonl",
    "node-warrant-grants.jsonl",
    "node-brittleness.jsonl",
    "brittleness-recalculation.json",
    "score-changes.jsonl",
    "claim-graph-spine-data.json",
    "claim-graph-mutation.json",
    "epistemic-array-import-v0.5.jsonl",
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


def _sequence(value: Any) -> list[Any]:
    return list(value) if isinstance(value, list) else []


def _error(errors: list[str], condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def validate_computational_observability_node_warrant_brittleness_integration(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate four grants and every preserved withholding and authority boundary."""

    errors: list[str] = []
    required = set(EXPECTED_CONTENT_HASHES) | {"manifest.json", "integration.lock.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    if errors:
        return {
            "valid": False,
            "status": "INVALID_COMPOBS_1_NODE_WARRANT_BRITTLENESS_INTEGRATION",
            "errors": errors,
        }

    parent = validate_computational_observability_node_warrant_brittleness_review_decision(
        repo_root / DECISION_RELATIVE,
        repo_root,
    )
    _error(
        errors,
        parent.get("valid") is True
        and parent.get("accepted_item_count") == 15
        and parent.get("accepted_bounded_standalone_claim_warrant_recommendation_count") == 4
        and parent.get("accepted_standalone_claim_warrant_withholding_count") == 9
        and parent.get("accepted_node_warrant_withholding_count") == 1
        and parent.get("accepted_brittleness_deferral_count") == 1
        and parent.get("accepted_non_positive_boundary_count") == 6
        and parent.get("claim_graph_modified") is False,
        "parent_decision_invalid",
    )

    lock = _object(package_dir / "integration.lock.json")
    manifest = _object(package_dir / "manifest.json")
    contract = _object(package_dir / "integration-contract.json")
    state = _object(package_dir / "integration-state.json")
    schema = _object(package_dir / "claim-warrant.schema.json")
    claims = _jsonl(package_dir / "claim-warrant-status.jsonl")
    nodes = _jsonl(package_dir / "node-warrant-status.jsonl")
    brittleness = _object(package_dir / "brittleness-eligibility-state.json")
    boundaries = _jsonl(package_dir / "non-positive-boundary-status.jsonl")
    fault = _object(package_dir / "fault-routing-readback.json")
    events = _jsonl(package_dir / "resolution-events.jsonl")

    _error(errors, sha256_file(package_dir / "manifest.json") == EXPECTED_MANIFEST_SHA256, "unexpected_manifest_hash")
    _error(errors, sha256_file(package_dir / "integration.lock.json") == EXPECTED_LOCK_SHA256, "unexpected_integration_lock_hash")
    for name, expected in EXPECTED_CONTENT_HASHES.items():
        _error(errors, sha256_file(package_dir / name) == expected, f"locked_integration_hash_mismatch:{name}")
    _error(errors, dict(_mapping(manifest.get("files"))) == EXPECTED_CONTENT_HASHES, "manifest_file_roster_mismatch")
    _error(errors, dict(_mapping(lock.get("integration_files_sha256"))) == EXPECTED_CONTENT_HASHES, "lock_file_roster_mismatch")
    _error(errors, lock.get("manifest_sha256") == EXPECTED_MANIFEST_SHA256, "lock_manifest_hash_mismatch")
    _error(errors, lock.get("locked") is True, "integration_not_locked")

    for name, obj in (("manifest", manifest), ("contract", contract), ("state", state), ("lock", lock)):
        _error(errors, obj.get("status") == STATUS, f"status_mismatch:{name}")
        _error(errors, obj.get("next_gate") == NEXT_GATE, f"next_gate_mismatch:{name}")
    for name, obj in (("manifest", manifest), ("state", state), ("lock", lock)):
        _error(errors, dict(_mapping(obj.get("counts"))) == EXPECTED_COUNTS, f"counts_mismatch:{name}")
        _error(errors, dict(_mapping(obj.get("authority"))) == EXPECTED_AUTHORITY, f"authority_mismatch:{name}")
    _error(errors, dict(_mapping(contract.get("integrated_counts"))) == EXPECTED_COUNTS, "contract_counts_mismatch")
    _error(errors, dict(_mapping(contract.get("authority_boundary"))) == EXPECTED_AUTHORITY, "contract_authority_mismatch")
    for name, obj in (("manifest", manifest), ("contract", contract), ("lock", lock)):
        _error(errors, dict(_mapping(obj.get("parent_hashes"))) == EXPECTED_PARENT_HASHES, f"parent_roster_mismatch:{name}")
    for relative, expected in EXPECTED_PARENT_HASHES.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_hash_mismatch:{relative}")

    decision_items = {
        str(_mapping(item).get("id")): _mapping(item)
        for item in _sequence(_object(repo_root / DECISION_RELATIVE / "decision-record.json").get("review_items"))
    }
    review_items = {
        str(item.get("review_item_id")): item
        for item in _jsonl(repo_root / REVIEW_RELATIVE / "node-warrant-review-register.jsonl")
    }
    brittleness_review = _jsonl(repo_root / REVIEW_RELATIVE / "brittleness-eligibility-review.jsonl")[0]
    edge_warrants = {
        str(item.get("warrant_id")): item
        for item in _jsonl(repo_root / EDGE_RELATIVE / "edge-warrants.jsonl")
    }

    try:
        Draft202012Validator.check_schema(schema)
    except Exception:
        errors.append("invalid_claim_warrant_schema")
    schema_validator = Draft202012Validator(schema, format_checker=FormatChecker())
    claims_by_id = {str(item.get("claim_id")): item for item in claims}
    _error(errors, len(claims) == 13 and set(claims_by_id) == CLAIM_IDS, "claim_roster_mismatch")
    granted_ids: set[str] = set()
    preserved_edges: set[str] = set()
    positive_count = 0
    boundary_count = 0
    for claim_id, claim in claims_by_id.items():
        _error(errors, not list(schema_validator.iter_errors(claim)), f"claim_schema_invalid:{claim_id}")
        review_id = str(claim.get("decision_item_id"))
        review = _mapping(review_items.get(review_id))
        decision = _mapping(decision_items.get(review_id))
        edge_ids = [str(value) for value in _sequence(claim.get("edge_warrant_ids"))]
        bound_edges = [_mapping(edge_warrants.get(edge_id)) for edge_id in edge_ids]
        expected_sources = [
            {
                "edge_warrant_id": edge.get("warrant_id"),
                "external_source_id": edge.get("external_source_id"),
                "source_excerpt_id": edge.get("source_excerpt_id"),
                "source_locator": edge.get("source_locator"),
                "source_citation": edge.get("source_citation"),
                "scope_statement": edge.get("scope_statement"),
                "limitation": edge.get("limitation"),
            }
            for edge in bound_edges
        ]
        expected_prohibited = sorted({item for edge in bound_edges for item in _sequence(edge.get("prohibited_inferences"))})
        expected_rejections = sorted({item for edge in bound_edges for item in _sequence(edge.get("rejection_conditions"))})
        grant = claim_id in GRANTED_FRAGMENT_IDS
        if grant:
            granted_ids.add(claim_id)
        preserved_edges.update(edge_ids)
        positive_count += int(claim.get("positive_edge_warrant_count", 0))
        boundary_count += int(claim.get("boundary_edge_warrant_count", 0))
        _error(
            errors,
            claim.get("exact_claim") == review.get("exact_claim")
            and claim.get("node_id") == review.get("node_id") == "PROPOSED-COMPOBS-1"
            and edge_ids == review.get("edge_warrant_ids")
            and claim.get("warrant_classes") == review.get("warrant_classes")
            and claim.get("positive_edge_warrant_count") == review.get("positive_edge_warrant_count")
            and claim.get("boundary_edge_warrant_count") == review.get("boundary_edge_warrant_count")
            and claim.get("remaining_gap") == review.get("remaining_gap")
            and claim.get("proposed_outcome") == review.get("proposed_outcome")
            and claim.get("status") == review.get("proposed_outcome")
            and claim.get("decision_disposition") == decision.get("disposition") == "ACCEPT_PROPOSED"
            and claim.get("claim_warrant_granted") is grant
            and claim.get("claim_warrant_id") == CLAIM_WARRANT_IDS.get(claim_id)
            and claim.get("warrant_scope") == (review.get("exact_claim") if grant else None)
            and claim.get("source_assumptions_binding") is grant
            and claim.get("source_bindings") == expected_sources
            and claim.get("prohibited_inferences") == expected_prohibited
            and claim.get("rejection_conditions") == expected_rejections
            and claim.get("external_source_warrant_changed") is False
            and claim.get("node_warrant_changed") is False,
            f"claim_binding_mismatch:{claim_id}",
        )
        _error(errors, all(edge.get("claim_fragment_id") == claim_id for edge in bound_edges), f"edge_claim_binding_mismatch:{claim_id}")
        if grant:
            _error(
                errors,
                review.get("bounded_standalone_claim_warrant_proposed") is True
                and claim.get("positive_edge_warrant_count") == 1
                and claim.get("boundary_edge_warrant_count") == 0
                and all(edge.get("positive_support_counting") is True for edge in bound_edges),
                f"claim_grant_scope_mismatch:{claim_id}",
            )
        else:
            _error(errors, review.get("bounded_standalone_claim_warrant_proposed") is False, f"claim_withholding_mismatch:{claim_id}")
    _error(errors, granted_ids == GRANTED_FRAGMENT_IDS, "claim_grant_roster_mismatch")
    _error(errors, preserved_edges == EDGE_IDS, "preserved_edge_roster_mismatch")
    _error(errors, positive_count == 7, "positive_edge_count_mismatch")
    _error(errors, boundary_count == 6, "boundary_edge_count_mismatch")

    _error(errors, len(nodes) == 1, "node_status_count_mismatch")
    node = _mapping(nodes[0] if nodes else {})
    node_review = _mapping(review_items.get("COMPOBS-NWB-REV-14"))
    _error(
        errors,
        node.get("node_id") == node_review.get("node_id") == "PROPOSED-COMPOBS-1"
        and node.get("exact_node_claim") == node_review.get("exact_node_claim")
        and node.get("status") == node_review.get("proposed_outcome")
        and node.get("decision_disposition") == decision_items.get("COMPOBS-NWB-REV-14", {}).get("disposition") == "ACCEPT_PROPOSED"
        and node.get("claim_fragment_count") == 13
        and node.get("bounded_standalone_claim_warrant_count") == 4
        and node.get("standalone_claim_warrant_withheld_count") == 9
        and node.get("edge_warrant_count") == 13
        and node.get("positive_edge_warrant_count") == 7
        and node.get("boundary_edge_warrant_count") == 6
        and node.get("uncovered_boundary_ids") == ["CB-COMPOBS-009"]
        and node.get("node_warrant_granted") is False
        and "do not compose" in str(node.get("noncomposition_boundary"))
        and node.get("present_in_canonical_v0_4_graph") is False
        and node.get("claim_graph_modified") is False,
        "node_withholding_mismatch",
    )

    _error(
        errors,
        brittleness.get("status") == brittleness_review.get("proposed_outcome")
        and brittleness.get("decision_disposition") == decision_items.get("COMPOBS-NWB-REV-15", {}).get("disposition") == "ACCEPT_PROPOSED"
        and brittleness.get("canonical_array_version") == "v0.4"
        and brittleness.get("node_present_in_canonical_graph") is False
        and brittleness.get("node_present_in_brittleness_register") is False
        and brittleness.get("node_present_in_node_warrant_register") is False
        and brittleness.get("current_brittleness_score") is None
        and brittleness.get("recalculated_brittleness_score") is None
        and brittleness.get("numeric_recalculation_eligible") is False
        and brittleness.get("brittleness_recalculated") is False
        and brittleness.get("score_changed") is False,
        "brittleness_deferral_mismatch",
    )

    boundary_claims = {str(item.get("claim_id")) for item in boundaries}
    _error(errors, len(boundaries) == 6 and boundary_claims == BOUNDARY_CLAIM_IDS, "non_positive_boundary_roster_mismatch")
    for boundary in boundaries:
        claim_id = str(boundary.get("claim_id"))
        edge = _mapping(edge_warrants.get(str(boundary.get("edge_warrant_id"))))
        claim = _mapping(claims_by_id.get(claim_id))
        _error(
            errors,
            edge.get("claim_fragment_id") == claim_id
            and edge.get("polarity") == "NON_POSITIVE_BOUNDARY"
            and edge.get("positive_support_counting") is False
            and claim.get("boundary_edge_warrant_count") == 1
            and claim.get("positive_edge_warrant_count") == 0
            and boundary.get("status") == "PRESERVED_NON_POSITIVE_BOUNDARY_ZERO_POSITIVE_SUPPORT"
            and boundary.get("positive_support_counting") is False
            and boundary.get("claim_warrant_granted") is False
            and boundary.get("node_warrant_granted") is False
            and boundary.get("claim_graph_modified") is False,
            f"non_positive_boundary_binding_mismatch:{claim_id}",
        )

    _error(
        errors,
        fault.get("fault_mapping_status") == "NO_DIRECT_FAULT_BINDING_IDENTIFIED_IN_FROZEN_PARENT_ARTIFACTS"
        and fault.get("mapped_fault_ids") == []
        and fault.get("mapped_fault_count") == 0
        and fault.get("fault_status_change_count") == 0
        and fault.get("fault_closure_count") == 0,
        "fault_boundary_mismatch",
    )
    _error(
        errors,
        len(events) == 1
        and events[0].get("bounded_standalone_claim_warrant_grant_count_after") == 4
        and events[0].get("standalone_claim_warrant_withhold_count_after") == 9
        and events[0].get("node_warrant_grant_count_after") == 0
        and events[0].get("brittleness_recalculation_count_after") == 0
        and events[0].get("claim_graph_modified") is False
        and events[0].get("base_array_seed_modified") is False
        and events[0].get("fault_status_change_count") == 0
        and events[0].get("scientific_result_created") is False,
        "resolution_event_mismatch",
    )
    _error(
        errors,
        set(state.get("granted_claim_fragment_ids", [])) == GRANTED_FRAGMENT_IDS
        and set(state.get("granted_claim_warrant_ids", [])) == set(CLAIM_WARRANT_IDS.values())
        and state.get("base_array_seed_version") == "v0.4"
        and state.get("overlay_version") == "v0.1",
        "integration_state_roster_mismatch",
    )
    _error(errors, set(lock.get("granted_claim_fragment_ids", [])) == GRANTED_FRAGMENT_IDS, "lock_claim_roster_mismatch")
    _error(errors, set(lock.get("granted_claim_warrant_ids", [])) == set(CLAIM_WARRANT_IDS.values()), "lock_warrant_roster_mismatch")

    for name in sorted(PROHIBITED_PATHS):
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")

    return {
        "valid": not errors,
        "status": STATUS if not errors else "INVALID_COMPOBS_1_NODE_WARRANT_BRITTLENESS_INTEGRATION",
        "errors": sorted(set(errors)),
        "next_gate": NEXT_GATE,
        "bounded_standalone_claim_warrant_grant_count": len(granted_ids),
        "standalone_claim_warrant_withhold_count": len(claims) - len(granted_ids),
        "node_warrant_withhold_count": 1,
        "brittleness_deferral_count": 1,
        "edge_warrant_preserved_count": len(preserved_edges),
        "positive_edge_warrant_preserved_count": positive_count,
        "non_positive_boundary_preserved_count": boundary_count,
        "claim_graph_modified": False,
        "base_array_seed_modified": False,
        "brittleness_recalculated": False,
        "score_change_count": 0,
        "fault_status_change_count": 0,
        "fault_closure_count": 0,
    }

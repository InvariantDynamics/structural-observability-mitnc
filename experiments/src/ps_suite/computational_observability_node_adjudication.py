"""Fail-closed validation for the computational-observability node adjudication."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

from ps_suite.computational_equivalence_recovery import (
    PACKAGE_RELATIVE as RECOVERY_RELATIVE,
    validate_computational_equivalence_recovery,
)


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-node-adjudication-v0.1"
)
INTAKE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-holography-observer-conditioned-reality-intake-v0.1"
)
SEED_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.4/artifacts"
)
STATUS = "AUTHOR_ADJUDICATION_COMPLETE_EXTERNAL_APPRAISAL_NOT_STARTED"
NEXT_GATE = "EXECUTE_COMPOBS_1_EXTERNAL_LITERATURE_SEARCH_AND_FULL_TEXT_APPRAISAL"
NODE_ID = "PROPOSED-COMPOBS-1"
EXPECTED_FILES = {
    "README.md",
    "adjudication-contract.json",
    "adjudication-report.md",
    "adjudication-state.json",
    "citation-routing.jsonl",
    "claim-boundaries.jsonl",
    "decision-record.json",
    "equivalence-vocabulary-decisions.jsonl",
    "exact-anchor-selection.jsonl",
    "external-review-plan.jsonl",
    "node-boundary-routes.jsonl",
    "proposed-node.json",
    "terminology-decision.json",
    "unresolved-items.jsonl",
}
EXPECTED_COUNTS = {
    "proposed_nodes": 1,
    "equivalence_vocabulary_entries": 9,
    "selected_internal_anchors": 16,
    "claim_boundaries": 9,
    "node_route_decisions": 12,
    "direct_neighbor_candidates": 8,
    "context_only_routes": 3,
    "inherited_citations_routed": 20,
    "external_review_roles": 8,
    "unresolved_items": 3,
    "external_full_text_appraisals": 0,
    "graph_edges_created": 0,
    "warrants": 0,
    "score_changes": 0,
    "fault_closures": 0,
}
EXPECTED_AUTHORITY_BOUNDARY = {
    "author_node_boundary_decision_recorded": True,
    "single_proposed_node_defined": True,
    "equivalence_vocabulary_adjudicated": True,
    "internal_terminology_decision_recorded": True,
    "external_review_plan_seeded": True,
    "parent_source_passages_modified": False,
    "proposed_node_inserted_into_v0_4": False,
    "external_full_text_appraisal_executed": False,
    "external_citation_identity_reverified": False,
    "typed_source_edge_created": False,
    "graph_edge_created": False,
    "edge_warrant_granted": False,
    "claim_warrant_changed": False,
    "node_warrant_changed": False,
    "brittleness_recalculated": False,
    "v0_4_score_changed": False,
    "fault_closed": False,
    "monograph_text_changed": False,
    "commit_created": False,
    "push_performed": False,
    "publication_authorized": False,
}
PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/"
    "computational-reducibility-equivalence-internal-source-recovery-v0.1/manifest.json":
        "2e4a5594e9bfc9cc5684b0c6c9747b2bcf819ab584daf3cad867bc80921dc449",
    "projects/structural-observability-theory/research-monograph/"
    "computational-reducibility-equivalence-internal-source-recovery-v0.1/recovery.lock.json":
        "7294682df2bd3c1db3ce6d71517a0ab6206583c1450c4f558973c43f7dfbec6d",
    "projects/structural-observability-theory/research-monograph/"
    "computational-holography-observer-conditioned-reality-intake-v0.1/proposed-nodes.jsonl":
        "e901f69035c82aef823c5cc3537debf0e98acdf130a5acafd5610e46ff5d83ff",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.4/artifacts/claim-graph-spine-data.json":
        "db8e62055a0a7802c37b525be3bc82e97536789fa6b316c61fa9b631e4aa3479",
}
ANCHOR_PASSAGE_IDS = (
    "PASS-CE-REC-0.1-001",
    "PASS-CE-REC-0.1-002",
    "PASS-CE-REC-0.1-005",
    "PASS-CE-REC-0.1-006",
    "PASS-CE-REC-0.1-007",
    "PASS-CE-REC-0.1-008",
    "PASS-CE-REC-0.1-013",
    "PASS-CE-REC-0.1-014",
    "PASS-CE-REC-0.1-016",
    "PASS-CE-REC-0.1-017",
    "PASS-CE-REC-0.1-018",
    "PASS-CE-REC-0.1-019",
    "PASS-CE-REC-0.1-021",
    "PASS-CE-REC-0.1-024",
    "PASS-CE-REC-0.1-037",
    "PASS-CE-REC-0.1-039",
)
ROUTE_NODE_IDS = (
    "ABS-1",
    "ACT-2",
    "FND-1",
    "INF-4",
    "OBS-2",
    "OBS-3",
    "OBS-7",
    NODE_ID,
    "SIM-1",
    "SIM-4",
    "TRN-1",
    "TRN-2",
)
UNRESOLVED_STATUSES = {
    "UNRES-COMPOBS-001": "UNRESOLVED_EXTERNAL_SOURCE_LOCATOR",
    "UNRES-COMPOBS-002": "EXTERNAL_FULL_TEXT_APPRAISAL_NOT_STARTED",
    "UNRES-COMPOBS-003": "BLOCKED_PENDING_EXTERNAL_APPRAISAL_AND_SEPARATE_HUMAN_REVIEW",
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
        if not line.strip():
            continue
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


def validate_computational_observability_node_adjudication(
    package_dir: Path, repo_root: Path
) -> dict[str, Any]:
    """Validate decision lineage, one-node scope, terminology, and closed gates."""

    errors: list[str] = []
    required = EXPECTED_FILES | {"manifest.json", "adjudication.lock.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    if errors:
        return {
            "valid": False,
            "status": "INVALID_COMPUTATIONAL_OBSERVABILITY_NODE_ADJUDICATION",
            "errors": errors,
        }

    recovery_result = validate_computational_equivalence_recovery(
        repo_root / RECOVERY_RELATIVE, repo_root
    )
    _error(errors, recovery_result.get("valid") is True, "parent_recovery_invalid")
    for relative, expected in PARENT_HASHES.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_hash_mismatch:{relative}")

    manifest = _object(package_dir / "manifest.json")
    lock = _object(package_dir / "adjudication.lock.json")
    contract = _object(package_dir / "adjudication-contract.json")
    state = _object(package_dir / "adjudication-state.json")
    decision = _object(package_dir / "decision-record.json")
    node = _object(package_dir / "proposed-node.json")
    terminology = _object(package_dir / "terminology-decision.json")

    manifest_files = {
        str(row.get("file")): str(row.get("sha256"))
        for row in manifest.get("files", [])
    }
    actual_files = {
        path.name
        for path in package_dir.iterdir()
        if path.is_file() and path.name not in {"manifest.json", "adjudication.lock.json"}
    }
    _error(errors, set(manifest_files) == actual_files == EXPECTED_FILES, "manifest_file_set_mismatch")
    for name, expected in manifest_files.items():
        path = package_dir / name
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"manifest_hash_mismatch:{name}")
    _error(
        errors,
        lock.get("manifest_sha256") == sha256_file(package_dir / "manifest.json"),
        "lock_manifest_hash_mismatch",
    )
    _error(
        errors,
        _mapping(lock.get("artifact_hashes")) == manifest_files,
        "lock_artifact_hash_set_mismatch",
    )

    for record_name, record in (("manifest", manifest), ("lock", lock), ("contract", contract)):
        parents = {
            str(row.get("path")): str(row.get("sha256"))
            for row in record.get("parent_bindings", [])
        }
        _error(errors, parents == PARENT_HASHES, f"parent_binding_set_mismatch:{record_name}")
        _error(errors, record.get("status") == STATUS, f"status_mismatch:{record_name}")
        _error(errors, record.get("next_gate") == NEXT_GATE, f"next_gate_mismatch:{record_name}")
        _error(
            errors,
            _mapping(record.get("authority_boundary")) == EXPECTED_AUTHORITY_BOUNDARY,
            f"authority_boundary_mismatch:{record_name}",
        )
    _error(errors, state.get("status") == STATUS, "status_mismatch:state")
    _error(errors, state.get("next_gate") == NEXT_GATE, "next_gate_mismatch:state")
    _error(
        errors,
        _mapping(state.get("authority_boundary")) == EXPECTED_AUTHORITY_BOUNDARY,
        "authority_boundary_mismatch:state",
    )
    for record_name, record in (("manifest", manifest), ("lock", lock), ("state", state)):
        _error(
            errors,
            _mapping(record.get("counts")) == EXPECTED_COUNTS,
            f"counts_mismatch:{record_name}",
        )

    _error(errors, decision.get("decision") == "ONE_COMPUTATIONAL_OBSERVABILITY_NODE_WITH_NINE_TYPED_EQUIVALENCE_DISTINCTIONS", "decision_mismatch")
    _error(errors, decision.get("decision_authority") == "USER_PROCEED_AFTER_EXPLICIT_SINGLE_NODE_RECOMMENDATION", "decision_authority_mismatch")
    _error(errors, decision.get("node_id") == NODE_ID and decision.get("node_count") == 1, "decision_node_scope_mismatch")
    _error(errors, decision.get("equivalence_vocabulary_count") == 9, "decision_vocabulary_count_mismatch")
    _error(errors, decision.get("graph_mutation_status") == "NOT_EXECUTED", "decision_graph_mutation_detected")
    _error(errors, decision.get("next_gate") == NEXT_GATE, "decision_next_gate_mismatch")
    _error(
        errors,
        _mapping(decision.get("authority_boundary")) == EXPECTED_AUTHORITY_BOUNDARY,
        "decision_authority_boundary_mismatch",
    )

    graph = _object(repo_root / SEED_RELATIVE / "claim-graph-spine-data.json")
    graph_nodes = {str(row.get("node_id")): row for row in graph.get("nodes", [])}
    _error(errors, NODE_ID not in graph_nodes, "proposed_node_inserted_into_v04")
    intake_nodes = _jsonl(repo_root / INTAKE_RELATIVE / "proposed-nodes.jsonl")
    intake_node = next((row for row in intake_nodes if row.get("node_id") == NODE_ID), {})
    _error(errors, node.get("node_id") == NODE_ID, "proposed_node_id_mismatch")
    _error(errors, node.get("prior_title") == intake_node.get("title"), "proposed_node_lineage_title_mismatch")
    _error(errors, node.get("title") == "Computational Observability Is Relational and Budget-Indexed", "proposed_node_title_mismatch")
    _error(errors, node.get("decision") == "ADOPT_AS_ONE_PROPOSED_NODE_PENDING_EXTERNAL_APPRAISAL", "proposed_node_decision_mismatch")
    _error(errors, node.get("proposal_status") == "AUTHOR_ADJUDICATED_PROPOSAL_NOT_IN_V0.4_GRAPH", "proposed_node_promotion_detected")
    _error(errors, "no-observed-shortcut" in str(node.get("exact_claim")), "node_negative_ceiling_missing")
    _error(errors, "no_observed_shortcut" in str(node.get("negative_rule")), "node_negative_rule_missing")
    _error(errors, set(_mapping(node.get("formal_signature"))) == {"system_dynamics", "observer_projection", "query", "horizon", "loss_and_tolerance", "evaluation_domain_or_distribution", "admissible_algorithm_class", "baseline", "resource_profile_and_cost_model", "verification_procedure"}, "formal_signature_mismatch")
    _error(errors, tuple(node.get("anchor_passage_ids", [])) == ANCHOR_PASSAGE_IDS, "node_anchor_set_mismatch")
    _error(errors, tuple(node.get("equivalence_vocabulary_ids", [])) == tuple(f"CE-TAX-{index:02d}" for index in range(1, 10)), "node_vocabulary_set_mismatch")
    _error(errors, "Structural Observability superiority over telemetry" in node.get("not_claimed", []), "telemetry_superiority_boundary_missing")
    _error(errors, node.get("warrant_status") == "NO_WARRANT" and node.get("score_effect") == "NONE", "proposed_node_warrant_or_score_effect")

    parent_passages = _jsonl(repo_root / RECOVERY_RELATIVE / "exact-passages.jsonl")
    parent_passage_by_id = {str(row.get("passage_id")): row for row in parent_passages}
    anchors = _jsonl(package_dir / "exact-anchor-selection.jsonl")
    _error(errors, [row.get("anchor_id") for row in anchors] == [f"ANCHOR-COMPOBS-{index:03d}" for index in range(1, 17)], "anchor_id_sequence_mismatch")
    _error(errors, tuple(row.get("passage_id") for row in anchors) == ANCHOR_PASSAGE_IDS, "anchor_passage_sequence_mismatch")
    for row in anchors:
        anchor_id = str(row.get("anchor_id"))
        parent = parent_passage_by_id.get(str(row.get("passage_id")), {})
        _error(errors, row.get("node_id") == NODE_ID, f"anchor_node_mismatch:{anchor_id}")
        for key, parent_key in (("source_id", "source_id"), ("source_path", "source_path"), ("source_sha256", "source_sha256"), ("line_start", "line_start"), ("line_end", "line_end"), ("passage_text_sha256", "text_sha256")):
            _error(errors, row.get(key) == parent.get(parent_key), f"anchor_parent_mismatch:{anchor_id}:{key}")
        _error(errors, row.get("selection_status") == "SELECTED_AS_INTERNAL_DECISION_BASIS_NOT_EXTERNAL_SUPPORT", f"anchor_support_promotion:{anchor_id}")
        _error(errors, row.get("warrant_status") == "NO_WARRANT" and row.get("score_effect") == "NONE", f"anchor_warrant_or_score_effect:{anchor_id}")

    parent_taxonomy = _jsonl(repo_root / RECOVERY_RELATIVE / "equivalence-taxonomy.jsonl")
    parent_taxonomy_by_id = {str(row.get("equivalence_id")): row for row in parent_taxonomy}
    vocabulary = _jsonl(package_dir / "equivalence-vocabulary-decisions.jsonl")
    _error(errors, [row.get("equivalence_id") for row in vocabulary] == [f"CE-TAX-{index:02d}" for index in range(1, 10)], "vocabulary_id_sequence_mismatch")
    for row in vocabulary:
        equivalence_id = str(row.get("equivalence_id"))
        parent = parent_taxonomy_by_id.get(equivalence_id, {})
        _error(errors, row.get("parent_label") == parent.get("label"), f"vocabulary_parent_label_mismatch:{equivalence_id}")
        _error(errors, row.get("parent_definition") == parent.get("definition"), f"vocabulary_parent_definition_mismatch:{equivalence_id}")
        _error(errors, row.get("passage_ids") == parent.get("passage_ids"), f"vocabulary_parent_passages_mismatch:{equivalence_id}")
        _error(errors, row.get("adjudication_status") == "AUTHOR_ADJUDICATED_INTERNAL_VOCABULARY_NO_EXTERNAL_WARRANT", f"vocabulary_status_mismatch:{equivalence_id}")
        _error(errors, row.get("warrant_status") == "NO_WARRANT" and row.get("score_effect") == "NONE", f"vocabulary_warrant_or_score_effect:{equivalence_id}")
    vocabulary_by_id = {str(row.get("equivalence_id")): row for row in vocabulary}
    _error(errors, vocabulary_by_id.get("CE-TAX-01", {}).get("formal_kind") == "EXTERNAL_BACKGROUND_THESIS", "pce_role_mismatch")
    _error(errors, vocabulary_by_id.get("CE-TAX-07", {}).get("canonical_term") == "Structural Similitude acceptance relation", "similitude_term_not_narrowed")
    _error(errors, "NOT_ASSUMED_TO_BE_AN_EQUIVALENCE_RELATION" in str(vocabulary_by_id.get("CE-TAX-07", {}).get("formal_kind")), "similitude_equivalence_overclaim")
    _error(errors, vocabulary_by_id.get("CE-TAX-08", {}).get("formal_kind") == "EQUIVALENCE_GROUPOID_DISTINGUISHED_SUBSTRUCTURE", "groupoid_term_mismatch")
    _error(errors, vocabulary_by_id.get("CE-TAX-09", {}).get("formal_kind") == "SOFTWARE_CONFORMANCE_RESULT", "implementation_scientific_equivalence_promotion")

    claim_boundaries = _jsonl(package_dir / "claim-boundaries.jsonl")
    _error(errors, [row.get("boundary_id") for row in claim_boundaries] == [f"CB-COMPOBS-{index:03d}" for index in range(1, 10)], "claim_boundary_id_sequence_mismatch")
    _error(errors, claim_boundaries[0].get("decision") == "ACCEPT_AS_INTERNAL_NODE_DEFINITION", "accepted_definition_missing")
    _error(errors, all(row.get("decision") != "ACCEPT_AS_INTERNAL_NODE_DEFINITION" for row in claim_boundaries[1:]), "overclaim_boundary_accepted")
    for row in claim_boundaries:
        boundary_id = str(row.get("boundary_id"))
        _error(errors, all(passage_id in parent_passage_by_id for passage_id in row.get("passage_ids", [])), f"claim_boundary_unknown_passage:{boundary_id}")
        _error(errors, row.get("adjudication_status") == "AUTHOR_ADJUDICATED_INTERNAL_BOUNDARY_NO_EXTERNAL_WARRANT", f"claim_boundary_status_mismatch:{boundary_id}")
        _error(errors, row.get("warrant_status") == "NO_WARRANT" and row.get("score_effect") == "NONE", f"claim_boundary_warrant_or_score_effect:{boundary_id}")

    parent_routes = _jsonl(repo_root / RECOVERY_RELATIVE / "candidate-node-routes.jsonl")
    parent_route_by_node = {str(row.get("node_id")): row for row in parent_routes}
    routes = _jsonl(package_dir / "node-boundary-routes.jsonl")
    _error(errors, tuple(row.get("node_id") for row in routes) == ROUTE_NODE_IDS, "route_node_sequence_mismatch")
    _error(errors, sum(row.get("disposition") == "CANDIDATE_NEIGHBOR_FOR_EXTERNAL_REVIEW" for row in routes) == 8, "direct_neighbor_count_mismatch")
    _error(errors, sum(row.get("disposition") == "CONTEXT_ONLY_NO_DIRECT_EDGE" for row in routes) == 3, "context_route_count_mismatch")
    _error(errors, sum(row.get("disposition") == "ADOPT_AS_SINGLE_NODE_PROPOSAL" for row in routes) == 1, "proposed_route_count_mismatch")
    for row in routes:
        node_id = str(row.get("node_id"))
        _error(errors, row.get("passage_ids") == parent_route_by_node.get(node_id, {}).get("passage_ids"), f"route_parent_passages_mismatch:{node_id}")
        _error(errors, row.get("edge_status") == "NO_GRAPH_EDGE_CREATED_OR_PROPOSED_IN_THIS_PACKAGE", f"route_edge_promotion:{node_id}")
        _error(errors, row.get("external_appraisal_status") == "NOT_STARTED", f"route_appraisal_promotion:{node_id}")
        _error(errors, row.get("warrant_status") == "NO_WARRANT" and row.get("score_effect") == "NONE", f"route_warrant_or_score_effect:{node_id}")

    parent_citations = _jsonl(repo_root / RECOVERY_RELATIVE / "inherited-citations.jsonl")
    parent_citation_by_id = {str(row.get("citation_id")): row for row in parent_citations}
    citations = _jsonl(package_dir / "citation-routing.jsonl")
    _error(errors, [row.get("citation_id") for row in citations] == [f"CIT-CE-{index:03d}" for index in range(1, 21)], "citation_id_sequence_mismatch")
    for row in citations:
        citation_id = str(row.get("citation_id"))
        parent = parent_citation_by_id.get(citation_id, {})
        for key in ("citation_key", "citation", "source_id", "passage_ids"):
            _error(errors, row.get(key) == parent.get(key), f"citation_parent_mismatch:{citation_id}:{key}")
        _error(errors, row.get("routing_decision") == "CARRY_FORWARD_AS_UNAPPRAISED_READING_LIST_CANDIDATE", f"citation_routing_promotion:{citation_id}")
        _error(errors, row.get("identity_verification_status") == "NOT_REVERIFIED_IN_THIS_SLICE", f"citation_identity_promotion:{citation_id}")
        _error(errors, row.get("external_full_text_appraisal_status") == "NOT_APPRAISED", f"citation_appraisal_promotion:{citation_id}")
        _error(errors, row.get("selection_status") == "NOT_SELECTED_AS_SUPPORT", f"citation_support_promotion:{citation_id}")
        _error(errors, row.get("warrant_status") == "NO_WARRANT" and row.get("score_effect") == "NONE", f"citation_warrant_or_score_effect:{citation_id}")

    review_plan = _jsonl(package_dir / "external-review-plan.jsonl")
    _error(errors, [row.get("review_role_id") for row in review_plan] == [f"EXT-ROLE-COMPOBS-{index:02d}" for index in range(1, 9)], "review_role_sequence_mismatch")
    for row in review_plan:
        role_id = str(row.get("review_role_id"))
        _error(errors, row.get("search_status") == "NOT_STARTED", f"review_search_started:{role_id}")
        _error(errors, row.get("full_text_appraisal_status") == "NOT_STARTED", f"review_appraisal_started:{role_id}")
        _error(errors, row.get("warrant_status") == "NO_WARRANT", f"review_warrant:{role_id}")

    _error(errors, terminology.get("decision") == "DO_NOT_ADOPT_AS_CURRENT_CANONICAL_TERM", "subalgebra_term_adopted")
    _error(errors, terminology.get("preferred_term") == "equivalence groupoid as a distinguished substructure", "preferred_formal_term_mismatch")
    _error(errors, terminology.get("resolution_status") == "INTERNAL_TERMINOLOGY_DECISION_COMPLETE_EXTERNAL_FORMAL_APPRAISAL_PENDING", "terminology_resolution_status_mismatch")
    _error(errors, terminology.get("warrant_status") == "NO_WARRANT", "terminology_warrant")

    unresolved = _jsonl(package_dir / "unresolved-items.jsonl")
    observed_unresolved = {
        str(row.get("unresolved_id")): str(row.get("status")) for row in unresolved
    }
    _error(errors, observed_unresolved == UNRESOLVED_STATUSES, "unresolved_status_set_mismatch")
    for row in unresolved:
        unresolved_id = str(row.get("unresolved_id"))
        _error(errors, row.get("warrant_status") == "NO_WARRANT" and row.get("score_effect") == "NONE", f"unresolved_warrant_or_score_effect:{unresolved_id}")

    valid = not errors
    return {
        "valid": valid,
        "status": STATUS if valid else "INVALID_COMPUTATIONAL_OBSERVABILITY_NODE_ADJUDICATION",
        "errors": errors,
        "node_id": NODE_ID,
        "proposed_nodes": 1,
        "equivalence_vocabulary_entries": len(vocabulary),
        "selected_internal_anchors": len(anchors),
        "claim_boundaries": len(claim_boundaries),
        "node_route_decisions": len(routes),
        "inherited_citations_routed": len(citations),
        "external_review_roles": len(review_plan),
        "unresolved_items": len(unresolved),
        "next_gate": NEXT_GATE,
    }

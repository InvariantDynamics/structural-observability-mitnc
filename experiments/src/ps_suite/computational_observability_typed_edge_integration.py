"""Validate the computational-observability typed source-edge overlay."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator

from ps_suite.computational_observability_typed_edge_review_decision import (
    PACKAGE_RELATIVE as DECISION_PACKAGE_RELATIVE,
    validate_computational_observability_typed_edge_review_decision,
)


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-integration-v0.1"
)
PROPOSAL_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-proposals-v0.1"
)
APPRAISAL_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-external-appraisal-v0.1"
)
STATUS = "COMPOBS_TYPED_SOURCE_EDGES_INTEGRATED_NO_WARRANT"
NEXT_GATE = "BUILD_COMPOBS_1_TYPED_SOURCE_EDGE_WARRANT_REVIEW_PACKAGE"
INTEGRATION_LOCK_SHA256 = "be42119e19c562e55995dd70c337142d605949c15785169eaaeb1e8f9a2115ef"
EXPECTED_PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-review-decision-v0.1/manifest.json":
        "1305a5aa8eeca7b4412a35af604fb6ea56ed551d3c0ddb619ef242198e1d827d",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-review-decision-v0.1/decision.lock.json":
        "b369a932a55ebc1a3fcbf2b32398a710667c92605e14745ca4fc3d7c36c4ad38",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-review-decision-v0.1/decision-record.json":
        "2d81117c6ca030e56319efe29977adc69d50e7292d26f2d402727507dd24466d",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/manifest.json":
        "be5aa180ecef8c186801b952fea0cee19582e65ad5101d81e8d2f2cfa156b485",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/edge-proposals.lock.json":
        "db5e3aba9ba133db3ff65a3b92ef90c37c92109ef640136ff839e541cf305c24",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/typed-source-edge-proposals.jsonl":
        "4bd89f026ef44aca77e7cfd8ad13ff7fa4740b3adf530494256af740e1a2b9a2",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/deferred-no-edge-routes.jsonl":
        "207c5eebcb4f7df8a5a8147443459f4f0c1f2c994eec1472a1bc3dd7db069769",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/boundary-coverage.jsonl":
        "e2b0147ae68001f832c95a949985e44be6a91b3b9d50a98ce0b14f73344d5181",
    "projects/structural-observability-theory/research-monograph/computational-observability-typed-source-edge-proposals-v0.1/claim-fragments.jsonl":
        "dd8409feaee5769369738502616a9a76072375477013b41bd4fc294a508b2c07",
    "projects/structural-observability-theory/research-monograph/computational-observability-external-appraisal-v0.1/source-registry.jsonl":
        "00fe5699139667b4371debe9d29d629561c16732bb02c5d8d6ed9fc48d54b5c2",
    "projects/structural-observability-theory/research-monograph/computational-observability-external-appraisal-v0.1/full-text-source-appraisals.jsonl":
        "874c936b524c25dbc58a53be366deced59150204975decdaf3f050bbb25beb40",
    "projects/structural-observability-theory/research-monograph/computational-observability-external-appraisal-v0.1/source-excerpts.jsonl":
        "2044b08619b0ceb58ad715750461c08a288422641933627f1c0bd43c053d24fb",
}
EXPECTED_CONTENT_HASHES = {
    "README.md": "af492b6841e3649f3800c90d8577462d9a91fb524fcc7755845cdb4e9ac9b469",
    "typed-source-edge.schema.json": "7fae51bcc10de98ea646a312dd50ba67409481fd083e3972dc86dab62304b15a",
    "typed-source-edges.jsonl": "ce08e3a564a3584c7db2c9fda07660b3a7ef40159418bd95efbbe027d2db62dc",
    "deferred-no-edge-readback.jsonl": "290a929719e72752f774153f8dfa5fee79b49c2a10447efbe9ff70320dee0c1c",
    "boundary-edge-summary.jsonl": "0930c5c9db408ec7175bb1c6b8d6f980515dc39d57ca8aacbb7d2d314c876c00",
    "integration-state.json": "e6b5d2907751d672db0cdd74aa7865a1174360a9203e90d849412ff8b8066c79",
    "integration-report.md": "8c673bdd7d4516306ac0d68fb9b57a0d113808d75e03fe46c38b9d5c39c75144",
}
EXPECTED_COUNTS = {
    "review_items_resolved_by_parent": 25,
    "typed_edges": 13,
    "positive_bounded_relations": 7,
    "non_positive_boundary_relations": 6,
    "distinct_active_external_sources": 13,
    "claim_fragments": 13,
    "preserved_deferred_no_edge_routes": 12,
    "boundaries_with_typed_edges": 8,
    "boundaries_without_external_edge": 1,
    "edge_warrants": 0,
    "node_warrant_changes": 0,
    "graph_mutations": 0,
    "score_changes": 0,
    "brittleness_recalculations": 0,
    "fault_status_changes": 0,
    "fault_closures": 0,
}
EXPECTED_AUTHORITY = {
    "human_edge_review_completed_by_parent": True,
    "typed_edge_integration_executed": True,
    "typed_source_edges_created": True,
    "integration_is_overlay_only": True,
    "external_source_warrants_granted": False,
    "edge_warrants_created": False,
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
EXPECTED_EDGE_AUTHORITY = {
    "typed_edge_created": True,
    "external_source_warrant_granted": False,
    "edge_warrant_created": False,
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
POSITIVE_CLASSES = {
    "BOUNDED_FORMAL_PRECEDENT",
    "BOUNDED_METHOD_SUPPORT",
    "BOUNDED_ENGINEERING_PRECEDENT",
}
BOUNDARY_CLASSES = {
    "BOUNDARY_OR_LIMITATION",
    "RIVAL_OR_NULL_BOUNDARY",
    "BACKGROUND_CONTEXT_BOUNDARY",
}
EXPECTED_EDGE_IDS = {f"COMPOBS-TYPED-EDGE-{index:04d}" for index in range(1, 14)}
EXPECTED_DEFERRED_IDS = {f"COMPOBS-NOEDGE-{index:04d}" for index in range(1, 13)}
PROHIBITED_PATHS = {
    "edge-warrants.jsonl",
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


def _source_identity(source: Mapping[str, Any]) -> dict[str, Any]:
    return {
        "citation": source.get("citation"),
        "doi": source.get("doi"),
        "landing_page_url": source.get("landing_page_url"),
        "full_text_url": source.get("full_text_url"),
        "full_text_access": source.get("full_text_access"),
        "full_text_sha256": source.get("full_text_sha256"),
    }


def validate_computational_observability_typed_edge_integration(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate exact accepted relations while withholding every later gate."""

    errors: list[str] = []
    required = set(EXPECTED_CONTENT_HASHES) | {"manifest.json", "integration.lock.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    if errors:
        return {"valid": False, "status": "INVALID_COMPOBS_TYPED_EDGE_INTEGRATION", "errors": errors}

    lock = _object(package_dir / "integration.lock.json")
    manifest = _object(package_dir / "manifest.json")
    state = _object(package_dir / "integration-state.json")
    schema = _object(package_dir / "typed-source-edge.schema.json")
    edges = _jsonl(package_dir / "typed-source-edges.jsonl")
    deferred = _jsonl(package_dir / "deferred-no-edge-readback.jsonl")
    summaries = _jsonl(package_dir / "boundary-edge-summary.jsonl")

    _error(errors, sha256_file(package_dir / "integration.lock.json") == INTEGRATION_LOCK_SHA256, "unexpected_integration_lock_hash")
    _error(errors, lock.get("locked") is True, "integration_not_locked")
    _error(errors, lock.get("status") == STATUS and state.get("status") == STATUS and manifest.get("status") == STATUS, "status_mismatch")
    _error(errors, lock.get("next_gate") == NEXT_GATE and state.get("next_gate") == NEXT_GATE and manifest.get("next_gate") == NEXT_GATE, "next_gate_mismatch")
    _error(errors, lock.get("manifest_sha256") == sha256_file(package_dir / "manifest.json"), "manifest_hash_mismatch")
    _error(errors, dict(_mapping(lock.get("integration_files_sha256"))) == EXPECTED_CONTENT_HASHES, "integration_file_roster_mismatch")
    _error(errors, dict(_mapping(manifest.get("files"))) == EXPECTED_CONTENT_HASHES, "manifest_file_roster_mismatch")
    for name, expected in EXPECTED_CONTENT_HASHES.items():
        _error(errors, sha256_file(package_dir / name) == expected, f"locked_integration_hash_mismatch:{name}")

    for name, obj in (("lock", lock), ("manifest", manifest)):
        _error(errors, dict(_mapping(obj.get("parent_hashes"))) == EXPECTED_PARENT_HASHES, f"parent_roster_mismatch:{name}")
    for relative, expected in EXPECTED_PARENT_HASHES.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_hash_mismatch:{relative}")

    decision_result = validate_computational_observability_typed_edge_review_decision(
        repo_root / DECISION_PACKAGE_RELATIVE,
        repo_root,
    )
    _error(
        errors,
        decision_result.get("valid") is True
        and _mapping(decision_result.get("counts")).get("accepted_active_proposals") == 13
        and _mapping(decision_result.get("counts")).get("accepted_deferred_no_edge_routes") == 12,
        "accepted_review_decision_invalid",
    )

    try:
        Draft202012Validator.check_schema(schema)
    except Exception:
        errors.append("invalid_typed_source_edge_schema")
    edge_validator = Draft202012Validator(schema)
    for edge in edges:
        edge_id = str(edge.get("edge_id"))
        _error(errors, not list(edge_validator.iter_errors(edge)), f"typed_edge_schema_invalid:{edge_id}")

    proposal_root = repo_root / PROPOSAL_PACKAGE_RELATIVE
    appraisal_root = repo_root / APPRAISAL_PACKAGE_RELATIVE
    decision_record = _object(repo_root / DECISION_PACKAGE_RELATIVE / "decision-record.json")
    decisions = {
        item["review_item_id"]: item
        for item in decision_record.get("items", [])
        if isinstance(item, Mapping)
    }
    proposals = {item["proposal_id"]: item for item in _jsonl(proposal_root / "typed-source-edge-proposals.jsonl")}
    deferred_parents = {item["deferred_id"]: item for item in _jsonl(proposal_root / "deferred-no-edge-routes.jsonl")}
    coverage = {item["boundary_id"]: item for item in _jsonl(proposal_root / "boundary-coverage.jsonl")}
    sources = {item["source_id"]: item for item in _jsonl(appraisal_root / "source-registry.jsonl")}
    appraisals = {item["source_id"]: item for item in _jsonl(appraisal_root / "full-text-source-appraisals.jsonl")}

    edge_ids = {str(edge.get("edge_id")) for edge in edges}
    _error(errors, len(edges) == 13 and edge_ids == EXPECTED_EDGE_IDS, "typed_edge_identity_roster_mismatch")
    _error(errors, len({edge.get("proposal_id") for edge in edges}) == 13, "proposal_edge_not_one_to_one")
    _error(errors, len({edge.get("external_source_id") for edge in edges}) == 13, "source_edge_not_one_to_one")
    for edge in edges:
        edge_id = str(edge.get("edge_id"))
        proposal = proposals.get(str(edge.get("proposal_id")), {})
        review = decisions.get(str(edge.get("review_item_id")), {})
        source = sources.get(str(edge.get("external_source_id")), {})
        appraisal = appraisals.get(str(edge.get("external_source_id")), {})
        expected_fields = {
            "proposal_id": proposal.get("proposal_id"),
            "review_item_id": proposal.get("review_item_id"),
            "node_id": proposal.get("node_id"),
            "boundary_id": proposal.get("boundary_id"),
            "claim_fragment_id": proposal.get("claim_fragment_id"),
            "claim_fragment_text": proposal.get("claim_fragment_text"),
            "vocabulary_ids": proposal.get("vocabulary_ids"),
            "external_source_id": proposal.get("external_source_id"),
            "source_excerpt_id": proposal.get("source_excerpt_id"),
            "source_locator": proposal.get("source_locator"),
            "relation_type": proposal.get("proposed_relation_type"),
            "polarity": proposal.get("polarity"),
            "positive_support": proposal.get("positive_support"),
            "scope_statement": proposal.get("scope_statement"),
            "limitation": proposal.get("limitation"),
            "prohibited_inferences": proposal.get("prohibited_inferences"),
            "rejection_conditions": proposal.get("rejection_conditions"),
            "internal_anchor_ids": proposal.get("internal_anchor_ids"),
        }
        _error(errors, bool(proposal), f"missing_proposal_binding:{edge_id}")
        for key, expected in expected_fields.items():
            _error(errors, edge.get(key) == expected, f"proposal_field_mismatch:{edge_id}:{key}")
        _error(
            errors,
            review.get("disposition") == "ACCEPT_PROPOSED"
            and review.get("accepted_relation_type") == edge.get("relation_type")
            and review.get("accepted_polarity") == edge.get("polarity"),
            f"review_binding_mismatch:{edge_id}",
        )
        _error(errors, edge.get("source_identity") == _source_identity(source), f"source_identity_mismatch:{edge_id}")
        _error(errors, edge.get("source_appraisal_decision") == appraisal.get("decision"), f"source_appraisal_mismatch:{edge_id}")
        relation = edge.get("relation_type")
        expected_positive = relation in POSITIVE_CLASSES
        _error(errors, relation in POSITIVE_CLASSES | BOUNDARY_CLASSES, f"unknown_relation:{edge_id}")
        _error(errors, edge.get("positive_support") is expected_positive, f"positive_support_mismatch:{edge_id}")
        _error(errors, edge.get("polarity") == ("POSITIVE_BOUNDED" if expected_positive else "NON_POSITIVE_BOUNDARY"), f"polarity_mismatch:{edge_id}")
        _error(errors, edge.get("warrant_status") == "NO_WARRANT_EDGE_TYPED_ONLY", f"warrant_inflation:{edge_id}")
        _error(errors, edge.get("full_node_claim_supported") is False, f"full_node_claim_promotion:{edge_id}")
        _error(errors, edge.get("authority_boundary") == EXPECTED_EDGE_AUTHORITY, f"edge_authority_mismatch:{edge_id}")

    deferred_ids = {str(item.get("deferred_id")) for item in deferred}
    _error(errors, len(deferred) == 12 and deferred_ids == EXPECTED_DEFERRED_IDS, "deferred_identity_roster_mismatch")
    for item in deferred:
        deferred_id = str(item.get("deferred_id"))
        parent = deferred_parents.get(deferred_id, {})
        review = decisions.get(str(item.get("review_item_id")), {})
        source = sources.get(str(item.get("external_source_id")), {})
        _error(
            errors,
            item.get("review_item_id") == parent.get("review_item_id")
            and item.get("node_id") == parent.get("node_id")
            and item.get("external_source_id") == parent.get("external_source_id")
            and item.get("reason") == parent.get("reason")
            and item.get("future_activation_condition") == parent.get("future_activation_condition"),
            f"deferred_parent_binding_mismatch:{deferred_id}",
        )
        _error(errors, item.get("source_identity") == _source_identity(source), f"deferred_source_identity_mismatch:{deferred_id}")
        _error(
            errors,
            review.get("disposition") == "ACCEPT_PROPOSED"
            and review.get("accepted_outcome") == "DEFERRED_NO_EDGE"
            and item.get("disposition") == "DEFERRED_NO_EDGE"
            and item.get("edge_created") is False
            and item.get("warrant_status") == "NO_WARRANT"
            and item.get("node_warrant_changed") is False,
            f"deferred_promotion:{deferred_id}",
        )

    summary_by_boundary = {str(item.get("boundary_id")): item for item in summaries}
    _error(errors, len(summaries) == 9 and set(summary_by_boundary) == set(coverage), "boundary_summary_roster_mismatch")
    for boundary_id, summary in summary_by_boundary.items():
        parent = coverage.get(boundary_id, {})
        boundary_edges = [edge for edge in edges if edge.get("boundary_id") == boundary_id]
        _error(
            errors,
            summary.get("node_id") == parent.get("node_id")
            and summary.get("parent_formulation") == parent.get("parent_formulation")
            and summary.get("parent_decision") == parent.get("parent_decision")
            and set(summary.get("typed_edge_ids", [])) == {edge.get("edge_id") for edge in boundary_edges}
            and summary.get("typed_edge_count") == len(boundary_edges)
            and summary.get("positive_bounded_edge_count") == sum(edge.get("polarity") == "POSITIVE_BOUNDED" for edge in boundary_edges)
            and summary.get("non_positive_boundary_edge_count") == sum(edge.get("polarity") == "NON_POSITIVE_BOUNDARY" for edge in boundary_edges)
            and summary.get("warrant_status") == "NO_WARRANT"
            and summary.get("node_warrant_changed") is False
            and summary.get("claim_graph_modified") is False,
            f"boundary_summary_mismatch:{boundary_id}",
        )
        expected_status = "TYPED_EDGE_OVERLAY_PRESENT_NO_WARRANT" if boundary_edges else "PRESERVED_INTERNAL_BOUNDARY_NO_EXTERNAL_EDGE"
        _error(errors, summary.get("coverage_status") == expected_status, f"boundary_status_mismatch:{boundary_id}")
    _error(errors, summary_by_boundary.get("CB-COMPOBS-009", {}).get("typed_edge_count") == 0, "cb_compobs_009_edge_created")

    for name, obj in (("lock", lock), ("manifest", manifest), ("state", state)):
        _error(errors, dict(_mapping(obj.get("counts"))) == EXPECTED_COUNTS, f"counts_mismatch:{name}")
        _error(errors, dict(_mapping(obj.get("authority"))) == EXPECTED_AUTHORITY, f"authority_mismatch:{name}")
    _error(errors, set(lock.get("typed_edge_ids", [])) == EXPECTED_EDGE_IDS, "lock_edge_roster_mismatch")
    _error(errors, set(lock.get("deferred_no_edge_ids", [])) == EXPECTED_DEFERRED_IDS, "lock_deferred_roster_mismatch")

    for name in sorted(PROHIBITED_PATHS):
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")

    return {
        "valid": not errors,
        "status": STATUS if not errors else "INVALID_COMPOBS_TYPED_EDGE_INTEGRATION",
        "errors": sorted(set(errors)),
        "next_gate": NEXT_GATE,
        "counts": EXPECTED_COUNTS,
        "typed_edge_count": len(edges),
        "positive_bounded_relation_count": sum(edge.get("polarity") == "POSITIVE_BOUNDED" for edge in edges),
        "non_positive_boundary_relation_count": sum(edge.get("polarity") == "NON_POSITIVE_BOUNDARY" for edge in edges),
        "deferred_no_edge_count": len(deferred),
        "edge_warrant_count": 0,
        "node_warrant_change_count": 0,
        "claim_graph_modified": False,
        "brittleness_recalculated": False,
        "fault_status_change_count": 0,
    }

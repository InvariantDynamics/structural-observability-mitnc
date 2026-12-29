"""Validate the accepted MOF-1 / MOF-2 / MOF-3 typed source-edge overlay."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator

from ps_suite.critical_band_mof123_typed_edge_review_decision import (
    PACKAGE_RELATIVE as DECISION_PACKAGE_RELATIVE,
    validate_critical_band_mof123_typed_edge_review_decision,
)


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-integration-mof-1-mof-2-mof-3-v0.1"
)
PROPOSAL_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1"
)
APPRAISAL_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1"
)
STATUS = "MOF123_TYPED_SOURCE_EDGES_INTEGRATED_NO_WARRANT"
NEXT_GATE = "BUILD_MOF_1_MOF_2_MOF_3_TYPED_SOURCE_EDGE_WARRANT_REVIEW_PACKAGE"

EXPECTED_PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-review-decision-mof-1-mof-2-mof-3-v0.1/manifest.json":
        "74334d81b7163519f755282c63c8b8cc9979acecbb96a9aab836222c12f77278",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-review-decision-mof-1-mof-2-mof-3-v0.1/decision.lock.json":
        "7205664a2c741c0540d2f3d96c1c27c6d0798712b81e9fdd8d8655cb8b5c8abb",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-review-decision-mof-1-mof-2-mof-3-v0.1/decision-record.json":
        "65243a1532ec3d30d81a0e15571b34c9edda741df9f10389ba72f6d1ddc9ce16",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/manifest.json":
        "5bdac5a005ab8c1d2595e8326bcf82d7c07545fe20da91ce4e7d97688d2cd9fb",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/edge-proposals.lock.json":
        "376a47549dd3d2c20870e50657fc530189439f7c223f8a34e5615cb7d85091d0",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/typed-source-edge-proposals.jsonl":
        "8cf5f37cea7ed7bedf2aa5334200549fec22fc00bed49e1692ae9040b45b7ae2",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/deferred-no-edge-routes.jsonl":
        "9c8948c2d46284b924e0739f9bbb08e977baab56a2d2248bc9ebb432fad435b8",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/claim-fragments.jsonl":
        "020c90d5b1d3c6e88f24b0bf3600aec3430ca52b230fbc433a5266588090ad71",
    "projects/structural-observability-theory/research-monograph/critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1/fault-routing-readback.jsonl":
        "9684ad079b73df0c2a7e7dc721a2a334090f5e46f4cd31a026b4332045a19cb2",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1/manifest.json":
        "1a23de24f0a483ed4b1d9c2babde8d5ff97e749ea6c6e847adf4c8ba2330fd6d",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1/appraisal.lock.json":
        "2c57cda093483cc2ffdee4380fa1b89353336135228d9456b8138b8e96b13629",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1/discovered-source-registry.jsonl":
        "454317f0c675cf0c28c33a1ccf0f86eb0a0a5ea5991db6b43e9851736855eb62",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1/full-text-source-appraisals.jsonl":
        "28858423ae13191ccb9af711e07380002a418ec66b3352ca36db599b057d1b2d",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1/source-excerpts.jsonl":
        "25f06d582ba83e7747b4e440dd8d1d9af6a806ab316301eb530495eb2a8b4a1f",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1/reading-list.jsonl":
        "525e31fd1589912c824bb4be0aba475923453b528d6d20187747c8314b3c027d",
}

EXPECTED_CONTENT_HASHES = {
    "README.md": "4a27deb400dbe7bbd73ea53afa89361af899afbcd9146b833c06bca9520a5229",
    "integration-report.md": "a5c38f32a5b5a5b388fbd5f7fc2b34ce0b9690458b5190c78e116f8f9f1d0d83",
    "typed-source-edge.schema.json": "1b702ae4955202ba34361f767fdd93ed2457468401a1991e5fb72e10bfa01b88",
    "typed-source-edges.jsonl": "c58bb12e6a3cbe8304ac37a5fa51578bab4e8c75bce96da734ff751489a95339",
    "deferred-no-edge-readback.jsonl": "5187de54afe640c4f254df85982737519b2582f243815b2948dee0d403127023",
    "claim-edge-summary.jsonl": "a7a34b87baa6ef4c21338c161fafd411fc953522ca91b2e553cf1542b5e6bfb2",
    "fault-routing-readback.jsonl": "e8cbf89dadd185adf2e038c27aafcc0f43d7b7c4e7e388e5585df2e2f08f77c5",
    "integration-state.json": "94590533e2461eed63ffcf65b03e7f0b2192e26b9c6968ee83a79ccfeb1a3457",
}

EXPECTED_COUNTS = {
    "selected_nodes": 3,
    "review_items_resolved_by_parent": 14,
    "typed_edges": 11,
    "positive_bounded_relations": 9,
    "non_positive_boundary_relations": 2,
    "distinct_active_external_sources": 9,
    "claim_fragments": 11,
    "preserved_deferred_no_edge_routes": 3,
    "edge_warrants": 0,
    "node_warrant_changes": 0,
    "node_status_changes": 0,
    "graph_mutations": 0,
    "score_changes": 0,
    "brittleness_recalculations": 0,
    "fault_status_changes": 0,
    "fault_closures": 0,
}

EXPECTED_NODE_STATUSES = {
    "MOF-1": "E0_DEFINITION_FULL_TYPED_RELATION_UNSUPPORTED",
    "MOF-2": "E0_MULTIPLE_DISTANCE_CONSTRUCTIONS_NOT_PROVEN_EQUIVALENT",
    "MOF-3": "GENERAL_CLAIM_E0_INTERNAL_E2_PROXY_LINK_UNRESOLVED",
}

EXPECTED_AUTHORITY = {
    "human_edge_review_completed_by_parent": True,
    "all_review_items_accepted_by_parent": True,
    "typed_edge_integration_executed": True,
    "typed_source_edges_created": True,
    "integration_is_overlay_only": True,
    "external_source_warrants_granted": False,
    "edge_warrants_created": False,
    "full_node_claim_supported": False,
    "node_warrants_changed": False,
    "node_statuses_changed": False,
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
    "node_status_changed": False,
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
    "BOUNDED_ARCHITECTURE_PRECEDENT",
    "BOUNDED_CONCEPTUAL_PRECEDENT",
    "BOUNDED_METHOD_SUPPORT",
    "BOUNDED_EMPIRICAL_PRECEDENT",
}
BOUNDARY_CLASSES = {"BOUNDARY_OR_LIMITATION"}
EXPECTED_EDGE_IDS = {f"MOF123-TYPED-EDGE-{index:04d}" for index in range(1, 12)}
EXPECTED_DEFERRED_IDS = {f"MOF123-NOEDGE-{index:04d}" for index in range(1, 4)}
PROHIBITED_PATHS = {
    "edge-warrants.jsonl", "external-source-warrants.jsonl", "node-warrants.jsonl",
    "node-status-changes.jsonl", "claim-graph-mutation.json", "score-changes.jsonl",
    "brittleness-recalculation.json", "fault-status-changes.jsonl", "fault-closures.jsonl",
    "monograph-patch.md", "publication-package.json",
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
        key: source.get(key)
        for key in (
            "title", "authors", "year", "venue", "doi", "landing_page_url",
            "full_text_url", "full_text_sha256", "full_text_format",
        )
    }


def validate_critical_band_mof123_typed_edge_integration(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate exact accepted relations while withholding every later gate."""

    errors: list[str] = []
    required = set(EXPECTED_CONTENT_HASHES) | {"manifest.json", "integration.lock.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    actual = {path.name for path in package_dir.iterdir() if path.is_file()} if package_dir.is_dir() else set()
    _error(errors, actual == required, "package_file_roster_mismatch")
    if any(error.startswith("missing_file:") for error in errors):
        return {"valid": False, "status": "INVALID_MOF123_TYPED_EDGE_INTEGRATION", "errors": errors}

    manifest = _object(package_dir / "manifest.json")
    lock = _object(package_dir / "integration.lock.json")
    state = _object(package_dir / "integration-state.json")
    schema = _object(package_dir / "typed-source-edge.schema.json")
    edges = _jsonl(package_dir / "typed-source-edges.jsonl")
    deferred = _jsonl(package_dir / "deferred-no-edge-readback.jsonl")
    summaries = _jsonl(package_dir / "claim-edge-summary.jsonl")
    faults = _jsonl(package_dir / "fault-routing-readback.jsonl")

    for name, obj in (("manifest", manifest), ("lock", lock), ("state", state)):
        _error(errors, obj.get("status") == STATUS, f"status_mismatch:{name}")
        _error(errors, obj.get("next_gate") == NEXT_GATE, f"next_gate_mismatch:{name}")
        _error(errors, dict(_mapping(obj.get("counts"))) == EXPECTED_COUNTS, f"counts_mismatch:{name}")
        _error(errors, dict(_mapping(obj.get("node_statuses"))) == EXPECTED_NODE_STATUSES, f"node_status_mismatch:{name}")
        _error(errors, dict(_mapping(obj.get("authority"))) == EXPECTED_AUTHORITY, f"authority_mismatch:{name}")
    _error(errors, state.get("fault_mapping_status") == "NO_DIRECT_FAULT_BINDING_IDENTIFIED", "fault_binding_inflation")
    _error(errors, lock.get("locked") is True, "integration_not_locked")
    _error(errors, lock.get("manifest_sha256") == sha256_file(package_dir / "manifest.json"), "manifest_hash_mismatch")
    _error(errors, dict(_mapping(manifest.get("files"))) == EXPECTED_CONTENT_HASHES, "manifest_file_roster_mismatch")
    _error(errors, dict(_mapping(lock.get("integration_files_sha256"))) == EXPECTED_CONTENT_HASHES, "lock_file_roster_mismatch")
    for name, expected in EXPECTED_CONTENT_HASHES.items():
        _error(errors, sha256_file(package_dir / name) == expected, f"locked_integration_hash_mismatch:{name}")

    for name, obj in (("manifest", manifest), ("lock", lock)):
        _error(errors, dict(_mapping(obj.get("parent_hashes"))) == EXPECTED_PARENT_HASHES, f"parent_roster_mismatch:{name}")
    for relative, expected in EXPECTED_PARENT_HASHES.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_hash_mismatch:{relative}")

    decision_result = validate_critical_band_mof123_typed_edge_review_decision(
        repo_root / DECISION_PACKAGE_RELATIVE,
        repo_root,
    )
    _error(
        errors,
        decision_result.get("valid") is True
        and _mapping(decision_result.get("counts")).get("accepted_active_proposals") == 11
        and _mapping(decision_result.get("counts")).get("accepted_deferred_no_edge_routes") == 3,
        "accepted_review_decision_invalid",
    )

    try:
        Draft202012Validator.check_schema(schema)
    except Exception:
        errors.append("invalid_typed_source_edge_schema")
    validator = Draft202012Validator(schema)
    for edge in edges:
        _error(errors, not list(validator.iter_errors(edge)), f"typed_edge_schema_invalid:{edge.get('edge_id')}")

    proposal_root = repo_root / PROPOSAL_PACKAGE_RELATIVE
    appraisal_root = repo_root / APPRAISAL_PACKAGE_RELATIVE
    decision_record = _object(repo_root / DECISION_PACKAGE_RELATIVE / "decision-record.json")
    decisions = {item["review_item_id"]: item for item in decision_record["items"]}
    proposals = {item["proposal_id"]: item for item in _jsonl(proposal_root / "typed-source-edge-proposals.jsonl")}
    parent_deferred = {item["deferred_id"]: item for item in _jsonl(proposal_root / "deferred-no-edge-routes.jsonl")}
    fragments = {item["claim_fragment_id"]: item for item in _jsonl(proposal_root / "claim-fragments.jsonl")}
    sources = {item["source_id"]: item for item in _jsonl(appraisal_root / "discovered-source-registry.jsonl")}
    appraisals = {
        (item["source_id"], item["node_id"]): item
        for item in _jsonl(appraisal_root / "full-text-source-appraisals.jsonl")
    }
    excerpts = {item["excerpt_id"]: item for item in _jsonl(appraisal_root / "source-excerpts.jsonl")}
    reading = _jsonl(appraisal_root / "reading-list.jsonl")

    _error(errors, len(edges) == 11 and {edge.get("edge_id") for edge in edges} == EXPECTED_EDGE_IDS, "typed_edge_identity_roster_mismatch")
    _error(errors, len({edge.get("proposal_id") for edge in edges}) == 11, "proposal_edge_not_one_to_one")
    _error(errors, len({edge.get("claim_fragment_id") for edge in edges}) == 11, "fragment_edge_not_one_to_one")
    _error(errors, len({edge.get("external_source_id") for edge in edges}) == 9, "active_source_count_mismatch")
    for edge in edges:
        edge_id = str(edge.get("edge_id"))
        proposal = proposals.get(str(edge.get("proposal_id")), {})
        review = decisions.get(str(edge.get("review_item_id")), {})
        fragment = fragments.get(str(edge.get("claim_fragment_id")), {})
        source = sources.get(str(edge.get("external_source_id")), {})
        appraisal = appraisals.get((str(edge.get("external_source_id")), str(edge.get("node_id"))), {})
        excerpt = excerpts.get(str(edge.get("source_excerpt_id")), {})
        expected_fields = {
            "proposal_id": proposal.get("proposal_id"),
            "review_item_id": proposal.get("review_item_id"),
            "node_id": proposal.get("node_id"),
            "claim_fragment_id": proposal.get("claim_fragment_id"),
            "claim_fragment_text": proposal.get("claim_fragment_text"),
            "excluded_scope": fragment.get("excluded_scope"),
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
        expected_appraisal = {
            key: appraisal.get(key)
            for key in ("appraisal_id", "node_id", "fit_class", "full_text_status", "decision")
        }
        expected_excerpt = {
            key: excerpt.get(key)
            for key in ("excerpt_id", "locator", "short_verbatim_anchor", "purpose")
        }
        _error(errors, edge.get("source_appraisal_binding") == expected_appraisal, f"source_appraisal_mismatch:{edge_id}")
        _error(errors, edge.get("source_excerpt_binding") == expected_excerpt, f"source_excerpt_mismatch:{edge_id}")
        relation = edge.get("relation_type")
        expected_positive = relation in POSITIVE_CLASSES
        _error(errors, relation in POSITIVE_CLASSES | BOUNDARY_CLASSES, f"unknown_relation:{edge_id}")
        _error(errors, edge.get("positive_support") is expected_positive, f"positive_support_mismatch:{edge_id}")
        _error(errors, edge.get("polarity") == ("POSITIVE_BOUNDED" if expected_positive else "NON_POSITIVE_BOUNDARY"), f"polarity_mismatch:{edge_id}")
        _error(errors, edge.get("warrant_status") == "NO_WARRANT_EDGE_TYPED_ONLY", f"warrant_inflation:{edge_id}")
        _error(errors, edge.get("full_node_claim_supported") is False, f"full_node_claim_promotion:{edge_id}")
        _error(errors, edge.get("authority_boundary") == EXPECTED_EDGE_AUTHORITY, f"edge_authority_mismatch:{edge_id}")

    _error(errors, len(deferred) == 3 and {item.get("deferred_id") for item in deferred} == EXPECTED_DEFERRED_IDS, "deferred_identity_roster_mismatch")
    active_source_ids = {str(edge.get("external_source_id")) for edge in edges}
    for item in deferred:
        deferred_id = str(item.get("deferred_id"))
        parent = parent_deferred.get(deferred_id, {})
        review = decisions.get(str(item.get("review_item_id")), {})
        source = sources.get(str(item.get("external_source_id")), {})
        reading_rows = [
            row for row in reading
            if row.get("source_id") == item.get("external_source_id") and row.get("node_id") == item.get("node_id")
        ]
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
        _error(errors, len(reading_rows) == 1 and item.get("reading_list_binding") == reading_rows[0], f"deferred_reading_binding_mismatch:{deferred_id}")
        _error(errors, item.get("external_source_id") not in active_source_ids, f"deferred_source_promoted:{deferred_id}")
        _error(
            errors,
            review.get("disposition") == "ACCEPT_PROPOSED"
            and review.get("accepted_outcome") == "DEFERRED_NO_EDGE"
            and item.get("integration_readback_status") == "PRESERVED_DEFERRED_NO_EDGE"
            and item.get("typed_edge_created") is False
            and item.get("edge_warrant_created") is False
            and item.get("node_warrant_changed") is False,
            f"deferred_promotion:{deferred_id}",
        )

    summary_by_edge = {str(item.get("typed_edge_id")): item for item in summaries}
    _error(errors, len(summaries) == 11 and set(summary_by_edge) == EXPECTED_EDGE_IDS, "claim_summary_roster_mismatch")
    for edge in edges:
        summary = summary_by_edge.get(str(edge.get("edge_id")), {})
        _error(
            errors,
            summary.get("claim_fragment_id") == edge.get("claim_fragment_id")
            and summary.get("node_id") == edge.get("node_id")
            and summary.get("external_source_id") == edge.get("external_source_id")
            and summary.get("relation_type") == edge.get("relation_type")
            and summary.get("polarity") == edge.get("polarity")
            and summary.get("positive_support") == edge.get("positive_support")
            and summary.get("claim_warrant_status") == "NO_WARRANT"
            and summary.get("full_node_claim_supported") is False
            and summary.get("node_warrant_changed") is False
            and summary.get("node_status_changed") is False,
            f"claim_summary_mismatch:{edge.get('edge_id')}",
        )

    _error(errors, len(faults) == 1, "fault_readback_roster_mismatch")
    if faults:
        fault = faults[0]
        _error(errors, fault.get("fault_mapping_status") == "NO_DIRECT_FAULT_BINDING_IDENTIFIED", "direct_fault_binding_inferred")
        _error(errors, {item.get("fault_id") for item in fault.get("nearest_related_faults_not_bound", [])} == {"F06", "F10", "F28", "F29"}, "adjacent_fault_roster_mismatch")
        _error(errors, fault.get("typed_edges_created") == 11 and fault.get("edge_warrants_created") == 0, "fault_edge_count_mismatch")
        for key in ("node_warrant_changed", "brittleness_recalculated", "fault_status_changed", "fault_closed"):
            _error(errors, fault.get(key) is False, f"fault_authority_inflation:{key}")

    _error(errors, set(lock.get("typed_edge_ids", [])) == EXPECTED_EDGE_IDS, "lock_edge_roster_mismatch")
    _error(errors, set(lock.get("deferred_no_edge_ids", [])) == EXPECTED_DEFERRED_IDS, "lock_deferred_roster_mismatch")
    for name in sorted(PROHIBITED_PATHS):
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")

    return {
        "valid": not errors,
        "status": STATUS if not errors else "INVALID_MOF123_TYPED_EDGE_INTEGRATION",
        "errors": sorted(set(errors)),
        "next_gate": NEXT_GATE,
        "counts": EXPECTED_COUNTS,
        "node_statuses": EXPECTED_NODE_STATUSES,
        "typed_edge_count": len(edges),
        "positive_bounded_relation_count": sum(edge.get("polarity") == "POSITIVE_BOUNDED" for edge in edges),
        "non_positive_boundary_relation_count": sum(edge.get("polarity") == "NON_POSITIVE_BOUNDARY" for edge in edges),
        "deferred_no_edge_count": len(deferred),
        "edge_warrant_count": 0,
        "node_warrant_change_count": 0,
        "node_status_change_count": 0,
        "claim_graph_modified": False,
        "brittleness_recalculated": False,
        "fault_status_change_count": 0,
    }

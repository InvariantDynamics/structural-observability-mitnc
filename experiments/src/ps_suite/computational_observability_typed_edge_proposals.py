"""Fail-closed validation for computational-observability edge proposals."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-proposals-v0.1"
)
STATUS = "TYPED_SOURCE_EDGE_PROPOSALS_COMPLETE_HUMAN_REVIEW_NOT_STARTED"
NEXT_GATE = "HUMAN_COMPOBS_1_TYPED_SOURCE_EDGE_REVIEW_DECISION"
PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/computational-observability-external-appraisal-v0.1/manifest.json":
        "d57809a532d07224d98ec8e2231ec09d99623bca844f42d1fda7a982d4fc86cf",
    "projects/structural-observability-theory/research-monograph/computational-observability-external-appraisal-v0.1/appraisal.lock.json":
        "a60fcaec2bbffbaaf310ec00b18dec0b4576497c8df02516cd126ab8823e232e",
    "projects/structural-observability-theory/research-monograph/computational-observability-external-appraisal-v0.1/claim-boundaries-readback.jsonl":
        "ea5c22f4d1f41d65fb76d7d54d3592edc2bd8b581010b59fb2690dee60084338",
    "projects/structural-observability-theory/research-monograph/computational-observability-external-appraisal-v0.1/source-registry.jsonl":
        "00fe5699139667b4371debe9d29d629561c16732bb02c5d8d6ed9fc48d54b5c2",
    "projects/structural-observability-theory/research-monograph/computational-observability-external-appraisal-v0.1/full-text-source-appraisals.jsonl":
        "874c936b524c25dbc58a53be366deced59150204975decdaf3f050bbb25beb40",
    "projects/structural-observability-theory/research-monograph/computational-observability-external-appraisal-v0.1/source-excerpts.jsonl":
        "2044b08619b0ceb58ad715750461c08a288422641933627f1c0bd43c053d24fb",
    "projects/structural-observability-theory/research-monograph/computational-observability-node-adjudication-v0.1/exact-anchor-selection.jsonl":
        "b53424018d8ed531e6e39b53eaacbdf8b7caee4d3cb22de000860a31dfaaa991",
    "projects/structural-observability-theory/research-monograph/computational-observability-node-adjudication-v0.1/equivalence-vocabulary-decisions.jsonl":
        "054bc2d009820e0f4a489d4ac5d7fb44f58ea458ef9daba74ccdcbfe12134ca2",
    "projects/structural-observability-theory/research-monograph/computational-observability-node-adjudication-v0.1/proposed-node.json":
        "bd3e710131b656830b39663f99384135fccc629392258680c0bc5c1f261df66c",
}
CONTENT_FILES = {
    "README.md",
    "boundary-coverage.jsonl",
    "claim-boundaries-readback.jsonl",
    "claim-fragments.jsonl",
    "decision-record.template.json",
    "deferred-no-edge-routes.jsonl",
    "edge-proposal-contract.json",
    "edge-proposal-state.json",
    "proposal-report.md",
    "review-checklist.md",
    "review-items.jsonl",
    "source-appraisal-readback.jsonl",
    "typed-source-edge-proposals.jsonl",
}
EXPECTED_COUNTS = {
    "selected_nodes": 1,
    "claim_boundaries_read_back": 9,
    "claim_fragments": 13,
    "active_edge_proposals": 13,
    "positive_bounded_proposals": 7,
    "non_positive_boundary_proposals": 6,
    "deferred_no_edge_routes": 12,
    "review_items": 25,
    "pending_review_items": 25,
    "appraised_source_readbacks": 25,
    "boundaries_with_active_proposals": 8,
    "boundaries_without_active_proposals": 1,
    "typed_edges": 0,
    "edge_warrants": 0,
    "node_warrant_changes": 0,
    "graph_mutations": 0,
    "score_changes": 0,
    "brittleness_recalculations": 0,
    "fault_status_changes": 0,
    "fault_closures": 0,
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
EXPECTED_ACTIVE_SOURCES = {
    "EXT-COMPOBS-XU-ETAL-2020",
    "EXT-COMPOBS-SHALIZI-CRUTCHFIELD-2001",
    "EXT-COMPOBS-WOLPERT-MACREADY-1997",
    "EXT-COMPOBS-WOLFRAM-2002",
    "EXT-COMPOBS-BRUNTON-ETAL-2016",
    "EXT-COMPOBS-DUBOIS-ETAL-2020",
    "EXT-COMPOBS-BENNETT-1988",
    "EXT-COMPOBS-ISRAELI-GOLDENFELD-2006",
    "EXT-COMPOBS-KEMENY-SNELL-1960",
    "EXT-COMPOBS-SIMITSES-1998",
    "EXT-COMPOBS-GIRARD-PAPPAS-2011",
    "EXT-COMPOBS-WEINSTEIN-1996",
    "EXT-COMPOBS-DWORK-ETAL-2015",
}
EXPECTED_DEFERRED_SOURCES = {
    "EXT-COMPOBS-ISRAELI-GOLDENFELD-2004",
    "EXT-COMPOBS-MARZEN-CRUTCHFIELD-2016",
    "EXT-COMPOBS-TISHBY-ETAL-1999",
    "EXT-COMPOBS-KOOPMAN-1931",
    "EXT-COMPOBS-BUCKINGHAM-1914",
    "EXT-COMPOBS-BARENBLATT-2003",
    "EXT-COMPOBS-SIMON-1962",
    "EXT-COMPOBS-STACKS-00AK",
    "EXT-COMPOBS-HANSEN-GHRIST-2018",
    "EXT-COMPOBS-ROBINSON-2016",
    "EXT-COMPOBS-TARJAN-1985",
    "EXT-COMPOBS-LARSEN-SKOU-1989",
}
EXPECTED_PROPOSAL_BINDINGS = {
    "COMPOBS-EDGE-PROP-0001": ("EXT-COMPOBS-XU-ETAL-2020", "CB-COMPOBS-001", "EXCERPT-COMPOBS-04", "BOUNDED_FORMAL_PRECEDENT"),
    "COMPOBS-EDGE-PROP-0002": ("EXT-COMPOBS-SHALIZI-CRUTCHFIELD-2001", "CB-COMPOBS-001", "EXCERPT-COMPOBS-03", "BOUNDED_FORMAL_PRECEDENT"),
    "COMPOBS-EDGE-PROP-0003": ("EXT-COMPOBS-WOLPERT-MACREADY-1997", "CB-COMPOBS-002", "EXCERPT-COMPOBS-12", "RIVAL_OR_NULL_BOUNDARY"),
    "COMPOBS-EDGE-PROP-0004": ("EXT-COMPOBS-WOLFRAM-2002", "CB-COMPOBS-003", "EXCERPT-COMPOBS-01", "BACKGROUND_CONTEXT_BOUNDARY"),
    "COMPOBS-EDGE-PROP-0005": ("EXT-COMPOBS-BRUNTON-ETAL-2016", "CB-COMPOBS-003", "EXCERPT-COMPOBS-15", "RIVAL_OR_NULL_BOUNDARY"),
    "COMPOBS-EDGE-PROP-0006": ("EXT-COMPOBS-DUBOIS-ETAL-2020", "CB-COMPOBS-004", "EXCERPT-COMPOBS-05", "BOUNDARY_OR_LIMITATION"),
    "COMPOBS-EDGE-PROP-0007": ("EXT-COMPOBS-BENNETT-1988", "CB-COMPOBS-005", "EXCERPT-COMPOBS-07", "BOUNDARY_OR_LIMITATION"),
    "COMPOBS-EDGE-PROP-0008": ("EXT-COMPOBS-ISRAELI-GOLDENFELD-2006", "CB-COMPOBS-006", "EXCERPT-COMPOBS-02", "BOUNDED_METHOD_SUPPORT"),
    "COMPOBS-EDGE-PROP-0009": ("EXT-COMPOBS-KEMENY-SNELL-1960", "CB-COMPOBS-006", "EXCERPT-COMPOBS-06", "BOUNDED_FORMAL_PRECEDENT"),
    "COMPOBS-EDGE-PROP-0010": ("EXT-COMPOBS-SIMITSES-1998", "CB-COMPOBS-007", "EXCERPT-COMPOBS-08", "BOUNDED_ENGINEERING_PRECEDENT"),
    "COMPOBS-EDGE-PROP-0011": ("EXT-COMPOBS-GIRARD-PAPPAS-2011", "CB-COMPOBS-007", "EXCERPT-COMPOBS-13", "BOUNDARY_OR_LIMITATION"),
    "COMPOBS-EDGE-PROP-0012": ("EXT-COMPOBS-WEINSTEIN-1996", "CB-COMPOBS-007", "EXCERPT-COMPOBS-09", "BOUNDED_FORMAL_PRECEDENT"),
    "COMPOBS-EDGE-PROP-0013": ("EXT-COMPOBS-DWORK-ETAL-2015", "CB-COMPOBS-008", "EXCERPT-COMPOBS-14", "BOUNDED_METHOD_SUPPORT"),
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


def validate_computational_observability_typed_edge_proposals(
    package_dir: Path, repo_root: Path
) -> dict[str, Any]:
    """Validate proposal lineage, source bindings, polarity, and non-authority."""

    errors: list[str] = []
    required = CONTENT_FILES | {"manifest.json", "edge-proposals.lock.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    if errors:
        return {"valid": False, "errors": errors}

    manifest = _object(package_dir / "manifest.json")
    lock = _object(package_dir / "edge-proposals.lock.json")
    contract = _object(package_dir / "edge-proposal-contract.json")
    state = _object(package_dir / "edge-proposal-state.json")
    decision_template = _object(package_dir / "decision-record.template.json")

    for name, obj in (("manifest", manifest), ("lock", lock), ("contract", contract), ("state", state)):
        _error(errors, obj.get("status") == STATUS, f"status_mismatch:{name}")
        _error(errors, obj.get("next_gate") == NEXT_GATE, f"next_gate_mismatch:{name}")
    _error(errors, state.get("overall_disposition") == "PENDING_HUMAN_REVIEW", "overall_disposition_promoted")
    _error(errors, state.get("pce_locator_status") == "RESOLVED_TO_OFFICIAL_NKS_PAGES_715_717", "pce_locator_regressed")
    _error(
        errors,
        state.get("subalgebra_terminology_status") == "WITHHELD_PENDING_EXPLICIT_CARRIER_OPERATIONS_AND_CLOSURE",
        "subalgebra_terminology_promoted",
    )

    _error(errors, lock.get("locked") is True, "lock_not_locked")
    _error(errors, lock.get("manifest_sha256") == sha256_file(package_dir / "manifest.json"), "lock_manifest_hash_mismatch")
    manifest_files = _mapping(manifest.get("files"))
    _error(errors, set(manifest_files) == CONTENT_FILES, "manifest_file_roster_mismatch")
    for name in sorted(CONTENT_FILES):
        _error(errors, manifest_files.get(name) == sha256_file(package_dir / name), f"manifest_hash_mismatch:{name}")

    for relative, expected in PARENT_HASHES.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_hash_mismatch:{relative}")
    for name, obj in (("manifest", manifest), ("lock", lock), ("contract", contract)):
        _error(errors, _mapping(obj.get("parent_hashes")) == PARENT_HASHES, f"parent_binding_mismatch:{name}")

    _error(errors, _mapping(state.get("counts")) == EXPECTED_COUNTS, "state_counts_mismatch")
    _error(errors, _mapping(manifest.get("counts")) == EXPECTED_COUNTS, "manifest_counts_mismatch")

    edge_classes = _mapping(contract.get("edge_classes"))
    expected_classes = POSITIVE_CLASSES | BOUNDARY_CLASSES | {"DEFERRED_NO_EDGE"}
    _error(errors, set(edge_classes) == expected_classes, "edge_class_roster_mismatch")
    for name in POSITIVE_CLASSES:
        _error(errors, _mapping(edge_classes.get(name)).get("positive_support") is True, f"positive_class_definition_mismatch:{name}")
    for name in BOUNDARY_CLASSES | {"DEFERRED_NO_EDGE"}:
        _error(errors, _mapping(edge_classes.get(name)).get("positive_support") is False, f"non_positive_class_definition_mismatch:{name}")
    for name in edge_classes:
        definition = _mapping(edge_classes.get(name))
        _error(errors, definition.get("may_support_full_node_claim") is False, f"full_node_class_promotion:{name}")
        _error(errors, definition.get("may_change_node_warrant") is False, f"node_warrant_class_promotion:{name}")

    appraisal_root = repo_root / (
        "projects/structural-observability-theory/research-monograph/"
        "computational-observability-external-appraisal-v0.1"
    )
    adjudication_root = repo_root / (
        "projects/structural-observability-theory/research-monograph/"
        "computational-observability-node-adjudication-v0.1"
    )
    parent_boundaries = {row["boundary_id"]: row for row in _jsonl(appraisal_root / "claim-boundaries-readback.jsonl")}
    parent_sources = {row["source_id"]: row for row in _jsonl(appraisal_root / "source-registry.jsonl")}
    parent_appraisals = {row["source_id"]: row for row in _jsonl(appraisal_root / "full-text-source-appraisals.jsonl")}
    parent_excerpts = {row["excerpt_id"]: row for row in _jsonl(appraisal_root / "source-excerpts.jsonl")}
    parent_anchors = {row["anchor_id"]: row for row in _jsonl(adjudication_root / "exact-anchor-selection.jsonl")}
    parent_vocabulary = {row["equivalence_id"]: row for row in _jsonl(adjudication_root / "equivalence-vocabulary-decisions.jsonl")}

    boundaries = _jsonl(package_dir / "claim-boundaries-readback.jsonl")
    _error(errors, len(boundaries) == 9, "claim_boundary_count_mismatch")
    _error(errors, {row.get("boundary_id") for row in boundaries} == set(parent_boundaries), "claim_boundary_roster_mismatch")
    for row in boundaries:
        parent = parent_boundaries.get(row.get("boundary_id"), {})
        _error(errors, row == parent, f"claim_boundary_readback_mismatch:{row.get('boundary_id')}")

    fragments = _jsonl(package_dir / "claim-fragments.jsonl")
    fragment_by_id = {row.get("claim_fragment_id"): row for row in fragments}
    _error(errors, len(fragments) == 13 and len(fragment_by_id) == 13, "claim_fragment_roster_mismatch")
    for row in fragments:
        fragment_id = row.get("claim_fragment_id")
        _error(errors, row.get("node_id") == "PROPOSED-COMPOBS-1", f"fragment_node_mismatch:{fragment_id}")
        _error(errors, row.get("boundary_id") in parent_boundaries, f"fragment_unknown_boundary:{fragment_id}")
        _error(errors, row.get("full_node_claim") is False, f"fragment_full_node_promotion:{fragment_id}")
        _error(errors, bool(row.get("excluded_scope")), f"fragment_missing_excluded_scope:{fragment_id}")
        _error(errors, bool(row.get("internal_anchor_ids")), f"fragment_missing_anchor:{fragment_id}")
        for anchor_id in row.get("internal_anchor_ids", []):
            _error(errors, anchor_id in parent_anchors, f"fragment_unknown_anchor:{fragment_id}:{anchor_id}")
        for vocabulary_id in row.get("vocabulary_ids", []):
            _error(errors, vocabulary_id in parent_vocabulary, f"fragment_unknown_vocabulary:{fragment_id}:{vocabulary_id}")

    proposals = _jsonl(package_dir / "typed-source-edge-proposals.jsonl")
    _error(errors, len(proposals) == 13, "proposal_count_mismatch")
    _error(errors, {row.get("proposal_id") for row in proposals} == {f"COMPOBS-EDGE-PROP-{index:04d}" for index in range(1, 14)}, "proposal_id_roster_mismatch")
    _error(errors, len({row.get("claim_fragment_id") for row in proposals}) == 13, "proposal_fragment_binding_not_one_to_one")
    _error(errors, {row.get("external_source_id") for row in proposals} == EXPECTED_ACTIVE_SOURCES, "active_source_roster_mismatch")
    _error(errors, sum(row.get("positive_support") is True for row in proposals) == 7, "positive_proposal_count_mismatch")
    _error(errors, sum(row.get("positive_support") is False for row in proposals) == 6, "boundary_proposal_count_mismatch")
    for row in proposals:
        proposal_id = row.get("proposal_id")
        fragment = fragment_by_id.get(row.get("claim_fragment_id"), {})
        relation = row.get("proposed_relation_type")
        expected_binding = EXPECTED_PROPOSAL_BINDINGS.get(proposal_id)
        _error(errors, expected_binding is not None, f"proposal_binding_missing:{proposal_id}")
        if expected_binding is not None:
            _error(
                errors,
                (
                    row.get("external_source_id"),
                    row.get("boundary_id"),
                    row.get("source_excerpt_id"),
                    relation,
                )
                == expected_binding,
                f"proposal_binding_mismatch:{proposal_id}",
            )
        _error(errors, row.get("node_id") == "PROPOSED-COMPOBS-1", f"proposal_node_mismatch:{proposal_id}")
        _error(errors, row.get("boundary_id") == fragment.get("boundary_id"), f"proposal_boundary_binding_mismatch:{proposal_id}")
        _error(errors, row.get("claim_fragment_text") == fragment.get("text"), f"proposal_fragment_text_mismatch:{proposal_id}")
        _error(errors, row.get("internal_anchor_ids") == fragment.get("internal_anchor_ids"), f"proposal_anchor_binding_mismatch:{proposal_id}")
        _error(errors, row.get("vocabulary_ids") == fragment.get("vocabulary_ids"), f"proposal_vocabulary_binding_mismatch:{proposal_id}")
        source_id = row.get("external_source_id")
        _error(errors, source_id in parent_sources and source_id in parent_appraisals, f"proposal_unknown_source:{proposal_id}")
        excerpt_id = row.get("source_excerpt_id")
        _error(errors, excerpt_id in parent_excerpts, f"proposal_unknown_excerpt:{proposal_id}")
        if excerpt_id in parent_excerpts:
            _error(errors, parent_excerpts[excerpt_id].get("source_id") == source_id, f"proposal_excerpt_source_mismatch:{proposal_id}")
            _error(errors, row.get("source_locator") == parent_excerpts[excerpt_id].get("locator"), f"proposal_locator_mismatch:{proposal_id}")
        _error(errors, relation in POSITIVE_CLASSES | BOUNDARY_CLASSES, f"proposal_relation_invalid:{proposal_id}")
        expected_positive = relation in POSITIVE_CLASSES
        _error(errors, row.get("positive_support") is expected_positive, f"proposal_polarity_boolean_mismatch:{proposal_id}")
        expected_polarity = "POSITIVE_BOUNDED" if expected_positive else "NON_POSITIVE_BOUNDARY"
        _error(errors, row.get("polarity") == expected_polarity, f"proposal_polarity_mismatch:{proposal_id}")
        _error(errors, row.get("full_node_claim_supported") is False, f"proposal_full_node_promotion:{proposal_id}")
        _error(errors, row.get("decision_status") == "PENDING_HUMAN_REVIEW", f"proposal_review_promotion:{proposal_id}")
        expected_index = int(str(proposal_id).rsplit("-", 1)[-1]) if proposal_id in EXPECTED_PROPOSAL_BINDINGS else -1
        _error(errors, row.get("review_item_id") == f"COMPOBS-TEDGE-REV-{expected_index:02d}", f"proposal_review_binding_mismatch:{proposal_id}")
        _error(errors, row.get("proposal_disposition") == "ELIGIBLE_FOR_INDEPENDENT_HUMAN_REVIEW", f"proposal_disposition_promotion:{proposal_id}")
        _error(errors, row.get("typed_edge_created") is False, f"proposal_edge_created:{proposal_id}")
        _error(errors, row.get("edge_warrant_created") is False, f"proposal_warrant_created:{proposal_id}")
        _error(errors, row.get("node_warrant_changed") is False, f"proposal_node_warrant_changed:{proposal_id}")
        _error(errors, bool(row.get("limitation")), f"proposal_missing_limitation:{proposal_id}")
        _error(errors, bool(row.get("prohibited_inferences")), f"proposal_missing_prohibited_inference:{proposal_id}")
        _error(errors, bool(row.get("rejection_conditions")), f"proposal_missing_rejection_condition:{proposal_id}")

    deferred = _jsonl(package_dir / "deferred-no-edge-routes.jsonl")
    _error(errors, len(deferred) == 12, "deferred_count_mismatch")
    _error(errors, {row.get("deferred_id") for row in deferred} == {f"COMPOBS-NOEDGE-{index:04d}" for index in range(1, 13)}, "deferred_id_roster_mismatch")
    _error(errors, {row.get("external_source_id") for row in deferred} == EXPECTED_DEFERRED_SOURCES, "deferred_source_roster_mismatch")
    for row in deferred:
        deferred_id = row.get("deferred_id")
        _error(errors, row.get("proposed_relation_type") == "DEFERRED_NO_EDGE", f"deferred_relation_promotion:{deferred_id}")
        _error(errors, row.get("polarity") == "NONE" and row.get("positive_support") is False, f"deferred_polarity_promotion:{deferred_id}")
        _error(errors, row.get("decision_status") == "PENDING_HUMAN_REVIEW", f"deferred_review_promotion:{deferred_id}")
        deferred_index = int(str(deferred_id).rsplit("-", 1)[-1]) if deferred_id else -1
        _error(errors, row.get("review_item_id") == f"COMPOBS-TEDGE-REV-{deferred_index + 13:02d}", f"deferred_review_binding_mismatch:{deferred_id}")
        _error(errors, row.get("proposal_disposition") == "PRESERVE_NO_EDGE_PENDING_HUMAN_REVIEW", f"deferred_disposition_promotion:{deferred_id}")
        _error(errors, row.get("typed_edge_created") is False, f"deferred_edge_created:{deferred_id}")
        _error(errors, row.get("edge_warrant_created") is False, f"deferred_warrant_created:{deferred_id}")
        _error(errors, row.get("node_warrant_changed") is False, f"deferred_node_warrant_changed:{deferred_id}")
        _error(errors, bool(row.get("reason")), f"deferred_missing_reason:{deferred_id}")
        _error(errors, bool(row.get("future_activation_condition")), f"deferred_missing_activation_condition:{deferred_id}")

    all_routed_sources = {row.get("external_source_id") for row in proposals + deferred}
    _error(errors, all_routed_sources == set(parent_sources), "source_route_partition_mismatch")
    _error(errors, not (EXPECTED_ACTIVE_SOURCES & EXPECTED_DEFERRED_SOURCES), "source_route_overlap")
    for source_id in ("EXT-COMPOBS-BARENBLATT-2003", "EXT-COMPOBS-TARJAN-1985", "EXT-COMPOBS-STACKS-00AK", "EXT-COMPOBS-HANSEN-GHRIST-2018"):
        _error(errors, source_id in EXPECTED_DEFERRED_SOURCES, f"required_deferred_source_promoted:{source_id}")

    coverage = _jsonl(package_dir / "boundary-coverage.jsonl")
    _error(errors, len(coverage) == 9, "boundary_coverage_count_mismatch")
    _error(errors, {row.get("boundary_id") for row in coverage} == set(parent_boundaries), "boundary_coverage_roster_mismatch")
    proposal_by_id = {row.get("proposal_id"): row for row in proposals}
    for row in coverage:
        boundary_id = row.get("boundary_id")
        proposal_ids = row.get("active_proposal_ids", [])
        for proposal_id in proposal_ids:
            _error(errors, proposal_id in proposal_by_id, f"coverage_unknown_proposal:{boundary_id}:{proposal_id}")
            if proposal_id in proposal_by_id:
                _error(errors, proposal_by_id[proposal_id].get("boundary_id") == boundary_id, f"coverage_boundary_mismatch:{boundary_id}:{proposal_id}")
        _error(errors, row.get("typed_edge_created") is False, f"coverage_edge_created:{boundary_id}")
        _error(errors, row.get("warrant_status") == "NO_WARRANT", f"coverage_warrant_promotion:{boundary_id}")
        if boundary_id == "CB-COMPOBS-009":
            _error(errors, proposal_ids == [], "cb009_external_edge_proposed")
            _error(errors, row.get("coverage_status") == "PRESERVED_INTERNAL_BOUNDARY_NO_EXTERNAL_EDGE_PROPOSED", "cb009_coverage_promoted")
        else:
            _error(errors, bool(proposal_ids), f"boundary_without_active_proposal:{boundary_id}")
            _error(errors, row.get("coverage_status") == "ACTIVE_PROPOSAL_COVERED_PENDING_HUMAN_REVIEW", f"boundary_coverage_status_mismatch:{boundary_id}")

    readback = _jsonl(package_dir / "source-appraisal-readback.jsonl")
    _error(errors, len(readback) == 25, "source_readback_count_mismatch")
    _error(errors, {row.get("source_id") for row in readback} == set(parent_sources), "source_readback_roster_mismatch")
    for row in readback:
        source_id = row.get("source_id")
        _error(errors, row.get("full_text_sha256") == parent_sources[source_id].get("full_text_sha256"), f"source_readback_digest_mismatch:{source_id}")
        _error(errors, row.get("parent_appraisal_decision") == parent_appraisals[source_id].get("decision"), f"source_readback_decision_mismatch:{source_id}")
        _error(errors, row.get("support_status") == "NO_TYPED_EDGE_NO_WARRANT", f"source_readback_support_promotion:{source_id}")
        _error(errors, row.get("typed_edge_created") is False, f"source_readback_edge_created:{source_id}")
        _error(errors, row.get("warrant_status") == "NO_WARRANT", f"source_readback_warrant_promotion:{source_id}")
        expected_route = "ACTIVE_EDGE_PROPOSAL_PENDING_HUMAN_REVIEW" if source_id in EXPECTED_ACTIVE_SOURCES else "DEFERRED_NO_EDGE_PENDING_HUMAN_REVIEW"
        _error(errors, row.get("proposal_route") == expected_route, f"source_readback_route_mismatch:{source_id}")

    review_items = _jsonl(package_dir / "review-items.jsonl")
    expected_review_ids = {f"COMPOBS-TEDGE-REV-{index:02d}" for index in range(1, 26)}
    _error(errors, len(review_items) == 25, "review_item_count_mismatch")
    _error(errors, {row.get("review_item_id") for row in review_items} == expected_review_ids, "review_item_roster_mismatch")
    for row in review_items:
        review_id = row.get("review_item_id")
        _error(errors, row.get("review_status") == "PENDING", f"review_status_promotion:{review_id}")
        _error(errors, row.get("reviewer_disposition") == "PENDING", f"reviewer_disposition_promotion:{review_id}")
        _error(errors, row.get("permitted_dispositions") == ["ACCEPT_PROPOSED", "REVISE", "REJECT"], f"review_disposition_roster_mismatch:{review_id}")
        review_index = int(str(review_id).rsplit("-", 1)[-1]) if review_id in expected_review_ids else -1
        if 1 <= review_index <= 13:
            expected_id = f"COMPOBS-EDGE-PROP-{review_index:04d}"
            expected_source = EXPECTED_PROPOSAL_BINDINGS[expected_id][0]
            _error(errors, row.get("item_type") == "ACTIVE_EDGE_PROPOSAL", f"review_item_type_mismatch:{review_id}")
            _error(errors, row.get("proposal_id") == expected_id and row.get("source_id") == expected_source, f"review_proposal_binding_mismatch:{review_id}")
        elif 14 <= review_index <= 25:
            deferred_index = review_index - 13
            _error(errors, row.get("item_type") == "DEFERRED_NO_EDGE", f"review_item_type_mismatch:{review_id}")
            _error(errors, row.get("deferred_id") == f"COMPOBS-NOEDGE-{deferred_index:04d}", f"review_deferred_binding_mismatch:{review_id}")

    _error(errors, decision_template.get("review_status") == "NOT_REVIEWED", "decision_template_review_promotion")
    _error(errors, decision_template.get("overall_disposition") == "PENDING", "decision_template_overall_promotion")
    _error(errors, decision_template.get("package_id") == "computational-observability-typed-source-edge-proposals-v0.1", "decision_template_package_mismatch")
    _error(errors, decision_template.get("review_package_manifest_sha256") == "BIND_AFTER_REVIEW_PACKAGE_FREEZE", "decision_template_manifest_binding_promoted")
    template_items = decision_template.get("items") if isinstance(decision_template.get("items"), list) else []
    _error(errors, {row.get("review_item_id") for row in template_items if isinstance(row, Mapping)} == expected_review_ids, "decision_template_item_roster_mismatch")
    for row in template_items:
        item = _mapping(row)
        _error(errors, item.get("disposition") == "PENDING", f"decision_template_item_promotion:{item.get('review_item_id')}")

    authority = _mapping(state.get("authority"))
    for key in ("literature_search_executed_by_parent", "full_text_appraisal_executed_by_parent", "edge_proposals_built"):
        _error(errors, authority.get(key) is True, f"expected_parent_or_build_state_missing:{key}")
    for key in (
        "human_edge_review_completed",
        "typed_source_edges_created",
        "external_source_selected_as_support",
        "edge_warrants_created",
        "node_warrants_changed",
        "claim_graph_modified",
        "scores_changed",
        "brittleness_recalculated",
        "fault_statuses_changed",
        "faults_closed",
        "monograph_edited",
        "commit_created",
        "pushed",
    ):
        _error(errors, authority.get(key) is False, f"authority_promotion:{key}")
    for name, obj in (("manifest", manifest), ("lock", lock), ("contract", contract)):
        _error(errors, _mapping(obj.get("authority")) == authority, f"authority_binding_mismatch:{name}")

    return {
        "valid": not errors,
        "errors": errors,
        "status": state.get("status"),
        "next_gate": state.get("next_gate"),
        "counts": state.get("counts"),
    }

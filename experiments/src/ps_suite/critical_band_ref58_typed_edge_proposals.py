"""Fail-closed validation for REF-5 / REF-8 typed source-edge proposals."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-proposals-ref-5-ref-8-v0.1"
)
STATUS = "TYPED_SOURCE_EDGE_PROPOSALS_COMPLETE_HUMAN_REVIEW_NOT_STARTED"
NEXT_GATE = "HUMAN_REF_5_REF_8_TYPED_SOURCE_EDGE_REVIEW_DECISION"
PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-ref-5-ref-8-v0.1/manifest.json":
        "e8e10055be999147295e5909c807cbd4c676784807eb45349f5af8e90edfd297",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-ref-5-ref-8-v0.1/appraisal.lock.json":
        "023143b3095548cf379369f383c971144cdf1c89bbbf793b1666761494788629",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-ref-5-ref-8-v0.1/claim-boundaries-readback.jsonl":
        "f77fa8b684419031eda7161e9cf1d5fcff25043cc4447d013187bd217b10ebba",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-ref-5-ref-8-v0.1/discovered-source-registry.jsonl":
        "93f191fd79fe71567d55936e6520cf3c17e3fc7333ed60b7ec12b669a7088cd7",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-ref-5-ref-8-v0.1/full-text-source-appraisals.jsonl":
        "3a1a0714d7863c521a0d09e4f48fa815773b627b84d30870c12fa2100cc43a37",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-ref-5-ref-8-v0.1/source-excerpts.jsonl":
        "e761d71075d50e229d4a1134b8356ccaaf1a9e2bfaf596fce924768f9020e70c",
    "projects/structural-observability-theory/research-monograph/critical-band-internal-adjudication-ref-5-ref-8-v0.1/selected-internal-anchors.jsonl":
        "81a27533bdeccf174f96e29224eb057551c238fc99cd7086d6823b6a66689cc8",
}
CONTENT_FILES = {
    "README.md",
    "claim-fragments.jsonl",
    "decision-record.template.json",
    "deferred-no-edge-routes.jsonl",
    "edge-proposal-contract.json",
    "edge-proposal-state.json",
    "excluded-candidate-readback.jsonl",
    "fault-routing-readback.jsonl",
    "proposal-report.md",
    "review-checklist.md",
    "review-items.jsonl",
    "source-appraisal-readback.jsonl",
    "typed-source-edge-proposals.jsonl",
}
EXPECTED_COUNTS = {
    "selected_nodes": 2,
    "claim_fragments": 9,
    "active_edge_proposals": 9,
    "positive_bounded_proposals": 7,
    "non_positive_boundary_proposals": 2,
    "deferred_no_edge_routes": 3,
    "review_items": 12,
    "pending_review_items": 12,
    "excluded_inherited_candidates": 6,
    "source_appraisal_readbacks": 8,
    "typed_edges": 0,
    "edge_warrants": 0,
    "node_warrant_changes": 0,
    "brittleness_recalculations": 0,
    "fault_status_changes": 0,
    "fault_closures": 0,
}
POSITIVE_CLASSES = {"BOUNDED_CONCEPTUAL_PRECEDENT", "BOUNDED_ARCHITECTURE_PRECEDENT", "BOUNDED_METHOD_SUPPORT"}
BOUNDARY_CLASSES = {"BOUNDARY_OR_LIMITATION", "GOVERNANCE_BOUNDARY"}
EXPECTED_PROPOSAL_IDS = {f"REF58-EDGE-PROP-{value:04d}" for value in range(1, 10)}
EXPECTED_DEFERRED_IDS = {f"REF58-NOEDGE-{value:04d}" for value in range(1, 4)}
EXPECTED_REVIEW_IDS = {f"REF58-TEDGE-REV-{value:02d}" for value in range(1, 13)}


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


def validate_critical_band_ref58_typed_edge_proposals(package_dir: Path, repo_root: Path) -> dict[str, Any]:
    """Validate proposal lineage, narrow bindings, pending review, and closed authority."""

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

    for obj_name, obj in (("manifest", manifest), ("lock", lock), ("contract", contract), ("state", state)):
        _error(errors, obj.get("status") == STATUS, f"status_mismatch:{obj_name}")
        _error(errors, obj.get("next_gate") == NEXT_GATE, f"next_gate_mismatch:{obj_name}")
    _error(errors, state.get("overall_disposition") == "PENDING_HUMAN_REVIEW", "overall_disposition_promoted")
    _error(errors, state.get("terminology_status") == "PRA_EXPANSION_UNRESOLVED_DO_NOT_INVENT", "pra_expansion_promoted")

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
    for obj_name, obj in (("manifest", manifest), ("lock", lock), ("contract", contract)):
        _error(errors, _mapping(obj.get("parent_hashes")) == PARENT_HASHES, f"parent_binding_mismatch:{obj_name}")

    _error(errors, _mapping(state.get("counts")) == EXPECTED_COUNTS, "state_counts_mismatch")
    _error(errors, _mapping(manifest.get("counts")) == EXPECTED_COUNTS, "manifest_counts_mismatch")

    edge_classes = _mapping(contract.get("edge_classes"))
    _error(errors, set(edge_classes) == POSITIVE_CLASSES | BOUNDARY_CLASSES | {"DEFERRED_NO_EDGE"}, "edge_class_roster_mismatch")
    for name in POSITIVE_CLASSES:
        _error(errors, _mapping(edge_classes.get(name)).get("positive_support") is True, f"positive_class_definition_mismatch:{name}")
    for name in BOUNDARY_CLASSES | {"DEFERRED_NO_EDGE"}:
        _error(errors, _mapping(edge_classes.get(name)).get("positive_support") is False, f"non_positive_class_definition_mismatch:{name}")
    for name in edge_classes:
        _error(errors, _mapping(edge_classes.get(name)).get("may_support_full_node_claim") is False, f"full_node_class_promotion:{name}")
        _error(errors, _mapping(edge_classes.get(name)).get("may_change_node_warrant") is False, f"node_warrant_class_promotion:{name}")

    fragments = _jsonl(package_dir / "claim-fragments.jsonl")
    fragment_by_id = {row.get("claim_fragment_id"): row for row in fragments}
    _error(errors, len(fragments) == 9 and len(fragment_by_id) == 9, "claim_fragment_roster_mismatch")
    _error(errors, sum(row.get("node_id") == "REF-5" for row in fragments) == 4, "ref5_fragment_count_mismatch")
    _error(errors, sum(row.get("node_id") == "REF-8" for row in fragments) == 5, "ref8_fragment_count_mismatch")
    for row in fragments:
        _error(errors, row.get("full_node_claim") is False, f"fragment_full_node_promotion:{row.get('claim_fragment_id')}")
        _error(errors, bool(row.get("internal_anchor_ids")), f"fragment_missing_internal_anchor:{row.get('claim_fragment_id')}")
        _error(errors, bool(row.get("excluded_scope")), f"fragment_missing_excluded_scope:{row.get('claim_fragment_id')}")

    appraisal_root = repo_root / "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-ref-5-ref-8-v0.1"
    parent_sources = {row["source_id"]: row for row in _jsonl(appraisal_root / "discovered-source-registry.jsonl")}
    parent_appraisals = {row["source_id"]: row for row in _jsonl(appraisal_root / "full-text-source-appraisals.jsonl")}
    parent_excerpts = {row["excerpt_id"]: row for row in _jsonl(appraisal_root / "source-excerpts.jsonl")}
    anchor_root = repo_root / "projects/structural-observability-theory/research-monograph/critical-band-internal-adjudication-ref-5-ref-8-v0.1"
    parent_anchors = {row["anchor_id"]: row for row in _jsonl(anchor_root / "selected-internal-anchors.jsonl")}

    proposals = _jsonl(package_dir / "typed-source-edge-proposals.jsonl")
    _error(errors, {row.get("proposal_id") for row in proposals} == EXPECTED_PROPOSAL_IDS, "proposal_id_roster_mismatch")
    _error(errors, len({row.get("claim_fragment_id") for row in proposals}) == 9, "proposal_fragment_binding_not_one_to_one")
    _error(errors, sum(row.get("positive_support") is True for row in proposals) == 7, "positive_proposal_count_mismatch")
    _error(errors, sum(row.get("positive_support") is False for row in proposals) == 2, "boundary_proposal_count_mismatch")
    for row in proposals:
        proposal_id = row.get("proposal_id")
        fragment = fragment_by_id.get(row.get("claim_fragment_id"), {})
        relation = row.get("proposed_relation_type")
        _error(errors, row.get("node_id") == fragment.get("node_id"), f"proposal_node_binding_mismatch:{proposal_id}")
        _error(errors, row.get("claim_fragment_text") == fragment.get("text"), f"proposal_fragment_text_mismatch:{proposal_id}")
        _error(errors, row.get("internal_anchor_ids") == fragment.get("internal_anchor_ids"), f"proposal_anchor_binding_mismatch:{proposal_id}")
        for anchor_id in row.get("internal_anchor_ids", []):
            _error(errors, anchor_id in parent_anchors, f"proposal_unknown_anchor:{proposal_id}:{anchor_id}")
        source_id = row.get("external_source_id")
        _error(errors, source_id in parent_sources and source_id in parent_appraisals, f"proposal_unknown_appraised_source:{proposal_id}")
        excerpt_id = row.get("source_excerpt_id")
        _error(errors, excerpt_id in parent_excerpts, f"proposal_unknown_excerpt:{proposal_id}")
        if excerpt_id in parent_excerpts:
            _error(errors, parent_excerpts[excerpt_id].get("source_id") == source_id, f"proposal_excerpt_source_mismatch:{proposal_id}")
        _error(errors, relation in POSITIVE_CLASSES | BOUNDARY_CLASSES, f"proposal_relation_invalid:{proposal_id}")
        _error(errors, row.get("positive_support") is (relation in POSITIVE_CLASSES), f"proposal_polarity_boolean_mismatch:{proposal_id}")
        expected_polarity = "POSITIVE_BOUNDED" if relation in POSITIVE_CLASSES else "NON_POSITIVE_BOUNDARY"
        _error(errors, row.get("polarity") == expected_polarity, f"proposal_polarity_mismatch:{proposal_id}")
        _error(errors, row.get("full_node_claim_supported") is False, f"proposal_full_node_promotion:{proposal_id}")
        _error(errors, row.get("decision_status") == "PENDING_HUMAN_REVIEW", f"proposal_review_promotion:{proposal_id}")
        _error(errors, row.get("typed_edge_created") is False, f"proposal_edge_created:{proposal_id}")
        _error(errors, row.get("edge_warrant_created") is False, f"proposal_warrant_created:{proposal_id}")
        _error(errors, row.get("node_warrant_changed") is False, f"proposal_node_warrant_changed:{proposal_id}")
        _error(errors, bool(row.get("limitation")), f"proposal_missing_limitation:{proposal_id}")
        _error(errors, bool(row.get("prohibited_inferences")), f"proposal_missing_prohibited_inference:{proposal_id}")
        _error(errors, bool(row.get("rejection_conditions")), f"proposal_missing_rejection_condition:{proposal_id}")

    deferred = _jsonl(package_dir / "deferred-no-edge-routes.jsonl")
    _error(errors, {row.get("deferred_id") for row in deferred} == EXPECTED_DEFERRED_IDS, "deferred_id_roster_mismatch")
    for row in deferred:
        deferred_id = row.get("deferred_id")
        _error(errors, row.get("proposed_relation_type") == "DEFERRED_NO_EDGE", f"deferred_relation_promotion:{deferred_id}")
        _error(errors, row.get("polarity") == "NONE" and row.get("positive_support") is False, f"deferred_polarity_promotion:{deferred_id}")
        _error(errors, row.get("typed_edge_created") is False, f"deferred_edge_created:{deferred_id}")
        _error(errors, row.get("edge_warrant_created") is False, f"deferred_warrant_created:{deferred_id}")
        _error(errors, row.get("decision_status") == "PENDING_HUMAN_REVIEW", f"deferred_review_promotion:{deferred_id}")
        _error(errors, bool(row.get("future_activation_condition")), f"deferred_missing_activation_condition:{deferred_id}")

    review_items = _jsonl(package_dir / "review-items.jsonl")
    _error(errors, {row.get("review_item_id") for row in review_items} == EXPECTED_REVIEW_IDS, "review_item_roster_mismatch")
    _error(errors, len(review_items) == 12, "review_item_count_mismatch")
    for row in review_items:
        review_id = row.get("review_item_id")
        _error(errors, row.get("review_status") == "PENDING", f"review_status_promotion:{review_id}")
        _error(errors, row.get("reviewer_disposition") == "PENDING", f"reviewer_disposition_promotion:{review_id}")
        _error(errors, row.get("permitted_dispositions") == ["ACCEPT_PROPOSED", "REVISE", "REJECT"], f"review_disposition_roster_mismatch:{review_id}")

    _error(errors, decision_template.get("review_status") == "NOT_REVIEWED", "decision_template_review_promotion")
    _error(errors, decision_template.get("overall_disposition") == "PENDING", "decision_template_overall_promotion")
    template_items = decision_template.get("items") if isinstance(decision_template.get("items"), list) else []
    _error(errors, {row.get("review_item_id") for row in template_items if isinstance(row, Mapping)} == EXPECTED_REVIEW_IDS, "decision_template_item_roster_mismatch")
    for row in template_items:
        _error(errors, _mapping(row).get("disposition") == "PENDING", f"decision_template_item_promotion:{_mapping(row).get('review_item_id')}")

    source_readback = _jsonl(package_dir / "source-appraisal-readback.jsonl")
    _error(errors, len(source_readback) == 8, "source_readback_count_mismatch")
    _error(errors, {row.get("source_id") for row in source_readback} == set(parent_sources), "source_readback_roster_mismatch")
    for row in source_readback:
        source_id = row.get("source_id")
        _error(errors, row.get("full_text_sha256") == parent_sources[source_id].get("full_text_sha256"), f"source_readback_digest_mismatch:{source_id}")
        _error(errors, row.get("support_status") == "NO_TYPED_EDGE_NO_WARRANT", f"source_readback_promotion:{source_id}")

    excluded = _jsonl(package_dir / "excluded-candidate-readback.jsonl")
    _error(errors, len(excluded) == 6, "excluded_candidate_count_mismatch")
    for row in excluded:
        _error(errors, str(row.get("decision", "")).startswith("EXCLUDE"), f"excluded_candidate_promotion:{row.get('intake_id')}")
        _error(errors, row.get("typed_edge_created") is False, f"excluded_candidate_edge_created:{row.get('intake_id')}")

    faults = {row.get("fault_id"): row for row in _jsonl(package_dir / "fault-routing-readback.jsonl")}
    _error(errors, set(faults) == {"F04", "F18", "F33"}, "fault_roster_mismatch")
    _error(errors, faults.get("F04", {}).get("observed_status") == "In Review", "f04_status_changed")
    _error(errors, faults.get("F18", {}).get("observed_status") == "Backlog", "f18_status_changed")
    _error(errors, faults.get("F33", {}).get("observed_status") == "Backlog", "f33_status_changed")
    for fault_id, row in faults.items():
        _error(errors, row.get("status_change_authorized") is False, f"fault_status_authorized:{fault_id}")
        _error(errors, row.get("fault_closed") is False, f"fault_closed:{fault_id}")

    authority = _mapping(state.get("authority"))
    for key in ("literature_search_executed_by_parent", "full_text_appraisal_executed_by_parent", "edge_proposals_built"):
        _error(errors, authority.get(key) is True, f"expected_parent_or_build_state_missing:{key}")
    for key in (
        "human_edge_review_completed", "typed_source_edges_created", "external_source_selected_as_support",
        "edge_warrants_created", "node_warrants_changed", "brittleness_recalculated",
        "fault_statuses_changed", "faults_closed", "claim_graph_seed_modified", "monograph_edited",
        "commit_created", "pushed",
    ):
        _error(errors, authority.get(key) is False, f"authority_promotion:{key}")
    for obj_name, obj in (("manifest", manifest), ("lock", lock), ("contract", contract)):
        _error(errors, _mapping(obj.get("authority")) == authority, f"authority_binding_mismatch:{obj_name}")

    return {
        "valid": not errors,
        "errors": errors,
        "status": state.get("status"),
        "next_gate": state.get("next_gate"),
        "counts": state.get("counts"),
    }


"""Fail-closed validation for the MOF-family typed source-edge proposals."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-proposals-mof-1-mof-2-mof-3-v0.1"
)
APPRAISAL_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1"
)
ADJUDICATION_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-internal-adjudication-mof-1-mof-2-mof-3-v0.1"
)
STATUS = "TYPED_SOURCE_EDGE_PROPOSALS_COMPLETE_HUMAN_REVIEW_NOT_STARTED"
NEXT_GATE = "HUMAN_MOF_1_MOF_2_MOF_3_TYPED_SOURCE_EDGE_REVIEW_DECISION"
PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1/manifest.json":
        "1a23de24f0a483ed4b1d9c2babde8d5ff97e749ea6c6e847adf4c8ba2330fd6d",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1/appraisal.lock.json":
        "2c57cda093483cc2ffdee4380fa1b89353336135228d9456b8138b8e96b13629",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1/claim-boundaries-readback.jsonl":
        "950d6bef269896507a636c4255f801698106ff190d210e9f10e251457e18b132",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1/discovered-source-registry.jsonl":
        "454317f0c675cf0c28c33a1ccf0f86eb0a0a5ea5991db6b43e9851736855eb62",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1/full-text-source-appraisals.jsonl":
        "28858423ae13191ccb9af711e07380002a418ec66b3352ca36db599b057d1b2d",
    "projects/structural-observability-theory/research-monograph/critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1/source-excerpts.jsonl":
        "25f06d582ba83e7747b4e440dd8d1d9af6a806ab316301eb530495eb2a8b4a1f",
    "projects/structural-observability-theory/research-monograph/critical-band-internal-adjudication-mof-1-mof-2-mof-3-v0.1/selected-internal-anchors.jsonl":
        "196143ebcafa1d2f8a4e2ca6e587cd90ac89bea6e580b70e9b9ba048a7661562",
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
    "selected_nodes": 3,
    "core_external_sources": 9,
    "claim_fragments": 11,
    "active_edge_proposals": 11,
    "positive_bounded_proposals": 9,
    "non_positive_boundary_proposals": 2,
    "deferred_no_edge_routes": 3,
    "review_items": 14,
    "pending_review_items": 14,
    "excluded_inherited_candidates": 27,
    "source_appraisal_readbacks": 12,
    "typed_edges": 0,
    "edge_warrants": 0,
    "node_warrant_changes": 0,
    "brittleness_recalculations": 0,
    "fault_status_changes": 0,
    "fault_closures": 0,
}
POSITIVE_CLASSES = {
    "BOUNDED_CONCEPTUAL_PRECEDENT",
    "BOUNDED_ARCHITECTURE_PRECEDENT",
    "BOUNDED_METHOD_SUPPORT",
    "BOUNDED_EMPIRICAL_PRECEDENT",
}
BOUNDARY_CLASSES = {"BOUNDARY_OR_LIMITATION"}
EXPECTED_PROPOSAL_IDS = {f"MOF123-EDGE-PROP-{value:04d}" for value in range(1, 12)}
EXPECTED_REVIEW_IDS = {f"MOF123-TEDGE-REV-{value:02d}" for value in range(1, 15)}
EXPECTED_DEFERRED_IDS = {f"MOF123-NOEDGE-{value:04d}" for value in range(1, 4)}
CORE_SOURCES = {
    "EXT-MOF1-MITRA-SUNDARAM-2018",
    "EXT-MOF1-ALEXANDRU-2017",
    "EXT-MOF2-WOOTTERS-1981",
    "EXT-MOF23-KRENER-IDE-2009",
    "EXT-MOF2-LIU-2016",
    "EXT-MOF23-GREBE-2021",
    "EXT-MOF3-PREISS-2016",
    "EXT-MOF3-ARRICHIELLO-2013",
    "EXT-MOF3-MEI-2024",
}
SUPPLEMENTAL_SOURCES = {
    "EXT-MOF1-KOCAK-2016",
    "EXT-MOF1-DAS-2019",
    "EXT-MOF2-KRIEGESKORTE-2008",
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


def validate_critical_band_mof123_typed_edge_proposals(package_dir: Path, repo_root: Path) -> dict[str, Any]:
    """Validate proposal lineage, scope, polarity, and closed authority gates."""

    errors: list[str] = []
    required = CONTENT_FILES | {"manifest.json", "edge-proposals.lock.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    actual = {path.name for path in package_dir.iterdir() if path.is_file()} if package_dir.is_dir() else set()
    _error(errors, actual == required, "package_file_roster_mismatch")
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
    _error(errors, state.get("mof1_status") == "E0_DEFINITION_FULL_TYPED_RELATION_UNSUPPORTED", "mof1_status_promoted")
    _error(errors, state.get("mof2_status") == "E0_MULTIPLE_DISTANCE_CONSTRUCTIONS_NOT_PROVEN_EQUIVALENT", "mof2_formula_equivalence_promoted")
    _error(errors, state.get("mof3_status") == "GENERAL_CLAIM_E0_INTERNAL_E2_PROXY_LINK_UNRESOLVED", "mof3_status_promoted")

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
        edge_class = _mapping(edge_classes.get(name))
        _error(errors, edge_class.get("may_support_full_node_claim") is False, f"full_node_class_promotion:{name}")
        _error(errors, edge_class.get("may_change_node_warrant") is False, f"node_warrant_class_promotion:{name}")

    fragments = _jsonl(package_dir / "claim-fragments.jsonl")
    fragment_by_id = {row.get("claim_fragment_id"): row for row in fragments}
    _error(errors, len(fragments) == 11 and len(fragment_by_id) == 11, "claim_fragment_roster_mismatch")
    _error(errors, sum(row.get("node_id") == "MOF-1" for row in fragments) == 2, "mof1_fragment_count_mismatch")
    _error(errors, sum(row.get("node_id") == "MOF-2" for row in fragments) == 4, "mof2_fragment_count_mismatch")
    _error(errors, sum(row.get("node_id") == "MOF-3" for row in fragments) == 5, "mof3_fragment_count_mismatch")
    for row in fragments:
        fragment_id = row.get("claim_fragment_id")
        _error(errors, row.get("full_node_claim") is False, f"fragment_full_node_promotion:{fragment_id}")
        _error(errors, bool(row.get("internal_anchor_ids")), f"fragment_missing_internal_anchor:{fragment_id}")
        _error(errors, bool(row.get("excluded_scope")), f"fragment_missing_excluded_scope:{fragment_id}")

    appraisal_root = repo_root / APPRAISAL_RELATIVE
    parent_sources = {row["source_id"]: row for row in _jsonl(appraisal_root / "discovered-source-registry.jsonl")}
    parent_appraisals = {(row["source_id"], row["node_id"]): row for row in _jsonl(appraisal_root / "full-text-source-appraisals.jsonl")}
    parent_excerpts = {row["excerpt_id"]: row for row in _jsonl(appraisal_root / "source-excerpts.jsonl")}
    anchor_root = repo_root / ADJUDICATION_RELATIVE
    parent_anchors = {row["anchor_id"]: row for row in _jsonl(anchor_root / "selected-internal-anchors.jsonl")}
    _error(errors, {source_id for source_id, row in parent_sources.items() if row.get("reading_priority") == "CORE"} == CORE_SOURCES, "parent_core_source_roster_mismatch")
    _error(errors, {source_id for source_id, row in parent_sources.items() if row.get("reading_priority") == "SUPPLEMENTAL"} == SUPPLEMENTAL_SOURCES, "parent_supplemental_source_roster_mismatch")

    proposals = _jsonl(package_dir / "typed-source-edge-proposals.jsonl")
    _error(errors, {row.get("proposal_id") for row in proposals} == EXPECTED_PROPOSAL_IDS, "proposal_id_roster_mismatch")
    _error(errors, {row.get("claim_fragment_id") for row in proposals} == set(fragment_by_id), "proposal_fragment_binding_not_one_to_one")
    _error(errors, {row.get("external_source_id") for row in proposals} == CORE_SOURCES, "active_source_roster_mismatch")
    _error(errors, sum(row.get("positive_support") is True for row in proposals) == 9, "positive_proposal_count_mismatch")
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
            if anchor_id in parent_anchors:
                _error(errors, parent_anchors[anchor_id].get("node_id") == row.get("node_id"), f"proposal_cross_node_anchor:{proposal_id}:{anchor_id}")
        source_id = row.get("external_source_id")
        _error(errors, source_id in parent_sources, f"proposal_unknown_source:{proposal_id}")
        _error(errors, (source_id, row.get("node_id")) in parent_appraisals, f"proposal_unappraised_source_node:{proposal_id}")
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

    grebe_mof2 = next((row for row in proposals if row.get("external_source_id") == "EXT-MOF23-GREBE-2021" and row.get("node_id") == "MOF-2"), {})
    grebe_mof3 = next((row for row in proposals if row.get("external_source_id") == "EXT-MOF23-GREBE-2021" and row.get("node_id") == "MOF-3"), {})
    _error(errors, grebe_mof2.get("proposed_relation_type") == "BOUNDARY_OR_LIMITATION", "grebe_mof2_boundary_promoted")
    _error(errors, grebe_mof3.get("proposed_relation_type") == "BOUNDARY_OR_LIMITATION", "grebe_mof3_boundary_promoted")
    for source_id in ("EXT-MOF3-PREISS-2016", "EXT-MOF3-ARRICHIELLO-2013", "EXT-MOF3-MEI-2024"):
        row = next((item for item in proposals if item.get("external_source_id") == source_id), {})
        _error(errors, row.get("proposed_relation_type") == "BOUNDED_EMPIRICAL_PRECEDENT", f"mof3_empirical_class_mismatch:{source_id}")
        _error(errors, "generic" in " ".join(row.get("prohibited_inferences", [])).lower() or "general" in " ".join(row.get("prohibited_inferences", [])).lower(), f"mof3_generalization_boundary_missing:{source_id}")

    deferred = _jsonl(package_dir / "deferred-no-edge-routes.jsonl")
    _error(errors, {row.get("deferred_id") for row in deferred} == EXPECTED_DEFERRED_IDS, "deferred_id_roster_mismatch")
    _error(errors, {row.get("external_source_id") for row in deferred} == SUPPLEMENTAL_SOURCES, "deferred_source_roster_mismatch")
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
    _error(errors, len(review_items) == 14, "review_item_count_mismatch")
    for row in review_items:
        review_id = row.get("review_item_id")
        _error(errors, row.get("review_status") == "PENDING", f"review_status_promotion:{review_id}")
        _error(errors, row.get("reviewer_disposition") == "PENDING", f"reviewer_disposition_promotion:{review_id}")
        _error(errors, row.get("permitted_dispositions") == ["ACCEPT_PROPOSED", "REVISE", "REJECT"], f"review_disposition_roster_mismatch:{review_id}")
        if row.get("item_type") == "ACTIVE_EDGE_PROPOSAL":
            proposal = next((item for item in proposals if item.get("review_item_id") == review_id), {})
            _error(errors, row.get("proposal_id") == proposal.get("proposal_id"), f"review_proposal_binding_mismatch:{review_id}")
            _error(errors, row.get("source_id") == proposal.get("external_source_id"), f"review_proposal_source_mismatch:{review_id}")
        elif row.get("item_type") == "DEFERRED_NO_EDGE":
            deferred_row = next((item for item in deferred if item.get("review_item_id") == review_id), {})
            _error(errors, row.get("deferred_id") == deferred_row.get("deferred_id"), f"review_deferred_binding_mismatch:{review_id}")
            _error(errors, row.get("source_id") == deferred_row.get("external_source_id"), f"review_deferred_source_mismatch:{review_id}")
        else:
            errors.append(f"review_item_type_invalid:{review_id}")

    _error(errors, decision_template.get("review_status") == "NOT_REVIEWED", "decision_template_review_promotion")
    _error(errors, decision_template.get("overall_disposition") == "PENDING", "decision_template_overall_promotion")
    template_items = decision_template.get("items") if isinstance(decision_template.get("items"), list) else []
    _error(errors, {row.get("review_item_id") for row in template_items if isinstance(row, Mapping)} == EXPECTED_REVIEW_IDS, "decision_template_item_roster_mismatch")
    for row in template_items:
        _error(errors, _mapping(row).get("disposition") == "PENDING", f"decision_template_item_promotion:{_mapping(row).get('review_item_id')}")

    readback = _jsonl(package_dir / "source-appraisal-readback.jsonl")
    _error(errors, len(readback) == 12, "source_readback_count_mismatch")
    _error(errors, {row.get("source_id") for row in readback} == set(parent_sources), "source_readback_roster_mismatch")
    for row in readback:
        source_id = row.get("source_id")
        _error(errors, row.get("full_text_sha256") == parent_sources[source_id].get("full_text_sha256"), f"source_readback_digest_mismatch:{source_id}")
        _error(errors, row.get("support_status") == "NO_TYPED_EDGE_NO_WARRANT", f"source_readback_promotion:{source_id}")
        if source_id in CORE_SOURCES:
            _error(errors, bool(row.get("active_proposal_ids")) and not row.get("deferred_route_ids"), f"core_source_route_mismatch:{source_id}")
        if source_id in SUPPLEMENTAL_SOURCES:
            _error(errors, bool(row.get("deferred_route_ids")) and not row.get("active_proposal_ids"), f"supplemental_source_route_mismatch:{source_id}")

    excluded = _jsonl(package_dir / "excluded-candidate-readback.jsonl")
    _error(errors, len(excluded) == 27, "excluded_candidate_count_mismatch")
    for row in excluded:
        intake_id = row.get("intake_id")
        _error(errors, str(row.get("decision", "")).startswith("EXCLUDE"), f"excluded_candidate_promotion:{intake_id}")
        _error(errors, row.get("typed_edge_created") is False, f"excluded_candidate_edge_created:{intake_id}")
        _error(errors, row.get("warrant_status") == "NO_WARRANT", f"excluded_candidate_warrant_created:{intake_id}")

    fault_rows = _jsonl(package_dir / "fault-routing-readback.jsonl")
    _error(errors, len(fault_rows) == 1, "fault_route_count_mismatch")
    fault = fault_rows[0] if fault_rows else {}
    _error(errors, fault.get("fault_mapping_status") == "NO_DIRECT_FAULT_BINDING_IDENTIFIED", "direct_fault_binding_invented")
    _error(errors, fault.get("status_change_authorized") is False, "fault_status_authorized")
    _error(errors, fault.get("fault_status_changed") is False, "fault_status_changed")
    _error(errors, fault.get("fault_closed") is False, "fault_closed")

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
        "mof1_status": state.get("mof1_status"),
        "mof2_status": state.get("mof2_status"),
        "mof3_status": state.get("mof3_status"),
    }

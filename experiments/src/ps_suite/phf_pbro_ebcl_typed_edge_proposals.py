"""Fail-closed validation for PHF/PBRO/EBC-EBCL typed edge proposals."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "phf-pbro-ebcl-typed-source-edge-proposals-v0.1"
)
APPRAISAL_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "phf-pbro-ebcl-external-appraisal-v0.1"
)
SEED_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.7/artifacts"
)
PACKAGE_ID = "phf-pbro-ebcl-typed-source-edge-proposals-v0.1"
STATUS = "TYPED_SOURCE_EDGE_PROPOSALS_COMPLETE_HUMAN_REVIEW_NOT_STARTED"
NEXT_GATE = "HUMAN_PHF_PBRO_EBCL_TYPED_SOURCE_EDGE_REVIEW_DECISION"

PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/phf-pbro-ebcl-external-appraisal-v0.1/manifest.json": "d7dcae50f69047dca93bfab8817d303921b37cf0b0a812ef19dcf6f4782fe525",
    "projects/structural-observability-theory/research-monograph/phf-pbro-ebcl-external-appraisal-v0.1/appraisal.lock.json": "cd3c943252960919957b2d633fcd5e65f7ab086446c80ed5f936f25856b641a6",
    "projects/structural-observability-theory/research-monograph/phf-pbro-ebcl-external-appraisal-v0.1/claim-boundaries-readback.jsonl": "2e29fca251b40705a0ddd7a44a17de6ff878401d4f060decb4b8fd5522c1afe0",
    "projects/structural-observability-theory/research-monograph/phf-pbro-ebcl-external-appraisal-v0.1/source-registry.jsonl": "d039eaafa60da868f632c5e712a4136d6ac0403838fcd6c04a792f09fee995f2",
    "projects/structural-observability-theory/research-monograph/phf-pbro-ebcl-external-appraisal-v0.1/full-text-source-appraisals.jsonl": "e2fb3a66c83592f182f03d914fd4c334f6c9efa116777a4b7d938f375321a8b9",
    "projects/structural-observability-theory/research-monograph/phf-pbro-ebcl-external-appraisal-v0.1/source-excerpts.jsonl": "3c7e08cce68356c2328ece9e9314c188917540ad3eb1271960470a9101007015",
    "projects/structural-observability-theory/research-monograph/phf-pbro-ebcl-external-appraisal-v0.1/deduplication-map.jsonl": "fac043f503ab33e5cfc241b9b7640fde5e2732079aef6bbbb2f4f4d273e60b9c",
    "projects/structural-observability-theory/research-monograph/phf-pbro-ebcl-external-appraisal-v0.1/reading-list.jsonl": "691bd978db081af243531c21fb229f1ea7892fa3f366ac416580c195b0bb8ad3",
    "projects/structural-observability-theory/research-monograph/epistemic-array-evidence-seed-v0.7/artifacts/phf-pbro-ebcl-claim-fragments.jsonl": "b67a0a32b3461a6398cb5842202dee0ddc0f673fae9cce365d568737ddf4e9d3",
    "projects/structural-observability-theory/research-monograph/epistemic-array-evidence-seed-v0.7/artifacts/phf-pbro-ebcl-claim-node-routes.jsonl": "201c73610c35039d0b3926ca704f3b63b45d40d1941d475cba9889badbdc33b0",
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
    "internal-claim-anchors.jsonl",
    "proposal-report.md",
    "review-checklist.md",
    "review-items.jsonl",
    "source-appraisal-readback.jsonl",
    "source-excerpts-readback.jsonl",
    "typed-source-edge-proposals.jsonl",
}

POSITIVE_CLASSES = {
    "BOUNDED_FORMAL_PRECEDENT",
    "BOUNDED_METHOD_SUPPORT",
    "BOUNDED_EMPIRICAL_PRECEDENT",
}
BOUNDARY_CLASSES = {
    "BOUNDARY_OR_LIMITATION",
    "RIVAL_OR_NULL_BOUNDARY",
    "BACKGROUND_CONTEXT_BOUNDARY",
}

EXPECTED_BINDINGS = {
    "PPE-EDGE-PROP-0001": ("CLM-EBC-01", "EXT-EBC-CENTOLA-MACY-2007", "EXCERPT-PPE-01", "BOUNDED_FORMAL_PRECEDENT"),
    "PPE-EDGE-PROP-0002": ("CLM-EBC-01", "EXT-EBC-CONANT-ASHBY-1970", "EXCERPT-PPE-02", "BOUNDED_FORMAL_PRECEDENT"),
    "PPE-EDGE-PROP-0003": ("CLM-EBC-01", "EXT-EBC-GRANOVETTER-1978", "EXCERPT-PPE-03", "BOUNDED_FORMAL_PRECEDENT"),
    "PPE-EDGE-PROP-0004": ("CLM-EBCL-03", "EXT-EBC-KING-PAN-ROBERTS-2013", "EXCERPT-PPE-04", "BOUNDED_EMPIRICAL_PRECEDENT"),
    "PPE-EDGE-PROP-0005": ("CLM-EBCL-03", "EXT-EBC-KING-PAN-ROBERTS-2017", "EXCERPT-PPE-05", "BOUNDED_EMPIRICAL_PRECEDENT"),
    "PPE-EDGE-PROP-0006": ("CLM-EBCL-03", "EXT-EBC-STAR-GRIESEMER-1989", "EXCERPT-PPE-06", "BOUNDED_METHOD_SUPPORT"),
    "PPE-EDGE-PROP-0007": ("CLM-PBRO-05", "EXT-PBRO-ABRAMSKY-BRANDENBURGER-2011", "EXCERPT-PPE-07", "BOUNDED_FORMAL_PRECEDENT"),
    "PPE-EDGE-PROP-0008": ("CLM-PBRO-09", "EXT-PBRO-BARRETT-2007", "EXCERPT-PPE-08", "BOUNDARY_OR_LIMITATION"),
    "PPE-EDGE-PROP-0009": ("CLM-PBRO-07", "EXT-PBRO-CHIRIBELLA-2009", "EXCERPT-PPE-09", "BOUNDED_FORMAL_PRECEDENT"),
    "PPE-EDGE-PROP-0010": ("CLM-PBRO-05", "EXT-PBRO-FINE-1982", "EXCERPT-PPE-10", "BOUNDED_FORMAL_PRECEDENT"),
    "PPE-EDGE-PROP-0011": ("CLM-PBRO-07", "EXT-PBRO-MILZ-MODI-2021", "EXCERPT-PPE-11", "BOUNDED_METHOD_SUPPORT"),
    "PPE-EDGE-PROP-0012": ("CLM-PBRO-07", "EXT-PBRO-POLLOCK-2018", "EXCERPT-PPE-12", "BOUNDED_METHOD_SUPPORT"),
    "PPE-EDGE-PROP-0013": ("CLM-PBRO-03", "EXT-PBRO-SCHMID-2021", "EXCERPT-PPE-13", "BOUNDED_FORMAL_PRECEDENT"),
    "PPE-EDGE-PROP-0014": ("CLM-PBRO-09", "EXT-PBRO-SPEKKENS-2005", "EXCERPT-PPE-14", "BOUNDARY_OR_LIMITATION"),
    "PPE-EDGE-PROP-0015": ("CLM-PBRO-09", "EXT-PBRO-ZUREK-2009", "EXCERPT-PPE-15", "BACKGROUND_CONTEXT_BOUNDARY"),
    "PPE-EDGE-PROP-0016": ("CLM-PHF-09", "EXT-PHF-ASSRAN-2023", "EXCERPT-PPE-16", "BOUNDED_METHOD_SUPPORT"),
    "PPE-EDGE-PROP-0017": ("CLM-PHF-06", "EXT-PHF-FRADY-2020", "EXCERPT-PPE-17", "BOUNDARY_OR_LIMITATION"),
    "PPE-EDGE-PROP-0018": ("CLM-PHF-07", "EXT-PHF-JAEGLE-2021", "EXCERPT-PPE-18", "RIVAL_OR_NULL_BOUNDARY"),
    "PPE-EDGE-PROP-0019": ("CLM-PHF-06", "EXT-PHF-KANERVA-2009", "EXCERPT-PPE-19", "BOUNDARY_OR_LIMITATION"),
    "PPE-EDGE-PROP-0020": ("CLM-PHF-07", "EXT-PHF-LEE-2019", "EXCERPT-PPE-20", "RIVAL_OR_NULL_BOUNDARY"),
    "PPE-EDGE-PROP-0021": ("CLM-PHF-04", "EXT-PHF-LITTMAN-2001", "EXCERPT-PPE-21", "BOUNDED_FORMAL_PRECEDENT"),
    "PPE-EDGE-PROP-0022": ("CLM-PHF-04", "EXT-PHF-PERDIKARIS-2017", "EXCERPT-PPE-22", "BOUNDARY_OR_LIMITATION"),
    "PPE-EDGE-PROP-0023": ("CLM-PHF-06", "EXT-PHF-PLATE-1995", "EXCERPT-PPE-23", "BOUNDARY_OR_LIMITATION"),
}
EXPECTED_ACTIVE_SOURCES = {binding[1] for binding in EXPECTED_BINDINGS.values()}
EXPECTED_COVERED_CLAIMS = {binding[0] for binding in EXPECTED_BINDINGS.values()}
EXPECTED_COUNTS = {
    "internal_paper_families": 4,
    "external_source_families": 3,
    "internal_claims_read_back": 33,
    "internal_claim_passage_anchors": 33,
    "external_excerpt_anchors": 23,
    "claim_fragments": 23,
    "active_edge_proposals": 23,
    "positive_bounded_proposals": 14,
    "non_positive_boundary_proposals": 9,
    "deferred_no_edge_routes": 25,
    "review_items": 48,
    "pending_review_items": 48,
    "appraised_source_readbacks": 48,
    "claims_with_active_proposals": 10,
    "claims_without_active_proposals": 23,
    "typed_edges": 0,
    "edge_warrants": 0,
    "node_warrant_changes": 0,
    "graph_mutations": 0,
    "score_changes": 0,
    "brittleness_recalculations": 0,
    "fault_status_changes": 0,
    "fault_closures": 0,
    "monograph_edits": 0,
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


def validate_phf_pbro_ebcl_typed_edge_proposals(
    package_dir: Path, repo_root: Path
) -> dict[str, Any]:
    """Validate lineage, two-sided anchors, proposal bindings, and non-authority."""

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
    decision = _object(package_dir / "decision-record.template.json")

    for name, obj in (("manifest", manifest), ("lock", lock), ("contract", contract), ("state", state)):
        _error(errors, obj.get("package_id") == PACKAGE_ID, f"package_id_mismatch:{name}")
        _error(errors, obj.get("status") == STATUS, f"status_mismatch:{name}")
        _error(errors, obj.get("next_gate") == NEXT_GATE, f"next_gate_mismatch:{name}")
    _error(errors, state.get("overall_disposition") == "PENDING_HUMAN_REVIEW", "overall_disposition_promoted")
    _error(errors, state.get("deferred_rule") == "NO_FROZEN_EXTERNAL_EXCERPT_MEANS_NO_ACTIVE_EDGE_PROPOSAL", "deferred_rule_changed")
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
    for relation in expected_classes:
        definition = _mapping(edge_classes.get(relation))
        _error(errors, definition.get("positive_support") is (relation in POSITIVE_CLASSES), f"class_polarity_mismatch:{relation}")
        _error(errors, definition.get("may_support_full_internal_claim") is False, f"class_full_claim_promotion:{relation}")
        _error(errors, definition.get("may_change_node_warrant") is False, f"class_warrant_promotion:{relation}")

    appraisal = repo_root / APPRAISAL_RELATIVE
    seed = repo_root / SEED_RELATIVE
    parent_boundaries = _jsonl(appraisal / "claim-boundaries-readback.jsonl")
    parent_claims = _jsonl(seed / "phf-pbro-ebcl-claim-fragments.jsonl")
    parent_sources = {row["source_id"]: row for row in _jsonl(appraisal / "source-registry.jsonl")}
    parent_appraisals = {row["source_id"]: row for row in _jsonl(appraisal / "full-text-source-appraisals.jsonl")}
    parent_excerpts = {row["excerpt_id"]: row for row in _jsonl(appraisal / "source-excerpts.jsonl")}
    parent_claim_by_id = {row["claim_id"]: row for row in parent_claims}

    _error(errors, _jsonl(package_dir / "claim-boundaries-readback.jsonl") == parent_boundaries, "claim_boundary_readback_mismatch")
    _error(errors, _jsonl(package_dir / "internal-claim-anchors.jsonl") == parent_claims, "internal_claim_anchor_readback_mismatch")
    _error(errors, _jsonl(package_dir / "source-excerpts-readback.jsonl") == list(parent_excerpts.values()), "source_excerpt_readback_mismatch")

    fragments = _jsonl(package_dir / "claim-fragments.jsonl")
    fragment_by_id = {row.get("claim_fragment_id"): row for row in fragments}
    _error(errors, len(fragments) == 23 and len(fragment_by_id) == 23, "claim_fragment_roster_mismatch")
    for row in fragments:
        fragment_id = row.get("claim_fragment_id")
        claim = parent_claim_by_id.get(row.get("internal_claim_id"), {})
        _error(errors, bool(claim), f"fragment_unknown_internal_claim:{fragment_id}")
        _error(errors, row.get("internal_source_id") == claim.get("source_id"), f"fragment_internal_source_mismatch:{fragment_id}")
        _error(errors, row.get("internal_passage_id") == claim.get("passage_id"), f"fragment_internal_passage_mismatch:{fragment_id}")
        _error(errors, row.get("internal_locator") == claim.get("locator"), f"fragment_internal_locator_mismatch:{fragment_id}")
        _error(errors, row.get("candidate_node_ids") == claim.get("candidate_node_ids"), f"fragment_node_route_mismatch:{fragment_id}")
        _error(errors, row.get("full_internal_claim") is False, f"fragment_full_claim_promotion:{fragment_id}")
        _error(errors, bool(row.get("excluded_scope")), f"fragment_missing_excluded_scope:{fragment_id}")

    proposals = _jsonl(package_dir / "typed-source-edge-proposals.jsonl")
    proposal_by_id = {row.get("proposal_id"): row for row in proposals}
    _error(errors, len(proposals) == 23 and set(proposal_by_id) == set(EXPECTED_BINDINGS), "proposal_id_roster_mismatch")
    _error(errors, len({row.get("claim_fragment_id") for row in proposals}) == 23, "proposal_fragment_binding_not_one_to_one")
    _error(errors, {row.get("external_source_id") for row in proposals} == EXPECTED_ACTIVE_SOURCES, "active_source_roster_mismatch")
    _error(errors, sum(row.get("positive_support") is True for row in proposals) == 14, "positive_proposal_count_mismatch")
    _error(errors, sum(row.get("positive_support") is False for row in proposals) == 9, "boundary_proposal_count_mismatch")
    for row in proposals:
        proposal_id = row.get("proposal_id")
        expected = EXPECTED_BINDINGS.get(proposal_id)
        relation = row.get("proposed_relation_type")
        _error(errors, expected is not None, f"proposal_binding_missing:{proposal_id}")
        if expected is not None:
            _error(
                errors,
                (row.get("internal_claim_id"), row.get("external_source_id"), row.get("source_excerpt_id"), relation) == expected,
                f"proposal_binding_mismatch:{proposal_id}",
            )
        claim = parent_claim_by_id.get(row.get("internal_claim_id"), {})
        fragment = fragment_by_id.get(row.get("claim_fragment_id"), {})
        excerpt = parent_excerpts.get(row.get("source_excerpt_id"), {})
        _error(errors, row.get("internal_source_id") == claim.get("source_id"), f"proposal_internal_source_mismatch:{proposal_id}")
        _error(errors, row.get("internal_passage_id") == claim.get("passage_id"), f"proposal_internal_passage_mismatch:{proposal_id}")
        _error(errors, row.get("internal_locator") == claim.get("locator"), f"proposal_internal_locator_mismatch:{proposal_id}")
        _error(errors, row.get("internal_excerpt_sha256") == claim.get("source_excerpt_sha256"), f"proposal_internal_digest_mismatch:{proposal_id}")
        _error(errors, row.get("candidate_node_ids") == claim.get("candidate_node_ids"), f"proposal_node_route_mismatch:{proposal_id}")
        _error(errors, row.get("internal_claim_id") == fragment.get("internal_claim_id"), f"proposal_fragment_claim_mismatch:{proposal_id}")
        _error(errors, row.get("claim_fragment_text") == fragment.get("text"), f"proposal_fragment_text_mismatch:{proposal_id}")
        _error(errors, excerpt.get("source_id") == row.get("external_source_id"), f"proposal_excerpt_source_mismatch:{proposal_id}")
        _error(errors, row.get("source_locator") == excerpt.get("locator"), f"proposal_locator_mismatch:{proposal_id}")
        _error(errors, relation in POSITIVE_CLASSES | BOUNDARY_CLASSES, f"proposal_relation_invalid:{proposal_id}")
        expected_positive = relation in POSITIVE_CLASSES
        _error(errors, row.get("positive_support") is expected_positive, f"proposal_polarity_boolean_mismatch:{proposal_id}")
        _error(errors, row.get("polarity") == ("POSITIVE_BOUNDED" if expected_positive else "NON_POSITIVE_BOUNDARY"), f"proposal_polarity_mismatch:{proposal_id}")
        _error(errors, row.get("full_internal_claim_supported") is False, f"proposal_full_claim_promotion:{proposal_id}")
        _error(errors, row.get("decision_status") == "PENDING_HUMAN_REVIEW", f"proposal_review_promotion:{proposal_id}")
        _error(errors, row.get("proposal_disposition") == "ELIGIBLE_FOR_INDEPENDENT_HUMAN_REVIEW", f"proposal_disposition_promotion:{proposal_id}")
        _error(errors, row.get("typed_edge_created") is False, f"proposal_edge_created:{proposal_id}")
        _error(errors, row.get("edge_warrant_created") is False, f"proposal_warrant_created:{proposal_id}")
        _error(errors, row.get("node_warrant_changed") is False, f"proposal_node_warrant_changed:{proposal_id}")
        _error(errors, bool(row.get("limitation")), f"proposal_missing_limitation:{proposal_id}")
        _error(errors, bool(row.get("prohibited_inferences")), f"proposal_missing_prohibited_inference:{proposal_id}")
        _error(errors, bool(row.get("rejection_conditions")), f"proposal_missing_rejection_condition:{proposal_id}")

    expected_deferred_sources = set(parent_sources) - EXPECTED_ACTIVE_SOURCES
    deferred = _jsonl(package_dir / "deferred-no-edge-routes.jsonl")
    _error(errors, len(deferred) == 25, "deferred_count_mismatch")
    _error(errors, {row.get("external_source_id") for row in deferred} == expected_deferred_sources, "deferred_source_roster_mismatch")
    for row in deferred:
        deferred_id = row.get("deferred_id")
        _error(errors, row.get("proposed_relation_type") == "DEFERRED_NO_EDGE", f"deferred_relation_promotion:{deferred_id}")
        _error(errors, row.get("polarity") == "NONE" and row.get("positive_support") is False, f"deferred_polarity_promotion:{deferred_id}")
        _error(errors, row.get("decision_status") == "PENDING_HUMAN_REVIEW", f"deferred_review_promotion:{deferred_id}")
        _error(errors, row.get("typed_edge_created") is False, f"deferred_edge_created:{deferred_id}")
        _error(errors, row.get("edge_warrant_created") is False, f"deferred_warrant_created:{deferred_id}")
        _error(errors, row.get("node_warrant_changed") is False, f"deferred_node_warrant_changed:{deferred_id}")
        _error(errors, bool(row.get("reason")) and bool(row.get("future_activation_condition")), f"deferred_rationale_missing:{deferred_id}")
    _error(errors, {row.get("external_source_id") for row in proposals + deferred} == set(parent_sources), "source_route_partition_mismatch")

    coverage = _jsonl(package_dir / "boundary-coverage.jsonl")
    _error(errors, len(coverage) == 33, "coverage_count_mismatch")
    _error(errors, {row.get("internal_claim_id") for row in coverage} == set(parent_claim_by_id), "coverage_claim_roster_mismatch")
    for row in coverage:
        claim_id = row.get("internal_claim_id")
        proposal_ids = row.get("active_proposal_ids", [])
        expected_ids = sorted(proposal_id for proposal_id, binding in EXPECTED_BINDINGS.items() if binding[0] == claim_id)
        _error(errors, proposal_ids == expected_ids, f"coverage_binding_mismatch:{claim_id}")
        _error(errors, row.get("typed_edge_created") is False, f"coverage_edge_created:{claim_id}")
        _error(errors, row.get("warrant_status") == "NO_WARRANT", f"coverage_warrant_promotion:{claim_id}")
        expected_status = "ACTIVE_PROPOSAL_COVERED_PENDING_HUMAN_REVIEW" if claim_id in EXPECTED_COVERED_CLAIMS else "PRESERVED_INTERNAL_CLAIM_NO_EXTERNAL_EDGE_PROPOSED"
        _error(errors, row.get("coverage_status") == expected_status, f"coverage_status_mismatch:{claim_id}")

    readback = _jsonl(package_dir / "source-appraisal-readback.jsonl")
    _error(errors, len(readback) == 48 and {row.get("source_id") for row in readback} == set(parent_sources), "source_readback_roster_mismatch")
    for row in readback:
        source_id = row.get("source_id")
        source = parent_sources.get(source_id, {})
        appraisal_row = parent_appraisals.get(source_id, {})
        _error(errors, row.get("full_text_sha256") == source.get("full_text_sha256"), f"source_readback_digest_mismatch:{source_id}")
        _error(errors, row.get("parent_appraisal_decision") == appraisal_row.get("decision"), f"source_readback_decision_mismatch:{source_id}")
        _error(errors, row.get("support_status") == "NO_TYPED_EDGE_NO_WARRANT", f"source_readback_support_promotion:{source_id}")
        _error(errors, row.get("typed_edge_created") is False and row.get("warrant_status") == "NO_WARRANT", f"source_readback_authority_promotion:{source_id}")

    review_items = _jsonl(package_dir / "review-items.jsonl")
    expected_review_ids = {f"PPE-TEDGE-REV-{index:02d}" for index in range(1, 49)}
    _error(errors, len(review_items) == 48 and {row.get("review_item_id") for row in review_items} == expected_review_ids, "review_item_roster_mismatch")
    for row in review_items:
        review_id = row.get("review_item_id")
        _error(errors, row.get("review_status") == "PENDING", f"review_status_promotion:{review_id}")
        _error(errors, row.get("reviewer_disposition") == "PENDING", f"reviewer_disposition_promotion:{review_id}")
        _error(errors, row.get("permitted_dispositions") == ["ACCEPT_PROPOSED", "REVISE", "REJECT"], f"review_disposition_roster_mismatch:{review_id}")

    _error(errors, decision.get("package_id") == PACKAGE_ID, "decision_template_package_mismatch")
    _error(errors, decision.get("review_status") == "NOT_REVIEWED", "decision_template_review_promotion")
    _error(errors, decision.get("overall_disposition") == "PENDING", "decision_template_overall_promotion")
    template_items = decision.get("items") if isinstance(decision.get("items"), list) else []
    _error(errors, len(template_items) == 48 and {row.get("review_item_id") for row in template_items if isinstance(row, Mapping)} == expected_review_ids, "decision_template_item_roster_mismatch")
    for row in template_items:
        item = _mapping(row)
        _error(errors, item.get("disposition") == "PENDING", f"decision_template_item_promotion:{item.get('review_item_id')}")

    authority = _mapping(state.get("authority"))
    for key in (
        "literature_search_executed_by_parent",
        "full_text_appraisal_executed_by_parent",
        "internal_claim_passages_bound",
        "external_excerpt_anchors_bound",
        "edge_proposals_built",
    ):
        _error(errors, authority.get(key) is True, f"expected_build_state_missing:{key}")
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
        "v0_8_seed_created",
        "commit_created",
        "pushed",
        "merged",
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

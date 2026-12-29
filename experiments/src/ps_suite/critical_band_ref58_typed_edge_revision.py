"""Fail-closed validation for the materialized REF-5 item-02 revision."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

from ps_suite.critical_band_ref58_typed_edge_review_decision import (
    validate_ref58_typed_edge_review_decision_package,
)


STATUS = "REF58_TYPED_SOURCE_EDGE_REVISION_MATERIALIZED_INTEGRATION_NOT_EXECUTED"
NEXT_GATE = "BUILD_REF58_TYPED_SOURCE_EDGE_INTEGRATION_ARTIFACT"
REVISION_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-revision-ref-5-ref-8-v0.1"
)
DECISION_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-review-decision-ref-5-ref-8-v0.1"
)
PROPOSAL_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-proposals-ref-5-ref-8-v0.1"
)
REVISION_LOCK_SHA256 = "21b90c191965250f50d97ddf0217e0551fd860445421d6f4f884ad2992cbcf03"
PARENT_BINDINGS = {
    "decision_manifest_sha256": (
        f"{DECISION_PACKAGE_RELATIVE}/manifest.json",
        "e44a0eda5f4916f56c8b87cc155604e1a748e42a93b816e7a2d8ed623da4e5c3",
    ),
    "decision_lock_sha256": (
        f"{DECISION_PACKAGE_RELATIVE}/decision.lock.json",
        "395d568f76b6c63d0d1e2d68df951d03ccfa3b9a1a53d43a35e6c315e86e666f",
    ),
    "decision_record_sha256": (
        f"{DECISION_PACKAGE_RELATIVE}/decision-record.json",
        "17c28e81475bb2daeb1dacd3a742af6daeed57bb83c8655af77d85e608b05a34",
    ),
    "revision_specification_sha256": (
        f"{DECISION_PACKAGE_RELATIVE}/revision-specification.json",
        "5265c26d809e0fb23b7623a189ae6154511ecec1988da6d10e551d1b2dfcf9c5",
    ),
    "proposal_manifest_sha256": (
        f"{PROPOSAL_PACKAGE_RELATIVE}/manifest.json",
        "d2ce3eacabe54c8f860fb48ccdee5dc16a0e8ddf7e8c3a8c38e6a8296107753c",
    ),
    "proposal_lock_sha256": (
        f"{PROPOSAL_PACKAGE_RELATIVE}/edge-proposals.lock.json",
        "236c99ce962a5f74bf4c663a46ab3aa80d3a959fd81e467fe91198f60234bfbd",
    ),
    "claim_fragments_sha256": (
        f"{PROPOSAL_PACKAGE_RELATIVE}/claim-fragments.jsonl",
        "2fee0d1a6ea47d1a791a9711a51ec711b35ce829f610ce019da21972c420b110",
    ),
    "typed_source_edge_proposals_sha256": (
        f"{PROPOSAL_PACKAGE_RELATIVE}/typed-source-edge-proposals.jsonl",
        "95956b8d890f8315572d8800c61e795d8feb9413f72bd80f3373e47b397510a2",
    ),
    "review_items_sha256": (
        f"{PROPOSAL_PACKAGE_RELATIVE}/review-items.jsonl",
        "b712945d48b5ae29c4f1f478f98f3c7c9cb0df620ef92506c3346f93e8ba75f9",
    ),
    "deferred_no_edge_routes_sha256": (
        f"{PROPOSAL_PACKAGE_RELATIVE}/deferred-no-edge-routes.jsonl",
        "8ac0868c0a3eb84499add825c3b5fb0e126b839aff4374feba39e604b0d6dd74",
    ),
}
CONTENT_FILES = {
    "README.md",
    "revised-claim-fragment.json",
    "revised-edge-proposal.json",
    "review-resolution-register.jsonl",
    "revision-state.json",
}
EXPECTED_MANIFEST_PATHS = {
    "experiments/src/ps_suite/critical_band_ref58_typed_edge_revision.py",
    "experiments/scripts/validate_critical_band_ref58_typed_edge_revision.py",
    "experiments/tests/test_critical_band_ref58_typed_edge_revision.py",
    *(f"{REVISION_PACKAGE_RELATIVE}/{name}" for name in CONTENT_FILES),
    f"{REVISION_PACKAGE_RELATIVE}/revision.lock.json",
}
EXPECTED_REVIEW_IDS = {f"REF58-TEDGE-REV-{value:02d}" for value in range(1, 13)}
EXPECTED_ACTIVE_PROPOSAL_IDS = {f"REF58-EDGE-PROP-{value:04d}" for value in range(1, 10)}
EXPECTED_DEFERRED_IDS = {f"REF58-NOEDGE-{value:04d}" for value in range(1, 4)}
EXPECTED_COUNTS = {
    "selected_nodes": 2,
    "review_items_resolved": 12,
    "accepted_parent_active_proposals": 8,
    "materialized_revised_active_proposals": 1,
    "active_proposals_ready_for_separate_integration_artifact": 9,
    "accepted_deferred_no_edge_routes": 3,
    "typed_edges": 0,
    "edge_warrants": 0,
    "node_warrant_changes": 0,
    "brittleness_recalculations": 0,
    "fault_status_changes": 0,
    "fault_closures": 0,
}
EXPECTED_AUTHORITY = {
    "human_edge_review_completed_by_parent": True,
    "required_revision_materialized": True,
    "separate_integration_artifact_eligible": True,
    "typed_edge_integration_executed": False,
    "typed_source_edges_created": False,
    "external_source_warrant_granted": False,
    "edge_warrants_created": False,
    "node_warrants_changed": False,
    "brittleness_recalculated": False,
    "fault_statuses_changed": False,
    "faults_closed": False,
    "claim_graph_seed_modified": False,
    "monograph_edited": False,
    "publication_authorized": False,
    "commit_created": False,
    "pushed": False,
}
PROHIBITED_PATHS = {
    "typed-source-edges.jsonl",
    "typed-edges.jsonl",
    "edge-warrants.jsonl",
    "node-warrants.jsonl",
    "brittleness-recalculation.json",
    "fault-status-updates.jsonl",
    "integration.lock.json",
    "publication-package.json",
}
OLD_CLAIM = "A reference is not feasible, safe, or admissible merely because it is desired."
REVISED_CLAIM = (
    "A desired reference command is not necessarily admissible under the declared "
    "state and control constraints."
)
REVISED_LIMITATION = (
    "This is a control-domain admissibility boundary. Feasibility and safety remain "
    "separate questions and cannot be inferred from desire alone."
)
REQUIRED_PROHIBITED_INFERENCE = "The source establishes a general feasibility or safety theorem."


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


def validate_ref58_typed_edge_revision_package(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate exact revision materialization while keeping integration closed."""

    errors: list[str] = []
    required = CONTENT_FILES | {"manifest.json", "revision.lock.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_revision_file:{name}")
    if errors:
        return {
            "valid": False,
            "status": "INVALID_REF58_TYPED_EDGE_REVISION_PACKAGE",
            "errors": errors,
        }

    decision_package = repo_root / DECISION_PACKAGE_RELATIVE
    parent_validation = validate_ref58_typed_edge_review_decision_package(
        decision_package,
        repo_root,
    )
    _error(errors, parent_validation.get("valid") is True, "parent_review_decision_invalid")
    _error(errors, parent_validation.get("revision_materialized") is False, "parent_revision_state_promoted")
    _error(errors, parent_validation.get("typed_edge_integration_authorized") is False, "parent_integration_state_promoted")

    proposal_package = repo_root / PROPOSAL_PACKAGE_RELATIVE
    lock = _object(package_dir / "revision.lock.json")
    manifest = _object(package_dir / "manifest.json")
    state = _object(package_dir / "revision-state.json")
    fragment = _object(package_dir / "revised-claim-fragment.json")
    proposal = _object(package_dir / "revised-edge-proposal.json")
    resolutions = _jsonl(package_dir / "review-resolution-register.jsonl")

    _error(errors, sha256_file(package_dir / "revision.lock.json") == REVISION_LOCK_SHA256, "unexpected_revision_lock_hash")
    _error(errors, lock.get("status") == STATUS, "revision_lock_status_mismatch")
    _error(errors, lock.get("next_gate") == NEXT_GATE, "revision_lock_next_gate_mismatch")
    locked_files = _mapping(lock.get("files_sha256"))
    _error(errors, set(locked_files) == CONTENT_FILES, "revision_lock_file_set_mismatch")
    for name in sorted(CONTENT_FILES):
        _error(errors, locked_files.get(name) == sha256_file(package_dir / name), f"locked_revision_file_hash_mismatch:{name}")

    parent_bindings = _mapping(lock.get("parent_bindings"))
    _error(errors, set(parent_bindings) == set(PARENT_BINDINGS), "parent_binding_set_mismatch")
    for name, (relative, expected) in PARENT_BINDINGS.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent_binding:{relative}")
        _error(errors, parent_bindings.get(name) == expected, f"parent_binding_value_mismatch:{name}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_binding_hash_mismatch:{relative}")

    _error(errors, state.get("status") == STATUS, "revision_state_status_mismatch")
    _error(errors, state.get("next_gate") == NEXT_GATE, "revision_state_next_gate_mismatch")
    _error(errors, state.get("overall_disposition") == "REQUIRED_REVISION_MATERIALIZED", "revision_state_disposition_mismatch")
    _error(errors, state.get("terminology_status") == "PRA_EXPANSION_UNRESOLVED_DO_NOT_INVENT", "pra_expansion_promoted")
    _error(errors, _mapping(state.get("counts")) == EXPECTED_COUNTS, "revision_state_counts_mismatch")
    _error(errors, _mapping(state.get("authority")) == EXPECTED_AUTHORITY, "revision_state_authority_mismatch")
    _error(errors, state.get("fault_statuses") == {"F04": "In Review", "F18": "Backlog", "F33": "Backlog"}, "fault_status_mismatch")

    parent_fragments = {
        row["claim_fragment_id"]: row
        for row in _jsonl(proposal_package / "claim-fragments.jsonl")
    }
    parent_proposals = {
        row["proposal_id"]: row
        for row in _jsonl(proposal_package / "typed-source-edge-proposals.jsonl")
    }
    parent_fragment = parent_fragments.get("REF5-FRAGMENT-02", {})
    parent_proposal = parent_proposals.get("REF58-EDGE-PROP-0002", {})
    _error(errors, parent_fragment.get("text") == OLD_CLAIM, "parent_fragment_text_drift")
    _error(errors, parent_proposal.get("claim_fragment_text") == OLD_CLAIM, "parent_proposal_text_drift")

    _error(errors, fragment.get("record_version") == "critical-band-ref58-claim-fragment-revision.v0.1", "fragment_record_version_mismatch")
    _error(errors, fragment.get("revision_id") == "REF58-REVISION-0001", "fragment_revision_id_mismatch")
    _error(errors, fragment.get("materialization_status") == "HUMAN_APPROVED_REVISION_MATERIALIZED", "fragment_materialization_status_mismatch")
    _error(errors, fragment.get("claim_fragment_id") == "REF5-FRAGMENT-02", "fragment_id_mismatch")
    _error(errors, fragment.get("node_id") == "REF-5", "fragment_node_mismatch")
    _error(errors, fragment.get("superseded_text") == OLD_CLAIM, "fragment_superseded_text_mismatch")
    _error(errors, fragment.get("text") == REVISED_CLAIM, "fragment_revised_text_mismatch")
    _error(errors, fragment.get("internal_anchor_ids") == parent_fragment.get("internal_anchor_ids"), "fragment_anchor_binding_mismatch")
    _error(errors, fragment.get("full_node_claim") is False, "fragment_full_node_promotion")
    _error(errors, bool(fragment.get("excluded_scope")), "fragment_excluded_scope_missing")
    fragment_authority = _mapping(fragment.get("authority"))
    _error(errors, fragment_authority.get("revision_materialized") is True, "fragment_revision_not_materialized")
    for key in ("typed_edge_created", "edge_warrant_created", "node_warrant_changed", "brittleness_recalculated", "fault_status_changed"):
        _error(errors, fragment_authority.get(key) is False, f"fragment_authority_promoted:{key}")

    _error(errors, proposal.get("record_version") == "critical-band-ref58-edge-proposal-revision.v0.1", "proposal_record_version_mismatch")
    _error(errors, proposal.get("proposal_id") == "REF58-EDGE-PROP-0002", "proposal_id_mismatch")
    _error(errors, proposal.get("proposal_revision_id") == "REF58-EDGE-PROP-0002-R1", "proposal_revision_id_mismatch")
    _error(errors, proposal.get("revision_id") == "REF58-REVISION-0001", "proposal_revision_binding_mismatch")
    _error(errors, proposal.get("claim_fragment_id") == "REF5-FRAGMENT-02", "proposal_fragment_binding_mismatch")
    _error(errors, proposal.get("claim_fragment_text") == REVISED_CLAIM, "proposal_revised_text_mismatch")
    _error(errors, proposal.get("external_source_id") == parent_proposal.get("external_source_id"), "proposal_source_binding_mismatch")
    _error(errors, proposal.get("source_excerpt_id") == parent_proposal.get("source_excerpt_id"), "proposal_excerpt_binding_mismatch")
    _error(errors, proposal.get("source_locator") == parent_proposal.get("source_locator"), "proposal_locator_binding_mismatch")
    _error(errors, proposal.get("internal_anchor_ids") == parent_proposal.get("internal_anchor_ids"), "proposal_anchor_binding_mismatch")
    _error(errors, proposal.get("proposed_relation_type") == "BOUNDARY_OR_LIMITATION", "proposal_relation_promotion")
    _error(errors, proposal.get("polarity") == "NON_POSITIVE_BOUNDARY", "proposal_polarity_promotion")
    _error(errors, proposal.get("positive_support") is False, "proposal_positive_support_promotion")
    _error(errors, proposal.get("full_node_claim_supported") is False, "proposal_full_node_promotion")
    _error(errors, proposal.get("limitation") == REVISED_LIMITATION, "proposal_limitation_mismatch")
    _error(errors, REQUIRED_PROHIBITED_INFERENCE in _sequence(proposal.get("prohibited_inferences")), "proposal_required_prohibition_missing")
    _error(errors, proposal.get("eligible_for_separate_integration_artifact") is True, "proposal_integration_artifact_eligibility_missing")
    for key in ("typed_edge_integration_executed", "typed_edge_created", "edge_warrant_created", "node_warrant_changed", "brittleness_recalculated", "claim_graph_seed_modified", "monograph_edited"):
        _error(errors, proposal.get(key) is False, f"proposal_authority_promoted:{key}")
    decision_binding = _mapping(proposal.get("decision_binding"))
    _error(errors, decision_binding.get("decision_record_sha256") == PARENT_BINDINGS["decision_record_sha256"][1], "proposal_decision_hash_mismatch")
    _error(errors, decision_binding.get("overall_disposition") == "ACCEPT_ELEVEN_REVISE_ONE", "proposal_decision_disposition_mismatch")
    _error(errors, decision_binding.get("review_item_disposition") == "REVISE", "proposal_review_item_disposition_mismatch")
    _error(errors, decision_binding.get("revision_specification_sha256") == PARENT_BINDINGS["revision_specification_sha256"][1], "proposal_revision_spec_hash_mismatch")

    resolution_by_id = {row.get("review_item_id"): row for row in resolutions}
    _error(errors, len(resolutions) == 12 and set(resolution_by_id) == EXPECTED_REVIEW_IDS, "resolution_register_roster_mismatch")
    active_rows = [row for row in resolutions if row.get("eligible_for_separate_integration_artifact") is True]
    deferred_rows = [row for row in resolutions if row.get("item_type") == "DEFERRED_NO_EDGE"]
    _error(errors, len(active_rows) == 9, "resolution_active_count_mismatch")
    _error(errors, {row.get("proposal_id") for row in active_rows} == EXPECTED_ACTIVE_PROPOSAL_IDS, "resolution_active_proposal_roster_mismatch")
    _error(errors, len(deferred_rows) == 3, "resolution_deferred_count_mismatch")
    _error(errors, {row.get("deferred_id") for row in deferred_rows} == EXPECTED_DEFERRED_IDS, "resolution_deferred_roster_mismatch")
    revised_row = resolution_by_id.get("REF58-TEDGE-REV-02", {})
    _error(errors, revised_row.get("proposal_revision_id") == "REF58-EDGE-PROP-0002-R1", "resolution_revision_binding_mismatch")
    _error(errors, revised_row.get("resolution") == "HUMAN_APPROVED_REVISION_MATERIALIZED_FOR_SEPARATE_INTEGRATION_ARTIFACT", "resolution_revision_status_mismatch")
    for row in resolutions:
        review_id = row.get("review_item_id")
        _error(errors, row.get("typed_edge_created") is False, f"resolution_edge_created:{review_id}")
        _error(errors, row.get("edge_warrant_created") is False, f"resolution_warrant_created:{review_id}")

    _error(
        errors,
        lock.get("review_item_count") == 12
        and lock.get("accepted_parent_active_proposal_count") == 8
        and lock.get("materialized_revised_active_proposal_count") == 1
        and lock.get("active_proposal_integration_input_count") == 9
        and lock.get("accepted_deferred_no_edge_count") == 3
        and lock.get("typed_edge_count") == 0
        and lock.get("edge_warrant_count") == 0
        and lock.get("node_warrant_changed") is False
        and lock.get("brittleness_recalculated") is False
        and lock.get("fault_statuses") == {"F04": "In Review", "F18": "Backlog", "F33": "Backlog"}
        and lock.get("fault_closure_count") == 0
        and lock.get("claim_graph_seed_modified") is False
        and lock.get("monograph_edited") is False
        and lock.get("publication_authorized") is False
        and lock.get("commit_created") is False
        and lock.get("pushed") is False,
        "revision_gate_state_mismatch",
    )

    _error(errors, manifest.get("status") == STATUS, "manifest_status_mismatch")
    _error(errors, manifest.get("next_gate") == NEXT_GATE, "manifest_next_gate_mismatch")
    manifest_files = {
        str(_mapping(item).get("path")): str(_mapping(item).get("sha256"))
        for item in _sequence(manifest.get("files"))
    }
    _error(errors, set(manifest_files) == EXPECTED_MANIFEST_PATHS, "manifest_file_roster_mismatch")
    for relative, expected in manifest_files.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_manifest_file:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"manifest_file_hash_mismatch:{relative}")
    gate_result = _mapping(manifest.get("gate_result"))
    _error(
        errors,
        gate_result.get("materialized_revision_count") == 1
        and gate_result.get("active_proposal_integration_input_count") == 9
        and gate_result.get("accepted_deferred_no_edge_count") == 3
        and gate_result.get("typed_edge_count") == 0
        and gate_result.get("edge_warrant_count") == 0
        and gate_result.get("next_gate") == NEXT_GATE,
        "manifest_gate_result_mismatch",
    )

    for name in sorted(PROHIBITED_PATHS):
        _error(errors, not (package_dir / name).exists(), f"prohibited_integration_path_present:{name}")

    return {
        "valid": not errors,
        "status": STATUS if not errors else "INVALID_REF58_TYPED_EDGE_REVISION_PACKAGE",
        "errors": sorted(set(errors)),
        "review_item_count": 12,
        "materialized_revision_count": 1,
        "active_proposal_integration_input_count": 9,
        "accepted_deferred_no_edge_count": 3,
        "typed_edge_count": 0,
        "edge_warrant_count": 0,
        "node_warrant_changed": False,
        "brittleness_recalculated": False,
        "fault_status_changes": 0,
        "fault_closures": 0,
        "next_gate": NEXT_GATE,
    }

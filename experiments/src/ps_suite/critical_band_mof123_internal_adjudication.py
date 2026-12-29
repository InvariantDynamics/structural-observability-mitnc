"""Fail-closed validation for the MOF-1 / MOF-2 / MOF-3 internal adjudication."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-internal-adjudication-mof-1-mof-2-mof-3-v0.1"
)
INTAKE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-intake-mof-1-mof-2-mof-3-v0.1"
)
STATUS = "INTERNAL_PASSAGE_ADJUDICATION_COMPLETE_EXTERNAL_REVIEW_NOT_STARTED"
NEXT_GATE = "EXECUTE_MOF_1_MOF_2_MOF_3_EXTERNAL_LITERATURE_SEARCH_AND_FULL_TEXT_APPRAISAL"
SELECTED_NODE_IDS = ("MOF-1", "MOF-2", "MOF-3")
PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-intake-mof-1-mof-2-mof-3-v0.1/manifest.json":
        "1a39471b2c6981fabd6037f243e2a648e384f74f241c1901641fcdef9f56b89d",
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-intake-mof-1-mof-2-mof-3-v0.1/intake.lock.json":
        "ef599a4cfe7b4817efae8e319e8a2388185e7bf2998bc06e3e7545744d71d846",
}
EXPECTED_FILES = {
    "README.md",
    "adjudication-contract.json",
    "adjudication-report.md",
    "adjudication-state.json",
    "citation-and-terminology-gaps.jsonl",
    "citation-pullthrough.jsonl",
    "claim-boundaries.jsonl",
    "fault-routing-readback.jsonl",
    "internal-passage-adjudications.jsonl",
    "selected-internal-anchors.jsonl",
    "source-context-verification.jsonl",
    "source-file-readback.jsonl",
}
EXPECTED_COUNTS = {
    "selected_nodes": 3,
    "staged_passages": 34,
    "adjudicated_passages": 34,
    "retained_passages": 24,
    "excluded_passages": 10,
    "exact_primary_anchors": 3,
    "exact_lineage_anchors": 3,
    "formal_internal_anchors": 4,
    "partial_context_or_boundary_anchors": 14,
    "citation_pullthrough_records": 24,
    "attached_citation_markers": 0,
    "resolved_internal_references": 0,
    "source_readbacks": 13,
    "source_hash_matches": 13,
    "source_hash_mismatches": 0,
    "source_context_verifications": 7,
    "claim_boundaries": 3,
    "open_gaps": 8,
    "fault_routes": 1,
    "full_text_appraisals": 0,
    "typed_edges": 0,
    "edge_warrants": 0,
    "node_warrants": 0,
    "brittleness_recalculations": 0,
    "fault_status_changes": 0,
}
EXPECTED_EXCLUSIONS = {
    "MAP-MOF-1-03": "GENERIC_TYPE_SYSTEM_NO_MOF_CLAIM",
    "MAP-MOF-1-05": "DOMAIN_MISMATCH_EDGE_COMPETENCE",
    "MAP-MOF-1-06": "NO_MOF_CLAIM_CONTENT",
    "MAP-MOF-2-04": "SYMBOL_REGISTRY_NO_DISTANCE_CLAIM",
    "MAP-MOF-2-05": "DOMAIN_MISMATCH_EPISTEMIC_STATUS",
    "MAP-MOF-2-08": "DOMAIN_MISMATCH_GOVERNANCE",
    "MAP-MOF-3-05": "NO_DIFFICULTY_CLAIM",
    "MAP-MOF-3-06": "KEYWORD_COLLISION_INCONSISTENT",
    "MAP-MOF-3-07": "NO_DIFFICULTY_CLAIM",
    "MAP-MOF-3-08": "DOMAIN_MISMATCH_CLINICAL_MODEL",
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


def validate_critical_band_mof123_internal_adjudication(package_dir: Path, repo_root: Path) -> dict[str, Any]:
    """Validate decisions, source lineage, claim boundaries, locks, and non-authority state."""

    errors: list[str] = []
    required = EXPECTED_FILES | {"manifest.json", "adjudication.lock.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    if errors:
        return {"valid": False, "status": "INVALID_CRITICAL_BAND_MOF123_INTERNAL_ADJUDICATION", "errors": errors}

    for relative, expected in PARENT_HASHES.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_hash_mismatch:{relative}")

    manifest = _object(package_dir / "manifest.json")
    lock = _object(package_dir / "adjudication.lock.json")
    contract = _object(package_dir / "adjudication-contract.json")
    state = _object(package_dir / "adjudication-state.json")
    manifest_files = {str(row.get("file")): str(row.get("sha256")) for row in manifest.get("files", [])}
    actual_files = {
        path.name for path in package_dir.iterdir()
        if path.is_file() and path.name not in {"manifest.json", "adjudication.lock.json"}
    }
    _error(errors, set(manifest_files) == actual_files == EXPECTED_FILES, "manifest_file_set_mismatch")
    for name, digest in manifest_files.items():
        path = package_dir / name
        if path.is_file():
            _error(errors, sha256_file(path) == digest, f"manifest_hash_mismatch:{name}")
    _error(errors, lock.get("manifest_sha256") == sha256_file(package_dir / "manifest.json"), "lock_manifest_hash_mismatch")
    _error(errors, _mapping(lock.get("artifact_hashes")) == manifest_files, "lock_artifact_hash_set_mismatch")

    for record_name, record in (("manifest", manifest), ("lock", lock), ("contract", contract)):
        bindings = {str(row.get("path")): str(row.get("sha256")) for row in record.get("parent_bindings", [])}
        _error(errors, bindings == PARENT_HASHES, f"parent_binding_set_mismatch:{record_name}")
        _error(errors, record.get("status") == STATUS, f"status_mismatch:{record_name}")
        _error(errors, record.get("next_gate") == NEXT_GATE, f"next_gate_mismatch:{record_name}")
    _error(errors, state.get("status") == STATUS, "status_mismatch:state")
    _error(errors, state.get("next_gate") == NEXT_GATE, "next_gate_mismatch:state")
    for record_name, record in (("manifest", manifest), ("lock", lock), ("state", state)):
        _error(errors, _mapping(record.get("counts")) == EXPECTED_COUNTS, f"counts_mismatch:{record_name}")
        _error(errors, tuple(record.get("selected_node_ids", [])) == SELECTED_NODE_IDS, f"selected_nodes_mismatch:{record_name}")

    expected_authority = {
        "internal_passage_adjudication_executed": True,
        "internal_citation_pullthrough_executed": True,
        "literature_search_executed": False,
        "full_text_appraisal_executed": False,
        "external_source_selected": False,
        "typed_edge_created": False,
        "edge_warrant_granted": False,
        "claim_warrant_changed": False,
        "node_warrant_changed": False,
        "brittleness_recalculated": False,
        "fault_status_changed": False,
        "monograph_text_changed": False,
        "commit_created": False,
        "remote_state_changed": False,
        "publication_authorized": False,
    }
    for record_name, record in (("manifest", manifest), ("lock", lock), ("contract", contract), ("state", state)):
        _error(errors, _mapping(record.get("authority_boundary")) == expected_authority, f"authority_boundary_mismatch:{record_name}")

    intake_dir = repo_root / INTAKE_RELATIVE
    machine_parent = {row["mapping_id"]: row for row in _jsonl(intake_dir / "internal-passage-intake.jsonl")}
    supplemental_parent = {row["candidate_id"]: row for row in _jsonl(intake_dir / "supplemental-internal-anchor-candidates.jsonl")}
    adjudications = _jsonl(package_dir / "internal-passage-adjudications.jsonl")
    _error(errors, len(adjudications) == 34, "adjudication_count_mismatch")
    _error(errors, len({row.get("candidate_id") for row in adjudications}) == 34, "adjudication_candidate_identity_not_unique")
    for row in adjudications:
        candidate_id = str(row.get("candidate_id"))
        parent = _mapping(row.get("parent_candidate"))
        if row.get("candidate_kind") == "MACHINE_RANKED":
            _error(errors, parent == machine_parent.get(candidate_id), f"machine_parent_mismatch:{candidate_id}")
        else:
            _error(errors, parent == supplemental_parent.get(candidate_id), f"supplemental_parent_mismatch:{candidate_id}")
        _error(errors, row.get("decision") in {"RETAIN", "EXCLUDE"}, f"invalid_decision:{candidate_id}")
        _error(errors, row.get("warrant_status") == "NO_WARRANT", f"adjudication_warrant_promotion:{candidate_id}")
        _error(errors, row.get("citation_markers") == [] and row.get("resolved_internal_reference_ids") == [], f"unexpected_attached_citation:{candidate_id}")
    exclusions = {str(row.get("candidate_id")): str(row.get("fit_class")) for row in adjudications if row.get("decision") == "EXCLUDE"}
    _error(errors, exclusions == EXPECTED_EXCLUSIONS, "exclusion_set_or_reason_mismatch")
    retained = [row for row in adjudications if row.get("decision") == "RETAIN"]
    _error(errors, len(retained) == 24, "retained_count_mismatch")
    _error(
        errors,
        {node_id: sum(row.get("node_id") == node_id for row in retained) for node_id in SELECTED_NODE_IDS}
        == {"MOF-1": 9, "MOF-2": 8, "MOF-3": 7},
        "retained_count_by_node_mismatch",
    )
    exact_primary = {row.get("candidate_id") for row in retained if row.get("fit_class") == "EXACT_PRIMARY"}
    exact_lineage = {row.get("candidate_id") for row in retained if row.get("fit_class") == "EXACT_LINEAGE_DUPLICATE"}
    _error(errors, exact_primary == {"SUP-MOF-1-02", "SUP-MOF-2-02", "SUP-MOF-3-02"}, "exact_primary_anchor_mismatch")
    _error(errors, exact_lineage == {"SUP-MOF-1-01", "SUP-MOF-2-01", "SUP-MOF-3-01"}, "exact_lineage_anchor_mismatch")

    anchors = _jsonl(package_dir / "selected-internal-anchors.jsonl")
    _error(errors, len(anchors) == 24, "selected_anchor_count_mismatch")
    _error(errors, {row.get("adjudication_id") for row in anchors} == {row.get("adjudication_id") for row in retained}, "selected_anchor_adjudication_coverage_mismatch")
    citations = _jsonl(package_dir / "citation-pullthrough.jsonl")
    _error(errors, len(citations) == 24, "citation_pullthrough_count_mismatch")
    for row in citations:
        _error(
            errors,
            row.get("attached_citation_markers") == []
            and row.get("resolved_internal_reference_ids") == []
            and row.get("status") == "NO_ATTACHED_CITATION_IN_FROZEN_PASSAGE"
            and row.get("warrant_status") == "NO_WARRANT",
            f"citation_pullthrough_promotion:{row.get('pullthrough_id')}",
        )

    boundaries = {row["node_id"]: row for row in _jsonl(package_dir / "claim-boundaries.jsonl")}
    _error(errors, set(boundaries) == set(SELECTED_NODE_IDS), "claim_boundary_node_mismatch")
    for node_id, row in boundaries.items():
        _error(errors, str(row.get("status", "")).endswith("FROZEN_FOR_EXTERNAL_SEARCH"), f"claim_boundary_status_mismatch:{node_id}")
        _error(errors, row.get("citation_status") == "NO_ATTACHED_INTERNAL_CITATION" and row.get("warrant_status") == "NO_WARRANT", f"claim_boundary_promotion:{node_id}")
        _error(errors, row.get("exact_primary_anchor_id") == f"ANCHOR-SUP-{node_id}-02", f"primary_anchor_mismatch:{node_id}")
        _error(errors, row.get("exact_lineage_anchor_id") == f"ANCHOR-SUP-{node_id}-01", f"lineage_anchor_mismatch:{node_id}")
    _error(errors, boundaries.get("MOF-1", {}).get("terminology_status") == "MOF_WORLD_AND_MOF_FORMATION_MUST_REMAIN_TYPED_AND_DISTINCT", "mof_type_boundary_missing")
    _error(errors, boundaries.get("MOF-2", {}).get("terminology_status") == "MULTIPLE_DISTANCE_CONSTRUCTIONS_NOT_PROVEN_EQUIVALENT", "distance_equivalence_boundary_missing")
    _error(errors, boundaries.get("MOF-3", {}).get("terminology_status") == "POSITIVE_RELATION_AND_E2_PROXY_LINK_NOT_OPERATIONALIZED", "mof3_operationalization_boundary_missing")
    _error(errors, "General claim E0" in str(boundaries.get("MOF-3", {}).get("evidence_stage")), "mof3_general_e0_boundary_missing")

    gaps = {row["gap_id"]: row for row in _jsonl(package_dir / "citation-and-terminology-gaps.jsonl")}
    expected_gaps = {
        "GAP-MOF-1-ATTACHED-CITATION",
        "GAP-MOF-1-TYPED-OBJECT",
        "GAP-MOF-2-ATTACHED-CITATION",
        "GAP-MOF-2-CONSTRUCTION-EQUIVALENCE",
        "GAP-MOF-3-ATTACHED-CITATION",
        "GAP-MOF-3-OPERATIONALIZATION",
        "GAP-MOF-3-E2-PROXY-LINK",
        "GAP-MOF-3-RIVAL-NULL-BASELINES",
    }
    _error(errors, set(gaps) == expected_gaps, "gap_set_mismatch")
    _error(errors, gaps.get("GAP-MOF-3-OPERATIONALIZATION", {}).get("status") == "OPEN_BLOCKING", "mof3_operationalization_gap_not_blocking")
    _error(errors, gaps.get("GAP-MOF-3-E2-PROXY-LINK", {}).get("status") == "OPEN_BLOCKING", "mof3_proxy_gap_not_blocking")

    readbacks = {row["source_id"]: row for row in _jsonl(package_dir / "source-file-readback.jsonl")}
    _error(errors, len(readbacks) == 13, "source_readback_count_mismatch")
    _error(errors, all(row.get("hash_match") is True for row in readbacks.values()), "source_hash_mismatch_detected")
    _error(errors, readbacks.get("SRC-023", {}).get("readback_status") == "DIRECT_SOURCE_HASH_MATCH_EXACT_PRIMARY_ANCHORS_VERIFIED", "expanded_graph_primary_readback_not_verified")
    contexts = _jsonl(package_dir / "source-context-verification.jsonl")
    _error(errors, len(contexts) == 7, "source_context_count_mismatch")
    _error(errors, all(row.get("verification_status") == "HASH_MATCHED_SOURCE_CONTEXT_VERIFIED" and row.get("warrant_status") == "NO_WARRANT" for row in contexts), "source_context_promotion")

    faults = _jsonl(package_dir / "fault-routing-readback.jsonl")
    _error(errors, len(faults) == 1, "fault_route_count_mismatch")
    if faults:
        _error(errors, faults[0].get("fault_mapping_status") == "NO_DIRECT_FAULT_BINDING_IDENTIFIED", "direct_fault_binding_inferred")
        _error(errors, faults[0].get("status_change_authorized") is False and faults[0].get("fault_status_changed") is False and faults[0].get("fault_closed") is False, "fault_status_promotion")

    prohibited = {
        "external-search-results.jsonl",
        "source-appraisals.jsonl",
        "typed-edges.jsonl",
        "edge-warrants.jsonl",
        "node-warrants.jsonl",
        "brittleness-recalculation.jsonl",
        "fault-status-changes.jsonl",
        "monograph-integration.md",
    }
    _error(errors, not ({path.name for path in package_dir.iterdir()} & prohibited), "prohibited_downstream_output_present")

    return {
        "valid": not errors,
        "status": STATUS if not errors else "INVALID_CRITICAL_BAND_MOF123_INTERNAL_ADJUDICATION",
        "errors": errors,
        "selected_node_ids": list(SELECTED_NODE_IDS),
        "adjudicated_passages": len(adjudications),
        "retained_passages": len(retained),
        "excluded_passages": len(adjudications) - len(retained),
        "exact_primary_anchors": len(exact_primary),
        "attached_citation_markers": sum(len(row.get("attached_citation_markers", [])) for row in citations),
        "resolved_internal_references": sum(len(row.get("resolved_internal_reference_ids", [])) for row in citations),
        "source_hash_mismatches": sum(row.get("hash_match") is not True for row in readbacks.values()),
        "open_gaps": len(gaps),
        "full_text_appraisals": EXPECTED_COUNTS["full_text_appraisals"],
        "edge_warrants": EXPECTED_COUNTS["edge_warrants"],
        "fault_status_changes": EXPECTED_COUNTS["fault_status_changes"],
        "next_gate": NEXT_GATE,
    }

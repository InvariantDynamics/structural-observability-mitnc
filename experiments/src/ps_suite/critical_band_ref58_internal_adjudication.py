"""Fail-closed validation for the REF-5 / REF-8 internal adjudication."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-internal-adjudication-ref-5-ref-8-v0.1"
)
INTAKE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-intake-ref-5-ref-8-v0.1"
)
STATUS = "INTERNAL_PASSAGE_ADJUDICATION_COMPLETE_EXTERNAL_REVIEW_NOT_STARTED"
NEXT_GATE = "EXECUTE_REF_5_REF_8_EXTERNAL_LITERATURE_SEARCH_AND_FULL_TEXT_APPRAISAL"
SELECTED_NODE_IDS = ("REF-5", "REF-8")
PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-intake-ref-5-ref-8-v0.1/manifest.json":
        "2a79f4da3795acd5fe278dfa0e6eaf82e33eb12d5d9488f460edb97ef2d4e3c2",
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-intake-ref-5-ref-8-v0.1/intake.lock.json":
        "e2f71b169b83977d343429600711a527f6d5aa749d38edcd35a01a0fa1122b87",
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
    "selected_nodes": 2,
    "staged_passages": 20,
    "adjudicated_passages": 20,
    "retained_passages": 15,
    "excluded_passages": 5,
    "exact_primary_anchors": 2,
    "exact_lineage_anchors": 2,
    "partial_or_contextual_anchors": 11,
    "citation_pullthrough_records": 15,
    "attached_citation_markers": 0,
    "resolved_internal_references": 0,
    "source_readbacks": 12,
    "source_hash_matches": 11,
    "source_hash_mismatches": 1,
    "claim_boundaries": 2,
    "open_gaps": 3,
    "full_text_appraisals": 0,
    "typed_edges": 0,
    "edge_warrants": 0,
    "node_warrants": 0,
    "brittleness_recalculations": 0,
    "fault_closures": 0,
}
EXPECTED_EXCLUSIONS = {
    "MAP-REF-5-02": "NO_CLAIM_CONTENT",
    "MAP-REF-5-03": "NO_CLAIM_CONTENT",
    "MAP-REF-5-07": "WRONG_REFERENCE_CLASS",
    "MAP-REF-8-02": "NO_CLAIM_CONTENT",
    "MAP-REF-8-03": "DOMAIN_MISMATCH",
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


def validate_critical_band_ref58_internal_adjudication(package_dir: Path, repo_root: Path) -> dict[str, Any]:
    """Validate lineage, decisions, citation gaps, locks, and non-authority state."""

    errors: list[str] = []
    required = EXPECTED_FILES | {"manifest.json", "adjudication.lock.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    if errors:
        return {"valid": False, "status": "INVALID_CRITICAL_BAND_REF58_INTERNAL_ADJUDICATION", "errors": errors}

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

    expected_parents = PARENT_HASHES
    for record_name, record in (("manifest", manifest), ("lock", lock), ("contract", contract)):
        bindings = {str(row.get("path")): str(row.get("sha256")) for row in record.get("parent_bindings", [])}
        _error(errors, bindings == expected_parents, f"parent_binding_set_mismatch:{record_name}")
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
        "fault_closed": False,
        "monograph_text_changed": False,
        "action_authority_granted": False,
        "publication_authorized": False,
        "commit_created": False,
        "remote_push_performed": False,
    }
    for record_name, record in (("manifest", manifest), ("lock", lock), ("contract", contract), ("state", state)):
        _error(errors, _mapping(record.get("authority_boundary")) == expected_authority, f"authority_boundary_mismatch:{record_name}")

    intake_dir = repo_root / INTAKE_RELATIVE
    machine_parent = {row["mapping_id"]: row for row in _jsonl(intake_dir / "internal-passage-intake.jsonl")}
    supplemental_parent = {row["candidate_id"]: row for row in _jsonl(intake_dir / "supplemental-internal-anchor-candidates.jsonl")}
    adjudications = _jsonl(package_dir / "internal-passage-adjudications.jsonl")
    _error(errors, len(adjudications) == 20, "adjudication_count_mismatch")
    _error(errors, len({row.get("candidate_id") for row in adjudications}) == 20, "adjudication_candidate_identity_not_unique")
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
    _error(errors, len(retained) == 15, "retained_count_mismatch")
    exact_primary = [row for row in retained if row.get("fit_class") == "EXACT_PRIMARY"]
    exact_lineage = [row for row in retained if row.get("fit_class") == "EXACT_LINEAGE_DUPLICATE"]
    _error(errors, {row.get("candidate_id") for row in exact_primary} == {"SUP-REF-5-02", "SUP-REF-8-02"}, "exact_primary_anchor_mismatch")
    _error(errors, {row.get("candidate_id") for row in exact_lineage} == {"SUP-REF-5-01", "SUP-REF-8-01"}, "exact_lineage_anchor_mismatch")

    anchors = _jsonl(package_dir / "selected-internal-anchors.jsonl")
    _error(errors, len(anchors) == 15, "selected_anchor_count_mismatch")
    _error(errors, {row.get("adjudication_id") for row in anchors} == {row.get("adjudication_id") for row in retained}, "selected_anchor_adjudication_coverage_mismatch")

    citations = _jsonl(package_dir / "citation-pullthrough.jsonl")
    _error(errors, len(citations) == 15, "citation_pullthrough_count_mismatch")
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
        _error(errors, row.get("status") == "CLAIM_BOUNDARY_FROZEN_FOR_EXTERNAL_SEARCH", f"claim_boundary_status_mismatch:{node_id}")
        _error(errors, row.get("citation_status") == "NO_ATTACHED_INTERNAL_CITATION" and row.get("warrant_status") == "NO_WARRANT", f"claim_boundary_promotion:{node_id}")
    _error(errors, boundaries.get("REF-5", {}).get("exact_primary_anchor_id") == "ANCHOR-SUP-REF-5-02", "ref5_primary_anchor_mismatch")
    _error(errors, boundaries.get("REF-8", {}).get("exact_primary_anchor_id") == "ANCHOR-SUP-REF-8-02", "ref8_primary_anchor_mismatch")
    _error(errors, boundaries.get("REF-8", {}).get("terminology_status") == "PRA_EXPANSION_UNRESOLVED_DO_NOT_INVENT", "pra_boundary_missing")

    gaps = {row["gap_id"]: row for row in _jsonl(package_dir / "citation-and-terminology-gaps.jsonl")}
    _error(errors, set(gaps) == {"GAP-REF-5-ATTACHED-CITATION", "GAP-REF-8-ATTACHED-CITATION", "GAP-REF-8-PRA-EXPANSION"}, "gap_set_mismatch")
    _error(errors, gaps.get("GAP-REF-8-PRA-EXPANSION", {}).get("status") == "OPEN_DO_NOT_INVENT", "pra_gap_status_mismatch")

    readbacks = {row["source_id"]: row for row in _jsonl(package_dir / "source-file-readback.jsonl")}
    _error(errors, len(readbacks) == 12, "source_readback_count_mismatch")
    mismatch_ids = {source_id for source_id, row in readbacks.items() if row.get("hash_match") is False}
    _error(errors, mismatch_ids == {"SRC-022"}, "source_hash_mismatch_set_changed")
    _error(errors, readbacks.get("SRC-023", {}).get("readback_status") == "DIRECT_SOURCE_HASH_MATCH_VISUAL_EXACT_ANCHORS_VERIFIED", "expanded_graph_readback_not_verified")

    contexts = _jsonl(package_dir / "source-context-verification.jsonl")
    _error(errors, len(contexts) == 2 and all(row.get("passage_id") == "PASS-SRC-023-00024" for row in contexts), "source_context_verification_mismatch")
    _error(errors, all(row.get("citation_markers") == [] and row.get("warrant_status") == "NO_WARRANT" for row in contexts), "source_context_promotion")

    faults = {row["fault_id"]: row for row in _jsonl(package_dir / "fault-routing-readback.jsonl")}
    _error(errors, set(faults) == {"F04", "F18", "F33"}, "fault_route_set_mismatch")
    _error(errors, all(row.get("status_change_authorized") is False and row.get("fault_closed") is False for row in faults.values()), "fault_status_promotion")

    prohibited = {
        "external-search-results.jsonl",
        "source-appraisals.jsonl",
        "typed-edges.jsonl",
        "edge-warrants.jsonl",
        "node-warrants.jsonl",
        "brittleness-recalculation.jsonl",
        "fault-closures.jsonl",
        "monograph-integration.md",
    }
    _error(errors, not ({path.name for path in package_dir.iterdir()} & prohibited), "prohibited_downstream_output_present")

    return {
        "valid": not errors,
        "status": STATUS if not errors else "INVALID_CRITICAL_BAND_REF58_INTERNAL_ADJUDICATION",
        "errors": errors,
        "selected_node_ids": list(SELECTED_NODE_IDS),
        "adjudicated_passages": len(adjudications),
        "retained_passages": len(retained),
        "excluded_passages": len(adjudications) - len(retained),
        "exact_primary_anchors": len(exact_primary),
        "attached_citation_markers": sum(len(row.get("attached_citation_markers", [])) for row in citations),
        "resolved_internal_references": sum(len(row.get("resolved_internal_reference_ids", [])) for row in citations),
        "source_hash_mismatches": len(mismatch_ids),
        "full_text_appraisals": EXPECTED_COUNTS["full_text_appraisals"],
        "edge_warrants": EXPECTED_COUNTS["edge_warrants"],
        "fault_closures": EXPECTED_COUNTS["fault_closures"],
        "next_gate": NEXT_GATE,
    }

"""Fail-closed validation for the computational-observability external appraisal."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-external-appraisal-v0.1"
)
STATUS = "EXTERNAL_LITERATURE_SEARCH_AND_FULL_TEXT_APPRAISAL_COMPLETE_EDGE_WORK_NOT_STARTED"
NEXT_GATE = "BUILD_COMPOBS_1_TYPED_SOURCE_EDGE_PROPOSALS"
PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/computational-observability-node-adjudication-v0.1/manifest.json":
        "95105239c44105922c9c80defd8b0c0a898805acc87d971286759ae2e45d6933",
    "projects/structural-observability-theory/research-monograph/computational-observability-node-adjudication-v0.1/adjudication.lock.json":
        "23ba9b2e3f421120aaadc0f4fec9a70e4c16fc9a2a0ed10b41aa007dadb0d774",
}
CONTENT_FILES = {
    "README.md",
    "appraisal-contract.json",
    "appraisal-report.md",
    "appraisal-state.json",
    "claim-boundaries-readback.jsonl",
    "discovered-source-registry.jsonl",
    "full-text-source-appraisals.jsonl",
    "inherited-candidate-appraisals.jsonl",
    "reading-list.jsonl",
    "role-coverage.jsonl",
    "search-execution.jsonl",
    "source-excerpts.jsonl",
    "source-registry.jsonl",
    "unresolved-access-and-identity.jsonl",
}
EXPECTED_COUNTS = {
    "selected_nodes": 1,
    "claim_boundaries_read_back": 9,
    "search_executions": 8,
    "required_roles": 8,
    "roles_with_candidate_coverage": 8,
    "inherited_candidates_appraised": 20,
    "discovered_sources_registered": 5,
    "sources_appraised": 25,
    "full_text_sources_appraised": 23,
    "access_limited_sources_appraised": 2,
    "reading_list_entries": 25,
    "source_excerpts": 15,
    "typed_edges": 0,
    "edge_warrants": 0,
    "node_warrants": 0,
    "graph_mutations": 0,
    "brittleness_recalculations": 0,
    "fault_closures": 0,
}
EXPECTED_ROLES = {
    "PRIMARY_DEFINITIONAL_ANCHOR",
    "QUERY_AND_RESOURCE_RELATIVITY",
    "PREDICTIVE_EQUIVALENCE",
    "QUOTIENT_CLOSURE",
    "STRUCTURAL_SIMILITUDE",
    "EMPIRICAL_SHORTCUT_METHODOLOGY",
    "RIVAL_AND_NULL",
    "FORMAL_TERMINOLOGY",
}
EXPECTED_DISCOVERED_SOURCES = {
    "EXT-COMPOBS-WOLPERT-MACREADY-1997",
    "EXT-COMPOBS-GIRARD-PAPPAS-2011",
    "EXT-COMPOBS-DWORK-ETAL-2015",
    "EXT-COMPOBS-TARJAN-1985",
    "EXT-COMPOBS-LARSEN-SKOU-1989",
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


def validate_computational_observability_external_appraisal(
    package_dir: Path, repo_root: Path
) -> dict[str, Any]:
    """Validate lineage, source identity, role coverage, and non-authority state."""

    errors: list[str] = []
    required = CONTENT_FILES | {"manifest.json", "appraisal.lock.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    if errors:
        return {"valid": False, "errors": errors}

    manifest = _object(package_dir / "manifest.json")
    lock = _object(package_dir / "appraisal.lock.json")
    contract = _object(package_dir / "appraisal-contract.json")
    state = _object(package_dir / "appraisal-state.json")

    for obj_name, obj in (("manifest", manifest), ("lock", lock), ("contract", contract), ("state", state)):
        _error(errors, obj.get("status") == STATUS, f"status_mismatch:{obj_name}")
        _error(errors, obj.get("next_gate") == NEXT_GATE, f"next_gate_mismatch:{obj_name}")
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
    _error(errors, state.get("pce_locator_status") == "RESOLVED_TO_OFFICIAL_NKS_PAGES_715_717", "pce_locator_not_resolved")
    _error(
        errors,
        state.get("subalgebra_terminology_status") == "WITHHELD_PENDING_EXPLICIT_ALGEBRAIC_STRUCTURE",
        "subalgebra_terminology_promoted",
    )

    boundaries = _jsonl(package_dir / "claim-boundaries-readback.jsonl")
    _error(errors, len(boundaries) == 9, "claim_boundary_count_mismatch")
    _error(errors, {row.get("boundary_id") for row in boundaries} == {f"CB-COMPOBS-{index:03d}" for index in range(1, 10)}, "claim_boundary_roster_mismatch")
    for row in boundaries:
        _error(errors, row.get("warrant_status") == "NO_WARRANT", f"claim_boundary_warrant_promotion:{row.get('boundary_id')}")

    searches = _jsonl(package_dir / "search-execution.jsonl")
    _error(errors, len(searches) == 8, "search_count_mismatch")
    _error(errors, {row.get("role") for row in searches} == EXPECTED_ROLES, "search_role_roster_mismatch")
    for row in searches:
        _error(errors, row.get("scope") == "BOUNDED_TARGETED_SEED_SEARCH_NOT_SYSTEMATIC_REVIEW", f"search_scope_promotion:{row.get('search_id')}")
        _error(errors, bool(row.get("result_source_ids")), f"search_without_result:{row.get('search_id')}")

    inherited = _jsonl(package_dir / "inherited-candidate-appraisals.jsonl")
    _error(errors, len(inherited) == 20, "inherited_appraisal_count_mismatch")
    _error(errors, {row.get("citation_id") for row in inherited} == {f"CIT-CE-{index:03d}" for index in range(1, 21)}, "inherited_appraisal_roster_mismatch")
    for row in inherited:
        _error(errors, row.get("identity_status") == "PRIMARY_IDENTITY_VERIFIED", f"inherited_identity_unverified:{row.get('citation_id')}")
        _error(errors, bool(row.get("locators")), f"inherited_locator_missing:{row.get('citation_id')}")
        _error(errors, bool(row.get("limitation")), f"inherited_limitation_missing:{row.get('citation_id')}")
        _error(errors, "NOT_SUPPORT" in str(row.get("decision")), f"inherited_support_promotion:{row.get('citation_id')}")
        _error(errors, row.get("typed_edge_created") is False, f"inherited_edge_promotion:{row.get('citation_id')}")
        _error(errors, row.get("warrant_status") == "NO_WARRANT", f"inherited_warrant_promotion:{row.get('citation_id')}")

    sources = _jsonl(package_dir / "source-registry.jsonl")
    _error(errors, len(sources) == 25, "source_registry_count_mismatch")
    source_ids = {row.get("source_id") for row in sources}
    _error(errors, len(source_ids) == 25, "source_registry_duplicate_id")
    for row in sources:
        source_id = row.get("source_id")
        _error(errors, bool(row.get("citation")), f"source_citation_missing:{source_id}")
        _error(errors, bool(row.get("landing_page_url")), f"source_landing_page_missing:{source_id}")
        _error(errors, bool(row.get("roles")), f"source_roles_missing:{source_id}")
        _error(errors, row.get("route_status") == "READING_LIST_CANDIDATE_NOT_SUPPORT", f"source_support_promotion:{source_id}")
        if row.get("full_text_access") not in {
            "OFFICIAL_ONLINE_TEXT", "PUBLISHER_PREVIEW_ONLY", "PUBLISHER_METADATA_AND_ABSTRACT_ONLY"
        }:
            digest = row.get("full_text_sha256")
            _error(errors, isinstance(digest, str) and len(digest) == 64, f"source_digest_invalid:{source_id}")

    discovered = _jsonl(package_dir / "discovered-source-registry.jsonl")
    _error(errors, len(discovered) == 5, "discovered_source_count_mismatch")
    _error(errors, {row.get("source_id") for row in discovered} == EXPECTED_DISCOVERED_SOURCES, "discovered_source_roster_mismatch")

    appraisals = _jsonl(package_dir / "full-text-source-appraisals.jsonl")
    _error(errors, len(appraisals) == 25, "source_appraisal_count_mismatch")
    _error(errors, {row.get("source_id") for row in appraisals} == source_ids, "source_appraisal_roster_mismatch")
    _error(errors, sum(row.get("full_text_status") == "FULL_TEXT_APPRAISED" for row in appraisals) == 23, "full_text_appraisal_count_mismatch")
    _error(errors, sum(row.get("full_text_status") == "ACCESS_LIMITED_APPRAISAL" for row in appraisals) == 2, "access_limited_appraisal_count_mismatch")
    for row in appraisals:
        source_id = row.get("source_id")
        _error(errors, bool(row.get("locators")), f"appraisal_locator_missing:{source_id}")
        _error(errors, bool(row.get("claim_fit")), f"appraisal_claim_fit_missing:{source_id}")
        _error(errors, bool(row.get("limitation")), f"appraisal_limitation_missing:{source_id}")
        _error(errors, "NOT_SUPPORT" in str(row.get("decision")), f"appraisal_support_promotion:{source_id}")
        _error(errors, row.get("typed_edge_created") is False, f"appraisal_edge_promotion:{source_id}")
        _error(errors, row.get("warrant_status") == "NO_WARRANT", f"appraisal_warrant_promotion:{source_id}")

    coverage = _jsonl(package_dir / "role-coverage.jsonl")
    _error(errors, len(coverage) == 8, "role_coverage_count_mismatch")
    _error(errors, {row.get("role") for row in coverage} == EXPECTED_ROLES, "role_coverage_roster_mismatch")
    for row in coverage:
        _error(errors, bool(row.get("source_ids")), f"empty_role_coverage:{row.get('role')}")
        _error(errors, bool(row.get("full_text_source_ids")), f"role_without_full_text:{row.get('role')}")
        _error(errors, row.get("coverage") == "CANDIDATE_COVERED_NOT_WARRANTED", f"role_coverage_promoted:{row.get('role')}")

    reading = _jsonl(package_dir / "reading-list.jsonl")
    _error(errors, len(reading) == 25, "reading_list_count_mismatch")
    _error(errors, {row.get("source_id") for row in reading} == source_ids, "reading_list_roster_mismatch")
    for row in reading:
        _error(errors, row.get("priority") in {1, 2, 3}, f"reading_priority_invalid:{row.get('source_id')}")
        _error(errors, bool(row.get("do_not_infer")), f"reading_boundary_missing:{row.get('source_id')}")
        _error(errors, row.get("support_status") == "CANDIDATE_ONLY_NO_TYPED_EDGE_NO_WARRANT", f"reading_support_promotion:{row.get('source_id')}")

    excerpts = _jsonl(package_dir / "source-excerpts.jsonl")
    _error(errors, len(excerpts) == 15, "source_excerpt_count_mismatch")
    for row in excerpts:
        _error(errors, row.get("source_id") in source_ids, f"excerpt_unknown_source:{row.get('excerpt_id')}")
        _error(errors, bool(row.get("locator")), f"excerpt_locator_missing:{row.get('excerpt_id')}")
        _error(errors, len(str(row.get("short_verbatim_anchor", "")).split()) <= 24, f"excerpt_too_long:{row.get('excerpt_id')}")
        _error(errors, row.get("use") == "LOCATOR_ANCHOR_ONLY_NOT_SUPPORT", f"excerpt_support_promotion:{row.get('excerpt_id')}")

    unresolved = _jsonl(package_dir / "unresolved-access-and-identity.jsonl")
    issue_states = {row.get("issue_id"): row.get("state") for row in unresolved}
    _error(errors, issue_states.get("RESOLVED-COMPOBS-PCE-LOCATOR") == "RESOLVED_TO_OFFICIAL_NKS_PAGES_715_717", "pce_resolution_record_missing")
    _error(errors, issue_states.get("ACCESS-COMPOBS-BARENBLATT") == "PUBLISHER_PREVIEW_ONLY_RETAIN_SUPPLEMENTAL", "barenblatt_access_boundary_missing")
    _error(errors, issue_states.get("ACCESS-COMPOBS-TARJAN") == "PUBLISHER_METADATA_AND_ABSTRACT_ONLY_RETAIN_SUPPLEMENTAL", "tarjan_access_boundary_missing")
    _error(errors, issue_states.get("BOUNDARY-COMPOBS-SUBALGEBRA") == "DO_NOT_USE_UNTIL_CARRIER_OPERATIONS_AND_CLOSURE_ARE_DEFINED", "subalgebra_boundary_missing")
    _error(errors, issue_states.get("GATE-COMPOBS-GRAPH") == "BLOCKED_PENDING_TYPED_EDGE_PROPOSALS_AND_SEPARATE_HUMAN_REVIEW", "graph_gate_missing")

    authority = _mapping(state.get("authority"))
    _error(errors, authority.get("literature_search_executed") is True, "literature_search_not_recorded")
    _error(errors, authority.get("full_text_appraisal_executed") is True, "full_text_appraisal_not_recorded")
    for key in (
        "source_bytes_embedded", "source_retention_is_support", "external_source_selected_as_support",
        "typed_source_edges_created", "edge_warrants_created", "node_warrants_created", "graph_mutated",
        "brittleness_recalculated", "faults_closed", "monograph_edited", "commit_created", "pushed",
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


"""Fail-closed validation for the REF-5 / REF-8 external appraisal package."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-external-appraisal-ref-5-ref-8-v0.1"
)
STATUS = "EXTERNAL_LITERATURE_SEARCH_AND_FULL_TEXT_APPRAISAL_COMPLETE_EDGE_WORK_NOT_STARTED"
NEXT_GATE = "BUILD_REF_5_REF_8_TYPED_SOURCE_EDGE_PROPOSALS"
PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/critical-band-internal-adjudication-ref-5-ref-8-v0.1/manifest.json":
        "3fdb61cc66fa2b3322cdbd79d98289405c1b15292f8c7b8325e41bb7c11fc239",
    "projects/structural-observability-theory/research-monograph/critical-band-internal-adjudication-ref-5-ref-8-v0.1/adjudication.lock.json":
        "e44733ba4336548ff3b8c7095a4e9b4b6bebdd36c4629e2cf165f7b93e384ca0",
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
    "unresolved-access-and-identity.jsonl",
}
EXPECTED_COUNTS = {
    "selected_nodes": 2,
    "search_executions": 8,
    "required_roles": 8,
    "roles_with_candidate_coverage": 8,
    "inherited_candidates_appraised": 8,
    "inherited_full_text_candidate_records": 5,
    "discovered_sources_appraised_from_full_text": 8,
    "unique_full_text_documents_appraised": 12,
    "core_sources_routed_to_edge_proposal": 7,
    "supplemental_discovered_sources": 1,
    "typed_edges": 0,
    "edge_warrants": 0,
    "node_warrants": 0,
    "brittleness_recalculations": 0,
    "fault_closures": 0,
}
EXPECTED_ROLES = {
    ("REF-5", "CLOSEST_DEFINITIONAL_PRECEDENT"),
    ("REF-5", "MEASUREMENT_OR_DERIVATION_METHOD"),
    ("REF-5", "RIVAL_OR_LIMITATION"),
    ("REF-5", "SAFETY_OR_VIABILITY_BOUNDARY"),
    ("REF-8", "ARCHITECTURE_PRECEDENT"),
    ("REF-8", "TRAJECTORY_RANKING_METHOD"),
    ("REF-8", "MODEL_MISMATCH_OR_FAILURE_MODE"),
    ("REF-8", "SIMULATION_TO_ACTION_AUTHORITY_BOUNDARY"),
}
EXPECTED_INTAKES = {f"INTAKE-EXTEDGE-{value}" for value in ("01556", "01557", "01558", "01559", "01572", "01573", "01574", "01575")}
EXPECTED_SOURCES = {
    "EXT-REF5-GARONE-2017",
    "EXT-REF5-GILBERT-TAN-1991",
    "EXT-REF5-FISAC-2019",
    "EXT-REF8-MAYNE-2000",
    "EXT-REF8-MESBAH-2016",
    "EXT-REF8-ASWANI-2013",
    "EXT-REF8-KOLLER-2019",
    "EXT-REF8-NASA-STD-7009B",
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


def validate_critical_band_ref58_external_appraisal(package_dir: Path, repo_root: Path) -> dict[str, Any]:
    """Validate package lineage, source appraisal, role coverage, and non-authority state."""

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

    boundaries = _jsonl(package_dir / "claim-boundaries-readback.jsonl")
    _error(errors, [row.get("node_id") for row in boundaries] == ["REF-5", "REF-8"], "claim_boundary_roster_mismatch")
    ref8 = next((row for row in boundaries if row.get("node_id") == "REF-8"), {})
    _error(errors, ref8.get("terminology_status") == "PRA_EXPANSION_UNRESOLVED_DO_NOT_INVENT", "pra_expansion_promoted")

    searches = _jsonl(package_dir / "search-execution.jsonl")
    _error(errors, len(searches) == 8, "search_count_mismatch")
    _error(errors, {(row.get("node_id"), row.get("role")) for row in searches} == EXPECTED_ROLES, "search_role_roster_mismatch")
    for row in searches:
        _error(errors, row.get("scope") == "BOUNDED_TARGETED_SEED_SEARCH_NOT_SYSTEMATIC_REVIEW", f"search_scope_promotion:{row.get('search_id')}")
        _error(errors, bool(row.get("result_source_ids")), f"search_without_result:{row.get('search_id')}")

    inherited = _jsonl(package_dir / "inherited-candidate-appraisals.jsonl")
    _error(errors, len(inherited) == 8, "inherited_appraisal_count_mismatch")
    _error(errors, {row.get("intake_id") for row in inherited} == EXPECTED_INTAKES, "inherited_appraisal_roster_mismatch")
    inherited_by_id = {row.get("intake_id"): row for row in inherited}
    mismatch = inherited_by_id.get("INTAKE-EXTEDGE-01574", {})
    _error(errors, mismatch.get("identity_status") == "INHERITED_TITLE_IDENTIFIER_MISMATCH", "arxiv_2405_identity_mismatch_lost")
    _error(errors, mismatch.get("actual_title") == "Not All Language Model Features Are One-Dimensionally Linear", "arxiv_2405_actual_title_mismatch")
    _error(errors, mismatch.get("decision") == "EXCLUDE_FAIL_CLOSED_IDENTITY_MISMATCH", "arxiv_2405_not_excluded")
    for row in inherited:
        _error(errors, row.get("typed_edge_created") is False, f"inherited_edge_promotion:{row.get('intake_id')}")
        _error(errors, row.get("warrant_status") == "NO_WARRANT", f"inherited_warrant_promotion:{row.get('intake_id')}")

    sources = _jsonl(package_dir / "discovered-source-registry.jsonl")
    _error(errors, len(sources) == 8, "discovered_source_count_mismatch")
    _error(errors, {row.get("source_id") for row in sources} == EXPECTED_SOURCES, "discovered_source_roster_mismatch")
    for row in sources:
        digest = row.get("full_text_sha256")
        _error(errors, isinstance(digest, str) and len(digest) == 64, f"full_text_digest_invalid:{row.get('source_id')}")
        route_status = str(row.get("route_status"))
        _error(
            errors,
            any(boundary in route_status for boundary in ("NOT_SUPPORT", "NOT_CORE_ROLE_SUPPORT", "NOT_SCIENTIFIC_SUPPORT")),
            f"source_support_promotion:{row.get('source_id')}",
        )

    appraisals = _jsonl(package_dir / "full-text-source-appraisals.jsonl")
    _error(errors, len(appraisals) == 8, "full_text_appraisal_count_mismatch")
    _error(errors, {row.get("source_id") for row in appraisals} == EXPECTED_SOURCES, "full_text_appraisal_roster_mismatch")
    for row in appraisals:
        _error(errors, row.get("full_text_status") == "FULL_TEXT_APPRAISED", f"source_not_full_text_appraised:{row.get('source_id')}")
        _error(errors, bool(row.get("locators")), f"source_without_locator:{row.get('source_id')}")
        _error(errors, bool(row.get("limitation")), f"source_without_limitation:{row.get('source_id')}")
        decision = str(row.get("decision"))
        _error(
            errors,
            any(boundary in decision for boundary in ("NOT_SUPPORT", "NOT_CORE_ROLE_SUPPORT", "NOT_SCIENTIFIC_SUPPORT")),
            f"appraisal_support_promotion:{row.get('source_id')}",
        )

    coverage = _jsonl(package_dir / "role-coverage.jsonl")
    _error(errors, {(row.get("node_id"), row.get("role")) for row in coverage} == EXPECTED_ROLES, "role_coverage_roster_mismatch")
    for row in coverage:
        _error(errors, bool(row.get("source_ids")), f"empty_role_coverage:{row.get('node_id')}:{row.get('role')}")
        _error(errors, "NOT_WARRANTED" in str(row.get("coverage")) or "NOT_SCIENTIFIC_SUPPORT" in str(row.get("coverage")), f"role_coverage_promoted:{row.get('node_id')}:{row.get('role')}")

    excerpts = _jsonl(package_dir / "source-excerpts.jsonl")
    _error(errors, len(excerpts) == 8, "source_excerpt_count_mismatch")
    for row in excerpts:
        _error(errors, row.get("source_id") in EXPECTED_SOURCES, f"excerpt_unknown_source:{row.get('excerpt_id')}")
        _error(errors, bool(row.get("locator")), f"excerpt_missing_locator:{row.get('excerpt_id')}")
        _error(errors, len(str(row.get("short_verbatim_anchor", "")).split()) <= 24, f"excerpt_too_long:{row.get('excerpt_id')}")

    authority = _mapping(state.get("authority"))
    _error(errors, authority.get("literature_search_executed") is True, "literature_search_not_recorded")
    _error(errors, authority.get("full_text_appraisal_executed") is True, "full_text_appraisal_not_recorded")
    for key in (
        "source_bytes_embedded", "source_retention_is_support", "external_source_selected_as_support",
        "typed_source_edges_created", "edge_warrants_created", "node_warrants_created",
        "brittleness_recalculated", "faults_closed", "monograph_edited", "commit_created", "pushed",
    ):
        _error(errors, authority.get(key) is False, f"authority_promotion:{key}")
    for obj_name, obj in (("manifest", manifest), ("lock", lock), ("contract", contract)):
        _error(errors, _mapping(obj.get("authority")) == authority, f"authority_binding_mismatch:{obj_name}")

    unresolved = _jsonl(package_dir / "unresolved-access-and-identity.jsonl")
    issue_states = {row.get("issue_id"): row.get("state") for row in unresolved}
    _error(errors, issue_states.get("TERMINOLOGY-REF8-PRA") == "PRA_EXPANSION_UNRESOLVED_DO_NOT_INVENT", "pra_unresolved_issue_missing")

    return {
        "valid": not errors,
        "errors": errors,
        "status": state.get("status"),
        "next_gate": state.get("next_gate"),
        "counts": state.get("counts"),
    }

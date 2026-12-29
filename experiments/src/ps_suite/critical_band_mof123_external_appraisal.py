"""Fail-closed validation for the MOF-1 / MOF-2 / MOF-3 external appraisal."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1"
)
STATUS = "EXTERNAL_LITERATURE_SEARCH_AND_FULL_TEXT_APPRAISAL_COMPLETE_EDGE_WORK_NOT_STARTED"
NEXT_GATE = "BUILD_MOF_1_MOF_2_MOF_3_TYPED_SOURCE_EDGE_PROPOSALS"
PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/critical-band-internal-adjudication-mof-1-mof-2-mof-3-v0.1/manifest.json":
        "dc160c8c344bb666376dc819908aff9a0a74e16ddefaed1eca3841c82cea23cc",
    "projects/structural-observability-theory/research-monograph/critical-band-internal-adjudication-mof-1-mof-2-mof-3-v0.1/adjudication.lock.json":
        "decae2dfcb7eff6a59b87ebce2fcbb3d303efdec6b4c09e883f6e055fa750ee2",
}
CONTENT_FILES = {
    "README.md",
    "appraisal-contract.json",
    "appraisal-report.md",
    "appraisal-state.json",
    "claim-boundaries-readback.jsonl",
    "construct-operationalization-readback.jsonl",
    "discovered-source-registry.jsonl",
    "full-text-source-appraisals.jsonl",
    "inherited-candidate-appraisals.jsonl",
    "node-appraisal-conclusions.jsonl",
    "reading-list.jsonl",
    "role-coverage.jsonl",
    "search-execution.jsonl",
    "source-excerpts.jsonl",
    "unresolved-access-and-identity.jsonl",
}
EXPECTED_COUNTS = {
    "selected_nodes": 3,
    "search_executions": 12,
    "required_roles": 12,
    "roles_with_candidate_coverage": 12,
    "inherited_candidates_appraised": 27,
    "inherited_identity_mismatches": 1,
    "inherited_identity_resolutions": 1,
    "discovered_sources_appraised_from_full_text": 12,
    "unique_full_text_documents_appraised": 12,
    "node_source_appraisals": 14,
    "core_sources_routed_to_edge_proposal": 9,
    "supplemental_discovered_sources": 3,
    "direct_node_support_findings": 0,
    "blocking_gaps_preserved": 2,
    "typed_edges": 0,
    "edge_warrants": 0,
    "node_warrants": 0,
    "brittleness_recalculations": 0,
    "fault_status_changes": 0,
}
EXPECTED_ROLES = {
    ("MOF-1", "CLOSEST_DEFINITIONAL_PRECEDENT"),
    ("MOF-1", "FORMAL_REPRESENTATION_OR_MEASUREMENT_METHOD"),
    ("MOF-1", "NEIGHBORING_TERMINOLOGY"),
    ("MOF-1", "RIVAL_OR_LIMITATION"),
    ("MOF-2", "METRIC_OR_DEFINITIONAL_PRECEDENT"),
    ("MOF-2", "MEASUREMENT_OR_ESTIMATION_METHOD"),
    ("MOF-2", "SPATIAL_BASELINE_OR_RIVAL"),
    ("MOF-2", "METRIC_LIMITATION_OR_COUNTEREXAMPLE"),
    ("MOF-3", "FORMAL_OR_EMPIRICAL_PRECEDENT"),
    ("MOF-3", "MEASUREMENT_METHOD_AND_MATCHED_BASELINE"),
    ("MOF-3", "RIVAL_MECHANISM"),
    ("MOF-3", "NULL_FAILURE_OR_REPLICATION_EVIDENCE"),
}
EXPECTED_SOURCES = {
    "EXT-MOF1-MITRA-SUNDARAM-2018",
    "EXT-MOF1-ALEXANDRU-2017",
    "EXT-MOF1-KOCAK-2016",
    "EXT-MOF1-DAS-2019",
    "EXT-MOF2-WOOTTERS-1981",
    "EXT-MOF23-KRENER-IDE-2009",
    "EXT-MOF2-KRIEGESKORTE-2008",
    "EXT-MOF2-LIU-2016",
    "EXT-MOF23-GREBE-2021",
    "EXT-MOF3-PREISS-2016",
    "EXT-MOF3-ARRICHIELLO-2013",
    "EXT-MOF3-MEI-2024",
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


def validate_critical_band_mof123_external_appraisal(package_dir: Path, repo_root: Path) -> dict[str, Any]:
    """Validate lineage, full-text routing, limitations, and closed authority gates."""

    errors: list[str] = []
    required = CONTENT_FILES | {"manifest.json", "appraisal.lock.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    actual = {path.name for path in package_dir.iterdir() if path.is_file()} if package_dir.is_dir() else set()
    _error(errors, actual == required, "package_file_roster_mismatch")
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
    _error(errors, [row.get("node_id") for row in boundaries] == ["MOF-1", "MOF-2", "MOF-3"], "claim_boundary_roster_mismatch")
    mof1_boundary = next((row for row in boundaries if row.get("node_id") == "MOF-1"), {})
    mof2_boundary = next((row for row in boundaries if row.get("node_id") == "MOF-2"), {})
    mof3_boundary = next((row for row in boundaries if row.get("node_id") == "MOF-3"), {})
    _error(errors, mof1_boundary.get("terminology_status") == "MOF_WORLD_AND_MOF_FORMATION_MUST_REMAIN_TYPED_AND_DISTINCT", "mof1_objects_collapsed")
    _error(errors, mof2_boundary.get("terminology_status") == "MULTIPLE_DISTANCE_CONSTRUCTIONS_NOT_PROVEN_EQUIVALENT", "mof2_equivalence_promoted")
    _error(errors, mof3_boundary.get("evidence_stage") == "General claim E0; claimed bounded E2 proxy link remains unresolved in the staged passages", "mof3_stage_promoted")

    searches = _jsonl(package_dir / "search-execution.jsonl")
    _error(errors, len(searches) == 12, "search_count_mismatch")
    _error(errors, {(row.get("node_id"), row.get("role")) for row in searches} == EXPECTED_ROLES, "search_role_roster_mismatch")
    for row in searches:
        _error(errors, row.get("scope") == "BOUNDED_TARGETED_SEED_SEARCH_NOT_SYSTEMATIC_OR_COMPREHENSIVE_REVIEW", f"search_scope_promotion:{row.get('search_id')}")
        _error(errors, bool(row.get("result_source_ids")), f"search_without_result:{row.get('search_id')}")

    inherited = _jsonl(package_dir / "inherited-candidate-appraisals.jsonl")
    _error(errors, len(inherited) == 27, "inherited_appraisal_count_mismatch")
    _error(errors, {row.get("intake_id") for row in inherited} == {f"INTAKE-EXTEDGE-{value:05d}" for value in range(1037, 1064)}, "inherited_appraisal_roster_mismatch")
    inherited_by_id = {row.get("intake_id"): row for row in inherited}
    mismatch = inherited_by_id.get("INTAKE-EXTEDGE-01038", {})
    _error(errors, mismatch.get("identity_status") == "INHERITED_TITLE_IDENTIFIER_MISMATCH", "inherited_arxiv_identity_mismatch_lost")
    _error(errors, mismatch.get("actual_title") == "Not All Language Model Features Are One-Dimensionally Linear", "inherited_arxiv_actual_title_mismatch")
    _error(errors, mismatch.get("decision") == "EXCLUDE_FAIL_CLOSED_IDENTITY_MISMATCH", "inherited_arxiv_mismatch_not_excluded")
    resolved = inherited_by_id.get("INTAKE-EXTEDGE-01041", {})
    _error(errors, resolved.get("identity_status") == "UNRESOLVED_INTAKE_IDENTITY_RESOLVED", "multiagent_debate_identity_not_resolved")
    _error(errors, "2305.14325" in str(resolved.get("identity_resolution_note")), "multiagent_debate_resolution_wrong")
    for row in inherited:
        _error(errors, row.get("typed_edge_created") is False, f"inherited_edge_promotion:{row.get('intake_id')}")
        _error(errors, row.get("warrant_status") == "NO_WARRANT", f"inherited_warrant_promotion:{row.get('intake_id')}")

    sources = _jsonl(package_dir / "discovered-source-registry.jsonl")
    _error(errors, len(sources) == 12, "source_count_mismatch")
    _error(errors, {row.get("source_id") for row in sources} == EXPECTED_SOURCES, "source_roster_mismatch")
    _error(errors, sum(row.get("reading_priority") == "CORE" for row in sources) == 9, "core_source_count_mismatch")
    _error(errors, sum(row.get("reading_priority") == "SUPPLEMENTAL" for row in sources) == 3, "supplemental_source_count_mismatch")
    for row in sources:
        digest = row.get("full_text_sha256")
        _error(errors, isinstance(digest, str) and len(digest) == 64, f"full_text_digest_invalid:{row.get('source_id')}")
        route = str(row.get("route_status"))
        _error(errors, "NOT_SUPPORT" in route or "NOT_CORE_ROLE_SUPPORT" in route, f"source_support_promotion:{row.get('source_id')}")

    appraisals = _jsonl(package_dir / "full-text-source-appraisals.jsonl")
    _error(errors, len(appraisals) == 14, "node_source_appraisal_count_mismatch")
    _error(errors, {row.get("source_id") for row in appraisals} == EXPECTED_SOURCES, "appraised_source_roster_mismatch")
    _error(errors, {row.get("node_id") for row in appraisals} == {"MOF-1", "MOF-2", "MOF-3"}, "appraised_node_roster_mismatch")
    for row in appraisals:
        _error(errors, row.get("full_text_status") == "FULL_TEXT_APPRAISED", f"source_not_full_text_appraised:{row.get('appraisal_id')}")
        _error(errors, bool(row.get("locators")), f"appraisal_without_locator:{row.get('appraisal_id')}")
        _error(errors, bool(row.get("limitation")), f"appraisal_without_limitation:{row.get('appraisal_id')}")
        decision = str(row.get("decision"))
        _error(errors, "NOT_SUPPORT" in decision or "NOT_CORE_ROLE_SUPPORT" in decision, f"appraisal_support_promotion:{row.get('appraisal_id')}")
        _error(errors, row.get("typed_edge_created") is False, f"appraisal_edge_promotion:{row.get('appraisal_id')}")
        _error(errors, row.get("warrant_status") == "NO_WARRANT", f"appraisal_warrant_promotion:{row.get('appraisal_id')}")

    coverage = _jsonl(package_dir / "role-coverage.jsonl")
    _error(errors, {(row.get("node_id"), row.get("role")) for row in coverage} == EXPECTED_ROLES, "role_coverage_roster_mismatch")
    for row in coverage:
        _error(errors, bool(row.get("source_ids")), f"empty_role_coverage:{row.get('node_id')}:{row.get('role')}")
        _error(errors, "NOT_WARRANTED" in str(row.get("coverage")), f"role_coverage_promoted:{row.get('node_id')}:{row.get('role')}")
    replication = next((row for row in coverage if row.get("role") == "NULL_FAILURE_OR_REPLICATION_EVIDENCE"), {})
    _error(errors, "NO_INDEPENDENT_REPLICATION" in str(replication.get("coverage")), "replication_gap_lost")

    conclusions = _jsonl(package_dir / "node-appraisal-conclusions.jsonl")
    _error(errors, [row.get("node_id") for row in conclusions] == ["MOF-1", "MOF-2", "MOF-3"], "conclusion_roster_mismatch")
    for row in conclusions:
        _error(errors, row.get("direct_external_support_found") is False, f"direct_support_promotion:{row.get('node_id')}")
    mof3_conclusion = next((row for row in conclusions if row.get("node_id") == "MOF-3"), {})
    _error(errors, mof3_conclusion.get("claim_stage_after_appraisal") == "GENERAL_CLAIM_E0_AND_INTERNAL_E2_PROXY_LINK_UNRESOLVED", "mof3_conclusion_promoted")

    operationalization = _jsonl(package_dir / "construct-operationalization-readback.jsonl")
    op = {(row.get("node_id"), row.get("construct")): row.get("status") for row in operationalization}
    _error(errors, op.get(("MOF-3", "field_steepness_or_inconsistency")) == "OPEN_BLOCKING", "mof3_steepness_operationalization_promoted")
    _error(errors, op.get(("MOF-3", "observer_relative_intelligibility")) == "OPEN_BLOCKING", "mof3_intelligibility_operationalization_promoted")
    _error(errors, op.get(("MOF-2", "internal_formula_equivalence")) == "OPEN_BLOCKING_FOR_COMPARISON", "mof2_formula_equivalence_gap_lost")

    excerpts = _jsonl(package_dir / "source-excerpts.jsonl")
    _error(errors, len(excerpts) == 12, "source_excerpt_count_mismatch")
    _error(errors, {row.get("source_id") for row in excerpts} == EXPECTED_SOURCES, "source_excerpt_roster_mismatch")
    for row in excerpts:
        _error(errors, bool(row.get("locator")), f"excerpt_missing_locator:{row.get('excerpt_id')}")
        _error(errors, len(str(row.get("short_verbatim_anchor", "")).split()) <= 24, f"excerpt_too_long:{row.get('excerpt_id')}")

    unresolved = _jsonl(package_dir / "unresolved-access-and-identity.jsonl")
    unresolved_state = {row.get("issue_id"): row.get("state") for row in unresolved}
    _error(errors, unresolved_state.get("GAP-MOF-3-OPERATIONALIZATION") == "OPEN_BLOCKING", "mof3_operationalization_gap_missing")
    _error(errors, unresolved_state.get("GAP-MOF-3-E2-PROXY-LINK") == "OPEN_BLOCKING", "mof3_proxy_gap_missing")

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

    return {
        "valid": not errors,
        "errors": errors,
        "status": state.get("status"),
        "next_gate": state.get("next_gate"),
        "counts": state.get("counts"),
        "mof3_status": state.get("mof3_status"),
    }

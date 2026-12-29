"""Fail-closed validation for the MOF-1 / MOF-2 / MOF-3 Critical-band intake."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-intake-mof-1-mof-2-mof-3-v0.1"
)
SEED_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.5/artifacts"
)
STATUS = "READY_FOR_INTERNAL_PASSAGE_ADJUDICATION_NOT_STARTED"
NEXT_GATE = "EXECUTE_MOF_1_MOF_2_MOF_3_INTERNAL_PASSAGE_ADJUDICATION"
SELECTED_NODE_IDS = ("MOF-1", "MOF-2", "MOF-3")
EXPECTED_COUNTS = {
    "selected_nodes": 3,
    "machine_ranked_internal_passages": 24,
    "supplemental_internal_anchor_candidates": 10,
    "internal_sources": 13,
    "external_metadata_candidates": 27,
    "unique_external_sources": 24,
    "search_plans": 3,
    "fault_routes": 1,
    "internal_passage_adjudications": 0,
    "internal_citation_pullthroughs": 0,
    "full_text_appraisals": 0,
    "typed_edges": 0,
    "edge_warrants": 0,
    "node_warrants": 0,
    "fault_status_changes": 0,
}
EXPECTED_FILES = {
    "README.md",
    "external-source-intake.jsonl",
    "fault-routing.jsonl",
    "internal-passage-intake.jsonl",
    "internal-source-register.jsonl",
    "review-state.json",
    "search-plans.jsonl",
    "selected-nodes.jsonl",
    "selection-candidates.jsonl",
    "selection-contract.json",
    "selection-rationale.md",
    "supplemental-internal-anchor-candidates.jsonl",
}
PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.5/artifacts/manifest-v0.5.json":
        "d064b2b8337d4416d7d3d28f423853b5f138c48c0192060a3bd9b12e75e9c84c",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.5/artifacts/seed.lock.json":
        "fe7a8affb53e8509cf5e381960c06cca87e5f7e054dcea0b766ecc67b57fcfad",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.5/artifacts/claim-graph-spine-data.json":
        "cb004f64bb50b737154d5240dd8baee24dbe01feecc4c71be83870d413511dfc",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.5/artifacts/node-brittleness.jsonl":
        "36ff848ede25389d5be5d548e6886c8a983c5feec4b8343d9de093a1e2f4d7fb",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.5/artifacts/critical-band-rerank-v0.5.jsonl":
        "0c377adbdee6cc31c587222871f3d0d1a5a3e7fae210f259eb89975e06fe8536",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.5/artifacts/internal-passages.jsonl":
        "1eb78cfe5fd6e55dc7244ee1039f57c0c8e4f3519bcda63c70a8c1854e5cd932",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.5/artifacts/internal-source-registry.jsonl":
        "2a11bbc1c4fb06520c7b9959f93bb599fc6a756a5d4aa0b17562f035b4d3e770",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.5/artifacts/node-internal-passage-mappings.jsonl":
        "2d479094fafc9140819bd91de87d7755f059e4769eee380d32bd66d4a340ab8d",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.5/artifacts/node-external-reading-edges.jsonl":
        "dc2351b77eb4ed6c1238c574eeeb6d572fda177ce155f95eb240d2b186cb31fc",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.5/artifacts/external-source-registry.jsonl":
        "058f649b1398e571e5ad2e2a33198d23d35bab38d406e0876d8e43c64ba0d6c6",
    "projects/structural-observability-theory/research-monograph/"
    "fault-ledger/research-monograph-fault-ledger.xlsx":
        "7cd094bb1bd94eb4098d0070acd7675347e156b66796200d7f668d9a57c1412e",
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
        if not line.strip():
            continue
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


def validate_critical_band_mof123_intake(package_dir: Path, repo_root: Path) -> dict[str, Any]:
    """Validate the selection, parent pull-through, locks, and zero-authority state."""

    errors: list[str] = []
    required = EXPECTED_FILES | {"manifest.json", "intake.lock.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    if errors:
        return {"valid": False, "status": "INVALID_CRITICAL_BAND_MOF123_INTAKE", "errors": errors}

    for relative, expected in PARENT_HASHES.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_hash_mismatch:{relative}")

    manifest = _object(package_dir / "manifest.json")
    lock = _object(package_dir / "intake.lock.json")
    contract = _object(package_dir / "selection-contract.json")
    state = _object(package_dir / "review-state.json")
    manifest_files = {str(row.get("file")): str(row.get("sha256")) for row in manifest.get("files", [])}
    actual_files = {
        path.name for path in package_dir.iterdir()
        if path.is_file() and path.name not in {"manifest.json", "intake.lock.json"}
    }
    _error(errors, set(manifest_files) == actual_files == EXPECTED_FILES, "manifest_file_set_mismatch")
    for name, expected in manifest_files.items():
        path = package_dir / name
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"manifest_hash_mismatch:{name}")
    _error(errors, lock.get("manifest_sha256") == sha256_file(package_dir / "manifest.json"), "lock_manifest_hash_mismatch")
    _error(errors, _mapping(lock.get("artifact_hashes")) == manifest_files, "lock_artifact_hash_set_mismatch")

    parent_sets = [
        {str(row.get("path")): str(row.get("sha256")) for row in record.get("parent_bindings", [])}
        for record in (manifest, lock, contract)
    ]
    _error(errors, all(parent == PARENT_HASHES for parent in parent_sets), "parent_binding_set_mismatch")
    for record_name, record in (("manifest", manifest), ("lock", lock), ("contract", contract), ("state", state)):
        _error(errors, record.get("status") == STATUS, f"status_mismatch:{record_name}")
        _error(errors, record.get("next_gate") == NEXT_GATE, f"next_gate_mismatch:{record_name}")
        _error(errors, tuple(record.get("selected_node_ids", [])) == SELECTED_NODE_IDS, f"selected_nodes_mismatch:{record_name}")
    _error(errors, _mapping(manifest.get("counts")) == EXPECTED_COUNTS, "manifest_counts_mismatch")
    _error(errors, _mapping(lock.get("counts")) == EXPECTED_COUNTS, "lock_counts_mismatch")
    for record_name, record in (("manifest", manifest), ("lock", lock), ("contract", contract)):
        authority = _mapping(record.get("authority_boundary"))
        _error(errors, bool(authority) and all(value is False for value in authority.values()), f"authority_boundary_violation:{record_name}")

    seed_dir = repo_root / SEED_RELATIVE
    parent_spine = _object(seed_dir / "claim-graph-spine-data.json")
    parent_graph_nodes = {row["node_id"]: row for row in parent_spine["nodes"]}
    parent_brittleness = {row["node_id"]: row for row in _jsonl(seed_dir / "node-brittleness.jsonl")}
    parent_rerank = {row["node_id"]: row for row in _jsonl(seed_dir / "critical-band-rerank-v0.5.jsonl")}
    selected = _jsonl(package_dir / "selected-nodes.jsonl")
    _error(errors, [row.get("node_id") for row in selected] == list(SELECTED_NODE_IDS), "selected_node_order_or_identity_mismatch")
    expected_scores = {"MOF-1": 90, "MOF-2": 75, "MOF-3": 97}
    expected_ranks = {"MOF-1": 19, "MOF-2": 65, "MOF-3": 1}
    for row in selected:
        node_id = str(row.get("node_id"))
        _error(errors, row.get("selection_status") == "SELECTED_FOR_NEXT_BOUNDED_SLICE", f"selection_status_mismatch:{node_id}")
        _error(errors, row.get("graph_node") == parent_graph_nodes.get(node_id), f"graph_node_parent_mismatch:{node_id}")
        brittle = _mapping(row.get("brittleness_record"))
        rerank = _mapping(row.get("critical_rerank_record"))
        _error(errors, brittle == parent_brittleness.get(node_id), f"brittleness_parent_mismatch:{node_id}")
        _error(errors, rerank == parent_rerank.get(node_id), f"rerank_parent_mismatch:{node_id}")
        _error(
            errors,
            brittle.get("brittleness_score") == expected_scores.get(node_id)
            and brittle.get("brittleness_band") == "Critical"
            and brittle.get("priority_tier") == "T2 - bounded branch"
            and brittle.get("warrant_status") == "NO_WARRANT"
            and rerank.get("eligible_rank") == expected_ranks.get(node_id),
            f"selected_node_state_mismatch:{node_id}",
        )
        _error(errors, row.get("appraisal_status") == "NOT_STARTED" and row.get("warrant_status") == "NO_WARRANT", f"selected_node_promotion:{node_id}")
        _error(errors, row.get("fault_mapping_status") == "NO_DIRECT_FAULT_BINDING_IDENTIFIED", f"fault_binding_inferred:{node_id}")

    candidates = {row["node_id"]: row for row in _jsonl(package_dir / "selection-candidates.jsonl")}
    expected_dispositions = {
        "MOF-3": "SELECTED_PRIMARY",
        "MOF-1": "SELECTED_DEFINITIONAL_DEPENDENCY",
        "MOF-2": "SELECTED_METRIC_DEPENDENCY",
        "ARR-6": "DEFERRED_SEPARATE_ARRAY_SLICE",
        "TRN-1": "DEFERRED_SEPARATE_TRANSFORMATION_SLICE",
        "PSST-1": "DEFERRED_BROADER_FAMILY_SLICE",
        "CAU-1": "DEFER_TO_GRAPH_REPAIR",
    }
    _error(errors, {node_id: row.get("disposition") for node_id, row in candidates.items()} == expected_dispositions, "selection_candidate_disposition_mismatch")

    parent_mappings = sorted(
        (
            row for row in _jsonl(seed_dir / "node-internal-passage-mappings.jsonl")
            if row.get("node_id") in SELECTED_NODE_IDS
        ),
        key=lambda row: row["mapping_id"],
    )
    intake_mappings = _jsonl(package_dir / "internal-passage-intake.jsonl")
    _error(errors, intake_mappings == parent_mappings, "internal_passage_parent_mismatch")
    _error(
        errors,
        {node_id: sum(row.get("node_id") == node_id for row in intake_mappings) for node_id in SELECTED_NODE_IDS}
        == {"MOF-1": 8, "MOF-2": 8, "MOF-3": 8},
        "internal_passage_count_by_node_mismatch",
    )
    _error(errors, all(row.get("review_status") == "Machine-ranked candidate; exact claim fit requires human review" for row in intake_mappings), "internal_passage_adjudication_detected")

    parent_passages = {row["passage_id"]: row for row in _jsonl(seed_dir / "internal-passages.jsonl")}
    supplemental = _jsonl(package_dir / "supplemental-internal-anchor-candidates.jsonl")
    expected_supplemental_counts = {"MOF-1": 4, "MOF-2": 3, "MOF-3": 3}
    _error(
        errors,
        {node_id: sum(row.get("node_id") == node_id for row in supplemental) for node_id in SELECTED_NODE_IDS}
        == expected_supplemental_counts,
        "supplemental_count_by_node_mismatch",
    )
    expected_passage_ids = {
        "PASS-SRC-021-00060",
        "PASS-SRC-023-00097",
        "PASS-INT-P05-00023",
        "PASS-INT-P05-00024",
        "PASS-INT-P05-00027",
        "PASS-INT-P05-00064",
    }
    _error(errors, {str(_mapping(row.get("parent_passage")).get("passage_id")) for row in supplemental} == expected_passage_ids, "supplemental_passage_identity_mismatch")
    for row in supplemental:
        passage = _mapping(row.get("parent_passage"))
        passage_id = str(passage.get("passage_id"))
        _error(errors, passage == parent_passages.get(passage_id), f"supplemental_parent_mismatch:{passage_id}")
        _error(errors, row.get("adjudication_status") == "PENDING_NOT_ADJUDICATED" and row.get("warrant_status") == "NO_WARRANT", f"supplemental_promotion:{passage_id}")

    internal_sources = _jsonl(package_dir / "internal-source-register.jsonl")
    parent_sources = {row["source_id"]: row for row in _jsonl(seed_dir / "internal-source-registry.jsonl")}
    required_source_ids = {row["source_id"] for row in intake_mappings} | {
        str(_mapping(row.get("parent_passage")).get("source_id")) for row in supplemental
    }
    _error(errors, len(internal_sources) == 13, "internal_source_count_mismatch")
    _error(errors, all(row == parent_sources.get(row.get("source_id")) for row in internal_sources), "internal_source_parent_mismatch")
    _error(errors, {row["source_id"] for row in internal_sources} == required_source_ids, "internal_source_coverage_mismatch")

    parent_edges = {row["edge_id"]: row for row in _jsonl(seed_dir / "node-external-reading-edges.jsonl")}
    parent_external_sources = {row["external_source_id"]: row for row in _jsonl(seed_dir / "external-source-registry.jsonl")}
    external = _jsonl(package_dir / "external-source-intake.jsonl")
    _error(errors, len(external) == 27, "external_metadata_count_mismatch")
    _error(
        errors,
        {node_id: sum(row.get("node_id") == node_id for row in external) for node_id in SELECTED_NODE_IDS}
        == {"MOF-1": 12, "MOF-2": 10, "MOF-3": 5},
        "external_metadata_count_by_node_mismatch",
    )
    _error(errors, len({str(_mapping(row.get("parent_source")).get("external_source_id")) for row in external}) == 24, "unique_external_source_count_mismatch")
    for row in external:
        edge = _mapping(row.get("parent_edge"))
        source = _mapping(row.get("parent_source"))
        _error(errors, edge == parent_edges.get(edge.get("edge_id")), f"external_edge_parent_mismatch:{edge.get('edge_id')}")
        _error(errors, source == parent_external_sources.get(source.get("external_source_id")), f"external_source_parent_mismatch:{source.get('external_source_id')}")
        _error(
            errors,
            row.get("full_text_access_status") == "NOT_ASSESSED"
            and row.get("appraisal_status") == "NOT_APPRAISED_METADATA_ONLY"
            and row.get("selection_status") == "CANDIDATE_NOT_SELECTED_AS_SUPPORT"
            and row.get("warrant_status") == "NO_WARRANT",
            f"external_candidate_promotion:{row.get('intake_id')}",
        )

    search_plans = _jsonl(package_dir / "search-plans.jsonl")
    _error(errors, [row.get("node_id") for row in search_plans] == list(SELECTED_NODE_IDS), "search_plan_node_mismatch")
    _error(errors, all(row.get("status") == "PREREGISTERED_NOT_EXECUTED" for row in search_plans), "search_execution_detected")
    boundaries = " ".join(str(row.get("terminology_boundary")) for row in search_plans)
    _error(errors, "fundamental physical field" in boundaries, "physical_field_boundary_missing")
    _error(errors, "triangle inequality" in boundaries, "metric_boundary_missing")
    _error(errors, "superiority over complete telemetry" in boundaries, "telemetry_superiority_boundary_missing")

    fault_routes = _jsonl(package_dir / "fault-routing.jsonl")
    _error(errors, len(fault_routes) == 1, "fault_route_count_mismatch")
    if fault_routes:
        route = fault_routes[0]
        _error(errors, route.get("fault_mapping_status") == "NO_DIRECT_FAULT_BINDING_IDENTIFIED", "direct_fault_binding_inferred")
        _error(errors, {row.get("fault_id") for row in route.get("nearest_related_faults_not_bound", [])} == {"F06", "F10", "F28", "F29"}, "adjacent_fault_boundary_mismatch")

    zero_fields = (
        "internal_passage_adjudication_count",
        "internal_citation_pullthrough_count",
        "full_text_appraised_source_count",
        "typed_edge_count",
        "edge_warrant_count",
        "claim_warrant_count",
        "node_warrant_count",
        "brittleness_recalculation_count",
        "fault_status_change_count",
    )
    _error(errors, state.get("selection_complete") is True, "selection_not_complete")
    _error(errors, all(state.get(field) == 0 for field in zero_fields), "review_state_nonzero_authority_count")
    _error(
        errors,
        state.get("literature_search_executed") is False
        and state.get("monograph_text_changed") is False
        and state.get("commit_created") is False
        and state.get("remote_state_changed") is False
        and state.get("publication_authorized") is False,
        "review_state_authority_violation",
    )

    prohibited = {
        "internal-adjudications.jsonl",
        "citation-pullthrough.jsonl",
        "source-appraisals.jsonl",
        "typed-edges.jsonl",
        "edge-warrants.jsonl",
        "node-warrants.jsonl",
        "brittleness-recalculation.jsonl",
        "fault-status-changes.jsonl",
    }
    _error(errors, not ({path.name for path in package_dir.iterdir()} & prohibited), "prohibited_review_output_present")

    return {
        "valid": not errors,
        "status": STATUS if not errors else "INVALID_CRITICAL_BAND_MOF123_INTAKE",
        "errors": errors,
        "selected_node_ids": list(SELECTED_NODE_IDS),
        "machine_ranked_internal_passages": len(intake_mappings),
        "supplemental_internal_anchor_candidates": len(supplemental),
        "external_metadata_candidates": len(external),
        "unique_external_sources": len({str(_mapping(row.get("parent_source")).get("external_source_id")) for row in external}),
        "internal_passage_adjudications": state.get("internal_passage_adjudication_count"),
        "full_text_appraisals": state.get("full_text_appraised_source_count"),
        "edge_warrants": state.get("edge_warrant_count"),
        "fault_status_changes": state.get("fault_status_change_count"),
        "next_gate": state.get("next_gate"),
    }

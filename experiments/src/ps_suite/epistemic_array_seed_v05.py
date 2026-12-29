"""Fail-closed validation for Epistemic Array evidence seed v0.5."""

from __future__ import annotations

from collections import Counter
import hashlib
import json
from pathlib import Path
from typing import Any, Mapping
import xml.etree.ElementTree as ET
import zipfile


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.5"
)
BASE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.4/artifacts"
)
OVERLAY_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-canonical-graph-integration-v0.1"
)
RELEASE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/releases/"
    "epistemic-array-evidence-seed-v0.5.zip"
)
STATUS = "REBUILT_FROM_FROZEN_V0_4_AND_ACCEPTED_COMPOBS_1_OVERLAY"
NEXT_GATE = "SELECT_NEXT_CRITICAL_BAND_SLICE_AFTER_V0_5"
COMPONENTS = (
    "internal_grounding_gap",
    "citation_resolution_gap",
    "direct_external_gap",
    "method_gap",
    "rival_gap",
    "role_diversity_gap",
    "candidate_volume_gap",
    "inherited_provenance_gap",
)
PARENT_HASHES = {
    f"{BASE_RELATIVE}/manifest-v0.4.json": "90140549a475405d32d5e006792ddaf863c4fb44ef955a0e4fd0fedd28d5cf81",
    f"{BASE_RELATIVE}/seed.lock.json": "3dfb27987429dd18cb21dd4a409b12237145a095ce5a6a70ee253d1074023f5b",
    f"{BASE_RELATIVE}/claim-graph-spine-data.json": "db8e62055a0a7802c37b525be3bc82e97536789fa6b316c61fa9b631e4aa3479",
    f"{BASE_RELATIVE}/node-brittleness.jsonl": "3808cb358589588bf163c311ccebbeca8f6a47186b84a88174dd59495d4b33f1",
    f"{BASE_RELATIVE}/node-external-coverage.jsonl": "c3015ce7756fda2147bf19db90404d9d923d123c6f9eefe192a8e1f8d8e889a3",
    f"{BASE_RELATIVE}/epistemic-array-import-v0.4.jsonl": "7789796619283240947a3d1ce356b335c69784be870224d9b7e5a9036f9b7e87",
    f"{OVERLAY_RELATIVE}/manifest.json": "0f8b9b40d813945adcb3b9764cd184a0f892a27f4dc170e239eba9d6839201ab",
    f"{OVERLAY_RELATIVE}/integration.lock.json": "ee8e0eb5646628532ab5c798189a17363b6a755e1dde27b32b35475d6d0c10aa",
}
EXPECTED_SHEETS = {
    "Dashboard",
    "Node Brittleness",
    "Internal Sources",
    "Claim Passages",
    "Inherited Refs",
    "External Sources",
    "Reading List",
    "Review Queue",
    "Protocol",
    "Lists",
    "Overlay Changes",
    "Appraised Sources",
    "Edge Warrants",
    "Claim Status",
    "Node Status",
    "Internal Anchors",
    "Release State",
    "REF58 Overlay",
    "REF58 Sources",
    "REF58 Warrants",
    "REF58 Claim Status",
    "REF58 Node Status",
    "REF58 Anchors",
    "Critical Rerank",
    "Routing State",
    "COMPOBS Overview",
    "COMPOBS Internal",
    "COMPOBS Sources",
    "COMPOBS Relations",
    "COMPOBS Claims",
    "COMPOBS Boundaries",
}
REQUIRED_FILES = {
    "claim-graph-spine-data.json",
    "claim-warrant-status.jsonl",
    "combops-appraisal-role-coverage.jsonl",
    "combops-canonical-node.json",
    "combops-claim-warrant-status.jsonl",
    "combops-edge-warrants.jsonl",
    "combops-external-source-appraisals.jsonl",
    "combops-external-source-registry.jsonl",
    "combops-fault-routing-readback.json",
    "combops-inherited-citation-provenance.jsonl",
    "combops-internal-decision-anchors.jsonl",
    "combops-internal-source-bindings.jsonl",
    "combops-node-brittleness-overlay.jsonl",
    "combops-node-warrant-status.jsonl",
    "combops-semantic-boundaries.jsonl",
    "combops-source-excerpts.jsonl",
    "combops-typed-source-edges.jsonl",
    "critical-band-rerank-v0.5.jsonl",
    "critical-band-routing-v0.5.jsonl",
    "epistemic-array-evidence-seed-v0.5.xlsx",
    "epistemic-array-evidence-seed-v0.5.xlsx.inspect.ndjson",
    "epistemic-array-import-v0.5.jsonl",
    "evidence-seed-methodology-v0.5.md",
    "manifest-v0.5.json",
    "node-brittleness.jsonl",
    "node-external-coverage.jsonl",
    "node-warrant-status.jsonl",
    "seed-state-v0.5.json",
    "seed.lock.json",
}
COPIED_OVERLAY_FILES = {
    "combops-canonical-node.json": "canonical-node.json",
    "combops-internal-source-bindings.jsonl": "internal-source-bindings.jsonl",
    "combops-internal-decision-anchors.jsonl": "internal-decision-anchors.jsonl",
    "combops-external-source-registry.jsonl": "external-source-registry.jsonl",
    "combops-external-source-appraisals.jsonl": "external-source-appraisals.jsonl",
    "combops-inherited-citation-provenance.jsonl": "inherited-citation-provenance.jsonl",
    "combops-appraisal-role-coverage.jsonl": "appraisal-role-coverage.jsonl",
    "combops-source-excerpts.jsonl": "source-excerpts.jsonl",
    "combops-typed-source-edges.jsonl": "typed-source-edges.jsonl",
    "combops-edge-warrants.jsonl": "edge-warrants.jsonl",
    "combops-claim-warrant-status.jsonl": "claim-warrant-status.jsonl",
    "combops-node-warrant-status.jsonl": "node-warrant-status.jsonl",
    "combops-node-brittleness-overlay.jsonl": "node-brittleness-overlay.jsonl",
    "combops-semantic-boundaries.jsonl": "semantic-boundaries.jsonl",
    "combops-fault-routing-readback.json": "fault-routing-readback.json",
}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _object(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"expected object: {path}")
    return value


def _jsonl(path: Path) -> list[dict[str, Any]]:
    rows = []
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


def _sheet_names(workbook: Path) -> set[str]:
    with zipfile.ZipFile(workbook) as archive:
        if archive.testzip() is not None:
            raise ValueError("workbook_zip_corrupt")
        root = ET.fromstring(archive.read("xl/workbook.xml"))
    namespace = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    return {str(item.attrib.get("name")) for item in root.findall("m:sheets/m:sheet", namespace)}


def validate_epistemic_array_seed_v05(package_dir: Path, repo_root: Path) -> dict[str, Any]:
    """Validate the exact v0.4-to-v0.5 delta, claim ceilings, workbook, lock, and release."""

    errors: list[str] = []
    artifacts = package_dir / "artifacts"
    for name in sorted(REQUIRED_FILES):
        _error(errors, (artifacts / name).is_file(), f"missing_artifact:{name}")
    _error(errors, (package_dir / "README.md").is_file(), "missing_package_readme")
    if errors:
        return {"valid": False, "status": "INVALID_EPISTEMIC_ARRAY_SEED_V0_5", "errors": errors}

    for relative, expected in PARENT_HASHES.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_hash_mismatch:{relative}")

    manifest = _object(artifacts / "manifest-v0.5.json")
    lock = _object(artifacts / "seed.lock.json")
    state = _object(artifacts / "seed-state-v0.5.json")
    manifest_files = {str(item["file"]): str(item["sha256"]) for item in manifest.get("files", [])}
    actual_manifest_files = {
        path.name for path in artifacts.iterdir()
        if path.is_file() and path.name not in {"manifest-v0.5.json", "seed.lock.json"}
    }
    _error(errors, set(manifest_files) == actual_manifest_files, "manifest_file_set_mismatch")
    for name, expected in manifest_files.items():
        artifact_path = artifacts / name
        if not artifact_path.is_file():
            errors.append(f"missing_artifact:{name}")
            continue
        _error(errors, sha256_file(artifact_path) == expected, f"manifest_hash_mismatch:{name}")
    _error(errors, lock.get("manifest_sha256") == sha256_file(artifacts / "manifest-v0.5.json"), "lock_manifest_hash_mismatch")
    _error(errors, _mapping(lock.get("artifact_hashes")) == manifest_files, "lock_artifact_hash_set_mismatch")
    manifest_parents = {str(item.get("path")): str(item.get("sha256")) for item in manifest.get("parent_bindings", [])}
    state_parents = {str(item.get("path")): str(item.get("sha256")) for item in state.get("parent_bindings", [])}
    lock_parents = {str(item.get("path")): str(item.get("sha256")) for item in lock.get("parent_bindings", [])}
    _error(errors, manifest_parents == state_parents == lock_parents == PARENT_HASHES, "parent_binding_set_mismatch")

    overlay = repo_root / OVERLAY_RELATIVE
    for copied, source in COPIED_OVERLAY_FILES.items():
        copied_path = artifacts / copied
        source_path = overlay / source
        if not copied_path.is_file():
            errors.append(f"missing_artifact:{copied}")
        elif not source_path.is_file():
            errors.append(f"missing_overlay_source:{source}")
        else:
            _error(errors, sha256_file(copied_path) == sha256_file(source_path), f"overlay_copy_hash_mismatch:{copied}")

    base = repo_root / BASE_RELATIVE
    base_graph = _object(base / "claim-graph-spine-data.json")
    graph = _object(artifacts / "claim-graph-spine-data.json")
    base_nodes = {row["node_id"]: row for row in base_graph["nodes"]}
    nodes = {row["node_id"]: row for row in graph["nodes"]}
    _error(errors, set(nodes) - set(base_nodes) == {"COMPOBS-1"} and len(nodes) == 175, "graph_node_delta_mismatch")
    _error(errors, all(nodes[node_id] == row for node_id, row in base_nodes.items()), "base_graph_nodes_changed")
    _error(errors, graph["sources"][:25] == base_graph["sources"] and len(graph["sources"]) == 33, "graph_source_delta_mismatch")
    _error(errors, graph["edges"][:496] == base_graph["edges"] and len(graph["edges"]) == 504, "graph_edge_delta_mismatch")
    _error(errors, graph["search_packets"][:174] == base_graph["search_packets"] and len(graph["search_packets"]) == 175, "search_packet_delta_mismatch")
    _error(errors, graph["coverage"][:174] == base_graph["coverage"] and len(graph["coverage"]) == 175, "graph_coverage_delta_mismatch")
    summary = _mapping(graph.get("summary"))
    _error(
        errors,
        summary.get("version") == "0.5"
        and summary.get("node_count") == 175
        and summary.get("source_count") == 33
        and summary.get("edge_count") == 504
        and summary.get("search_packet_count") == 175
        and summary.get("orphan_node_count") == 5
        and summary.get("seeded_node_count") == 170
        and summary.get("external_anchor_count") == 7,
        "graph_summary_mismatch",
    )
    combops_sources = graph["sources"][25:]
    combops_edges = graph["edges"][496:]
    _error(errors, {row["source_id"] for row in combops_sources} == {f"SRC-{index:03d}" for index in range(26, 34)}, "combops_graph_source_ids_mismatch")
    _error(errors, {row["edge_id"] for row in combops_edges} == {f"EDGE-{index:04d}" for index in range(497, 505)}, "combops_graph_edge_ids_mismatch")
    _error(errors, all(row["node_id"] == "COMPOBS-1" and row["role"] == "Internal decision lineage" for row in combops_edges), "combops_internal_lineage_edge_mismatch")
    combops_node = nodes.get("COMPOBS-1", {})
    _error(errors, combops_node.get("family") == "COMPOBS" and combops_node.get("priority_tier") == "T1 - kill-gate support" and combops_node.get("review_stream") == "K1 - recoverability", "combops_node_contract_mismatch")

    base_brittle = {row["node_id"]: row for row in _jsonl(base / "node-brittleness.jsonl")}
    rebuilt_brittle = {row["node_id"]: row for row in _jsonl(artifacts / "node-brittleness.jsonl")}
    _error(errors, set(rebuilt_brittle) - set(base_brittle) == {"COMPOBS-1"} and len(rebuilt_brittle) == 175, "brittleness_node_delta_mismatch")
    _error(errors, all(rebuilt_brittle[node_id] == row for node_id, row in base_brittle.items()), "base_brittleness_changed")
    combops_brittle = rebuilt_brittle.get("COMPOBS-1", {})
    _error(
        errors,
        combops_brittle.get("brittleness_score") == 0
        and combops_brittle.get("brittleness_band") == "Low"
        and sum(int(combops_brittle.get(component, -999)) for component in COMPONENTS) == 0
        and combops_brittle.get("internal_candidate_passages") == 16
        and combops_brittle.get("internal_candidate_sources") == 8
        and combops_brittle.get("resolved_internal_reference_count") == 20
        and combops_brittle.get("appraised_source_count") == 25
        and combops_brittle.get("edge_warrant_count") == 13
        and combops_brittle.get("warrant_status") == "NO_NODE_WARRANT",
        "combops_brittleness_baseline_mismatch",
    )

    base_coverage = {row["node_id"]: row for row in _jsonl(base / "node-external-coverage.jsonl")}
    coverage = {row["node_id"]: row for row in _jsonl(artifacts / "node-external-coverage.jsonl")}
    _error(errors, set(coverage) - set(base_coverage) == {"COMPOBS-1"} and all(coverage[node_id] == row for node_id, row in base_coverage.items()), "external_coverage_delta_mismatch")
    _error(errors, coverage["COMPOBS-1"].get("appraised_sources") == 25 and coverage["COMPOBS-1"].get("warranted_edges") == 13 and coverage["COMPOBS-1"].get("node_warrant_granted") is False, "combops_external_coverage_mismatch")

    internal_sources = _jsonl(artifacts / "combops-internal-source-bindings.jsonl")
    anchors = _jsonl(artifacts / "combops-internal-decision-anchors.jsonl")
    external_sources = _jsonl(artifacts / "combops-external-source-registry.jsonl")
    appraisals = _jsonl(artifacts / "combops-external-source-appraisals.jsonl")
    inherited = _jsonl(artifacts / "combops-inherited-citation-provenance.jsonl")
    roles = _jsonl(artifacts / "combops-appraisal-role-coverage.jsonl")
    excerpts = _jsonl(artifacts / "combops-source-excerpts.jsonl")
    typed_edges = _jsonl(artifacts / "combops-typed-source-edges.jsonl")
    warrants = _jsonl(artifacts / "combops-edge-warrants.jsonl")
    claims = _jsonl(artifacts / "combops-claim-warrant-status.jsonl")
    node_status = _jsonl(artifacts / "combops-node-warrant-status.jsonl")
    boundaries = _jsonl(artifacts / "combops-semantic-boundaries.jsonl")
    _error(errors, len(internal_sources) == 8 and len(anchors) == 16, "combops_internal_lineage_count_mismatch")
    _error(errors, set(row["source_id"] for row in anchors) == set(row["source_id"] for row in internal_sources), "combops_internal_source_coverage_mismatch")
    _error(
        errors,
        len(external_sources) == len(appraisals) == 25
        and Counter(row.get("full_text_status") for row in appraisals)
        == Counter({"FULL_TEXT_APPRAISED": 23, "ACCESS_LIMITED_APPRAISAL": 2}),
        "combops_external_appraisal_count_mismatch",
    )
    _error(errors, len(inherited) == 20 and len(roles) == 8 and len(excerpts) == 15, "combops_provenance_role_excerpt_count_mismatch")
    _error(errors, len(typed_edges) == len(warrants) == 13 and {row["edge_id"] for row in typed_edges} == {row["edge_id"] for row in warrants}, "combops_typed_warrant_edge_mismatch")
    _error(errors, Counter(row["warrant_class"] for row in warrants) == Counter({"BOUNDARY_RELATION_WARRANT": 6, "BOUNDED_FORMAL_WARRANT": 4, "BOUNDED_METHOD_WARRANT": 2, "BOUNDED_ENGINEERING_WARRANT": 1}), "combops_warrant_class_mismatch")
    _error(errors, sum(row["positive_support_counting"] is True for row in warrants) == 7 and sum(row["positive_support_counting"] is False for row in warrants) == 6, "combops_warrant_polarity_mismatch")
    _error(errors, len(claims) == 13 and sum(row["claim_warrant_granted"] is True for row in claims) == 4 and sum(row["claim_warrant_granted"] is False for row in claims) == 9, "combops_claim_warrant_split_mismatch")
    _error(errors, len(node_status) == 1 and node_status[0].get("node_warrant_granted") is False and node_status[0].get("bounded_standalone_claim_warrant_count") == 4 and node_status[0].get("standalone_claim_warrant_withheld_count") == 9, "combops_node_withholding_mismatch")
    _error(errors, len(boundaries) == 9 and all(row.get("present_in_released_v0_5_seed") is False for row in boundaries), "combops_source_overlay_boundary_history_mismatch")
    fault = _object(artifacts / "combops-fault-routing-readback.json")
    _error(errors, fault.get("mapped_fault_count") == fault.get("fault_status_change_count") == fault.get("fault_closure_count") == 0, "combops_fault_boundary_mismatch")

    base_claims = _jsonl(base / "claim-warrant-status.jsonl")
    global_claims = _jsonl(artifacts / "claim-warrant-status.jsonl")
    base_nodes = _jsonl(base / "node-warrant-status.jsonl")
    global_nodes = _jsonl(artifacts / "node-warrant-status.jsonl")
    _error(errors, global_claims[:5] == base_claims and global_claims[5:] == claims and len(global_claims) == 18, "global_claim_status_delta_mismatch")
    _error(errors, global_nodes[:2] == base_nodes and global_nodes[2:] == node_status and len(global_nodes) == 3, "global_node_status_delta_mismatch")

    rerank = _jsonl(artifacts / "critical-band-rerank-v0.5.jsonl")
    routes = _jsonl(artifacts / "critical-band-routing-v0.5.jsonl")
    critical = [row for row in rerank if row.get("brittleness_band") == "Critical"]
    dispositions = Counter(row.get("routing_disposition") for row in critical)
    _error(errors, len(rerank) == 175 and len(critical) == 75 and next(row for row in rerank if row["node_id"] == "COMPOBS-1")["routing_disposition"] == "OUTSIDE_CRITICAL_BAND", "critical_rerank_count_mismatch")
    _error(errors, dispositions == Counter({"ELIGIBLE_FOR_NEXT_CRITICAL_BAND_REVIEW": 66, "PRIOR_APPRAISAL_AND_FORMAL_REPAIR_COMPLETE_SCORE_NOT_RECALCULATED": 6, "ROUTE_TO_GRAPH_REPAIR_REGISTRY_BEFORE_LITERATURE_REVIEW": 3}), "critical_routing_count_mismatch")
    _error(errors, [row.get("status") for row in routes] == ["COMPLETED_IN_V0_5", "PENDING_SEPARATE_SELECTION", "DO_NOT_RESELECT_AS_UNREVIEWED"], "v05_route_state_mismatch")

    imports = _jsonl(artifacts / "epistemic-array-import-v0.5.jsonl")
    import_counts = Counter(row.get("record_type") for row in imports)
    required_import_counts = {
        "claim_node": 175,
        "node_brittleness": 175,
        "critical_band_rerank": 175,
        "critical_band_route": 3,
        "combops_canonical_node": 1,
        "combops_internal_source": 8,
        "combops_internal_anchor": 16,
        "combops_external_source": 25,
        "combops_external_source_appraisal": 25,
        "combops_inherited_citation_provenance": 20,
        "combops_appraisal_role": 8,
        "combops_source_excerpt": 15,
        "combops_typed_external_edge": 13,
        "combops_external_edge_warrant": 13,
        "combops_claim_warrant_status": 13,
        "combops_node_warrant_status": 1,
        "combops_initial_brittleness_baseline": 1,
        "combops_semantic_boundary": 9,
        "protocol": 1,
    }
    for record_type, expected in required_import_counts.items():
        _error(errors, import_counts.get(record_type) == expected, f"import_record_count_mismatch:{record_type}")
    _error(errors, len(imports) == 9964, "import_total_count_mismatch")
    protocols = [row for row in imports if row.get("record_type") == "protocol"]
    _error(errors, len(protocols) == 1 and protocols[0].get("record_id") == "EA-SEED-V0.5-PROTOCOL" and protocols[0].get("payload", {}).get("next_gate") == NEXT_GATE, "import_protocol_mismatch")

    authority = _mapping(state.get("authority_boundary"))
    _error(
        errors,
        manifest.get("status") == state.get("status") == STATUS
        and manifest.get("next_gate") == state.get("next_gate") == lock.get("next_gate") == NEXT_GATE
        and authority.get("frozen_v0_4_seed_modified") is False
        and authority.get("frozen_v0_4_claim_graph_modified") is False
        and authority.get("v0_5_derivative_graph_created") is True
        and authority.get("combops_node_warrant_granted") is False
        and authority.get("fault_status_changed") is False
        and authority.get("fault_closed") is False
        and authority.get("monograph_edited") is False
        and authority.get("scientific_result_created") is False
        and authority.get("action_authority_granted") is False
        and authority.get("publication_authorized") is False
        and authority.get("commit_created") is False
        and authority.get("pushed") is False
        and lock.get("frozen_v0_4_seed_modified") is False
        and lock.get("combops_node_warrant_count") == 0
        and lock.get("faults_closed") == 0,
        "seed_state_authority_boundary_mismatch",
    )

    workbook = artifacts / "epistemic-array-evidence-seed-v0.5.xlsx"
    try:
        sheets = _sheet_names(workbook)
    except Exception:
        sheets = set()
        errors.append("workbook_integrity_failure")
    _error(errors, sheets == EXPECTED_SHEETS, "workbook_sheet_set_mismatch")
    inspect_text = (artifacts / "epistemic-array-evidence-seed-v0.5.xlsx.inspect.ndjson").read_text(encoding="utf-8")
    _error(errors, '"sheets":31' in inspect_text and '"name":"COMPOBS Overview"' in inspect_text, "workbook_inspect_mismatch")

    release = repo_root / RELEASE_RELATIVE
    _error(errors, release.is_file(), "missing_release_archive")
    if release.is_file():
        try:
            with zipfile.ZipFile(release) as archive:
                _error(errors, archive.testzip() is None, "release_archive_corrupt")
                names = set(archive.namelist())
            prefix = "epistemic-array-evidence-seed-v0.5/"
            for name in ("README.md", "artifacts/manifest-v0.5.json", "artifacts/seed.lock.json", "artifacts/epistemic-array-evidence-seed-v0.5.xlsx"):
                _error(errors, prefix + name in names, f"release_missing:{name}")
        except zipfile.BadZipFile:
            errors.append("release_archive_invalid")

    counts = _mapping(manifest.get("counts"))
    _error(errors, counts.get("nodes") == 175 and counts.get("graph_sources") == 33 and counts.get("graph_internal_edges") == 504 and counts.get("import_records") == 9964 and counts.get("workbook_sheets") == 31, "manifest_primary_counts_mismatch")
    _error(errors, counts.get("brittleness_bands") == {"Critical": 75, "High": 44, "Low": 7, "Medium": 49} and counts.get("critical_nodes_eligible_for_new_review") == 66, "manifest_routing_counts_mismatch")
    return {
        "valid": not errors,
        "status": STATUS if not errors else "INVALID_EPISTEMIC_ARRAY_SEED_V0_5",
        "errors": sorted(set(errors)),
        "nodes": len(rebuilt_brittle),
        "graph_sources": len(graph.get("sources", [])),
        "graph_internal_edges": len(graph.get("edges", [])),
        "combops_internal_sources": len(internal_sources),
        "combops_internal_anchors": len(anchors),
        "combops_external_appraisals": len(appraisals),
        "combops_edge_warrants": len(warrants),
        "combops_positive_edge_warrants": sum(row.get("positive_support_counting") is True for row in warrants),
        "combops_non_positive_boundary_warrants": sum(row.get("positive_support_counting") is False for row in warrants),
        "combops_bounded_claim_warrants": sum(row.get("claim_warrant_granted") is True for row in claims),
        "combops_withheld_claim_warrants": sum(row.get("claim_warrant_granted") is False for row in claims),
        "combops_node_warrants": sum(row.get("node_warrant_granted") is True for row in node_status),
        "critical_nodes": len(critical),
        "critical_nodes_eligible_for_new_review": dispositions.get("ELIGIBLE_FOR_NEXT_CRITICAL_BAND_REVIEW", 0),
        "workbook_sheets": len(sheets),
        "fault_status": "UNCHANGED_NO_COMPOBS_FAULT_BINDING",
        "next_gate": NEXT_GATE,
    }

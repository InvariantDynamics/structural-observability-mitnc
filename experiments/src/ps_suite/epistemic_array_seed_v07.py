"""Fail-closed validation for Epistemic Array evidence seed v0.7."""

from __future__ import annotations

from collections import Counter
import hashlib
import json
from pathlib import Path
from typing import Any, Mapping
import xml.etree.ElementTree as ET
import zipfile

from ps_suite.epistemic_array_seed_v06 import EXPECTED_SHEETS as V06_SHEETS
from ps_suite.epistemic_array_seed_v06 import validate_epistemic_array_seed_v06


MONOGRAPH = Path("projects/structural-observability-theory/research-monograph")
PACKAGE_RELATIVE = MONOGRAPH / "epistemic-array-evidence-seed-v0.7"
BASE_PACKAGE_RELATIVE = MONOGRAPH / "epistemic-array-evidence-seed-v0.6"
BASE_RELATIVE = BASE_PACKAGE_RELATIVE / "artifacts"
INTAKE_RELATIVE = MONOGRAPH / "phf-pbro-ebcl-array-intake-v0.1"
DECISION_RELATIVE = MONOGRAPH / "phf-pbro-ebcl-array-intake-review-decision-v0.1"
RELEASE_RELATIVE = MONOGRAPH / "releases/epistemic-array-evidence-seed-v0.7.zip"
STATUS = "REBUILT_FROM_FROZEN_V0_6_AND_ACCEPTED_PHF_PBRO_EBCL_INTERNAL_SEED_INTEGRATION"
NEXT_GATE = "COMPLETE_EXTERNAL_IDENTITY_RESOLUTION_DEDUPLICATION_AND_FULL_TEXT_APPRAISAL"
NEW_NODE_IDS = {"PHF-1", "PHF-2", "PBRO-1", "PBRO-2", "EBCL-1", "EBCL-2"}
PROMOTIONS = {
    "PROPOSED-PHF-1": "PHF-1", "PROPOSED-PHF-2": "PHF-2",
    "PROPOSED-PBRO-1": "PBRO-1", "PROPOSED-PBRO-2": "PBRO-2",
    "PROPOSED-EBCL-1": "EBCL-1", "PROPOSED-EBCL-2": "EBCL-2",
}
COMPONENTS = (
    "internal_grounding_gap", "citation_resolution_gap", "direct_external_gap", "method_gap",
    "rival_gap", "role_diversity_gap", "candidate_volume_gap", "inherited_provenance_gap",
)
EXPECTED_BANDS = {"Critical": 72, "High": 51, "Medium": 51, "Low": 7}
EXPECTED_SHEETS = V06_SHEETS | {
    "PHF-PBRO-EBCL Overview", "PHF-PBRO-EBCL Sources", "PHF-PBRO-EBCL Passages",
    "PHF-PBRO-EBCL Claims", "PHF-PBRO-EBCL Routes", "PHF-PBRO-EBCL Nodes",
    "PHF-PBRO-EBCL Reading", "PHF-PBRO-EBCL Boundaries",
}

PARENT_HASHES = {
    f"{BASE_RELATIVE}/manifest-v0.6.json": "ffb9756abe401dbd60dfe84c090a95b42bd97b061b4c736f89a593b61a20f501",
    f"{BASE_RELATIVE}/seed.lock.json": "f68813ffcff13a705545ac43e06737be2eabf67f6c0d75471e90f07609d24010",
    f"{BASE_RELATIVE}/claim-graph-spine-data.json": "cb004f64bb50b737154d5240dd8baee24dbe01feecc4c71be83870d413511dfc",
    f"{BASE_RELATIVE}/internal-source-registry.jsonl": "2a11bbc1c4fb06520c7b9959f93bb599fc6a756a5d4aa0b17562f035b4d3e770",
    f"{BASE_RELATIVE}/internal-passages.jsonl": "1eb78cfe5fd6e55dc7244ee1039f57c0c8e4f3519bcda63c70a8c1854e5cd932",
    f"{INTAKE_RELATIVE}/manifest.json": "8e3a21d17078d751ac39d590617ff09763f02fc7b8e3b89abc6f0b82927ad549",
    f"{INTAKE_RELATIVE}/intake.lock.json": "03869a2419a4433d7c1a1b4ef82404f7e8c8e10b9387466d6eb29ef48c31d495",
    f"{DECISION_RELATIVE}/manifest.json": "3cd4e895844064eee9571130c367b93e7bef160a64cf055db01b9146832823ab",
    f"{DECISION_RELATIVE}/decision.lock.json": "a15e832585726af895103f3c2e867ed49a415afa46434f70d43a744823f03129",
    f"{DECISION_RELATIVE}/decision-record.json": "a4c42e336fef63ae16299b11f5e569b8b83e5b5ce1f6ac460797a650339ca874",
}

REQUIRED_FILES = {
    "claim-graph-spine-data.json", "internal-source-registry.jsonl", "internal-passages.jsonl",
    "node-internal-passage-mappings.jsonl", "node-internal-coverage.jsonl", "node-brittleness.jsonl",
    "claim-warrant-status.jsonl", "node-warrant-status.jsonl", "critical-band-rerank-v0.7.jsonl",
    "critical-band-routing-v0.7.jsonl", "epistemic-array-import-v0.7.jsonl",
    "epistemic-array-evidence-seed-v0.7.xlsx", "epistemic-array-evidence-seed-v0.7.xlsx.inspect.ndjson",
    "evidence-seed-methodology-v0.7.md", "seed-state-v0.7.json", "manifest-v0.7.json", "seed.lock.json",
    "phf-pbro-ebcl-node-promotions.jsonl", "phf-pbro-ebcl-internal-sources.jsonl",
    "phf-pbro-ebcl-internal-passages.jsonl", "phf-pbro-ebcl-claim-fragments.jsonl",
    "phf-pbro-ebcl-claim-node-routes.jsonl", "phf-pbro-ebcl-priority-reading-candidates.jsonl",
    "phf-pbro-ebcl-bibliography-page-index.jsonl", "phf-pbro-ebcl-open-exclusions.jsonl",
    "phf-pbro-ebcl-review-decisions.jsonl", "phf-pbro-ebcl-integration-state.json",
    "phf-pbro-ebcl-integration.lock.json",
}

REGENERATED_FROM_V06 = {
    "manifest-v0.6.json", "seed.lock.json", "seed-state-v0.6.json",
    "epistemic-array-evidence-seed-v0.6.xlsx", "epistemic-array-evidence-seed-v0.6.xlsx.inspect.ndjson",
    "epistemic-array-import-v0.6.jsonl", "evidence-seed-methodology-v0.6.md",
    "claim-graph-spine-data.json", "internal-source-registry.jsonl", "internal-passages.jsonl",
    "node-internal-passage-mappings.jsonl", "node-internal-coverage.jsonl", "node-brittleness.jsonl",
    "claim-warrant-status.jsonl", "node-warrant-status.jsonl", "critical-band-rerank-v0.6.jsonl",
    "critical-band-routing-v0.6.jsonl",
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


def _sheet_names(workbook: Path) -> set[str]:
    with zipfile.ZipFile(workbook) as archive:
        if archive.testzip() is not None:
            raise ValueError("workbook_zip_corrupt")
        root = ET.fromstring(archive.read("xl/workbook.xml"))
    namespace = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    return {str(item.attrib.get("name")) for item in root.findall("m:sheets/m:sheet", namespace)}


def validate_epistemic_array_seed_v07(package_dir: Path, repo_root: Path) -> dict[str, Any]:
    errors: list[str] = []
    artifacts = package_dir / "artifacts"

    def check(condition: bool, error: str) -> None:
        if not condition:
            errors.append(error)

    for name in sorted(REQUIRED_FILES):
        check((artifacts / name).is_file(), f"missing_artifact:{name}")
    check((package_dir / "README.md").is_file(), "missing_package_readme")
    release = repo_root / RELEASE_RELATIVE
    check(release.is_file(), "missing_release_archive")
    if errors:
        return {"valid": False, "status": "INVALID_EPISTEMIC_ARRAY_SEED_V0_7", "errors": errors}

    base = repo_root / BASE_RELATIVE
    base_result = validate_epistemic_array_seed_v06(repo_root / BASE_PACKAGE_RELATIVE, repo_root)
    check(base_result.get("valid") is True, "base_v0_6_invalid")
    for relative, expected in PARENT_HASHES.items():
        path = repo_root / relative
        check(path.is_file(), f"missing_parent:{relative}")
        if path.is_file():
            check(sha256_file(path) == expected, f"parent_hash_mismatch:{relative}")

    manifest = _object(artifacts / "manifest-v0.7.json")
    lock = _object(artifacts / "seed.lock.json")
    state = _object(artifacts / "seed-state-v0.7.json")
    manifest_files = {str(item["file"]): str(item["sha256"]) for item in manifest.get("files", [])}
    actual_manifest_files = {
        path.name for path in artifacts.iterdir()
        if path.is_file() and path.name not in {"manifest-v0.7.json", "seed.lock.json"}
    }
    check(set(manifest_files) == actual_manifest_files, "manifest_file_set_mismatch")
    for name, expected in manifest_files.items():
        artifact_path = artifacts / name
        if not artifact_path.is_file():
            errors.append(f"missing_artifact:{name}")
            continue
        check(sha256_file(artifact_path) == expected, f"manifest_hash_mismatch:{name}")
    check(lock.get("manifest_sha256") == sha256_file(artifacts / "manifest-v0.7.json"), "lock_manifest_hash_mismatch")
    check(_mapping(lock.get("artifact_hashes")) == manifest_files, "lock_artifact_hash_set_mismatch")

    manifest_parents = {str(item.get("path")): str(item.get("sha256")) for item in manifest.get("parent_bindings", [])}
    state_parents = {str(item.get("path")): str(item.get("sha256")) for item in state.get("parent_bindings", [])}
    lock_parents = {str(item.get("path")): str(item.get("sha256")) for item in lock.get("parent_bindings", [])}
    check(manifest_parents == state_parents == lock_parents == PARENT_HASHES, "parent_binding_set_mismatch")

    base_manifest = _object(base / "manifest-v0.6.json")
    for item in base_manifest.get("files", []):
        name = str(item["file"])
        if name not in REGENERATED_FROM_V06:
            check(manifest_files.get(name) == item["sha256"], f"frozen_v0_6_artifact_changed_or_missing:{name}")

    promotions = _jsonl(artifacts / "phf-pbro-ebcl-node-promotions.jsonl")
    sources = _jsonl(artifacts / "phf-pbro-ebcl-internal-sources.jsonl")
    passages = _jsonl(artifacts / "phf-pbro-ebcl-internal-passages.jsonl")
    claims = _jsonl(artifacts / "phf-pbro-ebcl-claim-fragments.jsonl")
    routes = _jsonl(artifacts / "phf-pbro-ebcl-claim-node-routes.jsonl")
    reading = _jsonl(artifacts / "phf-pbro-ebcl-priority-reading-candidates.jsonl")
    decisions = _jsonl(artifacts / "phf-pbro-ebcl-review-decisions.jsonl")
    check({row["source_node_id"]: row["canonical_node_id"] for row in promotions} == PROMOTIONS, "promotion_map_mismatch")
    check(len(sources) == 13 and len(passages) == 81 and len(claims) == 33 and len(routes) == 109 and len(reading) == 48 and len(decisions) == 294, "integration_count_mismatch")
    check(all(row.get("decision") == "ACCEPT_AS_PROPOSED" for row in decisions), "decision_acceptance_mismatch")
    check(all(row.get("available") is True and row.get("source_state") == "HASH_VERIFIED_DURABLE_ICLOUD_PDF" and row.get("warrant_status") == "NO_WARRANT" for row in sources), "source_boundary_mismatch")
    for row in sources:
        source_path = Path(str(row["path"]))
        check(source_path.is_file(), f"durable_source_missing:{row['source_id']}")
        if source_path.is_file():
            check(sha256_file(source_path) == row["sha256"] and source_path.stat().st_size == row["file_size"], f"durable_source_binding_mismatch:{row['source_id']}")
    check(all(row.get("warrant_status") == "NO_WARRANT" and row.get("typed_edge_created") is False for row in routes), "route_warrant_boundary_mismatch")
    check(all(row.get("identity_verification") == "NOT_VERIFIED_IN_THIS_SLICE" and row.get("full_text_appraisal_status") == "NOT_STARTED" and row.get("typed_edge_created") is False and row.get("warrant_status") == "NO_WARRANT" for row in reading), "external_candidate_boundary_mismatch")

    graph = _object(artifacts / "claim-graph-spine-data.json")
    base_graph = _object(base / "claim-graph-spine-data.json")
    check(len(graph.get("nodes", [])) == 181 and len(graph.get("sources", [])) == 33 and len(graph.get("edges", [])) == 504 and len(graph.get("search_packets", [])) == 181 and len(graph.get("coverage", [])) == 181, "graph_count_mismatch")
    check(graph.get("sources") == base_graph.get("sources") and graph.get("edges") == base_graph.get("edges"), "graph_lineage_changed")
    check(graph.get("nodes", [])[:175] == base_graph.get("nodes", []), "base_node_roster_changed")
    check({row["node_id"] for row in graph.get("nodes", [])[175:]} == NEW_NODE_IDS, "new_node_roster_mismatch")
    summary = _mapping(graph.get("summary"))
    check(summary.get("version") == "0.7" and summary.get("internally_evidence_seeded_node_count") == 176 and summary.get("accepted_phf_pbro_ebcl_route_count") == 109, "graph_summary_mismatch")

    all_sources = _jsonl(artifacts / "internal-source-registry.jsonl")
    all_passages = _jsonl(artifacts / "internal-passages.jsonl")
    all_mappings = _jsonl(artifacts / "node-internal-passage-mappings.jsonl")
    coverage = _jsonl(artifacts / "node-internal-coverage.jsonl")
    check(all_sources == _jsonl(base / "internal-source-registry.jsonl") + sources, "internal_source_registry_delta_mismatch")
    check(all_passages == _jsonl(base / "internal-passages.jsonl") + passages, "internal_passage_registry_delta_mismatch")
    check(all_mappings == _jsonl(base / "node-internal-passage-mappings.jsonl") + routes, "internal_mapping_registry_delta_mismatch")
    check(len(coverage) == 181 and {row["node_id"] for row in coverage} == {row["node_id"] for row in graph["nodes"]}, "internal_coverage_roster_mismatch")

    base_brittleness_rows = _jsonl(base / "node-brittleness.jsonl")
    brittleness_rows = _jsonl(artifacts / "node-brittleness.jsonl")
    check(brittleness_rows[:175] == base_brittleness_rows, "existing_v0_6_brittleness_changed")
    new_brittleness = brittleness_rows[175:]
    check(len(new_brittleness) == 6 and {row["node_id"] for row in new_brittleness} == NEW_NODE_IDS, "new_brittleness_roster_mismatch")
    for row in new_brittleness:
        check(sum(int(row[key]) for key in COMPONENTS) == row.get("brittleness_score") == 65, f"new_brittleness_arithmetic_mismatch:{row['node_id']}")
        check(row.get("brittleness_band") == "High" and row.get("node_warrant_granted") is False and row.get("warrant_status") == "NO_WARRANT_INTERNAL_SEED_ONLY", f"new_brittleness_boundary_mismatch:{row['node_id']}")
    bands = Counter(row["brittleness_band"] for row in brittleness_rows)
    check(dict(bands) == EXPECTED_BANDS, "brittleness_band_counts_mismatch")

    claim_status = _jsonl(artifacts / "claim-warrant-status.jsonl")
    node_status = _jsonl(artifacts / "node-warrant-status.jsonl")
    new_claim_status = claim_status[len(_jsonl(base / "claim-warrant-status.jsonl")):]
    new_node_status = node_status[len(_jsonl(base / "node-warrant-status.jsonl")):]
    check(len(new_claim_status) == 33 and all(row.get("claim_warrant_granted") is False for row in new_claim_status), "claim_warrant_boundary_mismatch")
    check(len(new_node_status) == 6 and {row["node_id"] for row in new_node_status} == NEW_NODE_IDS and all(row.get("node_warrant_granted") is False for row in new_node_status), "node_warrant_boundary_mismatch")

    rerank = _jsonl(artifacts / "critical-band-rerank-v0.7.jsonl")
    routing = _jsonl(artifacts / "critical-band-routing-v0.7.jsonl")
    check(len(rerank) == 181 and {row["node_id"] for row in rerank} == {row["node_id"] for row in brittleness_rows}, "rerank_roster_mismatch")
    check(sum(row["brittleness_band"] == "Critical" for row in rerank) == 72, "critical_count_mismatch")
    check(sum(row["routing_disposition"] == "ELIGIBLE_FOR_NEXT_CRITICAL_BAND_REVIEW" for row in rerank) == 63, "eligible_critical_count_mismatch")
    check(len(routing) == 4 and routing[1]["status"] == "PENDING_SEPARATE_APPRAISAL" and routing[2]["score_effect"] == "NONE_EXISTING_175_ROWS_PRESERVED" and routing[3]["score_effect"] == "NONE_SELECTION_NOT_EXECUTED", "routing_boundary_mismatch")

    imports = _jsonl(artifacts / "epistemic-array-import-v0.7.jsonl")
    import_keys = [(row["record_type"], row["record_id"]) for row in imports]
    check(len(import_keys) == len(set(import_keys)), "duplicate_import_record_key")
    check(len(imports) == 10422, "import_record_count_mismatch")

    check(state.get("status") == manifest.get("status") == STATUS, "status_mismatch")
    check(state.get("next_gate") == manifest.get("next_gate") == lock.get("next_gate") == NEXT_GATE, "next_gate_mismatch")
    check(state.get("brittleness_bands") == EXPECTED_BANDS and state.get("critical_nodes") == 72 and state.get("critical_nodes_eligible_for_new_review") == 63, "state_routing_counts_mismatch")
    authority = _mapping(state.get("authority_boundary"))
    expected_true = {"six_nodes_promoted_in_v0_7", "internal_source_routes_integrated", "six_initial_new_node_baselines_created"}
    check(all(bool(value) is (key in expected_true) for key, value in authority.items()), "authority_boundary_mismatch")
    check(manifest.get("authority") == authority, "manifest_authority_mismatch")

    workbook = artifacts / "epistemic-array-evidence-seed-v0.7.xlsx"
    try:
        sheets = _sheet_names(workbook)
        check(sheets == EXPECTED_SHEETS, "workbook_sheet_set_mismatch")
        with zipfile.ZipFile(workbook) as archive:
            xml_payload = b"\n".join(archive.read(name) for name in archive.namelist() if name.endswith(".xml"))
        for token in (b"#REF!", b"#DIV/0!", b"#VALUE!", b"#NAME?", b"#N/A"):
            check(token not in xml_payload, f"workbook_formula_error:{token.decode()}")
    except Exception as exc:
        sheets = set()
        errors.append(f"workbook_validation_error:{type(exc).__name__}")

    try:
        with zipfile.ZipFile(release) as archive:
            check(archive.testzip() is None, "release_zip_corrupt")
            expected_entries = {
                f"{package_dir.name}/{path.relative_to(package_dir)}" for path in package_dir.rglob("*") if path.is_file()
            }
            check(set(archive.namelist()) == expected_entries, "release_entry_set_mismatch")
            for entry in expected_entries:
                check(hashlib.sha256(archive.read(entry)).hexdigest() == sha256_file(package_dir.parent / entry), f"release_entry_hash_mismatch:{entry}")
    except Exception as exc:
        errors.append(f"release_validation_error:{type(exc).__name__}")

    manifest_counts = _mapping(manifest.get("counts"))
    check(manifest_counts.get("nodes") == 181 and manifest_counts.get("workbook_sheets") == 48 and manifest_counts.get("import_records") == 10422, "manifest_counts_mismatch")
    check(lock.get("accepted_internal_source_count") == 13 and lock.get("accepted_internal_passage_count") == 81 and lock.get("accepted_internal_claim_count") == 33 and lock.get("accepted_internal_route_count") == 109 and lock.get("promoted_node_count") == 6 and lock.get("staged_external_candidate_count") == 48, "lock_integration_counts_mismatch")
    check(lock.get("typed_external_edge_count") == lock.get("claim_warrant_count") == lock.get("node_warrant_count") == lock.get("fault_status_change_count") == 0, "lock_authority_counts_mismatch")

    return {
        "valid": not errors,
        "status": "PASS" if not errors else "INVALID_EPISTEMIC_ARRAY_SEED_V0_7",
        "errors": errors,
        "nodes": len(brittleness_rows),
        "brittleness_bands": dict(bands),
        "critical_nodes": sum(row["brittleness_band"] == "Critical" for row in rerank),
        "eligible_critical_nodes": sum(row["routing_disposition"] == "ELIGIBLE_FOR_NEXT_CRITICAL_BAND_REVIEW" for row in rerank),
        "internal_sources_added": len(sources),
        "internal_passages_added": len(passages),
        "internal_claims_added": len(claims),
        "internal_routes_added": len(routes),
        "promoted_nodes": len(promotions),
        "staged_external_candidates": len(reading),
        "typed_external_edges": 0,
        "claim_warrants": 0,
        "node_warrants": 0,
        "workbook_sheets": len(sheets),
        "existing_v0_6_brittleness_preserved": brittleness_rows[:175] == base_brittleness_rows,
        "next_gate": NEXT_GATE,
    }

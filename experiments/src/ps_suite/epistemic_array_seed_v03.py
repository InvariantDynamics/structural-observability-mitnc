"""Fail-closed validation for Epistemic Array evidence seed v0.3."""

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
    "epistemic-array-evidence-seed-v0.3"
)
BASE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.2/artifacts"
)
OVERLAY_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-node-warrant-brittleness-integration-v0.1"
)
EDGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-edge-warrant-integration-v0.1"
)
TYPED_EDGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-typed-edge-integration-v0.1"
)
TRANCHE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-appraisal-tranche-01-v0.1"
)
RELEASE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/releases/"
    "epistemic-array-evidence-seed-v0.3.zip"
)
STATUS = "REBUILT_FROM_APPROVED_OVERLAY"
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
    f"{BASE_RELATIVE}/manifest-v0.2.json": "83cd982202fd0fffbaf438b8c79ae27e580f2f84d63117ca5bb75e0aa799a3d7",
    f"{OVERLAY_RELATIVE}/manifest.json": "c802838df66d80ae6c498677df119ede03d37b725ab26cb41bdf40ce05a08bc0",
    f"{OVERLAY_RELATIVE}/integration.lock.json": "a475dbe62d7d4e6dca7d10036f2158178f70d1b52cd4c5090d78f125352be05e",
    f"{EDGE_RELATIVE}/edge-warrants.jsonl": "fa9a66eba67c8013d2dfb04007ed5e1b26abe3ad32aec06706fea41c1a9ab616",
    f"{TYPED_EDGE_RELATIVE}/typed-edges.jsonl": "5e5fea6198cae4e12c7e1b036b1852f7f77e19a422808c4c35cc1ac8de532588",
    f"{TRANCHE_RELATIVE}/manifest.json": "f2235197e5422fef28769dd0211cc01c177aacdacf409d75ea4f1cffbee9692a",
    f"{TRANCHE_RELATIVE}/source-candidates.jsonl": "cd936e74b41070169cde9f8fa6a061089660d8a5caf379713fe00670c6d94ed3",
    f"{TRANCHE_RELATIVE}/source-appraisals.jsonl": "47dab3071cd6f254f8e15b4ea4c582ba73904c049726fa0891d8b7149384b3e0",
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
}
REQUIRED_CUSTOM_FILES = {
    "appraised-edge-warrants.jsonl",
    "appraised-internal-anchors.jsonl",
    "appraised-methods-bibliography.bib",
    "appraised-typed-edges.jsonl",
    "claim-warrant-status.jsonl",
    "epistemic-array-evidence-seed-v0.3.xlsx",
    "epistemic-array-import-v0.3.jsonl",
    "evidence-seed-methodology-v0.3.md",
    "manifest-v0.3.json",
    "methods-source-candidates.jsonl",
    "node-warrant-status.jsonl",
    "overlay-changes.jsonl",
    "seed-state-v0.3.json",
    "seed.lock.json",
    "source-appraisals.jsonl",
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


def validate_epistemic_array_seed_v03(package_dir: Path, repo_root: Path) -> dict[str, Any]:
    """Validate lineage, the two-node delta, warrants, authority boundaries, and workbook."""

    errors: list[str] = []
    artifacts = package_dir / "artifacts"
    for name in sorted(REQUIRED_CUSTOM_FILES):
        _error(errors, (artifacts / name).is_file(), f"missing_artifact:{name}")
    _error(errors, (package_dir / "README.md").is_file(), "missing_package_readme")
    if errors:
        return {"valid": False, "status": "INVALID_EPISTEMIC_ARRAY_SEED_V0_3", "errors": errors}

    for relative, expected in PARENT_HASHES.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_hash_mismatch:{relative}")

    manifest = _object(artifacts / "manifest-v0.3.json")
    lock = _object(artifacts / "seed.lock.json")
    state = _object(artifacts / "seed-state-v0.3.json")
    manifest_files = {str(item["file"]): str(item["sha256"]) for item in manifest.get("files", [])}
    actual_manifest_files = {
        path.name for path in artifacts.iterdir()
        if path.is_file() and path.name not in {"manifest-v0.3.json", "seed.lock.json"}
    }
    _error(errors, set(manifest_files) == actual_manifest_files, "manifest_file_set_mismatch")
    for name, expected in manifest_files.items():
        _error(errors, sha256_file(artifacts / name) == expected, f"manifest_hash_mismatch:{name}")
    _error(errors, lock.get("manifest_sha256") == sha256_file(artifacts / "manifest-v0.3.json"), "lock_manifest_hash_mismatch")
    _error(errors, _mapping(lock.get("artifact_hashes")) == manifest_files, "lock_artifact_hash_set_mismatch")
    manifest_parents = {str(item.get("path")): str(item.get("sha256")) for item in manifest.get("parent_bindings", [])}
    state_parents = {str(item.get("path")): str(item.get("sha256")) for item in state.get("parent_bindings", [])}
    lock_parents = {str(item.get("path")): str(item.get("sha256")) for item in lock.get("parent_bindings", [])}
    _error(errors, manifest_parents == state_parents == lock_parents == PARENT_HASHES, "parent_binding_set_mismatch")

    base_dir = repo_root / BASE_RELATIVE
    base_manifest = _object(base_dir / "manifest-v0.2.json")
    base_hashes = {str(item["file"]): str(item["sha256"]) for item in base_manifest["files"]}
    modified_or_replaced = {
        "manifest-v0.2.json",
        "epistemic-array-evidence-seed-v0.2.xlsx",
        "epistemic-array-import-v0.2.jsonl",
        "evidence-seed-methodology-v0.2.md",
        "node-brittleness.jsonl",
        "node-external-coverage.jsonl",
    }
    unchanged = set(base_hashes) - modified_or_replaced
    for name in unchanged:
        _error(errors, (artifacts / name).is_file(), f"missing_frozen_derivative:{name}")
        if (artifacts / name).is_file():
            _error(errors, sha256_file(artifacts / name) == base_hashes[name], f"frozen_derivative_hash_mismatch:{name}")
    _error(errors, sha256_file(base_dir / "claim-graph-spine-data.json") == "db8e62055a0a7802c37b525be3bc82e97536789fa6b316c61fa9b631e4aa3479", "frozen_claim_graph_hash_mismatch")
    _error(errors, sha256_file(base_dir / "node-brittleness.jsonl") == "126b3bf8cf415eca46eb9a9b3c70a182fc520a432c6948f4b4dbb127c24d988c", "frozen_base_brittleness_hash_mismatch")

    base_brittle = {row["node_id"]: row for row in _jsonl(base_dir / "node-brittleness.jsonl")}
    rebuilt_brittle = {row["node_id"]: row for row in _jsonl(artifacts / "node-brittleness.jsonl")}
    changed_nodes = {node_id for node_id in base_brittle if base_brittle[node_id] != rebuilt_brittle.get(node_id)}
    _error(errors, len(base_brittle) == len(rebuilt_brittle) == 174, "brittleness_node_count_mismatch")
    _error(errors, set(base_brittle) == set(rebuilt_brittle), "brittleness_node_identity_mismatch")
    _error(errors, changed_nodes == {"PS-3", "REF-3"}, "unexpected_brittleness_delta")
    for node_id in ("PS-3", "REF-3"):
        row = rebuilt_brittle.get(node_id, {})
        _error(
            errors,
            row.get("brittleness_score") == 25
            and row.get("brittleness_band") == "Medium"
            and sum(int(row.get(component, -999)) for component in COMPONENTS) == 25
            and row.get("appraised_source_count") == 6
            and row.get("edge_warrant_count") == 8
            and row.get("bounded_method_warrant_count") == 5
            and row.get("boundary_relation_warrant_count") == 3
            and row.get("warrant_status") == "NO_NODE_WARRANT"
            and row.get("fault_status") == "OPEN_BLOCKING",
            f"invalid_rebuilt_brittleness:{node_id}",
        )

    base_coverage = {row["node_id"]: row for row in _jsonl(base_dir / "node-external-coverage.jsonl")}
    rebuilt_coverage = {row["node_id"]: row for row in _jsonl(artifacts / "node-external-coverage.jsonl")}
    changed_coverage = {node_id for node_id in base_coverage if base_coverage[node_id] != rebuilt_coverage.get(node_id)}
    _error(errors, changed_coverage == {"PS-3", "REF-3"}, "unexpected_external_coverage_delta")
    for node_id in ("PS-3", "REF-3"):
        row = rebuilt_coverage.get(node_id, {})
        _error(errors, row.get("appraised_sources") == 6 and row.get("warranted_edges") == 8 and row.get("node_warrant_granted") is False, f"invalid_external_coverage:{node_id}")

    candidates = _jsonl(artifacts / "methods-source-candidates.jsonl")
    appraisals = _jsonl(artifacts / "source-appraisals.jsonl")
    typed_edges = _jsonl(artifacts / "appraised-typed-edges.jsonl")
    warrants = _jsonl(artifacts / "appraised-edge-warrants.jsonl")
    claims = _jsonl(artifacts / "claim-warrant-status.jsonl")
    nodes = _jsonl(artifacts / "node-warrant-status.jsonl")
    overlays = _jsonl(artifacts / "overlay-changes.jsonl")
    anchors = _jsonl(artifacts / "appraised-internal-anchors.jsonl")
    _error(errors, len(candidates) == 8 and len(appraisals) == 6, "source_appraisal_count_mismatch")
    _error(errors, len(typed_edges) == len(warrants) == 8, "typed_or_warranted_edge_count_mismatch")
    _error(errors, Counter(row.get("warrant_class") for row in warrants) == Counter({"BOUNDED_METHOD_WARRANT": 5, "BOUNDARY_RELATION_WARRANT": 3}), "edge_warrant_class_count_mismatch")
    _error(errors, sum(row.get("positive_support_counting") is True for row in warrants) == 5, "positive_support_count_mismatch")
    _error(errors, all(row.get("authority_boundary", {}).get("claim_warrant_granted") is False and row.get("authority_boundary", {}).get("node_warrant_changed") is False for row in warrants), "edge_authority_boundary_violation")
    _error(errors, len(claims) == 5 and all(row.get("claim_warrant_granted") is False for row in claims), "claim_warrant_withholding_mismatch")
    _error(errors, len(nodes) == 2 and {row.get("node_id") for row in nodes} == {"PS-3", "REF-3"} and all(row.get("node_warrant_granted") is False and row.get("fault_status") == "OPEN_BLOCKING" for row in nodes), "node_warrant_withholding_mismatch")
    _error(errors, len(overlays) == 2 and {row.get("recalculated_score") for row in overlays} == {25}, "overlay_count_or_score_mismatch")
    anchor = anchors[0] if len(anchors) == 1 else {}
    _error(errors, anchor.get("node_id") == "REF-3" and anchor.get("status") == "ACCEPTED_EXACT_INTERNAL_GROUNDING" and _mapping(anchor.get("anchor")).get("line_start") == 73 and _mapping(anchor.get("anchor")).get("line_end") == 88, "internal_anchor_mismatch")

    imports = _jsonl(artifacts / "epistemic-array-import-v0.3.jsonl")
    import_counts = Counter(row.get("record_type") for row in imports)
    expected_import_counts = Counter({
        "claim_node": 174,
        "internal_source": 48,
        "internal_passage": 3031,
        "node_internal_mapping": 1382,
        "internal_reference": 825,
        "inherited_reference_verification": 601,
        "external_source": 1445,
        "node_external_edge": 1810,
        "node_brittleness": 174,
        "methods_source_candidate": 8,
        "source_appraisal": 6,
        "typed_external_edge": 8,
        "external_edge_warrant": 8,
        "claim_warrant_status": 5,
        "node_warrant_status": 2,
        "brittleness_overlay": 2,
        "internal_anchor_adjudication": 1,
        "protocol": 1,
    })
    _error(errors, import_counts == expected_import_counts, "import_record_count_mismatch")
    protocols = [row for row in imports if row.get("record_type") == "protocol"]
    _error(errors, len(protocols) == 1 and protocols[0].get("record_id") == "EA-SEED-V0.3-PROTOCOL" and protocols[0].get("payload", {}).get("fault_status") == "OPEN_BLOCKING", "import_protocol_mismatch")

    _error(
        errors,
        manifest.get("status") == state.get("status") == STATUS
        and manifest.get("fault_status") == state.get("fault_status") == lock.get("fault_status") == "OPEN_BLOCKING"
        and manifest.get("next_gate") == state.get("next_gate") == lock.get("next_gate") == "SELECT_NEXT_CRITICAL_BAND_BRITTLE_NODE_SLICE"
        and state.get("full_claim_warrants") == state.get("node_warrants") == 0
        and all(value is False for value in _mapping(state.get("authority_boundary")).values()),
        "seed_state_authority_boundary_mismatch",
    )

    workbook = artifacts / "epistemic-array-evidence-seed-v0.3.xlsx"
    try:
        sheets = _sheet_names(workbook)
    except Exception:
        sheets = set()
        errors.append("workbook_integrity_failure")
    _error(errors, sheets == EXPECTED_SHEETS, "workbook_sheet_set_mismatch")
    release = repo_root / RELEASE_RELATIVE
    _error(errors, release.is_file(), "missing_release_archive")
    if release.is_file():
        try:
            with zipfile.ZipFile(release) as archive:
                _error(errors, archive.testzip() is None, "release_archive_corrupt")
                names = set(archive.namelist())
            prefix = "epistemic-array-evidence-seed-v0.3/"
            for name in ("README.md", "artifacts/manifest-v0.3.json", "artifacts/seed.lock.json", "artifacts/epistemic-array-evidence-seed-v0.3.xlsx"):
                _error(errors, prefix + name in names, f"release_missing:{name}")
        except zipfile.BadZipFile:
            errors.append("release_archive_invalid")

    counts = _mapping(manifest.get("counts"))
    _error(errors, counts.get("brittleness_bands") == {"Critical": 77, "High": 44, "Low": 6, "Medium": 47}, "manifest_band_counts_mismatch")
    return {
        "valid": not errors,
        "status": STATUS if not errors else "INVALID_EPISTEMIC_ARRAY_SEED_V0_3",
        "errors": sorted(set(errors)),
        "nodes": len(rebuilt_brittle),
        "changed_nodes": sorted(changed_nodes),
        "full_text_appraised_sources": len(appraisals),
        "edge_warrants": len(warrants),
        "bounded_method_warrants": sum(row.get("warrant_class") == "BOUNDED_METHOD_WARRANT" for row in warrants),
        "non_positive_boundary_warrants": sum(row.get("warrant_class") == "BOUNDARY_RELATION_WARRANT" for row in warrants),
        "full_claim_warrants": 0,
        "node_warrants": 0,
        "workbook_sheets": len(sheets),
        "fault_status": "OPEN_BLOCKING",
        "next_gate": "SELECT_NEXT_CRITICAL_BAND_BRITTLE_NODE_SLICE",
    }

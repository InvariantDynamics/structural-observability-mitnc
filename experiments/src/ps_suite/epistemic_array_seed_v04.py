"""Fail-closed validation for Epistemic Array evidence seed v0.4."""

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
    "epistemic-array-evidence-seed-v0.4"
)
BASE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.3/artifacts"
)
OVERLAY_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-node-warrant-brittleness-integration-ref-5-ref-8-v0.1"
)
APPRAISAL_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-external-appraisal-ref-5-ref-8-v0.1"
)
INTERNAL_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-internal-adjudication-ref-5-ref-8-v0.1"
)
TYPED_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-integration-ref-5-ref-8-v0.1"
)
WARRANT_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-warrant-integration-ref-5-ref-8-v0.1"
)
RELEASE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/releases/"
    "epistemic-array-evidence-seed-v0.4.zip"
)
STATUS = "REBUILT_FROM_V0_3_AND_APPROVED_REF58_OVERLAY"
NEXT_GATE = "FREEZE_AND_INTAKE_COMPUTATIONAL_HOLOGRAPHY_NOTE"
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
    f"{BASE_RELATIVE}/manifest-v0.3.json": "3c062561cd575ea15019bcdaf9fe5dab697ac66c49bb8d6a9467085cc16a9e1b",
    f"{BASE_RELATIVE}/seed.lock.json": "d2ea8c925f7c2fd8dbfb249fca6ffeb8ebc1556b819afc19190d530dbe2be827",
    f"{OVERLAY_RELATIVE}/manifest.json": "1c0a75ec91c20c68438f8e86d2f8562a0daffd86babe757da084a0c5d9dfa94d",
    f"{OVERLAY_RELATIVE}/integration.lock.json": "2806b12879aff91182889da1b97658a50b0479c09b564bedb2d089975bb1fa59",
    f"{APPRAISAL_RELATIVE}/manifest.json": "e8e10055be999147295e5909c807cbd4c676784807eb45349f5af8e90edfd297",
    f"{INTERNAL_RELATIVE}/manifest.json": "3fdb61cc66fa2b3322cdbd79d98289405c1b15292f8c7b8325e41bb7c11fc239",
    f"{TYPED_RELATIVE}/manifest.json": "7e4371cf3a03ed9c0bc860b417a01b88072702c7b6cfffc424c5f12f8ac133ca",
    f"{WARRANT_RELATIVE}/manifest.json": "29d38aa04c14d97c6b3146e10c2d7f684678077d48a341f4459a5a93826d7b23",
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
}
REQUIRED_CUSTOM_FILES = {
    "critical-band-rerank-v0.4.jsonl",
    "critical-band-routing-v0.4.jsonl",
    "epistemic-array-evidence-seed-v0.4.xlsx",
    "epistemic-array-import-v0.4.jsonl",
    "evidence-seed-methodology-v0.4.md",
    "manifest-v0.4.json",
    "node-brittleness.jsonl",
    "node-external-coverage.jsonl",
    "ref58-brittleness-overlay.jsonl",
    "ref58-claim-warrant-status.jsonl",
    "ref58-discovered-source-registry.jsonl",
    "ref58-edge-warrants.jsonl",
    "ref58-fault-findings.jsonl",
    "ref58-node-warrant-status.jsonl",
    "ref58-selected-internal-anchors.jsonl",
    "ref58-source-appraisals.jsonl",
    "ref58-source-excerpts.jsonl",
    "ref58-typed-source-edges.jsonl",
    "seed-state-v0.4.json",
    "seed.lock.json",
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


def validate_epistemic_array_seed_v04(package_dir: Path, repo_root: Path) -> dict[str, Any]:
    """Validate lineage, exact two-node delta, review routing, authority boundaries, and workbook."""

    errors: list[str] = []
    artifacts = package_dir / "artifacts"
    for name in sorted(REQUIRED_CUSTOM_FILES):
        _error(errors, (artifacts / name).is_file(), f"missing_artifact:{name}")
    _error(errors, (package_dir / "README.md").is_file(), "missing_package_readme")
    if errors:
        return {"valid": False, "status": "INVALID_EPISTEMIC_ARRAY_SEED_V0_4", "errors": errors}

    for relative, expected in PARENT_HASHES.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_hash_mismatch:{relative}")

    manifest = _object(artifacts / "manifest-v0.4.json")
    lock = _object(artifacts / "seed.lock.json")
    state = _object(artifacts / "seed-state-v0.4.json")
    manifest_files = {str(item["file"]): str(item["sha256"]) for item in manifest.get("files", [])}
    actual_manifest_files = {
        path.name
        for path in artifacts.iterdir()
        if path.is_file() and path.name not in {"manifest-v0.4.json", "seed.lock.json"}
    }
    _error(errors, set(manifest_files) == actual_manifest_files, "manifest_file_set_mismatch")
    for name, expected in manifest_files.items():
        artifact_path = artifacts / name
        if not artifact_path.is_file():
            errors.append(f"missing_artifact:{name}")
            continue
        _error(errors, sha256_file(artifact_path) == expected, f"manifest_hash_mismatch:{name}")
    _error(errors, lock.get("manifest_sha256") == sha256_file(artifacts / "manifest-v0.4.json"), "lock_manifest_hash_mismatch")
    _error(errors, _mapping(lock.get("artifact_hashes")) == manifest_files, "lock_artifact_hash_set_mismatch")
    manifest_parents = {str(item.get("path")): str(item.get("sha256")) for item in manifest.get("parent_bindings", [])}
    state_parents = {str(item.get("path")): str(item.get("sha256")) for item in state.get("parent_bindings", [])}
    lock_parents = {str(item.get("path")): str(item.get("sha256")) for item in lock.get("parent_bindings", [])}
    _error(errors, manifest_parents == state_parents == lock_parents == PARENT_HASHES, "parent_binding_set_mismatch")

    base_dir = repo_root / BASE_RELATIVE
    base_manifest = _object(base_dir / "manifest-v0.3.json")
    base_hashes = {str(item["file"]): str(item["sha256"]) for item in base_manifest["files"]}
    replaced = {
        "epistemic-array-evidence-seed-v0.3.xlsx",
        "epistemic-array-import-v0.3.jsonl",
        "evidence-seed-methodology-v0.3.md",
        "node-brittleness.jsonl",
        "node-external-coverage.jsonl",
        "seed-state-v0.3.json",
    }
    for name in set(base_hashes) - replaced:
        _error(errors, (artifacts / name).is_file(), f"missing_frozen_derivative:{name}")
        if (artifacts / name).is_file():
            _error(errors, sha256_file(artifacts / name) == base_hashes[name], f"frozen_derivative_hash_mismatch:{name}")
    for base_name, expected_hash, err_code in (
        ("claim-graph-spine-data.json", "db8e62055a0a7802c37b525be3bc82e97536789fa6b316c61fa9b631e4aa3479", "frozen_claim_graph_hash_mismatch"),
        ("node-brittleness.jsonl", "942fd9cff939430bddb5dd4b5497f569d014764d766829051a3ff8b378d9899e", "frozen_base_brittleness_hash_mismatch"),
    ):
        base_file = base_dir / base_name
        if not base_file.is_file():
            errors.append(f"missing_base_artifact:{base_name}")
        else:
            _error(errors, sha256_file(base_file) == expected_hash, err_code)

    base_brittle = {row["node_id"]: row for row in _jsonl(base_dir / "node-brittleness.jsonl")}
    rebuilt_brittle = {row["node_id"]: row for row in _jsonl(artifacts / "node-brittleness.jsonl")}
    changed_nodes = {node_id for node_id in base_brittle if base_brittle[node_id] != rebuilt_brittle.get(node_id)}
    _error(errors, len(base_brittle) == len(rebuilt_brittle) == 174, "brittleness_node_count_mismatch")
    _error(errors, set(base_brittle) == set(rebuilt_brittle), "brittleness_node_identity_mismatch")
    _error(errors, changed_nodes == {"REF-5", "REF-8"}, "unexpected_brittleness_delta")
    expected_scores = {"REF-5": (27, "Medium", 4, 3, 2, 1), "REF-8": (25, "Medium", 5, 4, 3, 1)}
    for node_id, expected in expected_scores.items():
        row = rebuilt_brittle.get(node_id, {})
        score, band, edges, positive, methods, boundary = expected
        _error(
            errors,
            row.get("brittleness_score") == score
            and row.get("brittleness_band") == band
            and sum(int(row.get(component, -999)) for component in COMPONENTS) == score
            and row.get("edge_warrant_count") == edges
            and row.get("positive_edge_warrant_count") == positive
            and row.get("bounded_method_warrant_count") == methods
            and row.get("boundary_relation_warrant_count") == boundary
            and row.get("warrant_status") == "NO_NODE_WARRANT",
            f"invalid_rebuilt_brittleness:{node_id}",
        )
    _error(errors, rebuilt_brittle["PS-3"] == base_brittle["PS-3"] and rebuilt_brittle["REF-3"] == base_brittle["REF-3"], "v03_overlay_records_changed")

    base_coverage = {row["node_id"]: row for row in _jsonl(base_dir / "node-external-coverage.jsonl")}
    rebuilt_coverage = {row["node_id"]: row for row in _jsonl(artifacts / "node-external-coverage.jsonl")}
    changed_coverage = {node_id for node_id in base_coverage if base_coverage[node_id] != rebuilt_coverage.get(node_id)}
    _error(errors, changed_coverage == {"REF-5", "REF-8"}, "unexpected_external_coverage_delta")

    sources = _jsonl(artifacts / "ref58-discovered-source-registry.jsonl")
    appraisals = _jsonl(artifacts / "ref58-source-appraisals.jsonl")
    typed_edges = _jsonl(artifacts / "ref58-typed-source-edges.jsonl")
    warrants = _jsonl(artifacts / "ref58-edge-warrants.jsonl")
    claims = _jsonl(artifacts / "ref58-claim-warrant-status.jsonl")
    nodes = _jsonl(artifacts / "ref58-node-warrant-status.jsonl")
    overlays = _jsonl(artifacts / "ref58-brittleness-overlay.jsonl")
    anchors = _jsonl(artifacts / "ref58-selected-internal-anchors.jsonl")
    faults = _jsonl(artifacts / "ref58-fault-findings.jsonl")
    _error(errors, len(sources) == len(appraisals) == 8, "ref58_source_appraisal_count_mismatch")
    _error(errors, len(typed_edges) == len(warrants) == 9, "ref58_typed_or_warranted_edge_count_mismatch")
    _error(errors, Counter(row.get("warrant_class") for row in warrants) == Counter({"BOUNDED_METHOD_WARRANT": 5, "BOUNDARY_RELATION_WARRANT": 2, "BOUNDED_CONCEPTUAL_WARRANT": 1, "BOUNDED_ARCHITECTURE_WARRANT": 1}), "ref58_edge_warrant_class_count_mismatch")
    _error(errors, sum(row.get("positive_support_counting") is True for row in warrants) == 7, "ref58_positive_support_count_mismatch")
    _error(errors, sum(row.get("positive_support_counting") is False for row in warrants) == 2, "ref58_boundary_support_count_mismatch")
    _error(errors, all(row.get("authority_boundary", {}).get("full_claim_warrant_granted") is False and row.get("authority_boundary", {}).get("node_warrant_changed") is False for row in warrants), "ref58_edge_authority_boundary_violation")
    _error(errors, len(claims) == 9 and all(row.get("claim_warrant_granted") is False for row in claims), "ref58_claim_warrant_withholding_mismatch")
    _error(errors, len(nodes) == 2 and {row.get("node_id") for row in nodes} == {"REF-5", "REF-8"} and all(row.get("node_warrant_granted") is False and row.get("standalone_claim_warrant_count") == 0 for row in nodes), "ref58_node_warrant_withholding_mismatch")
    _error(errors, len(overlays) == 2 and {row.get("node_id") for row in overlays} == {"REF-5", "REF-8"} and all(row.get("node_warrant_granted") is False for row in overlays), "ref58_overlay_mismatch")
    _error(errors, next(row for row in overlays if row.get("node_id") == "REF-8").get("pra_expansion_resolved") is False, "pra_expansion_boundary_mismatch")
    _error(errors, len(anchors) == 15 and Counter(row.get("node_id") for row in anchors) == Counter({"REF-8": 8, "REF-5": 7}), "ref58_internal_anchor_count_mismatch")
    _error(errors, {row.get("fault_id"): row.get("status") for row in faults} == {"F04": "In Review", "F18": "Backlog", "F33": "Backlog"} and all(row.get("closed") is False for row in faults), "ref58_fault_status_mismatch")

    rerank = _jsonl(artifacts / "critical-band-rerank-v0.4.jsonl")
    routes = _jsonl(artifacts / "critical-band-routing-v0.4.jsonl")
    critical = [row for row in rerank if row.get("brittleness_band") == "Critical"]
    dispositions = Counter(row.get("routing_disposition") for row in critical)
    _error(errors, len(rerank) == 174 and len(critical) == 75, "critical_rerank_count_mismatch")
    _error(errors, dispositions == Counter({"ELIGIBLE_FOR_NEXT_CRITICAL_BAND_REVIEW": 66, "PRIOR_APPRAISAL_AND_FORMAL_REPAIR_COMPLETE_SCORE_NOT_RECALCULATED": 6, "ROUTE_TO_GRAPH_REPAIR_REGISTRY_BEFORE_LITERATURE_REVIEW": 3}), "critical_routing_count_mismatch")
    prior_nodes = {row.get("node_id") for row in critical if row.get("routing_disposition") == "PRIOR_APPRAISAL_AND_FORMAL_REPAIR_COMPLETE_SCORE_NOT_RECALCULATED"}
    _error(errors, prior_nodes == {"FOG-2", "FOG-3", "PRJ-1", "PSH-1", "OBS-2", "QFG-2"}, "prior_review_routing_mismatch")
    _error(errors, len(routes) == 3 and routes[0].get("status") == "READY_PENDING_TEXT_FREEZE" and all(route.get("score_effect") == "NONE_IN_V0.4" for route in routes), "new_note_routing_boundary_mismatch")
    _error(errors, routes[1].get("target") == "TRN-1 + FND-1" and routes[1].get("status") == "PENDING_INTERNAL_ADJUDICATION", "provisional_pair_boundary_mismatch")

    imports = _jsonl(artifacts / "epistemic-array-import-v0.4.jsonl")
    import_counts = Counter(row.get("record_type") for row in imports)
    required_import_counts = {
        "claim_node": 174,
        "node_brittleness": 174,
        "critical_band_rerank": 174,
        "ref58_external_source": 8,
        "ref58_source_appraisal": 8,
        "ref58_typed_external_edge": 9,
        "ref58_external_edge_warrant": 9,
        "ref58_claim_warrant_status": 9,
        "ref58_node_warrant_status": 2,
        "ref58_brittleness_overlay": 2,
        "ref58_internal_anchor": 15,
        "ref58_fault_readback": 3,
        "critical_band_route": 3,
        "protocol": 1,
    }
    for record_type, expected in required_import_counts.items():
        _error(errors, import_counts.get(record_type) == expected, f"import_record_count_mismatch:{record_type}")
    protocols = [row for row in imports if row.get("record_type") == "protocol"]
    _error(errors, len(protocols) == 1 and protocols[0].get("record_id") == "EA-SEED-V0.4-PROTOCOL" and protocols[0].get("payload", {}).get("next_gate") == NEXT_GATE, "import_protocol_mismatch")

    _error(
        errors,
        manifest.get("status") == state.get("status") == STATUS
        and manifest.get("next_gate") == state.get("next_gate") == lock.get("next_gate") == NEXT_GATE
        and state.get("ref58_standalone_claim_warrants") == state.get("ref58_node_warrants") == 0
        and all(value is False for value in _mapping(state.get("authority_boundary")).values())
        and lock.get("base_seed_modified") is False
        and lock.get("claim_graph_modified") is False
        and lock.get("faults_closed") == 0
        and lock.get("new_note_score_effect") is False,
        "seed_state_authority_boundary_mismatch",
    )

    workbook = artifacts / "epistemic-array-evidence-seed-v0.4.xlsx"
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
            prefix = "epistemic-array-evidence-seed-v0.4/"
            for name in ("README.md", "artifacts/manifest-v0.4.json", "artifacts/seed.lock.json", "artifacts/epistemic-array-evidence-seed-v0.4.xlsx"):
                _error(errors, prefix + name in names, f"release_missing:{name}")
        except zipfile.BadZipFile:
            errors.append("release_archive_invalid")

    counts = _mapping(manifest.get("counts"))
    _error(errors, counts.get("brittleness_bands") == {"Critical": 75, "High": 44, "Low": 6, "Medium": 49}, "manifest_band_counts_mismatch")
    _error(errors, counts.get("critical_nodes_eligible_for_new_review") == 66, "manifest_eligible_critical_count_mismatch")
    return {
        "valid": not errors,
        "status": STATUS if not errors else "INVALID_EPISTEMIC_ARRAY_SEED_V0_4",
        "errors": sorted(set(errors)),
        "nodes": len(rebuilt_brittle),
        "changed_nodes": sorted(changed_nodes),
        "ref58_full_text_appraisals": len(appraisals),
        "ref58_edge_warrants": len(warrants),
        "ref58_positive_edge_warrants": sum(row.get("positive_support_counting") is True for row in warrants),
        "ref58_non_positive_boundary_warrants": sum(row.get("positive_support_counting") is False for row in warrants),
        "ref58_standalone_claim_warrants": 0,
        "ref58_node_warrants": 0,
        "critical_nodes": len(critical),
        "critical_nodes_eligible_for_new_review": dispositions.get("ELIGIBLE_FOR_NEXT_CRITICAL_BAND_REVIEW", 0),
        "workbook_sheets": len(sheets),
        "fault_status": {"F04": "In Review", "F18": "Backlog", "F33": "Backlog"},
        "next_gate": NEXT_GATE,
    }

"""Fail-closed validation for Epistemic Array evidence seed v0.6."""

from __future__ import annotations

from collections import Counter
import hashlib
import json
from pathlib import Path
from typing import Any, Mapping
import xml.etree.ElementTree as ET
import zipfile

from ps_suite.critical_band_mof123_node_warrant_brittleness_integration import (
    validate_mof123_node_warrant_brittleness_integration,
)
from ps_suite.epistemic_array_seed_v05 import validate_epistemic_array_seed_v05


MONOGRAPH = Path("projects/structural-observability-theory/research-monograph")
PACKAGE_RELATIVE = MONOGRAPH / "epistemic-array-evidence-seed-v0.6"
BASE_PACKAGE_RELATIVE = MONOGRAPH / "epistemic-array-evidence-seed-v0.5"
BASE_RELATIVE = BASE_PACKAGE_RELATIVE / "artifacts"
OVERLAY_RELATIVE = MONOGRAPH / "critical-band-node-warrant-brittleness-integration-mof-1-mof-2-mof-3-v0.1"
INTERNAL_RELATIVE = MONOGRAPH / "critical-band-internal-adjudication-mof-1-mof-2-mof-3-v0.1"
EXTERNAL_RELATIVE = MONOGRAPH / "critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1"
TYPED_RELATIVE = MONOGRAPH / "critical-band-typed-source-edge-integration-mof-1-mof-2-mof-3-v0.1"
WARRANT_RELATIVE = MONOGRAPH / "critical-band-typed-source-edge-warrant-integration-mof-1-mof-2-mof-3-v0.1"
RELEASE_RELATIVE = MONOGRAPH / "releases/epistemic-array-evidence-seed-v0.6.zip"
STATUS = "REBUILT_FROM_FROZEN_V0_5_AND_ACCEPTED_MOF123_CLAIM_NODE_BRITTLENESS_OVERLAY"
NEXT_GATE = "SELECT_NEXT_CRITICAL_BAND_SLICE_AFTER_V0_6"
MOF_NODE_IDS = {"MOF-1", "MOF-2", "MOF-3"}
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
EXPECTED_SCORES = {
    "MOF-1": (90, "Critical", 50, "High", -40),
    "MOF-2": (75, "Critical", 25, "Medium", -50),
    "MOF-3": (97, "Critical", 25, "Medium", -72),
}
EXPECTED_BANDS = {"Critical": 72, "High": 45, "Medium": 51, "Low": 7}
EXPECTED_SHEETS = {
    "Dashboard", "Node Brittleness", "Internal Sources", "Claim Passages", "Inherited Refs",
    "External Sources", "Reading List", "Review Queue", "Protocol", "Lists", "Overlay Changes",
    "Appraised Sources", "Edge Warrants", "Claim Status", "Node Status", "Internal Anchors",
    "Release State", "REF58 Overlay", "REF58 Sources", "REF58 Warrants", "REF58 Claim Status",
    "REF58 Node Status", "REF58 Anchors", "Critical Rerank", "Routing State", "COMPOBS Overview",
    "COMPOBS Internal", "COMPOBS Sources", "COMPOBS Relations", "COMPOBS Claims",
    "COMPOBS Boundaries", "MOF Overview", "MOF Internal", "MOF Sources", "MOF Reading",
    "MOF Relations", "MOF Claims", "MOF Node Status", "MOF Brittleness", "MOF Boundaries",
}

REQUIRED_FILES = {
    "claim-graph-spine-data.json",
    "claim-warrant-status.jsonl",
    "critical-band-rerank-v0.6.jsonl",
    "critical-band-routing-v0.6.jsonl",
    "epistemic-array-evidence-seed-v0.6.xlsx",
    "epistemic-array-evidence-seed-v0.6.xlsx.inspect.ndjson",
    "epistemic-array-import-v0.6.jsonl",
    "evidence-seed-methodology-v0.6.md",
    "manifest-v0.6.json",
    "node-brittleness.jsonl",
    "node-warrant-status.jsonl",
    "seed-state-v0.6.json",
    "seed.lock.json",
    "mof123-array-overlay-state.json",
    "mof123-claim-warrant-status.jsonl",
    "mof123-deferred-no-edge-readback.jsonl",
    "mof123-discovered-source-registry.jsonl",
    "mof123-edge-warrants.jsonl",
    "mof123-fault-routing-readback.jsonl",
    "mof123-full-text-source-appraisals.jsonl",
    "mof123-integration.lock.json",
    "mof123-integration-manifest.json",
    "mof123-node-brittleness-overlay.jsonl",
    "mof123-node-warrant-status.jsonl",
    "mof123-non-positive-boundary-status.jsonl",
    "mof123-reading-list.jsonl",
    "mof123-resolution-events.jsonl",
    "mof123-role-coverage.jsonl",
    "mof123-selected-internal-anchors.jsonl",
    "mof123-source-excerpts.jsonl",
    "mof123-typed-source-edges.jsonl",
}

PARENT_HASHES = {
    f"{BASE_RELATIVE}/manifest-v0.5.json": "d064b2b8337d4416d7d3d28f423853b5f138c48c0192060a3bd9b12e75e9c84c",
    f"{BASE_RELATIVE}/seed.lock.json": "fe7a8affb53e8509cf5e381960c06cca87e5f7e054dcea0b766ecc67b57fcfad",
    f"{BASE_RELATIVE}/claim-graph-spine-data.json": "cb004f64bb50b737154d5240dd8baee24dbe01feecc4c71be83870d413511dfc",
    f"{BASE_RELATIVE}/node-brittleness.jsonl": "36ff848ede25389d5be5d548e6886c8a983c5feec4b8343d9de093a1e2f4d7fb",
    f"{BASE_RELATIVE}/claim-warrant-status.jsonl": "588435501be05d432f6624ef48061652cb84d1c20772202f9d37f6bea17b1d45",
    f"{BASE_RELATIVE}/node-warrant-status.jsonl": "06471bc14d016ccd94bfab4c6ffe9cad2dac2ff1a24f8cb694037caad61071a1",
    f"{OVERLAY_RELATIVE}/manifest.json": "6c876f3969ca522762153719cd6ac6791ccbd5ea9957e0a51446cd10a652bee2",
    f"{OVERLAY_RELATIVE}/integration.lock.json": "fb88cf09064171d1baf50c229ee875b275364590f8efe42cb7c0207d0abc5398",
    f"{INTERNAL_RELATIVE}/manifest.json": "dc160c8c344bb666376dc819908aff9a0a74e16ddefaed1eca3841c82cea23cc",
    f"{INTERNAL_RELATIVE}/adjudication.lock.json": "decae2dfcb7eff6a59b87ebce2fcbb3d303efdec6b4c09e883f6e055fa750ee2",
    f"{EXTERNAL_RELATIVE}/manifest.json": "1a23de24f0a483ed4b1d9c2babde8d5ff97e749ea6c6e847adf4c8ba2330fd6d",
    f"{EXTERNAL_RELATIVE}/appraisal.lock.json": "2c57cda093483cc2ffdee4380fa1b89353336135228d9456b8138b8e96b13629",
    f"{TYPED_RELATIVE}/manifest.json": "5afcec8db781f9d98532f9a7976d5fb5e3b9a1400399d3db96006efb15baffde",
    f"{TYPED_RELATIVE}/integration.lock.json": "a49426a44897b8711ad63b3b67e490aac78b248240d1a599384f9ddadcad18d8",
    f"{WARRANT_RELATIVE}/manifest.json": "dba202da1bf7105916a742f19b525dba86257b8a8f52f4c5a3d2c800be6c73cb",
    f"{WARRANT_RELATIVE}/integration.lock.json": "031883b3d38eb6cb910b8c278e7ddd656031fcc9c27cee57fa5dd6cbf7214f4a",
}

OVERLAY_COPIES = {
    "mof123-array-overlay-state.json": "array-overlay-state.json",
    "mof123-claim-warrant-status.jsonl": "claim-warrant-status.jsonl",
    "mof123-fault-routing-readback.jsonl": "fault-routing-readback.jsonl",
    "mof123-integration-contract.json": "integration-contract.json",
    "mof123-integration.lock.json": "integration.lock.json",
    "mof123-integration-manifest.json": "manifest.json",
    "mof123-node-brittleness-overlay.jsonl": "node-brittleness-overlay.jsonl",
    "mof123-node-warrant-status.jsonl": "node-warrant-status.jsonl",
    "mof123-non-positive-boundary-status.jsonl": "non-positive-boundary-status.jsonl",
    "mof123-resolution-events.jsonl": "resolution-events.jsonl",
}

SUPPORT_COPIES = {
    "mof123-selected-internal-anchors.jsonl": (INTERNAL_RELATIVE, "selected-internal-anchors.jsonl"),
    "mof123-discovered-source-registry.jsonl": (EXTERNAL_RELATIVE, "discovered-source-registry.jsonl"),
    "mof123-full-text-source-appraisals.jsonl": (EXTERNAL_RELATIVE, "full-text-source-appraisals.jsonl"),
    "mof123-role-coverage.jsonl": (EXTERNAL_RELATIVE, "role-coverage.jsonl"),
    "mof123-source-excerpts.jsonl": (EXTERNAL_RELATIVE, "source-excerpts.jsonl"),
    "mof123-reading-list.jsonl": (EXTERNAL_RELATIVE, "reading-list.jsonl"),
    "mof123-typed-source-edges.jsonl": (TYPED_RELATIVE, "typed-source-edges.jsonl"),
    "mof123-edge-warrants.jsonl": (WARRANT_RELATIVE, "edge-warrants.jsonl"),
    "mof123-deferred-no-edge-readback.jsonl": (WARRANT_RELATIVE, "deferred-no-edge-readback.jsonl"),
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


def validate_epistemic_array_seed_v06(package_dir: Path, repo_root: Path) -> dict[str, Any]:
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
        return {"valid": False, "status": "INVALID_EPISTEMIC_ARRAY_SEED_V0_6", "errors": errors}

    base_result = validate_epistemic_array_seed_v05(repo_root / BASE_PACKAGE_RELATIVE, repo_root)
    check(base_result.get("valid") is True, "base_v0_5_invalid")
    overlay_result = validate_mof123_node_warrant_brittleness_integration(repo_root / OVERLAY_RELATIVE, repo_root)
    check(overlay_result.get("valid") is True, "mof123_overlay_invalid")

    for relative, expected in PARENT_HASHES.items():
        path = repo_root / relative
        check(path.is_file(), f"missing_parent:{relative}")
        if path.is_file():
            check(sha256_file(path) == expected, f"parent_hash_mismatch:{relative}")

    manifest = _object(artifacts / "manifest-v0.6.json")
    lock = _object(artifacts / "seed.lock.json")
    state = _object(artifacts / "seed-state-v0.6.json")
    manifest_files = {str(item["file"]): str(item["sha256"]) for item in manifest.get("files", [])}
    actual_manifest_files = {
        path.name for path in artifacts.iterdir()
        if path.is_file() and path.name not in {"manifest-v0.6.json", "seed.lock.json"}
    }
    check(set(manifest_files) == actual_manifest_files, "manifest_file_set_mismatch")
    for name, expected in manifest_files.items():
        artifact_path = artifacts / name
        if not artifact_path.is_file():
            errors.append(f"missing_artifact:{name}")
            continue
        check(sha256_file(artifact_path) == expected, f"manifest_hash_mismatch:{name}")
    check(lock.get("manifest_sha256") == sha256_file(artifacts / "manifest-v0.6.json"), "lock_manifest_hash_mismatch")
    check(_mapping(lock.get("artifact_hashes")) == manifest_files, "lock_artifact_hash_set_mismatch")

    expected_parents = PARENT_HASHES
    manifest_parents = {str(item.get("path")): str(item.get("sha256")) for item in manifest.get("parent_bindings", [])}
    state_parents = {str(item.get("path")): str(item.get("sha256")) for item in state.get("parent_bindings", [])}
    lock_parents = {str(item.get("path")): str(item.get("sha256")) for item in lock.get("parent_bindings", [])}
    check(manifest_parents == state_parents == lock_parents == expected_parents, "parent_binding_set_mismatch")

    for copied, source in OVERLAY_COPIES.items():
        copied_path = artifacts / copied
        source_path = repo_root / OVERLAY_RELATIVE / source
        if not copied_path.is_file():
            errors.append(f"missing_artifact:{copied}")
        elif not source_path.is_file():
            errors.append(f"missing_overlay_source:{source}")
        else:
            check(sha256_file(copied_path) == sha256_file(source_path), f"overlay_copy_hash_mismatch:{copied}")
    for copied, (source_dir, source) in SUPPORT_COPIES.items():
        copied_path = artifacts / copied
        source_path = repo_root / source_dir / source
        if not copied_path.is_file():
            errors.append(f"missing_artifact:{copied}")
        elif not source_path.is_file():
            errors.append(f"missing_support_source:{source}")
        else:
            check(sha256_file(copied_path) == sha256_file(source_path), f"support_copy_hash_mismatch:{copied}")

    base = repo_root / BASE_RELATIVE
    base_manifest = _object(base / "manifest-v0.5.json")
    regenerated = {
        "node-brittleness.jsonl", "claim-warrant-status.jsonl", "node-warrant-status.jsonl",
        "critical-band-rerank-v0.5.jsonl", "critical-band-routing-v0.5.jsonl",
        "epistemic-array-import-v0.5.jsonl", "evidence-seed-methodology-v0.5.md",
        "epistemic-array-evidence-seed-v0.5.xlsx", "epistemic-array-evidence-seed-v0.5.xlsx.inspect.ndjson",
        "seed-state-v0.5.json",
    }
    for item in base_manifest.get("files", []):
        name = str(item["file"])
        if name not in regenerated:
            check(name in manifest_files and manifest_files[name] == item["sha256"], f"frozen_v0_5_artifact_changed_or_missing:{name}")
    check(sha256_file(artifacts / "claim-graph-spine-data.json") == sha256_file(base / "claim-graph-spine-data.json"), "v0_5_graph_changed")

    base_brittle_rows = _jsonl(base / "node-brittleness.jsonl")
    rebuilt_brittle_rows = _jsonl(artifacts / "node-brittleness.jsonl")
    base_brittle = {row["node_id"]: row for row in base_brittle_rows}
    rebuilt_brittle = {row["node_id"]: row for row in rebuilt_brittle_rows}
    check(len(base_brittle) == len(rebuilt_brittle) == 175 and set(base_brittle) == set(rebuilt_brittle), "brittleness_roster_mismatch")
    check(all(rebuilt_brittle[node_id] == row for node_id, row in base_brittle.items() if node_id not in MOF_NODE_IDS), "non_mof_brittleness_changed")
    overlays = {row["node_id"]: row for row in _jsonl(artifacts / "mof123-node-brittleness-overlay.jsonl")}
    for node_id, (base_score, base_band, score, score_band, delta) in EXPECTED_SCORES.items():
        row = rebuilt_brittle[node_id]
        overlay = overlays[node_id]
        check((row["base_brittleness_score"], row["base_brittleness_band"], row["brittleness_score"], row["brittleness_band"], row["brittleness_score_change"]) == (base_score, base_band, score, score_band, delta), f"mof_score_mismatch:{node_id}")
        check(sum(int(row[component]) for component in COMPONENTS) == score, f"mof_component_arithmetic_mismatch:{node_id}")
        check(all(row[component] == overlay["recalculated_components"][component] for component in COMPONENTS), f"mof_component_overlay_mismatch:{node_id}")
        check(row.get("node_warrant_granted") is False and "WITHHELD" in row.get("warrant_status", ""), f"mof_node_warrant_boundary_mismatch:{node_id}")
    bands = Counter(row["brittleness_band"] for row in rebuilt_brittle_rows)
    check(dict(bands) == EXPECTED_BANDS, "brittleness_band_counts_mismatch")

    base_claims = _jsonl(base / "claim-warrant-status.jsonl")
    overlay_claims = _jsonl(artifacts / "mof123-claim-warrant-status.jsonl")
    rebuilt_claims = _jsonl(artifacts / "claim-warrant-status.jsonl")
    check(rebuilt_claims == base_claims + overlay_claims, "claim_warrant_register_delta_mismatch")
    check(sum(row.get("claim_warrant_granted") is True for row in overlay_claims) == 9, "mof_claim_grant_count_mismatch")
    check(sum(row.get("claim_warrant_granted") is False for row in overlay_claims) == 2, "mof_claim_withhold_count_mismatch")
    base_nodes = _jsonl(base / "node-warrant-status.jsonl")
    overlay_nodes = _jsonl(artifacts / "mof123-node-warrant-status.jsonl")
    rebuilt_nodes = _jsonl(artifacts / "node-warrant-status.jsonl")
    check(rebuilt_nodes == base_nodes + overlay_nodes, "node_warrant_register_delta_mismatch")
    check(len(overlay_nodes) == 3 and all(row.get("node_warrant_granted") is False for row in overlay_nodes), "mof_node_withholding_mismatch")

    rerank = _jsonl(artifacts / "critical-band-rerank-v0.6.jsonl")
    routes = _jsonl(artifacts / "critical-band-routing-v0.6.jsonl")
    check(len(rerank) == 175 and {row["node_id"] for row in rerank} == set(rebuilt_brittle), "rerank_roster_mismatch")
    check(sum(row["brittleness_band"] == "Critical" for row in rerank) == 72, "critical_count_mismatch")
    check(sum(row["routing_disposition"] == "ELIGIBLE_FOR_NEXT_CRITICAL_BAND_REVIEW" for row in rerank) == 63, "eligible_critical_count_mismatch")
    for row in rerank:
        if row["node_id"] in MOF_NODE_IDS:
            check(row["routing_disposition"] == "OUTSIDE_CRITICAL_BAND" and row["review_state"] == "COMPLETED_BOUNDED_CLAIM_LEVEL_REVIEW_NODE_WITHHELD", f"mof_rerank_state_mismatch:{row['node_id']}")
    check(len(routes) == 3 and routes[1]["status"] == "PENDING_SEPARATE_SELECTION" and routes[1]["provisional_node_cluster"] == [] and routes[1]["score_effect"] == "NONE_SELECTION_NOT_EXECUTED", "next_slice_silently_selected")

    check(state.get("status") == manifest.get("status") == STATUS, "status_mismatch")
    check(state.get("next_gate") == manifest.get("next_gate") == lock.get("next_gate") == NEXT_GATE, "next_gate_mismatch")
    check(state.get("brittleness_bands") == EXPECTED_BANDS and state.get("critical_nodes") == 72 and state.get("critical_nodes_eligible_for_new_review") == 63, "state_routing_counts_mismatch")
    mof_counts = _mapping(state.get("mof123"))
    check(mof_counts.get("bounded_claim_warrants") == 9 and mof_counts.get("withheld_claim_warrants") == 2 and mof_counts.get("node_warrants") == 0 and mof_counts.get("node_warrant_withholdings") == 3, "state_mof_warrant_counts_mismatch")
    authority = _mapping(state.get("authority_boundary"))
    expected_true = {"v0_6_derivative_registers_created", "nine_bounded_claim_warrants_integrated", "two_non_positive_boundaries_preserved", "three_mof_node_warrants_withheld", "three_brittleness_scores_recalculated"}
    check(all(bool(value) is (key in expected_true) for key, value in authority.items()), "authority_boundary_mismatch")
    check(manifest.get("authority") == authority, "manifest_authority_mismatch")

    workbook = artifacts / "epistemic-array-evidence-seed-v0.6.xlsx"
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
    check(manifest_counts.get("nodes") == 175 and manifest_counts.get("critical_nodes") == 72 and manifest_counts.get("critical_nodes_eligible_for_new_review") == 63 and manifest_counts.get("workbook_sheets") == 40, "manifest_counts_mismatch")
    check(lock.get("v0_5_graph_sha256") == lock.get("v0_6_graph_sha256") == sha256_file(base / "claim-graph-spine-data.json"), "lock_graph_identity_mismatch")
    check(lock.get("mof123_bounded_claim_warrant_count") == 9 and lock.get("mof123_node_warrant_count") == 0 and lock.get("fault_status_change_count") == 0, "lock_authority_counts_mismatch")

    return {
        "valid": not errors,
        "status": "PASS" if not errors else "INVALID_EPISTEMIC_ARRAY_SEED_V0_6",
        "errors": errors,
        "nodes": len(rebuilt_brittle),
        "brittleness_bands": dict(bands),
        "critical_nodes": sum(row["brittleness_band"] == "Critical" for row in rerank),
        "eligible_critical_nodes": sum(row["routing_disposition"] == "ELIGIBLE_FOR_NEXT_CRITICAL_BAND_REVIEW" for row in rerank),
        "mof123_bounded_claim_warrants": sum(row.get("claim_warrant_granted") is True for row in overlay_claims),
        "mof123_withheld_claims": sum(row.get("claim_warrant_granted") is False for row in overlay_claims),
        "mof123_node_warrants": sum(row.get("node_warrant_granted") is True for row in overlay_nodes),
        "mof123_scores": {node_id: rebuilt_brittle[node_id]["brittleness_score"] for node_id in sorted(MOF_NODE_IDS)},
        "workbook_sheets": len(sheets),
        "graph_unchanged": sha256_file(artifacts / "claim-graph-spine-data.json") == sha256_file(base / "claim-graph-spine-data.json"),
        "fault_status_change_count": 0,
        "next_gate": NEXT_GATE,
    }

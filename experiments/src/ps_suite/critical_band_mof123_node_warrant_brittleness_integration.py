"""Validate the accepted MOF claim, node-status, and brittleness overlay."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator

from ps_suite.critical_band_mof123_node_warrant_brittleness_review_decision import (
    validate_mof123_node_warrant_brittleness_review_decision_package,
)


STATUS = "MOF_1_MOF_2_MOF_3_BOUNDED_CLAIM_WARRANTS_AND_BRITTLENESS_OVERLAY_INTEGRATED_NODES_WITHHELD"
NEXT_GATE = "REBUILD_EPISTEMIC_ARRAY_SEED_V0_6_FROM_APPROVED_MOF123_OVERLAY"
MONOGRAPH = Path("projects/structural-observability-theory/research-monograph")
PACKAGE_RELATIVE = MONOGRAPH / "critical-band-node-warrant-brittleness-integration-mof-1-mof-2-mof-3-v0.1"
DECISION_RELATIVE = MONOGRAPH / "critical-band-node-warrant-brittleness-review-decision-mof-1-mof-2-mof-3-v0.1"
EDGE_RELATIVE = MONOGRAPH / "critical-band-typed-source-edge-warrant-integration-mof-1-mof-2-mof-3-v0.1"
ARRAY_RELATIVE = MONOGRAPH / "epistemic-array-evidence-seed-v0.5/artifacts"
NODE_IDS = {"MOF-1", "MOF-2", "MOF-3"}
GRANTED_FRAGMENT_IDS = {
    "MOF1-FRAGMENT-01", "MOF1-FRAGMENT-02",
    "MOF2-FRAGMENT-01", "MOF2-FRAGMENT-02", "MOF2-FRAGMENT-03",
    "MOF3-FRAGMENT-01", "MOF3-FRAGMENT-02", "MOF3-FRAGMENT-04", "MOF3-FRAGMENT-05",
}
BOUNDARY_FRAGMENT_IDS = {"MOF2-FRAGMENT-04", "MOF3-FRAGMENT-03"}
EXPECTED_SCORES = {
    "MOF-1": (90, "Critical", 50, "High", -40),
    "MOF-2": (75, "Critical", 25, "Medium", -50),
    "MOF-3": (97, "Critical", 25, "Medium", -72),
}
EXPECTED_COUNTS = {
    "review_item_count": 17, "claim_fragment_count": 11,
    "bounded_standalone_claim_warrant_grant_count": 9,
    "standalone_claim_warrant_withhold_count": 2,
    "node_warrant_withhold_count": 3,
    "edge_warrant_preserved_count": 11,
    "positive_edge_warrant_preserved_count": 9,
    "non_positive_boundary_preserved_count": 2,
    "deferred_no_edge_source_preserved_count": 3,
    "brittleness_recalculation_count": 3, "score_overlay_change_count": 3,
    "fault_status_change_count": 0, "fault_closure_count": 0,
}
EXPECTED_BASE_HASHES = {
    "manifest-v0.5.json": "d064b2b8337d4416d7d3d28f423853b5f138c48c0192060a3bd9b12e75e9c84c",
    "seed.lock.json": "fe7a8affb53e8509cf5e381960c06cca87e5f7e054dcea0b766ecc67b57fcfad",
    "claim-graph-spine-data.json": "cb004f64bb50b737154d5240dd8baee24dbe01feecc4c71be83870d413511dfc",
    "node-brittleness.jsonl": "36ff848ede25389d5be5d548e6886c8a983c5feec4b8343d9de093a1e2f4d7fb",
    "claim-warrant-status.jsonl": "588435501be05d432f6624ef48061652cb84d1c20772202f9d37f6bea17b1d45",
    "node-warrant-status.jsonl": "06471bc14d016ccd94bfab4c6ffe9cad2dac2ff1a24f8cb694037caad61071a1",
}
EXPECTED_INTEGRATION_HASHES = {
    "README.md": "f84943332d7171fbc5ea544449d7671153a07297eff1f347ed230288a3245c46",
    "array-overlay-state.json": "16c4087f4c53766a576246fc651360fda980c8a9185e207fda362bf08267b9c9",
    "claim-warrant-status.jsonl": "35258ad2cb28f78161c0c99243d50acd9ab740ea7e1ae1d2f47b8a88212fa922",
    "claim-warrant.schema.json": "1e1af962219c9758d3c0b5b04c9872c3ead73af39bdc1f82532e63672b551535",
    "fault-routing-readback.jsonl": "02ef7086c53e316eacc0482148832e68c75e70e26a9bfe92da5773778f26de11",
    "integration-contract.json": "aa7c781e01e51bbe4f6d2097244d20159430ee942aeef4cbcfd64edf76161cbf",
    "node-brittleness-overlay.jsonl": "00e5463f6c23b8de514dfa3a08bce04df8416f4a47ef95c90f0c7cead817fde2",
    "node-brittleness-overlay.schema.json": "92902197f712b9d40e97b435120ccc20a1a79e4842b89df4c0b05a2404704bf4",
    "node-warrant-status.jsonl": "39f2515830810b8f6ce840de6d9fc6a519113db387f29c85faf7589525aa9808",
    "non-positive-boundary-status.jsonl": "be50c903da65a4554a9b8ffa2b259e3c1aa3392e98f322e2c1916ac8b758a120",
    "resolution-events.jsonl": "5e625cd4d244aa8259a457f55d964df0453d659f139284a39b6762659e7bb772",
}
EXPECTED_MANIFEST_HASH = "6c876f3969ca522762153719cd6ac6791ccbd5ea9957e0a51446cd10a652bee2"
EXPECTED_LOCK_HASH = "fb88cf09064171d1baf50c229ee875b275364590f8efe42cb7c0207d0abc5398"
PROHIBITED_PATHS = {
    "claim-graph-spine-data.json", "node-brittleness.jsonl", "epistemic-array-import-v0.6.jsonl",
    "external-source-warrants.jsonl", "node-warrant-grants.jsonl",
    "fault-status-changes.jsonl", "fault-closure.json", "monograph-patch.md",
    "publication-package.json", "commit-receipt.json", "push-receipt.json",
}


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _object(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"expected object: {path}")
    return value


def _jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def validate_mof123_node_warrant_brittleness_integration(package_dir: Path, repo_root: Path) -> dict[str, Any]:
    errors: list[str] = []

    def check(condition: bool, error: str) -> None:
        if not condition:
            errors.append(error)

    required = set(EXPECTED_INTEGRATION_HASHES) | {"manifest.json", "integration.lock.json"}
    for name in required:
        check((package_dir / name).is_file(), f"missing_file:{name}")
    for name in PROHIBITED_PATHS:
        check(not (package_dir / name).exists(), f"prohibited_path_present:{name}")
    if errors:
        return {"valid": False, "status": "INVALID", "errors": errors}

    decision_result = validate_mof123_node_warrant_brittleness_review_decision_package(repo_root / DECISION_RELATIVE, repo_root)
    check(decision_result.get("valid") is True and decision_result.get("accepted_item_count") == 17 and decision_result.get("accepted_bounded_claim_warrant_recommendation_count") == 9 and decision_result.get("accepted_node_withholding_count") == 3 and decision_result.get("accepted_brittleness_recalculation_count") == 3, "parent_decision_invalid")

    for name, expected in EXPECTED_INTEGRATION_HASHES.items():
        check(_sha256(package_dir / name) == expected, f"locked_integration_file_hash_mismatch:{name}")
    check(_sha256(package_dir / "manifest.json") == EXPECTED_MANIFEST_HASH, "unexpected_manifest_hash")
    check(_sha256(package_dir / "integration.lock.json") == EXPECTED_LOCK_HASH, "unexpected_integration_lock_hash")

    contract = _object(package_dir / "integration-contract.json")
    state = _object(package_dir / "array-overlay-state.json")
    manifest = _object(package_dir / "manifest.json")
    lock = _object(package_dir / "integration.lock.json")
    claim_schema = _object(package_dir / "claim-warrant.schema.json")
    brittle_schema = _object(package_dir / "node-brittleness-overlay.schema.json")
    claims = _jsonl(package_dir / "claim-warrant-status.jsonl")
    boundaries = _jsonl(package_dir / "non-positive-boundary-status.jsonl")
    nodes = _jsonl(package_dir / "node-warrant-status.jsonl")
    overlays = _jsonl(package_dir / "node-brittleness-overlay.jsonl")
    faults = _jsonl(package_dir / "fault-routing-readback.jsonl")
    events = _jsonl(package_dir / "resolution-events.jsonl")

    check(manifest.get("package_id") == lock.get("package_id") == state.get("package_id") == PACKAGE_RELATIVE.name, "package_identity_mismatch")
    check(manifest.get("status") == lock.get("status") == state.get("status") == contract.get("status") == STATUS, "integration_status_mismatch")
    check(manifest.get("next_gate") == lock.get("next_gate") == state.get("next_gate") == contract.get("next_gate") == NEXT_GATE, "integration_next_gate_mismatch")
    check(manifest.get("counts") == lock.get("counts") == state.get("counts") == contract.get("integrated_counts") == EXPECTED_COUNTS, "integration_count_mismatch")
    check(manifest.get("files") == lock.get("integration_files_sha256") == EXPECTED_INTEGRATION_HASHES, "integration_hash_roster_mismatch")
    check(lock.get("manifest_sha256") == EXPECTED_MANIFEST_HASH, "manifest_lock_binding_mismatch")

    parent_hashes = manifest.get("parent_hashes")
    check(parent_hashes == lock.get("parent_hashes") == contract.get("parent_hashes"), "parent_hash_roster_mismatch")
    if isinstance(parent_hashes, dict):
        for relative, expected in parent_hashes.items():
            path = repo_root / relative
            check(path.is_file(), f"missing_parent:{relative}")
            if path.is_file():
                check(_sha256(path) == expected, f"parent_hash_mismatch:{relative}")

    for name, expected in EXPECTED_BASE_HASHES.items():
        path = repo_root / ARRAY_RELATIVE / name
        check(path.is_file() and _sha256(path) == expected, f"frozen_v0_5_base_changed:{name}")

    try:
        Draft202012Validator.check_schema(claim_schema)
        Draft202012Validator.check_schema(brittle_schema)
    except Exception:
        errors.append("invalid_overlay_schema")
    claim_validator = Draft202012Validator(claim_schema)
    brittle_validator = Draft202012Validator(brittle_schema)
    check(all(not list(claim_validator.iter_errors(row)) for row in claims), "claim_warrant_schema_validation_failed")
    check(all(not list(brittle_validator.iter_errors(row)) for row in overlays), "brittleness_schema_validation_failed")

    grant_rows = [row for row in claims if row.get("claim_warrant_granted") is True]
    withheld_rows = [row for row in claims if row.get("claim_warrant_granted") is False]
    check(len(claims) == 11 and {row.get("claim_id") for row in grant_rows} == GRANTED_FRAGMENT_IDS and {row.get("claim_id") for row in withheld_rows} == BOUNDARY_FRAGMENT_IDS, "claim_warrant_roster_mismatch")
    check(len({row.get("claim_warrant_id") for row in grant_rows}) == 9 and all(row.get("claim_warrant_id") and row.get("warrant_scope") == row.get("exact_claim") and row.get("source_assumptions_binding") is True and row.get("positive_edge_warrant_count") == 1 for row in grant_rows), "bounded_claim_warrant_scope_mismatch")
    check(all(row.get("claim_warrant_id") is None and row.get("warrant_scope") is None and row.get("source_assumptions_binding") is False and row.get("positive_edge_warrant_count") == 0 and row.get("boundary_edge_warrant_count") == 1 for row in withheld_rows), "non_positive_claim_boundary_mismatch")
    check(all(row.get("node_warrant_changed") is False and row.get("claim_graph_modified") is False and row.get("source_bindings") for row in claims), "claim_authority_or_source_binding_mismatch")

    check(len(boundaries) == 2 and {row.get("claim_id") for row in boundaries} == BOUNDARY_FRAGMENT_IDS and all(row.get("positive_support_counting") is False and row.get("claim_warrant_granted") is False and row.get("node_warrant_granted") is False for row in boundaries), "boundary_status_mismatch")
    check(len(nodes) == 3 and {row.get("node_id") for row in nodes} == NODE_IDS and all(row.get("node_warrant_granted") is False and row.get("status", "").startswith("WITHHOLD_MOF_") and row.get("claim_graph_modified") is False and row.get("noncomposition_boundary") for row in nodes), "node_warrant_status_mismatch")
    expected_node_claim_counts = {"MOF-1": (2, 0), "MOF-2": (3, 1), "MOF-3": (4, 1)}
    for row in nodes:
        check((row.get("standalone_claim_warrant_count"), row.get("standalone_claim_warrant_withheld_count")) == expected_node_claim_counts[row["node_id"]], f"node_claim_count_mismatch:{row['node_id']}")

    check(len(overlays) == 3 and {row.get("node_id") for row in overlays} == NODE_IDS, "brittleness_overlay_roster_mismatch")
    for row in overlays:
        node_id = row["node_id"]
        raw_score, raw_band, score, band, delta = EXPECTED_SCORES[node_id]
        check((row.get("base_score"), row.get("base_band"), row.get("recalculated_score"), row.get("recalculated_band"), row.get("score_change")) == (raw_score, raw_band, score, band, delta), f"brittleness_score_mismatch:{node_id}")
        check(sum(row.get("base_components", {}).values()) == raw_score and sum(row.get("recalculated_components", {}).values()) == score, f"brittleness_component_arithmetic_mismatch:{node_id}")
        check(row.get("brittleness_recalculated") is True and row.get("node_warrant_granted") is False and row.get("base_brittleness_register_modified") is False and "not truth" in row.get("interpretation_boundary", ""), f"brittleness_boundary_mismatch:{node_id}")

    check(len(faults) == 1 and faults[0].get("fault_mapping_status") == "NO_DIRECT_FAULT_BINDING_IDENTIFIED" and faults[0].get("fault_status_changed") is False and faults[0].get("fault_closed") is False, "fault_boundary_mismatch")
    check(len(events) == 1 and events[0].get("bounded_standalone_claim_warrant_grant_count_after") == 9 and events[0].get("brittleness_recalculation_count_after") == 3 and events[0].get("base_array_seed_modified") is False and events[0].get("claim_graph_modified") is False, "integration_event_mismatch")

    authority = state.get("authority", {})
    expected_true = {"human_review_completed_by_parent", "claim_warrant_overlay_integrated", "nine_bounded_standalone_claim_warrants_granted", "two_non_positive_claim_warrants_withheld", "three_node_warrants_withheld", "brittleness_overlay_integrated", "three_brittleness_scores_recalculated_in_overlay", "edge_warrants_preserved", "non_positive_boundaries_preserved", "deferred_no_edge_sources_preserved"}
    check(isinstance(authority, dict) and all(value is (key in expected_true) for key, value in authority.items()), "integration_authority_boundary_mismatch")
    check(manifest.get("authority") == lock.get("authority") == contract.get("authority_boundary") == authority, "integration_authority_roster_mismatch")

    return {
        "valid": not errors, "status": "PASS" if not errors else "INVALID", "errors": errors,
        "claim_warrant_grant_count": len(grant_rows), "claim_warrant_withhold_count": len(withheld_rows),
        "node_warrant_grant_count": 0, "node_warrant_withhold_count": len(nodes),
        "brittleness_recalculation_count": len(overlays),
        "recalculated_scores": {node_id: values[2] for node_id, values in EXPECTED_SCORES.items()},
        "base_array_seed_modified": False, "claim_graph_modified": False,
        "fault_status_change_count": 0, "fault_closure_count": 0,
        "next_gate": NEXT_GATE,
    }

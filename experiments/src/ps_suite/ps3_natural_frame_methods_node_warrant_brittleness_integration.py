"""Validate the PS-3 node-status and brittleness integration overlay."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

from ps_suite.ps3_natural_frame_methods_node_warrant_brittleness_review_decision import (
    validate_node_warrant_brittleness_review_decision_package,
)
from ps_suite.ps3_natural_frame_methods_typed_edge_review import sha256_file

INTEGRATION_STATUS = "NODE_WARRANTS_WITHHELD_BRITTLENESS_OVERLAY_INTEGRATED"
PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-node-warrant-brittleness-integration-v0.1"
)
DECISION_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-node-warrant-brittleness-review-decision-v0.1"
)
REVIEW_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-node-warrant-brittleness-review-v0.1"
)
EDGE_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-edge-warrant-integration-v0.1"
)
ARRAY_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.2/artifacts"
)
ADDENDUM_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-monograph-method-addendum-v0.1"
)
EXPECTED_PARENT_BINDINGS = {
    f"{DECISION_PACKAGE_RELATIVE}/manifest.json": "780dbfac5d818df8f6fb2b17f2359a131f8e747c10eea7d9a154a757e4dcb7ee",
    f"{DECISION_PACKAGE_RELATIVE}/decision.lock.json": "b685486a86b400c0ec0b8b37eb3d4cd7a93d068442222061176ecc38001d63ba",
    f"{DECISION_PACKAGE_RELATIVE}/decision-record.json": "e1afa197c0c0b7076f436a466ebaf75047d49d8377d6bf06731d35a8407a40a7",
    f"{REVIEW_PACKAGE_RELATIVE}/node-warrant-review-register.jsonl": "8891afd1183c6e044f82a3fd94771a46c02a122aa6725d008b99173d8e772bcd",
    f"{REVIEW_PACKAGE_RELATIVE}/brittleness-recalculation-proposals.jsonl": "e3693f755ec417f8c57314819c134f95f8f73a3a18b8c85e9da0e7961fe33ab7",
    f"{EDGE_PACKAGE_RELATIVE}/edge-warrants.jsonl": "fa9a66eba67c8013d2dfb04007ed5e1b26abe3ad32aec06706fea41c1a9ab616",
    f"{ARRAY_RELATIVE}/node-brittleness.jsonl": "126b3bf8cf415eca46eb9a9b3c70a182fc520a432c6948f4b4dbb127c24d988c",
}
EXPECTED_LOCK_PARENT_BINDINGS = {
    "decision_manifest_sha256": "780dbfac5d818df8f6fb2b17f2359a131f8e747c10eea7d9a154a757e4dcb7ee",
    "decision_lock_sha256": "b685486a86b400c0ec0b8b37eb3d4cd7a93d068442222061176ecc38001d63ba",
    "decision_record_sha256": "e1afa197c0c0b7076f436a466ebaf75047d49d8377d6bf06731d35a8407a40a7",
    "warrant_review_register_sha256": "8891afd1183c6e044f82a3fd94771a46c02a122aa6725d008b99173d8e772bcd",
    "brittleness_proposals_sha256": "e3693f755ec417f8c57314819c134f95f8f73a3a18b8c85e9da0e7961fe33ab7",
    "edge_warrants_sha256": "fa9a66eba67c8013d2dfb04007ed5e1b26abe3ad32aec06706fea41c1a9ab616",
    "base_node_brittleness_sha256": "126b3bf8cf415eca46eb9a9b3c70a182fc520a432c6948f4b4dbb127c24d988c",
}
EXPECTED_INTEGRATION_HASHES = {
    "README.md": "a96b36ffcaf510600e04ead6f26eff0a9766520ec4e79f2aa5989a9cd14de7e4",
    "integration-contract.json": "99f6bc25919942e8ca78a6303c959c7155a9b25e6b924511ed8943566867ab49",
    "claim-warrant-status.jsonl": "845d12aa6afd17fe77a74fc15faa893f9c6b84cadd0e713e261ff5aedfdfa415",
    "node-warrant-status.jsonl": "f111e93f571fdba09f9b03f3ecaf1331b48499c567e0fcae23efb7c17f02df06",
    "node-brittleness-overlay.schema.json": "54bee7a982331ef2326fc673a7040feb66ec7922448d92c92fda4b1de261ee17",
    "node-brittleness-overlay.jsonl": "0e4cf70f4d7816c8b46c9b71045882308a42a3f296141fc91f33a7611d5accc5",
    "ref3-internal-anchor-adjudication.json": "4ae97d2f5216f6fe25f05abe92300cda04eda79313d2d029096ce353a9c5b2cf",
    "array-overlay-state.json": "c9765ce4d307a013b1fc593aa8c167ceb18ceb1476484967122c26b01b814010",
    "fault-findings.jsonl": "5d63900b39b7094f0fc3b7dfa1d1131b6d01ad6e55f4b8207e2f81394c120b64",
    "resolution-events.jsonl": "76e5da3733c76d5759684f37233c54c87f0816c914dbf263f9a18b78e28a8571",
}
LOCK_SHA256 = "a475dbe62d7d4e6dca7d10036f2158178f70d1b52cd4c5090d78f125352be05e"
CLAIM_IDS = {f"NF-METHOD-CLAIM-R2-{number:02d}" for number in range(1, 6)}
NODE_IDS = {"PS-3", "REF-3"}
EXPECTED_MANIFEST_PATHS = {
    "experiments/src/ps_suite/ps3_natural_frame_methods_node_warrant_brittleness_integration.py",
    "experiments/scripts/validate_ps3_natural_frame_methods_node_warrant_brittleness_integration.py",
    "experiments/tests/test_ps3_natural_frame_methods_node_warrant_brittleness_integration.py",
    *{f"{PACKAGE_RELATIVE}/{name}" for name in EXPECTED_INTEGRATION_HASHES},
    f"{PACKAGE_RELATIVE}/integration.lock.json",
}
PROHIBITED_PATHS = {
    "node-brittleness.jsonl",
    "claim-graph-spine-data.json",
    "epistemic-array-import-v0.3.jsonl",
    "node-source-warrants.jsonl",
    "fault-closure.json",
    "publication-package.json",
}


def _object(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"expected JSON object: {path}")
    return value


def _jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            value = json.loads(line)
            if not isinstance(value, dict):
                raise ValueError(f"expected JSON object line: {path}")
            rows.append(value)
    return rows


def _mapping(value: Any) -> Mapping[str, Any]:
    return value if isinstance(value, Mapping) else {}


def _sequence(value: Any) -> list[Any]:
    return list(value) if isinstance(value, list) else []


def _error(errors: list[str], condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def _band(score: int) -> str:
    return "Critical" if score >= 75 else "High" if score >= 50 else "Medium" if score >= 25 else "Low"


def _manifest_path(relative: str, package_dir: Path, repo_root: Path) -> Path:
    path = Path(relative)
    try:
        child = path.relative_to(PACKAGE_RELATIVE)
    except ValueError:
        return repo_root / path
    return package_dir / child


def validate_node_warrant_brittleness_integration(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate the overlay while proving frozen seeds and warrant limits remain intact."""

    errors: list[str] = []
    required = set(EXPECTED_INTEGRATION_HASHES) | {"integration.lock.json", "manifest.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_package_file:{name}")
    if errors:
        return {"valid": False, "status": "INVALID_NODE_WARRANT_BRITTLENESS_INTEGRATION_PACKAGE", "errors": errors}

    decision_package = repo_root / DECISION_PACKAGE_RELATIVE
    review_package = repo_root / REVIEW_PACKAGE_RELATIVE
    edge_package = repo_root / EDGE_PACKAGE_RELATIVE
    array_dir = repo_root / ARRAY_RELATIVE
    addendum_dir = repo_root / ADDENDUM_RELATIVE
    parent = validate_node_warrant_brittleness_review_decision_package(decision_package, repo_root)
    _error(
        errors,
        parent.get("valid") is True
        and parent.get("accepted_item_count") == 9
        and parent.get("accepted_claim_withholding_count") == 5
        and parent.get("accepted_node_withholding_count") == 2
        and parent.get("accepted_brittleness_recalculation_count") == 2
        and parent.get("accepted_ref3_anchor") is True,
        "parent_decision_invalid",
    )
    contract = _object(package_dir / "integration-contract.json")
    schema = _object(package_dir / "node-brittleness-overlay.schema.json")
    state = _object(package_dir / "array-overlay-state.json")
    anchor = _object(package_dir / "ref3-internal-anchor-adjudication.json")
    lock = _object(package_dir / "integration.lock.json")
    manifest = _object(package_dir / "manifest.json")
    claims = _jsonl(package_dir / "claim-warrant-status.jsonl")
    nodes = _jsonl(package_dir / "node-warrant-status.jsonl")
    overlays = _jsonl(package_dir / "node-brittleness-overlay.jsonl")
    findings = _jsonl(package_dir / "fault-findings.jsonl")
    events = _jsonl(package_dir / "resolution-events.jsonl")
    for name, expected in EXPECTED_INTEGRATION_HASHES.items():
        _error(errors, sha256_file(package_dir / name) == expected, f"locked_integration_file_hash_mismatch:{name}")
    _error(errors, sha256_file(package_dir / "integration.lock.json") == LOCK_SHA256, "unexpected_integration_lock_hash")
    _error(errors, _mapping(lock.get("integration_files_sha256")) == EXPECTED_INTEGRATION_HASHES, "lock_integration_hash_set_mismatch")
    contract_parents = {
        str(_mapping(item).get("path")): str(_mapping(item).get("sha256"))
        for item in _sequence(contract.get("parent_bindings"))
    }
    _error(errors, contract_parents == EXPECTED_PARENT_BINDINGS, "parent_binding_set_mismatch")
    _error(errors, _mapping(lock.get("parent_bindings")) == EXPECTED_LOCK_PARENT_BINDINGS, "lock_parent_binding_set_mismatch")
    for relative, expected in EXPECTED_PARENT_BINDINGS.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent_binding:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_binding_hash_mismatch:{relative}")

    decision_items = {
        str(_mapping(item).get("id")): _mapping(item)
        for item in _sequence(_object(decision_package / "decision-record.json").get("review_items"))
    }
    review_items = {
        str(item.get("review_item_id")): item
        for item in _jsonl(review_package / "node-warrant-review-register.jsonl")
    }
    claims_by_id = {str(item.get("claim_id")): item for item in claims}
    _error(errors, len(claims) == 5 and set(claims_by_id) == CLAIM_IDS, "claim_status_identity_set_mismatch")
    for claim in claims:
        item_id = str(claim.get("decision_item_id"))
        review = review_items.get(item_id, {})
        _error(
            errors,
            claim.get("edge_warrant_ids") == review.get("edge_warrant_ids")
            and claim.get("remaining_gap") == review.get("remaining_gap")
            and claim.get("decision_disposition") == decision_items.get(item_id, {}).get("disposition") == "ACCEPT_PROPOSED"
            and str(claim.get("status")).startswith("WITHHELD_FULL_CLAIM_WARRANT")
            and claim.get("claim_warrant_granted") is False
            and claim.get("node_warrant_changed") is False,
            f"claim_status_binding_mismatch:{claim.get('claim_id')}",
        )
    nodes_by_id = {str(item.get("node_id")): item for item in nodes}
    _error(errors, len(nodes) == 2 and set(nodes_by_id) == NODE_IDS, "node_status_identity_set_mismatch")
    for node in nodes:
        item_id = str(node.get("decision_item_id"))
        _error(
            errors,
            decision_items.get(item_id, {}).get("disposition") == "ACCEPT_PROPOSED"
            and node.get("edge_warrant_count") == 8
            and node.get("full_claim_warrant_count") == 0
            and node.get("natural_frame_empirical_result_count") == 0
            and str(node.get("status")).startswith("NODE_WARRANT_WITHHELD")
            and node.get("node_warrant_granted") is False
            and node.get("fault_status") == "OPEN_BLOCKING",
            f"node_status_boundary_mismatch:{node.get('node_id')}",
        )

    try:
        Draft202012Validator.check_schema(schema)
    except Exception:
        errors.append("invalid_overlay_schema")
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    proposals = {
        str(item.get("node_id")): item
        for item in _jsonl(review_package / "brittleness-recalculation-proposals.jsonl")
    }
    raw_nodes = {
        str(item.get("node_id")): item
        for item in _jsonl(array_dir / "node-brittleness.jsonl")
        if item.get("node_id") in NODE_IDS
    }
    overlays_by_node = {str(item.get("node_id")): item for item in overlays}
    _error(errors, len(overlays) == 2 and set(overlays_by_node) == NODE_IDS, "overlay_identity_set_mismatch")
    for node_id, overlay in overlays_by_node.items():
        _error(errors, not list(validator.iter_errors(overlay)), f"overlay_schema_invalid:{node_id}")
        proposal = proposals.get(node_id, {})
        raw = raw_nodes.get(node_id, {})
        _error(
            errors,
            overlay.get("base_score") == proposal.get("raw_score") == raw.get("brittleness_score")
            and overlay.get("base_band") == proposal.get("raw_band") == raw.get("brittleness_band")
            and overlay.get("base_components") == proposal.get("raw_components")
            and overlay.get("recalculated_score") == proposal.get("proposed_score")
            and overlay.get("recalculated_band") == proposal.get("proposed_band")
            and overlay.get("recalculated_components") == proposal.get("proposed_components")
            and overlay.get("score_change") == proposal.get("score_change")
            and sum(_mapping(overlay.get("recalculated_components")).values()) == overlay.get("recalculated_score")
            and overlay.get("recalculated_band") == _band(int(overlay.get("recalculated_score", -1)))
            and overlay.get("decision_item_id") == proposal.get("review_item_id")
            and decision_items.get(str(overlay.get("decision_item_id")), {}).get("disposition") == "ACCEPT_PROPOSED"
            and overlay.get("brittleness_recalculated") is True
            and overlay.get("node_warrant_granted") is False,
            f"overlay_score_or_decision_binding_mismatch:{node_id}",
        )

    anchor_binding = _mapping(anchor.get("anchor"))
    anchor_lines = (addendum_dir / "natural-frame-empirical-qualification.md").read_text(encoding="utf-8").splitlines()[72:88]
    _error(
        errors,
        anchor.get("node_id") == "REF-3"
        and anchor.get("decision_item_id") == "NWB-REV-09"
        and anchor.get("status") == "ACCEPTED_EXACT_INTERNAL_GROUNDING"
        and anchor_binding.get("line_start") == 73
        and anchor_binding.get("line_end") == 88
        and anchor_binding.get("accepted_strength") == "Exact phrase candidate"
        and any("Independent realized empirical reference" in line for line in anchor_lines)
        and any("R2RealizedEmpirical" in line for line in anchor_lines)
        and decision_items.get("NWB-REV-09", {}).get("disposition") == "ACCEPT_PROPOSED",
        "ref3_anchor_adjudication_mismatch",
    )

    expected_counts = {
        "claim_warrant_withheld_count": 5,
        "node_warrant_withheld_count": 2,
        "edge_warrant_preserved_count": 8,
        "brittleness_recalculation_count": 2,
        "claim_warrant_grant_count": 0,
        "node_warrant_grant_count": 0,
    }
    _error(errors, _mapping(contract.get("integrated_counts")) == expected_counts, "contract_count_mismatch")
    for key, value in expected_counts.items():
        _error(errors, state.get(key) == value and lock.get(key) == value, f"state_or_lock_count_mismatch:{key}")
    authority = _mapping(contract.get("authority_boundary"))
    _error(
        errors,
        all(authority.get(key) is True for key in {"human_review_completed_by_parent", "edge_warrants_preserved", "claim_warrants_withheld", "node_warrants_withheld", "brittleness_overlay_integrated"})
        and all(value is False for key, value in authority.items() if key not in {"human_review_completed_by_parent", "edge_warrants_preserved", "claim_warrants_withheld", "node_warrants_withheld", "brittleness_overlay_integrated"}),
        "contract_authority_boundary_mismatch",
    )
    _error(
        errors,
        contract.get("status") == state.get("status") == lock.get("status") == INTEGRATION_STATUS
        and state.get("ps3_recalculated_score") == lock.get("ps3_recalculated_score") == 25
        and state.get("ref3_recalculated_score") == lock.get("ref3_recalculated_score") == 25
        and state.get("ref3_exact_anchor_accepted") is lock.get("ref3_exact_anchor_accepted") is True
        and state.get("claim_graph_seed_modified") is lock.get("claim_graph_seed_modified") is False
        and state.get("base_array_seed_modified") is lock.get("base_array_seed_modified") is False
        and state.get("fault_status") == lock.get("fault_status") == contract.get("fault_status") == "OPEN_BLOCKING"
        and state.get("fault_closed") is lock.get("fault_closed") is False
        and state.get("publication_authorized") is lock.get("publication_authorized") is False
        and state.get("next_gate") == lock.get("next_gate") == contract.get("next_gate") == "REBUILD_EPISTEMIC_ARRAY_SEED_V0_3_FROM_APPROVED_OVERLAY",
        "overlay_state_boundary_mismatch",
    )
    _error(
        errors,
        len(findings) == 1
        and findings[0].get("status") == "OPEN_BLOCKING"
        and findings[0].get("closed") is False
        and findings[0].get("claim_warrant_effect") == "FIVE_FULL_CLAIM_WARRANTS_WITHHELD"
        and findings[0].get("node_warrant_effect") == "PS3_AND_REF3_NODE_WARRANTS_WITHHELD"
        and findings[0].get("base_seed_effect") == "UNCHANGED_V0_2",
        "fault_state_mismatch",
    )
    _error(
        errors,
        len(events) == 1
        and events[0].get("claim_warrant_grant_count_after") == 0
        and events[0].get("node_warrant_grant_count_after") == 0
        and events[0].get("brittleness_recalculation_count_after") == 2
        and events[0].get("base_array_seed_modified") is False
        and events[0].get("fault_status_after") == "OPEN_BLOCKING",
        "resolution_event_mismatch",
    )
    manifest_files = {
        str(_mapping(item).get("path")): str(_mapping(item).get("sha256"))
        for item in _sequence(manifest.get("files"))
    }
    _error(errors, set(manifest_files) == EXPECTED_MANIFEST_PATHS, "manifest_file_set_mismatch")
    for relative, expected in manifest_files.items():
        path = _manifest_path(relative, package_dir, repo_root)
        _error(errors, path.is_file(), f"missing_manifest_file:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"manifest_file_hash_mismatch:{relative}")
    for name in PROHIBITED_PATHS:
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")
    return {
        "valid": not errors,
        "status": INTEGRATION_STATUS if not errors else "INVALID_NODE_WARRANT_BRITTLENESS_INTEGRATION_PACKAGE",
        "errors": sorted(set(errors)),
        "claim_warrant_withheld_count": len(claims),
        "node_warrant_withheld_count": len(nodes),
        "edge_warrant_preserved_count": 8,
        "brittleness_recalculation_count": len(overlays),
        "claim_warrant_grant_count": 0,
        "node_warrant_grant_count": 0,
        "ps3_recalculated_score": overlays_by_node.get("PS-3", {}).get("recalculated_score"),
        "ref3_recalculated_score": overlays_by_node.get("REF-3", {}).get("recalculated_score"),
        "claim_graph_seed_modified": False,
        "base_array_seed_modified": False,
        "fault_status": "OPEN_BLOCKING",
        "next_gate": "REBUILD_EPISTEMIC_ARRAY_SEED_V0_3_FROM_APPROVED_OVERLAY",
    }

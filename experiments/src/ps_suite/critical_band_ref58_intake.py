"""Fail-closed validation for the REF-5 / REF-8 Critical-band intake."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-intake-ref-5-ref-8-v0.1"
)
SEED_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.3/artifacts"
)
STATUS = "READY_FOR_INTERNAL_PASSAGE_ADJUDICATION_NOT_STARTED"
NEXT_GATE = "EXECUTE_REF_5_REF_8_INTERNAL_PASSAGE_ADJUDICATION"
SELECTED_NODE_IDS = ("REF-5", "REF-8")
EXPECTED_COUNTS = {
    "selected_nodes": 2,
    "machine_ranked_internal_passages": 16,
    "supplemental_internal_anchor_candidates": 4,
    "internal_sources": 12,
    "external_metadata_candidates": 8,
    "search_plans": 2,
    "fault_routes": 3,
    "internal_passage_adjudications": 0,
    "full_text_appraisals": 0,
    "typed_edges": 0,
    "edge_warrants": 0,
    "node_warrants": 0,
    "fault_closures": 0,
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
    "epistemic-array-evidence-seed-v0.3/artifacts/manifest-v0.3.json":
        "3c062561cd575ea15019bcdaf9fe5dab697ac66c49bb8d6a9467085cc16a9e1b",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.3/artifacts/seed.lock.json":
        "d2ea8c925f7c2fd8dbfb249fca6ffeb8ebc1556b819afc19190d530dbe2be827",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.3/artifacts/claim-graph-spine-data.json":
        "db8e62055a0a7802c37b525be3bc82e97536789fa6b316c61fa9b631e4aa3479",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.3/artifacts/node-brittleness.jsonl":
        "942fd9cff939430bddb5dd4b5497f569d014764d766829051a3ff8b378d9899e",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.3/artifacts/internal-passages.jsonl":
        "1eb78cfe5fd6e55dc7244ee1039f57c0c8e4f3519bcda63c70a8c1854e5cd932",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.3/artifacts/internal-source-registry.jsonl":
        "2a11bbc1c4fb06520c7b9959f93bb599fc6a756a5d4aa0b17562f035b4d3e770",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.3/artifacts/node-internal-passage-mappings.jsonl":
        "2d479094fafc9140819bd91de87d7755f059e4769eee380d32bd66d4a340ab8d",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.3/artifacts/node-external-reading-edges.jsonl":
        "dc2351b77eb4ed6c1238c574eeeb6d572fda177ce155f95eb240d2b186cb31fc",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.3/artifacts/external-source-registry.jsonl":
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


def validate_critical_band_ref58_intake(package_dir: Path, repo_root: Path) -> dict[str, Any]:
    """Validate selection, exact parent pull-through, locks, and non-authority state."""

    errors: list[str] = []
    required = EXPECTED_FILES | {"manifest.json", "intake.lock.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    if errors:
        return {"valid": False, "status": "INVALID_CRITICAL_BAND_REF58_INTAKE", "errors": errors}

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
        path.name
        for path in package_dir.iterdir()
        if path.is_file() and path.name not in {"manifest.json", "intake.lock.json"}
    }
    _error(errors, set(manifest_files) == actual_files == EXPECTED_FILES, "manifest_file_set_mismatch")
    for name, expected in manifest_files.items():
        path = package_dir / name
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"manifest_hash_mismatch:{name}")
    _error(errors, lock.get("manifest_sha256") == sha256_file(package_dir / "manifest.json"), "lock_manifest_hash_mismatch")
    _error(errors, _mapping(lock.get("artifact_hashes")) == manifest_files, "lock_artifact_hash_set_mismatch")

    expected_parents = PARENT_HASHES
    parent_sets = []
    for record in (manifest, lock, contract):
        parent_sets.append({str(row.get("path")): str(row.get("sha256")) for row in record.get("parent_bindings", [])})
    _error(errors, all(parent == expected_parents for parent in parent_sets), "parent_binding_set_mismatch")

    for record_name, record in (("manifest", manifest), ("lock", lock), ("contract", contract), ("state", state)):
        _error(errors, record.get("status") == STATUS, f"status_mismatch:{record_name}")
        _error(errors, record.get("next_gate") == NEXT_GATE, f"next_gate_mismatch:{record_name}")
    _error(errors, tuple(manifest.get("selected_node_ids", [])) == SELECTED_NODE_IDS, "manifest_selected_nodes_mismatch")
    _error(errors, tuple(lock.get("selected_node_ids", [])) == SELECTED_NODE_IDS, "lock_selected_nodes_mismatch")
    _error(errors, tuple(contract.get("selected_node_ids", [])) == SELECTED_NODE_IDS, "contract_selected_nodes_mismatch")
    _error(errors, tuple(state.get("selected_node_ids", [])) == SELECTED_NODE_IDS, "state_selected_nodes_mismatch")
    _error(errors, _mapping(manifest.get("counts")) == EXPECTED_COUNTS, "manifest_counts_mismatch")
    _error(errors, _mapping(lock.get("counts")) == EXPECTED_COUNTS, "lock_counts_mismatch")

    for record_name, record in (("manifest", manifest), ("lock", lock), ("contract", contract)):
        authority = _mapping(record.get("authority_boundary"))
        _error(errors, bool(authority) and all(value is False for value in authority.values()), f"authority_boundary_violation:{record_name}")

    seed_dir = repo_root / SEED_RELATIVE
    parent_spine = _object(seed_dir / "claim-graph-spine-data.json")
    parent_graph_nodes = {row["node_id"]: row for row in parent_spine["nodes"]}
    parent_brittleness = {row["node_id"]: row for row in _jsonl(seed_dir / "node-brittleness.jsonl")}
    selected = _jsonl(package_dir / "selected-nodes.jsonl")
    _error(errors, [row.get("node_id") for row in selected] == list(SELECTED_NODE_IDS), "selected_node_order_or_identity_mismatch")
    expected_scores = {"REF-5": 97, "REF-8": 92}
    for row in selected:
        node_id = str(row.get("node_id"))
        _error(errors, row.get("selection_status") == "SELECTED_FOR_NEXT_BOUNDED_SLICE", f"selection_status_mismatch:{node_id}")
        _error(errors, row.get("graph_node") == parent_graph_nodes.get(node_id), f"graph_node_parent_mismatch:{node_id}")
        brittle = _mapping(row.get("brittleness_record"))
        _error(errors, brittle == parent_brittleness.get(node_id), f"brittleness_parent_mismatch:{node_id}")
        _error(
            errors,
            brittle.get("brittleness_score") == expected_scores.get(node_id)
            and brittle.get("brittleness_band") == "Critical"
            and brittle.get("priority_tier") == "T0 - canonical spine"
            and brittle.get("warrant_status") == "NO_WARRANT",
            f"selected_node_state_mismatch:{node_id}",
        )
        _error(errors, row.get("appraisal_status") == "NOT_STARTED" and row.get("warrant_status") == "NO_WARRANT", f"selected_node_promotion:{node_id}")

    candidates = {row["node_id"]: row for row in _jsonl(package_dir / "selection-candidates.jsonl")}
    expected_dispositions = {
        "REF-5": "SELECTED_PRIMARY",
        "REF-8": "SELECTED_PAIRED",
        "MOF-3": "DEFERRED",
        "ARR-6": "DEFERRED",
        "CAU-1": "DEFER_TO_GRAPH_REPAIR",
        "REF-7": "CONTEXT_ONLY",
    }
    _error(errors, {node_id: row.get("disposition") for node_id, row in candidates.items()} == expected_dispositions, "selection_candidate_disposition_mismatch")

    parent_mappings = [
        row for row in _jsonl(seed_dir / "node-internal-passage-mappings.jsonl")
        if row.get("node_id") in SELECTED_NODE_IDS
    ]
    intake_mappings = _jsonl(package_dir / "internal-passage-intake.jsonl")
    _error(errors, intake_mappings == sorted(parent_mappings, key=lambda row: row["mapping_id"]), "internal_passage_parent_mismatch")
    _error(errors, {node_id: sum(row.get("node_id") == node_id for row in intake_mappings) for node_id in SELECTED_NODE_IDS} == {"REF-5": 8, "REF-8": 8}, "internal_passage_count_by_node_mismatch")
    _error(errors, all(row.get("review_status") == "Machine-ranked candidate; exact claim fit requires human review" for row in intake_mappings), "internal_passage_adjudication_detected")

    parent_passages = {row["passage_id"]: row for row in _jsonl(seed_dir / "internal-passages.jsonl")}
    supplemental = _jsonl(package_dir / "supplemental-internal-anchor-candidates.jsonl")
    expected_supplemental_ids = {
        "PASS-SRC-022-00014",
        "PASS-SRC-023-00023",
        "PASS-SRC-022-00016",
        "PASS-SRC-023-00025",
    }
    _error(errors, {str(_mapping(row.get("parent_passage")).get("passage_id")) for row in supplemental} == expected_supplemental_ids, "supplemental_passage_identity_mismatch")
    for row in supplemental:
        passage = _mapping(row.get("parent_passage"))
        passage_id = str(passage.get("passage_id"))
        _error(errors, passage == parent_passages.get(passage_id), f"supplemental_parent_mismatch:{passage_id}")
        _error(errors, row.get("adjudication_status") == "PENDING_NOT_ADJUDICATED" and row.get("warrant_status") == "NO_WARRANT", f"supplemental_promotion:{passage_id}")
        _error(errors, str(row.get("node_id")) in str(passage.get("text")), f"supplemental_missing_node_statement:{passage_id}")

    internal_sources = _jsonl(package_dir / "internal-source-register.jsonl")
    parent_sources = {row["source_id"]: row for row in _jsonl(seed_dir / "internal-source-registry.jsonl")}
    _error(errors, len(internal_sources) == 12, "internal_source_count_mismatch")
    _error(errors, all(row == parent_sources.get(row.get("source_id")) for row in internal_sources), "internal_source_parent_mismatch")
    required_source_ids = {row["source_id"] for row in intake_mappings} | {str(_mapping(row.get("parent_passage")).get("source_id")) for row in supplemental}
    _error(errors, {row["source_id"] for row in internal_sources} == required_source_ids, "internal_source_coverage_mismatch")

    parent_edges = {row["edge_id"]: row for row in _jsonl(seed_dir / "node-external-reading-edges.jsonl")}
    parent_external_sources = {row["external_source_id"]: row for row in _jsonl(seed_dir / "external-source-registry.jsonl")}
    external = _jsonl(package_dir / "external-source-intake.jsonl")
    _error(errors, len(external) == 8, "external_metadata_count_mismatch")
    _error(errors, {node_id: sum(row.get("node_id") == node_id for row in external) for node_id in SELECTED_NODE_IDS} == {"REF-5": 4, "REF-8": 4}, "external_metadata_count_by_node_mismatch")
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
    ref8_plan = next((row for row in search_plans if row.get("node_id") == "REF-8"), {})
    _error(errors, "Do not infer or expand" in str(ref8_plan.get("terminology_boundary")), "pra_ambiguity_boundary_missing")

    fault_routes = {row["fault_id"]: row for row in _jsonl(package_dir / "fault-routing.jsonl")}
    _error(errors, set(fault_routes) == {"F04", "F18", "F33"}, "fault_route_set_mismatch")
    _error(errors, fault_routes.get("F04", {}).get("relationship") == "PRIMARY" and fault_routes.get("F04", {}).get("observed_status") == "In Review", "f04_route_mismatch")

    state_zero_fields = (
        "internal_passage_adjudication_count",
        "full_text_appraised_source_count",
        "typed_edge_count",
        "edge_warrant_count",
        "claim_warrant_count",
        "node_warrant_count",
        "brittleness_recalculation_count",
        "fault_closed_count",
    )
    _error(errors, state.get("selection_complete") is True, "selection_not_complete")
    _error(errors, all(state.get(field) == 0 for field in state_zero_fields), "review_state_nonzero_authority_count")
    _error(
        errors,
        state.get("literature_search_executed") is False
        and state.get("monograph_text_changed") is False
        and state.get("action_authority_granted") is False
        and state.get("publication_authorized") is False,
        "review_state_authority_violation",
    )

    prohibited = {
        "source-appraisals.jsonl",
        "typed-edges.jsonl",
        "edge-warrants.jsonl",
        "node-warrants.jsonl",
        "brittleness-recalculation.jsonl",
        "fault-closures.jsonl",
    }
    _error(errors, not ({path.name for path in package_dir.iterdir()} & prohibited), "prohibited_review_output_present")

    return {
        "valid": not errors,
        "status": STATUS if not errors else "INVALID_CRITICAL_BAND_REF58_INTAKE",
        "errors": errors,
        "selected_node_ids": list(SELECTED_NODE_IDS),
        "machine_ranked_internal_passages": len(intake_mappings),
        "supplemental_internal_anchor_candidates": len(supplemental),
        "external_metadata_candidates": len(external),
        "internal_passage_adjudications": state.get("internal_passage_adjudication_count"),
        "full_text_appraisals": state.get("full_text_appraised_source_count"),
        "edge_warrants": state.get("edge_warrant_count"),
        "fault_closures": state.get("fault_closed_count"),
        "next_gate": state.get("next_gate"),
    }

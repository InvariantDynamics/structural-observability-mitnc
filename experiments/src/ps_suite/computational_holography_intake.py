"""Fail-closed validation for the computational-holography note intake."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-holography-observer-conditioned-reality-intake-v0.1"
)
SEED_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.4/artifacts"
)
SOURCE_ID = "INT-CHOR-0.1"
SOURCE_MESSAGE_SHA256 = "f101e6e4dc709431ed95e131b12c07c134c0ca716000e8beffe81413fe58b78c"
SOURCE_NOTE_SHA256 = "b208212e6ed05cb37171b6c70c97437f69adaad5c7a153af7e8a2a80841dc3a4"
SOURCE_PREAMBLE = "I just wrote up these notes:\n\n"
STATUS = "READY_FOR_INTERNAL_CLAIM_ADJUDICATION_EXTERNAL_FULL_TEXT_APPRAISAL_NOT_STARTED"
NEXT_GATE = "ADJUDICATE_TRN_1_FND_1_SHARED_CLAIM_BOUNDARY"
ROUTED_NODE_IDS = ("TRN-1", "FND-1", "ABS-1", "PS-1", "FRM-3", "REC-1")
PROPOSED_NODE_IDS = (
    "PROPOSED-COMPOBS-1",
    "PROPOSED-DYNBLIND-1",
    "PROPOSED-OCLOSURE-1",
    "PROPOSED-HOLOBRIDGE-1",
    "PROPOSED-REWRITE-1",
    "PROPOSED-TXTHIST-1",
)
EXPECTED_FILES = {
    "README.md",
    "bibliography-verification.jsonl",
    "bibliography.bib",
    "claim-candidates.jsonl",
    "intake-contract.json",
    "intake-state.json",
    "node-mappings.jsonl",
    "passages.jsonl",
    "proposed-nodes.jsonl",
    "source-integrity-notes.jsonl",
    "source-message.txt",
    "source-note.md",
    "source-record.json",
    "unresolved-source-items.jsonl",
}
EXPECTED_COUNTS = {
    "internal_sources": 1,
    "frozen_passages": 26,
    "candidate_claims": 69,
    "candidate_node_mappings": 181,
    "routed_existing_nodes": 6,
    "proposed_nodes": 6,
    "bibliography_anchor_items": 16,
    "verified_identity_locator_items": 15,
    "unresolved_bibliography_items": 1,
    "source_integrity_notes": 10,
    "internal_claim_adjudications": 0,
    "external_full_text_appraisals": 0,
    "typed_source_edges": 0,
    "edge_warrants": 0,
    "claim_warrants": 0,
    "node_warrants": 0,
    "score_changes": 0,
    "fault_closures": 0,
}
EXPECTED_AUTHORITY_BOUNDARY = {
    "exact_source_frozen": True,
    "passage_ids_assigned": True,
    "candidate_claim_ids_assigned": True,
    "candidate_node_mapping_executed": True,
    "bibliographic_identity_locator_verification_executed": True,
    "source_formatting_normalized": False,
    "internal_claim_adjudication_executed": False,
    "external_full_text_appraisal_executed": False,
    "typed_source_edge_created": False,
    "edge_warrant_granted": False,
    "claim_warrant_changed": False,
    "node_warrant_changed": False,
    "brittleness_recalculated": False,
    "v0_4_score_changed": False,
    "fault_closed": False,
    "monograph_text_changed": False,
    "action_authority_granted": False,
    "publication_authorized": False,
}
PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.4/artifacts/manifest-v0.4.json":
        "90140549a475405d32d5e006792ddaf863c4fb44ef955a0e4fd0fedd28d5cf81",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.4/artifacts/seed.lock.json":
        "3dfb27987429dd18cb21dd4a409b12237145a095ce5a6a70ee253d1074023f5b",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.4/artifacts/claim-graph-spine-data.json":
        "db8e62055a0a7802c37b525be3bc82e97536789fa6b316c61fa9b631e4aa3479",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.4/artifacts/critical-band-routing-v0.4.jsonl":
        "3e2d79eda34256b15e7663e9092b281e89b98a02b9e78b07652b7f4121621bd1",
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


def validate_computational_holography_intake(package_dir: Path, repo_root: Path) -> dict[str, Any]:
    """Validate source identity, locators, candidate state, locks, and authority boundaries."""

    errors: list[str] = []
    required = EXPECTED_FILES | {"manifest.json", "intake.lock.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    if errors:
        return {"valid": False, "status": "INVALID_COMPUTATIONAL_HOLOGRAPHY_INTAKE", "errors": errors}

    for relative, expected in PARENT_HASHES.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_hash_mismatch:{relative}")

    manifest = _object(package_dir / "manifest.json")
    lock = _object(package_dir / "intake.lock.json")
    contract = _object(package_dir / "intake-contract.json")
    state = _object(package_dir / "intake-state.json")
    source_record = _object(package_dir / "source-record.json")

    manifest_files = {
        str(row.get("file")): str(row.get("sha256"))
        for row in manifest.get("files", [])
    }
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
    for record_name, record in (("manifest", manifest), ("lock", lock), ("contract", contract)):
        parents = {str(row.get("path")): str(row.get("sha256")) for row in record.get("parent_bindings", [])}
        _error(errors, parents == expected_parents, f"parent_binding_set_mismatch:{record_name}")
        _error(errors, record.get("status") == STATUS, f"status_mismatch:{record_name}")
        _error(errors, record.get("next_gate") == NEXT_GATE, f"next_gate_mismatch:{record_name}")
        _error(errors, _mapping(record.get("authority_boundary")) == EXPECTED_AUTHORITY_BOUNDARY, f"authority_boundary_mismatch:{record_name}")
    _error(errors, state.get("status") == STATUS, "status_mismatch:state")
    _error(errors, state.get("next_gate") == NEXT_GATE, "next_gate_mismatch:state")
    _error(errors, _mapping(state.get("authority_boundary")) == EXPECTED_AUTHORITY_BOUNDARY, "authority_boundary_mismatch:state")
    for record_name, record in (("manifest", manifest), ("lock", lock), ("state", state)):
        _error(errors, _mapping(record.get("counts")) == EXPECTED_COUNTS, f"counts_mismatch:{record_name}")
        _error(errors, tuple(record.get("routed_node_ids", [])) == ROUTED_NODE_IDS, f"routed_nodes_mismatch:{record_name}")

    message_path = package_dir / "source-message.txt"
    note_path = package_dir / "source-note.md"
    message = message_path.read_text(encoding="utf-8")
    note = note_path.read_text(encoding="utf-8")
    _error(errors, sha256_file(message_path) == SOURCE_MESSAGE_SHA256, "source_message_hash_mismatch")
    _error(errors, sha256_file(note_path) == SOURCE_NOTE_SHA256, "source_note_hash_mismatch")
    _error(errors, message.startswith(SOURCE_PREAMBLE), "source_message_preamble_mismatch")
    _error(errors, message[len(SOURCE_PREAMBLE):] == note, "source_message_note_slice_mismatch")
    _error(errors, source_record.get("source_id") == SOURCE_ID, "source_record_id_mismatch")
    _error(errors, source_record.get("source_message_sha256") == SOURCE_MESSAGE_SHA256, "source_record_message_hash_mismatch")
    _error(errors, source_record.get("source_note_sha256") == SOURCE_NOTE_SHA256, "source_record_note_hash_mismatch")
    _error(errors, source_record.get("normalization_applied") is False, "source_normalization_detected")
    _error(errors, source_record.get("epistemic_status") == "INTERNAL_SOURCE_NOT_YET_ADJUDICATED", "source_promotion_detected")
    _error(errors, source_record.get("warrant_status") == "NO_WARRANT", "source_warrant_detected")
    provenance = _mapping(source_record.get("source_provenance"))
    _error(errors, provenance.get("response_item_id") == "msg_01a03f65-234a-7e62-8a84-ab751e30001d", "source_item_mismatch")
    _error(errors, provenance.get("turn_id") == "01a03f61-b709-7b81-97ca-7bee9d883588", "source_turn_mismatch")
    _error(errors, provenance.get("event_timestamp") == "2026-08-26T18:46:27.914Z", "source_timestamp_mismatch")

    note_lines = note.splitlines()
    passages = _jsonl(package_dir / "passages.jsonl")
    expected_passage_ids = [f"PASS-{SOURCE_ID}-{index:05d}" for index in range(1, 27)]
    _error(errors, [row.get("passage_id") for row in passages] == expected_passage_ids, "passage_id_sequence_mismatch")
    _error(errors, [row.get("section_key") for row in passages] == ["FRONT", "ABSTRACT"] + [f"S{index:02d}" for index in range(1, 25)], "passage_section_sequence_mismatch")
    passage_by_id = {str(row.get("passage_id")): row for row in passages}
    for row in passages:
        passage_id = str(row.get("passage_id"))
        start = int(row.get("line_start", 0))
        end = int(row.get("line_end", 0))
        expected_text = "\n".join(note_lines[start - 1:end]) if 1 <= start <= end <= len(note_lines) else ""
        _error(errors, row.get("source_id") == SOURCE_ID, f"passage_source_mismatch:{passage_id}")
        _error(errors, row.get("text") == expected_text, f"passage_locator_mismatch:{passage_id}")
        _error(errors, row.get("text_sha256") == hashlib.sha256(expected_text.encode("utf-8")).hexdigest(), f"passage_text_hash_mismatch:{passage_id}")
        _error(errors, row.get("passage_status") == "FROZEN_INTERNAL_PASSAGE_NOT_ADJUDICATED", f"passage_promotion:{passage_id}")
        _error(errors, row.get("warrant_status") == "NO_WARRANT", f"passage_warrant:{passage_id}")

    claims = _jsonl(package_dir / "claim-candidates.jsonl")
    expected_claim_ids = [f"CLM-{SOURCE_ID}-{index:05d}" for index in range(1, 70)]
    _error(errors, [row.get("claim_id") for row in claims] == expected_claim_ids, "claim_id_sequence_mismatch")
    claim_by_id = {str(row.get("claim_id")): row for row in claims}
    for row in claims:
        claim_id = str(row.get("claim_id"))
        start = int(row.get("source_line_start", 0))
        end = int(row.get("source_line_end", 0))
        excerpt = "\n".join(note_lines[start - 1:end]) if 1 <= start <= end <= len(note_lines) else ""
        passage = passage_by_id.get(str(row.get("passage_id")), {})
        _error(errors, row.get("source_id") == SOURCE_ID, f"claim_source_mismatch:{claim_id}")
        _error(errors, row.get("source_excerpt") == excerpt, f"claim_excerpt_locator_mismatch:{claim_id}")
        _error(errors, row.get("source_excerpt_sha256") == hashlib.sha256(excerpt.encode("utf-8")).hexdigest(), f"claim_excerpt_hash_mismatch:{claim_id}")
        _error(errors, passage.get("line_start", 0) <= start <= end <= passage.get("line_end", -1), f"claim_passage_bounds_mismatch:{claim_id}")
        _error(errors, bool(row.get("candidate_node_ids")), f"claim_without_node_candidate:{claim_id}")
        _error(errors, row.get("adjudication_status") == "CANDIDATE_NOT_ADJUDICATED", f"claim_adjudication_detected:{claim_id}")
        _error(errors, row.get("support_status") == "NOT_APPRAISED", f"claim_support_promotion:{claim_id}")
        _error(errors, row.get("warrant_status") == "NO_WARRANT", f"claim_warrant:{claim_id}")
        _error(errors, row.get("score_effect") == "NONE", f"claim_score_effect:{claim_id}")

    proposed = _jsonl(package_dir / "proposed-nodes.jsonl")
    _error(errors, tuple(row.get("node_id") for row in proposed) == PROPOSED_NODE_IDS, "proposed_node_sequence_mismatch")
    _error(errors, all(row.get("proposal_status") == "PROPOSED_NOT_IN_V0.4_GRAPH" for row in proposed), "proposed_node_promotion_detected")
    proposal_by_id = {str(row.get("node_id")): row for row in proposed}

    spine = _object(repo_root / SEED_RELATIVE / "claim-graph-spine-data.json")
    graph_nodes = {str(row.get("node_id")): row for row in spine.get("nodes", [])}
    _error(errors, all(node_id in graph_nodes for node_id in ROUTED_NODE_IDS), "routed_node_missing_from_parent")
    _error(errors, not (set(PROPOSED_NODE_IDS) & set(graph_nodes)), "proposed_node_inserted_into_parent_graph")
    route_rows = _jsonl(repo_root / SEED_RELATIVE / "critical-band-routing-v0.4.jsonl")
    route = next((row for row in route_rows if row.get("route_id") == "EA-V04-ROUTE-001"), {})
    _error(errors, route.get("target") == "Computational Holography and Observer-Conditioned Reality", "routing_target_mismatch")
    _error(errors, tuple(route.get("provisional_node_cluster", [])) == ROUTED_NODE_IDS, "routing_cluster_mismatch")
    _error(errors, route.get("score_effect") == "NONE_IN_V0.4", "routing_score_effect_mismatch")

    mappings = _jsonl(package_dir / "node-mappings.jsonl")
    expected_mapping_ids = [f"MAP-{SOURCE_ID}-{index:05d}" for index in range(1, 182)]
    _error(errors, [row.get("mapping_id") for row in mappings] == expected_mapping_ids, "mapping_id_sequence_mismatch")
    observed_pairs: list[tuple[str, str]] = []
    for row in mappings:
        mapping_id = str(row.get("mapping_id"))
        claim_id = str(row.get("claim_id"))
        node_id = str(row.get("node_id"))
        observed_pairs.append((claim_id, node_id))
        claim = claim_by_id.get(claim_id, {})
        _error(errors, node_id in claim.get("candidate_node_ids", []), f"mapping_not_declared_by_claim:{mapping_id}")
        if node_id in ROUTED_NODE_IDS:
            expected_class = "ROUTED_PROVISIONAL_EXISTING_NODE"
            expected_title = graph_nodes.get(node_id, {}).get("title")
        elif node_id in proposal_by_id:
            expected_class = "PROPOSED_NODE_NOT_IN_GRAPH"
            expected_title = proposal_by_id[node_id].get("title")
        else:
            expected_class = "SECONDARY_CANDIDATE_EXISTING_NODE"
            expected_title = graph_nodes.get(node_id, {}).get("title")
        _error(errors, expected_title is not None, f"unknown_mapping_node:{mapping_id}")
        _error(errors, row.get("mapping_class") == expected_class, f"mapping_class_mismatch:{mapping_id}")
        _error(errors, row.get("node_title") == expected_title, f"mapping_title_mismatch:{mapping_id}")
        _error(errors, row.get("adjudication_status") == "PENDING_NOT_ADJUDICATED", f"mapping_adjudication_detected:{mapping_id}")
        _error(errors, row.get("warrant_status") == "NO_WARRANT", f"mapping_warrant:{mapping_id}")
        _error(errors, row.get("score_effect") == "NONE", f"mapping_score_effect:{mapping_id}")
    expected_pairs = [
        (str(row.get("claim_id")), str(node_id))
        for row in claims
        for node_id in row.get("candidate_node_ids", [])
    ]
    _error(errors, observed_pairs == expected_pairs and len(observed_pairs) == len(set(observed_pairs)), "mapping_claim_pair_coverage_mismatch")
    _error(errors, all(any(node_id == row.get("node_id") for row in mappings) for node_id in ROUTED_NODE_IDS), "routed_node_without_mapping")

    bibliography = _jsonl(package_dir / "bibliography-verification.jsonl")
    expected_bib_ids = [f"BIB-{SOURCE_ID}-{index:03d}" for index in range(1, 17)]
    _error(errors, [row.get("bibliography_id") for row in bibliography] == expected_bib_ids, "bibliography_id_sequence_mismatch")
    verified = [row for row in bibliography if row.get("identity_verified") is True]
    unresolved = [row for row in bibliography if row.get("identity_verified") is False]
    _error(errors, len(verified) == 15, "verified_bibliography_count_mismatch")
    _error(errors, [row.get("bibliography_id") for row in unresolved] == [f"BIB-{SOURCE_ID}-011"], "unresolved_bibliography_identity_mismatch")
    for row in bibliography:
        bibliography_id = str(row.get("bibliography_id"))
        line_number = int(row.get("source_line", 0))
        source_line = note_lines[line_number - 1] if 1 <= line_number <= len(note_lines) else None
        _error(errors, row.get("source_anchor") == source_line, f"bibliography_source_locator_mismatch:{bibliography_id}")
        _error(errors, all(claim_id in claim_by_id for claim_id in row.get("related_claim_ids", [])), f"bibliography_unknown_claim:{bibliography_id}")
        _error(errors, row.get("full_text_appraisal_status") == "NOT_APPRAISED", f"bibliography_appraisal_detected:{bibliography_id}")
        _error(errors, row.get("claim_fit_status") == "NOT_APPRAISED", f"bibliography_claim_fit_detected:{bibliography_id}")
        _error(errors, row.get("selection_status") == "SOURCE_ANCHOR_NOT_SELECTED_AS_SUPPORT", f"bibliography_support_promotion:{bibliography_id}")
        _error(errors, row.get("warrant_status") == "NO_WARRANT", f"bibliography_warrant:{bibliography_id}")
        _error(errors, row.get("score_effect") == "NONE", f"bibliography_score_effect:{bibliography_id}")
        if row.get("identity_verified") is True:
            _error(errors, row.get("identity_status") == "VERIFIED_IDENTITY_AND_STABLE_LOCATOR", f"bibliography_identity_status_mismatch:{bibliography_id}")
            _error(errors, row.get("stable_locator_verified") is True and bool(row.get("primary_url")), f"bibliography_locator_missing:{bibliography_id}")
        else:
            _error(errors, row.get("identity_status") == "UNRESOLVED_BIBLIOGRAPHIC_PLACEHOLDER", f"unresolved_status_mismatch:{bibliography_id}")
            _error(errors, row.get("stable_locator_verified") is False and row.get("canonical_citation") is None, f"unresolved_item_promoted:{bibliography_id}")
    unresolved_file = _jsonl(package_dir / "unresolved-source-items.jsonl")
    _error(errors, unresolved_file == unresolved, "unresolved_source_file_mismatch")
    _error(errors, state.get("unresolved_items") == [f"BIB-{SOURCE_ID}-011"], "state_unresolved_item_mismatch")
    bibtex = (package_dir / "bibliography.bib").read_text(encoding="utf-8")
    _error(errors, bibtex.count("@") == 15, "bibtex_resolved_entry_count_mismatch")
    _error(errors, "subsequent work" not in bibtex, "unresolved_placeholder_inserted_into_bibtex")

    integrity = _jsonl(package_dir / "source-integrity-notes.jsonl")
    expected_integrity_ids = [f"INTEGRITY-CHOR-{index:03d}" for index in range(1, 11)]
    _error(errors, [row.get("integrity_note_id") for row in integrity] == expected_integrity_ids, "integrity_id_sequence_mismatch")
    for row in integrity:
        integrity_id = str(row.get("integrity_note_id"))
        start = int(row.get("line_start", 0))
        end = int(row.get("line_end", 0))
        expected_context = "\n".join(note_lines[start - 1:end]) if 1 <= start <= end <= len(note_lines) else ""
        _error(errors, row.get("context") == expected_context, f"integrity_context_locator_mismatch:{integrity_id}")
        _error(errors, row.get("status") == "PRESERVED_UNCHANGED_REQUIRES_AUTHOR_REVIEW", f"integrity_status_mismatch:{integrity_id}")
        _error(errors, row.get("normalization_applied") is False, f"integrity_normalization_detected:{integrity_id}")

    valid = not errors
    return {
        "valid": valid,
        "status": STATUS if valid else "INVALID_COMPUTATIONAL_HOLOGRAPHY_INTAKE",
        "errors": errors,
        "source_id": SOURCE_ID,
        "source_message_sha256": SOURCE_MESSAGE_SHA256,
        "source_note_sha256": SOURCE_NOTE_SHA256,
        "frozen_passages": len(passages),
        "candidate_claims": len(claims),
        "candidate_node_mappings": len(mappings),
        "verified_identity_locator_items": len(verified),
        "unresolved_bibliography_items": len(unresolved),
        "routed_node_ids": list(ROUTED_NODE_IDS),
        "next_gate": NEXT_GATE,
    }

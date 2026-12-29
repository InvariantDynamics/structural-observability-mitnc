"""Fail-closed validation for the computational equivalence source recovery."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-reducibility-equivalence-internal-source-recovery-v0.1"
)
STATUS = "INTERNAL_SOURCE_RECOVERY_COMPLETE_EXTERNAL_APPRAISAL_NOT_STARTED"
NEXT_GATE = "ADJUDICATE_COMPUTATIONAL_EQUIVALENCE_TAXONOMY_AND_NODE_BOUNDARY"
EXPECTED_FILES = {
    "README.md",
    "candidate-node-routes.jsonl",
    "equivalence-taxonomy.jsonl",
    "exact-passages.jsonl",
    "inherited-bibliography.bib",
    "inherited-citations.jsonl",
    "recovery-contract.json",
    "recovery-state.json",
    "source-bindings.jsonl",
    "unresolved-items.jsonl",
}
EXPECTED_COUNTS = {
    "logical_internal_sources": 12,
    "bound_source_artifacts": 18,
    "exact_internal_passages": 40,
    "equivalence_taxonomy_entries": 9,
    "inherited_citations": 20,
    "candidate_node_routes": 12,
    "unresolved_items": 5,
    "external_full_text_appraisals": 0,
    "typed_source_edges": 0,
    "warrants": 0,
    "score_changes": 0,
    "fault_closures": 0,
}
EXPECTED_AUTHORITY_BOUNDARY = {
    "internal_source_recovery_executed": True,
    "source_hash_and_commit_binding_executed": True,
    "exact_passage_extraction_executed": True,
    "inherited_citation_recovery_executed": True,
    "equivalence_taxonomy_synthesized": True,
    "source_papers_modified": False,
    "external_full_text_appraisal_executed": False,
    "external_citation_identity_reverified": False,
    "internal_claim_adjudication_executed": False,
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
    "computational-holography-observer-conditioned-reality-intake-v0.1/intake.lock.json":
        "35556f7b3703daa7662e6c0f44aeeb5ce4d144637c7db73c4b424e8380d70c4a",
    "projects/structural-observability-theory/research-monograph/"
    "computational-holography-observer-conditioned-reality-intake-v0.1/manifest.json":
        "6d6bba702eaa889219b8f9552281b46c779b74022e996384568d9adfe1484fb3",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.4/artifacts/manifest-v0.4.json":
        "90140549a475405d32d5e006792ddaf863c4fb44ef955a0e4fd0fedd28d5cf81",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.4/artifacts/seed.lock.json":
        "3dfb27987429dd18cb21dd4a409b12237145a095ce5a6a70ee253d1074023f5b",
}
SOURCE_IDS = (
    "INT-CI-D3",
    "INT-SS-TECH-02",
    "INT-ENG-SHAPE-02",
    "INT-CR-CONTRACT-01",
    "INT-OFS-THEORY-01",
    "INT-OFS-EQ-P2C",
    "INT-OFS-P2C-REPORT",
    "INT-OFS-INV-P2D",
    "INT-OFS-P2D-REPORT",
    "INT-SS-CONTRACT-01",
    "INT-SS-INDEXED-061",
    "INT-SS-METHOD-GATE-05",
)
TAXONOMY_LABELS = (
    "Principle of Computational Equivalence",
    "Equivalent computation in an irreducibility claim",
    "Observer equivalence",
    "Query equivalence",
    "Predictive equivalence",
    "Quotient-compatible dynamical equivalence",
    "Structural Similitude equivalence",
    "Exact reversible frame equivalence",
    "Implementation partition equivalence",
)
ROUTED_NODE_IDS = (
    "ABS-1",
    "ACT-2",
    "FND-1",
    "INF-4",
    "OBS-2",
    "OBS-3",
    "OBS-7",
    "PROPOSED-COMPOBS-1",
    "SIM-1",
    "SIM-4",
    "TRN-1",
    "TRN-2",
)
UNRESOLVED_STATUSES = {
    "UNRES-CE-001": "PARTIALLY_NARROWED_NOT_RESOLVED",
    "UNRES-CE-002": "TERMINOLOGY_REQUIRES_AUTHOR_ADJUDICATION",
    "UNRES-CE-003": "HASH_BOUND_EXECUTION_EVIDENCE_NOT_CANONICAL_ADOPTION",
    "UNRES-CE-004": "EXTERNAL_APPRAISAL_NOT_STARTED",
    "UNRES-CE-005": "INTERNAL_NODE_ADJUDICATION_REQUIRED",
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


def validate_computational_equivalence_recovery(
    package_dir: Path, repo_root: Path
) -> dict[str, Any]:
    """Validate source locators, taxonomy separation, locks, and authority boundaries."""

    errors: list[str] = []
    required = EXPECTED_FILES | {"manifest.json", "recovery.lock.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    if errors:
        return {
            "valid": False,
            "status": "INVALID_COMPUTATIONAL_EQUIVALENCE_RECOVERY",
            "errors": errors,
        }

    for relative, expected in PARENT_HASHES.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_hash_mismatch:{relative}")

    manifest = _object(package_dir / "manifest.json")
    lock = _object(package_dir / "recovery.lock.json")
    contract = _object(package_dir / "recovery-contract.json")
    state = _object(package_dir / "recovery-state.json")

    manifest_files = {
        str(row.get("file")): str(row.get("sha256"))
        for row in manifest.get("files", [])
    }
    actual_files = {
        path.name
        for path in package_dir.iterdir()
        if path.is_file() and path.name not in {"manifest.json", "recovery.lock.json"}
    }
    _error(errors, set(manifest_files) == actual_files == EXPECTED_FILES, "manifest_file_set_mismatch")
    for name, expected in manifest_files.items():
        path = package_dir / name
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"manifest_hash_mismatch:{name}")
    _error(
        errors,
        lock.get("manifest_sha256") == sha256_file(package_dir / "manifest.json"),
        "lock_manifest_hash_mismatch",
    )
    _error(
        errors,
        _mapping(lock.get("artifact_hashes")) == manifest_files,
        "lock_artifact_hash_set_mismatch",
    )

    for record_name, record in (("manifest", manifest), ("lock", lock), ("contract", contract)):
        parents = {
            str(row.get("path")): str(row.get("sha256"))
            for row in record.get("parent_bindings", [])
        }
        _error(errors, parents == PARENT_HASHES, f"parent_binding_set_mismatch:{record_name}")
        _error(errors, record.get("status") == STATUS, f"status_mismatch:{record_name}")
        _error(errors, record.get("next_gate") == NEXT_GATE, f"next_gate_mismatch:{record_name}")
        _error(
            errors,
            _mapping(record.get("authority_boundary")) == EXPECTED_AUTHORITY_BOUNDARY,
            f"authority_boundary_mismatch:{record_name}",
        )
    _error(errors, state.get("status") == STATUS, "status_mismatch:state")
    _error(errors, state.get("next_gate") == NEXT_GATE, "next_gate_mismatch:state")
    _error(
        errors,
        _mapping(state.get("authority_boundary")) == EXPECTED_AUTHORITY_BOUNDARY,
        "authority_boundary_mismatch:state",
    )
    for record_name, record in (("manifest", manifest), ("lock", lock), ("state", state)):
        _error(
            errors,
            _mapping(record.get("counts")) == EXPECTED_COUNTS,
            f"counts_mismatch:{record_name}",
        )

    sources = _jsonl(package_dir / "source-bindings.jsonl")
    _error(errors, tuple(row.get("source_id") for row in sources) == SOURCE_IDS, "source_id_sequence_mismatch")
    source_by_id = {str(row.get("source_id")): row for row in sources}
    artifacts: dict[tuple[str, str], dict[str, Any]] = {}
    artifact_count = 0
    for source in sources:
        source_id = str(source.get("source_id"))
        _error(errors, source.get("authority") == "NO_AUTHORITY", f"source_authority_promotion:{source_id}")
        if source_id.startswith("INT-SS-") and source_id not in {"INT-SS-TECH-02"}:
            _error(
                errors,
                source.get("canonicality") == "NONCANONICAL_EXECUTION_ARTIFACT_HASH_BOUND",
                f"execution_artifact_canonicality_promotion:{source_id}",
            )
        for artifact in source.get("artifacts", []):
            artifact_count += 1
            key = (source_id, str(artifact.get("artifact_key")))
            _error(errors, key not in artifacts, f"duplicate_artifact_key:{source_id}:{key[1]}")
            artifacts[key] = artifact
            path = Path(str(artifact.get("path")))
            _error(errors, path.is_absolute(), f"artifact_path_not_absolute:{source_id}:{key[1]}")
            _error(errors, path.is_file(), f"missing_source_artifact:{source_id}:{key[1]}")
            if path.is_file():
                _error(
                    errors,
                    sha256_file(path) == artifact.get("sha256"),
                    f"source_artifact_hash_mismatch:{source_id}:{key[1]}",
                )
    _error(errors, artifact_count == 18, "bound_artifact_count_mismatch")

    passages = _jsonl(package_dir / "exact-passages.jsonl")
    expected_passage_ids = [f"PASS-CE-REC-0.1-{index:03d}" for index in range(1, 41)]
    _error(errors, [row.get("passage_id") for row in passages] == expected_passage_ids, "passage_id_sequence_mismatch")
    passage_by_id = {str(row.get("passage_id")): row for row in passages}
    for row in passages:
        passage_id = str(row.get("passage_id"))
        source_id = str(row.get("source_id"))
        artifact_key = str(row.get("artifact_key"))
        artifact = artifacts.get((source_id, artifact_key), {})
        source_path = Path(str(artifact.get("path", "/nonexistent")))
        start = int(row.get("line_start", 0))
        end = int(row.get("line_end", 0))
        lines = source_path.read_text(encoding="utf-8").splitlines() if source_path.is_file() else []
        expected_text = "\n".join(lines[start - 1:end]) if 1 <= start <= end <= len(lines) else ""
        _error(errors, source_id in source_by_id, f"passage_unknown_source:{passage_id}")
        _error(errors, bool(artifact), f"passage_unknown_artifact:{passage_id}")
        _error(errors, row.get("source_path") == artifact.get("path"), f"passage_path_mismatch:{passage_id}")
        _error(errors, row.get("source_sha256") == artifact.get("sha256"), f"passage_source_hash_mismatch:{passage_id}")
        _error(errors, row.get("text") == expected_text, f"passage_locator_mismatch:{passage_id}")
        _error(
            errors,
            row.get("text_sha256") == hashlib.sha256(expected_text.encode("utf-8")).hexdigest(),
            f"passage_text_hash_mismatch:{passage_id}",
        )
        _error(errors, bool(row.get("candidate_node_ids")), f"passage_without_node_route:{passage_id}")
        _error(
            errors,
            row.get("passage_status") == "EXACT_INTERNAL_PASSAGE_NOT_ADJUDICATED",
            f"passage_adjudication_detected:{passage_id}",
        )
        _error(
            errors,
            row.get("support_status") == "INTERNAL_SOURCE_ONLY_EXTERNAL_SUPPORT_NOT_APPRAISED",
            f"passage_support_promotion:{passage_id}",
        )
        _error(errors, row.get("warrant_status") == "NO_WARRANT", f"passage_warrant:{passage_id}")
        _error(errors, row.get("score_effect") == "NONE", f"passage_score_effect:{passage_id}")

    taxonomy = _jsonl(package_dir / "equivalence-taxonomy.jsonl")
    _error(errors, [row.get("equivalence_id") for row in taxonomy] == [f"CE-TAX-{index:02d}" for index in range(1, 10)], "taxonomy_id_sequence_mismatch")
    _error(errors, tuple(row.get("label") for row in taxonomy) == TAXONOMY_LABELS, "taxonomy_label_mismatch")
    for row in taxonomy:
        taxonomy_id = str(row.get("equivalence_id"))
        _error(
            errors,
            row.get("status") == "CANDIDATE_TAXONOMY_INTERNAL_ADJUDICATION_REQUIRED",
            f"taxonomy_adjudication_detected:{taxonomy_id}",
        )
        _error(errors, bool(row.get("do_not_conflate_with")), f"taxonomy_conflation_guard_missing:{taxonomy_id}")
        _error(
            errors,
            all(passage_id in passage_by_id for passage_id in row.get("passage_ids", [])),
            f"taxonomy_unknown_passage:{taxonomy_id}",
        )

    citations = _jsonl(package_dir / "inherited-citations.jsonl")
    _error(errors, [row.get("citation_id") for row in citations] == [f"CIT-CE-{index:03d}" for index in range(1, 21)], "citation_id_sequence_mismatch")
    for row in citations:
        citation_id = str(row.get("citation_id"))
        _error(errors, row.get("source_id") in source_by_id, f"citation_unknown_source:{citation_id}")
        _error(errors, all(passage_id in passage_by_id for passage_id in row.get("passage_ids", [])), f"citation_unknown_passage:{citation_id}")
        _error(errors, row.get("inheritance_status") == "INHERITED_FROM_INTERNAL_SOURCE", f"citation_inheritance_mismatch:{citation_id}")
        _error(errors, row.get("identity_verification_status") == "NOT_REVERIFIED_IN_THIS_SLICE", f"citation_identity_promotion:{citation_id}")
        _error(errors, row.get("external_full_text_appraisal_status") == "NOT_APPRAISED", f"citation_appraisal_detected:{citation_id}")
        _error(errors, row.get("claim_fit_status") == "NOT_APPRAISED", f"citation_claim_fit_detected:{citation_id}")
        _error(errors, row.get("selection_status") == "READING_LIST_CANDIDATE_NOT_SELECTED_AS_SUPPORT", f"citation_support_promotion:{citation_id}")
        _error(errors, row.get("warrant_status") == "NO_WARRANT", f"citation_warrant:{citation_id}")
        _error(errors, row.get("score_effect") == "NONE", f"citation_score_effect:{citation_id}")

    routes = _jsonl(package_dir / "candidate-node-routes.jsonl")
    _error(errors, tuple(row.get("node_id") for row in routes) == ROUTED_NODE_IDS, "route_node_sequence_mismatch")
    for row in routes:
        node_id = str(row.get("node_id"))
        _error(errors, all(passage_id in passage_by_id for passage_id in row.get("passage_ids", [])), f"route_unknown_passage:{node_id}")
        _error(errors, row.get("routing_status") == "CANDIDATE_NOT_ADJUDICATED", f"route_adjudication_detected:{node_id}")
        _error(errors, row.get("edge_status") == "NO_TYPED_EDGE", f"route_edge_promotion:{node_id}")
        _error(errors, row.get("warrant_status") == "NO_WARRANT", f"route_warrant:{node_id}")
        _error(errors, row.get("score_effect") == "NONE", f"route_score_effect:{node_id}")

    unresolved = _jsonl(package_dir / "unresolved-items.jsonl")
    observed_unresolved = {
        str(row.get("unresolved_id")): str(row.get("resolution_status")) for row in unresolved
    }
    _error(errors, observed_unresolved == UNRESOLVED_STATUSES, "unresolved_status_set_mismatch")
    for row in unresolved:
        unresolved_id = str(row.get("unresolved_id"))
        _error(errors, all(passage_id in passage_by_id for passage_id in row.get("passage_ids", [])), f"unresolved_unknown_passage:{unresolved_id}")
        _error(errors, row.get("score_effect") == "NONE", f"unresolved_score_effect:{unresolved_id}")
    first_unresolved = next((row for row in unresolved if row.get("unresolved_id") == "UNRES-CE-001"), {})
    _error(errors, first_unresolved.get("subject") == "BIB-INT-CHOR-0.1-011", "wolfram_placeholder_subject_mismatch")
    _error(errors, state.get("wolfram_placeholder_status") == "PARTIALLY_NARROWED_NOT_RESOLVED", "wolfram_placeholder_closed")
    _error(errors, state.get("subalgebra_term_status") == "EXACT_TERM_NOT_FOUND_EQUIVALENCE_GROUPOID_SUBSTRUCTURE_FOUND", "subalgebra_term_promoted")

    bibtex = (package_dir / "inherited-bibliography.bib").read_text(encoding="utf-8")
    _error(errors, bibtex.count("@") == 20, "bibtex_entry_count_mismatch")
    _error(errors, "subsequent work" not in bibtex.lower(), "unresolved_wolfram_placeholder_inserted_into_bibtex")

    valid = not errors
    return {
        "valid": valid,
        "status": STATUS if valid else "INVALID_COMPUTATIONAL_EQUIVALENCE_RECOVERY",
        "errors": errors,
        "logical_internal_sources": len(sources),
        "bound_source_artifacts": artifact_count,
        "exact_internal_passages": len(passages),
        "equivalence_taxonomy_entries": len(taxonomy),
        "inherited_citations": len(citations),
        "candidate_node_routes": len(routes),
        "unresolved_items": len(unresolved),
        "next_gate": NEXT_GATE,
    }

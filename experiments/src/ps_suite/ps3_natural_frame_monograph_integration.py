"""Validate the reviewed PS-3 natural-frame monograph method addendum."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

from ps_suite.ps3_natural_frame_capture_provenance_v02 import (
    validate_specification,
)
from ps_suite.ps3_natural_frame_monograph_review import assess_review_decision

INTEGRATION_STATUS = "METHOD_ADDENDUM_ADOPTED_NO_WARRANT_CHANGE"
PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-monograph-method-addendum-v0.1"
)
SPEC_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-capture-provenance-spec-v0.2"
)
DECISION_PATH = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-monograph-review-decision-v0.1/decision-record.json"
)
EXPECTED_LOCK_SHA256 = (
    "6a76133cdb3c8ca90d29c79448619319a87a2a029d6f528fdf12ae1fed634c5d"
)
EXPECTED_PARENT_BINDINGS = {
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-monograph-review-decision-v0.1/decision-record.json": "e5a6cd579ab5f3d0ed9d4c0b44c34b690aa4b024b9f6fe3e3fd6b9b04cdde122",
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-monograph-review-decision-v0.1/decision.lock.json": "79a5ba607195a01b3509a69b93ce7df86bb128a5d440e67de8e72c51c6d7e748",
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-monograph-review-decision-v0.1/manifest.json": "149f3fc0f3c8b64fc9c41d25d8e69a6a39d27a90940ddfe4bf606ca1f607f138",
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-capture-provenance-spec-v0.2/capture-contract.json": "ab182bb3b3228d2e6689d1eeb19044fcc4ac637c76486a571e5419d4f2bf24ee",
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-capture-provenance-spec-v0.2/case-packet.schema.json": "58c0156ca6d40ab68cbcba81e4fbe397202fcc06686aa1e80cfc9b47c23912c3",
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-capture-provenance-spec-v0.2/capture.lock.json": "979560ab9e2cf50812de031993f88dd34ffe441533d8bd5ead7134b7985d8273",
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-capture-provenance-spec-v0.2/manifest.json": "af7942b1f7b669ad2135c9805c103c48cd8726f2d90135826b88a4da6971fe2d",
    "projects/structural-observability-theory/research-monograph/epistemic-array-evidence-seed-v0.2/artifacts/claim-graph-spine-data.json": "db8e62055a0a7802c37b525be3bc82e97536789fa6b316c61fa9b631e4aa3479",
    "projects/structural-observability-theory/research-monograph/README.md": "6ed17fcafe64a4f8bf94b0d779bc12dd7982556916b183f7dc799d2ed4e976e8",
}
EXPECTED_ADDENDUM_HASHES = {
    "README.md": "3707fb0ee1b04170f0c600d9f7b5872dafc68e3917b64349bb3b436858146ca3",
    "natural-frame-empirical-qualification.md": "6ce1210c6d0eb2b0734e5ba5117eda2b2862f8e8ddf588a2cde4c66df8824bee",
    "node-integration.json": "d3b4a5ad8d7c1810dedb75e1a7822a8c1ad586ff4cde3c842a06ef61133e00fe",
    "citation-gap-register.jsonl": "f319d6d73a6f73903542cdd06cd450a766b1dd1e0600c03122ad1321fefce284",
    "fault-findings.jsonl": "7533e77966c3c6cf5db037b9ed4140df325bc52b70652023a14a076d0edcb757",
    "resolution-events.jsonl": "95cc907408213822a32b7243ae052f4f7e2e0450840321d366d05dfe490def4b",
}
REQUIRED_PACKAGE_FILES = {
    *EXPECTED_ADDENDUM_HASHES,
    "integration.lock.json",
    "manifest.json",
}
EXPECTED_NODE_IDS = {
    "PS-3",
    "PSH-1",
    "OBS-2",
    "OBS-3",
    "OBS-4",
    "OBS-6",
    "CMP-1",
    "REF-1",
    "REF-3",
    "REF-10",
    "PRJ-1",
    "DUAL-1",
}
EXPECTED_GAP_IDS = {f"NF-METHOD-GAP-{number:02d}" for number in range(1, 9)}
PROHIBITED_PACKAGE_PATHS = {
    "bibliography.bib",
    "external-source-warrants.jsonl",
    "real-case-packet.json",
    "result-summary.json",
    "publication-receipt.json",
    "source-shortlist.csv",
    "outreach-draft.md",
    "data",
    "dataset",
}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _load_object(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"expected JSON object: {path}")
    return value


def _jsonl_objects(path: Path) -> list[dict[str, Any]]:
    values: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            value = json.loads(line)
            if not isinstance(value, dict):
                raise ValueError(f"expected JSON object line: {path}")
            values.append(value)
    return values


def _mapping(value: Any) -> Mapping[str, Any]:
    return value if isinstance(value, Mapping) else {}


def _error(errors: list[str], condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def _manifest_path(relative_path: str, package_dir: Path, repo_root: Path) -> Path:
    path = Path(relative_path)
    try:
        package_child = path.relative_to(PACKAGE_RELATIVE)
    except ValueError:
        return repo_root / path
    return package_dir / package_child


def _declared_parent_bindings(lock: Mapping[str, Any]) -> dict[str, str]:
    bindings: dict[str, str] = {}
    for item in _mapping(lock.get("parent_bindings")).values():
        binding = _mapping(item)
        bindings[str(binding.get("path"))] = str(binding.get("sha256"))
    return bindings


def validate_monograph_addendum(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate adoption integrity without granting scientific authority."""

    errors: list[str] = []
    missing = sorted(name for name in REQUIRED_PACKAGE_FILES if not (package_dir / name).is_file())
    if missing:
        return {
            "valid": False,
            "errors": [f"missing_package_file:{name}" for name in missing],
            "status": "INVALID_METHOD_ADDENDUM",
            "node_warrant_changed": False,
            "fault_status": "OPEN_BLOCKING",
        }

    lock = _load_object(package_dir / "integration.lock.json")
    manifest = _load_object(package_dir / "manifest.json")
    node_integration = _load_object(package_dir / "node-integration.json")
    gaps = _jsonl_objects(package_dir / "citation-gap-register.jsonl")
    findings = _jsonl_objects(package_dir / "fault-findings.jsonl")
    events = _jsonl_objects(package_dir / "resolution-events.jsonl")
    method_text = (package_dir / "natural-frame-empirical-qualification.md").read_text(
        encoding="utf-8"
    )

    _error(
        errors,
        sha256_file(package_dir / "integration.lock.json") == EXPECTED_LOCK_SHA256,
        "unexpected_integration_lock_hash",
    )
    _error(
        errors,
        lock.get("status") == INTEGRATION_STATUS
        and lock.get("method_addendum_adopted") is True
        and lock.get("monograph_index_updated") is False
        and lock.get("canonical_full_manuscript_source_present") is False
        and lock.get("canonical_full_manuscript_edited") is False
        and lock.get("claim_graph_seed_modified") is False
        and lock.get("node_warrant_changed") is False
        and lock.get("external_source_warrant_added") is False
        and lock.get("publication_authorized") is False
        and lock.get("fault_status") == "OPEN_BLOCKING",
        "integration_lock_boundary_mismatch",
    )

    declared_parents = _declared_parent_bindings(lock)
    _error(errors, declared_parents == EXPECTED_PARENT_BINDINGS, "parent_binding_set_mismatch")
    for relative_path, expected_sha256 in EXPECTED_PARENT_BINDINGS.items():
        path = repo_root / relative_path
        _error(errors, path.is_file(), f"missing_parent_binding:{relative_path}")
        if path.is_file():
            _error(
                errors,
                sha256_file(path) == expected_sha256,
                f"parent_binding_hash_mismatch:{relative_path}",
            )

    declared_addendum = {
        str(name): str(value)
        for name, value in _mapping(lock.get("addendum_files_sha256")).items()
    }
    _error(errors, declared_addendum == EXPECTED_ADDENDUM_HASHES, "addendum_lock_set_mismatch")
    for name, expected_sha256 in EXPECTED_ADDENDUM_HASHES.items():
        _error(
            errors,
            sha256_file(package_dir / name) == expected_sha256,
            f"locked_addendum_hash_mismatch:{name}",
        )

    decision = _load_object(repo_root / DECISION_PATH)
    decision_assessment = assess_review_decision(decision)
    revised_items = [
        item
        for item in decision.get("review_items", [])
        if isinstance(item, Mapping) and item.get("disposition") == "REVISE"
    ]
    _error(
        errors,
        decision_assessment.get("status") == "REVISE_PROPOSED_MONOGRAPH_INTEGRATION"
        and len(revised_items) == 5
        and all(item.get("change_requests") for item in revised_items),
        "accepted_review_decision_mismatch",
    )

    capture_validation = validate_specification(repo_root / SPEC_RELATIVE, repo_root)
    _error(errors, capture_validation.get("valid") is True, "reviewed_capture_spec_invalid")

    required_method_phrases = (
        "source_recorded_at",
        "captured_for_research_at",
        "admissible correspondence",
        "bind its uncertainty record by sha-256",
        "semantic-overlap assessment",
        "immutable independence receipt",
        "adjudicator count",
        "numeric agreement thresholds belong to the later preregistration",
        "selected action must appear in both",
        "automation actors",
        "ten mandatory core resource dimensions",
        "domain-specific resource dimensions may be added",
        "parity tolerances must be fixed prospectively before evaluation",
        "eligibleforpreregistrationbinding",
        "does not establish natural-frame, superiority, external",
        "open_blocking",
    )
    method_lower = " ".join(method_text.lower().split())
    for phrase in required_method_phrases:
        _error(errors, phrase in method_lower, f"accepted_revision_missing:{phrase}")

    continuity = [
        _mapping(item) for item in node_integration.get("node_continuity", [])
    ]
    _error(
        errors,
        node_integration.get("status") == INTEGRATION_STATUS
        and node_integration.get("primary_node") == "PS-3"
        and {str(item.get("node_id")) for item in continuity} == EXPECTED_NODE_IDS
        and node_integration.get("warrant_changes") == []
        and node_integration.get("external_source_warrants_added") == []
        and _mapping(node_integration.get("fault_disposition")).get("status")
        == "OPEN_BLOCKING",
        "node_integration_boundary_mismatch",
    )

    _error(
        errors,
        len(gaps) == 8
        and {str(item.get("gap_id")) for item in gaps} == EXPECTED_GAP_IDS
        and all(
            item.get("status") == "NO_WARRANT_PENDING_PRIMARY_SOURCE_APPRAISAL"
            and item.get("source_count_granted") == 0
            for item in gaps
        ),
        "citation_gap_register_mismatch",
    )
    _error(
        errors,
        len(findings) == 1
        and findings[0].get("finding_id") == "PS3-FINDING-NATURAL-FRAME-07"
        and findings[0].get("status") == "OPEN_BLOCKING",
        "fault_finding_mismatch",
    )
    _error(
        errors,
        len(events) == 1
        and events[0].get("finding_id") == "PS3-FINDING-NATURAL-FRAME-07"
        and events[0].get("prior_status") == "OPEN_BLOCKING"
        and events[0].get("new_status") == "OPEN_BLOCKING",
        "resolution_event_mismatch",
    )

    for name in PROHIBITED_PACKAGE_PATHS:
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")

    manifest_files = {
        str(item.get("path")): str(item.get("sha256"))
        for item in manifest.get("files", [])
        if isinstance(item, Mapping)
    }
    expected_manifest_paths = {
        "experiments/scripts/validate_ps3_natural_frame_monograph_integration.py",
        "experiments/src/ps_suite/ps3_natural_frame_monograph_integration.py",
        "experiments/tests/test_ps3_natural_frame_monograph_integration.py",
        *(f"{PACKAGE_RELATIVE}/{name}" for name in REQUIRED_PACKAGE_FILES if name != "manifest.json"),
    }
    _error(
        errors,
        manifest.get("artifact") == "ps3-natural-frame-monograph-method-addendum-manifest-v0.1"
        and manifest.get("status") == INTEGRATION_STATUS,
        "manifest_identity_mismatch",
    )
    _error(errors, set(manifest_files) == expected_manifest_paths, "manifest_file_set_mismatch")
    for relative_path, expected_sha256 in manifest_files.items():
        path = _manifest_path(relative_path, package_dir, repo_root)
        _error(errors, path.is_file(), f"missing_manifest_file:{relative_path}")
        if path.is_file():
            _error(
                errors,
                sha256_file(path) == expected_sha256,
                f"manifest_hash_mismatch:{relative_path}",
            )

    valid = not errors
    return {
        "valid": valid,
        "errors": sorted(set(errors)),
        "status": INTEGRATION_STATUS if valid else "INVALID_METHOD_ADDENDUM",
        "accepted_revision_count": 5,
        "node_continuity_count": len(continuity),
        "unfilled_external_methods_gap_count": len(gaps),
        "method_addendum_adopted": valid,
        "monograph_index_updated": False,
        "canonical_full_manuscript_edited": False,
        "claim_graph_seed_modified": False,
        "node_warrant_changed": False,
        "external_source_warrant_added": False,
        "publication_authorized": False,
        "source_matching_authorized": False,
        "data_access_authorized": False,
        "execution_authorized": False,
        "scientific_result_created": False,
        "fault_status": "OPEN_BLOCKING",
        "next_external_gate": (
            "SEPARATE_SOURCE_MATCHING_DESIGN_REVIEW"
            if valid
            else "REPAIR_MONOGRAPH_METHOD_ADDENDUM"
        ),
    }

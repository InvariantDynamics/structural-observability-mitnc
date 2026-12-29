"""Validate the accepted REF-5 / REF-8 node-warrant and brittleness decision."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

from ps_suite.critical_band_ref58_node_warrant_brittleness_review import (
    assess_ref58_node_warrant_brittleness_review_decision,
    validate_ref58_node_warrant_brittleness_review_package,
)
from ps_suite.critical_band_ref58_typed_edge_proposals import sha256_file


DECISION_STATUS = (
    "REF58_NODE_WARRANT_BRITTLENESS_REVIEW_ACCEPTED_INTEGRATION_NOT_EXECUTED"
)
NEXT_GATE = "BUILD_REF58_NODE_STATUS_AND_BRITTLENESS_INTEGRATION_OVERLAY"
PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-node-warrant-brittleness-review-decision-ref-5-ref-8-v0.1"
)
REVIEW_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-node-warrant-brittleness-review-ref-5-ref-8-v0.1"
)
EXPECTED_PARENT_BINDINGS = {
    "review_contract_sha256": "1acefc32a0ec8992465ad34ebded03af3a3ade2748a80216d8ab6986ce7ffab4",
    "review_lock_sha256": "88355578a8c6c71464e2a7dd437eb03fe9a892d5829175cb659e51a5dd306d08",
    "review_manifest_sha256": "1e1639c0cbd32d0dcb636146c337a13dd0701962d617cd4740a53ce9aacbaa5f",
    "decision_schema_sha256": "5763e43ddf74a3c44f378e0dc1f6986628bbcf56e0fac86c34b806eaa53e09a9",
    "decision_template_sha256": "f2ca1f3db04215835d6168c572c41c0569c08c90e8ef6933af18579071e15205",
    "node_warrant_review_register_sha256": "46f4945a5212604b99b5b11a77aee67ab1b727226579b90b699ed9fecce082db",
    "brittleness_proposals_sha256": "1ae52338ad23503238d8f285c862df951f704604c93827774d40259aca9fa564",
    "review_checklist_sha256": "232aca3dc824e2a042d06c8206b8b7f4f24b698c404bf1904403dfc0acf368d7",
    "review_state_sha256": "59568011cdb7fa4c82950432267ddd915a56c3d4b7ec9f383acf8f1059d8cb0d",
    "fault_routing_readback_sha256": "2cf0c59e88e3d478f0c64d9e9c4d47f8d0489897bf1f94b7dfd1fc442239641c",
}
PARENT_FILES = {
    "review_contract_sha256": "review-contract.json",
    "review_lock_sha256": "review.lock.json",
    "review_manifest_sha256": "manifest.json",
    "decision_schema_sha256": "decision-record.schema.json",
    "decision_template_sha256": "decision-record.template.json",
    "node_warrant_review_register_sha256": "node-warrant-review-register.jsonl",
    "brittleness_proposals_sha256": "brittleness-recalculation-proposals.jsonl",
    "review_checklist_sha256": "review-checklist.md",
    "review_state_sha256": "review-state.json",
    "fault_routing_readback_sha256": "fault-routing-readback.jsonl",
}
EXPECTED_DECISION_HASHES = {
    "README.md": "e2aa3945921bbd28c1fcd9da27030717cd9626a303c0bfbab9f5f0f9fba430d9",
    "reviewer-instruction.md": "3374eeb7bbeafdf8998eb78c0116ed51eb4ec7cd3d6a91b834332dbc97f214af",
    "decision-record.json": "09c7a6373d7727607c374a597311798de0205cb95a0f741aa196b6293ea8b02c",
}
LOCK_SHA256 = "4904034aa002fb78ccbec6ed5361260b36f759e0a4f4ccccede479a5c5c14d84"
REVIEW_IDS = {f"REF58-NWB-REV-{number:02d}" for number in range(1, 14)}
CLAIM_REVIEW_IDS = {f"REF58-NWB-REV-{number:02d}" for number in range(1, 10)}
NODE_REVIEW_IDS = {"REF58-NWB-REV-10", "REF58-NWB-REV-11"}
BRITTLENESS_REVIEW_IDS = {"REF58-NWB-REV-12", "REF58-NWB-REV-13"}
EXPECTED_FAULT_STATUSES = {"F04": "In Review", "F18": "Backlog", "F33": "Backlog"}
EXPECTED_SCORES = {
    "REF58-NWB-REV-12": ("REF-5", 97, "Critical", 27, "Medium", -70),
    "REF58-NWB-REV-13": ("REF-8", 92, "Critical", 25, "Medium", -67),
}
EXPECTED_MANIFEST_PATHS = {
    "experiments/src/ps_suite/critical_band_ref58_node_warrant_brittleness_review_decision.py",
    "experiments/scripts/validate_critical_band_ref58_node_warrant_brittleness_review_decision.py",
    "experiments/tests/test_critical_band_ref58_node_warrant_brittleness_review_decision.py",
    *{f"{PACKAGE_RELATIVE}/{name}" for name in EXPECTED_DECISION_HASHES},
    f"{PACKAGE_RELATIVE}/decision.lock.json",
}
PROHIBITED_PATHS = {
    "external-source-warrants.jsonl",
    "standalone-claim-warrants.jsonl",
    "claim-warrant-status.jsonl",
    "node-warrants.jsonl",
    "node-warrant-status.jsonl",
    "node-brittleness-overlay.jsonl",
    "brittleness-recalculation.json",
    "fault-status-changes.jsonl",
    "fault-closure.json",
    "claim-graph-mutation.json",
    "array-seed-mutation.json",
    "monograph-patch.md",
    "publication-package.json",
    "commit-receipt.json",
    "push-receipt.json",
}


def _object(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"expected object: {path}")
    return value


def _jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            value = json.loads(line)
            if not isinstance(value, dict):
                raise ValueError(f"expected object line: {path}")
            rows.append(value)
    return rows


def _mapping(value: Any) -> Mapping[str, Any]:
    return value if isinstance(value, Mapping) else {}


def _sequence(value: Any) -> list[Any]:
    return list(value) if isinstance(value, list) else []


def _error(errors: list[str], condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def validate_ref58_node_warrant_brittleness_review_decision_package(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate all thirteen acceptances without applying their proposals."""

    errors: list[str] = []
    required = set(EXPECTED_DECISION_HASHES) | {"decision.lock.json", "manifest.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    if errors:
        return {
            "valid": False,
            "status": "INVALID_REF58_NODE_WARRANT_BRITTLENESS_REVIEW_DECISION",
            "errors": errors,
        }

    review_package = repo_root / REVIEW_PACKAGE_RELATIVE
    parent_result = validate_ref58_node_warrant_brittleness_review_package(
        review_package, repo_root
    )
    _error(
        errors,
        parent_result.get("valid") is True
        and parent_result.get("claim_review_count") == 9
        and parent_result.get("node_review_count") == 2
        and parent_result.get("brittleness_review_count") == 2
        and parent_result.get("pending_review_item_count") == 13
        and parent_result.get("standalone_claim_warrant_change_count") == 0
        and parent_result.get("node_warrant_change_count") == 0
        and parent_result.get("brittleness_recalculated") is False,
        "parent_review_invalid",
    )

    lock = _object(package_dir / "decision.lock.json")
    decision = _object(package_dir / "decision-record.json")
    manifest = _object(package_dir / "manifest.json")
    schema = _object(review_package / "decision-record.schema.json")
    register = _jsonl(review_package / "node-warrant-review-register.jsonl")
    proposals = _jsonl(review_package / "brittleness-recalculation-proposals.jsonl")

    for name, expected in EXPECTED_DECISION_HASHES.items():
        _error(
            errors,
            sha256_file(package_dir / name) == expected,
            f"locked_decision_file_hash_mismatch:{name}",
        )
    _error(
        errors,
        sha256_file(package_dir / "decision.lock.json") == LOCK_SHA256,
        "unexpected_decision_lock_hash",
    )
    _error(
        errors,
        _mapping(lock.get("files_sha256")) == EXPECTED_DECISION_HASHES,
        "lock_decision_hash_roster_mismatch",
    )

    parent_bindings = _mapping(lock.get("parent_bindings"))
    _error(
        errors,
        parent_bindings == EXPECTED_PARENT_BINDINGS,
        "parent_binding_roster_mismatch",
    )
    for key, expected in EXPECTED_PARENT_BINDINGS.items():
        path = review_package / PARENT_FILES[key]
        _error(errors, path.is_file(), f"missing_parent_binding:{PARENT_FILES[key]}")
        if path.is_file():
            _error(
                errors,
                sha256_file(path) == expected,
                f"parent_binding_hash_mismatch:{PARENT_FILES[key]}",
            )

    try:
        Draft202012Validator.check_schema(schema)
    except Exception:
        errors.append("invalid_decision_schema")
    schema_errors = list(
        Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(
            decision
        )
    )
    _error(errors, not schema_errors, "decision_record_schema_invalid")
    assessment = assess_ref58_node_warrant_brittleness_review_decision(decision)
    _error(
        errors,
        assessment.get("status")
        == "ACCEPT_REF58_NODE_WARRANT_BRITTLENESS_REVIEW"
        and assessment.get("review_completed") is True
        and assessment.get("eligible_for_separate_integration") is True
        and assessment.get("external_source_warrant_changed") is False
        and assessment.get("standalone_claim_warrant_changed") is False
        and assessment.get("node_warrant_changed") is False
        and assessment.get("brittleness_recalculated") is False
        and assessment.get("fault_statuses_changed") is False
        and assessment.get("faults_closed") is False,
        "decision_assessment_mismatch",
    )

    decisions = {
        str(_mapping(item).get("id")): _mapping(item)
        for item in _sequence(decision.get("review_items"))
    }
    recommendations = {
        str(item.get("review_item_id")): item for item in [*register, *proposals]
    }
    _error(
        errors,
        len(decisions) == 13
        and set(decisions) == REVIEW_IDS
        and set(recommendations) == REVIEW_IDS,
        "review_item_identity_roster_mismatch",
    )
    for review_id in sorted(REVIEW_IDS):
        proposal = _mapping(recommendations.get(review_id))
        item = _mapping(decisions.get(review_id))
        _error(
            errors,
            proposal.get("recommended_human_disposition") == "ACCEPT_PROPOSED"
            and item.get("disposition") == "ACCEPT_PROPOSED"
            and bool(item.get("notes"))
            and not item.get("change_requests"),
            f"accepted_review_item_mismatch:{review_id}",
        )

    claim_rows = [
        item
        for item in register
        if item.get("review_item_id") in CLAIM_REVIEW_IDS
    ]
    node_rows = [
        item for item in register if item.get("review_item_id") in NODE_REVIEW_IDS
    ]
    _error(
        errors,
        len(claim_rows) == 9
        and all(item.get("review_item_type") == "STANDALONE_CLAIM_WARRANT" for item in claim_rows)
        and all(str(item.get("proposed_outcome", "")).startswith("WITHHOLD_") for item in claim_rows)
        and all(item.get("standalone_claim_warrant_changed") is False for item in claim_rows),
        "accepted_claim_withholding_set_mismatch",
    )
    _error(
        errors,
        len(node_rows) == 2
        and {str(item.get("node_id")) for item in node_rows} == {"REF-5", "REF-8"}
        and all(item.get("review_item_type") == "NODE_WARRANT" for item in node_rows)
        and all(str(item.get("proposed_outcome", "")).startswith("WITHHOLD_") for item in node_rows)
        and all(item.get("node_warrant_changed") is False for item in node_rows),
        "accepted_node_withholding_set_mismatch",
    )
    ref8_node = next((item for item in node_rows if item.get("node_id") == "REF-8"), {})
    _error(
        errors,
        ref8_node.get("pra_expansion_resolved") is False,
        "pra_resolution_boundary_mismatch",
    )
    boundary_count = sum(
        int(item.get("boundary_edge_warrant_count", 0)) for item in claim_rows
    )
    _error(errors, boundary_count == 2, "non_positive_boundary_count_mismatch")

    proposal_map = {str(item.get("review_item_id")): item for item in proposals}
    _error(
        errors,
        set(proposal_map) == BRITTLENESS_REVIEW_IDS,
        "brittleness_proposal_roster_mismatch",
    )
    for review_id, expected in EXPECTED_SCORES.items():
        proposal = _mapping(proposal_map.get(review_id))
        node_id, raw_score, raw_band, proposed_score, proposed_band, change = expected
        _error(
            errors,
            proposal.get("node_id") == node_id
            and proposal.get("raw_score") == raw_score
            and proposal.get("raw_band") == raw_band
            and proposal.get("proposed_score") == proposed_score
            and proposal.get("proposed_band") == proposed_band
            and proposal.get("score_change") == change
            and proposal.get("score_modified") is False
            and proposal.get("warrant_status_modified") is False
            and "not truth" in str(proposal.get("interpretation_boundary")),
            f"accepted_brittleness_proposal_mismatch:{review_id}",
        )

    instruction = (package_dir / "reviewer-instruction.md").read_text(encoding="utf-8")
    attestation = _mapping(decision.get("attestation"))
    _error(
        errors,
        "> Approved" in instruction
        and "'Approved'" in str(attestation.get("reviewer_signature"))
        and all(
            value is True
            for key, value in attestation.items()
            if key != "reviewer_signature"
        ),
        "reviewer_instruction_or_attestation_mismatch",
    )

    _error(
        errors,
        lock.get("status") == DECISION_STATUS
        and lock.get("review_item_count") == 13
        and lock.get("accepted_item_count") == 13
        and lock.get("accepted_standalone_claim_withholding_count") == 9
        and lock.get("accepted_node_withholding_count") == 2
        and lock.get("accepted_brittleness_recalculation_count") == 2
        and lock.get("accepted_ref5_proposed_score") == 27
        and lock.get("accepted_ref8_proposed_score") == 25
        and lock.get("accepted_non_positive_boundary_count") == 2
        and lock.get("pra_expansion_resolved") is False
        and lock.get("overall_disposition")
        == "ACCEPT_REF58_NODE_WARRANT_BRITTLENESS_REVIEW"
        and lock.get("review_completed") is True
        and lock.get("eligible_for_separate_integration") is True
        and lock.get("external_source_warrant_change_count") == 0
        and lock.get("standalone_claim_warrant_change_count") == 0
        and lock.get("node_warrant_change_count") == 0
        and lock.get("brittleness_recalculated") is False
        and _mapping(lock.get("fault_statuses")) == EXPECTED_FAULT_STATUSES
        and lock.get("fault_statuses_changed") is False
        and lock.get("fault_closure_count") == 0
        and lock.get("claim_graph_seed_modified") is False
        and lock.get("base_array_seed_modified") is False
        and lock.get("monograph_edited") is False
        and lock.get("scientific_result_created") is False
        and lock.get("action_authority_granted") is False
        and lock.get("publication_authorized") is False
        and lock.get("commit_created") is False
        and lock.get("pushed") is False
        and lock.get("next_gate") == NEXT_GATE,
        "decision_lock_boundary_mismatch",
    )

    _error(
        errors,
        manifest.get("status") == DECISION_STATUS
        and manifest.get("next_gate") == NEXT_GATE,
        "manifest_gate_mismatch",
    )
    manifest_files = {
        str(_mapping(item).get("path")): str(_mapping(item).get("sha256"))
        for item in _sequence(manifest.get("files"))
    }
    _error(
        errors,
        set(manifest_files) == EXPECTED_MANIFEST_PATHS,
        "manifest_file_roster_mismatch",
    )
    for relative, expected in manifest_files.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_manifest_file:{relative}")
        if path.is_file():
            _error(
                errors,
                sha256_file(path) == expected,
                f"manifest_file_hash_mismatch:{relative}",
            )

    gate_result = _mapping(manifest.get("gate_result"))
    _error(
        errors,
        gate_result.get("review_item_count") == 13
        and gate_result.get("accepted_item_count") == 13
        and gate_result.get("accepted_standalone_claim_withholding_count") == 9
        and gate_result.get("accepted_node_withholding_count") == 2
        and gate_result.get("accepted_brittleness_recalculation_count") == 2
        and gate_result.get("accepted_ref5_proposed_score") == 27
        and gate_result.get("accepted_ref8_proposed_score") == 25
        and gate_result.get("review_completed") is True
        and gate_result.get("eligible_for_separate_integration") is True
        and gate_result.get("standalone_claim_warrant_change_count") == 0
        and gate_result.get("node_warrant_change_count") == 0
        and gate_result.get("brittleness_recalculated") is False
        and gate_result.get("fault_status_changes") == 0
        and gate_result.get("fault_closures") == 0
        and gate_result.get("next_gate") == NEXT_GATE,
        "manifest_gate_result_mismatch",
    )
    authority = _mapping(manifest.get("authority_boundary"))
    _error(
        errors,
        authority.get("edge_warrants_integrated_by_parent") is True
        and authority.get("human_node_warrant_review_completed") is True
        and all(
            value is False
            for key, value in authority.items()
            if key
            not in {
                "edge_warrants_integrated_by_parent",
                "human_node_warrant_review_completed",
            }
        ),
        "manifest_authority_boundary_mismatch",
    )

    for name in sorted(PROHIBITED_PATHS):
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")

    return {
        "valid": not errors,
        "status": (
            DECISION_STATUS
            if not errors
            else "INVALID_REF58_NODE_WARRANT_BRITTLENESS_REVIEW_DECISION"
        ),
        "errors": sorted(set(errors)),
        "review_item_count": len(decisions),
        "accepted_item_count": sum(
            item.get("disposition") == "ACCEPT_PROPOSED"
            for item in decisions.values()
        ),
        "accepted_standalone_claim_withholding_count": len(claim_rows),
        "accepted_node_withholding_count": len(node_rows),
        "accepted_brittleness_recalculation_count": len(proposal_map),
        "accepted_ref5_proposed_score": 27,
        "accepted_ref8_proposed_score": 25,
        "accepted_non_positive_boundary_count": boundary_count,
        "pra_expansion_resolved": False,
        "review_completed": assessment.get("review_completed") is True,
        "eligible_for_separate_integration": assessment.get(
            "eligible_for_separate_integration"
        )
        is True,
        "external_source_warrant_change_count": 0,
        "standalone_claim_warrant_change_count": 0,
        "node_warrant_change_count": 0,
        "brittleness_recalculated": False,
        "fault_statuses": EXPECTED_FAULT_STATUSES,
        "fault_status_changes": 0,
        "fault_closures": 0,
        "next_gate": NEXT_GATE,
    }

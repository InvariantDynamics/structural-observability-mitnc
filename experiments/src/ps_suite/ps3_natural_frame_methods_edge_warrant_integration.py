"""Validate bounded edge-warrant integration for PS-3 natural-frame methods."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

from ps_suite.ps3_natural_frame_methods_edge_warrant_review_decision import (
    validate_edge_warrant_review_decision_package,
)
from ps_suite.ps3_natural_frame_methods_typed_edge_integration import (
    validate_typed_edge_integration,
)
from ps_suite.ps3_natural_frame_methods_typed_edge_review import sha256_file

INTEGRATION_STATUS = "EDGE_WARRANTS_INTEGRATED_NODE_AND_BRITTLENESS_UNCHANGED"
PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-edge-warrant-integration-v0.1"
)
TYPED_EDGE_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-typed-edge-integration-v0.1"
)
REVIEW_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-edge-warrant-review-v0.1"
)
DECISION_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-edge-warrant-review-decision-v0.1"
)
EXPECTED_PARENT_BINDINGS = {
    f"{TYPED_EDGE_PACKAGE_RELATIVE}/manifest.json": "880f385a7d4db41437c8c5d5cfc51e4c5b528df77adb9b9d926c49d692d5fbab",
    f"{TYPED_EDGE_PACKAGE_RELATIVE}/integration.lock.json": "ed06bf8efca5699cb7903adde77563218ac0ec623e6f1c8e4db783f5317e4345",
    f"{TYPED_EDGE_PACKAGE_RELATIVE}/typed-edges.jsonl": "5e5fea6198cae4e12c7e1b036b1852f7f77e19a422808c4c35cc1ac8de532588",
    f"{REVIEW_PACKAGE_RELATIVE}/warrant-review-register.jsonl": "d30b9e7bd587c1cd2c32af4fc6bccccdba9566c41efc36a828bc8725f88e1aed",
    f"{DECISION_PACKAGE_RELATIVE}/manifest.json": "160093b0c94a1c5bcc19723d655c2f023687747ff3ac87669c3a838dd2ade3ed",
    f"{DECISION_PACKAGE_RELATIVE}/decision.lock.json": "686d55218e1546d86786a28a427b3761ce489307fe885574237d9560ac283b75",
    f"{DECISION_PACKAGE_RELATIVE}/decision-record.json": "a7f301bab523b1a0d07c69b31fd5d7086544b0599f055c01a33e0706846105d2",
}
EXPECTED_LOCK_PARENT_BINDINGS = {
    "typed_edge_manifest_sha256": "880f385a7d4db41437c8c5d5cfc51e4c5b528df77adb9b9d926c49d692d5fbab",
    "typed_edge_lock_sha256": "ed06bf8efca5699cb7903adde77563218ac0ec623e6f1c8e4db783f5317e4345",
    "typed_edges_sha256": "5e5fea6198cae4e12c7e1b036b1852f7f77e19a422808c4c35cc1ac8de532588",
    "warrant_review_register_sha256": "d30b9e7bd587c1cd2c32af4fc6bccccdba9566c41efc36a828bc8725f88e1aed",
    "review_decision_manifest_sha256": "160093b0c94a1c5bcc19723d655c2f023687747ff3ac87669c3a838dd2ade3ed",
    "review_decision_lock_sha256": "686d55218e1546d86786a28a427b3761ce489307fe885574237d9560ac283b75",
    "review_decision_record_sha256": "a7f301bab523b1a0d07c69b31fd5d7086544b0599f055c01a33e0706846105d2",
}
EXPECTED_INTEGRATION_HASHES = {
    "README.md": "3ef0b609ad2f9694566c42464be7748ec94b4204de75d7b4670744b175af43a2",
    "integration-contract.json": "eeb5736422c7d62bfd283c798fd61603bd844dbb0378bf9c0263680cecdc3f17",
    "edge-warrant.schema.json": "48591e7245dc094db1fe71d45cf6b3b44bcf3dc7c7590b40bb45e6700180bc46",
    "edge-warrants.jsonl": "fa9a66eba67c8013d2dfb04007ed5e1b26abe3ad32aec06706fea41c1a9ab616",
    "deferred-warrant-gaps.jsonl": "71819495f13d83b72a0bbfa3361ce112807885ce6e6003e03c0e10b958f256af",
    "claim-edge-warrant-summary.jsonl": "f0d281667813ea0157f59ba83550e229422c91358074ee5b1e432ab72c50a27f",
    "integration-state.json": "6e4ebd594bffe94bbc0a771767d77711926b16aa993d3c1ff421e336e6e8652a",
    "fault-findings.jsonl": "b27fdd21d4082ba49aa5f5579d2eda9ee000a0ec2bc2d375e72fcae2fe90e908",
    "resolution-events.jsonl": "2cd9730bab9cdcae0c8eb3e6e76a1e94992d2579feab72e8d665d72441dcea1e",
}
LOCK_SHA256 = "2cb26d12d8ecec6f8122ca841b9cfb79c7b72a5de5905174cbbee808a2f60947"
EXPECTED_EDGE_IDS = {
    "NF-TYPED-EDGE-0002",
    "NF-TYPED-EDGE-0003",
    "NF-TYPED-EDGE-0004",
    "NF-TYPED-EDGE-0005",
    "NF-TYPED-EDGE-0006",
    "NF-TYPED-EDGE-0007",
    "NF-TYPED-EDGE-0009",
    "NF-TYPED-EDGE-0010",
}
EXPECTED_REVIEW_IDS = {f"EWARRANT-REV-{number:02d}" for number in range(1, 9)}
EXPECTED_CLAIM_IDS = {f"NF-METHOD-CLAIM-R2-{number:02d}" for number in range(1, 6)}
EXPECTED_MANIFEST_PATHS = {
    "experiments/src/ps_suite/ps3_natural_frame_methods_edge_warrant_integration.py",
    "experiments/scripts/validate_ps3_natural_frame_methods_edge_warrant_integration.py",
    "experiments/tests/test_ps3_natural_frame_methods_edge_warrant_integration.py",
    *{f"{PACKAGE_RELATIVE}/{name}" for name in EXPECTED_INTEGRATION_HASHES},
    f"{PACKAGE_RELATIVE}/integration.lock.json",
}
PROHIBITED_PATHS = {
    "node-source-warrants.jsonl",
    "node-warrants.jsonl",
    "node-warrant-changes.jsonl",
    "brittleness-recalculation.json",
    "claim-graph-seed.jsonl",
    "base-array-seed.jsonl",
    "fault-closure.json",
    "publication-package.json",
}


def _object(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"expected JSON object: {path}")
    return value


def _jsonl(path: Path) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        value = json.loads(line)
        if not isinstance(value, dict):
            raise ValueError(f"expected JSON object line: {path}")
        records.append(value)
    return records


def _mapping(value: Any) -> Mapping[str, Any]:
    return value if isinstance(value, Mapping) else {}


def _sequence(value: Any) -> list[Any]:
    return list(value) if isinstance(value, list) else []


def _error(errors: list[str], condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def _manifest_path(relative: str, package_dir: Path, repo_root: Path) -> Path:
    path = Path(relative)
    try:
        child = path.relative_to(PACKAGE_RELATIVE)
    except ValueError:
        return repo_root / path
    return package_dir / child


def validate_edge_warrant_integration(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate exact edge warrants and fail closed on node-level promotion."""

    errors: list[str] = []
    required = set(EXPECTED_INTEGRATION_HASHES) | {"integration.lock.json", "manifest.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_package_file:{name}")
    if errors:
        return {
            "valid": False,
            "status": "INVALID_EDGE_WARRANT_INTEGRATION_PACKAGE",
            "errors": errors,
        }

    typed_package = repo_root / TYPED_EDGE_PACKAGE_RELATIVE
    review_package = repo_root / REVIEW_PACKAGE_RELATIVE
    decision_package = repo_root / DECISION_PACKAGE_RELATIVE
    typed_validation = validate_typed_edge_integration(typed_package, repo_root)
    decision_validation = validate_edge_warrant_review_decision_package(
        decision_package,
        repo_root,
    )
    _error(
        errors,
        typed_validation.get("valid") is True
        and typed_validation.get("typed_edge_count") == 8
        and typed_validation.get("external_source_warrant_count") == 0,
        "parent_typed_edge_integration_invalid",
    )
    _error(
        errors,
        decision_validation.get("valid") is True
        and decision_validation.get("accepted_item_count") == 8
        and decision_validation.get("eligible_for_separate_warrant_integration") is True
        and decision_validation.get("edge_warrant_count") == 0,
        "parent_warrant_review_decision_invalid",
    )

    contract = _object(package_dir / "integration-contract.json")
    schema = _object(package_dir / "edge-warrant.schema.json")
    state = _object(package_dir / "integration-state.json")
    lock = _object(package_dir / "integration.lock.json")
    manifest = _object(package_dir / "manifest.json")
    warrants = _jsonl(package_dir / "edge-warrants.jsonl")
    deferred = _jsonl(package_dir / "deferred-warrant-gaps.jsonl")
    summaries = _jsonl(package_dir / "claim-edge-warrant-summary.jsonl")
    findings = _jsonl(package_dir / "fault-findings.jsonl")
    events = _jsonl(package_dir / "resolution-events.jsonl")

    for name, expected in EXPECTED_INTEGRATION_HASHES.items():
        _error(
            errors,
            sha256_file(package_dir / name) == expected,
            f"locked_integration_file_hash_mismatch:{name}",
        )
    _error(
        errors,
        sha256_file(package_dir / "integration.lock.json") == LOCK_SHA256,
        "unexpected_integration_lock_hash",
    )
    _error(
        errors,
        _mapping(lock.get("integration_files_sha256")) == EXPECTED_INTEGRATION_HASHES,
        "lock_integration_hash_set_mismatch",
    )

    contract_parents = {
        str(_mapping(item).get("path")): str(_mapping(item).get("sha256"))
        for item in _sequence(contract.get("parent_bindings"))
    }
    _error(errors, contract_parents == EXPECTED_PARENT_BINDINGS, "parent_binding_set_mismatch")
    _error(
        errors,
        _mapping(lock.get("parent_bindings")) == EXPECTED_LOCK_PARENT_BINDINGS,
        "lock_parent_binding_set_mismatch",
    )
    for relative, expected in EXPECTED_PARENT_BINDINGS.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent_binding:{relative}")
        if path.is_file():
            _error(
                errors,
                sha256_file(path) == expected,
                f"parent_binding_hash_mismatch:{relative}",
            )

    schema_valid = True
    try:
        Draft202012Validator.check_schema(schema)
    except Exception:
        schema_valid = False
        errors.append("invalid_edge_warrant_schema")
    if schema_valid:
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        for record in warrants:
            _error(
                errors,
                not list(validator.iter_errors(record)),
                f"edge_warrant_schema_invalid:{record.get('warrant_id')}",
            )

    typed_edges = {
        str(item.get("edge_id")): item
        for item in _jsonl(typed_package / "typed-edges.jsonl")
    }
    proposals = {
        str(item.get("warrant_review_id")): item
        for item in _jsonl(review_package / "warrant-review-register.jsonl")
    }
    decisions = {
        str(_mapping(item).get("id")): _mapping(item)
        for item in _sequence(_object(decision_package / "decision-record.json").get("review_items"))
    }
    warrants_by_edge = {str(item.get("edge_id")): item for item in warrants}
    _error(
        errors,
        len(warrants) == 8
        and set(warrants_by_edge) == EXPECTED_EDGE_IDS
        and set(typed_edges) == EXPECTED_EDGE_IDS
        and set(proposals) == EXPECTED_REVIEW_IDS
        and set(decisions) == EXPECTED_REVIEW_IDS,
        "edge_warrant_identity_set_mismatch",
    )

    relation_fields = (
        "claim_id",
        "node_ids",
        "source_candidate_id",
        "source_appraisal_id",
        "edge_class",
        "edge_type",
        "edge_polarity",
    )
    for edge_id in sorted(EXPECTED_EDGE_IDS):
        edge = typed_edges.get(edge_id, {})
        warrant = warrants_by_edge.get(edge_id, {})
        review_id = str(warrant.get("warrant_review_id"))
        proposal = proposals.get(review_id, {})
        decision = decisions.get(review_id, {})
        expected_class = proposal.get("proposed_warrant_class")
        expected_positive = expected_class == "BOUNDED_METHOD_WARRANT"
        expected_status = (
            "GRANTED_FOR_BOUNDED_METHOD_RELATION_ONLY"
            if expected_positive
            else "GRANTED_AS_NON_POSITIVE_BOUNDARY_ONLY"
        )
        _error(
            errors,
            all(warrant.get(field) == edge.get(field) == proposal.get(field) for field in relation_fields),
            f"edge_relation_binding_mismatch:{edge_id}",
        )
        _error(
            errors,
            warrant.get("warrant_class") == expected_class
            and warrant.get("positive_support_counting") is expected_positive
            and warrant.get("warrant_scope") == proposal.get("warrant_scope")
            and warrant.get("explicit_non_support") == proposal.get("explicit_non_support")
            and warrant.get("transfer_or_limitation") == proposal.get("transfer_or_limitation")
            and warrant.get("warrant_status") == expected_status,
            f"edge_warrant_scope_or_class_mismatch:{edge_id}",
        )
        typed_binding = _mapping(warrant.get("typed_edge_binding"))
        decision_binding = _mapping(warrant.get("review_decision_binding"))
        _error(
            errors,
            typed_binding.get("edge_id") == edge_id
            and decision_binding.get("warrant_review_id") == review_id
            and decision_binding.get("disposition") == "ACCEPT_PROPOSED"
            and decision.get("disposition") == "ACCEPT_PROPOSED",
            f"edge_warrant_decision_binding_mismatch:{edge_id}",
        )
        authority = _mapping(warrant.get("authority_boundary"))
        _error(
            errors,
            authority.get("edge_warrant_granted") is True
            and authority.get("positive_support_allowed") is expected_positive
            and all(
                value is False
                for key, value in authority.items()
                if key not in {"edge_warrant_granted", "positive_support_allowed"}
            ),
            f"edge_warrant_authority_mismatch:{edge_id}",
        )

    bounded = [item for item in warrants if item.get("warrant_class") == "BOUNDED_METHOD_WARRANT"]
    boundary = [item for item in warrants if item.get("warrant_class") == "BOUNDARY_RELATION_WARRANT"]
    _error(errors, len(bounded) == 5, "bounded_method_warrant_count_mismatch")
    _error(
        errors,
        len(boundary) == 3
        and all(item.get("positive_support_counting") is False for item in boundary),
        "boundary_warrant_count_or_polarity_mismatch",
    )

    parent_deferred = {
        str(item.get("deferred_id")): item
        for item in _jsonl(review_package / "deferred-warrant-gaps.jsonl")
    }
    typed_deferred = {
        str(item.get("deferred_id")): item
        for item in _jsonl(typed_package / "deferred-edge-gaps.jsonl")
    }
    deferred_by_id = {str(item.get("deferred_id")): item for item in deferred}
    _error(
        errors,
        len(deferred) == 2 and set(deferred_by_id) == set(parent_deferred) == set(typed_deferred),
        "deferred_warrant_identity_set_mismatch",
    )
    for deferred_id, item in deferred_by_id.items():
        parent = parent_deferred.get(deferred_id, {})
        typed = typed_deferred.get(deferred_id, {})
        _error(
            errors,
            item.get("claim_id") == parent.get("claim_id") == typed.get("claim_id")
            and item.get("source_candidate_id") == parent.get("source_candidate_id") == typed.get("source_candidate_id")
            and item.get("incomplete_item_id") == parent.get("incomplete_item_id") == typed.get("incomplete_item_id")
            and item.get("reason") == parent.get("reason")
            and item.get("required_next_action") == typed.get("required_next_action")
            and item.get("status") == "DEFERRED_INELIGIBLE_NO_WARRANT"
            and item.get("warrant_review_eligible") is False
            and item.get("edge_warrant_granted") is False
            and item.get("claim_warrant_granted") is False
            and item.get("node_warrant_changed") is False
            and item.get("fault_status") == "OPEN_BLOCKING",
            f"deferred_warrant_binding_mismatch:{deferred_id}",
        )

    summaries_by_claim = {str(item.get("claim_id")): item for item in summaries}
    _error(
        errors,
        len(summaries) == 5 and set(summaries_by_claim) == EXPECTED_CLAIM_IDS,
        "claim_summary_identity_set_mismatch",
    )
    for claim_id, summary in summaries_by_claim.items():
        claim_warrants = [item for item in warrants if item.get("claim_id") == claim_id]
        claim_deferred = [item for item in deferred if item.get("claim_id") == claim_id]
        _error(
            errors,
            summary.get("edge_warrant_ids") == sorted(item.get("warrant_id") for item in claim_warrants)
            and summary.get("deferred_ids") == sorted(item.get("deferred_id") for item in claim_deferred)
            and summary.get("bounded_method_warrant_count") == sum(item.get("warrant_class") == "BOUNDED_METHOD_WARRANT" for item in claim_warrants)
            and summary.get("boundary_relation_warrant_count") == sum(item.get("warrant_class") == "BOUNDARY_RELATION_WARRANT" for item in claim_warrants)
            and summary.get("positive_support_edge_count") == sum(item.get("positive_support_counting") is True for item in claim_warrants)
            and summary.get("non_positive_boundary_count") == sum(item.get("positive_support_counting") is False for item in claim_warrants)
            and summary.get("deferred_ineligible_count") == len(claim_deferred)
            and summary.get("claim_warrant_status") == "NO_CLAIM_WARRANT_EDGE_SCOPE_ONLY"
            and summary.get("node_warrant_changed") is False
            and summary.get("brittleness_recalculated") is False,
            f"claim_summary_count_or_authority_mismatch:{claim_id}",
        )

    expected_counts = {
        "edge_warrant_count": 8,
        "bounded_method_warrant_count": 5,
        "boundary_relation_warrant_count": 3,
        "positive_support_edge_count": 5,
        "non_positive_boundary_count": 3,
        "deferred_ineligible_count": 2,
        "claim_warrant_count": 0,
        "node_warrant_change_count": 0,
    }
    _error(
        errors,
        _mapping(contract.get("integrated_counts")) == expected_counts,
        "contract_count_mismatch",
    )
    for key, value in expected_counts.items():
        _error(errors, state.get(key) == value and lock.get(key) == value, f"state_or_lock_count_mismatch:{key}")
    contract_authority = _mapping(contract.get("authority_boundary"))
    _error(
        errors,
        contract_authority.get("typed_relations_integrated_by_parent") is True
        and contract_authority.get("human_edge_warrant_review_completed_by_parent") is True
        and contract_authority.get("edge_warrants_integrated") is True
        and all(
            value is False
            for key, value in contract_authority.items()
            if key not in {
                "typed_relations_integrated_by_parent",
                "human_edge_warrant_review_completed_by_parent",
                "edge_warrants_integrated",
            }
        ),
        "contract_authority_boundary_mismatch",
    )
    _error(
        errors,
        contract.get("status") == INTEGRATION_STATUS
        and state.get("status") == INTEGRATION_STATUS
        and lock.get("status") == INTEGRATION_STATUS
        and contract.get("fault_status") == "OPEN_BLOCKING"
        and state.get("fault_status") == "OPEN_BLOCKING"
        and lock.get("fault_status") == "OPEN_BLOCKING"
        and state.get("brittleness_recalculated") is False
        and lock.get("brittleness_recalculated") is False
        and state.get("fault_closed") is False
        and lock.get("fault_closed") is False
        and state.get("publication_authorized") is False
        and lock.get("publication_authorized") is False
        and contract.get("next_gate") == "HUMAN_NODE_WARRANT_AND_BRITTLENESS_REVIEW"
        and state.get("next_gate") == "HUMAN_NODE_WARRANT_AND_BRITTLENESS_REVIEW"
        and lock.get("next_gate") == "HUMAN_NODE_WARRANT_AND_BRITTLENESS_REVIEW",
        "integration_state_boundary_mismatch",
    )
    _error(
        errors,
        len(findings) == 1
        and findings[0].get("status") == "OPEN_BLOCKING"
        and findings[0].get("closed") is False
        and findings[0].get("edge_warrant_effect") == "EIGHT_EXACT_RELATIONS_WARRANTED"
        and findings[0].get("claim_warrant_effect") == "NONE"
        and findings[0].get("node_warrant_effect") == "NONE"
        and findings[0].get("brittleness_effect") == "NOT_RECALCULATED",
        "fault_state_mismatch",
    )
    _error(
        errors,
        len(events) == 1
        and events[0].get("edge_warrant_count_after") == 8
        and events[0].get("claim_warrant_count_after") == 0
        and events[0].get("node_warrant_changed") is False
        and events[0].get("brittleness_recalculated") is False
        and events[0].get("fault_status_after") == "OPEN_BLOCKING"
        and events[0].get("fault_closed") is False
        and events[0].get("publication_authorized") is False,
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
            _error(
                errors,
                sha256_file(path) == expected,
                f"manifest_file_hash_mismatch:{relative}",
            )
    for name in PROHIBITED_PATHS:
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")

    return {
        "valid": not errors,
        "status": INTEGRATION_STATUS if not errors else "INVALID_EDGE_WARRANT_INTEGRATION_PACKAGE",
        "errors": sorted(set(errors)),
        "edge_warrant_count": len(warrants),
        "bounded_method_warrant_count": len(bounded),
        "boundary_relation_warrant_count": len(boundary),
        "positive_support_edge_count": sum(item.get("positive_support_counting") is True for item in warrants),
        "non_positive_boundary_count": sum(item.get("positive_support_counting") is False for item in warrants),
        "deferred_ineligible_count": len(deferred),
        "claim_warrant_count": 0,
        "node_warrant_change_count": 0,
        "brittleness_recalculated": False,
        "fault_status": "OPEN_BLOCKING",
        "next_gate": "HUMAN_NODE_WARRANT_AND_BRITTLENESS_REVIEW",
    }

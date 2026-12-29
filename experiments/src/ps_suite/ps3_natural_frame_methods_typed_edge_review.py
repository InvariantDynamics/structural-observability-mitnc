"""Validate the pending PS-3 natural-frame typed-edge review package."""

from __future__ import annotations

from datetime import datetime
import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

REVIEW_STATUS = "READY_FOR_HUMAN_TYPED_EDGE_REVIEW_NOT_REVIEWED"
PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-typed-edge-review-v0.1"
)
PARENT_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-appraisal-tranche-01-v0.1"
)
CLAIM_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-source-matching-review-v0.1"
)
CONTRACT_SHA256 = "53db6a3ea5b97b3492b521184e7009899e7e3fb5ca4daf77eceaa67843e14141"
LOCK_SHA256 = "27585898d73b5b568b0030a744ba1da022ed44b35a5683b1956bad051101371c"
EXPECTED_PARENT_BINDINGS = {
    f"{PARENT_PACKAGE_RELATIVE}/manifest.json": "f2235197e5422fef28769dd0211cc01c177aacdacf409d75ea4f1cffbee9692a",
    f"{PARENT_PACKAGE_RELATIVE}/tranche.lock.json": "ce906da0b5968182f9017177409ad3e7852cf7a2fa664fc9f9b906348a057d4c",
    f"{PARENT_PACKAGE_RELATIVE}/claim-source-edge-review.jsonl": "7c4a450663915bfe15116fa05e7b559f40ad481fd89a601a869bc559b230061b",
    f"{PARENT_PACKAGE_RELATIVE}/source-appraisals.jsonl": "47dab3071cd6f254f8e15b4ea4c582ba73904c049726fa0891d8b7149384b3e0",
    f"{PARENT_PACKAGE_RELATIVE}/source-candidates.jsonl": "cd936e74b41070169cde9f8fa6a061089660d8a5caf379713fe00670c6d94ed3",
    f"{PARENT_PACKAGE_RELATIVE}/incomplete-items.jsonl": "38aef734aeb335ab688c9ff3c64167280b1ed2c44a412c44b5acfc9ac572af05",
    f"{PARENT_PACKAGE_RELATIVE}/tranche-report.md": "48cce0f18cace63eea7024063343d98985b15c0a5c801e9f3547923cf8a2acfd",
    f"{PARENT_PACKAGE_RELATIVE}/tranche-state.json": "727f997f10a8c2002be0d57fcc284351c506203a180727a3a15bef9907095ef7",
    f"{CLAIM_PACKAGE_RELATIVE}/first-tranche-claim-register.jsonl": "1deb6cac8ab9bec1104088186ec80d67b2b28a589edcd342ea9e362b54776612",
    f"{CLAIM_PACKAGE_RELATIVE}/source-matching-contract.json": "458a99028d51ad0f6233df5761af22137bcb9df2dff5362cd9978f41d53cc531",
}
EXPECTED_REVIEW_HASHES = {
    "README.md": "9e9d5134410fb57916c71978645b053a0ff94ad888989882f476c10178e8f486",
    "edge-review-contract.json": CONTRACT_SHA256,
    "edge-review-register.jsonl": "8931d9241e70106fcf57d6507708983b68bfe7b5521ff26ef795f353b4638b20",
    "review-brief.md": "0d97c3ceb5da1bfe6ba8b7205595de746060dc52e6d932daa77f144b6f3f5d57",
    "review-checklist.md": "e2406da46e867a5fa0220b42df1e9bf115c970de7e50c5bc717ed65b3024213a",
    "decision-record.schema.json": "5a2225e3e5003bba10ae7acd4f410c4ef26cf15db10adc392d8b5f8d1b8d93b7",
    "decision-record.template.json": "a753952edbb1757cc39467af5bc1dc02939c1d64ca4c6f2602e2ab2d20f90ce5",
    "review-state.json": "b79da6b6aeb76071836f31e357f60d8e7340545b4cc26bcfc2936d0cd1798de6",
    "fault-findings.jsonl": "51b5f9d59d2497197fa8b025c51dcac57cc5d09194a308fba0e05ff0ffce17ff",
    "resolution-events.jsonl": "1ba3a62f8416531f430646d23aae28115b9e2aa7c82db1f9356cd471f4b9d918",
}
REVIEW_ITEM_IDS = {f"TEDGE-REV-{number:02d}" for number in range(1, 11)}
PROPOSAL_IDS = {f"NF-EDGE-PROP-{number:04d}" for number in range(1, 11)}
CLAIM_IDS = {f"NF-METHOD-CLAIM-R2-{number:02d}" for number in range(1, 6)}
ACTIVE_CANDIDATES = {
    "NF-SOURCE-CAND-0002",
    "NF-SOURCE-CAND-0003",
    "NF-SOURCE-CAND-0004",
    "NF-SOURCE-CAND-0005",
    "NF-SOURCE-CAND-0006",
    "NF-SOURCE-CAND-0008",
}
DEFERRED_CANDIDATES = {"NF-SOURCE-CAND-0001", "NF-SOURCE-CAND-0007"}
PROHIBITED_PATHS = {
    "typed-edges.jsonl",
    "node-source-warrants.jsonl",
    "brittleness-recalculation.json",
    "decision-record.json",
    "integration.lock.json",
    "publication-package.json",
}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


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


def _timestamp(value: Any) -> datetime | None:
    if not isinstance(value, str):
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    return parsed if parsed.tzinfo is not None else None


def _decision_result(status: str, errors: list[str]) -> dict[str, Any]:
    return {
        "status": status,
        "errors": errors,
        "review_completed": status in {
            "ACCEPT_TYPED_EDGE_REVIEW",
            "REVISE_TYPED_EDGE_REVIEW",
            "REJECT_TYPED_EDGE_REVIEW",
        },
        "eligible_for_separate_typed_edge_integration": status
        == "ACCEPT_TYPED_EDGE_REVIEW",
        "typed_edge_created": False,
        "external_source_warrant_granted": False,
        "node_warrant_changed": False,
        "brittleness_recalculated": False,
        "scientific_result_created": False,
        "fault_closed": False,
        "publication_authorized": False,
    }


def assess_typed_edge_review_decision(record: Mapping[str, Any]) -> dict[str, Any]:
    """Assess a review record without creating an edge or granting a warrant."""

    if record.get("artifact") != "ps3-natural-frame-methods-typed-edge-review-decision-v0.1":
        return _decision_result("INVALID_REVIEW_RECORD", ["identity_mismatch"])
    if record.get("parent_contract_sha256") != CONTRACT_SHA256:
        return _decision_result("INVALID_REVIEW_RECORD", ["parent_binding_mismatch"])
    authority = _mapping(record.get("authority_boundary"))
    expected_true = {
        "literature_search_executed_by_parent",
        "full_text_appraisal_executed_by_parent",
    }
    if (
        set(authority) != {
            "literature_search_executed_by_parent",
            "full_text_appraisal_executed_by_parent",
            "typed_edge_created",
            "external_source_warrant_granted",
            "node_warrant_changed",
            "brittleness_recalculated",
            "incident_source_selected",
            "outreach_authorized",
            "data_access_authorized",
            "experiment_execution_authorized",
            "scientific_result_created",
            "fault_closed",
            "publication_authorized",
        }
        or any(authority.get(key) is not True for key in expected_true)
        or any(value is not False for key, value in authority.items() if key not in expected_true)
    ):
        return _decision_result("INVALID_REVIEW_RECORD", ["review_exceeds_authority"])

    items = [_mapping(item) for item in _sequence(record.get("review_items"))]
    if len(items) != 10 or {str(item.get("id")) for item in items} != REVIEW_ITEM_IDS:
        return _decision_result("INVALID_REVIEW_RECORD", ["review_item_set_mismatch"])
    dispositions = [item.get("disposition") for item in items]
    if any(value not in {"PENDING", "ACCEPT_PROPOSED", "REVISE", "REJECT"} for value in dispositions):
        return _decision_result("INVALID_REVIEW_RECORD", ["invalid_item_disposition"])

    if record.get("record_status") == "DRAFT_REVIEW_RECORD":
        reviewer = _mapping(record.get("reviewer"))
        attestation = _mapping(record.get("attestation"))
        pristine = (
            record.get("overall_disposition") == "PENDING"
            and record.get("overall_rationale") is None
            and all(value == "PENDING" for value in dispositions)
            and all(item.get("notes") is None and not item.get("change_requests") for item in items)
            and reviewer.get("reviewer_id") is None
            and reviewer.get("reviewed_at") is None
            and attestation.get("reviewer_signature") is None
            and all(value is False for key, value in attestation.items() if key != "reviewer_signature")
        )
        return _decision_result(
            "PENDING_REVIEW" if pristine else "INVALID_REVIEW_RECORD",
            [] if pristine else ["draft_record_not_pristine"],
        )

    errors: list[str] = []
    if record.get("record_status") != "REVIEW_COMPLETE" or "PENDING" in dispositions:
        errors.append("completion_status_mismatch")
    if any(item.get("disposition") == "REVISE" and not item.get("change_requests") for item in items):
        errors.append("revision_without_change_request")
    if any(item.get("disposition") == "REJECT" and not item.get("notes") for item in items):
        errors.append("rejection_without_rationale")
    expected_overall = (
        "REJECT_TYPED_EDGE_REVIEW"
        if "REJECT" in dispositions
        else "REVISE_TYPED_EDGE_REVIEW"
        if "REVISE" in dispositions
        else "ACCEPT_TYPED_EDGE_REVIEW"
    )
    if record.get("overall_disposition") != expected_overall or not record.get("overall_rationale"):
        errors.append("overall_disposition_or_rationale_mismatch")
    reviewer = _mapping(record.get("reviewer"))
    attestation = _mapping(record.get("attestation"))
    if (
        not reviewer.get("reviewer_id")
        or _timestamp(reviewer.get("reviewed_at")) is None
        or not attestation.get("reviewer_signature")
        or not all(value is True for key, value in attestation.items() if key != "reviewer_signature")
    ):
        errors.append("reviewer_or_attestation_incomplete")
    return _decision_result(
        "INVALID_REVIEW_RECORD" if errors else expected_overall,
        sorted(set(errors)),
    )


def validate_typed_edge_review_package(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate the frozen pending review and fail closed on edge creation."""

    errors: list[str] = []
    required = set(EXPECTED_REVIEW_HASHES) | {"review.lock.json", "manifest.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_package_file:{name}")
    if errors:
        return {"valid": False, "status": "INVALID_TYPED_EDGE_REVIEW_PACKAGE", "errors": errors}

    contract = _object(package_dir / "edge-review-contract.json")
    lock = _object(package_dir / "review.lock.json")
    state = _object(package_dir / "review-state.json")
    schema = _object(package_dir / "decision-record.schema.json")
    template = _object(package_dir / "decision-record.template.json")
    manifest = _object(package_dir / "manifest.json")
    register = _jsonl(package_dir / "edge-review-register.jsonl")
    findings = _jsonl(package_dir / "fault-findings.jsonl")
    events = _jsonl(package_dir / "resolution-events.jsonl")

    _error(errors, sha256_file(package_dir / "edge-review-contract.json") == CONTRACT_SHA256, "unexpected_contract_hash")
    _error(errors, sha256_file(package_dir / "review.lock.json") == LOCK_SHA256, "unexpected_review_lock_hash")
    _error(errors, contract.get("status") == REVIEW_STATUS and lock.get("status") == REVIEW_STATUS and state.get("status") == REVIEW_STATUS, "review_status_mismatch")
    for name, expected in EXPECTED_REVIEW_HASHES.items():
        _error(errors, sha256_file(package_dir / name) == expected, f"locked_review_file_hash_mismatch:{name}")
    _error(errors, _mapping(lock.get("review_files_sha256")) == EXPECTED_REVIEW_HASHES, "lock_review_hash_set_mismatch")

    parents = {
        str(_mapping(item).get("path")): str(_mapping(item).get("sha256"))
        for item in _sequence(contract.get("parent_bindings"))
    }
    _error(errors, parents == EXPECTED_PARENT_BINDINGS, "parent_binding_set_mismatch")
    for relative, expected in EXPECTED_PARENT_BINDINGS.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent_binding:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_binding_hash_mismatch:{relative}")

    try:
        Draft202012Validator.check_schema(schema)
    except Exception:
        errors.append("invalid_decision_schema")
    decision_errors = list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(template))
    _error(errors, not decision_errors, "decision_template_schema_invalid")
    _error(errors, assess_typed_edge_review_decision(template).get("status") == "PENDING_REVIEW", "decision_template_not_pending")

    parent_proposals = {
        str(item.get("proposal_id")): item
        for item in _jsonl(repo_root / PARENT_PACKAGE_RELATIVE / "claim-source-edge-review.jsonl")
    }
    parent_appraisals = {
        str(item.get("appraisal_id")): item
        for item in _jsonl(repo_root / PARENT_PACKAGE_RELATIVE / "source-appraisals.jsonl")
    }
    parent_candidates = {
        str(item.get("candidate_id")): item
        for item in _jsonl(repo_root / PARENT_PACKAGE_RELATIVE / "source-candidates.jsonl")
    }
    parent_claims = {
        str(item.get("claim_id")): item
        for item in _jsonl(repo_root / CLAIM_PACKAGE_RELATIVE / "first-tranche-claim-register.jsonl")
    }
    review_items = {str(item.get("review_item_id")): item for item in register}
    _error(errors, len(register) == 10 and set(review_items) == REVIEW_ITEM_IDS, "review_register_identity_mismatch")
    _error(errors, {str(item.get("proposal_id")) for item in register} == PROPOSAL_IDS, "review_register_proposal_set_mismatch")
    for item in register:
        review_id = str(item.get("review_item_id"))
        proposal = parent_proposals.get(str(item.get("proposal_id")), {})
        claim = parent_claims.get(str(item.get("claim_id")), {})
        candidate_id = str(item.get("candidate_id"))
        appraisal_id = item.get("appraisal_id")
        _error(errors, bool(proposal), f"missing_parent_proposal:{review_id}")
        _error(errors, candidate_id in parent_candidates, f"missing_parent_candidate:{review_id}")
        _error(errors, item.get("claim_id") in CLAIM_IDS and item.get("exact_internal_claim") == claim.get("exact_internal_claim"), f"claim_binding_mismatch:{review_id}")
        _error(errors, proposal.get("candidate_id") == candidate_id and proposal.get("claim_id") == item.get("claim_id") and proposal.get("appraisal_id") == appraisal_id and proposal.get("proposed_edge_type") == item.get("proposed_edge_type"), f"proposal_binding_mismatch:{review_id}")
        if appraisal_id is None:
            _error(errors, candidate_id in DEFERRED_CANDIDATES and item.get("proposed_edge_class") == "DEFERRED_NO_EDGE", f"deferred_item_mismatch:{review_id}")
        else:
            appraisal = parent_appraisals.get(str(appraisal_id), {})
            _error(errors, candidate_id in ACTIVE_CANDIDATES and appraisal.get("candidate_id") == candidate_id and item.get("appraisal_polarity") == appraisal.get("polarity"), f"appraisal_binding_mismatch:{review_id}")
        _error(
            errors,
            item.get("recommended_human_disposition") == "ACCEPT_PROPOSED"
            and item.get("review_status") == "PENDING"
            and item.get("typed_edge_created") is False
            and item.get("external_source_warrant_granted") is False
            and item.get("node_warrant_changed") is False,
            f"review_item_authority_mismatch:{review_id}",
        )

    class_counts = {
        edge_class: sum(item.get("proposed_edge_class") == edge_class for item in register)
        for edge_class in ("BOUNDED_METHOD_SUPPORT", "BOUNDARY_OR_LIMITATION", "DEFERRED_NO_EDGE")
    }
    _error(errors, class_counts == {"BOUNDED_METHOD_SUPPORT": 5, "BOUNDARY_OR_LIMITATION": 3, "DEFERRED_NO_EDGE": 2}, "edge_class_count_mismatch")
    _error(errors, _mapping(contract.get("proposed_outcome_counts")) == class_counts, "contract_edge_count_mismatch")

    authority = _mapping(contract.get("authority_boundary"))
    true_keys = {"literature_search_executed_by_parent", "full_text_appraisal_executed_by_parent"}
    _error(
        errors,
        all(authority.get(key) is True for key in true_keys)
        and all(value is False for key, value in authority.items() if key not in true_keys),
        "contract_authority_boundary_mismatch",
    )
    _error(
        errors,
        state.get("review_item_count") == 10
        and state.get("pending_review_item_count") == 10
        and state.get("recommended_accept_proposed_count") == 10
        and state.get("proposed_bounded_method_support_count") == 5
        and state.get("proposed_boundary_or_limitation_count") == 3
        and state.get("proposed_deferred_no_edge_count") == 2
        and state.get("proposed_active_edge_count") == 8
        and state.get("typed_edge_count") == 0
        and state.get("warranted_edge_count") == 0
        and state.get("overall_disposition") == "PENDING"
        and state.get("human_edge_review_completed") is False
        and state.get("brittleness_recalculated") is False
        and state.get("next_gate") == "HUMAN_TYPED_EDGE_REVIEW_DECISION",
        "review_state_mismatch",
    )
    _error(errors, len(findings) == 1 and findings[0].get("status") == "OPEN_BLOCKING" and findings[0].get("closed") is False, "fault_state_mismatch")
    _error(errors, len(events) == 1 and events[0].get("review_completed") is False and events[0].get("typed_edge_created") is False, "resolution_event_mismatch")

    manifest_files = {
        str(_mapping(item).get("path")): str(_mapping(item).get("sha256"))
        for item in _sequence(manifest.get("files"))
    }
    for relative, expected in manifest_files.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_manifest_file:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"manifest_file_hash_mismatch:{relative}")
    for name in PROHIBITED_PATHS:
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")

    return {
        "valid": not errors,
        "status": REVIEW_STATUS if not errors else "INVALID_TYPED_EDGE_REVIEW_PACKAGE",
        "errors": sorted(set(errors)),
        "review_item_count": len(register),
        "pending_review_item_count": sum(item.get("review_status") == "PENDING" for item in register),
        "proposed_bounded_method_support_count": class_counts["BOUNDED_METHOD_SUPPORT"],
        "proposed_boundary_or_limitation_count": class_counts["BOUNDARY_OR_LIMITATION"],
        "proposed_deferred_no_edge_count": class_counts["DEFERRED_NO_EDGE"],
        "proposed_active_edge_count": class_counts["BOUNDED_METHOD_SUPPORT"] + class_counts["BOUNDARY_OR_LIMITATION"],
        "typed_edge_count": 0,
        "warranted_edge_count": 0,
        "brittleness_recalculated": False,
        "fault_status": "OPEN_BLOCKING",
        "next_gate": "HUMAN_TYPED_EDGE_REVIEW_DECISION",
    }


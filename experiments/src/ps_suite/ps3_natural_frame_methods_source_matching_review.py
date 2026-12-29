"""Validate the search-free PS-3 methods source-matching review package."""

from __future__ import annotations

from datetime import datetime
import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

REVIEW_STATUS = "READY_FOR_HUMAN_SOURCE_MATCHING_REVIEW_NO_SEARCH_EXECUTED"
PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-source-matching-review-v0.1"
)
CONTRACT_SHA256 = "458a99028d51ad0f6233df5761af22137bcb9df2dff5362cd9978f41d53cc531"
LOCK_SHA256 = "8d680025b40c5dbee512896961b3018bd4b11c29d458c5a2fb86bb2b6bc478e1"
EXPECTED_PARENT_BINDINGS = {
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-monograph-method-addendum-v0.1/manifest.json": "780c9e3527d1ee8a99e60bb3bba6b695be7f36d2a5b7a321cfe900a2f388bea2",
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-monograph-method-addendum-v0.1/integration.lock.json": "6a76133cdb3c8ca90d29c79448619319a87a2a029d6f528fdf12ae1fed634c5d",
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-monograph-method-addendum-v0.1/natural-frame-empirical-qualification.md": "6ce1210c6d0eb2b0734e5ba5117eda2b2862f8e8ddf588a2cde4c66df8824bee",
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-monograph-method-addendum-v0.1/node-integration.json": "d3b4a5ad8d7c1810dedb75e1a7822a8c1ad586ff4cde3c842a06ef61133e00fe",
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-monograph-method-addendum-v0.1/citation-gap-register.jsonl": "f319d6d73a6f73903542cdd06cd450a766b1dd1e0600c03122ad1321fefce284",
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-capture-provenance-spec-v0.2/manifest.json": "af7942b1f7b669ad2135c9805c103c48cd8726f2d90135826b88a4da6971fe2d",
    "projects/structural-observability-theory/research-monograph/epistemic-array-evidence-seed-v0.2/artifacts/claim-graph-spine-data.json": "db8e62055a0a7802c37b525be3bc82e97536789fa6b316c61fa9b631e4aa3479",
    "projects/structural-observability-theory/research-monograph/epistemic-array-evidence-seed-v0.2/artifacts/manifest-v0.2.json": "83cd982202fd0fffbaf438b8c79ae27e580f2f84d63117ca5bb75e0aa799a3d7",
}
EXPECTED_REVIEW_HASHES = {
    "README.md": "e4827bf6000796f10697e82f882d009b9afec7ff6b3c6c14147eecd713748da1",
    "source-matching-contract.json": CONTRACT_SHA256,
    "gap-search-plans.jsonl": "98dafbef7dcb7031e3340d36bc8d3c338bbb20e30b53a3c5985c5d3afcaa4419",
    "tranche-plan.json": "cd82d16a77fc4ced0426e320ef012c65347f58ab69a92cf77f462050fdec5ef2",
    "first-tranche-claim-register.jsonl": "1deb6cac8ab9bec1104088186ec80d67b2b28a589edcd342ea9e362b54776612",
    "source-candidate.schema.json": "5f3eefd77b3a03b6a154c2ccbcab8f2006719ac6ddaf2bf0d89a2a6431a5ce86",
    "source-appraisal.schema.json": "e5390c1298973b23a1c407e7ebf52f5e14e39982a8a9ee5d06f024c616f09845",
    "review-brief.md": "ef7039faa0e333f6b97dc5d3d10d53d0a1ad96263374139e96488a65086cb4bc",
    "review-checklist.md": "3f0c6386196606bb445bbd022b057c295587f3229e062e58233e4ef437370688",
    "decision-record.schema.json": "23b49a47d766ed07b59876bde67bb7cf67e3d0b528dd8af4381b71cd26cc88f5",
    "decision-record.template.json": "040a9f648a49a3865baf7073c52ead394866444097ef91ddac818de0163dcfaa",
    "review-state.json": "32c1af85790c4cec1126cb50ec9121391366e310c9e79cc5f941f4888b0dd625",
    "fault-findings.jsonl": "eb24c86aa96026a757013235b2dce401e16ae0b135ffe4db5035c0bdfc579966",
    "resolution-events.jsonl": "07ace3d3cc25d1c50d24a7aac18a55e749a56c55b188fd9944d93b987716fea2",
}
GAP_IDS = {f"NF-METHOD-GAP-{number:02d}" for number in range(1, 9)}
FIRST_GAPS = {"NF-METHOD-GAP-03", "NF-METHOD-GAP-04"}
CLAIM_IDS = {f"NF-METHOD-CLAIM-R2-{number:02d}" for number in range(1, 6)}
REVIEW_ITEM_IDS = {f"SM-REV-{number:02d}" for number in range(1, 11)}
REQUIRED_PACKAGE_FILES = {
    *EXPECTED_REVIEW_HASHES,
    "review.lock.json",
    "manifest.json",
}
PROHIBITED_PACKAGE_PATHS = {
    "external-source-registry.jsonl",
    "source-candidates.jsonl",
    "source-appraisals.jsonl",
    "node-source-warrants.jsonl",
    "bibliography.bib",
    "search-execution.jsonl",
    "source-shortlist.csv",
    "outreach-draft.md",
    "case-packet.json",
    "result-summary.json",
    "data",
    "dataset",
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
    values: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        value = json.loads(line)
        if not isinstance(value, dict):
            raise ValueError(f"expected JSON object line: {path}")
        values.append(value)
    return values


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


def _normalized(value: str) -> str:
    return " ".join(value.split())


def _manifest_path(relative_path: str, package_dir: Path, repo_root: Path) -> Path:
    path = Path(relative_path)
    try:
        child = path.relative_to(PACKAGE_RELATIVE)
    except ValueError:
        return repo_root / path
    return package_dir / child


def _decision_result(status: str, errors: list[str]) -> dict[str, Any]:
    return {
        "status": status,
        "errors": errors,
        "review_completed": status in {
            "ACCEPT_SOURCE_MATCHING_DESIGN",
            "REVISE_SOURCE_MATCHING_DESIGN",
            "REJECT_SOURCE_MATCHING_DESIGN",
        },
        "eligible_for_separate_literature_search": status
        == "ACCEPT_SOURCE_MATCHING_DESIGN",
        "literature_search_executed": False,
        "source_selected": False,
        "external_source_warrant_granted": False,
        "node_warrant_changed": False,
        "scientific_result_created": False,
        "fault_closed": False,
        "publication_authorized": False,
    }


def assess_source_matching_review_decision(record: Mapping[str, Any]) -> dict[str, Any]:
    """Assess a decision record without executing a search or granting a warrant."""

    if record.get("artifact") != "ps3-natural-frame-methods-source-matching-review-decision-v0.1":
        return _decision_result("INVALID_REVIEW_RECORD", ["identity_mismatch"])
    if record.get("parent_contract_sha256") != CONTRACT_SHA256:
        return _decision_result("INVALID_REVIEW_RECORD", ["parent_binding_mismatch"])
    authority = _mapping(record.get("authority_boundary"))
    if not authority or any(value is not False for value in authority.values()):
        return _decision_result("INVALID_REVIEW_RECORD", ["review_exceeds_authority"])
    items = [_mapping(item) for item in _sequence(record.get("review_items"))]
    if len(items) != 10 or {str(item.get("id")) for item in items} != REVIEW_ITEM_IDS:
        return _decision_result("INVALID_REVIEW_RECORD", ["review_item_set_mismatch"])
    dispositions = [item.get("disposition") for item in items]
    if any(value not in {"PENDING", "ACCEPT", "REVISE", "REJECT"} for value in dispositions):
        return _decision_result("INVALID_REVIEW_RECORD", ["invalid_item_disposition"])

    if record.get("record_status") == "DRAFT_REVIEW_RECORD":
        reviewer = _mapping(record.get("reviewer"))
        attestation = _mapping(record.get("attestation"))
        pristine = (
            record.get("overall_disposition") == "PENDING"
            and all(value == "PENDING" for value in dispositions)
            and reviewer.get("reviewer_id") is None
            and reviewer.get("reviewed_at") is None
            and attestation.get("reviewer_signature") is None
            and all(
                value is False
                for key, value in attestation.items()
                if key != "reviewer_signature"
            )
        )
        return _decision_result(
            "PENDING_REVIEW" if pristine else "INVALID_REVIEW_RECORD",
            [] if pristine else ["draft_record_not_pristine"],
        )

    errors: list[str] = []
    if record.get("record_status") != "REVIEW_COMPLETE" or "PENDING" in dispositions:
        errors.append("completion_status_mismatch")
    if any(
        item.get("disposition") == "REVISE" and not item.get("change_requests")
        for item in items
    ):
        errors.append("revision_without_change_request")
    if any(
        item.get("disposition") == "REJECT" and not item.get("notes")
        for item in items
    ):
        errors.append("rejection_without_rationale")
    expected_overall = (
        "REJECT_SOURCE_MATCHING_DESIGN"
        if "REJECT" in dispositions
        else "REVISE_SOURCE_MATCHING_DESIGN"
        if "REVISE" in dispositions
        else "ACCEPT_SOURCE_MATCHING_DESIGN"
    )
    if record.get("overall_disposition") != expected_overall or not record.get("overall_rationale"):
        errors.append("overall_disposition_or_rationale_mismatch")
    reviewer = _mapping(record.get("reviewer"))
    attestation = _mapping(record.get("attestation"))
    if (
        not reviewer.get("reviewer_id")
        or _timestamp(reviewer.get("reviewed_at")) is None
        or not attestation.get("reviewer_signature")
        or not all(
            value is True
            for key, value in attestation.items()
            if key != "reviewer_signature"
        )
    ):
        errors.append("reviewer_or_attestation_incomplete")
    return _decision_result(
        "INVALID_REVIEW_RECORD" if errors else expected_overall,
        sorted(set(errors)),
    )


def validate_source_matching_review_package(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate the frozen, pending, search-free review package."""

    errors: list[str] = []
    missing = sorted(name for name in REQUIRED_PACKAGE_FILES if not (package_dir / name).is_file())
    if missing:
        return {
            "valid": False,
            "errors": [f"missing_package_file:{name}" for name in missing],
            "status": "INVALID_REVIEW_PACKAGE",
        }

    contract = _object(package_dir / "source-matching-contract.json")
    lock = _object(package_dir / "review.lock.json")
    manifest = _object(package_dir / "manifest.json")
    state = _object(package_dir / "review-state.json")
    tranche = _object(package_dir / "tranche-plan.json")
    decision_schema = _object(package_dir / "decision-record.schema.json")
    candidate_schema = _object(package_dir / "source-candidate.schema.json")
    appraisal_schema = _object(package_dir / "source-appraisal.schema.json")
    template = _object(package_dir / "decision-record.template.json")
    gap_plans = _jsonl(package_dir / "gap-search-plans.jsonl")
    claims = _jsonl(package_dir / "first-tranche-claim-register.jsonl")
    findings = _jsonl(package_dir / "fault-findings.jsonl")
    events = _jsonl(package_dir / "resolution-events.jsonl")

    _error(errors, sha256_file(package_dir / "source-matching-contract.json") == CONTRACT_SHA256, "unexpected_contract_hash")
    _error(errors, sha256_file(package_dir / "review.lock.json") == LOCK_SHA256, "unexpected_review_lock_hash")
    _error(
        errors,
        contract.get("status") == REVIEW_STATUS
        and lock.get("status") == REVIEW_STATUS
        and state.get("status") == REVIEW_STATUS,
        "review_status_mismatch",
    )

    declared_parents = {
        str(_mapping(item).get("path")): str(_mapping(item).get("sha256"))
        for item in _sequence(contract.get("parent_bindings"))
    }
    _error(errors, declared_parents == EXPECTED_PARENT_BINDINGS, "parent_binding_set_mismatch")
    for relative_path, expected_sha256 in EXPECTED_PARENT_BINDINGS.items():
        path = repo_root / relative_path
        _error(errors, path.is_file(), f"missing_parent_binding:{relative_path}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected_sha256, f"parent_binding_hash_mismatch:{relative_path}")

    for schema_name, schema in (
        ("decision", decision_schema),
        ("candidate", candidate_schema),
        ("appraisal", appraisal_schema),
    ):
        try:
            Draft202012Validator.check_schema(schema)
        except Exception:
            errors.append(f"invalid_json_schema:{schema_name}")
    decision_errors = list(
        Draft202012Validator(
            decision_schema,
            format_checker=FormatChecker(),
        ).iter_errors(template)
    )
    _error(errors, not decision_errors, "decision_template_schema_invalid")
    _error(
        errors,
        assess_source_matching_review_decision(template).get("status") == "PENDING_REVIEW",
        "decision_template_not_pending",
    )

    gap_scope = _mapping(contract.get("gap_scope"))
    _error(
        errors,
        set(_sequence(gap_scope.get("all_gap_ids"))) == GAP_IDS
        and set(_sequence(gap_scope.get("first_appraisal_tranche"))) == FIRST_GAPS
        and set(_sequence(gap_scope.get("first_tranche_linked_nodes"))) == {"PS-3", "REF-3"},
        "contract_gap_scope_mismatch",
    )
    current = _mapping(contract.get("current_state"))
    _error(
        errors,
        current.get("search_executed") is False
        and current.get("candidate_source_count") == 0
        and current.get("full_text_appraised_source_count") == 0
        and current.get("typed_edge_count") == 0
        and current.get("warranted_edge_count") == 0
        and current.get("brittleness_recalculated") is False,
        "contract_current_state_mismatch",
    )
    authority = _mapping(contract.get("authority_boundary"))
    _error(errors, bool(authority) and all(value is False for value in authority.values()), "contract_authority_boundary_mismatch")
    _error(errors, contract.get("next_gate") == "HUMAN_SOURCE_MATCHING_DESIGN_DECISION", "contract_next_gate_mismatch")

    _error(
        errors,
        len(gap_plans) == 8
        and {str(item.get("gap_id")) for item in gap_plans} == GAP_IDS
        and {int(item.get("priority_rank", 0)) for item in gap_plans} == set(range(1, 9))
        and all(
            item.get("search_executed") is False
            and item.get("candidate_source_count") == 0
            and item.get("status") == "PLAN_ONLY_NO_WARRANT"
            and item.get("target_primary_candidate_range") == [3, 5]
            and bool(item.get("query_concepts"))
            and bool(item.get("method_claims_sought"))
            for item in gap_plans
        ),
        "gap_search_plan_mismatch",
    )
    tranches = [_mapping(item) for item in _sequence(tranche.get("tranches"))]
    _error(
        errors,
        len(tranches) == 4
        and set(_sequence(tranches[0].get("gap_ids"))) == FIRST_GAPS
        and tranches[0].get("status") == "PROPOSED_FIRST_TRANCHE_PENDING_HUMAN_REVIEW"
        and tranche.get("current_tranche") is None
        and tranche.get("search_authorized") is False
        and tranche.get("candidate_source_count") == 0
        and tranche.get("appraised_source_count") == 0
        and tranche.get("warranted_edge_count") == 0,
        "tranche_plan_mismatch",
    )

    internal_path = repo_root / "projects/structural-observability-theory/research-monograph/ps3-natural-frame-monograph-method-addendum-v0.1/natural-frame-empirical-qualification.md"
    internal_lines = internal_path.read_text(encoding="utf-8").splitlines()
    claim_integrity = True
    for claim in claims:
        anchor = _mapping(claim.get("internal_anchor"))
        start = anchor.get("line_start")
        end = anchor.get("line_end")
        if not isinstance(start, int) or not isinstance(end, int) or start < 1 or end < start:
            claim_integrity = False
            continue
        source_slice = _normalized(" ".join(internal_lines[start - 1 : end]))
        exact_claim = _normalized(str(claim.get("exact_internal_claim", "")))
        claim_integrity = claim_integrity and (
            anchor.get("sha256") == EXPECTED_PARENT_BINDINGS[str(internal_path.relative_to(repo_root))]
            and exact_claim in source_slice
            and set(_sequence(claim.get("gap_ids"))).issubset(FIRST_GAPS)
            and set(_sequence(claim.get("node_ids"))) == {"PS-3", "REF-3"}
            and claim.get("external_source_ids") == []
            and claim.get("appraised_source_count") == 0
            and claim.get("warrant_status") == "NO_WARRANT_PENDING_PRIMARY_SOURCE_APPRAISAL"
        )
    _error(
        errors,
        len(claims) == 5
        and {str(item.get("claim_id")) for item in claims} == CLAIM_IDS
        and claim_integrity,
        "first_tranche_claim_register_mismatch",
    )

    candidate_warrant = _mapping(_mapping(candidate_schema.get("properties")).get("warrant_status"))
    appraisal_properties = _mapping(appraisal_schema.get("properties"))
    _error(
        errors,
        candidate_schema.get("additionalProperties") is False
        and candidate_warrant.get("const") == "NO_WARRANT_METADATA_ONLY"
        and _mapping(appraisal_properties.get("node_warrant_changed")).get("const") is False
        and _mapping(appraisal_properties.get("external_source_warrant_granted")).get("const") is False
        and _mapping(appraisal_properties.get("scientific_result_created")).get("const") is False,
        "candidate_or_appraisal_warrant_boundary_mismatch",
    )

    declared_review_hashes = {
        str(name): str(value)
        for name, value in _mapping(lock.get("review_files_sha256")).items()
    }
    _error(errors, declared_review_hashes == EXPECTED_REVIEW_HASHES, "review_lock_file_set_mismatch")
    for name, expected_sha256 in EXPECTED_REVIEW_HASHES.items():
        _error(errors, sha256_file(package_dir / name) == expected_sha256, f"locked_review_file_hash_mismatch:{name}")
    false_state_fields = (
        "literature_search_executed",
        "source_selected",
        "external_source_warrant_granted",
        "node_warrant_changed",
        "incident_source_selected",
        "outreach_authorized",
        "data_access_authorized",
        "execution_authorized",
        "scientific_result_created",
        "fault_closed",
        "publication_authorized",
    )
    _error(
        errors,
        state.get("review_item_count") == 10
        and state.get("pending_review_item_count") == 10
        and state.get("overall_disposition") == "PENDING"
        and state.get("search_plan_gap_count") == 8
        and state.get("first_tranche_gap_count") == 2
        and state.get("first_tranche_claim_count") == 5
        and all(state.get(name) is False for name in false_state_fields)
        and state.get("candidate_source_count") == 0
        and state.get("full_text_appraised_source_count") == 0
        and state.get("typed_edge_count") == 0
        and state.get("warranted_edge_count") == 0
        and state.get("fault_status") == "OPEN_BLOCKING",
        "review_state_mismatch",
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
        and events[0].get("prior_status") == "OPEN_BLOCKING"
        and events[0].get("new_status") == "OPEN_BLOCKING",
        "resolution_event_mismatch",
    )
    for name in PROHIBITED_PACKAGE_PATHS:
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")

    manifest_files = {
        str(item.get("path")): str(item.get("sha256"))
        for item in _sequence(manifest.get("files"))
        if isinstance(item, Mapping)
    }
    expected_manifest_paths = {
        "experiments/scripts/validate_ps3_natural_frame_methods_source_matching_review.py",
        "experiments/src/ps_suite/ps3_natural_frame_methods_source_matching_review.py",
        "experiments/tests/test_ps3_natural_frame_methods_source_matching_review.py",
        *(f"{PACKAGE_RELATIVE}/{name}" for name in REQUIRED_PACKAGE_FILES if name != "manifest.json"),
    }
    _error(
        errors,
        manifest.get("artifact") == "ps3-natural-frame-methods-source-matching-review-manifest-v0.1"
        and manifest.get("status") == REVIEW_STATUS,
        "manifest_identity_mismatch",
    )
    _error(errors, set(manifest_files) == expected_manifest_paths, "manifest_file_set_mismatch")
    for relative_path, expected_sha256 in manifest_files.items():
        path = _manifest_path(relative_path, package_dir, repo_root)
        _error(errors, path.is_file(), f"missing_manifest_file:{relative_path}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected_sha256, f"manifest_hash_mismatch:{relative_path}")

    valid = not errors
    return {
        "valid": valid,
        "errors": sorted(set(errors)),
        "status": REVIEW_STATUS if valid else "INVALID_REVIEW_PACKAGE",
        "review_item_count": 10,
        "pending_review_item_count": 10,
        "search_plan_gap_count": len(gap_plans),
        "first_tranche_gap_ids": sorted(FIRST_GAPS),
        "first_tranche_claim_count": len(claims),
        "candidate_source_count": 0,
        "full_text_appraised_source_count": 0,
        "literature_search_executed": False,
        "external_source_warrant_granted": False,
        "node_warrant_changed": False,
        "scientific_result_created": False,
        "fault_status": "OPEN_BLOCKING",
        "next_gate": "HUMAN_SOURCE_MATCHING_DESIGN_DECISION",
    }


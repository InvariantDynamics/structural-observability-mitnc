"""Validate the pending COMPOBS-1 claim, node-warrant, and brittleness review."""

from __future__ import annotations

from datetime import datetime
import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

from ps_suite.computational_observability_edge_warrant_integration import (
    validate_computational_observability_edge_warrant_integration,
)
from ps_suite.computational_observability_node_adjudication import (
    validate_computational_observability_node_adjudication,
)
from ps_suite.epistemic_array_seed_v04 import validate_epistemic_array_seed_v04


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-node-warrant-brittleness-review-v0.1"
)
EDGE_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-warrant-integration-v0.1"
)
ADJUDICATION_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-node-adjudication-v0.1"
)
ARRAY_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.4"
)
ARRAY_ARTIFACTS_RELATIVE = ARRAY_PACKAGE_RELATIVE / "artifacts"
NODE_ID = "PROPOSED-COMPOBS-1"
STATUS = "READY_FOR_HUMAN_COMPOBS_1_NODE_WARRANT_AND_BRITTLENESS_REVIEW_NOT_REVIEWED"
NEXT_GATE = "HUMAN_COMPOBS_1_NODE_WARRANT_AND_BRITTLENESS_REVIEW_DECISION"
CREATED_AT = "2026-08-27T06:00:56-05:00"
CONTRACT_SHA256 = "1af236708d6e2118fbf212c61d9dc3bd98e2010a2917b4b93f0f3b07291b4897"
REVIEW_LOCK_SHA256 = "c5e2aa39752a97e47e846442b7d58b1e61496b706fff9fce7af269f80e5f5216"
EXPECTED_PARENT_HASHES = {
    f"{EDGE_PACKAGE_RELATIVE}/manifest.json": "9b3402d1679d967f45faba62c64a515232e845141f75c8b556bfd0693c03c1ad",
    f"{EDGE_PACKAGE_RELATIVE}/integration.lock.json": "7d0ed5005a91a5deae57d1cc39643dd42081c00e049516603dd0e89a785527f3",
    f"{EDGE_PACKAGE_RELATIVE}/edge-warrants.jsonl": "3c8ead9e2e6cf7ecc8e7f6f2c34075e372b372a846e8a7fac66f25918bcee114",
    f"{EDGE_PACKAGE_RELATIVE}/boundary-edge-warrant-summary.jsonl": "50bd69dc52383d939a614e792c5fb70a6c86dd969cfa5c04f112e95465afda44",
    f"{EDGE_PACKAGE_RELATIVE}/deferred-no-edge-readback.jsonl": "9e5e67468a236cc917cd66415165afc7f6aaed23da0775889694bf0bf58320d1",
    f"{ADJUDICATION_PACKAGE_RELATIVE}/manifest.json": "95105239c44105922c9c80defd8b0c0a898805acc87d971286759ae2e45d6933",
    f"{ADJUDICATION_PACKAGE_RELATIVE}/adjudication.lock.json": "23ba9b2e3f421120aaadc0f4fec9a70e4c16fc9a2a0ed10b41aa007dadb0d774",
    f"{ADJUDICATION_PACKAGE_RELATIVE}/proposed-node.json": "bd3e710131b656830b39663f99384135fccc629392258680c0bc5c1f261df66c",
    f"{ADJUDICATION_PACKAGE_RELATIVE}/claim-boundaries.jsonl": "ea5c22f4d1f41d65fb76d7d54d3592edc2bd8b581010b59fb2690dee60084338",
    f"{ADJUDICATION_PACKAGE_RELATIVE}/exact-anchor-selection.jsonl": "b53424018d8ed531e6e39b53eaacbdf8b7caee4d3cb22de000860a31dfaaa991",
    f"{ADJUDICATION_PACKAGE_RELATIVE}/unresolved-items.jsonl": "71378ae25afa808716a75295c23ce45aa268fdfa0aaf09f72c3ae41aa7284ee2",
    f"{ARRAY_ARTIFACTS_RELATIVE}/manifest-v0.4.json": "90140549a475405d32d5e006792ddaf863c4fb44ef955a0e4fd0fedd28d5cf81",
    f"{ARRAY_ARTIFACTS_RELATIVE}/seed.lock.json": "3dfb27987429dd18cb21dd4a409b12237145a095ce5a6a70ee253d1074023f5b",
    f"{ARRAY_ARTIFACTS_RELATIVE}/claim-graph-spine-data.json": "db8e62055a0a7802c37b525be3bc82e97536789fa6b316c61fa9b631e4aa3479",
    f"{ARRAY_ARTIFACTS_RELATIVE}/node-brittleness.jsonl": "3808cb358589588bf163c311ccebbeca8f6a47186b84a88174dd59495d4b33f1",
    f"{ARRAY_ARTIFACTS_RELATIVE}/node-warrant-status.jsonl": "f111e93f571fdba09f9b03f3ecaf1331b48499c567e0fcae23efb7c17f02df06",
    f"{ARRAY_ARTIFACTS_RELATIVE}/claim-warrant-status.jsonl": "845d12aa6afd17fe77a74fc15faa893f9c6b84cadd0e713e261ff5aedfdfa415",
}
EXPECTED_CONTENT_HASHES = {
    "README.md": "e330fe1ca9a04217115667c6aa2f5a7be5386866cda5c5fbf25491e989f7c72f",
    "review-contract.json": CONTRACT_SHA256,
    "node-warrant-review-register.jsonl": "6b9cf075662c5f19f72ca3153fcab5926cf80803118189752eb374ea45c77d02",
    "brittleness-eligibility-review.jsonl": "8ea007016d2f7a3c984dfe53edd108a94d3bef302e5082916aea63306a3732aa",
    "boundary-coverage-readback.jsonl": "57572d7843bd96647ba31472181715d378fe56613334d61b5f7ad37fc4a8bf71",
    "review-brief.md": "754f985b67a66ea294891022d16ace5b651c9965a5fc53d827ac5ddc7c09a7c7",
    "review-checklist.md": "32ee42ab91680c77386d59703735d2ef2f0f2ba0d46ec6153435f220ba6e4397",
    "decision-record.schema.json": "7fb1d1eb0700a658f054d485799de0aace84c8c479644443eee38f1d5c8b1f62",
    "decision-record.template.json": "8f9739dcd3fd40b994750be3b7b66e7f1b187c761c7adc97fe35d78a98a72a2f",
    "review-state.json": "d66fec0d5194098f62d433d53622ce368f159f01a2e81e70a390a891838aa203",
    "fault-routing-readback.json": "70c65395bdd69d1a07ece34491fe5ac0b1dfa9b4d90ff5681c4da1823bd23216",
    "resolution-events.jsonl": "3ccf5dab451f66435bc5080f5be3b540d8eaf9785f308dcbcaef80ac70535b75",
}
EXPECTED_COUNTS = {
    "claim_review_count": 13,
    "node_review_count": 1,
    "brittleness_eligibility_review_count": 1,
    "total_review_item_count": 15,
    "pending_review_item_count": 15,
    "recommended_accept_proposed_count": 15,
    "proposed_bounded_standalone_claim_warrant_grant_count": 4,
    "proposed_standalone_claim_warrant_withhold_count": 9,
    "proposed_node_warrant_grant_count": 0,
    "proposed_numeric_brittleness_change_count": 0,
    "positive_edge_warrant_count": 7,
    "non_positive_boundary_warrant_count": 6,
    "deferred_ineligible_source_count": 12,
    "mapped_fault_count": 0,
}
EXPECTED_AUTHORITY = {
    "edge_warrants_integrated_by_parent": True,
    "human_node_warrant_review_completed": False,
    "external_source_warrant_changed": False,
    "standalone_claim_warrant_changed": False,
    "node_warrant_changed": False,
    "brittleness_recalculated": False,
    "score_changed": False,
    "claim_graph_modified": False,
    "base_array_seed_modified": False,
    "fault_statuses_changed": False,
    "faults_closed": False,
    "monograph_edited": False,
    "scientific_result_created": False,
    "action_authority_granted": False,
    "publication_authorized": False,
    "commit_created": False,
    "pushed": False,
}
EXPECTED_DECISION_AUTHORITY = {
    key: value
    for key, value in EXPECTED_AUTHORITY.items()
    if key != "human_node_warrant_review_completed"
}
REVIEW_IDS = {f"COMPOBS-NWB-REV-{index:02d}" for index in range(1, 16)}
FRAGMENT_IDS = {f"COMPOBS-FRAGMENT-{index:02d}" for index in range(1, 14)}
GRANT_FRAGMENT_IDS = {
    "COMPOBS-FRAGMENT-02",
    "COMPOBS-FRAGMENT-09",
    "COMPOBS-FRAGMENT-10",
    "COMPOBS-FRAGMENT-12",
}
BOUNDARY_IDS = {f"CB-COMPOBS-{index:03d}" for index in range(1, 10)}
PROHIBITED_PATHS = {
    "decision-record.json",
    "external-source-warrants.jsonl",
    "standalone-claim-warrants.jsonl",
    "claim-warrant-changes.jsonl",
    "node-warrants.jsonl",
    "node-warrant-changes.jsonl",
    "brittleness-recalculation.json",
    "brittleness-overlay.jsonl",
    "score-changes.jsonl",
    "claim-graph-mutation.json",
    "array-seed-mutation.json",
    "fault-status-changes.jsonl",
    "fault-closures.jsonl",
    "monograph-patch.md",
    "publication-package.json",
    "commit-receipt.json",
    "push-receipt.json",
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
        "review_completed": status
        in {
            "ACCEPT_COMPOBS_1_NODE_WARRANT_BRITTLENESS_REVIEW",
            "REVISE_COMPOBS_1_NODE_WARRANT_BRITTLENESS_REVIEW",
            "REJECT_COMPOBS_1_NODE_WARRANT_BRITTLENESS_REVIEW",
        },
        "eligible_for_separate_integration": status
        == "ACCEPT_COMPOBS_1_NODE_WARRANT_BRITTLENESS_REVIEW",
        "standalone_claim_warrant_changed": False,
        "node_warrant_changed": False,
        "brittleness_recalculated": False,
        "score_changed": False,
        "claim_graph_modified": False,
        "fault_statuses_changed": False,
        "faults_closed": False,
        "monograph_edited": False,
        "publication_authorized": False,
        "commit_created": False,
        "pushed": False,
    }


def assess_computational_observability_node_warrant_brittleness_review_decision(
    record: Mapping[str, Any],
) -> dict[str, Any]:
    """Assess review completeness without applying any recommendation."""

    if record.get("artifact") != "computational-observability-node-warrant-brittleness-review-decision-v0.1":
        return _decision_result("INVALID_REVIEW_RECORD", ["identity_mismatch"])
    if record.get("parent_contract_sha256") != CONTRACT_SHA256:
        return _decision_result("INVALID_REVIEW_RECORD", ["parent_binding_mismatch"])
    if dict(_mapping(record.get("authority_boundary"))) != EXPECTED_DECISION_AUTHORITY:
        return _decision_result("INVALID_REVIEW_RECORD", ["review_exceeds_authority"])
    items = [_mapping(item) for item in _sequence(record.get("review_items"))]
    if len(items) != 15 or {str(item.get("id")) for item in items} != REVIEW_IDS:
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
        return _decision_result("PENDING_REVIEW" if pristine else "INVALID_REVIEW_RECORD", [] if pristine else ["draft_record_not_pristine"])

    errors: list[str] = []
    if record.get("record_status") != "REVIEW_COMPLETE" or "PENDING" in dispositions:
        errors.append("completion_status_mismatch")
    if any(item.get("disposition") == "REVISE" and not item.get("change_requests") for item in items):
        errors.append("revision_without_change_request")
    if any(item.get("disposition") == "REJECT" and not item.get("notes") for item in items):
        errors.append("rejection_without_rationale")
    expected_overall = (
        "REJECT_COMPOBS_1_NODE_WARRANT_BRITTLENESS_REVIEW"
        if "REJECT" in dispositions
        else "REVISE_COMPOBS_1_NODE_WARRANT_BRITTLENESS_REVIEW"
        if "REVISE" in dispositions
        else "ACCEPT_COMPOBS_1_NODE_WARRANT_BRITTLENESS_REVIEW"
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
    return _decision_result("INVALID_REVIEW_RECORD" if errors else expected_overall, sorted(set(errors)))


def validate_computational_observability_node_warrant_brittleness_review(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate pending recommendations and prove that none was applied."""

    errors: list[str] = []
    required = set(EXPECTED_CONTENT_HASHES) | {"manifest.json", "review.lock.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    if errors:
        return {
            "valid": False,
            "status": "INVALID_COMPOBS_1_NODE_WARRANT_BRITTLENESS_REVIEW",
            "errors": errors,
        }

    edge_result = validate_computational_observability_edge_warrant_integration(
        repo_root / EDGE_PACKAGE_RELATIVE,
        repo_root,
    )
    _error(
        errors,
        edge_result.get("valid") is True
        and edge_result.get("edge_warrant_count") == 13
        and edge_result.get("positive_support_edge_warrant_count") == 7
        and edge_result.get("non_positive_boundary_warrant_count") == 6
        and edge_result.get("node_warrant_change_count") == 0,
        "parent_edge_warrant_integration_invalid",
    )
    adjudication_result = validate_computational_observability_node_adjudication(
        repo_root / ADJUDICATION_PACKAGE_RELATIVE,
        repo_root,
    )
    _error(
        errors,
        adjudication_result.get("valid") is True
        and adjudication_result.get("node_id") == NODE_ID
        and adjudication_result.get("proposed_nodes") == 1
        and adjudication_result.get("claim_boundaries") == 9,
        "parent_node_adjudication_invalid",
    )
    array_result = validate_epistemic_array_seed_v04(
        repo_root / ARRAY_PACKAGE_RELATIVE,
        repo_root,
    )
    _error(errors, array_result.get("valid") is True and array_result.get("nodes") == 174, "parent_array_seed_invalid")

    lock = _object(package_dir / "review.lock.json")
    manifest = _object(package_dir / "manifest.json")
    contract = _object(package_dir / "review-contract.json")
    state = _object(package_dir / "review-state.json")
    schema = _object(package_dir / "decision-record.schema.json")
    template = _object(package_dir / "decision-record.template.json")
    review_rows = _jsonl(package_dir / "node-warrant-review-register.jsonl")
    brittleness = _jsonl(package_dir / "brittleness-eligibility-review.jsonl")
    boundary_readback = _jsonl(package_dir / "boundary-coverage-readback.jsonl")
    fault_readback = _object(package_dir / "fault-routing-readback.json")
    events = _jsonl(package_dir / "resolution-events.jsonl")

    _error(errors, sha256_file(package_dir / "review.lock.json") == REVIEW_LOCK_SHA256, "unexpected_review_lock_hash")
    _error(errors, lock.get("locked") is True, "review_not_locked")
    for name, obj in (("lock", lock), ("manifest", manifest), ("contract", contract), ("state", state)):
        _error(errors, obj.get("status") == STATUS, f"status_mismatch:{name}")
        _error(errors, obj.get("next_gate") == NEXT_GATE, f"next_gate_mismatch:{name}")
        counts = obj.get("review_counts") if name == "contract" else obj.get("counts")
        _error(errors, dict(_mapping(counts)) == EXPECTED_COUNTS, f"counts_mismatch:{name}")
        authority = obj.get("authority_boundary") if name == "contract" else obj.get("authority")
        _error(errors, dict(_mapping(authority)) == EXPECTED_AUTHORITY, f"authority_mismatch:{name}")
    _error(errors, sha256_file(package_dir / "review-contract.json") == CONTRACT_SHA256, "unexpected_contract_hash")
    _error(errors, lock.get("manifest_sha256") == sha256_file(package_dir / "manifest.json"), "manifest_hash_mismatch")
    _error(errors, dict(_mapping(lock.get("review_files_sha256"))) == EXPECTED_CONTENT_HASHES, "lock_file_roster_mismatch")
    _error(errors, dict(_mapping(manifest.get("files"))) == EXPECTED_CONTENT_HASHES, "manifest_file_roster_mismatch")
    for name, expected in EXPECTED_CONTENT_HASHES.items():
        _error(errors, sha256_file(package_dir / name) == expected, f"locked_review_hash_mismatch:{name}")

    for name, obj in (("lock", lock), ("manifest", manifest), ("contract", contract)):
        _error(errors, dict(_mapping(obj.get("parent_hashes"))) == EXPECTED_PARENT_HASHES, f"parent_roster_mismatch:{name}")
    for relative, expected in EXPECTED_PARENT_HASHES.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_hash_mismatch:{relative}")

    try:
        Draft202012Validator.check_schema(schema)
    except Exception:
        errors.append("invalid_decision_schema")
    schema_errors = list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(template))
    _error(errors, not schema_errors, "decision_template_schema_invalid")
    assessment = assess_computational_observability_node_warrant_brittleness_review_decision(template)
    _error(
        errors,
        assessment.get("status") == "PENDING_REVIEW"
        and assessment.get("review_completed") is False
        and assessment.get("eligible_for_separate_integration") is False
        and assessment.get("standalone_claim_warrant_changed") is False
        and assessment.get("node_warrant_changed") is False
        and assessment.get("brittleness_recalculated") is False,
        "decision_template_not_pristine_pending",
    )

    edge_dir = repo_root / EDGE_PACKAGE_RELATIVE
    adjudication_dir = repo_root / ADJUDICATION_PACKAGE_RELATIVE
    array_dir = repo_root / ARRAY_ARTIFACTS_RELATIVE
    warrants = {item["warrant_id"]: item for item in _jsonl(edge_dir / "edge-warrants.jsonl")}
    parent_boundaries = {item["boundary_id"]: item for item in _jsonl(edge_dir / "boundary-edge-warrant-summary.jsonl")}
    proposed_node = _object(adjudication_dir / "proposed-node.json")
    graph = _object(array_dir / "claim-graph-spine-data.json")
    canonical_nodes = {str(item.get("node_id")) for item in graph.get("nodes", []) if isinstance(item, Mapping)}
    brittle_nodes = {str(item.get("node_id")) for item in _jsonl(array_dir / "node-brittleness.jsonl")}
    node_warrants = {str(item.get("node_id")) for item in _jsonl(array_dir / "node-warrant-status.jsonl")}
    claim_warrants = {str(item.get("claim_id")) for item in _jsonl(array_dir / "claim-warrant-status.jsonl")}
    _error(errors, NODE_ID not in canonical_nodes, "proposed_node_already_in_canonical_graph")
    _error(errors, NODE_ID not in brittle_nodes, "proposed_node_already_scored")
    _error(errors, NODE_ID not in node_warrants, "proposed_node_already_has_node_warrant_record")
    _error(errors, not (FRAGMENT_IDS & claim_warrants), "proposed_fragments_already_have_claim_warrant_records")

    claim_rows = [item for item in review_rows if item.get("review_item_type") == "STANDALONE_CLAIM_WARRANT"]
    node_rows = [item for item in review_rows if item.get("review_item_type") == "NODE_WARRANT"]
    _error(errors, len(review_rows) == 14 and len(claim_rows) == 13 and len(node_rows) == 1, "review_row_counts_mismatch")
    _error(errors, {str(item.get("claim_fragment_id")) for item in claim_rows} == FRAGMENT_IDS, "claim_fragment_roster_mismatch")
    _error(errors, {str(item.get("review_item_id")) for item in review_rows} == REVIEW_IDS - {"COMPOBS-NWB-REV-15"}, "register_review_id_roster_mismatch")

    proposed_grants: set[str] = set()
    for index in range(1, 14):
        fragment_id = f"COMPOBS-FRAGMENT-{index:02d}"
        review_id = f"COMPOBS-NWB-REV-{index:02d}"
        warrant_id = f"COMPOBS-EDGE-WARRANT-{index:04d}"
        row = next((item for item in claim_rows if item.get("claim_fragment_id") == fragment_id), {})
        warrant = warrants.get(warrant_id, {})
        positive = warrant.get("positive_support_counting") is True
        grant = fragment_id in GRANT_FRAGMENT_IDS
        if row.get("bounded_standalone_claim_warrant_proposed") is True:
            proposed_grants.add(fragment_id)
        expected_outcome = (
            "GRANT_BOUNDED_STANDALONE_CLAIM_WARRANT_RETAIN_SOURCE_LIMITS"
            if grant
            else "WITHHOLD_STANDALONE_CLAIM_WARRANT_RETAIN_EDGE_WARRANT"
            if positive
            else "WITHHOLD_STANDALONE_CLAIM_WARRANT_RETAIN_NON_POSITIVE_BOUNDARY"
        )
        _error(
            errors,
            row.get("review_item_id") == review_id
            and row.get("node_id") == NODE_ID
            and row.get("exact_claim") == warrant.get("exact_internal_claim")
            and row.get("edge_warrant_ids") == [warrant_id]
            and row.get("warrant_classes") == [warrant.get("warrant_class")]
            and row.get("positive_edge_warrant_count") == int(positive)
            and row.get("boundary_edge_warrant_count") == int(not positive)
            and row.get("proposed_outcome") == expected_outcome
            and row.get("bounded_standalone_claim_warrant_proposed") is grant
            and row.get("recommended_human_disposition") == "ACCEPT_PROPOSED"
            and row.get("review_status") == "PENDING"
            and bool(row.get("remaining_gap"))
            and bool(row.get("rationale")),
            f"claim_review_mismatch:{fragment_id}",
        )
        _error(
            errors,
            row.get("parent_warrant_binding")
            == {
                "path": f"{EDGE_PACKAGE_RELATIVE}/edge-warrants.jsonl",
                "sha256": EXPECTED_PARENT_HASHES[f"{EDGE_PACKAGE_RELATIVE}/edge-warrants.jsonl"],
                "warrant_id": warrant_id,
            },
            f"claim_parent_binding_mismatch:{fragment_id}",
        )
        for key in (
            "external_source_warrant_changed",
            "standalone_claim_warrant_changed",
            "node_warrant_changed",
            "brittleness_recalculated",
            "score_changed",
        ):
            _error(errors, row.get(key) is False, f"claim_review_applied_change:{fragment_id}:{key}")
        _error(errors, not grant or positive, f"boundary_promoted_to_claim_warrant:{fragment_id}")
    _error(errors, proposed_grants == GRANT_FRAGMENT_IDS, "proposed_claim_grant_roster_mismatch")

    node = node_rows[0] if node_rows else {}
    _error(
        errors,
        node.get("review_item_id") == "COMPOBS-NWB-REV-14"
        and node.get("node_id") == NODE_ID
        and node.get("node_title") == proposed_node.get("title")
        and node.get("exact_node_claim") == proposed_node.get("exact_claim")
        and set(node.get("claim_fragment_ids", [])) == FRAGMENT_IDS
        and set(node.get("edge_warrant_ids", [])) == set(warrants)
        and node.get("edge_warrant_count") == 13
        and node.get("positive_edge_warrant_count") == 7
        and node.get("boundary_edge_warrant_count") == 6
        and node.get("proposed_bounded_standalone_claim_warrant_count") == 4
        and node.get("unwarranted_claim_fragment_count") == 9
        and node.get("uncovered_boundary_ids") == ["CB-COMPOBS-009"]
        and node.get("proposed_outcome") == "WITHHOLD_COMPOBS_1_NODE_WARRANT_RETAIN_RELATION_AND_BOUNDED_CLAIM_RECOMMENDATIONS"
        and node.get("recommended_human_disposition") == "ACCEPT_PROPOSED"
        and node.get("review_status") == "PENDING",
        "node_review_mismatch",
    )
    _error(
        errors,
        node.get("node_binding")
        == {
            "path": f"{ADJUDICATION_PACKAGE_RELATIVE}/proposed-node.json",
            "sha256": EXPECTED_PARENT_HASHES[f"{ADJUDICATION_PACKAGE_RELATIVE}/proposed-node.json"],
            "node_id": NODE_ID,
        },
        "node_parent_binding_mismatch",
    )
    for key in (
        "external_source_warrant_changed",
        "standalone_claim_warrant_changed",
        "node_warrant_changed",
        "brittleness_recalculated",
        "score_changed",
    ):
        _error(errors, node.get(key) is False, f"node_review_applied_change:{key}")

    _error(errors, len(brittleness) == 1, "brittleness_review_count_mismatch")
    brittle = brittleness[0] if brittleness else {}
    _error(
        errors,
        brittle.get("review_item_id") == "COMPOBS-NWB-REV-15"
        and brittle.get("review_item_type") == "BRITTLENESS_ELIGIBILITY"
        and brittle.get("node_id") == NODE_ID
        and brittle.get("canonical_array_version") == "v0.4"
        and brittle.get("node_present_in_canonical_graph") is False
        and brittle.get("node_present_in_brittleness_register") is False
        and brittle.get("node_present_in_node_warrant_register") is False
        and brittle.get("current_brittleness_score") is None
        and brittle.get("current_brittleness_band") is None
        and brittle.get("proposed_brittleness_score") is None
        and brittle.get("proposed_brittleness_band") is None
        and brittle.get("proposed_score_change") is None
        and brittle.get("numeric_recalculation_eligible") is False
        and brittle.get("proposed_outcome") == "DEFER_COMPOBS_1_BRITTLENESS_SCORING_UNTIL_SEPARATE_GRAPH_INTEGRATION_REVIEW"
        and brittle.get("recommended_human_disposition") == "ACCEPT_PROPOSED"
        and brittle.get("review_status") == "PENDING"
        and brittle.get("brittleness_recalculated") is False
        and brittle.get("score_changed") is False
        and brittle.get("claim_graph_modified") is False
        and brittle.get("base_array_seed_modified") is False,
        "brittleness_eligibility_mismatch",
    )

    boundaries = {str(item.get("boundary_id")): item for item in boundary_readback}
    _error(errors, len(boundary_readback) == 9 and set(boundaries) == BOUNDARY_IDS, "boundary_readback_roster_mismatch")
    for boundary_id in sorted(BOUNDARY_IDS):
        row = boundaries.get(boundary_id, {})
        parent = parent_boundaries.get(boundary_id, {})
        for key, value in parent.items():
            _error(errors, row.get(key) == value, f"boundary_parent_mismatch:{boundary_id}:{key}")
        boundary_warrants = [item for item in warrants.values() if item.get("boundary_id") == boundary_id]
        fragment_ids = {str(item.get("claim_fragment_id")) for item in boundary_warrants}
        _error(errors, set(row.get("claim_fragment_ids", [])) == fragment_ids, f"boundary_fragment_roster_mismatch:{boundary_id}")
        _error(
            errors,
            row.get("proposed_bounded_standalone_claim_warrant_count") == len(fragment_ids & GRANT_FRAGMENT_IDS)
            and row.get("review_status") == "PENDING"
            and row.get("node_warrant_changed") is False
            and row.get("brittleness_recalculated") is False
            and row.get("score_changed") is False,
            f"boundary_review_state_mismatch:{boundary_id}",
        )
    _error(
        errors,
        boundaries.get("CB-COMPOBS-009", {}).get("relation_warrant_count") == 0
        and boundaries.get("CB-COMPOBS-009", {}).get("proposed_bounded_standalone_claim_warrant_count") == 0,
        "cb_compobs_009_promoted",
    )

    _error(
        errors,
        fault_readback
        == {
            "artifact": "computational-observability-fault-routing-readback-v0.1",
            "node_id": NODE_ID,
            "fault_mapping_status": "NO_DIRECT_FAULT_BINDING_IDENTIFIED_IN_FROZEN_PARENT_ARTIFACTS",
            "mapped_fault_ids": [],
            "mapped_fault_count": 0,
            "fault_status_change_count": 0,
            "fault_closure_count": 0,
            "interpretation": "The package does not invent a fault mapping. Any future fault association requires a separate evidence-bound review against the fault ledger and Linear system of record.",
        },
        "fault_routing_readback_mismatch",
    )
    expected_event = {
        "event_id": "COMPOBS-NODE-WARRANT-BRITTLENESS-REVIEW-PREP-0001",
        "occurred_at": CREATED_AT,
        "event_type": "HUMAN_REVIEW_PACKAGE_PREPARED",
        "summary": "Prepared fifteen pending recommendations: four bounded standalone claim-warrant grants, nine standalone claim-warrant withholdings, one node-warrant withholding, and one no-score brittleness deferral. No recommendation was accepted or applied.",
        "human_review_completed": False,
        "pending_review_item_count": 15,
        "proposed_bounded_standalone_claim_warrant_grant_count": 4,
        "proposed_node_warrant_grant_count": 0,
        "proposed_numeric_brittleness_change_count": 0,
        "standalone_claim_warrant_changed": False,
        "node_warrant_changed": False,
        "brittleness_recalculated": False,
        "score_changed": False,
        "claim_graph_modified": False,
        "fault_statuses_changed": False,
        "fault_closed": False,
        "monograph_edited": False,
        "publication_authorized": False,
        "commit_created": False,
        "pushed": False,
    }
    _error(errors, events == [expected_event], "resolution_event_mismatch")

    _error(errors, set(lock.get("review_item_ids", [])) == REVIEW_IDS, "lock_review_roster_mismatch")
    _error(errors, set(lock.get("claim_fragment_ids", [])) == FRAGMENT_IDS, "lock_fragment_roster_mismatch")
    for name, obj in (("lock", lock), ("manifest", manifest), ("contract", contract), ("state", state)):
        _error(
            errors,
            set(obj.get("proposed_bounded_claim_warrant_fragment_ids", [])) == GRANT_FRAGMENT_IDS,
            f"proposed_grant_roster_mismatch:{name}",
        )
    for name in sorted(PROHIBITED_PATHS):
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")

    return {
        "valid": not errors,
        "status": STATUS if not errors else "INVALID_COMPOBS_1_NODE_WARRANT_BRITTLENESS_REVIEW",
        "errors": sorted(set(errors)),
        "next_gate": NEXT_GATE,
        "claim_review_count": len(claim_rows),
        "node_review_count": len(node_rows),
        "brittleness_eligibility_review_count": len(brittleness),
        "pending_review_item_count": 15,
        "proposed_bounded_standalone_claim_warrant_grant_count": len(proposed_grants),
        "proposed_standalone_claim_warrant_withhold_count": len(claim_rows) - len(proposed_grants),
        "proposed_node_warrant_grant_count": 0,
        "proposed_numeric_brittleness_change_count": 0,
        "mapped_fault_count": 0,
        "standalone_claim_warrant_change_count": 0,
        "node_warrant_change_count": 0,
        "brittleness_recalculated": False,
        "score_change_count": 0,
        "claim_graph_modified": False,
        "fault_status_change_count": 0,
    }

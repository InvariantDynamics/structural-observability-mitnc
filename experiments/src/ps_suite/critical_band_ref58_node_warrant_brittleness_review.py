"""Validate the pending REF-5 / REF-8 node-warrant and brittleness review."""

from __future__ import annotations

from datetime import datetime
import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

from ps_suite.critical_band_ref58_edge_warrant_integration import (
    validate_ref58_edge_warrant_integration_package,
)
from ps_suite.critical_band_ref58_internal_adjudication import (
    validate_critical_band_ref58_internal_adjudication,
)
from ps_suite.critical_band_ref58_typed_edge_proposals import sha256_file
from ps_suite.epistemic_array_seed_v03 import validate_epistemic_array_seed_v03


REVIEW_STATUS = "READY_FOR_HUMAN_REF58_NODE_WARRANT_AND_BRITTLENESS_REVIEW_NOT_REVIEWED"
NEXT_GATE = "HUMAN_REF58_NODE_WARRANT_AND_BRITTLENESS_REVIEW_DECISION"
PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-node-warrant-brittleness-review-ref-5-ref-8-v0.1"
)
EDGE_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-warrant-integration-ref-5-ref-8-v0.1"
)
ARRAY_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.3"
)
ARRAY_ARTIFACTS_RELATIVE = ARRAY_PACKAGE_RELATIVE / "artifacts"
ADJUDICATION_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-internal-adjudication-ref-5-ref-8-v0.1"
)
CONTRACT_SHA256 = "1acefc32a0ec8992465ad34ebded03af3a3ade2748a80216d8ab6986ce7ffab4"
LOCK_SHA256 = "88355578a8c6c71464e2a7dd437eb03fe9a892d5829175cb659e51a5dd306d08"

EXPECTED_PARENT_BINDINGS = {
    f"{EDGE_PACKAGE_RELATIVE}/manifest.json": "29d38aa04c14d97c6b3146e10c2d7f684678077d48a341f4459a5a93826d7b23",
    f"{EDGE_PACKAGE_RELATIVE}/integration.lock.json": "d01434ec0ec498b58f3550417318d7daeb564d869f3ac33aee44e35fd63a7257",
    f"{EDGE_PACKAGE_RELATIVE}/edge-warrants.jsonl": "7918d5147abf79557aceb67cd700c7a48724442091a39aa60e535b646a3fc173",
    f"{EDGE_PACKAGE_RELATIVE}/claim-edge-warrant-summary.jsonl": "ef81dfd6d5266c4b82fc278db3aaa1bb821a94cf76dc0d433d4842544765c100",
    f"{EDGE_PACKAGE_RELATIVE}/deferred-no-edge-readback.jsonl": "ac6018a6cb374e1fdac31fd20d78950d049b1ea29fb36737a52255e0c04831ea",
    f"{ARRAY_ARTIFACTS_RELATIVE}/manifest-v0.3.json": "3c062561cd575ea15019bcdaf9fe5dab697ac66c49bb8d6a9467085cc16a9e1b",
    f"{ARRAY_ARTIFACTS_RELATIVE}/seed.lock.json": "d2ea8c925f7c2fd8dbfb249fca6ffeb8ebc1556b819afc19190d530dbe2be827",
    f"{ARRAY_ARTIFACTS_RELATIVE}/claim-graph-spine-data.json": "db8e62055a0a7802c37b525be3bc82e97536789fa6b316c61fa9b631e4aa3479",
    f"{ARRAY_ARTIFACTS_RELATIVE}/node-brittleness.jsonl": "942fd9cff939430bddb5dd4b5497f569d014764d766829051a3ff8b378d9899e",
    f"{ARRAY_ARTIFACTS_RELATIVE}/node-warrant-status.jsonl": "f111e93f571fdba09f9b03f3ecaf1331b48499c567e0fcae23efb7c17f02df06",
    f"{ARRAY_ARTIFACTS_RELATIVE}/claim-warrant-status.jsonl": "845d12aa6afd17fe77a74fc15faa893f9c6b84cadd0e713e261ff5aedfdfa415",
    f"{ADJUDICATION_PACKAGE_RELATIVE}/manifest.json": "3fdb61cc66fa2b3322cdbd79d98289405c1b15292f8c7b8325e41bb7c11fc239",
    f"{ADJUDICATION_PACKAGE_RELATIVE}/adjudication.lock.json": "e44733ba4336548ff3b8c7095a4e9b4b6bebdd36c4629e2cf165f7b93e384ca0",
    f"{ADJUDICATION_PACKAGE_RELATIVE}/selected-internal-anchors.jsonl": "81a27533bdeccf174f96e29224eb057551c238fc99cd7086d6823b6a66689cc8",
    f"{ADJUDICATION_PACKAGE_RELATIVE}/adjudication-state.json": "d96fc93007eccdcd2f8ae6b1cedfa6849d21b6f6b1219f1b40c3e13877229954",
}
EXPECTED_LOCK_PARENT_BINDINGS = {
    "edge_warrant_manifest_sha256": "29d38aa04c14d97c6b3146e10c2d7f684678077d48a341f4459a5a93826d7b23",
    "edge_warrant_lock_sha256": "d01434ec0ec498b58f3550417318d7daeb564d869f3ac33aee44e35fd63a7257",
    "edge_warrants_sha256": "7918d5147abf79557aceb67cd700c7a48724442091a39aa60e535b646a3fc173",
    "claim_edge_summary_sha256": "ef81dfd6d5266c4b82fc278db3aaa1bb821a94cf76dc0d433d4842544765c100",
    "deferred_no_edge_sha256": "ac6018a6cb374e1fdac31fd20d78950d049b1ea29fb36737a52255e0c04831ea",
    "array_manifest_sha256": "3c062561cd575ea15019bcdaf9fe5dab697ac66c49bb8d6a9467085cc16a9e1b",
    "array_lock_sha256": "d2ea8c925f7c2fd8dbfb249fca6ffeb8ebc1556b819afc19190d530dbe2be827",
    "claim_graph_spine_sha256": "db8e62055a0a7802c37b525be3bc82e97536789fa6b316c61fa9b631e4aa3479",
    "node_brittleness_sha256": "942fd9cff939430bddb5dd4b5497f569d014764d766829051a3ff8b378d9899e",
    "node_warrant_status_sha256": "f111e93f571fdba09f9b03f3ecaf1331b48499c567e0fcae23efb7c17f02df06",
    "claim_warrant_status_sha256": "845d12aa6afd17fe77a74fc15faa893f9c6b84cadd0e713e261ff5aedfdfa415",
    "adjudication_manifest_sha256": "3fdb61cc66fa2b3322cdbd79d98289405c1b15292f8c7b8325e41bb7c11fc239",
    "adjudication_lock_sha256": "e44733ba4336548ff3b8c7095a4e9b4b6bebdd36c4629e2cf165f7b93e384ca0",
    "selected_internal_anchors_sha256": "81a27533bdeccf174f96e29224eb057551c238fc99cd7086d6823b6a66689cc8",
    "adjudication_state_sha256": "d96fc93007eccdcd2f8ae6b1cedfa6849d21b6f6b1219f1b40c3e13877229954",
}
EXPECTED_REVIEW_HASHES = {
    "README.md": "596e2a4ed998571b393a95c8b8aa0e0fcb2d3cc9f3a5946cf627cc2cf25f7304",
    "review-contract.json": CONTRACT_SHA256,
    "node-warrant-review-register.jsonl": "46f4945a5212604b99b5b11a77aee67ab1b727226579b90b699ed9fecce082db",
    "brittleness-recalculation-proposals.jsonl": "1ae52338ad23503238d8f285c862df951f704604c93827774d40259aca9fa564",
    "review-brief.md": "36bd29ea3f8e9959f161bdebb71f29d8b0629483880a4e89134760c6f3f6ce86",
    "review-checklist.md": "232aca3dc824e2a042d06c8206b8b7f4f24b698c404bf1904403dfc0acf368d7",
    "decision-record.schema.json": "5763e43ddf74a3c44f378e0dc1f6986628bbcf56e0fac86c34b806eaa53e09a9",
    "decision-record.template.json": "f2ca1f3db04215835d6168c572c41c0569c08c90e8ef6933af18579071e15205",
    "review-state.json": "59568011cdb7fa4c82950432267ddd915a56c3d4b7ec9f383acf8f1059d8cb0d",
    "fault-routing-readback.jsonl": "2cf0c59e88e3d478f0c64d9e9c4d47f8d0489897bf1f94b7dfd1fc442239641c",
    "resolution-events.jsonl": "65db99cacd83df973f47ed4e2c5ec1604ab079d9b0ffdc6e97ef33b7d40cdd2c",
}

REVIEW_IDS = {f"REF58-NWB-REV-{value:02d}" for value in range(1, 14)}
CLAIM_REVIEW_IDS = {f"REF58-NWB-REV-{value:02d}" for value in range(1, 10)}
NODE_REVIEW_IDS = {"REF58-NWB-REV-10", "REF58-NWB-REV-11"}
BRITTLENESS_REVIEW_IDS = {"REF58-NWB-REV-12", "REF58-NWB-REV-13"}
FRAGMENT_IDS = {
    *(f"REF5-FRAGMENT-{value:02d}" for value in range(1, 5)),
    *(f"REF8-FRAGMENT-{value:02d}" for value in range(1, 6)),
}
NODE_IDS = {"REF-5", "REF-8"}
EXPECTED_FAULT_STATUSES = {"F04": "In Review", "F18": "Backlog", "F33": "Backlog"}
COMPONENT_KEYS = {
    "internal_grounding_gap",
    "citation_resolution_gap",
    "direct_external_gap",
    "method_gap",
    "rival_gap",
    "role_diversity_gap",
    "candidate_volume_gap",
    "inherited_provenance_gap",
}
EXPECTED_SCORES = {
    "REF-5": (97, "Critical", 27, "Medium", -70),
    "REF-8": (92, "Critical", 25, "Medium", -67),
}
EXPECTED_COUNTS = {
    "claim_review_count": 9,
    "node_review_count": 2,
    "brittleness_review_count": 2,
    "total_review_item_count": 13,
    "pending_review_item_count": 13,
    "recommended_accept_proposed_count": 13,
    "proposed_standalone_claim_warrant_grant_count": 0,
    "proposed_node_warrant_grant_count": 0,
    "proposed_brittleness_change_count": 2,
}
EXPECTED_CONTRACT_AUTHORITY = {
    "edge_warrants_integrated_by_parent": True,
    "human_node_warrant_review_completed": False,
    "external_source_warrant_changed": False,
    "standalone_claim_warrant_changed": False,
    "node_warrant_changed": False,
    "brittleness_recalculated": False,
    "fault_statuses_changed": False,
    "faults_closed": False,
    "claim_graph_seed_modified": False,
    "base_array_seed_modified": False,
    "monograph_edited": False,
    "scientific_result_created": False,
    "action_authority_granted": False,
    "publication_authorized": False,
    "commit_created": False,
    "pushed": False,
}
EXPECTED_DECISION_AUTHORITY = {
    key: value
    for key, value in EXPECTED_CONTRACT_AUTHORITY.items()
    if key != "human_node_warrant_review_completed"
}
EXPECTED_MANIFEST_PATHS = {
    "experiments/src/ps_suite/critical_band_ref58_node_warrant_brittleness_review.py",
    "experiments/scripts/validate_critical_band_ref58_node_warrant_brittleness_review.py",
    "experiments/tests/test_critical_band_ref58_node_warrant_brittleness_review.py",
    *{f"{PACKAGE_RELATIVE}/{name}" for name in EXPECTED_REVIEW_HASHES},
    f"{PACKAGE_RELATIVE}/review.lock.json",
}
PROHIBITED_PATHS = {
    "decision-record.json",
    "external-source-warrants.jsonl",
    "standalone-claim-warrants.jsonl",
    "node-warrants.jsonl",
    "node-warrant-changes.jsonl",
    "brittleness-recalculation.json",
    "brittleness-overlay.jsonl",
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


def _timestamp(value: Any) -> datetime | None:
    if not isinstance(value, str):
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    return parsed if parsed.tzinfo is not None else None


def _band(score: int) -> str:
    return "Critical" if score >= 75 else "High" if score >= 50 else "Medium" if score >= 25 else "Low"


def _manifest_path(relative: str, package_dir: Path, repo_root: Path) -> Path:
    path = Path(relative)
    try:
        child = path.relative_to(PACKAGE_RELATIVE)
    except ValueError:
        return repo_root / path
    return package_dir / child


def _decision_result(status: str, errors: list[str]) -> dict[str, Any]:
    return {
        "status": status,
        "errors": errors,
        "review_completed": status
        in {
            "ACCEPT_REF58_NODE_WARRANT_BRITTLENESS_REVIEW",
            "REVISE_REF58_NODE_WARRANT_BRITTLENESS_REVIEW",
            "REJECT_REF58_NODE_WARRANT_BRITTLENESS_REVIEW",
        },
        "eligible_for_separate_integration": status
        == "ACCEPT_REF58_NODE_WARRANT_BRITTLENESS_REVIEW",
        "external_source_warrant_changed": False,
        "standalone_claim_warrant_changed": False,
        "node_warrant_changed": False,
        "brittleness_recalculated": False,
        "fault_statuses_changed": False,
        "faults_closed": False,
        "claim_graph_seed_modified": False,
        "base_array_seed_modified": False,
        "monograph_edited": False,
        "scientific_result_created": False,
        "action_authority_granted": False,
        "publication_authorized": False,
        "commit_created": False,
        "pushed": False,
    }


def assess_ref58_node_warrant_brittleness_review_decision(
    record: Mapping[str, Any],
) -> dict[str, Any]:
    """Assess human review completeness without applying any recommendation."""

    if record.get("artifact") != "critical-band-ref58-node-warrant-brittleness-review-decision-v0.1":
        return _decision_result("INVALID_REVIEW_RECORD", ["identity_mismatch"])
    if record.get("parent_contract_sha256") != CONTRACT_SHA256:
        return _decision_result("INVALID_REVIEW_RECORD", ["parent_binding_mismatch"])
    if _mapping(record.get("authority_boundary")) != EXPECTED_DECISION_AUTHORITY:
        return _decision_result("INVALID_REVIEW_RECORD", ["review_exceeds_authority"])
    items = [_mapping(item) for item in _sequence(record.get("review_items"))]
    if len(items) != 13 or {str(item.get("id")) for item in items} != REVIEW_IDS:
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
        "REJECT_REF58_NODE_WARRANT_BRITTLENESS_REVIEW"
        if "REJECT" in dispositions
        else "REVISE_REF58_NODE_WARRANT_BRITTLENESS_REVIEW"
        if "REVISE" in dispositions
        else "ACCEPT_REF58_NODE_WARRANT_BRITTLENESS_REVIEW"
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


def validate_ref58_node_warrant_brittleness_review_package(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate pending recommendations and prove that none was applied."""

    errors: list[str] = []
    required = set(EXPECTED_REVIEW_HASHES) | {"review.lock.json", "manifest.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    if errors:
        return {"valid": False, "status": "INVALID_REF58_NODE_WARRANT_BRITTLENESS_REVIEW", "errors": errors}

    edge_package = repo_root / EDGE_PACKAGE_RELATIVE
    array_package = repo_root / ARRAY_PACKAGE_RELATIVE
    array_dir = repo_root / ARRAY_ARTIFACTS_RELATIVE
    adjudication_package = repo_root / ADJUDICATION_PACKAGE_RELATIVE
    edge_result = validate_ref58_edge_warrant_integration_package(edge_package, repo_root)
    array_result = validate_epistemic_array_seed_v03(array_package, repo_root)
    adjudication_result = validate_critical_band_ref58_internal_adjudication(adjudication_package, repo_root)
    _error(
        errors,
        edge_result.get("valid") is True
        and edge_result.get("edge_warrant_count") == 9
        and edge_result.get("external_source_warrant_count") == 0
        and edge_result.get("full_claim_warrant_count") == 0
        and edge_result.get("node_warrant_change_count") == 0,
        "parent_edge_warrant_integration_invalid",
    )
    _error(errors, array_result.get("valid") is True, "parent_array_seed_invalid")
    _error(errors, adjudication_result.get("valid") is True, "parent_internal_adjudication_invalid")

    contract = _object(package_dir / "review-contract.json")
    lock = _object(package_dir / "review.lock.json")
    state = _object(package_dir / "review-state.json")
    schema = _object(package_dir / "decision-record.schema.json")
    template = _object(package_dir / "decision-record.template.json")
    manifest = _object(package_dir / "manifest.json")
    review_rows = _jsonl(package_dir / "node-warrant-review-register.jsonl")
    brittleness = _jsonl(package_dir / "brittleness-recalculation-proposals.jsonl")
    faults = _jsonl(package_dir / "fault-routing-readback.jsonl")
    events = _jsonl(package_dir / "resolution-events.jsonl")

    for name, expected in EXPECTED_REVIEW_HASHES.items():
        _error(errors, sha256_file(package_dir / name) == expected, f"locked_review_hash_mismatch:{name}")
    _error(errors, sha256_file(package_dir / "review.lock.json") == LOCK_SHA256, "unexpected_review_lock_hash")
    _error(errors, _mapping(lock.get("review_files_sha256")) == EXPECTED_REVIEW_HASHES, "review_file_lock_roster_mismatch")
    _error(errors, _mapping(lock.get("parent_bindings")) == EXPECTED_LOCK_PARENT_BINDINGS, "lock_parent_binding_roster_mismatch")
    contract_parents = {
        str(_mapping(item).get("path")): str(_mapping(item).get("sha256"))
        for item in _sequence(contract.get("parent_bindings"))
    }
    _error(errors, contract_parents == EXPECTED_PARENT_BINDINGS, "contract_parent_binding_roster_mismatch")
    for relative, expected in EXPECTED_PARENT_BINDINGS.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent_binding:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_binding_hash_mismatch:{relative}")

    try:
        Draft202012Validator.check_schema(schema)
    except Exception:
        errors.append("invalid_decision_schema")
    template_errors = list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(template))
    _error(errors, not template_errors, "decision_template_schema_invalid")
    _error(
        errors,
        assess_ref58_node_warrant_brittleness_review_decision(template).get("status") == "PENDING_REVIEW",
        "decision_template_not_pending",
    )

    summaries = {
        str(row.get("claim_fragment_id")): row
        for row in _jsonl(edge_package / "claim-edge-warrant-summary.jsonl")
    }
    warrants = _jsonl(edge_package / "edge-warrants.jsonl")
    deferred = _jsonl(edge_package / "deferred-no-edge-readback.jsonl")
    claim_reviews = [row for row in review_rows if row.get("review_item_type") == "STANDALONE_CLAIM_WARRANT"]
    node_reviews = [row for row in review_rows if row.get("review_item_type") == "NODE_WARRANT"]
    _error(
        errors,
        len(claim_reviews) == 9
        and {str(row.get("review_item_id")) for row in claim_reviews} == CLAIM_REVIEW_IDS
        and {str(row.get("claim_fragment_id")) for row in claim_reviews} == FRAGMENT_IDS
        and len(node_reviews) == 2
        and {str(row.get("review_item_id")) for row in node_reviews} == NODE_REVIEW_IDS
        and {str(row.get("node_id")) for row in node_reviews} == NODE_IDS,
        "warrant_review_identity_roster_mismatch",
    )
    for row in claim_reviews:
        fragment_id = str(row.get("claim_fragment_id"))
        parent = _mapping(summaries.get(fragment_id))
        _error(
            errors,
            row.get("node_id") == parent.get("node_id")
            and row.get("edge_warrant_ids") == parent.get("edge_warrant_ids")
            and row.get("warrant_classes") == parent.get("warrant_classes")
            and row.get("positive_edge_warrant_count") == parent.get("positive_support_edge_count")
            and row.get("boundary_edge_warrant_count") == parent.get("non_positive_boundary_count")
            and row.get("remaining_gap") == parent.get("remaining_gap")
            and str(row.get("proposed_outcome")).startswith("WITHHOLD_STANDALONE_CLAIM_WARRANT")
            and row.get("recommended_human_disposition") == "ACCEPT_PROPOSED"
            and row.get("review_status") == "PENDING"
            and row.get("external_source_warrant_changed") is False
            and row.get("standalone_claim_warrant_changed") is False
            and row.get("node_warrant_changed") is False
            and row.get("brittleness_recalculated") is False,
            f"claim_review_binding_or_boundary_mismatch:{fragment_id}",
        )
        _error(
            errors,
            _mapping(row.get("parent_summary_binding"))
            == {
                "path": f"{EDGE_PACKAGE_RELATIVE}/claim-edge-warrant-summary.jsonl",
                "sha256": EXPECTED_PARENT_BINDINGS[f"{EDGE_PACKAGE_RELATIVE}/claim-edge-warrant-summary.jsonl"],
                "claim_fragment_id": fragment_id,
            },
            f"claim_review_parent_binding_mismatch:{fragment_id}",
        )

    warrants_by_node = {
        node_id: [row for row in warrants if row.get("node_id") == node_id]
        for node_id in NODE_IDS
    }
    anchors = {str(row.get("anchor_id")): row for row in _jsonl(adjudication_package / "selected-internal-anchors.jsonl")}
    exact_anchor_ids = {"REF-5": "ANCHOR-SUP-REF-5-02", "REF-8": "ANCHOR-SUP-REF-8-02"}
    for node_review in node_reviews:
        node_id = str(node_review.get("node_id"))
        node_warrants = warrants_by_node[node_id]
        expected_fragments = sorted(str(row.get("claim_fragment_id")) for row in node_warrants)
        expected_warrants = sorted(str(row.get("warrant_id")) for row in node_warrants)
        anchor_id = exact_anchor_ids[node_id]
        anchor = _mapping(anchors.get(anchor_id))
        _error(
            errors,
            node_review.get("claim_fragment_ids") == expected_fragments
            and node_review.get("edge_warrant_ids") == expected_warrants
            and node_review.get("edge_warrant_count") == len(node_warrants)
            and node_review.get("positive_edge_warrant_count") == sum(row.get("positive_support_counting") is True for row in node_warrants)
            and node_review.get("boundary_edge_warrant_count") == sum(row.get("positive_support_counting") is False for row in node_warrants)
            and node_review.get("standalone_claim_warrant_count") == 0
            and node_review.get("exact_primary_internal_anchor_ids") == [anchor_id]
            and str(node_review.get("proposed_outcome")).startswith("WITHHOLD_")
            and node_review.get("recommended_human_disposition") == "ACCEPT_PROPOSED"
            and node_review.get("review_status") == "PENDING"
            and node_review.get("external_source_warrant_changed") is False
            and node_review.get("standalone_claim_warrant_changed") is False
            and node_review.get("node_warrant_changed") is False
            and node_review.get("brittleness_recalculated") is False,
            f"node_review_count_or_authority_mismatch:{node_id}",
        )
        _error(
            errors,
            anchor.get("node_id") == node_id
            and anchor.get("fit_class") == "EXACT_PRIMARY"
            and anchor.get("anchor_role") == "EXACT_DIRECT_SOURCE_VERIFIED_PRIMARY"
            and anchor.get("citation_markers") == []
            and anchor.get("resolved_internal_reference_ids") == []
            and anchor.get("warrant_status") == "NO_WARRANT"
            and _mapping(node_review.get("internal_anchor_binding"))
            == {
                "path": f"{ADJUDICATION_PACKAGE_RELATIVE}/selected-internal-anchors.jsonl",
                "sha256": EXPECTED_PARENT_BINDINGS[f"{ADJUDICATION_PACKAGE_RELATIVE}/selected-internal-anchors.jsonl"],
            },
            f"node_review_internal_anchor_mismatch:{node_id}",
        )
    ref8_review = next((row for row in node_reviews if row.get("node_id") == "REF-8"), {})
    _error(
        errors,
        ref8_review.get("pra_expansion_resolved") is False
        and "PRA remains unresolved" in str(ref8_review.get("remaining_gap")),
        "ref8_pra_boundary_mismatch",
    )

    raw_nodes = {
        str(row.get("node_id")): row
        for row in _jsonl(array_dir / "node-brittleness.jsonl")
        if row.get("node_id") in NODE_IDS
    }
    proposals = {str(row.get("node_id")): row for row in brittleness}
    _error(
        errors,
        len(brittleness) == 2
        and set(proposals) == NODE_IDS
        and {str(row.get("review_item_id")) for row in brittleness} == BRITTLENESS_REVIEW_IDS,
        "brittleness_review_identity_roster_mismatch",
    )
    for node_id, proposal in proposals.items():
        raw = _mapping(raw_nodes.get(node_id))
        raw_score, raw_band, proposed_score, proposed_band, score_change = EXPECTED_SCORES[node_id]
        raw_components = _mapping(proposal.get("raw_components"))
        proposed_components = _mapping(proposal.get("proposed_components"))
        _error(
            errors,
            set(raw_components) == COMPONENT_KEYS
            and set(proposed_components) == COMPONENT_KEYS
            and sum(int(value) for value in raw_components.values()) == raw_score
            and sum(int(value) for value in proposed_components.values()) == proposed_score
            and all(raw.get(key) == value for key, value in raw_components.items())
            and raw.get("brittleness_score") == proposal.get("raw_score") == raw_score
            and raw.get("brittleness_band") == proposal.get("raw_band") == raw_band
            and proposal.get("raw_seed_version") == "v0.3"
            and proposal.get("proposed_score") == proposed_score
            and proposal.get("proposed_band") == proposed_band == _band(proposed_score)
            and proposal.get("score_change") == score_change == proposed_score - raw_score
            and proposal.get("recommended_human_disposition") == "ACCEPT_PROPOSED"
            and proposal.get("review_status") == "PENDING"
            and proposal.get("score_modified") is False
            and proposal.get("warrant_status_modified") is False
            and "not truth" in str(proposal.get("interpretation_boundary")),
            f"brittleness_score_or_boundary_mismatch:{node_id}",
        )
        _error(
            errors,
            proposed_components.get("internal_grounding_gap") == 0
            and proposed_components.get("citation_resolution_gap") == 25
            and proposed_components.get("direct_external_gap") == 0
            and proposed_components.get("method_gap") == 0
            and proposed_components.get("rival_gap") == 0
            and proposed_components.get("role_diversity_gap") == 0
            and proposed_components.get("candidate_volume_gap") == (2 if node_id == "REF-5" else 0)
            and proposed_components.get("inherited_provenance_gap") == 0,
            f"brittleness_component_proposal_mismatch:{node_id}",
        )

    ref5_inputs = _mapping(proposals.get("REF-5", {}).get("new_evidence_inputs"))
    ref8_inputs = _mapping(proposals.get("REF-8", {}).get("new_evidence_inputs"))
    _error(
        errors,
        ref5_inputs
        == {
            "exact_primary_internal_anchor_count": 1,
            "appraised_core_source_count": 3,
            "warranted_edge_count": 4,
            "positive_edge_warrant_count": 3,
            "boundary_relation_warrant_count": 1,
            "bounded_conceptual_warrant_count": 1,
            "bounded_method_warrant_count": 2,
            "distinct_relation_role_count": 3,
            "candidate_relation_count": 4,
            "resolved_internal_reference_count": 0,
        },
        "ref5_brittleness_evidence_input_mismatch",
    )
    distinct_ref8_sources = {
        str(row.get("external_source_id"))
        for row in warrants_by_node["REF-8"] + deferred
    }
    _error(
        errors,
        ref8_inputs
        == {
            "exact_primary_internal_anchor_count": 1,
            "appraised_source_count": 5,
            "warranted_edge_count": 5,
            "positive_edge_warrant_count": 4,
            "boundary_relation_warrant_count": 1,
            "bounded_architecture_warrant_count": 1,
            "bounded_method_warrant_count": 3,
            "distinct_relation_role_count": 3,
            "preserved_no_edge_candidate_count": 3,
            "distinct_considered_source_count": 7,
            "resolved_internal_reference_count": 0,
        }
        and len(deferred) == 3
        and len(distinct_ref8_sources) == 7
        and all(row.get("edge_warrant_granted") is False for row in deferred),
        "ref8_brittleness_evidence_input_or_deferred_boundary_mismatch",
    )

    _error(errors, _mapping(contract.get("review_counts")) == EXPECTED_COUNTS, "contract_review_count_mismatch")
    for key, value in EXPECTED_COUNTS.items():
        _error(errors, state.get(key) == value and lock.get(key) == value, f"state_or_lock_count_mismatch:{key}")
    _error(errors, _mapping(contract.get("authority_boundary")) == EXPECTED_CONTRACT_AUTHORITY, "contract_authority_boundary_mismatch")
    _error(errors, _mapping(lock.get("authority")) == EXPECTED_CONTRACT_AUTHORITY, "lock_authority_boundary_mismatch")
    _error(errors, _mapping(contract.get("fault_statuses")) == EXPECTED_FAULT_STATUSES, "contract_fault_status_mismatch")
    _error(errors, _mapping(state.get("fault_statuses")) == EXPECTED_FAULT_STATUSES, "state_fault_status_mismatch")
    _error(errors, _mapping(lock.get("fault_statuses")) == EXPECTED_FAULT_STATUSES, "lock_fault_status_mismatch")
    _error(
        errors,
        contract.get("status") == state.get("status") == lock.get("status") == REVIEW_STATUS
        and contract.get("next_gate") == state.get("next_gate") == lock.get("next_gate") == NEXT_GATE
        and state.get("external_source_warrant_change_count") == lock.get("external_source_warrant_change_count") == 0
        and state.get("standalone_claim_warrant_change_count") == lock.get("standalone_claim_warrant_change_count") == 0
        and state.get("node_warrant_change_count") == lock.get("node_warrant_change_count") == 0
        and state.get("brittleness_recalculated") is lock.get("brittleness_recalculated") is False
        and state.get("fault_status_change_count") == lock.get("fault_status_change_count") == 0
        and state.get("fault_closure_count") == lock.get("fault_closure_count") == 0,
        "review_state_or_authority_mismatch",
    )

    faults_by_id = {str(row.get("fault_id")): row for row in faults}
    _error(errors, len(faults) == 3 and set(faults_by_id) == set(EXPECTED_FAULT_STATUSES), "fault_readback_identity_roster_mismatch")
    for fault_id, expected_status in EXPECTED_FAULT_STATUSES.items():
        fault = _mapping(faults_by_id.get(fault_id))
        _error(
            errors,
            fault.get("status_before") == fault.get("status_after") == expected_status
            and fault.get("status_change_authorized") is False
            and fault.get("fault_closed") is False
            and fault.get("next_gate") == NEXT_GATE,
            f"fault_state_mismatch:{fault_id}",
        )
    _error(
        errors,
        len(events) == 1
        and events[0].get("human_review_completed") is False
        and events[0].get("pending_review_item_count") == 13
        and events[0].get("proposed_standalone_claim_warrant_grant_count") == 0
        and events[0].get("proposed_node_warrant_grant_count") == 0
        and events[0].get("proposed_brittleness_change_count") == 2
        and all(
            events[0].get(key) is False
            for key in (
                "external_source_warrant_changed", "standalone_claim_warrant_changed",
                "node_warrant_changed", "brittleness_recalculated", "fault_statuses_changed",
                "fault_closed", "claim_graph_seed_modified", "base_array_seed_modified",
                "monograph_edited", "scientific_result_created", "action_authority_granted",
                "publication_authorized", "commit_created", "pushed",
            )
        ),
        "resolution_event_mismatch",
    )

    manifest_files = {
        str(_mapping(item).get("path")): str(_mapping(item).get("sha256"))
        for item in _sequence(manifest.get("files"))
    }
    _error(errors, set(manifest_files) == EXPECTED_MANIFEST_PATHS, "manifest_file_roster_mismatch")
    for relative, expected in manifest_files.items():
        path = _manifest_path(relative, package_dir, repo_root)
        _error(errors, path.is_file(), f"missing_manifest_file:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"manifest_file_hash_mismatch:{relative}")
    for name in PROHIBITED_PATHS:
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")

    return {
        "valid": not errors,
        "status": REVIEW_STATUS if not errors else "INVALID_REF58_NODE_WARRANT_BRITTLENESS_REVIEW",
        "errors": sorted(set(errors)),
        "claim_review_count": len(claim_reviews),
        "node_review_count": len(node_reviews),
        "brittleness_review_count": len(brittleness),
        "pending_review_item_count": 13,
        "proposed_standalone_claim_warrant_grant_count": 0,
        "proposed_node_warrant_grant_count": 0,
        "proposed_brittleness_change_count": 2,
        "external_source_warrant_change_count": 0,
        "standalone_claim_warrant_change_count": 0,
        "node_warrant_change_count": 0,
        "brittleness_recalculated": False,
        "proposed_scores": {node_id: values[2] for node_id, values in EXPECTED_SCORES.items()},
        "fault_statuses": EXPECTED_FAULT_STATUSES,
        "fault_status_change_count": 0,
        "fault_closure_count": 0,
        "next_gate": NEXT_GATE,
    }

"""Validate the first executed PS-3 natural-frame methods appraisal tranche."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

STATUS = "FIRST_METHODS_APPRAISAL_TRANCHE_COMPLETE_PENDING_TYPED_EDGE_REVIEW"
PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-appraisal-tranche-01-v0.1"
)
LOCK_SHA256 = "ce906da0b5968182f9017177409ad3e7852cf7a2fa664fc9f9b906348a057d4c"
SCHEMA_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-source-matching-review-v0.1"
)
EXPECTED_PARENT_BINDINGS = {
    f"{SCHEMA_PACKAGE_RELATIVE}/source-matching-contract.json": "458a99028d51ad0f6233df5761af22137bcb9df2dff5362cd9978f41d53cc531",
    f"{SCHEMA_PACKAGE_RELATIVE}/review.lock.json": "8d680025b40c5dbee512896961b3018bd4b11c29d458c5a2fb86bb2b6bc478e1",
    f"{SCHEMA_PACKAGE_RELATIVE}/manifest.json": "f56faae1a7a72760beaeb3b3c345c94e273206071cdf92f6eaba333aeb6d483c",
    f"{SCHEMA_PACKAGE_RELATIVE}/first-tranche-claim-register.jsonl": "1deb6cac8ab9bec1104088186ec80d67b2b28a589edcd342ea9e362b54776612",
    f"{SCHEMA_PACKAGE_RELATIVE}/source-candidate.schema.json": "5f3eefd77b3a03b6a154c2ccbcab8f2006719ac6ddaf2bf0d89a2a6431a5ce86",
    f"{SCHEMA_PACKAGE_RELATIVE}/source-appraisal.schema.json": "e5390c1298973b23a1c407e7ebf52f5e14e39982a8a9ee5d06f024c616f09845",
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-methods-source-matching-review-decision-v0.1/decision-record.json": "9fc84fed8e01bcf0300e9e17b188703f811585d186748c36ea81f982bab5180d",
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-methods-source-matching-review-decision-v0.1/decision.lock.json": "ed3df5dc635b19e3aa19c9c52336170bd3b70d1b7282c7c81c622d59da270678",
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-methods-source-matching-review-decision-v0.1/manifest.json": "7d9b36c16060794d211a810578cd280eea1278cc1739e7488d91fd0ebf38f5dc",
}
EXPECTED_PACKAGE_HASHES = {
    "README.md": "54dc6ee89921c1fceeeabe1d6b755ea5a5099dabb90ef1d0010a9af892ada641",
    "search-execution.jsonl": "5af81f7cd554ffb5ace504a524ca325c477f5131baf3177a21fc0cc9425a1a73",
    "source-candidates.jsonl": "cd936e74b41070169cde9f8fa6a061089660d8a5caf379713fe00670c6d94ed3",
    "source-appraisals.jsonl": "47dab3071cd6f254f8e15b4ea4c582ba73904c049726fa0891d8b7149384b3e0",
    "incomplete-items.jsonl": "38aef734aeb335ab688c9ff3c64167280b1ed2c44a412c44b5acfc9ac572af05",
    "claim-source-edge-review.jsonl": "7c4a450663915bfe15116fa05e7b559f40ad481fd89a601a869bc559b230061b",
    "bibliography.bib": "542b9e70790d764d6d7728a8bf1295c2e937506b97081308a9dcfccacd90884a",
    "tranche-report.md": "48cce0f18cace63eea7024063343d98985b15c0a5c801e9f3547923cf8a2acfd",
    "tranche-state.json": "727f997f10a8c2002be0d57fcc284351c506203a180727a3a15bef9907095ef7",
    "fault-findings.jsonl": "dcd43195736f0b799a93c0e274756fd179137577bc5c417f42c187b73df974ab",
    "resolution-events.jsonl": "6fc36ae371eb7f843b51f99448ee48cdef7e496fb90c5c8c0dd84b6146f608be",
}
EXPECTED_FULL_TEXT_HASHES = {
    "NF-SOURCE-CAND-0002": "7d291aa2fc48de8815c8d7af3b71a1a08edea5a7a561163838a240915e283251",
    "NF-SOURCE-CAND-0003": "da1227992d4a308f9f6f9f99893fd7b00c26e6cf757b1372f426074c101ef56b",
    "NF-SOURCE-CAND-0004": "4ae5f7614a58eb4474c8cb94b4a70f634a9f024fadb2c99f1820d99675331fcd",
    "NF-SOURCE-CAND-0005": "d7d8292287f46a27197a41236f442ce4877df449994a9056e7a8dad67475aaf8",
    "NF-SOURCE-CAND-0006": "ef100e28a854ddb910d614b94f94a9ad6c65a3ae9e92d0f44350c5223fe60522",
    "NF-SOURCE-CAND-0008": "f2f2ba5b0789f0638a8b8628a6a5ef4244f13f174ae74a7244fb333eb4fed219",
}
GAP_IDS = {"NF-METHOD-GAP-03", "NF-METHOD-GAP-04"}
CLAIM_IDS = {f"NF-METHOD-CLAIM-R2-{number:02d}" for number in range(1, 6)}
CANDIDATE_IDS = {f"NF-SOURCE-CAND-{number:04d}" for number in range(1, 9)}
APPRAISAL_IDS = {f"NF-SOURCE-APP-{number:04d}" for number in range(1, 7)}
PROHIBITED_PATHS = {
    "node-source-warrants.jsonl",
    "typed-edges.jsonl",
    "brittleness-recalculation.json",
    "result-summary.json",
    "incident-source-selection.json",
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


def _error(errors: list[str], condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def validate_methods_appraisal_tranche_01(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate discovery and appraisals while failing closed on any warrant."""

    errors: list[str] = []
    required = set(EXPECTED_PACKAGE_HASHES) | {"tranche.lock.json", "manifest.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_package_file:{name}")
    if errors:
        return {"valid": False, "status": "INVALID_METHODS_APPRAISAL_TRANCHE", "errors": errors}

    lock = _object(package_dir / "tranche.lock.json")
    state = _object(package_dir / "tranche-state.json")
    manifest = _object(package_dir / "manifest.json")
    searches = _jsonl(package_dir / "search-execution.jsonl")
    candidates = _jsonl(package_dir / "source-candidates.jsonl")
    appraisals = _jsonl(package_dir / "source-appraisals.jsonl")
    incomplete = _jsonl(package_dir / "incomplete-items.jsonl")
    proposals = _jsonl(package_dir / "claim-source-edge-review.jsonl")
    findings = _jsonl(package_dir / "fault-findings.jsonl")
    events = _jsonl(package_dir / "resolution-events.jsonl")

    _error(errors, sha256_file(package_dir / "tranche.lock.json") == LOCK_SHA256, "unexpected_tranche_lock_hash")
    for name, expected in EXPECTED_PACKAGE_HASHES.items():
        _error(errors, sha256_file(package_dir / name) == expected, f"locked_package_file_hash_mismatch:{name}")
    _error(errors, _mapping(lock.get("package_files_sha256")) == EXPECTED_PACKAGE_HASHES, "lock_package_hash_set_mismatch")

    parents = {
        str(_mapping(item).get("path")): str(_mapping(item).get("sha256"))
        for item in lock.get("parent_bindings", [])
    }
    _error(errors, parents == EXPECTED_PARENT_BINDINGS, "parent_binding_set_mismatch")
    for relative, expected in EXPECTED_PARENT_BINDINGS.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent_binding:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_binding_hash_mismatch:{relative}")

    manifest_files = {
        str(_mapping(item).get("path")): str(_mapping(item).get("sha256"))
        for item in manifest.get("files", [])
    }
    for relative, expected in manifest_files.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_manifest_file:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"manifest_file_hash_mismatch:{relative}")

    candidate_schema = _object(repo_root / SCHEMA_PACKAGE_RELATIVE / "source-candidate.schema.json")
    appraisal_schema = _object(repo_root / SCHEMA_PACKAGE_RELATIVE / "source-appraisal.schema.json")
    candidate_validator = Draft202012Validator(candidate_schema, format_checker=FormatChecker())
    appraisal_validator = Draft202012Validator(appraisal_schema, format_checker=FormatChecker())
    for index, record in enumerate(candidates, 1):
        for problem in candidate_validator.iter_errors(record):
            errors.append(f"candidate_schema_error:{index}:{problem.json_path}")
    for index, record in enumerate(appraisals, 1):
        for problem in appraisal_validator.iter_errors(record):
            errors.append(f"appraisal_schema_error:{index}:{problem.json_path}")

    search_ids = {str(item.get("search_id")) for item in searches}
    _error(errors, len(searches) == 8 and len(search_ids) == 8, "search_execution_count_or_identity_mismatch")
    _error(
        errors,
        all(
            set(item.get("gap_ids", [])) <= GAP_IDS
            and bool(item.get("query"))
            and bool(item.get("database_or_index"))
            and bool(item.get("executed_at"))
            and item.get("warrant_status") == "DISCOVERY_METADATA_ONLY"
            for item in searches
        ),
        "search_execution_record_mismatch",
    )

    candidate_map = {str(item.get("candidate_id")): item for item in candidates}
    _error(errors, set(candidate_map) == CANDIDATE_IDS, "candidate_identity_set_mismatch")
    for gap_id in GAP_IDS:
        _error(errors, sum(gap_id in item.get("gap_ids", []) for item in candidates) == 4, f"candidate_gap_count_mismatch:{gap_id}")
    _error(
        errors,
        all(
            item.get("metadata_verified") is True
            and item.get("full_text_appraised") is False
            and item.get("warrant_status") == "NO_WARRANT_METADATA_ONLY"
            and _mapping(item.get("discovery_record")).get("query_or_parent_source") in search_ids
            for item in candidates
        ),
        "candidate_metadata_or_no_warrant_mismatch",
    )
    _error(errors, sum(item.get("full_text_status") == "AVAILABLE" for item in candidates) == 6, "available_full_text_count_mismatch")
    _error(errors, sum(item.get("full_text_status") == "PARTIAL_ONLY" for item in candidates) == 2, "partial_full_text_count_mismatch")

    appraisal_map = {str(item.get("appraisal_id")): item for item in appraisals}
    _error(errors, set(appraisal_map) == APPRAISAL_IDS, "appraisal_identity_set_mismatch")
    _error(errors, {str(item.get("candidate_id")) for item in appraisals} == set(EXPECTED_FULL_TEXT_HASHES), "appraised_candidate_set_mismatch")
    for item in appraisals:
        candidate_id = str(item.get("candidate_id"))
        _error(errors, item.get("full_text_identity_sha256") == EXPECTED_FULL_TEXT_HASHES.get(candidate_id), f"full_text_identity_hash_mismatch:{candidate_id}")
        _error(
            errors,
            item.get("node_warrant_changed") is False
            and item.get("external_source_warrant_granted") is False
            and item.get("scientific_result_created") is False,
            f"appraisal_exceeds_authority:{candidate_id}",
        )
    claim_coverage = {
        claim_id: sum(claim_id in item.get("internal_claim_ids", []) for item in appraisals)
        for claim_id in CLAIM_IDS
    }
    _error(
        errors,
        claim_coverage == {
            "NF-METHOD-CLAIM-R2-01": 0,
            "NF-METHOD-CLAIM-R2-02": 3,
            "NF-METHOD-CLAIM-R2-03": 2,
            "NF-METHOD-CLAIM-R2-04": 1,
            "NF-METHOD-CLAIM-R2-05": 2,
        },
        "claim_appraisal_coverage_mismatch",
    )

    _error(errors, len(incomplete) == 2, "incomplete_item_count_mismatch")
    _error(errors, {item.get("candidate_id") for item in incomplete} == {"NF-SOURCE-CAND-0001", "NF-SOURCE-CAND-0007"}, "incomplete_candidate_set_mismatch")
    _error(errors, all(item.get("status") == "OPEN_FULL_TEXT_IDENTITY_REQUIRED" and item.get("warrant_status") == "NO_WARRANT" for item in incomplete), "incomplete_item_status_mismatch")

    _error(errors, len(proposals) == 10, "edge_proposal_count_mismatch")
    _error(errors, {item.get("claim_id") for item in proposals} == CLAIM_IDS, "edge_proposal_claim_set_mismatch")
    _error(
        errors,
        all(
            item.get("decision_status") == "PENDING_HUMAN_TYPED_EDGE_DECISION"
            and item.get("typed_edge_created") is False
            and item.get("external_source_warrant_granted") is False
            and item.get("node_warrant_changed") is False
            for item in proposals
        ),
        "edge_proposal_authority_mismatch",
    )

    authority = _mapping(state.get("authority_boundary"))
    _error(
        errors,
        state.get("status") == STATUS
        and state.get("search_execution_count") == 8
        and state.get("candidate_source_count") == 8
        and state.get("full_text_appraised_source_count") == 6
        and state.get("incomplete_item_count") == 2
        and state.get("edge_proposal_count") == 10
        and state.get("typed_edge_count") == 0
        and state.get("warranted_edge_count") == 0
        and state.get("brittleness_recalculated") is False
        and state.get("next_gate") == "HUMAN_TYPED_EDGE_DECISION",
        "tranche_state_mismatch",
    )
    _error(
        errors,
        authority.get("literature_search_executed") is True
        and authority.get("candidate_metadata_recorded") is True
        and authority.get("full_text_appraisal_executed") is True
        and all(
            value is False
            for key, value in authority.items()
            if key not in {"literature_search_executed", "candidate_metadata_recorded", "full_text_appraisal_executed"}
        ),
        "authority_boundary_mismatch",
    )
    _error(errors, len(findings) == 1 and findings[0].get("status") == "OPEN_BLOCKING" and findings[0].get("closed") is False, "fault_state_mismatch")
    _error(errors, len(events) == 1 and events[0].get("fault_status_after") == "OPEN_BLOCKING", "resolution_event_mismatch")
    for name in PROHIBITED_PATHS:
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")

    bibliography = (package_dir / "bibliography.bib").read_text(encoding="utf-8")
    for identity in (
        "10.1145/2020408.2020496",
        "10.1007/3-540-44503-X_20",
        "10.1109/SEQUEN.1997.666900",
        "1828/11339",
        "10.1016/j.jclinepi.2010.03.002",
        "10.1136/thx.2006.072348",
        "10.1037/h0031619",
        "21-0048",
    ):
        _error(errors, identity in bibliography, f"bibliography_identity_missing:{identity}")

    return {
        "valid": not errors,
        "status": STATUS if not errors else "INVALID_METHODS_APPRAISAL_TRANCHE",
        "errors": sorted(set(errors)),
        "gap_ids": sorted(GAP_IDS),
        "claim_count": len(CLAIM_IDS),
        "search_execution_count": len(searches),
        "candidate_source_count": len(candidates),
        "full_text_appraised_source_count": len(appraisals),
        "incomplete_item_count": len(incomplete),
        "edge_proposal_count": len(proposals),
        "typed_edge_count": 0,
        "warranted_edge_count": 0,
        "fault_status": "OPEN_BLOCKING",
        "next_gate": "HUMAN_TYPED_EDGE_DECISION",
    }

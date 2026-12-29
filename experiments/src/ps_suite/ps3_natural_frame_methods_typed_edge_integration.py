"""Validate the PS-3 natural-frame methods typed-edge integration overlay."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

from ps_suite.ps3_natural_frame_methods_typed_edge_review import sha256_file
from ps_suite.ps3_natural_frame_methods_typed_edge_review_decision import (
    validate_typed_edge_review_decision_package,
)

INTEGRATION_STATUS = "TYPED_RELATIONS_INTEGRATED_NO_WARRANT_CHANGE"
PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-typed-edge-integration-v0.1"
)
DECISION_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-typed-edge-review-decision-v0.1"
)
REVIEW_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-typed-edge-review-v0.1"
)
APPRAISAL_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-appraisal-tranche-01-v0.1"
)
CLAIM_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-methods-source-matching-review-v0.1"
)
INTEGRATION_LOCK_SHA256 = "ed06bf8efca5699cb7903adde77563218ac0ec623e6f1c8e4db783f5317e4345"
EXPECTED_PARENT_BINDINGS = {
    f"{DECISION_PACKAGE_RELATIVE}/decision-record.json": "88d69c283b349b7abc89ae0cf1f3ed9f8778b2900dc07b59e46f0afd56da847a",
    f"{DECISION_PACKAGE_RELATIVE}/decision.lock.json": "876372ab5c20d61f527f8995d0db70b63e11233f815ac800fbb20117118b7543",
    f"{DECISION_PACKAGE_RELATIVE}/manifest.json": "95d59f5f011502054ea41e8ff71b62850732f71441b02d8079edc45f970829dd",
    f"{REVIEW_PACKAGE_RELATIVE}/edge-review-register.jsonl": "8931d9241e70106fcf57d6507708983b68bfe7b5521ff26ef795f353b4638b20",
    f"{APPRAISAL_PACKAGE_RELATIVE}/source-appraisals.jsonl": "47dab3071cd6f254f8e15b4ea4c582ba73904c049726fa0891d8b7149384b3e0",
    f"{APPRAISAL_PACKAGE_RELATIVE}/source-candidates.jsonl": "cd936e74b41070169cde9f8fa6a061089660d8a5caf379713fe00670c6d94ed3",
    f"{APPRAISAL_PACKAGE_RELATIVE}/incomplete-items.jsonl": "38aef734aeb335ab688c9ff3c64167280b1ed2c44a412c44b5acfc9ac572af05",
    f"{CLAIM_PACKAGE_RELATIVE}/first-tranche-claim-register.jsonl": "1deb6cac8ab9bec1104088186ec80d67b2b28a589edcd342ea9e362b54776612",
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-monograph-method-addendum-v0.1/natural-frame-empirical-qualification.md": "6ce1210c6d0eb2b0734e5ba5117eda2b2862f8e8ddf588a2cde4c66df8824bee",
    "projects/structural-observability-theory/research-monograph/epistemic-array-evidence-seed-v0.2/artifacts/manifest-v0.2.json": "83cd982202fd0fffbaf438b8c79ae27e580f2f84d63117ca5bb75e0aa799a3d7",
}
EXPECTED_INTEGRATION_HASHES = {
    "README.md": "2299fad820cc5f812cacd975823009172cde1d7cc060b84542678a1d135e7cae",
    "typed-edge.schema.json": "f14bf7f87d19a51f8b283ac301b97659df8632ab87b609539cae145655b33728",
    "typed-edges.jsonl": "5e5fea6198cae4e12c7e1b036b1852f7f77e19a422808c4c35cc1ac8de532588",
    "deferred-edge-gaps.jsonl": "0e66db146d75440c139af28a7d57ded4e06b71b05f64102fd98160b6e705ede9",
    "claim-edge-summary.jsonl": "e1ebb25a0622a6b77658a864eaf3b6f467757737e1653ea21e45c92e7437a8bf",
    "integration-state.json": "2e66e6ccc551ce814b0b86d371e986478a7d24c4418907d066bc8fc91d764dc0",
    "fault-findings.jsonl": "48fd7b310cda7e52efba77018b39aad40bfa9ad8fc32ac30ae34870a47397fc3",
    "resolution-events.jsonl": "1d012a7f62317867c626b3376223060400c3dfc60f0a4e50e3b2c5b1ae816a20",
}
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
EXPECTED_ACTIVE_REVIEW_IDS = {
    "TEDGE-REV-02",
    "TEDGE-REV-03",
    "TEDGE-REV-04",
    "TEDGE-REV-05",
    "TEDGE-REV-06",
    "TEDGE-REV-07",
    "TEDGE-REV-09",
    "TEDGE-REV-10",
}
EXPECTED_DEFERRED_IDS = {"NF-DEFERRED-EDGE-0001", "NF-DEFERRED-EDGE-0002"}
EXPECTED_DEFERRED_REVIEW_IDS = {"TEDGE-REV-01", "TEDGE-REV-08"}
EXPECTED_CLAIM_IDS = {f"NF-METHOD-CLAIM-R2-{number:02d}" for number in range(1, 6)}
EXPECTED_MANIFEST_PATHS = {
    "experiments/src/ps_suite/ps3_natural_frame_methods_typed_edge_integration.py",
    "experiments/scripts/validate_ps3_natural_frame_methods_typed_edge_integration.py",
    "experiments/tests/test_ps3_natural_frame_methods_typed_edge_integration.py",
    *{f"{PACKAGE_RELATIVE}/{name}" for name in EXPECTED_INTEGRATION_HASHES},
    f"{PACKAGE_RELATIVE}/integration.lock.json",
}
PROHIBITED_PATHS = {
    "node-source-warrants.jsonl",
    "external-source-warrants.jsonl",
    "node-warrant-changes.jsonl",
    "brittleness-recalculation.json",
    "claim-graph-mutation.json",
    "array-seed-mutation.json",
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


def _declared_parent_bindings(lock: Mapping[str, Any]) -> dict[str, str]:
    return {
        str(_mapping(item).get("path")): str(_mapping(item).get("sha256"))
        for item in _mapping(lock.get("parent_bindings")).values()
    }


def validate_typed_edge_integration(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate typed relations while keeping warrants and node state unchanged."""

    errors: list[str] = []
    required = set(EXPECTED_INTEGRATION_HASHES) | {"integration.lock.json", "manifest.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_package_file:{name}")
    if errors:
        return {
            "valid": False,
            "status": "INVALID_TYPED_EDGE_INTEGRATION",
            "errors": errors,
        }

    lock = _object(package_dir / "integration.lock.json")
    manifest = _object(package_dir / "manifest.json")
    schema = _object(package_dir / "typed-edge.schema.json")
    state = _object(package_dir / "integration-state.json")
    edges = _jsonl(package_dir / "typed-edges.jsonl")
    deferred = _jsonl(package_dir / "deferred-edge-gaps.jsonl")
    summaries = _jsonl(package_dir / "claim-edge-summary.jsonl")
    findings = _jsonl(package_dir / "fault-findings.jsonl")
    events = _jsonl(package_dir / "resolution-events.jsonl")

    _error(
        errors,
        sha256_file(package_dir / "integration.lock.json") == INTEGRATION_LOCK_SHA256,
        "unexpected_integration_lock_hash",
    )
    _error(
        errors,
        lock.get("status") == INTEGRATION_STATUS
        and state.get("status") == INTEGRATION_STATUS,
        "integration_status_mismatch",
    )
    declared_hashes = {
        str(name): str(value)
        for name, value in _mapping(lock.get("integration_files_sha256")).items()
    }
    _error(
        errors,
        declared_hashes == EXPECTED_INTEGRATION_HASHES,
        "integration_lock_file_set_mismatch",
    )
    for name, expected in EXPECTED_INTEGRATION_HASHES.items():
        _error(
            errors,
            sha256_file(package_dir / name) == expected,
            f"locked_integration_hash_mismatch:{name}",
        )

    declared_parents = _declared_parent_bindings(lock)
    _error(
        errors,
        declared_parents == EXPECTED_PARENT_BINDINGS,
        "parent_binding_set_mismatch",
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

    decision_validation = validate_typed_edge_review_decision_package(
        repo_root / DECISION_PACKAGE_RELATIVE,
        repo_root,
    )
    _error(
        errors,
        decision_validation.get("valid") is True
        and decision_validation.get("accepted_item_count") == 10
        and decision_validation.get("eligible_active_edge_count") == 8,
        "accepted_review_decision_invalid",
    )

    try:
        Draft202012Validator.check_schema(schema)
    except Exception:
        errors.append("invalid_typed_edge_schema")
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    for edge in edges:
        edge_id = str(edge.get("edge_id"))
        _error(
            errors,
            not list(validator.iter_errors(edge)),
            f"typed_edge_schema_invalid:{edge_id}",
        )

    review_register = {
        str(item.get("review_item_id")): item
        for item in _jsonl(repo_root / REVIEW_PACKAGE_RELATIVE / "edge-review-register.jsonl")
    }
    appraisals = {
        str(item.get("appraisal_id")): item
        for item in _jsonl(repo_root / APPRAISAL_PACKAGE_RELATIVE / "source-appraisals.jsonl")
    }
    candidates = {
        str(item.get("candidate_id")): item
        for item in _jsonl(repo_root / APPRAISAL_PACKAGE_RELATIVE / "source-candidates.jsonl")
    }
    incomplete_items = {
        str(item.get("item_id")): item
        for item in _jsonl(repo_root / APPRAISAL_PACKAGE_RELATIVE / "incomplete-items.jsonl")
    }
    claims = {
        str(item.get("claim_id")): item
        for item in _jsonl(repo_root / CLAIM_PACKAGE_RELATIVE / "first-tranche-claim-register.jsonl")
    }

    edge_ids = {str(edge.get("edge_id")) for edge in edges}
    active_review_ids = {str(edge.get("review_item_id")) for edge in edges}
    _error(
        errors,
        len(edges) == 8
        and edge_ids == EXPECTED_EDGE_IDS
        and active_review_ids == EXPECTED_ACTIVE_REVIEW_IDS,
        "typed_edge_identity_set_mismatch",
    )
    for edge in edges:
        edge_id = str(edge.get("edge_id"))
        review = review_register.get(str(edge.get("review_item_id")), {})
        appraisal = appraisals.get(str(edge.get("source_appraisal_id")), {})
        candidate = candidates.get(str(edge.get("source_candidate_id")), {})
        claim = claims.get(str(edge.get("claim_id")), {})
        source_identity = _mapping(candidate.get("source_identity"))
        recorded_identity = _mapping(edge.get("source_identity"))
        _error(errors, bool(review), f"missing_review_binding:{edge_id}")
        _error(errors, bool(appraisal), f"missing_appraisal_binding:{edge_id}")
        _error(errors, bool(candidate), f"missing_candidate_binding:{edge_id}")
        _error(errors, bool(claim), f"missing_claim_binding:{edge_id}")
        _error(
            errors,
            edge.get("proposal_id") == review.get("proposal_id")
            and edge.get("claim_id") == review.get("claim_id")
            and edge.get("source_candidate_id") == review.get("candidate_id")
            and edge.get("source_appraisal_id") == review.get("appraisal_id")
            and edge.get("edge_class") == review.get("proposed_edge_class")
            and edge.get("edge_type") == review.get("proposed_edge_type")
            and edge.get("positive_scope") == review.get("positive_scope")
            and edge.get("explicit_non_support") == review.get("explicit_non_support")
            and edge.get("transfer_or_limitation") == review.get("transfer_or_limitation"),
            f"accepted_review_relation_mismatch:{edge_id}",
        )
        _error(
            errors,
            edge.get("exact_internal_claim") == claim.get("exact_internal_claim")
            and edge.get("internal_anchor") == claim.get("internal_anchor")
            and edge.get("node_ids") == claim.get("node_ids"),
            f"internal_claim_binding_mismatch:{edge_id}",
        )
        _error(
            errors,
            appraisal.get("candidate_id") == edge.get("source_candidate_id")
            and appraisal.get("full_text_identity_sha256")
            == edge.get("full_text_identity_sha256")
            and appraisal.get("polarity") == edge.get("appraisal_polarity"),
            f"source_appraisal_binding_mismatch:{edge_id}",
        )
        _error(
            errors,
            recorded_identity
            == {
                "title": source_identity.get("title"),
                "canonical_identifier_type": source_identity.get(
                    "canonical_identifier_type"
                ),
                "canonical_identifier": source_identity.get("canonical_identifier"),
                "stable_locator": source_identity.get("stable_locator"),
            },
            f"source_identity_binding_mismatch:{edge_id}",
        )
        expected_polarity = (
            "BOUNDED_SUPPORT_WITH_LIMITS"
            if edge.get("edge_class") == "BOUNDED_METHOD_SUPPORT"
            else "LIMITING"
        )
        authority = _mapping(edge.get("authority_boundary"))
        _error(
            errors,
            edge.get("edge_polarity") == expected_polarity
            and edge.get("warrant_status") == "NO_WARRANT_EDGE_TYPED_ONLY"
            and authority.get("typed_edge_created") is True
            and all(
                value is False
                for key, value in authority.items()
                if key != "typed_edge_created"
            ),
            f"typed_edge_authority_mismatch:{edge_id}",
        )

    deferred_ids = {str(item.get("deferred_id")) for item in deferred}
    deferred_review_ids = {str(item.get("review_item_id")) for item in deferred}
    _error(
        errors,
        len(deferred) == 2
        and deferred_ids == EXPECTED_DEFERRED_IDS
        and deferred_review_ids == EXPECTED_DEFERRED_REVIEW_IDS,
        "deferred_edge_identity_set_mismatch",
    )
    for item in deferred:
        deferred_id = str(item.get("deferred_id"))
        review = review_register.get(str(item.get("review_item_id")), {})
        incomplete = incomplete_items.get(str(item.get("incomplete_item_id")), {})
        claim = claims.get(str(item.get("claim_id")), {})
        _error(
            errors,
            review.get("proposed_edge_class") == "DEFERRED_NO_EDGE"
            and item.get("proposal_id") == review.get("proposal_id")
            and item.get("claim_id") == review.get("claim_id")
            and item.get("source_candidate_id") == review.get("candidate_id")
            and item.get("source_candidate_id") == incomplete.get("candidate_id")
            and item.get("exact_internal_claim") == claim.get("exact_internal_claim")
            and item.get("disposition") == "DEFERRED_NO_EDGE"
            and item.get("edge_created") is False
            and item.get("warrant_status") == "NO_WARRANT"
            and item.get("fault_status") == "OPEN",
            f"deferred_edge_binding_mismatch:{deferred_id}",
        )

    summary_by_claim = {str(item.get("claim_id")): item for item in summaries}
    _error(
        errors,
        len(summaries) == 5 and set(summary_by_claim) == EXPECTED_CLAIM_IDS,
        "claim_summary_identity_set_mismatch",
    )
    for claim_id, summary in summary_by_claim.items():
        claim_edges = [edge for edge in edges if edge.get("claim_id") == claim_id]
        claim_deferred = [item for item in deferred if item.get("claim_id") == claim_id]
        _error(
            errors,
            set(_sequence(summary.get("typed_edge_ids")))
            == {edge.get("edge_id") for edge in claim_edges}
            and set(_sequence(summary.get("deferred_ids")))
            == {item.get("deferred_id") for item in claim_deferred}
            and summary.get("bounded_method_support_count")
            == sum(edge.get("edge_class") == "BOUNDED_METHOD_SUPPORT" for edge in claim_edges)
            and summary.get("boundary_or_limitation_count")
            == sum(edge.get("edge_class") == "BOUNDARY_OR_LIMITATION" for edge in claim_edges)
            and summary.get("deferred_no_edge_count") == len(claim_deferred)
            and summary.get("claim_warrant_status") == "NO_WARRANT"
            and summary.get("node_warrant_changed") is False,
            f"claim_summary_count_mismatch:{claim_id}",
        )

    _error(
        errors,
        state.get("review_item_count") == 10
        and state.get("accepted_review_item_count") == 10
        and state.get("typed_edge_count") == 8
        and state.get("bounded_method_support_count") == 5
        and state.get("boundary_or_limitation_count") == 3
        and state.get("deferred_no_edge_count") == 2
        and state.get("distinct_appraised_source_count") == 6
        and state.get("claim_count") == 5
        and state.get("external_source_warrant_count") == 0
        and state.get("node_warrant_change_count") == 0
        and state.get("brittleness_recalculated") is False
        and state.get("claim_graph_seed_modified") is False
        and state.get("base_array_seed_modified") is False
        and state.get("fault_status") == "OPEN_BLOCKING"
        and state.get("fault_closed") is False
        and state.get("publication_authorized") is False
        and state.get("next_gate") == "SEPARATE_EDGE_WARRANT_REVIEW",
        "integration_state_boundary_mismatch",
    )
    _error(
        errors,
        lock.get("typed_edge_count") == 8
        and set(_sequence(lock.get("typed_edge_ids"))) == EXPECTED_EDGE_IDS
        and set(_sequence(lock.get("deferred_edge_ids"))) == EXPECTED_DEFERRED_IDS
        and lock.get("external_source_warrant_count") == 0
        and lock.get("node_warrant_change_count") == 0
        and lock.get("brittleness_recalculated") is False
        and lock.get("claim_graph_seed_modified") is False
        and lock.get("base_array_seed_modified") is False
        and lock.get("fault_status") == "OPEN_BLOCKING"
        and lock.get("fault_closed") is False
        and lock.get("publication_authorized") is False
        and lock.get("next_gate") == "SEPARATE_EDGE_WARRANT_REVIEW",
        "integration_lock_boundary_mismatch",
    )
    _error(
        errors,
        len(findings) == 1
        and findings[0].get("status") == "OPEN_BLOCKING"
        and findings[0].get("closed") is False
        and findings[0].get("warrant_effect") == "NONE",
        "fault_state_mismatch",
    )
    _error(
        errors,
        len(events) == 1
        and events[0].get("typed_edge_created") is True
        and events[0].get("typed_edge_count") == 8
        and events[0].get("external_source_warrant_granted") is False
        and events[0].get("node_warrant_changed") is False
        and events[0].get("brittleness_recalculated") is False
        and events[0].get("fault_status_after") == "OPEN_BLOCKING",
        "resolution_event_mismatch",
    )

    manifest_files = {
        str(_mapping(item).get("path")): str(_mapping(item).get("sha256"))
        for item in _sequence(manifest.get("files"))
    }
    _error(
        errors,
        set(manifest_files) == EXPECTED_MANIFEST_PATHS,
        "manifest_file_set_mismatch",
    )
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
        _error(
            errors,
            not (package_dir / name).exists(),
            f"prohibited_path_present:{name}",
        )

    return {
        "valid": not errors,
        "status": INTEGRATION_STATUS if not errors else "INVALID_TYPED_EDGE_INTEGRATION",
        "errors": sorted(set(errors)),
        "typed_edge_count": len(edges),
        "bounded_method_support_count": sum(
            edge.get("edge_class") == "BOUNDED_METHOD_SUPPORT" for edge in edges
        ),
        "boundary_or_limitation_count": sum(
            edge.get("edge_class") == "BOUNDARY_OR_LIMITATION" for edge in edges
        ),
        "deferred_no_edge_count": len(deferred),
        "external_source_warrant_count": 0,
        "node_warrant_change_count": 0,
        "brittleness_recalculated": False,
        "fault_status": "OPEN_BLOCKING",
        "next_gate": "SEPARATE_EDGE_WARRANT_REVIEW",
    }


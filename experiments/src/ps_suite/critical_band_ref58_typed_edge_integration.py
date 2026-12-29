"""Fail-closed validation for REF-5 / REF-8 typed source-edge integration."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

from ps_suite.critical_band_ref58_typed_edge_proposals import sha256_file
from ps_suite.critical_band_ref58_typed_edge_revision import (
    validate_ref58_typed_edge_revision_package,
)


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-integration-ref-5-ref-8-v0.1"
)
REVISION_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-revision-ref-5-ref-8-v0.1"
)
PROPOSAL_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-proposals-ref-5-ref-8-v0.1"
)
DECISION_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-review-decision-ref-5-ref-8-v0.1"
)
APPRAISAL_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-external-appraisal-ref-5-ref-8-v0.1"
)
ADJUDICATION_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-internal-adjudication-ref-5-ref-8-v0.1"
)
STATUS = "REF58_TYPED_SOURCE_EDGES_INTEGRATED_NO_WARRANT"
NEXT_GATE = "BUILD_REF58_TYPED_SOURCE_EDGE_WARRANT_REVIEW_PACKAGE"
INTEGRATION_LOCK_SHA256 = "cde82e020ad6c737194b12e15cee6bd3f288c5869c2eaab41f05e9e3220d9bc6"

EXPECTED_CONTENT_HASHES = {
    "README.md": "ae9d1378e3f085a842904dacf5ce473fcd5d47c94245556a94cbedf396dd85a0",
    "typed-source-edge.schema.json": "b227288844de9e441c904f6ea6593ca8933062756af1b230342c5656de24b9c6",
    "typed-source-edges.jsonl": "c1306a049c65788f0d710ceecb9c4f4c0dc2eb7be459e8426ccab8298a54fcb6",
    "deferred-no-edge-readback.jsonl": "7365f0fabb38ad09a06c8d01535f565c2722ca8caebba569e2ae3c36ed0cbf98",
    "claim-edge-summary.jsonl": "0c86b8549475107906cf4d3a3fe4ee151cb564be6816c8db88b6882193803dab",
    "fault-routing-readback.jsonl": "ab697a7b7a93b694731a3c34cf40c50ebbffe2ab3d9221799cb92964695c9fbc",
    "integration-state.json": "d203ef9887fc05b136397e52460886644612b38ba667c2fe41a1b2ff259e5b8f",
}
EXPECTED_PARENT_BINDINGS = {
    f"{REVISION_PACKAGE_RELATIVE}/manifest.json": "04bfdedb9b7dd3a2aea92e14ac532317e9d70a097c76e5c71dea1b600864df57",
    f"{REVISION_PACKAGE_RELATIVE}/revision.lock.json": "21b90c191965250f50d97ddf0217e0551fd860445421d6f4f884ad2992cbcf03",
    f"{REVISION_PACKAGE_RELATIVE}/revised-claim-fragment.json": "8df6b7d06309040f676fd5bed505f03d6fef598dd2fba5d98854dbaeb2a6bd77",
    f"{REVISION_PACKAGE_RELATIVE}/revised-edge-proposal.json": "60aec8768c508c56445590d8133a291b7925009e7142673ccf181077e1f24338",
    f"{REVISION_PACKAGE_RELATIVE}/review-resolution-register.jsonl": "b4e987be39b7479b74e0b7e695f4300c8ed974c06155267aaf2f638b47a249d5",
    f"{PROPOSAL_PACKAGE_RELATIVE}/manifest.json": "d2ce3eacabe54c8f860fb48ccdee5dc16a0e8ddf7e8c3a8c38e6a8296107753c",
    f"{PROPOSAL_PACKAGE_RELATIVE}/edge-proposals.lock.json": "236c99ce962a5f74bf4c663a46ab3aa80d3a959fd81e467fe91198f60234bfbd",
    f"{PROPOSAL_PACKAGE_RELATIVE}/claim-fragments.jsonl": "2fee0d1a6ea47d1a791a9711a51ec711b35ce829f610ce019da21972c420b110",
    f"{PROPOSAL_PACKAGE_RELATIVE}/typed-source-edge-proposals.jsonl": "95956b8d890f8315572d8800c61e795d8feb9413f72bd80f3373e47b397510a2",
    f"{PROPOSAL_PACKAGE_RELATIVE}/deferred-no-edge-routes.jsonl": "8ac0868c0a3eb84499add825c3b5fb0e126b839aff4374feba39e604b0d6dd74",
    f"{PROPOSAL_PACKAGE_RELATIVE}/fault-routing-readback.jsonl": "988973c132646abb3ad636b7a9057ec84a7632afabff69947406a3ef8971b1e3",
    f"{DECISION_PACKAGE_RELATIVE}/manifest.json": "e44a0eda5f4916f56c8b87cc155604e1a748e42a93b816e7a2d8ed623da4e5c3",
    f"{DECISION_PACKAGE_RELATIVE}/decision.lock.json": "395d568f76b6c63d0d1e2d68df951d03ccfa3b9a1a53d43a35e6c315e86e666f",
    f"{DECISION_PACKAGE_RELATIVE}/decision-record.json": "17c28e81475bb2daeb1dacd3a742af6daeed57bb83c8655af77d85e608b05a34",
    f"{APPRAISAL_PACKAGE_RELATIVE}/manifest.json": "e8e10055be999147295e5909c807cbd4c676784807eb45349f5af8e90edfd297",
    f"{APPRAISAL_PACKAGE_RELATIVE}/appraisal.lock.json": "023143b3095548cf379369f383c971144cdf1c89bbbf793b1666761494788629",
    f"{APPRAISAL_PACKAGE_RELATIVE}/discovered-source-registry.jsonl": "93f191fd79fe71567d55936e6520cf3c17e3fc7333ed60b7ec12b669a7088cd7",
    f"{APPRAISAL_PACKAGE_RELATIVE}/full-text-source-appraisals.jsonl": "3a1a0714d7863c521a0d09e4f48fa815773b627b84d30870c12fa2100cc43a37",
    f"{APPRAISAL_PACKAGE_RELATIVE}/source-excerpts.jsonl": "e761d71075d50e229d4a1134b8356ccaaf1a9e2bfaf596fce924768f9020e70c",
    f"{ADJUDICATION_PACKAGE_RELATIVE}/manifest.json": "3fdb61cc66fa2b3322cdbd79d98289405c1b15292f8c7b8325e41bb7c11fc239",
    f"{ADJUDICATION_PACKAGE_RELATIVE}/adjudication.lock.json": "e44733ba4336548ff3b8c7095a4e9b4b6bebdd36c4629e2cf165f7b93e384ca0",
    f"{ADJUDICATION_PACKAGE_RELATIVE}/selected-internal-anchors.jsonl": "81a27533bdeccf174f96e29224eb057551c238fc99cd7086d6823b6a66689cc8",
}
EXPECTED_EDGE_IDS = {f"REF58-TYPED-EDGE-{value:04d}" for value in range(1, 10)}
EXPECTED_PROPOSAL_IDS = {f"REF58-EDGE-PROP-{value:04d}" for value in range(1, 10)}
EXPECTED_REVIEW_IDS = {f"REF58-TEDGE-REV-{value:02d}" for value in range(1, 10)}
EXPECTED_FRAGMENT_IDS = {
    *(f"REF5-FRAGMENT-{value:02d}" for value in range(1, 5)),
    *(f"REF8-FRAGMENT-{value:02d}" for value in range(1, 6)),
}
EXPECTED_DEFERRED_IDS = {f"REF58-NOEDGE-{value:04d}" for value in range(1, 4)}
POSITIVE_TYPES = {
    "BOUNDED_CONCEPTUAL_PRECEDENT",
    "BOUNDED_ARCHITECTURE_PRECEDENT",
    "BOUNDED_METHOD_SUPPORT",
}
BOUNDARY_TYPES = {"BOUNDARY_OR_LIMITATION", "GOVERNANCE_BOUNDARY"}
EXPECTED_COUNTS = {
    "selected_nodes": 2,
    "review_items_resolved": 12,
    "typed_edges": 9,
    "bounded_positive_relations": 7,
    "non_positive_boundary_relations": 2,
    "distinct_active_external_sources": 7,
    "claim_fragments": 9,
    "preserved_deferred_no_edge_routes": 3,
    "edge_warrants": 0,
    "node_warrant_changes": 0,
    "brittleness_recalculations": 0,
    "fault_status_changes": 0,
    "fault_closures": 0,
}
EXPECTED_AUTHORITY = {
    "human_edge_review_completed_by_parent": True,
    "required_revision_materialized_by_parent": True,
    "typed_edge_integration_executed": True,
    "typed_source_edges_created": True,
    "external_source_warrant_granted": False,
    "edge_warrants_created": False,
    "node_warrants_changed": False,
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
EXPECTED_EDGE_AUTHORITY = {
    "typed_edge_created": True,
    "external_source_warrant_granted": False,
    "edge_warrant_created": False,
    "node_warrant_changed": False,
    "brittleness_recalculated": False,
    "fault_status_changed": False,
    "fault_closed": False,
    "claim_graph_seed_modified": False,
    "base_array_seed_modified": False,
    "monograph_edited": False,
    "scientific_result_created": False,
    "action_authority_granted": False,
    "publication_authorized": False,
    "commit_created": False,
    "pushed": False,
}
EXPECTED_MANIFEST_PATHS = {
    "experiments/src/ps_suite/critical_band_ref58_typed_edge_integration.py",
    "experiments/scripts/validate_critical_band_ref58_typed_edge_integration.py",
    "experiments/tests/test_critical_band_ref58_typed_edge_integration.py",
    *{f"{PACKAGE_RELATIVE}/{name}" for name in EXPECTED_CONTENT_HASHES},
    f"{PACKAGE_RELATIVE}/integration.lock.json",
}
PROHIBITED_PATHS = {
    "external-source-warrants.jsonl",
    "edge-warrants.jsonl",
    "node-warrants.jsonl",
    "node-warrant-changes.jsonl",
    "brittleness-recalculation.json",
    "fault-status-changes.jsonl",
    "claim-graph-mutation.json",
    "array-seed-mutation.json",
    "monograph-patch.md",
    "publication-package.json",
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


def _source_identity(source: Mapping[str, Any]) -> dict[str, Any]:
    return {
        "title": source.get("title"),
        "authors": source.get("authors"),
        "publication_year": source.get("publication_year"),
        "source_type": source.get("source_type"),
        "venue": source.get("venue"),
        "doi": source.get("doi"),
        "landing_page_url": source.get("landing_page_url"),
        "full_text_sha256": source.get("full_text_sha256"),
    }


def _expected_revision_binding() -> dict[str, Any]:
    return {
        "revision_id": "REF58-REVISION-0001",
        "proposal_revision_id": "REF58-EDGE-PROP-0002-R1",
        "revised_claim_fragment_path": f"{REVISION_PACKAGE_RELATIVE}/revised-claim-fragment.json",
        "revised_claim_fragment_sha256": EXPECTED_PARENT_BINDINGS[
            f"{REVISION_PACKAGE_RELATIVE}/revised-claim-fragment.json"
        ],
        "revised_edge_proposal_path": f"{REVISION_PACKAGE_RELATIVE}/revised-edge-proposal.json",
        "revised_edge_proposal_sha256": EXPECTED_PARENT_BINDINGS[
            f"{REVISION_PACKAGE_RELATIVE}/revised-edge-proposal.json"
        ],
    }


def validate_ref58_typed_edge_integration_package(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate typed relations while preserving every warrant and mutation gate."""

    errors: list[str] = []
    required = set(EXPECTED_CONTENT_HASHES) | {"integration.lock.json", "manifest.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    if errors:
        return {"valid": False, "status": "INVALID_REF58_TYPED_EDGE_INTEGRATION", "errors": errors}

    lock = _object(package_dir / "integration.lock.json")
    manifest = _object(package_dir / "manifest.json")
    state = _object(package_dir / "integration-state.json")
    schema = _object(package_dir / "typed-source-edge.schema.json")
    edges = _jsonl(package_dir / "typed-source-edges.jsonl")
    deferred = _jsonl(package_dir / "deferred-no-edge-readback.jsonl")
    summaries = _jsonl(package_dir / "claim-edge-summary.jsonl")
    faults = _jsonl(package_dir / "fault-routing-readback.jsonl")

    _error(errors, sha256_file(package_dir / "integration.lock.json") == INTEGRATION_LOCK_SHA256, "unexpected_integration_lock_hash")
    _error(errors, lock.get("status") == STATUS and state.get("status") == STATUS, "integration_status_mismatch")
    _error(errors, lock.get("next_gate") == NEXT_GATE and state.get("next_gate") == NEXT_GATE, "next_gate_mismatch")
    declared_content = {str(k): str(v) for k, v in _mapping(lock.get("integration_files_sha256")).items()}
    _error(errors, declared_content == EXPECTED_CONTENT_HASHES, "integration_file_lock_roster_mismatch")
    for name, expected in EXPECTED_CONTENT_HASHES.items():
        _error(errors, sha256_file(package_dir / name) == expected, f"locked_integration_hash_mismatch:{name}")

    declared_parents = {str(k): str(v) for k, v in _mapping(lock.get("parent_bindings")).items()}
    _error(errors, declared_parents == EXPECTED_PARENT_BINDINGS, "parent_binding_roster_mismatch")
    for relative, expected in EXPECTED_PARENT_BINDINGS.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent_binding:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_binding_hash_mismatch:{relative}")

    revision_result = validate_ref58_typed_edge_revision_package(
        repo_root / REVISION_PACKAGE_RELATIVE,
        repo_root,
    )
    _error(
        errors,
        revision_result.get("valid") is True
        and revision_result.get("active_proposal_integration_input_count") == 9
        and revision_result.get("accepted_deferred_no_edge_count") == 3,
        "revision_parent_invalid",
    )

    try:
        Draft202012Validator.check_schema(schema)
    except Exception:
        errors.append("invalid_typed_source_edge_schema")
    edge_validator = Draft202012Validator(schema, format_checker=FormatChecker())
    for edge in edges:
        edge_id = str(edge.get("edge_id"))
        _error(errors, not list(edge_validator.iter_errors(edge)), f"typed_edge_schema_invalid:{edge_id}")

    proposal_root = repo_root / PROPOSAL_PACKAGE_RELATIVE
    decision_root = repo_root / DECISION_PACKAGE_RELATIVE
    revision_root = repo_root / REVISION_PACKAGE_RELATIVE
    appraisal_root = repo_root / APPRAISAL_PACKAGE_RELATIVE
    adjudication_root = repo_root / ADJUDICATION_PACKAGE_RELATIVE
    proposals = {row["proposal_id"]: row for row in _jsonl(proposal_root / "typed-source-edge-proposals.jsonl")}
    fragments = {row["claim_fragment_id"]: row for row in _jsonl(proposal_root / "claim-fragments.jsonl")}
    revised_proposal = _object(revision_root / "revised-edge-proposal.json")
    revised_fragment = _object(revision_root / "revised-claim-fragment.json")
    resolutions = {row["review_item_id"]: row for row in _jsonl(revision_root / "review-resolution-register.jsonl")}
    decision = _object(decision_root / "decision-record.json")
    decision_items = {row["review_item_id"]: row for row in _sequence(decision.get("items")) if isinstance(row, Mapping)}
    sources = {row["source_id"]: row for row in _jsonl(appraisal_root / "discovered-source-registry.jsonl")}
    appraisals = {row["source_id"]: row for row in _jsonl(appraisal_root / "full-text-source-appraisals.jsonl")}
    excerpts = {row["excerpt_id"]: row for row in _jsonl(appraisal_root / "source-excerpts.jsonl")}
    anchors = {row["anchor_id"]: row for row in _jsonl(adjudication_root / "selected-internal-anchors.jsonl")}

    edge_ids = {str(edge.get("edge_id")) for edge in edges}
    proposal_ids = {str(edge.get("proposal_id")) for edge in edges}
    review_ids = {str(edge.get("review_item_id")) for edge in edges}
    fragment_ids = {str(edge.get("claim_fragment_id")) for edge in edges}
    _error(
        errors,
        len(edges) == 9
        and edge_ids == EXPECTED_EDGE_IDS
        and proposal_ids == EXPECTED_PROPOSAL_IDS
        and review_ids == EXPECTED_REVIEW_IDS
        and fragment_ids == EXPECTED_FRAGMENT_IDS,
        "typed_edge_identity_roster_mismatch",
    )

    for edge in edges:
        edge_id = str(edge.get("edge_id"))
        proposal_id = str(edge.get("proposal_id"))
        is_revision = proposal_id == "REF58-EDGE-PROP-0002"
        proposal = revised_proposal if is_revision else proposals.get(proposal_id, {})
        fragment_id = str(edge.get("claim_fragment_id"))
        fragment = revised_fragment if is_revision else fragments.get(fragment_id, {})
        review = _mapping(decision_items.get(str(edge.get("review_item_id"))))
        resolution = _mapping(resolutions.get(str(edge.get("review_item_id"))))
        source = _mapping(sources.get(str(edge.get("external_source_id"))))
        appraisal = _mapping(appraisals.get(str(edge.get("external_source_id"))))
        excerpt = _mapping(excerpts.get(str(edge.get("source_excerpt_id"))))

        _error(errors, bool(proposal), f"missing_proposal_binding:{edge_id}")
        _error(errors, bool(fragment), f"missing_fragment_binding:{edge_id}")
        _error(errors, bool(review), f"missing_review_binding:{edge_id}")
        _error(errors, bool(resolution), f"missing_resolution_binding:{edge_id}")
        _error(errors, bool(source) and bool(appraisal) and bool(excerpt), f"missing_source_binding:{edge_id}")
        _error(
            errors,
            edge.get("claim_fragment_id") == proposal.get("claim_fragment_id") == fragment.get("claim_fragment_id")
            and edge.get("node_id") == proposal.get("node_id") == fragment.get("node_id")
            and edge.get("exact_internal_claim") == proposal.get("claim_fragment_text") == fragment.get("text")
            and edge.get("excluded_scope") == fragment.get("excluded_scope")
            and edge.get("internal_anchor_ids") == proposal.get("internal_anchor_ids") == fragment.get("internal_anchor_ids"),
            f"internal_claim_binding_mismatch:{edge_id}",
        )
        _error(
            errors,
            edge.get("external_source_id") == proposal.get("external_source_id")
            and edge.get("source_excerpt_id") == proposal.get("source_excerpt_id")
            and edge.get("source_locator") == proposal.get("source_locator")
            and edge.get("relation_type") == proposal.get("proposed_relation_type")
            and edge.get("polarity") == proposal.get("polarity")
            and edge.get("positive_support") is proposal.get("positive_support")
            and edge.get("scope_statement") == proposal.get("scope_statement")
            and edge.get("limitation") == proposal.get("limitation")
            and edge.get("prohibited_inferences") == proposal.get("prohibited_inferences")
            and edge.get("rejection_conditions") == proposal.get("rejection_conditions")
            and edge.get("full_node_claim_supported") is False,
            f"accepted_relation_binding_mismatch:{edge_id}",
        )
        _error(
            errors,
            excerpt.get("source_id") == edge.get("external_source_id")
            and edge.get("source_identity") == _source_identity(source),
            f"source_identity_or_excerpt_mismatch:{edge_id}",
        )
        recorded_appraisal = _mapping(edge.get("source_appraisal_binding"))
        _error(
            errors,
            recorded_appraisal
            == {
                "path": f"{APPRAISAL_PACKAGE_RELATIVE}/full-text-source-appraisals.jsonl",
                "sha256": EXPECTED_PARENT_BINDINGS[f"{APPRAISAL_PACKAGE_RELATIVE}/full-text-source-appraisals.jsonl"],
                "source_id": appraisal.get("source_id"),
                "fit_class": appraisal.get("fit_class"),
                "full_text_status": appraisal.get("full_text_status"),
                "decision": appraisal.get("decision"),
            },
            f"source_appraisal_binding_mismatch:{edge_id}",
        )
        for anchor_id in _sequence(edge.get("internal_anchor_ids")):
            anchor = _mapping(anchors.get(str(anchor_id)))
            _error(
                errors,
                bool(anchor)
                and anchor.get("node_id") == edge.get("node_id")
                and anchor.get("warrant_status") == "NO_WARRANT",
                f"internal_anchor_binding_mismatch:{edge_id}:{anchor_id}",
            )

        expected_disposition = "REVISE" if is_revision else "ACCEPT_PROPOSED"
        recorded_decision = _mapping(edge.get("review_decision_binding"))
        _error(
            errors,
            review.get("proposal_id") == proposal_id
            and review.get("disposition") == expected_disposition
            and recorded_decision
            == {
                "path": f"{DECISION_PACKAGE_RELATIVE}/decision-record.json",
                "sha256": EXPECTED_PARENT_BINDINGS[f"{DECISION_PACKAGE_RELATIVE}/decision-record.json"],
                "review_item_disposition": expected_disposition,
                "overall_disposition": "ACCEPT_ELEVEN_REVISE_ONE",
            },
            f"review_decision_binding_mismatch:{edge_id}",
        )
        _error(
            errors,
            resolution.get("eligible_for_separate_integration_artifact") is True
            and resolution.get("proposal_id") == proposal_id,
            f"revision_resolution_binding_mismatch:{edge_id}",
        )
        expected_revision_id = "REF58-EDGE-PROP-0002-R1" if is_revision else None
        expected_revision_binding = _expected_revision_binding() if is_revision else None
        _error(
            errors,
            edge.get("proposal_revision_id") == expected_revision_id
            and edge.get("revision_binding") == expected_revision_binding,
            f"proposal_revision_binding_mismatch:{edge_id}",
        )
        relation_type = edge.get("relation_type")
        expected_positive = relation_type in POSITIVE_TYPES
        expected_polarity = "POSITIVE_BOUNDED" if expected_positive else "NON_POSITIVE_BOUNDARY"
        _error(
            errors,
            relation_type in POSITIVE_TYPES | BOUNDARY_TYPES
            and edge.get("positive_support") is expected_positive
            and edge.get("polarity") == expected_polarity,
            f"relation_polarity_mismatch:{edge_id}",
        )
        _error(
            errors,
            edge.get("warrant_status") == "NO_WARRANT_EDGE_TYPED_ONLY"
            and _mapping(edge.get("authority_boundary")) == EXPECTED_EDGE_AUTHORITY,
            f"edge_authority_promotion:{edge_id}",
        )

    item_two = next((edge for edge in edges if edge.get("proposal_id") == "REF58-EDGE-PROP-0002"), {})
    _error(
        errors,
        item_two.get("exact_internal_claim")
        == "A desired reference command is not necessarily admissible under the declared state and control constraints."
        and item_two.get("relation_type") == "BOUNDARY_OR_LIMITATION"
        and item_two.get("positive_support") is False
        and "The source establishes a general feasibility or safety theorem."
        in _sequence(item_two.get("prohibited_inferences")),
        "item_02_approved_revision_not_integrated",
    )

    parent_deferred = {row["deferred_id"]: row for row in _jsonl(proposal_root / "deferred-no-edge-routes.jsonl")}
    deferred_ids = {str(row.get("deferred_id")) for row in deferred}
    _error(errors, len(deferred) == 3 and deferred_ids == EXPECTED_DEFERRED_IDS, "deferred_no_edge_roster_mismatch")
    for row in deferred:
        deferred_id = str(row.get("deferred_id"))
        parent = _mapping(parent_deferred.get(deferred_id))
        review = _mapping(decision_items.get(str(row.get("review_item_id"))))
        resolution = _mapping(resolutions.get(str(row.get("review_item_id"))))
        for field in (
            "review_item_id",
            "node_id",
            "external_source_id",
            "intake_id",
            "proposed_relation_type",
            "polarity",
            "reason",
            "future_activation_condition",
            "positive_support",
            "full_node_claim_supported",
        ):
            if field in parent or field in row:
                _error(errors, row.get(field) == parent.get(field), f"deferred_parent_mismatch:{deferred_id}:{field}")
        _error(
            errors,
            review.get("disposition") == "ACCEPT_PROPOSED"
            and review.get("deferred_id") == deferred_id
            and resolution.get("resolution") == "ACCEPTED_DEFERRED_NO_EDGE"
            and row.get("review_disposition") == "ACCEPT_PROPOSED"
            and row.get("integration_readback_status") == "PRESERVED_DEFERRED_NO_EDGE"
            and row.get("typed_edge_created") is False
            and row.get("edge_warrant_created") is False
            and row.get("node_warrant_changed") is False,
            f"deferred_no_edge_promotion:{deferred_id}",
        )

    edge_by_id = {str(edge.get("edge_id")): edge for edge in edges}
    summary_by_fragment = {str(row.get("claim_fragment_id")): row for row in summaries}
    _error(errors, len(summaries) == 9 and set(summary_by_fragment) == EXPECTED_FRAGMENT_IDS, "claim_summary_roster_mismatch")
    for fragment_id, summary in summary_by_fragment.items():
        edge = _mapping(edge_by_id.get(str(summary.get("typed_edge_id"))))
        _error(
            errors,
            edge.get("claim_fragment_id") == fragment_id
            and summary.get("node_id") == edge.get("node_id")
            and summary.get("relation_type") == edge.get("relation_type")
            and summary.get("polarity") == edge.get("polarity")
            and summary.get("positive_support") is edge.get("positive_support")
            and summary.get("claim_warrant_status") == "NO_WARRANT"
            and summary.get("node_warrant_changed") is False,
            f"claim_summary_binding_mismatch:{fragment_id}",
        )

    parent_faults = {row["fault_id"]: row for row in _jsonl(proposal_root / "fault-routing-readback.jsonl")}
    fault_by_id = {str(row.get("fault_id")): row for row in faults}
    _error(errors, len(faults) == 3 and set(fault_by_id) == {"F04", "F18", "F33"}, "fault_roster_mismatch")
    for fault_id, row in fault_by_id.items():
        parent = _mapping(parent_faults.get(fault_id))
        _error(
            errors,
            all(row.get(field) == parent.get(field) for field in ("linear_id", "title", "ledger_locator", "observed_status", "observed_disposition", "relationship"))
            and bool(row.get("integration_effect"))
            and row.get("status_change_authorized") is False
            and row.get("fault_closed") is False,
            f"fault_state_changed:{fault_id}",
        )

    _error(errors, _mapping(state.get("counts")) == EXPECTED_COUNTS, "integration_state_counts_mismatch")
    _error(errors, _mapping(state.get("authority")) == EXPECTED_AUTHORITY, "integration_state_authority_mismatch")
    _error(
        errors,
        state.get("overall_disposition") == "TYPED_RELATIONS_MATERIALIZED_EDGE_WARRANT_REVIEW_NOT_STARTED"
        and state.get("terminology_status") == "PRA_EXPANSION_UNRESOLVED_DO_NOT_INVENT"
        and _mapping(state.get("fault_statuses")) == {"F04": "In Review", "F18": "Backlog", "F33": "Backlog"},
        "integration_state_boundary_mismatch",
    )
    _error(
        errors,
        lock.get("typed_edge_count") == 9
        and set(_sequence(lock.get("typed_edge_ids"))) == EXPECTED_EDGE_IDS
        and lock.get("bounded_positive_relation_count") == 7
        and lock.get("non_positive_boundary_relation_count") == 2
        and lock.get("deferred_no_edge_count") == 3
        and set(_sequence(lock.get("deferred_no_edge_ids"))) == EXPECTED_DEFERRED_IDS
        and lock.get("edge_warrant_count") == 0
        and lock.get("node_warrant_change_count") == 0
        and lock.get("brittleness_recalculated") is False
        and lock.get("fault_closure_count") == 0
        and lock.get("claim_graph_seed_modified") is False
        and lock.get("base_array_seed_modified") is False
        and lock.get("monograph_edited") is False
        and lock.get("publication_authorized") is False
        and lock.get("commit_created") is False
        and lock.get("pushed") is False,
        "integration_lock_boundary_mismatch",
    )

    _error(errors, manifest.get("status") == STATUS and manifest.get("next_gate") == NEXT_GATE, "manifest_gate_mismatch")
    manifest_files = {
        str(_mapping(item).get("path")): str(_mapping(item).get("sha256"))
        for item in _sequence(manifest.get("files"))
    }
    _error(errors, set(manifest_files) == EXPECTED_MANIFEST_PATHS, "manifest_file_roster_mismatch")
    for relative, expected in manifest_files.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_manifest_file:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"manifest_file_hash_mismatch:{relative}")
    gate_result = _mapping(manifest.get("gate_result"))
    _error(
        errors,
        gate_result.get("typed_edge_count") == 9
        and gate_result.get("bounded_positive_relation_count") == 7
        and gate_result.get("non_positive_boundary_relation_count") == 2
        and gate_result.get("deferred_no_edge_count") == 3
        and gate_result.get("edge_warrant_count") == 0
        and gate_result.get("node_warrant_change_count") == 0
        and gate_result.get("brittleness_recalculated") is False
        and gate_result.get("fault_status_changes") == 0
        and gate_result.get("fault_closures") == 0
        and gate_result.get("next_gate") == NEXT_GATE,
        "manifest_gate_result_mismatch",
    )
    _error(errors, _mapping(manifest.get("authority")) == EXPECTED_AUTHORITY, "manifest_authority_mismatch")

    for name in sorted(PROHIBITED_PATHS):
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")

    return {
        "valid": not errors,
        "status": STATUS if not errors else "INVALID_REF58_TYPED_EDGE_INTEGRATION",
        "errors": sorted(set(errors)),
        "typed_edge_count": len(edges),
        "bounded_positive_relation_count": sum(edge.get("relation_type") in POSITIVE_TYPES for edge in edges),
        "non_positive_boundary_relation_count": sum(edge.get("relation_type") in BOUNDARY_TYPES for edge in edges),
        "deferred_no_edge_count": len(deferred),
        "edge_warrant_count": 0,
        "node_warrant_change_count": 0,
        "brittleness_recalculated": False,
        "fault_status_changes": 0,
        "fault_closures": 0,
        "next_gate": NEXT_GATE,
    }


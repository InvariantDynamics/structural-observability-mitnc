"""Validate the REF-5 / REF-8 node-status and brittleness integration overlay."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

from ps_suite.critical_band_ref58_node_warrant_brittleness_review_decision import (
    validate_ref58_node_warrant_brittleness_review_decision_package,
)
from ps_suite.critical_band_ref58_typed_edge_proposals import sha256_file


INTEGRATION_STATUS = "REF58_NODE_WARRANTS_WITHHELD_BRITTLENESS_OVERLAY_INTEGRATED"
NEXT_GATE = "REBUILD_EPISTEMIC_ARRAY_SEED_V0_4_FROM_APPROVED_REF58_OVERLAY"
PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-node-warrant-brittleness-integration-ref-5-ref-8-v0.1"
)
DECISION_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-node-warrant-brittleness-review-decision-ref-5-ref-8-v0.1"
)
REVIEW_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-node-warrant-brittleness-review-ref-5-ref-8-v0.1"
)
EDGE_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-typed-source-edge-warrant-integration-ref-5-ref-8-v0.1"
)
ADJUDICATION_PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-internal-adjudication-ref-5-ref-8-v0.1"
)
ARRAY_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.3/artifacts"
)
EXPECTED_PARENT_BINDINGS = {
    f"{DECISION_PACKAGE_RELATIVE}/manifest.json": "805b5d6d1f8c818a034e447e6aa51f17b98e213142a4fc8aa47f47f888e86b56",
    f"{DECISION_PACKAGE_RELATIVE}/decision.lock.json": "4904034aa002fb78ccbec6ed5361260b36f759e0a4f4ccccede479a5c5c14d84",
    f"{DECISION_PACKAGE_RELATIVE}/decision-record.json": "09c7a6373d7727607c374a597311798de0205cb95a0f741aa196b6293ea8b02c",
    f"{REVIEW_PACKAGE_RELATIVE}/node-warrant-review-register.jsonl": "46f4945a5212604b99b5b11a77aee67ab1b727226579b90b699ed9fecce082db",
    f"{REVIEW_PACKAGE_RELATIVE}/brittleness-recalculation-proposals.jsonl": "1ae52338ad23503238d8f285c862df951f704604c93827774d40259aca9fa564",
    f"{EDGE_PACKAGE_RELATIVE}/edge-warrants.jsonl": "7918d5147abf79557aceb67cd700c7a48724442091a39aa60e535b646a3fc173",
    f"{EDGE_PACKAGE_RELATIVE}/claim-edge-warrant-summary.jsonl": "ef81dfd6d5266c4b82fc278db3aaa1bb821a94cf76dc0d433d4842544765c100",
    f"{ADJUDICATION_PACKAGE_RELATIVE}/selected-internal-anchors.jsonl": "81a27533bdeccf174f96e29224eb057551c238fc99cd7086d6823b6a66689cc8",
    f"{ARRAY_RELATIVE}/manifest-v0.3.json": "3c062561cd575ea15019bcdaf9fe5dab697ac66c49bb8d6a9467085cc16a9e1b",
    f"{ARRAY_RELATIVE}/seed.lock.json": "d2ea8c925f7c2fd8dbfb249fca6ffeb8ebc1556b819afc19190d530dbe2be827",
    f"{ARRAY_RELATIVE}/node-brittleness.jsonl": "942fd9cff939430bddb5dd4b5497f569d014764d766829051a3ff8b378d9899e",
    f"{ARRAY_RELATIVE}/claim-warrant-status.jsonl": "845d12aa6afd17fe77a74fc15faa893f9c6b84cadd0e713e261ff5aedfdfa415",
    f"{ARRAY_RELATIVE}/node-warrant-status.jsonl": "f111e93f571fdba09f9b03f3ecaf1331b48499c567e0fcae23efb7c17f02df06",
    f"{ARRAY_RELATIVE}/claim-graph-spine-data.json": "db8e62055a0a7802c37b525be3bc82e97536789fa6b316c61fa9b631e4aa3479",
}
EXPECTED_LOCK_PARENT_BINDINGS = {
    "decision_manifest_sha256": "805b5d6d1f8c818a034e447e6aa51f17b98e213142a4fc8aa47f47f888e86b56",
    "decision_lock_sha256": "4904034aa002fb78ccbec6ed5361260b36f759e0a4f4ccccede479a5c5c14d84",
    "decision_record_sha256": "09c7a6373d7727607c374a597311798de0205cb95a0f741aa196b6293ea8b02c",
    "node_warrant_review_register_sha256": "46f4945a5212604b99b5b11a77aee67ab1b727226579b90b699ed9fecce082db",
    "brittleness_proposals_sha256": "1ae52338ad23503238d8f285c862df951f704604c93827774d40259aca9fa564",
    "edge_warrants_sha256": "7918d5147abf79557aceb67cd700c7a48724442091a39aa60e535b646a3fc173",
    "claim_edge_summary_sha256": "ef81dfd6d5266c4b82fc278db3aaa1bb821a94cf76dc0d433d4842544765c100",
    "selected_internal_anchors_sha256": "81a27533bdeccf174f96e29224eb057551c238fc99cd7086d6823b6a66689cc8",
    "base_manifest_sha256": "3c062561cd575ea15019bcdaf9fe5dab697ac66c49bb8d6a9467085cc16a9e1b",
    "base_lock_sha256": "d2ea8c925f7c2fd8dbfb249fca6ffeb8ebc1556b819afc19190d530dbe2be827",
    "base_node_brittleness_sha256": "942fd9cff939430bddb5dd4b5497f569d014764d766829051a3ff8b378d9899e",
    "base_claim_warrant_status_sha256": "845d12aa6afd17fe77a74fc15faa893f9c6b84cadd0e713e261ff5aedfdfa415",
    "base_node_warrant_status_sha256": "f111e93f571fdba09f9b03f3ecaf1331b48499c567e0fcae23efb7c17f02df06",
    "base_claim_graph_sha256": "db8e62055a0a7802c37b525be3bc82e97536789fa6b316c61fa9b631e4aa3479",
}
EXPECTED_INTEGRATION_HASHES = {
    "README.md": "e5680d06301053358c3870e9abbae975ad4ef9fe7055f5d770d50749741ae008",
    "integration-contract.json": "7fc6cd2e77da0f6ef692c01a3d62afc75de9b38ae74020c57e9a92580f5c61e9",
    "claim-warrant-status.jsonl": "0d981bc4825e5674d7c73046f6a3ff21968cc4595b2d2d4f7c56ee677a902f52",
    "node-warrant-status.jsonl": "79917534698dc5f7f1e8d06195933dda3fa61a39c38a5d145870398932d82d11",
    "node-brittleness-overlay.schema.json": "53c6d5f0614b26e225e20cecc19f5903a2267358d99b4bee115c8b319f7cc6c8",
    "node-brittleness-overlay.jsonl": "242304ea680307227361f9069fa6ec611a277b44ff378c67ad9dc107632538c5",
    "array-overlay-state.json": "a086d92ddc16885bf94ab45c6becbdc1ebd5c67c778b9953d13b0021f06919c5",
    "fault-findings.jsonl": "b99a9a8371106310d57fafc2174ccb3a0ac16df8ac72660dd3bdc0f07125c200",
    "resolution-events.jsonl": "eef9009f1e10b1f18ee9be2b6258937ddaa76c41aa6e676270de89150795cea9",
}
LOCK_SHA256 = "2806b12879aff91182889da1b97658a50b0479c09b564bedb2d089975bb1fa59"
CLAIM_IDS = {
    *(f"REF5-FRAGMENT-{number:02d}" for number in range(1, 5)),
    *(f"REF8-FRAGMENT-{number:02d}" for number in range(1, 6)),
}
NODE_IDS = {"REF-5", "REF-8"}
EDGE_IDS = {f"REF58-EDGE-WARRANT-{number:04d}" for number in range(1, 10)}
EXPECTED_FAULT_STATUSES = {"F04": "In Review", "F18": "Backlog", "F33": "Backlog"}
EXPECTED_MANIFEST_PATHS = {
    "experiments/src/ps_suite/critical_band_ref58_node_warrant_brittleness_integration.py",
    "experiments/scripts/validate_critical_band_ref58_node_warrant_brittleness_integration.py",
    "experiments/tests/test_critical_band_ref58_node_warrant_brittleness_integration.py",
    *{f"{PACKAGE_RELATIVE}/{name}" for name in EXPECTED_INTEGRATION_HASHES},
    f"{PACKAGE_RELATIVE}/integration.lock.json",
}
PROHIBITED_PATHS = {
    "node-brittleness.jsonl",
    "claim-graph-spine-data.json",
    "epistemic-array-import-v0.4.jsonl",
    "external-source-warrants.jsonl",
    "claim-warrant-grants.jsonl",
    "node-warrant-grants.jsonl",
    "fault-status-changes.jsonl",
    "fault-closure.json",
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


def _band(score: int) -> str:
    return "Critical" if score >= 75 else "High" if score >= 50 else "Medium" if score >= 25 else "Low"


def _manifest_path(relative: str, package_dir: Path, repo_root: Path) -> Path:
    path = Path(relative)
    try:
        child = path.relative_to(PACKAGE_RELATIVE)
    except ValueError:
        return repo_root / path
    return package_dir / child


def validate_ref58_node_warrant_brittleness_integration(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate the overlay and prove the v0.3 seeds remain unchanged."""

    errors: list[str] = []
    required = set(EXPECTED_INTEGRATION_HASHES) | {"integration.lock.json", "manifest.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    if errors:
        return {
            "valid": False,
            "status": "INVALID_REF58_NODE_WARRANT_BRITTLENESS_INTEGRATION",
            "errors": errors,
        }

    decision_package = repo_root / DECISION_PACKAGE_RELATIVE
    review_package = repo_root / REVIEW_PACKAGE_RELATIVE
    edge_package = repo_root / EDGE_PACKAGE_RELATIVE
    adjudication_package = repo_root / ADJUDICATION_PACKAGE_RELATIVE
    array_dir = repo_root / ARRAY_RELATIVE
    parent = validate_ref58_node_warrant_brittleness_review_decision_package(
        decision_package, repo_root
    )
    _error(
        errors,
        parent.get("valid") is True
        and parent.get("accepted_item_count") == 13
        and parent.get("accepted_standalone_claim_withholding_count") == 9
        and parent.get("accepted_node_withholding_count") == 2
        and parent.get("accepted_brittleness_recalculation_count") == 2
        and parent.get("accepted_ref5_proposed_score") == 27
        and parent.get("accepted_ref8_proposed_score") == 25,
        "parent_decision_invalid",
    )

    contract = _object(package_dir / "integration-contract.json")
    schema = _object(package_dir / "node-brittleness-overlay.schema.json")
    state = _object(package_dir / "array-overlay-state.json")
    lock = _object(package_dir / "integration.lock.json")
    manifest = _object(package_dir / "manifest.json")
    claims = _jsonl(package_dir / "claim-warrant-status.jsonl")
    nodes = _jsonl(package_dir / "node-warrant-status.jsonl")
    overlays = _jsonl(package_dir / "node-brittleness-overlay.jsonl")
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
        "lock_integration_hash_roster_mismatch",
    )
    contract_parents = {
        str(_mapping(item).get("path")): str(_mapping(item).get("sha256"))
        for item in _sequence(contract.get("parent_bindings"))
    }
    _error(
        errors,
        contract_parents == EXPECTED_PARENT_BINDINGS,
        "parent_binding_roster_mismatch",
    )
    _error(
        errors,
        _mapping(lock.get("parent_bindings")) == EXPECTED_LOCK_PARENT_BINDINGS,
        "lock_parent_binding_roster_mismatch",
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

    decision_items = {
        str(_mapping(item).get("id")): _mapping(item)
        for item in _sequence(
            _object(decision_package / "decision-record.json").get("review_items")
        )
    }
    review_items = {
        str(item.get("review_item_id")): item
        for item in _jsonl(review_package / "node-warrant-review-register.jsonl")
    }
    proposals = {
        str(item.get("node_id")): item
        for item in _jsonl(review_package / "brittleness-recalculation-proposals.jsonl")
    }
    edge_warrants = {
        str(item.get("warrant_id")): item
        for item in _jsonl(edge_package / "edge-warrants.jsonl")
    }
    anchors = {
        str(item.get("anchor_id")): item
        for item in _jsonl(adjudication_package / "selected-internal-anchors.jsonl")
    }
    raw_nodes = {
        str(item.get("node_id")): item
        for item in _jsonl(array_dir / "node-brittleness.jsonl")
        if item.get("node_id") in NODE_IDS
    }

    claims_by_id = {str(item.get("claim_id")): item for item in claims}
    _error(
        errors,
        len(claims) == 9 and set(claims_by_id) == CLAIM_IDS,
        "claim_status_identity_roster_mismatch",
    )
    preserved_edges: set[str] = set()
    positive_count = 0
    boundary_count = 0
    for claim in claims:
        item_id = str(claim.get("decision_item_id"))
        review = _mapping(review_items.get(item_id))
        edges = [str(value) for value in _sequence(claim.get("edge_warrant_ids"))]
        preserved_edges.update(edges)
        positive_count += int(claim.get("positive_edge_warrant_count", 0))
        boundary_count += int(claim.get("boundary_edge_warrant_count", 0))
        _error(
            errors,
            claim.get("claim_id") == review.get("claim_fragment_id")
            and claim.get("node_id") == review.get("node_id")
            and edges == review.get("edge_warrant_ids")
            and claim.get("positive_edge_warrant_count")
            == review.get("positive_edge_warrant_count")
            and claim.get("boundary_edge_warrant_count")
            == review.get("boundary_edge_warrant_count")
            and claim.get("remaining_gap") == review.get("remaining_gap")
            and claim.get("decision_disposition")
            == decision_items.get(item_id, {}).get("disposition")
            == "ACCEPT_PROPOSED"
            and str(claim.get("status")).startswith("WITHHELD_STANDALONE_CLAIM_WARRANT")
            and claim.get("claim_warrant_granted") is False
            and claim.get("node_warrant_changed") is False
            and all(edge in edge_warrants for edge in edges)
            and all(
                edge_warrants[edge].get("claim_fragment_id") == claim.get("claim_id")
                for edge in edges
            ),
            f"claim_status_binding_mismatch:{claim.get('claim_id')}",
        )
        if int(claim.get("boundary_edge_warrant_count", 0)) == 1:
            boundary_warrant = _mapping(edge_warrants.get(edges[0] if edges else ""))
            _error(
                errors,
                claim.get("positive_edge_warrant_count") == 0
                and claim.get("brittleness_effect")
                == "LIMITATION_COVERAGE_ONLY_ZERO_POSITIVE_SUPPORT"
                and boundary_warrant.get("positive_support_counting") is False,
                f"claim_boundary_polarity_mismatch:{claim.get('claim_id')}",
            )
    _error(errors, preserved_edges == EDGE_IDS, "preserved_edge_roster_mismatch")
    _error(errors, positive_count == 7, "positive_edge_count_mismatch")
    _error(errors, boundary_count == 2, "boundary_edge_count_mismatch")

    nodes_by_id = {str(item.get("node_id")): item for item in nodes}
    _error(
        errors,
        len(nodes) == 2 and set(nodes_by_id) == NODE_IDS,
        "node_status_identity_roster_mismatch",
    )
    for node_id, node in nodes_by_id.items():
        item_id = str(node.get("decision_item_id"))
        review = _mapping(review_items.get(item_id))
        node_claims = {
            str(item.get("claim_id")) for item in claims if item.get("node_id") == node_id
        }
        anchor_ids = [
            str(value) for value in _sequence(node.get("exact_primary_internal_anchor_ids"))
        ]
        _error(
            errors,
            decision_items.get(item_id, {}).get("disposition") == "ACCEPT_PROPOSED"
            and node.get("node_title") == review.get("node_title")
            and set(_sequence(node.get("claim_ids"))) == node_claims
            and node.get("edge_warrant_ids") == review.get("edge_warrant_ids")
            and node.get("edge_warrant_count") == review.get("edge_warrant_count")
            and node.get("positive_edge_warrant_count")
            == review.get("positive_edge_warrant_count")
            and node.get("boundary_edge_warrant_count")
            == review.get("boundary_edge_warrant_count")
            and node.get("standalone_claim_warrant_count") == 0
            and node.get("remaining_gap") == review.get("remaining_gap")
            and anchor_ids == review.get("exact_primary_internal_anchor_ids")
            and str(node.get("status")).startswith("NODE_WARRANT_WITHHELD")
            and node.get("node_warrant_granted") is False,
            f"node_status_binding_mismatch:{node_id}",
        )
        for anchor_id in anchor_ids:
            anchor = _mapping(anchors.get(anchor_id))
            _error(
                errors,
                anchor.get("node_id") == node_id
                and anchor.get("fit_class") == "EXACT_PRIMARY"
                and anchor.get("anchor_role")
                == "EXACT_DIRECT_SOURCE_VERIFIED_PRIMARY"
                and not anchor.get("citation_markers")
                and not anchor.get("resolved_internal_reference_ids")
                and anchor.get("warrant_status") == "NO_WARRANT",
                f"exact_primary_anchor_boundary_mismatch:{anchor_id}",
            )
    _error(
        errors,
        nodes_by_id.get("REF-8", {}).get("pra_expansion_resolved") is False,
        "pra_resolution_boundary_mismatch",
    )

    try:
        Draft202012Validator.check_schema(schema)
    except Exception:
        errors.append("invalid_overlay_schema")
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    overlays_by_node = {str(item.get("node_id")): item for item in overlays}
    _error(
        errors,
        len(overlays) == 2 and set(overlays_by_node) == NODE_IDS,
        "overlay_identity_roster_mismatch",
    )
    for node_id, overlay in overlays_by_node.items():
        _error(
            errors,
            not list(validator.iter_errors(overlay)),
            f"overlay_schema_invalid:{node_id}",
        )
        proposal = _mapping(proposals.get(node_id))
        raw = _mapping(raw_nodes.get(node_id))
        decision_id = str(overlay.get("decision_item_id"))
        _error(
            errors,
            overlay.get("base_score")
            == proposal.get("raw_score")
            == raw.get("brittleness_score")
            and overlay.get("base_band")
            == proposal.get("raw_band")
            == raw.get("brittleness_band")
            and overlay.get("base_components") == proposal.get("raw_components")
            and overlay.get("recalculated_score") == proposal.get("proposed_score")
            and overlay.get("recalculated_band") == proposal.get("proposed_band")
            and overlay.get("recalculated_components")
            == proposal.get("proposed_components")
            and overlay.get("score_change") == proposal.get("score_change")
            and overlay.get("evidence_inputs") == proposal.get("new_evidence_inputs")
            and overlay.get("recalculation_assumption")
            == proposal.get("recalculation_assumption")
            and sum(_mapping(overlay.get("recalculated_components")).values())
            == overlay.get("recalculated_score")
            and overlay.get("recalculated_band")
            == _band(int(overlay.get("recalculated_score", -1)))
            and overlay.get("decision_item_id") == proposal.get("review_item_id")
            and decision_items.get(decision_id, {}).get("disposition")
            == "ACCEPT_PROPOSED"
            and overlay.get("exact_primary_internal_anchor_ids")
            == nodes_by_id.get(node_id, {}).get("exact_primary_internal_anchor_ids")
            and overlay.get("brittleness_recalculated") is True
            and overlay.get("node_warrant_granted") is False
            and "not truth" in str(overlay.get("interpretation_boundary")),
            f"overlay_score_or_decision_binding_mismatch:{node_id}",
        )
        components = _mapping(overlay.get("recalculated_components"))
        _error(
            errors,
            components.get("internal_grounding_gap") == 0
            and components.get("citation_resolution_gap") == 25,
            f"overlay_internal_or_citation_gap_mismatch:{node_id}",
        )
    _error(
        errors,
        _mapping(overlays_by_node.get("REF-5", {}).get("recalculated_components")).get(
            "candidate_volume_gap"
        )
        == 2,
        "ref5_candidate_volume_gap_mismatch",
    )
    _error(
        errors,
        _mapping(overlays_by_node.get("REF-8", {}).get("recalculated_components")).get(
            "candidate_volume_gap"
        )
        == 0
        and _mapping(overlays_by_node.get("REF-8", {}).get("evidence_inputs")).get(
            "preserved_no_edge_candidate_count"
        )
        == 3
        and overlays_by_node.get("REF-8", {}).get("pra_expansion_resolved") is False,
        "ref8_candidate_volume_or_pra_boundary_mismatch",
    )

    expected_counts = {
        "claim_warrant_withheld_count": 9,
        "node_warrant_withheld_count": 2,
        "edge_warrant_preserved_count": 9,
        "positive_edge_warrant_preserved_count": 7,
        "non_positive_boundary_preserved_count": 2,
        "brittleness_recalculation_count": 2,
        "external_source_warrant_grant_count": 0,
        "claim_warrant_grant_count": 0,
        "node_warrant_grant_count": 0,
    }
    _error(
        errors,
        _mapping(contract.get("integrated_counts")) == expected_counts,
        "contract_count_mismatch",
    )
    for key, value in expected_counts.items():
        _error(
            errors,
            state.get(key) == value and lock.get(key) == value,
            f"state_or_lock_count_mismatch:{key}",
        )
    authority = _mapping(contract.get("authority_boundary"))
    true_authority = {
        "human_review_completed_by_parent",
        "edge_warrants_preserved",
        "claim_warrants_withheld",
        "node_warrants_withheld",
        "brittleness_overlay_integrated",
    }
    _error(
        errors,
        all(authority.get(key) is True for key in true_authority)
        and all(
            value is False
            for key, value in authority.items()
            if key not in true_authority
        ),
        "contract_authority_boundary_mismatch",
    )
    _error(
        errors,
        contract.get("status")
        == state.get("status")
        == lock.get("status")
        == INTEGRATION_STATUS
        and state.get("ref5_recalculated_score")
        == lock.get("ref5_recalculated_score")
        == 27
        and state.get("ref8_recalculated_score")
        == lock.get("ref8_recalculated_score")
        == 25
        and state.get("pra_expansion_resolved")
        is lock.get("pra_expansion_resolved")
        is False
        and state.get("claim_graph_seed_modified")
        is lock.get("claim_graph_seed_modified")
        is False
        and state.get("base_array_seed_modified")
        is lock.get("base_array_seed_modified")
        is False
        and state.get("monograph_edited") is lock.get("monograph_edited") is False
        and state.get("scientific_result_created")
        is lock.get("scientific_result_created")
        is False
        and _mapping(state.get("fault_statuses"))
        == _mapping(lock.get("fault_statuses"))
        == _mapping(contract.get("fault_statuses"))
        == EXPECTED_FAULT_STATUSES
        and state.get("fault_statuses_changed")
        is lock.get("fault_statuses_changed")
        is False
        and state.get("fault_closure_count")
        == lock.get("fault_closure_count")
        == 0
        and state.get("action_authority_granted")
        is lock.get("action_authority_granted")
        is False
        and state.get("publication_authorized")
        is lock.get("publication_authorized")
        is False
        and state.get("commit_created") is lock.get("commit_created") is False
        and state.get("pushed") is lock.get("pushed") is False
        and state.get("next_gate")
        == lock.get("next_gate")
        == contract.get("next_gate")
        == NEXT_GATE,
        "overlay_state_boundary_mismatch",
    )

    findings_by_id = {str(item.get("fault_id")): item for item in findings}
    _error(
        errors,
        set(findings_by_id) == set(EXPECTED_FAULT_STATUSES)
        and all(
            item.get("status") == EXPECTED_FAULT_STATUSES[fault_id]
            and item.get("closed") is False
            and item.get("scientific_finding_created") is False
            and item.get("base_seed_effect") == "UNCHANGED_V0_3"
            and item.get("next_gate") == NEXT_GATE
            for fault_id, item in findings_by_id.items()
        ),
        "fault_state_mismatch",
    )
    _error(
        errors,
        len(events) == 1
        and events[0].get("edge_warrant_preserved_count_after") == 9
        and events[0].get("positive_edge_warrant_preserved_count_after") == 7
        and events[0].get("non_positive_boundary_preserved_count_after") == 2
        and events[0].get("claim_warrant_grant_count_after") == 0
        and events[0].get("node_warrant_grant_count_after") == 0
        and events[0].get("brittleness_recalculation_count_after") == 2
        and events[0].get("claim_graph_seed_modified") is False
        and events[0].get("base_array_seed_modified") is False
        and events[0].get("scientific_result_created") is False
        and _mapping(events[0].get("fault_statuses_after"))
        == EXPECTED_FAULT_STATUSES
        and events[0].get("fault_closure_count_after") == 0
        and events[0].get("next_gate") == NEXT_GATE,
        "resolution_event_mismatch",
    )

    _error(
        errors,
        manifest.get("status") == INTEGRATION_STATUS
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
        path = _manifest_path(relative, package_dir, repo_root)
        _error(errors, path.is_file(), f"missing_manifest_file:{relative}")
        if path.is_file():
            _error(
                errors,
                sha256_file(path) == expected,
                f"manifest_file_hash_mismatch:{relative}",
            )
    gate = _mapping(manifest.get("gate_result"))
    _error(
        errors,
        all(gate.get(key) == value for key, value in expected_counts.items())
        and gate.get("ref5_recalculated_score") == 27
        and gate.get("ref8_recalculated_score") == 25
        and gate.get("pra_expansion_resolved") is False
        and gate.get("claim_graph_seed_modified") is False
        and gate.get("base_array_seed_modified") is False
        and gate.get("fault_status_changes") == 0
        and gate.get("fault_closures") == 0
        and gate.get("next_gate") == NEXT_GATE,
        "manifest_gate_result_mismatch",
    )
    manifest_authority = _mapping(manifest.get("authority_boundary"))
    _error(
        errors,
        manifest_authority == authority,
        "manifest_authority_boundary_mismatch",
    )

    for name in sorted(PROHIBITED_PATHS):
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")

    return {
        "valid": not errors,
        "status": (
            INTEGRATION_STATUS
            if not errors
            else "INVALID_REF58_NODE_WARRANT_BRITTLENESS_INTEGRATION"
        ),
        "errors": sorted(set(errors)),
        "claim_warrant_withheld_count": len(claims),
        "node_warrant_withheld_count": len(nodes),
        "edge_warrant_preserved_count": len(preserved_edges),
        "positive_edge_warrant_preserved_count": positive_count,
        "non_positive_boundary_preserved_count": boundary_count,
        "brittleness_recalculation_count": len(overlays),
        "external_source_warrant_grant_count": 0,
        "claim_warrant_grant_count": 0,
        "node_warrant_grant_count": 0,
        "ref5_recalculated_score": overlays_by_node.get("REF-5", {}).get(
            "recalculated_score"
        ),
        "ref8_recalculated_score": overlays_by_node.get("REF-8", {}).get(
            "recalculated_score"
        ),
        "pra_expansion_resolved": False,
        "claim_graph_seed_modified": False,
        "base_array_seed_modified": False,
        "fault_statuses": EXPECTED_FAULT_STATUSES,
        "fault_status_changes": 0,
        "fault_closures": 0,
        "next_gate": NEXT_GATE,
    }

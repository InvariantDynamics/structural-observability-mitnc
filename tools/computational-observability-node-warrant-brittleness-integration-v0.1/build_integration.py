#!/usr/bin/env python3
"""Build the accepted COMPOBS-1 claim-warrant integration overlay."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-node-warrant-brittleness-integration-v0.1"
)
DECISION_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-node-warrant-brittleness-review-decision-v0.1"
)
REVIEW_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-node-warrant-brittleness-review-v0.1"
)
EDGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-warrant-integration-v0.1"
)
ARRAY_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.4/artifacts"
)
PACKAGE = ROOT / PACKAGE_RELATIVE
DECISION = ROOT / DECISION_RELATIVE
REVIEW = ROOT / REVIEW_RELATIVE
EDGE = ROOT / EDGE_RELATIVE
ARRAY = ROOT / ARRAY_RELATIVE

PACKAGE_ID = "computational-observability-node-warrant-brittleness-integration-v0.1"
STATUS = "COMPOBS_1_FOUR_BOUNDED_CLAIM_WARRANTS_INTEGRATED_NODE_WITHHELD_BRITTLENESS_DEFERRED"
NEXT_GATE = "PREPARE_COMPOBS_1_CANONICAL_GRAPH_INTEGRATION_REVIEW"
INTEGRATED_AT = "2026-08-27T09:45:18-05:00"
GRANTED_FRAGMENT_IDS = {
    "COMPOBS-FRAGMENT-02",
    "COMPOBS-FRAGMENT-09",
    "COMPOBS-FRAGMENT-10",
    "COMPOBS-FRAGMENT-12",
}
CLAIM_WARRANT_IDS = {
    "COMPOBS-FRAGMENT-02": "COMPOBS-CLAIM-WARRANT-0001",
    "COMPOBS-FRAGMENT-09": "COMPOBS-CLAIM-WARRANT-0002",
    "COMPOBS-FRAGMENT-10": "COMPOBS-CLAIM-WARRANT-0003",
    "COMPOBS-FRAGMENT-12": "COMPOBS-CLAIM-WARRANT-0004",
}
PARENT_HASHES = {
    f"{DECISION_RELATIVE}/manifest.json": "317d1fbbae57353e8fa6934fcfd0ec94f08bc001e056f5d036ef0b9a87e727b4",
    f"{DECISION_RELATIVE}/decision.lock.json": "45ee28441b1a9c0f0dddb93b0a29dea0bc4996f922fcb62703a46229fd5f1ee9",
    f"{DECISION_RELATIVE}/decision-record.json": "8c5ba11c0e211b39d09a0b217771935a061b0afd6d534760c9b139f62dfd38d5",
    f"{REVIEW_RELATIVE}/node-warrant-review-register.jsonl": "6b9cf075662c5f19f72ca3153fcab5926cf80803118189752eb374ea45c77d02",
    f"{REVIEW_RELATIVE}/brittleness-eligibility-review.jsonl": "8ea007016d2f7a3c984dfe53edd108a94d3bef302e5082916aea63306a3732aa",
    f"{REVIEW_RELATIVE}/boundary-coverage-readback.jsonl": "57572d7843bd96647ba31472181715d378fe56613334d61b5f7ad37fc4a8bf71",
    f"{REVIEW_RELATIVE}/fault-routing-readback.json": "70c65395bdd69d1a07ece34491fe5ac0b1dfa9b4d90ff5681c4da1823bd23216",
    f"{EDGE_RELATIVE}/edge-warrants.jsonl": "3c8ead9e2e6cf7ecc8e7f6f2c34075e372b372a846e8a7fac66f25918bcee114",
    f"{ARRAY_RELATIVE}/manifest-v0.4.json": "90140549a475405d32d5e006792ddaf863c4fb44ef955a0e4fd0fedd28d5cf81",
    f"{ARRAY_RELATIVE}/seed.lock.json": "3dfb27987429dd18cb21dd4a409b12237145a095ce5a6a70ee253d1074023f5b",
    f"{ARRAY_RELATIVE}/claim-graph-spine-data.json": "db8e62055a0a7802c37b525be3bc82e97536789fa6b316c61fa9b631e4aa3479",
    f"{ARRAY_RELATIVE}/node-brittleness.jsonl": "3808cb358589588bf163c311ccebbeca8f6a47186b84a88174dd59495d4b33f1",
    f"{ARRAY_RELATIVE}/node-warrant-status.jsonl": "f111e93f571fdba09f9b03f3ecaf1331b48499c567e0fcae23efb7c17f02df06",
    f"{ARRAY_RELATIVE}/claim-warrant-status.jsonl": "845d12aa6afd17fe77a74fc15faa893f9c6b84cadd0e713e261ff5aedfdfa415",
}
COUNTS = {
    "review_item_count": 15,
    "claim_fragment_count": 13,
    "bounded_standalone_claim_warrant_grant_count": 4,
    "standalone_claim_warrant_withhold_count": 9,
    "node_warrant_withhold_count": 1,
    "brittleness_deferral_count": 1,
    "edge_warrant_preserved_count": 13,
    "positive_edge_warrant_preserved_count": 7,
    "non_positive_boundary_preserved_count": 6,
    "numeric_brittleness_change_count": 0,
    "score_change_count": 0,
    "fault_status_change_count": 0,
    "fault_closure_count": 0,
}
AUTHORITY = {
    "human_review_completed_by_parent": True,
    "claim_warrant_overlay_integrated": True,
    "four_bounded_standalone_claim_warrants_granted": True,
    "nine_standalone_claim_warrants_withheld": True,
    "node_warrant_withheld": True,
    "brittleness_scoring_deferred": True,
    "edge_warrants_preserved": True,
    "non_positive_boundaries_preserved": True,
    "external_source_warrant_changed": False,
    "node_warrant_changed": False,
    "brittleness_recalculated": False,
    "score_changed": False,
    "claim_graph_modified": False,
    "base_array_seed_modified": False,
    "fault_mapping_created": False,
    "fault_statuses_changed": False,
    "faults_closed": False,
    "monograph_edited": False,
    "scientific_result_created": False,
    "action_authority_granted": False,
    "publication_authorized": False,
    "commit_created": False,
    "pushed": False,
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise RuntimeError(f"expected object: {path}")
    return value


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            value = json.loads(line)
            if not isinstance(value, dict):
                raise RuntimeError(f"expected object line: {path}")
            rows.append(value)
    return rows


def write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_jsonl(path: Path, rows: list[dict[str, Any]]) -> None:
    path.write_text(
        "".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for row in rows),
        encoding="utf-8",
    )


def claim_warrant_schema() -> dict[str, Any]:
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$id": "urn:invariant-dynamics:computational-observability:claim-warrant-status:v0.1",
        "type": "object",
        "additionalProperties": False,
        "required": [
            "record_version", "claim_id", "claim_warrant_id", "node_id", "exact_claim",
            "status", "decision_item_id", "decision_disposition", "proposed_outcome",
            "edge_warrant_ids", "warrant_classes", "positive_edge_warrant_count",
            "boundary_edge_warrant_count", "claim_warrant_granted", "warrant_scope",
            "source_assumptions_binding", "source_bindings", "remaining_gap",
            "prohibited_inferences", "rejection_conditions", "brittleness_effect",
            "external_source_warrant_changed", "node_warrant_changed",
        ],
        "properties": {
            "record_version": {"const": "computational-observability-claim-warrant-status.v0.1"},
            "claim_id": {"type": "string", "pattern": "^COMPOBS-FRAGMENT-[0-9]{2}$"},
            "claim_warrant_id": {
                "type": ["string", "null"],
                "pattern": "^COMPOBS-CLAIM-WARRANT-[0-9]{4}$",
            },
            "node_id": {"const": "PROPOSED-COMPOBS-1"},
            "exact_claim": {"type": "string", "minLength": 1},
            "status": {
                "enum": [
                    "GRANT_BOUNDED_STANDALONE_CLAIM_WARRANT_RETAIN_SOURCE_LIMITS",
                    "WITHHOLD_STANDALONE_CLAIM_WARRANT_RETAIN_EDGE_WARRANT",
                    "WITHHOLD_STANDALONE_CLAIM_WARRANT_RETAIN_NON_POSITIVE_BOUNDARY",
                ]
            },
            "decision_item_id": {"type": "string", "pattern": "^COMPOBS-NWB-REV-[0-9]{2}$"},
            "decision_disposition": {"const": "ACCEPT_PROPOSED"},
            "proposed_outcome": {"type": "string", "minLength": 1},
            "edge_warrant_ids": {
                "type": "array", "minItems": 1, "uniqueItems": True,
                "items": {"type": "string", "pattern": "^COMPOBS-EDGE-WARRANT-[0-9]{4}$"},
            },
            "warrant_classes": {"type": "array", "minItems": 1, "uniqueItems": True, "items": {"type": "string"}},
            "positive_edge_warrant_count": {"type": "integer", "minimum": 0},
            "boundary_edge_warrant_count": {"type": "integer", "minimum": 0},
            "claim_warrant_granted": {"type": "boolean"},
            "warrant_scope": {"type": ["string", "null"]},
            "source_assumptions_binding": {"type": "boolean"},
            "source_bindings": {
                "type": "array", "minItems": 1,
                "items": {
                    "type": "object", "additionalProperties": False,
                    "required": ["edge_warrant_id", "external_source_id", "source_excerpt_id", "source_locator", "source_citation", "scope_statement", "limitation"],
                    "properties": {
                        "edge_warrant_id": {"type": "string"},
                        "external_source_id": {"type": "string"},
                        "source_excerpt_id": {"type": "string"},
                        "source_locator": {"type": "string"},
                        "source_citation": {"type": "string"},
                        "scope_statement": {"type": "string"},
                        "limitation": {"type": "string"},
                    },
                },
            },
            "remaining_gap": {"type": "string", "minLength": 1},
            "prohibited_inferences": {"type": "array", "minItems": 1, "items": {"type": "string"}},
            "rejection_conditions": {"type": "array", "minItems": 1, "items": {"type": "string"}},
            "brittleness_effect": {"const": "NOT_SCORED_NODE_ABSENT_FROM_CANONICAL_V0_4"},
            "external_source_warrant_changed": {"const": False},
            "node_warrant_changed": {"const": False},
        },
    }


def build() -> None:
    for relative, expected in PARENT_HASHES.items():
        actual = sha256(ROOT / relative)
        if actual != expected:
            raise RuntimeError(f"parent hash mismatch: {relative}: {actual} != {expected}")

    decisions = {
        item["id"]: item
        for item in read_json(DECISION / "decision-record.json")["review_items"]
    }
    review_rows = read_jsonl(REVIEW / "node-warrant-review-register.jsonl")
    brittleness_review = read_jsonl(REVIEW / "brittleness-eligibility-review.jsonl")
    edge_rows = read_jsonl(EDGE / "edge-warrants.jsonl")
    edges = {row["warrant_id"]: row for row in edge_rows}
    if len(review_rows) != 14 or len(brittleness_review) != 1 or len(edges) != 13:
        raise RuntimeError("unexpected parent roster")

    claim_rows: list[dict[str, Any]] = []
    node_review: dict[str, Any] | None = None
    for review in review_rows:
        if review["review_item_type"] == "NODE_WARRANT":
            node_review = review
            continue
        claim_id = review["claim_fragment_id"]
        decision = decisions[review["review_item_id"]]
        grant = claim_id in GRANTED_FRAGMENT_IDS
        if grant != bool(review["bounded_standalone_claim_warrant_proposed"]):
            raise RuntimeError(f"grant roster mismatch: {claim_id}")
        bound_edges = [edges[warrant_id] for warrant_id in review["edge_warrant_ids"]]
        prohibited = sorted({item for edge in bound_edges for item in edge["prohibited_inferences"]})
        rejection = sorted({item for edge in bound_edges for item in edge["rejection_conditions"]})
        claim_rows.append(
            {
                "record_version": "computational-observability-claim-warrant-status.v0.1",
                "claim_id": claim_id,
                "claim_warrant_id": CLAIM_WARRANT_IDS.get(claim_id),
                "node_id": review["node_id"],
                "exact_claim": review["exact_claim"],
                "status": review["proposed_outcome"],
                "decision_item_id": review["review_item_id"],
                "decision_disposition": decision["disposition"],
                "proposed_outcome": review["proposed_outcome"],
                "edge_warrant_ids": review["edge_warrant_ids"],
                "warrant_classes": review["warrant_classes"],
                "positive_edge_warrant_count": review["positive_edge_warrant_count"],
                "boundary_edge_warrant_count": review["boundary_edge_warrant_count"],
                "claim_warrant_granted": grant,
                "warrant_scope": review["exact_claim"] if grant else None,
                "source_assumptions_binding": grant,
                "source_bindings": [
                    {
                        "edge_warrant_id": edge["warrant_id"],
                        "external_source_id": edge["external_source_id"],
                        "source_excerpt_id": edge["source_excerpt_id"],
                        "source_locator": edge["source_locator"],
                        "source_citation": edge["source_citation"],
                        "scope_statement": edge["scope_statement"],
                        "limitation": edge["limitation"],
                    }
                    for edge in bound_edges
                ],
                "remaining_gap": review["remaining_gap"],
                "prohibited_inferences": prohibited,
                "rejection_conditions": rejection,
                "brittleness_effect": "NOT_SCORED_NODE_ABSENT_FROM_CANONICAL_V0_4",
                "external_source_warrant_changed": False,
                "node_warrant_changed": False,
            }
        )
    if node_review is None:
        raise RuntimeError("node review missing")
    claim_rows.sort(key=lambda row: row["claim_id"])

    node_status = {
        "node_id": node_review["node_id"],
        "node_title": node_review["node_title"],
        "exact_node_claim": node_review["exact_node_claim"],
        "status": node_review["proposed_outcome"],
        "decision_item_id": node_review["review_item_id"],
        "decision_disposition": decisions[node_review["review_item_id"]]["disposition"],
        "claim_fragment_count": len(claim_rows),
        "bounded_standalone_claim_warrant_count": sum(row["claim_warrant_granted"] for row in claim_rows),
        "standalone_claim_warrant_withheld_count": sum(not row["claim_warrant_granted"] for row in claim_rows),
        "edge_warrant_count": node_review["edge_warrant_count"],
        "positive_edge_warrant_count": node_review["positive_edge_warrant_count"],
        "boundary_edge_warrant_count": node_review["boundary_edge_warrant_count"],
        "uncovered_boundary_ids": node_review["uncovered_boundary_ids"],
        "node_warrant_granted": False,
        "noncomposition_boundary": "Four bounded standalone claim warrants do not compose into authority for the composite COMPOBS-1 node.",
        "remaining_gap": node_review["remaining_gap"],
        "present_in_canonical_v0_4_graph": False,
        "claim_graph_modified": False,
    }

    brittleness_source = brittleness_review[0]
    brittleness = {
        "node_id": brittleness_source["node_id"],
        "status": brittleness_source["proposed_outcome"],
        "decision_item_id": brittleness_source["review_item_id"],
        "decision_disposition": decisions[brittleness_source["review_item_id"]]["disposition"],
        "canonical_array_version": brittleness_source["canonical_array_version"],
        "node_present_in_canonical_graph": False,
        "node_present_in_brittleness_register": False,
        "node_present_in_node_warrant_register": False,
        "current_brittleness_score": None,
        "current_brittleness_band": None,
        "recalculated_brittleness_score": None,
        "recalculated_brittleness_band": None,
        "numeric_recalculation_eligible": False,
        "brittleness_recalculated": False,
        "score_changed": False,
        "reason": brittleness_source["reason"],
        "interpretation_boundary": brittleness_source["interpretation_boundary"],
    }

    boundary_rows = [
        {
            "boundary_status_id": f"COMPOBS-NONPOS-{index:04d}",
            "claim_id": row["claim_id"],
            "edge_warrant_id": row["edge_warrant_ids"][0],
            "status": "PRESERVED_NON_POSITIVE_BOUNDARY_ZERO_POSITIVE_SUPPORT",
            "positive_support_counting": False,
            "claim_warrant_granted": False,
            "node_warrant_granted": False,
            "claim_graph_modified": False,
        }
        for index, row in enumerate(
            (row for row in claim_rows if row["boundary_edge_warrant_count"] == 1),
            start=1,
        )
    ]
    fault_readback = {
        "artifact": "computational-observability-node-warrant-brittleness-integration-fault-readback-v0.1",
        "node_id": "PROPOSED-COMPOBS-1",
        "fault_mapping_status": "NO_DIRECT_FAULT_BINDING_IDENTIFIED_IN_FROZEN_PARENT_ARTIFACTS",
        "mapped_fault_ids": [],
        "mapped_fault_count": 0,
        "fault_status_change_count": 0,
        "fault_closure_count": 0,
        "interpretation": "Applying four bounded standalone claim warrants does not create a fault binding. Future mapping requires a separate evidence-bound review.",
    }
    event = {
        "event_id": "COMPOBS-NWB-INTEGRATION-EVENT-0001",
        "occurred_at": INTEGRATED_AT,
        "event_type": "ACCEPTED_BOUNDED_CLAIM_WARRANT_OVERLAY_INTEGRATED",
        "bounded_standalone_claim_warrant_grant_count_after": 4,
        "standalone_claim_warrant_withhold_count_after": 9,
        "node_warrant_grant_count_after": 0,
        "brittleness_recalculation_count_after": 0,
        "claim_graph_modified": False,
        "base_array_seed_modified": False,
        "fault_status_change_count": 0,
        "scientific_result_created": False,
    }

    contract = {
        "artifact": f"{PACKAGE_ID}-contract",
        "integrated_at": INTEGRATED_AT,
        "status": STATUS,
        "objective": "Apply exactly four accepted source-bounded standalone claim warrants as a sidecar overlay while preserving nine claim withholdings, the COMPOBS-1 node withholding, brittleness deferral, six non-positive boundaries, the frozen v0.4 seed, and all authority limits.",
        "parent_hashes": PARENT_HASHES,
        "integration_rules": [
            "Only COMPOBS-FRAGMENT-02, -09, -10, and -12 receive bounded standalone claim warrants.",
            "Every granted warrant retains the exact source assumptions, limitation, prohibited inferences, and rejection conditions of its edge warrant.",
            "The other nine standalone claim warrants and the composite COMPOBS-1 node warrant remain withheld.",
            "The bounded no-observed-shortcut interpretation cannot become proof of global computational irreducibility.",
            "All six non-positive boundary warrants retain zero positive support.",
            "No numeric brittleness score exists until a separately reviewed canonical graph integration creates a valid baseline.",
            "The frozen v0.4 graph and array seed are not rewritten by this sidecar overlay.",
            "No fault mapping, scientific finding, action authority, publication authority, commit, or push is created.",
        ],
        "integrated_counts": COUNTS,
        "authority_boundary": AUTHORITY,
        "next_gate": NEXT_GATE,
    }
    state = {
        "package_id": PACKAGE_ID,
        "generated_at": INTEGRATED_AT,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "base_array_seed_version": "v0.4",
        "overlay_version": "v0.1",
        "granted_claim_warrant_ids": [CLAIM_WARRANT_IDS[key] for key in sorted(GRANTED_FRAGMENT_IDS)],
        "granted_claim_fragment_ids": sorted(GRANTED_FRAGMENT_IDS),
        "counts": COUNTS,
        "node_warrant_status": node_status["status"],
        "brittleness_status": brittleness["status"],
        "authority": AUTHORITY,
    }
    readme = f"""# COMPOBS-1 Claim-Warrant Integration v0.1

This sidecar overlay applies exactly four accepted standalone claim warrants:

- predictive equivalence by equal conditional future distributions in the declared stochastic-process setting;
- exact lumpability requirements for reduced dynamics of finite Markov chains;
- the complete-versus-partial structural-similitude distinction under declared parameters and governing equations; and
- groupoid terminology only for exact reversible carriers with identities, composition, and inverses.

Each warrant remains limited by its cited source assumptions, limitations, prohibited inferences, and rejection conditions.

The other nine standalone claim warrants remain withheld. The four grants do not compose into a COMPOBS-1 node warrant. COMPOBS-1 remains absent from the canonical v0.4 graph, so no brittleness score is created or recalculated. All six non-positive boundaries retain zero positive support, and no fault mapping is invented.

The canonical v0.4 graph and array seed are unchanged. This package creates no scientific result, action authority, publication authority, commit, or push.

The next gate is `{NEXT_GATE}`.
"""

    PACKAGE.mkdir(parents=True, exist_ok=True)
    (PACKAGE / "README.md").write_text(readme, encoding="utf-8")
    write_json(PACKAGE / "integration-contract.json", contract)
    write_json(PACKAGE / "claim-warrant.schema.json", claim_warrant_schema())
    write_jsonl(PACKAGE / "claim-warrant-status.jsonl", claim_rows)
    write_jsonl(PACKAGE / "node-warrant-status.jsonl", [node_status])
    write_json(PACKAGE / "brittleness-eligibility-state.json", brittleness)
    write_jsonl(PACKAGE / "non-positive-boundary-status.jsonl", boundary_rows)
    write_json(PACKAGE / "fault-routing-readback.json", fault_readback)
    write_jsonl(PACKAGE / "resolution-events.jsonl", [event])
    write_json(PACKAGE / "integration-state.json", state)

    content_names = [
        "README.md",
        "integration-contract.json",
        "claim-warrant.schema.json",
        "claim-warrant-status.jsonl",
        "node-warrant-status.jsonl",
        "brittleness-eligibility-state.json",
        "non-positive-boundary-status.jsonl",
        "fault-routing-readback.json",
        "resolution-events.jsonl",
        "integration-state.json",
    ]
    content_hashes = {name: sha256(PACKAGE / name) for name in content_names}
    manifest = {
        "package_id": PACKAGE_ID,
        "generated_at": INTEGRATED_AT,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "scope": "Four accepted bounded standalone claim warrants are integrated as a sidecar overlay. Nine claim withholdings, the node withholding, score deferral, boundaries, frozen seed, and authority limits remain binding.",
        "parent_hashes": PARENT_HASHES,
        "files": content_hashes,
        "counts": COUNTS,
        "authority": AUTHORITY,
    }
    write_json(PACKAGE / "manifest.json", manifest)
    lock = {
        "package_id": PACKAGE_ID,
        "locked_at": INTEGRATED_AT,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "manifest_sha256": sha256(PACKAGE / "manifest.json"),
        "parent_hashes": PARENT_HASHES,
        "integration_files_sha256": content_hashes,
        "granted_claim_fragment_ids": sorted(GRANTED_FRAGMENT_IDS),
        "granted_claim_warrant_ids": [CLAIM_WARRANT_IDS[key] for key in sorted(GRANTED_FRAGMENT_IDS)],
        "counts": COUNTS,
        "authority": AUTHORITY,
        "locked": True,
    }
    write_json(PACKAGE / "integration.lock.json", lock)


if __name__ == "__main__":
    build()

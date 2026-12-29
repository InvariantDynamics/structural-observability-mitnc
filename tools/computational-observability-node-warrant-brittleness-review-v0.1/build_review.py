#!/usr/bin/env python3
"""Build the pending COMPOBS-1 claim, node-warrant, and brittleness review."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
EDGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-warrant-integration-v0.1"
)
ADJUDICATION_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-node-adjudication-v0.1"
)
ARRAY_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.4/artifacts"
)
PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-node-warrant-brittleness-review-v0.1"
)
EDGE = ROOT / EDGE_RELATIVE
ADJUDICATION = ROOT / ADJUDICATION_RELATIVE
ARRAY = ROOT / ARRAY_RELATIVE
PACKAGE = ROOT / PACKAGE_RELATIVE

PACKAGE_ID = "computational-observability-node-warrant-brittleness-review-v0.1"
STATUS = "READY_FOR_HUMAN_COMPOBS_1_NODE_WARRANT_AND_BRITTLENESS_REVIEW_NOT_REVIEWED"
NEXT_GATE = "HUMAN_COMPOBS_1_NODE_WARRANT_AND_BRITTLENESS_REVIEW_DECISION"
CREATED_AT = "2026-08-27T06:00:56-05:00"
NODE_ID = "PROPOSED-COMPOBS-1"
GRANT_FRAGMENT_IDS = {
    "COMPOBS-FRAGMENT-02",
    "COMPOBS-FRAGMENT-09",
    "COMPOBS-FRAGMENT-10",
    "COMPOBS-FRAGMENT-12",
}
PARENT_HASHES = {
    f"{EDGE_RELATIVE}/manifest.json": "9b3402d1679d967f45faba62c64a515232e845141f75c8b556bfd0693c03c1ad",
    f"{EDGE_RELATIVE}/integration.lock.json": "7d0ed5005a91a5deae57d1cc39643dd42081c00e049516603dd0e89a785527f3",
    f"{EDGE_RELATIVE}/edge-warrants.jsonl": "3c8ead9e2e6cf7ecc8e7f6f2c34075e372b372a846e8a7fac66f25918bcee114",
    f"{EDGE_RELATIVE}/boundary-edge-warrant-summary.jsonl": "50bd69dc52383d939a614e792c5fb70a6c86dd969cfa5c04f112e95465afda44",
    f"{EDGE_RELATIVE}/deferred-no-edge-readback.jsonl": "9e5e67468a236cc917cd66415165afc7f6aaed23da0775889694bf0bf58320d1",
    f"{ADJUDICATION_RELATIVE}/manifest.json": "95105239c44105922c9c80defd8b0c0a898805acc87d971286759ae2e45d6933",
    f"{ADJUDICATION_RELATIVE}/adjudication.lock.json": "23ba9b2e3f421120aaadc0f4fec9a70e4c16fc9a2a0ed10b41aa007dadb0d774",
    f"{ADJUDICATION_RELATIVE}/proposed-node.json": "bd3e710131b656830b39663f99384135fccc629392258680c0bc5c1f261df66c",
    f"{ADJUDICATION_RELATIVE}/claim-boundaries.jsonl": "ea5c22f4d1f41d65fb76d7d54d3592edc2bd8b581010b59fb2690dee60084338",
    f"{ADJUDICATION_RELATIVE}/exact-anchor-selection.jsonl": "b53424018d8ed531e6e39b53eaacbdf8b7caee4d3cb22de000860a31dfaaa991",
    f"{ADJUDICATION_RELATIVE}/unresolved-items.jsonl": "71378ae25afa808716a75295c23ce45aa268fdfa0aaf09f72c3ae41aa7284ee2",
    f"{ARRAY_RELATIVE}/manifest-v0.4.json": "90140549a475405d32d5e006792ddaf863c4fb44ef955a0e4fd0fedd28d5cf81",
    f"{ARRAY_RELATIVE}/seed.lock.json": "3dfb27987429dd18cb21dd4a409b12237145a095ce5a6a70ee253d1074023f5b",
    f"{ARRAY_RELATIVE}/claim-graph-spine-data.json": "db8e62055a0a7802c37b525be3bc82e97536789fa6b316c61fa9b631e4aa3479",
    f"{ARRAY_RELATIVE}/node-brittleness.jsonl": "3808cb358589588bf163c311ccebbeca8f6a47186b84a88174dd59495d4b33f1",
    f"{ARRAY_RELATIVE}/node-warrant-status.jsonl": "f111e93f571fdba09f9b03f3ecaf1331b48499c567e0fcae23efb7c17f02df06",
    f"{ARRAY_RELATIVE}/claim-warrant-status.jsonl": "845d12aa6afd17fe77a74fc15faa893f9c6b84cadd0e713e261ff5aedfdfa415",
}
COUNTS = {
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
AUTHORITY = {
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

REMAINING_GAPS = {
    1: "The source establishes predictor-family-relative usable information, but applying that precedent to the full computational-observability tuple remains an internal synthesis.",
    2: "No blocking gap remains inside the exact stationary-process definition; its assumptions and absence of a cost claim remain binding limits.",
    3: "The no-free-lunch theorem is a non-positive domain-dependence boundary and cannot support a global reducibility or irreducibility claim.",
    4: "The cited Principle of Computational Equivalence and irreducibility discussion are background theses, not a theorem for the frozen COMPOBS-1 relation.",
    5: "The exact Koopman limitation is tied to a specific global finite-representation criterion and does not exclude local, approximate, or task-specific reductions.",
    6: "Decoder-relative sufficiency does not show that decoder mismatch explains a particular failure or establish dynamical, causal, or global closure.",
    7: "Logical depth separates description and execution cost but is not the COMPOBS-1 resource vector, baseline, or empirical verifier.",
    8: "The commuting construction is exact for a bounded one-dimensional cellular-automaton setting; transfer to general observer projections remains unproved.",
    9: "No blocking gap remains inside the exact finite-Markov-chain lumpability statement; finite-chain and exactness assumptions remain binding.",
    10: "No blocking gap remains inside the bounded engineering statement; the precedent does not imply universal behavioral or scientific equivalence.",
    11: "The source defines approximate bisimulation but does not prove that the internal Structural Similitude acceptance rule is or is not transitive.",
    12: "No blocking gap remains inside the terminology constraint; irreversible, partial, learned, and approximate mappings remain outside the groupoid warrant.",
    13: "Adaptive holdout overfitting is established, but the source does not by itself validate an implementation partition or prove behavioral equivalence.",
}

RATIONALES = {
    1: "Retain the formal relation warrant but withhold a standalone transfer claim that imports the complete COMPOBS-1 tuple.",
    2: "The exact conditional-future-distribution definition is directly bounded by the source and can receive a standalone formal warrant without implying closure or shortcut.",
    3: "A rival or null boundary contributes zero positive support and cannot create a standalone positive claim warrant.",
    4: "A background principle should remain a boundary and must not be promoted into proof of the node.",
    5: "A specific impossibility boundary should not be generalized to all finite or useful reductions.",
    6: "The relation preserves a decoder-relative limitation but does not warrant the broader causal explanation of prediction failure.",
    7: "The conceptual distinction is useful but remains separate from the node's operational cost and verification contract.",
    8: "The cellular-automaton result warrants a method precedent, not a domain-general closure theorem.",
    9: "The finite Markov statement is an exact, source-bounded formal result and can receive a standalone warrant without generalizing beyond lumpability.",
    10: "The complete-versus-partial engineering distinction is directly source-bounded and can be warranted without promoting Structural Similitude to universal equivalence.",
    11: "The boundary correctly blocks an automatic equivalence claim but supplies no direct verdict on the internal rule's transitivity.",
    12: "The groupoid carrier requirements are a direct formal terminology constraint and can be warranted only for exact reversible mappings.",
    13: "The statistical method warrant does not independently establish the complete implementation-to-science inference.",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise RuntimeError(f"expected object: {path}")
    return value


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    return [
        json.loads(line)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_jsonl(path: Path, values: list[dict[str, Any]]) -> None:
    path.write_text(
        "".join(json.dumps(value, ensure_ascii=False, separators=(",", ":")) + "\n" for value in values),
        encoding="utf-8",
    )


def decision_schema(contract_hash: str) -> dict[str, Any]:
    review_ids = [f"COMPOBS-NWB-REV-{index:02d}" for index in range(1, 16)]
    decision_authority = {key: value for key, value in AUTHORITY.items() if key != "human_node_warrant_review_completed"}
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$id": "urn:invariant-dynamics:computational-observability:node-warrant-brittleness-review-decision:v0.1",
        "type": "object",
        "additionalProperties": False,
        "required": [
            "artifact", "record_status", "parent_contract_sha256", "reviewer",
            "review_items", "overall_disposition", "overall_rationale",
            "attestation", "authority_boundary",
        ],
        "properties": {
            "artifact": {"const": "computational-observability-node-warrant-brittleness-review-decision-v0.1"},
            "record_status": {"enum": ["DRAFT_REVIEW_RECORD", "REVIEW_COMPLETE"]},
            "parent_contract_sha256": {"const": contract_hash},
            "reviewer": {
                "type": "object", "additionalProperties": False,
                "required": ["reviewer_id", "reviewed_at"],
                "properties": {
                    "reviewer_id": {"type": ["string", "null"]},
                    "reviewed_at": {"type": ["string", "null"], "format": "date-time"},
                },
            },
            "review_items": {
                "type": "array", "minItems": 15, "maxItems": 15,
                "items": {
                    "type": "object", "additionalProperties": False,
                    "required": ["id", "disposition", "notes", "change_requests"],
                    "properties": {
                        "id": {"enum": review_ids},
                        "disposition": {"enum": ["PENDING", "ACCEPT_PROPOSED", "REVISE", "REJECT"]},
                        "notes": {"type": ["string", "null"]},
                        "change_requests": {"type": "array", "items": {"type": "string", "minLength": 1}},
                    },
                },
            },
            "overall_disposition": {
                "enum": [
                    "PENDING",
                    "ACCEPT_COMPOBS_1_NODE_WARRANT_BRITTLENESS_REVIEW",
                    "REVISE_COMPOBS_1_NODE_WARRANT_BRITTLENESS_REVIEW",
                    "REJECT_COMPOBS_1_NODE_WARRANT_BRITTLENESS_REVIEW",
                ]
            },
            "overall_rationale": {"type": ["string", "null"]},
            "attestation": {
                "type": "object", "additionalProperties": False,
                "required": [
                    "all_thirteen_claim_reviews_completed", "node_review_completed",
                    "brittleness_eligibility_review_completed",
                    "four_bounded_claim_grants_acknowledged",
                    "six_boundary_warrants_non_positive_acknowledged",
                    "node_absent_from_v0_4_acknowledged",
                    "no_numeric_brittleness_score_acknowledged",
                    "no_changes_applied", "no_authority_acknowledged", "reviewer_signature",
                ],
                "properties": {
                    "all_thirteen_claim_reviews_completed": {"type": "boolean"},
                    "node_review_completed": {"type": "boolean"},
                    "brittleness_eligibility_review_completed": {"type": "boolean"},
                    "four_bounded_claim_grants_acknowledged": {"type": "boolean"},
                    "six_boundary_warrants_non_positive_acknowledged": {"type": "boolean"},
                    "node_absent_from_v0_4_acknowledged": {"type": "boolean"},
                    "no_numeric_brittleness_score_acknowledged": {"type": "boolean"},
                    "no_changes_applied": {"type": "boolean"},
                    "no_authority_acknowledged": {"type": "boolean"},
                    "reviewer_signature": {"type": ["string", "null"]},
                },
            },
            "authority_boundary": {
                "type": "object", "additionalProperties": False,
                "required": list(decision_authority),
                "properties": {key: {"const": value} for key, value in decision_authority.items()},
            },
        },
    }


def build() -> None:
    for relative, expected in PARENT_HASHES.items():
        actual = sha256(ROOT / relative)
        if actual != expected:
            raise RuntimeError(f"parent hash mismatch: {relative}: {actual} != {expected}")

    warrants = read_jsonl(EDGE / "edge-warrants.jsonl")
    boundaries = read_jsonl(EDGE / "boundary-edge-warrant-summary.jsonl")
    deferred = read_jsonl(EDGE / "deferred-no-edge-readback.jsonl")
    proposed_node = read_json(ADJUDICATION / "proposed-node.json")
    if len(warrants) != 13 or len(boundaries) != 9 or len(deferred) != 12:
        raise RuntimeError("unexpected COMPOBS-1 parent roster")

    PACKAGE.mkdir(parents=True, exist_ok=True)
    claim_reviews: list[dict[str, Any]] = []
    for index, warrant in enumerate(warrants, start=1):
        fragment_id = warrant["claim_fragment_id"]
        positive = warrant["positive_support_counting"]
        grant = fragment_id in GRANT_FRAGMENT_IDS
        if grant and not positive:
            raise RuntimeError(f"cannot propose positive claim warrant from boundary: {fragment_id}")
        outcome = (
            "GRANT_BOUNDED_STANDALONE_CLAIM_WARRANT_RETAIN_SOURCE_LIMITS"
            if grant
            else "WITHHOLD_STANDALONE_CLAIM_WARRANT_RETAIN_EDGE_WARRANT"
            if positive
            else "WITHHOLD_STANDALONE_CLAIM_WARRANT_RETAIN_NON_POSITIVE_BOUNDARY"
        )
        claim_reviews.append(
            {
                "review_item_id": f"COMPOBS-NWB-REV-{index:02d}",
                "review_item_type": "STANDALONE_CLAIM_WARRANT",
                "claim_fragment_id": fragment_id,
                "node_id": NODE_ID,
                "exact_claim": warrant["exact_internal_claim"],
                "edge_warrant_ids": [warrant["warrant_id"]],
                "warrant_classes": [warrant["warrant_class"]],
                "positive_edge_warrant_count": int(positive),
                "boundary_edge_warrant_count": int(not positive),
                "parent_warrant_binding": {
                    "path": f"{EDGE_RELATIVE}/edge-warrants.jsonl",
                    "sha256": PARENT_HASHES[f"{EDGE_RELATIVE}/edge-warrants.jsonl"],
                    "warrant_id": warrant["warrant_id"],
                },
                "remaining_gap": REMAINING_GAPS[index],
                "recommended_human_disposition": "ACCEPT_PROPOSED",
                "proposed_outcome": outcome,
                "rationale": RATIONALES[index],
                "review_status": "PENDING",
                "bounded_standalone_claim_warrant_proposed": grant,
                "external_source_warrant_changed": False,
                "standalone_claim_warrant_changed": False,
                "node_warrant_changed": False,
                "brittleness_recalculated": False,
                "score_changed": False,
            }
        )

    node_review = {
        "review_item_id": "COMPOBS-NWB-REV-14",
        "review_item_type": "NODE_WARRANT",
        "node_id": NODE_ID,
        "node_title": proposed_node["title"],
        "exact_node_claim": proposed_node["exact_claim"],
        "claim_fragment_ids": [item["claim_fragment_id"] for item in claim_reviews],
        "edge_warrant_ids": [item["warrant_id"] for item in warrants],
        "edge_warrant_count": 13,
        "positive_edge_warrant_count": 7,
        "boundary_edge_warrant_count": 6,
        "proposed_bounded_standalone_claim_warrant_count": 4,
        "unwarranted_claim_fragment_count": 9,
        "uncovered_boundary_ids": ["CB-COMPOBS-009"],
        "node_binding": {
            "path": f"{ADJUDICATION_RELATIVE}/proposed-node.json",
            "sha256": PARENT_HASHES[f"{ADJUDICATION_RELATIVE}/proposed-node.json"],
            "node_id": NODE_ID,
        },
        "remaining_gap": "The exact node is a composite internal synthesis. The accepted relations do not directly establish the complete tuple, a general cost-and-verification theorem, a validated reducibility pocket, global irreducibility, Structural Observability superiority, or the excluded holographic and rewrite-ontology claims. Nine fragments remain without proposed standalone claim warrants and CB-COMPOBS-009 has no external relation.",
        "recommended_human_disposition": "ACCEPT_PROPOSED",
        "proposed_outcome": "WITHHOLD_COMPOBS_1_NODE_WARRANT_RETAIN_RELATION_AND_BOUNDED_CLAIM_RECOMMENDATIONS",
        "rationale": "Four exact source-bounded fragments may be eligible for separate standalone claim warrants, but relation and fragment warrants do not compose automatically into whole-node authority.",
        "review_status": "PENDING",
        "external_source_warrant_changed": False,
        "standalone_claim_warrant_changed": False,
        "node_warrant_changed": False,
        "brittleness_recalculated": False,
        "score_changed": False,
    }
    review_rows = [*claim_reviews, node_review]

    brittleness = [
        {
            "review_item_id": "COMPOBS-NWB-REV-15",
            "review_item_type": "BRITTLENESS_ELIGIBILITY",
            "node_id": NODE_ID,
            "canonical_array_version": "v0.4",
            "node_present_in_canonical_graph": False,
            "node_present_in_brittleness_register": False,
            "node_present_in_node_warrant_register": False,
            "current_brittleness_score": None,
            "current_brittleness_band": None,
            "proposed_brittleness_score": None,
            "proposed_brittleness_band": None,
            "proposed_score_change": None,
            "numeric_recalculation_eligible": False,
            "reason": "COMPOBS-1 is still a proposed node outside the canonical v0.4 graph. It has no canonical node identity, baseline component vector, brittleness record, node-warrant record, or reviewed fault binding from which a valid score delta could be calculated.",
            "recommended_human_disposition": "ACCEPT_PROPOSED",
            "proposed_outcome": "DEFER_COMPOBS_1_BRITTLENESS_SCORING_UNTIL_SEPARATE_GRAPH_INTEGRATION_REVIEW",
            "interpretation_boundary": "Deferring a score does not imply high or low truth, scientific validity, readiness, safety, authority, or eventual graph eligibility.",
            "review_status": "PENDING",
            "brittleness_recalculated": False,
            "score_changed": False,
            "claim_graph_modified": False,
            "base_array_seed_modified": False,
        }
    ]

    boundary_readback = []
    for boundary in boundaries:
        fragment_ids = [
            item["claim_fragment_id"]
            for item in claim_reviews
            if next(
                warrant for warrant in warrants if warrant["warrant_id"] == item["edge_warrant_ids"][0]
            )["boundary_id"]
            == boundary["boundary_id"]
        ]
        boundary_readback.append(
            {
                **boundary,
                "claim_fragment_ids": fragment_ids,
                "proposed_bounded_standalone_claim_warrant_count": sum(
                    item["bounded_standalone_claim_warrant_proposed"]
                    for item in claim_reviews
                    if item["claim_fragment_id"] in fragment_ids
                ),
                "review_status": "PENDING",
                "node_warrant_changed": False,
                "brittleness_recalculated": False,
                "score_changed": False,
            }
        )

    fault_readback = {
        "artifact": "computational-observability-fault-routing-readback-v0.1",
        "node_id": NODE_ID,
        "fault_mapping_status": "NO_DIRECT_FAULT_BINDING_IDENTIFIED_IN_FROZEN_PARENT_ARTIFACTS",
        "mapped_fault_ids": [],
        "mapped_fault_count": 0,
        "fault_status_change_count": 0,
        "fault_closure_count": 0,
        "interpretation": "The package does not invent a fault mapping. Any future fault association requires a separate evidence-bound review against the fault ledger and Linear system of record.",
    }

    contract = {
        "artifact": "computational-observability-node-warrant-brittleness-review-contract-v0.1",
        "created_at": CREATED_AT,
        "objective": "Prepare human review of thirteen standalone claim-warrant recommendations, one node-warrant recommendation, and one brittleness-eligibility recommendation without applying any recommendation.",
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "parent_hashes": PARENT_HASHES,
        "review_rules": [
            "An exact relation warrant does not automatically create a blanket source, standalone claim, or node warrant.",
            "A standalone claim warrant may be proposed only when the exact fragment is directly within the accepted positive relation and its source assumptions remain binding.",
            "Non-positive boundary warrants always count as zero positive support.",
            "Standalone claim warrants do not automatically compose into a node warrant.",
            "The bounded no-observed-shortcut interpretation remains indexed to the frozen relation and cannot become proof of global irreducibility.",
            "A node absent from the canonical array has no valid baseline brittleness score and cannot receive a numerical recalculation in this package.",
            "Brittleness measures evidence-chain incompleteness, not truth, scientific validity, readiness, safety, or authority.",
            "No fault mapping may be invented from thematic similarity.",
            "No proposal modifies the graph, array seed, fault ledger, monograph, publication state, or repository history.",
        ],
        "review_counts": COUNTS,
        "proposed_bounded_claim_warrant_fragment_ids": sorted(GRANT_FRAGMENT_IDS),
        "authority_boundary": AUTHORITY,
    }
    write_json(PACKAGE / "review-contract.json", contract)
    contract_hash = sha256(PACKAGE / "review-contract.json")

    decision_authority = {key: value for key, value in AUTHORITY.items() if key != "human_node_warrant_review_completed"}
    template = {
        "artifact": "computational-observability-node-warrant-brittleness-review-decision-v0.1",
        "record_status": "DRAFT_REVIEW_RECORD",
        "parent_contract_sha256": contract_hash,
        "reviewer": {"reviewer_id": None, "reviewed_at": None},
        "review_items": [
            {"id": f"COMPOBS-NWB-REV-{index:02d}", "disposition": "PENDING", "notes": None, "change_requests": []}
            for index in range(1, 16)
        ],
        "overall_disposition": "PENDING",
        "overall_rationale": None,
        "attestation": {
            "all_thirteen_claim_reviews_completed": False,
            "node_review_completed": False,
            "brittleness_eligibility_review_completed": False,
            "four_bounded_claim_grants_acknowledged": False,
            "six_boundary_warrants_non_positive_acknowledged": False,
            "node_absent_from_v0_4_acknowledged": False,
            "no_numeric_brittleness_score_acknowledged": False,
            "no_changes_applied": False,
            "no_authority_acknowledged": False,
            "reviewer_signature": None,
        },
        "authority_boundary": decision_authority,
    }

    review_brief_lines = [
        "# COMPOBS-1 Node-Warrant and Brittleness Review Brief",
        "",
        "## Recommendation",
        "",
        "Retain all thirteen relation warrants. Propose four standalone claim warrants only for exact source-bounded formal or engineering statements, withhold the other nine standalone claim warrants, withhold the COMPOBS-1 node warrant, and defer numerical brittleness scoring because the node is not in the canonical v0.4 graph.",
        "",
        "| Item | Fragment or object | Recommendation |",
        "|---|---|---|",
    ]
    for item in claim_reviews:
        review_brief_lines.append(
            f"| {item['review_item_id']} | {item['claim_fragment_id']} | `{item['proposed_outcome']}` |"
        )
    review_brief_lines.extend(
        [
            f"| {node_review['review_item_id']} | {NODE_ID} node warrant | `{node_review['proposed_outcome']}` |",
            f"| {brittleness[0]['review_item_id']} | {NODE_ID} brittleness eligibility | `{brittleness[0]['proposed_outcome']}` |",
            "",
            "## Why the node remains unwarranted",
            "",
            "Four narrow fragments can be recommended for source-bounded standalone warrants, but nine fragments remain unwarranted, six relation warrants are non-positive boundaries, and CB-COMPOBS-009 has no external relation. The full node remains a composite internal synthesis and no validated reducibility pocket or domain-general cost-and-verification theorem has been established.",
            "",
            "## Why there is no score proposal",
            "",
            "COMPOBS-1 is absent from the frozen v0.4 graph, node-brittleness register, and node-warrant register. A numerical score would require inventing a baseline and therefore would not be a recalculation.",
            "",
            "No recommendation is applied by this package.",
        ]
    )

    checklist_lines = [
        "# COMPOBS-1 Human Review Checklist",
        "",
        "Mark each item `ACCEPT_PROPOSED`, `REVISE`, or `REJECT` in `decision-record.template.json`.",
        "",
        "## Standalone claim warrants",
        "",
    ]
    for item in claim_reviews:
        checklist_lines.append(
            f"- [ ] `{item['review_item_id']}` — `{item['claim_fragment_id']}` — `{item['proposed_outcome']}`"
        )
    checklist_lines.extend(
        [
            "",
            "## Node and brittleness",
            "",
            f"- [ ] `{node_review['review_item_id']}` — withhold the COMPOBS-1 node warrant.",
            f"- [ ] `{brittleness[0]['review_item_id']}` — defer numerical brittleness scoring until a separate graph-integration review establishes a canonical baseline.",
            "",
            "## Stop conditions",
            "",
            "Stop and revise if any boundary warrant is counted as positive support, a proposed claim warrant exceeds its exact source scope, the four proposed claim warrants are treated as a node warrant, a numerical score is invented, a fault mapping is inferred from thematic similarity, or any recommendation is applied inside this review package.",
        ]
    )

    readme = f"""# COMPOBS-1 Node-Warrant and Brittleness Review v0.1

This locked package prepares human review of what the thirteen accepted relation warrants mean for their exact claim fragments, the proposed COMPOBS-1 node, and brittleness eligibility.

The recommendation is:

- retain all thirteen exact relation warrants;
- propose four source-bounded standalone claim warrants for `COMPOBS-FRAGMENT-02`, `COMPOBS-FRAGMENT-09`, `COMPOBS-FRAGMENT-10`, and `COMPOBS-FRAGMENT-12`;
- withhold the other nine standalone claim warrants;
- withhold the COMPOBS-1 node warrant; and
- defer numerical brittleness scoring because COMPOBS-1 is not in the canonical v0.4 graph and has no baseline brittleness record.

The four proposed claim warrants remain limited to exact formal or engineering statements. They do not compose into a node warrant, establish a validated reducibility pocket, prove global computational irreducibility, show Structural Observability superiority, or support holographic physics or a rewrite ontology.

This is a pending review package. It applies no recommendation. No claim or node warrant, graph, score, brittleness, fault, monograph, publication, commit, or push state changes here.

The next gate is `{NEXT_GATE}`.

Validate from the repository root:

```bash
PYTHONPATH=experiments/src python3 experiments/scripts/validate_computational_observability_node_warrant_brittleness_review.py
```
"""
    state = {
        "package_id": PACKAGE_ID,
        "generated_at": CREATED_AT,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "counts": COUNTS,
        "proposed_bounded_claim_warrant_fragment_ids": sorted(GRANT_FRAGMENT_IDS),
        "node_warrant_recommendation": "WITHHOLD",
        "brittleness_recommendation": "DEFER_NO_CANONICAL_BASELINE",
        "fault_mapping_status": fault_readback["fault_mapping_status"],
        "authority": AUTHORITY,
    }
    event = {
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

    (PACKAGE / "README.md").write_text(readme, encoding="utf-8")
    write_jsonl(PACKAGE / "node-warrant-review-register.jsonl", review_rows)
    write_jsonl(PACKAGE / "brittleness-eligibility-review.jsonl", brittleness)
    write_jsonl(PACKAGE / "boundary-coverage-readback.jsonl", boundary_readback)
    (PACKAGE / "review-brief.md").write_text("\n".join(review_brief_lines) + "\n", encoding="utf-8")
    (PACKAGE / "review-checklist.md").write_text("\n".join(checklist_lines) + "\n", encoding="utf-8")
    write_json(PACKAGE / "decision-record.schema.json", decision_schema(contract_hash))
    write_json(PACKAGE / "decision-record.template.json", template)
    write_json(PACKAGE / "review-state.json", state)
    write_json(PACKAGE / "fault-routing-readback.json", fault_readback)
    write_jsonl(PACKAGE / "resolution-events.jsonl", [event])

    content_names = [
        "README.md",
        "review-contract.json",
        "node-warrant-review-register.jsonl",
        "brittleness-eligibility-review.jsonl",
        "boundary-coverage-readback.jsonl",
        "review-brief.md",
        "review-checklist.md",
        "decision-record.schema.json",
        "decision-record.template.json",
        "review-state.json",
        "fault-routing-readback.json",
        "resolution-events.jsonl",
    ]
    content_hashes = {name: sha256(PACKAGE / name) for name in content_names}
    manifest = {
        "package_id": PACKAGE_ID,
        "generated_at": CREATED_AT,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "scope": "Fifteen pending human recommendations with no applied claim, node, score, brittleness, graph, fault, monograph, publication, commit, or push change.",
        "parent_hashes": PARENT_HASHES,
        "files": content_hashes,
        "counts": COUNTS,
        "proposed_bounded_claim_warrant_fragment_ids": sorted(GRANT_FRAGMENT_IDS),
        "authority": AUTHORITY,
    }
    write_json(PACKAGE / "manifest.json", manifest)
    lock = {
        "package_id": PACKAGE_ID,
        "locked_at": CREATED_AT,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "manifest_sha256": sha256(PACKAGE / "manifest.json"),
        "parent_hashes": PARENT_HASHES,
        "review_files_sha256": content_hashes,
        "review_item_ids": [f"COMPOBS-NWB-REV-{index:02d}" for index in range(1, 16)],
        "claim_fragment_ids": [f"COMPOBS-FRAGMENT-{index:02d}" for index in range(1, 14)],
        "proposed_bounded_claim_warrant_fragment_ids": sorted(GRANT_FRAGMENT_IDS),
        "counts": COUNTS,
        "authority": AUTHORITY,
        "locked": True,
    }
    write_json(PACKAGE / "review.lock.json", lock)


if __name__ == "__main__":
    build()

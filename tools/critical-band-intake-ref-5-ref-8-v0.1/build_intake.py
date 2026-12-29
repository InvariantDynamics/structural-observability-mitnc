#!/usr/bin/env python3
"""Build the hash-bound REF-5 / REF-8 Critical-band review intake."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[2]
SEED = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.3/artifacts"
)
FAULT_LEDGER = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "fault-ledger/research-monograph-fault-ledger.xlsx"
)
PACKAGE = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "critical-band-intake-ref-5-ref-8-v0.1"
)

STATUS = "READY_FOR_INTERNAL_PASSAGE_ADJUDICATION_NOT_STARTED"
NEXT_GATE = "EXECUTE_REF_5_REF_8_INTERNAL_PASSAGE_ADJUDICATION"
SELECTED_NODE_IDS = ("REF-5", "REF-8")
SUPPLEMENTAL_PASSAGES = {
    "REF-5": ("PASS-SRC-022-00014", "PASS-SRC-023-00023"),
    "REF-8": ("PASS-SRC-022-00016", "PASS-SRC-023-00025"),
}
ALREADY_HANDLED = (
    "FOG-2",
    "FOG-3",
    "OBS-2",
    "QFG-2",
    "PRJ-1",
    "PSH-1",
    "PS-3",
    "REF-3",
)

PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.3/artifacts/manifest-v0.3.json":
        "3c062561cd575ea15019bcdaf9fe5dab697ac66c49bb8d6a9467085cc16a9e1b",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.3/artifacts/seed.lock.json":
        "d2ea8c925f7c2fd8dbfb249fca6ffeb8ebc1556b819afc19190d530dbe2be827",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.3/artifacts/claim-graph-spine-data.json":
        "db8e62055a0a7802c37b525be3bc82e97536789fa6b316c61fa9b631e4aa3479",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.3/artifacts/node-brittleness.jsonl":
        "942fd9cff939430bddb5dd4b5497f569d014764d766829051a3ff8b378d9899e",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.3/artifacts/internal-passages.jsonl":
        "1eb78cfe5fd6e55dc7244ee1039f57c0c8e4f3519bcda63c70a8c1854e5cd932",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.3/artifacts/internal-source-registry.jsonl":
        "2a11bbc1c4fb06520c7b9959f93bb599fc6a756a5d4aa0b17562f035b4d3e770",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.3/artifacts/node-internal-passage-mappings.jsonl":
        "2d479094fafc9140819bd91de87d7755f059e4769eee380d32bd66d4a340ab8d",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.3/artifacts/node-external-reading-edges.jsonl":
        "dc2351b77eb4ed6c1238c574eeeb6d572fda177ce155f95eb240d2b186cb31fc",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.3/artifacts/external-source-registry.jsonl":
        "058f649b1398e571e5ad2e2a33198d23d35bab38d406e0876d8e43c64ba0d6c6",
    "projects/structural-observability-theory/research-monograph/"
    "fault-ledger/research-monograph-fault-ledger.xlsx":
        "7cd094bb1bd94eb4098d0070acd7675347e156b66796200d7f668d9a57c1412e",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"expected JSON object: {path}")
    return value


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        value = json.loads(line)
        if not isinstance(value, dict):
            raise ValueError(f"expected JSON object line: {path}")
        rows.append(value)
    return rows


def write_json(path: Path, value: Any) -> None:
    path.write_text(
        json.dumps(value, indent=2, ensure_ascii=False, sort_keys=False) + "\n",
        encoding="utf-8",
    )


def write_jsonl(path: Path, rows: Iterable[dict[str, Any]]) -> None:
    path.write_text(
        "".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for row in rows),
        encoding="utf-8",
    )


def verify_parent_hashes() -> None:
    for relative, expected in PARENT_HASHES.items():
        actual = sha256(ROOT / relative)
        if actual != expected:
            raise RuntimeError(f"parent hash mismatch: {relative}: {actual} != {expected}")


def build() -> None:
    verify_parent_hashes()
    PACKAGE.mkdir(parents=True, exist_ok=True)

    spine = read_json(SEED / "claim-graph-spine-data.json")
    graph_nodes = {row["node_id"]: row for row in spine["nodes"]}
    search_packets = {row["node_id"]: row for row in spine["search_packets"]}
    brittleness = {row["node_id"]: row for row in read_jsonl(SEED / "node-brittleness.jsonl")}
    mappings = [
        row
        for row in read_jsonl(SEED / "node-internal-passage-mappings.jsonl")
        if row.get("node_id") in SELECTED_NODE_IDS
    ]
    passages = {row["passage_id"]: row for row in read_jsonl(SEED / "internal-passages.jsonl")}
    external_edges = [
        row
        for row in read_jsonl(SEED / "node-external-reading-edges.jsonl")
        if row.get("node_id") in SELECTED_NODE_IDS
    ]
    external_sources = {
        row["external_source_id"]: row
        for row in read_jsonl(SEED / "external-source-registry.jsonl")
    }

    supplemental = []
    for node_id, passage_ids in SUPPLEMENTAL_PASSAGES.items():
        for index, passage_id in enumerate(passage_ids, start=1):
            supplemental.append(
                {
                    "candidate_id": f"SUP-{node_id}-{index:02d}",
                    "node_id": node_id,
                    "candidate_role": "Exact claim-graph anchor candidate",
                    "selection_reason": (
                        "The frozen core or expanded claim graph contains the node label, type, status, "
                        "and formal statement, but this passage was absent from the eight machine-ranked mappings."
                    ),
                    "adjudication_status": "PENDING_NOT_ADJUDICATED",
                    "warrant_status": "NO_WARRANT",
                    "parent_passage": passages[passage_id],
                }
            )

    source_ids = {
        row["source_id"] for row in mappings
    } | {
        row["parent_passage"]["source_id"] for row in supplemental
    }
    internal_sources = [
        row
        for row in read_jsonl(SEED / "internal-source-registry.jsonl")
        if row.get("source_id") in source_ids
    ]
    external_intake = [
        {
            "intake_id": f"INTAKE-{edge['edge_id']}",
            "node_id": edge["node_id"],
            "parent_edge": edge,
            "parent_source": external_sources[edge["external_source_id"]],
            "full_text_access_status": "NOT_ASSESSED",
            "appraisal_status": "NOT_APPRAISED_METADATA_ONLY",
            "selection_status": "CANDIDATE_NOT_SELECTED_AS_SUPPORT",
            "warrant_status": "NO_WARRANT",
        }
        for edge in external_edges
    ]

    node_register = []
    for node_id in SELECTED_NODE_IDS:
        node_register.append(
            {
                "node_id": node_id,
                "selection_status": "SELECTED_FOR_NEXT_BOUNDED_SLICE",
                "graph_node": graph_nodes[node_id],
                "brittleness_record": brittleness[node_id],
                "selection_rationale": (
                    "Highest remaining T0 canonical reference node and direct F04 route."
                    if node_id == "REF-5"
                    else "Same desired/admissible reference cluster as REF-5; Critical T0 architecture node linking target regions to constrained candidate-trajectory ranking."
                ),
                "fault_routes": ["F04", "F18", "F33"],
                "appraisal_status": "NOT_STARTED",
                "warrant_status": "NO_WARRANT",
            }
        )

    selection_candidates = [
        {
            "node_id": "REF-5",
            "score": brittleness["REF-5"]["brittleness_score"],
            "priority_tier": brittleness["REF-5"]["priority_tier"],
            "disposition": "SELECTED_PRIMARY",
            "reason": "Tied for the highest remaining brittleness score, canonical T0, and directly routed to F04.",
        },
        {
            "node_id": "REF-8",
            "score": brittleness["REF-8"]["brittleness_score"],
            "priority_tier": brittleness["REF-8"]["priority_tier"],
            "disposition": "SELECTED_PAIRED",
            "reason": "Critical T0 node in the same desired/admissible reference cluster; keeps one coherent two-node slice.",
        },
        {
            "node_id": "MOF-3",
            "score": brittleness["MOF-3"]["brittleness_score"],
            "priority_tier": brittleness["MOF-3"]["priority_tier"],
            "disposition": "DEFERRED",
            "reason": "Same top score as REF-5 but a later T2 branch with manual fault routing; canonical fault repair takes precedence.",
        },
        {
            "node_id": "ARR-6",
            "score": brittleness["ARR-6"]["brittleness_score"],
            "priority_tier": brittleness["ARR-6"]["priority_tier"],
            "disposition": "DEFERRED",
            "reason": "Belongs to the separate relational-advantage kill-gate route F10/F11/F30.",
        },
        {
            "node_id": "CAU-1",
            "score": brittleness["CAU-1"]["brittleness_score"],
            "priority_tier": brittleness["CAU-1"]["priority_tier"],
            "disposition": "DEFER_TO_GRAPH_REPAIR",
            "reason": "No node definition was recovered; repair the graph identity before literature appraisal.",
        },
        {
            "node_id": "REF-7",
            "score": brittleness["REF-7"]["brittleness_score"],
            "priority_tier": brittleness["REF-7"]["priority_tier"],
            "disposition": "CONTEXT_ONLY",
            "reason": "Same desired/admissible reference cluster, but Medium rather than Critical; retain as adjacent context without expanding this slice.",
        },
    ]

    fault_routes = [
        {
            "fault_id": "F04",
            "linear_id": "ID-239",
            "title": "Canonicalize four typed reference-state classes",
            "ledger_locator": "Fault Ledger!A9:S9",
            "observed_status": "In Review",
            "observed_disposition": "Formalized",
            "relationship": "PRIMARY",
            "slice_effect": "No status or disposition change; prepare evidence review for desired/admissible reference semantics.",
        },
        {
            "fault_id": "F18",
            "linear_id": "ID-253",
            "title": "Separate warrant, jurisdiction, access, and action authority",
            "ledger_locator": "Fault Ledger!A23:S23",
            "observed_status": "Backlog",
            "observed_disposition": "Open",
            "relationship": "BOUNDARY",
            "slice_effect": "Any navigation/ranking statement must remain separate from action authority.",
        },
        {
            "fault_id": "F33",
            "linear_id": "ID-336",
            "title": "Prove delegated-authority containment under disconnection and compromise",
            "ledger_locator": "Fault Ledger!A38:S38",
            "observed_status": "Backlog",
            "observed_disposition": "New",
            "relationship": "DOWNSTREAM_BOUNDARY",
            "slice_effect": "Target and path ranking cannot expand a Command's delegated authority envelope.",
        },
    ]

    search_plans = [
        {
            "plan_id": "SEARCH-REF-5-V0.1",
            "node_id": "REF-5",
            "status": "PREREGISTERED_NOT_EXECUTED",
            "exact_internal_claim_target": (
                "A desired/admissible reference is a typed target object, preferably an admissible region when safety, viability, uncertainty, or multiple acceptable configurations matter; it is neither observation nor forecast."
            ),
            "query_families": [
                "target set OR goal set OR terminal set AND constrained control",
                "viability kernel OR controlled invariant set AND admissible region",
                "reference governor AND constraints AND target trajectory",
                "reach-avoid OR safe set AND uncertainty AND control",
                "distance to set OR set-valued target AND decision making",
            ],
            "required_source_roles": [
                "CLOSEST_DEFINITIONAL_PRECEDENT",
                "MEASUREMENT_OR_DERIVATION_METHOD",
                "RIVAL_OR_LIMITATION",
                "SAFETY_OR_VIABILITY_BOUNDARY",
            ],
            "seed_candidate_rule": "Treat all four inherited metadata candidates as unselected until identity, full text, and exact claim fit are assessed.",
            "stop_condition": "Two consecutive search rounds add no new construct, method, rival mechanism, or materially different evidence class.",
        },
        {
            "plan_id": "SEARCH-REF-8-V0.1",
            "node_id": "REF-8",
            "status": "PREREGISTERED_NOT_EXECUTED",
            "exact_internal_claim_target": (
                "Rank baseline and candidate counterfactual trajectories by expected target-relative cost-to-go under declared dynamics, uncertainty, risk, viability, resources, jurisdiction, and action-authority constraints; simulation does not authorize intervention."
            ),
            "query_families": [
                "model predictive control AND terminal set AND constraints AND uncertainty",
                "stochastic reachability AND target set AND risk constraints",
                "viability theory AND cost to go AND constrained trajectory",
                "reference governor AND model mismatch AND recursive feasibility",
                "planning under model uncertainty AND safe intervention ranking",
            ],
            "required_source_roles": [
                "ARCHITECTURE_PRECEDENT",
                "TRAJECTORY_RANKING_METHOD",
                "MODEL_MISMATCH_OR_FAILURE_MODE",
                "SIMULATION_TO_ACTION_AUTHORITY_BOUNDARY",
            ],
            "terminology_boundary": "Do not infer or expand the acronym PRA until an exact internal source defines it.",
            "seed_candidate_rule": "Treat all four inherited metadata candidates as unselected until identity, full text, and exact claim fit are assessed.",
            "stop_condition": "Two consecutive search rounds add no new construct, method, rival mechanism, or materially different evidence class.",
        },
    ]

    parent_bindings = [
        {"path": path, "sha256": digest}
        for path, digest in sorted(PARENT_HASHES.items())
    ]
    contract = {
        "artifact": "critical-band-intake-ref-5-ref-8-contract-v0.1",
        "version": "v0.1",
        "created_at": "2026-08-25",
        "status": STATUS,
        "scope": (
            "Select and preregister the next two-node Critical-band review slice from evidence seed v0.3. "
            "The slice covers REF-5 desired/admissible reference and REF-8 PRA navigation geometry only."
        ),
        "selected_node_ids": list(SELECTED_NODE_IDS),
        "already_handled_node_ids": list(ALREADY_HANDLED),
        "selection_rules": [
            "Exclude nodes already reviewed or changed by the accepted v0.3 overlay.",
            "Do not send unresolved repair-registry identifiers into literature appraisal.",
            "Prioritize a T0 canonical node with direct open-fault routing over a same-score T2 later branch.",
            "Pair at most one semantically adjacent Critical T0 node so the slice remains coherent and bounded.",
            "Do not lower brittleness or change warrant state at selection time.",
        ],
        "review_sequence": [
            "Adjudicate the sixteen frozen machine-ranked internal passage mappings.",
            "Adjudicate the four supplemental exact claim-graph anchor candidates.",
            "Select exact internal anchors and carry through any attached internal citations.",
            "Freeze the exact claim boundary and terminology, including the unresolved PRA expansion.",
            "Only then execute the preregistered external search and full-text appraisal in a later slice.",
        ],
        "parent_bindings": parent_bindings,
        "fault_routes": ["F04", "F18", "F33"],
        "authority_boundary": {
            "internal_passage_adjudication_executed": False,
            "literature_search_executed": False,
            "full_text_appraisal_executed": False,
            "external_source_selected": False,
            "typed_edge_created": False,
            "edge_warrant_granted": False,
            "claim_warrant_changed": False,
            "node_warrant_changed": False,
            "brittleness_recalculated": False,
            "fault_closed": False,
            "monograph_text_changed": False,
            "action_authority_granted": False,
            "publication_authorized": False,
        },
        "next_gate": NEXT_GATE,
    }
    review_state = {
        "artifact": "critical-band-intake-ref-5-ref-8-state-v0.1",
        "status": STATUS,
        "selection_complete": True,
        "selected_node_ids": list(SELECTED_NODE_IDS),
        "selected_node_count": 2,
        "machine_ranked_internal_passage_count": len(mappings),
        "supplemental_internal_anchor_candidate_count": len(supplemental),
        "internal_source_count": len(internal_sources),
        "external_metadata_candidate_count": len(external_intake),
        "search_plan_count": len(search_plans),
        "internal_passage_adjudication_count": 0,
        "literature_search_executed": False,
        "full_text_appraised_source_count": 0,
        "typed_edge_count": 0,
        "edge_warrant_count": 0,
        "claim_warrant_count": 0,
        "node_warrant_count": 0,
        "brittleness_recalculation_count": 0,
        "fault_closed_count": 0,
        "monograph_text_changed": False,
        "action_authority_granted": False,
        "publication_authorized": False,
        "next_gate": NEXT_GATE,
    }

    readme = """# Critical-Band Intake: REF-5 and REF-8 v0.1

This package selects the next bounded monograph review slice from the v0.3 Epistemic Array seed. The selected nodes are:

- **REF-5 — Desired or admissible reference**
- **REF-8 — PRA navigation geometry**

## Why this slice is next

REF-5 is tied for the highest remaining brittleness score, sits on the T0 canonical spine, and directly advances F04, the still-in-review reference-state fault. REF-8 is the matching Critical T0 architecture node that connects desired/admissible regions to constrained counterfactual-trajectory ranking. The fault ledger groups REF-5, REF-7, and REF-8 under the same desired/admissible reference route; REF-7 remains context only because it is Medium rather than Critical.

MOF-3 has the same raw score as REF-5 but remains deferred because it is a later T2 branch with no direct fault route. CAU-1 is deferred to graph repair because no node definition was recovered.

## What is staged

- two frozen node records and the documented selection ranking;
- sixteen machine-ranked internal passage candidates;
- four supplemental exact claim-graph anchor candidates that the machine ranking missed;
- the twelve internal papers represented by those passages;
- eight inherited external metadata candidates, all explicitly unselected and unwarranted;
- two refined search plans that have not been executed; and
- fault routing for F04, with F18 and F33 retained as authority boundaries.

## What this package does not do

No internal passage has been adjudicated. No literature search or full-text appraisal has been performed. No external source has been selected as support. No typed evidence edge or warrant has been created. The v0.3 brittleness scores remain REF-5 = 97 Critical and REF-8 = 92 Critical. No fault is closed, no monograph prose is changed, and no action or publication authority is granted.

The next gate is `EXECUTE_REF_5_REF_8_INTERNAL_PASSAGE_ADJUDICATION`.
"""
    rationale = """# Selection Rationale

## Decision

Select REF-5 and REF-8 as the next two-node Critical-band review slice.

## Ranking logic

1. Previously reviewed or v0.3-overlay nodes are excluded from a new slice.
2. Undefined repair-registry identifiers are routed to graph repair before literature review.
3. Between the two score-97 nodes, REF-5 outranks MOF-3 operationally because REF-5 is T0 canonical and directly routes to the still-in-review F04 fault, while MOF-3 is a T2 later branch.
4. REF-8 is the smallest coherent partner: it is Critical, T0, in the same REF family, and operationalizes how a desired/admissible region enters constrained path ranking.
5. REF-7 is relevant context but is not selected because its v0.3 score is 49 Medium. Adding it would widen the slice beyond the Critical band.

## Known brittle spots carried into review

- The machine-ranked passage list missed exact REF-5 and REF-8 statements already present in the frozen core and expanded claim graph.
- None of the selected internal passages currently carries a resolved citation directly supporting either node.
- The eight external records are discovery metadata only; several appear terminologically weak or inherited at paper level.
- `PRA` is not expanded by an exact selected internal source. The review must preserve that ambiguity rather than invent an expansion.
- A target or ranked path is not an observation, forecast, realized state, action authorization, or safety certificate.

## Stop boundary

This slice ends after selection and preregistration. Internal passage adjudication, citation pull-through, external search, source appraisal, edge typing, warrant decisions, brittleness recalculation, fault disposition changes, and monograph integration require later bounded gates.
"""

    write_jsonl(PACKAGE / "selected-nodes.jsonl", node_register)
    write_jsonl(PACKAGE / "selection-candidates.jsonl", selection_candidates)
    write_jsonl(PACKAGE / "fault-routing.jsonl", fault_routes)
    write_jsonl(PACKAGE / "internal-source-register.jsonl", sorted(internal_sources, key=lambda row: row["source_id"]))
    write_jsonl(PACKAGE / "internal-passage-intake.jsonl", sorted(mappings, key=lambda row: row["mapping_id"]))
    write_jsonl(PACKAGE / "supplemental-internal-anchor-candidates.jsonl", supplemental)
    write_jsonl(PACKAGE / "external-source-intake.jsonl", external_intake)
    write_jsonl(PACKAGE / "search-plans.jsonl", search_plans)
    write_json(PACKAGE / "selection-contract.json", contract)
    write_json(PACKAGE / "review-state.json", review_state)
    (PACKAGE / "README.md").write_text(readme, encoding="utf-8")
    (PACKAGE / "selection-rationale.md").write_text(rationale, encoding="utf-8")

    content_files = sorted(
        path for path in PACKAGE.iterdir()
        if path.is_file() and path.name not in {"manifest.json", "intake.lock.json"}
    )
    artifact_hashes = {path.name: sha256(path) for path in content_files}
    counts = {
        "selected_nodes": 2,
        "machine_ranked_internal_passages": len(mappings),
        "supplemental_internal_anchor_candidates": len(supplemental),
        "internal_sources": len(internal_sources),
        "external_metadata_candidates": len(external_intake),
        "search_plans": len(search_plans),
        "fault_routes": len(fault_routes),
        "internal_passage_adjudications": 0,
        "full_text_appraisals": 0,
        "typed_edges": 0,
        "edge_warrants": 0,
        "node_warrants": 0,
        "fault_closures": 0,
    }
    manifest = {
        "artifact": "critical-band-intake-ref-5-ref-8-manifest-v0.1",
        "generated_at": "2026-08-25",
        "status": STATUS,
        "scope": "Selection and preregistration only for REF-5 and REF-8.",
        "selected_node_ids": list(SELECTED_NODE_IDS),
        "parent_bindings": parent_bindings,
        "files": [
            {"file": name, "sha256": digest}
            for name, digest in artifact_hashes.items()
        ],
        "counts": counts,
        "authority_boundary": contract["authority_boundary"],
        "next_gate": NEXT_GATE,
    }
    write_json(PACKAGE / "manifest.json", manifest)
    lock = {
        "artifact": "critical-band-intake-ref-5-ref-8-lock-v0.1",
        "locked_date": "2026-08-25",
        "status": STATUS,
        "manifest_sha256": sha256(PACKAGE / "manifest.json"),
        "parent_bindings": parent_bindings,
        "artifact_hashes": artifact_hashes,
        "counts": counts,
        "selected_node_ids": list(SELECTED_NODE_IDS),
        "authority_boundary": contract["authority_boundary"],
        "next_gate": NEXT_GATE,
    }
    write_json(PACKAGE / "intake.lock.json", lock)

    print(json.dumps({
        "package": str(PACKAGE),
        "status": STATUS,
        "selected_node_ids": SELECTED_NODE_IDS,
        "counts": counts,
        "next_gate": NEXT_GATE,
    }, indent=2))


if __name__ == "__main__":
    build()

#!/usr/bin/env python3
"""Build Epistemic Array evidence seed v0.5 from frozen v0.4 and COMPOBS-1."""

from __future__ import annotations

import argparse
from collections import Counter
import copy
import hashlib
import json
from pathlib import Path
import shutil
import zipfile


ROOT = Path(__file__).resolve().parents[2]
MONOGRAPH = ROOT / "projects" / "structural-observability-theory" / "research-monograph"
BASE_PACKAGE = MONOGRAPH / "epistemic-array-evidence-seed-v0.4"
BASE = BASE_PACKAGE / "artifacts"
COMPOBS = MONOGRAPH / "computational-observability-canonical-graph-integration-v0.1"
PACKAGE = MONOGRAPH / "epistemic-array-evidence-seed-v0.5"
OUT = PACKAGE / "artifacts"
RELEASE = MONOGRAPH / "releases" / "epistemic-array-evidence-seed-v0.5.zip"
GENERATED_DATE = "2026-08-27"
STATUS = "REBUILT_FROM_FROZEN_V0_4_AND_ACCEPTED_COMPOBS_1_OVERLAY"
NEXT_GATE = "SELECT_NEXT_CRITICAL_BAND_SLICE_AFTER_V0_5"

PARENT_HASHES = {
    BASE / "manifest-v0.4.json": "90140549a475405d32d5e006792ddaf863c4fb44ef955a0e4fd0fedd28d5cf81",
    BASE / "seed.lock.json": "3dfb27987429dd18cb21dd4a409b12237145a095ce5a6a70ee253d1074023f5b",
    BASE / "claim-graph-spine-data.json": "db8e62055a0a7802c37b525be3bc82e97536789fa6b316c61fa9b631e4aa3479",
    BASE / "node-brittleness.jsonl": "3808cb358589588bf163c311ccebbeca8f6a47186b84a88174dd59495d4b33f1",
    BASE / "node-external-coverage.jsonl": "c3015ce7756fda2147bf19db90404d9d923d123c6f9eefe192a8e1f8d8e889a3",
    BASE / "epistemic-array-import-v0.4.jsonl": "7789796619283240947a3d1ce356b335c69784be870224d9b7e5a9036f9b7e87",
    COMPOBS / "manifest.json": "0f8b9b40d813945adcb3b9764cd184a0f892a27f4dc170e239eba9d6839201ab",
    COMPOBS / "integration.lock.json": "ee8e0eb5646628532ab5c798189a17363b6a755e1dde27b32b35475d6d0c10aa",
}

BASE_EXCLUDES = {
    "manifest-v0.4.json",
    "seed.lock.json",
    "seed-state-v0.4.json",
    "epistemic-array-evidence-seed-v0.4.xlsx",
    "epistemic-array-evidence-seed-v0.4.xlsx.inspect.ndjson",
    "epistemic-array-import-v0.4.jsonl",
    "evidence-seed-methodology-v0.4.md",
    "claim-graph-spine-data.json",
    "node-brittleness.jsonl",
    "node-external-coverage.jsonl",
    "claim-warrant-status.jsonl",
    "node-warrant-status.jsonl",
    "critical-band-rerank-v0.4.jsonl",
    "critical-band-routing-v0.4.jsonl",
}

COMPOBS_COPIES = {
    "canonical-node.json": "combops-canonical-node.json",
    "internal-source-bindings.jsonl": "combops-internal-source-bindings.jsonl",
    "internal-decision-anchors.jsonl": "combops-internal-decision-anchors.jsonl",
    "external-source-registry.jsonl": "combops-external-source-registry.jsonl",
    "external-source-appraisals.jsonl": "combops-external-source-appraisals.jsonl",
    "inherited-citation-provenance.jsonl": "combops-inherited-citation-provenance.jsonl",
    "appraisal-role-coverage.jsonl": "combops-appraisal-role-coverage.jsonl",
    "source-excerpts.jsonl": "combops-source-excerpts.jsonl",
    "typed-source-edges.jsonl": "combops-typed-source-edges.jsonl",
    "edge-warrants.jsonl": "combops-edge-warrants.jsonl",
    "claim-warrant-status.jsonl": "combops-claim-warrant-status.jsonl",
    "node-warrant-status.jsonl": "combops-node-warrant-status.jsonl",
    "node-brittleness-overlay.jsonl": "combops-node-brittleness-overlay.jsonl",
    "node-brittleness-overlay.schema.json": "combops-node-brittleness-overlay.schema.json",
    "semantic-boundaries.jsonl": "combops-semantic-boundaries.jsonl",
    "fault-routing-readback.json": "combops-fault-routing-readback.json",
    "array-overlay-state.json": "combops-array-overlay-state.json",
    "epistemic-array-overlay-import-v0.5.jsonl": "combops-overlay-import-v0.5.jsonl",
    "resolution-events.jsonl": "combops-resolution-events.jsonl",
    "integration-contract.json": "combops-integration-contract.json",
    "manifest.json": "combops-integration-manifest.json",
    "integration.lock.json": "combops-integration.lock.json",
}

COMPONENTS = (
    "internal_grounding_gap",
    "citation_resolution_gap",
    "direct_external_gap",
    "method_gap",
    "rival_gap",
    "role_diversity_gap",
    "candidate_volume_gap",
    "inherited_provenance_gap",
)

PRIOR_REVIEW_PACKAGES = {
    "FOG-2": "critical-band-review-fog-2-fog-3-v0.1",
    "FOG-3": "critical-band-review-fog-2-fog-3-v0.1",
    "PRJ-1": "critical-band-review-prj-1-psh-1-v0.1",
    "PSH-1": "critical-band-review-prj-1-psh-1-v0.1",
    "OBS-2": "critical-band-review-obs-2-qfg-2-v0.1",
    "QFG-2": "critical-band-review-obs-2-qfg-2-v0.1",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def write_jsonl(path: Path, rows: list[dict]) -> None:
    path.write_text(
        "".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for row in rows),
        encoding="utf-8",
    )


def require_hashes() -> None:
    mismatches = [str(path) for path, expected in PARENT_HASHES.items() if not path.is_file() or sha256(path) != expected]
    if mismatches:
        raise RuntimeError(f"parent binding mismatch: {mismatches}")


def parent_bindings() -> list[dict]:
    return [{"path": str(path.relative_to(ROOT)), "sha256": expected} for path, expected in PARENT_HASHES.items()]


def primary_artifact(binding: dict) -> dict:
    return next((item for item in binding["artifacts"] if item["role"] == "primary_text"), binding["artifacts"][0])


def build_graph() -> dict:
    graph = copy.deepcopy(json.loads((BASE / "claim-graph-spine-data.json").read_text(encoding="utf-8")))
    canonical = json.loads((COMPOBS / "canonical-node.json").read_text(encoding="utf-8"))
    node = copy.deepcopy(canonical["node_row"])
    node["disposition"] = "Accepted constrained admission in v0.5"
    node["array_status"] = "Integrated in Epistemic Array evidence seed v0.5"
    graph["nodes"].append(node)

    bindings = sorted(read_jsonl(COMPOBS / "internal-source-bindings.jsonl"), key=lambda row: row["source_id"])
    anchors = read_jsonl(COMPOBS / "internal-decision-anchors.jsonl")
    anchor_by_source = {binding["source_id"]: [] for binding in bindings}
    for anchor in anchors:
        anchor_by_source[anchor["source_id"]].append(anchor)

    source_map = {}
    for index, binding in enumerate(bindings, start=26):
        source_id = f"SRC-{index:03d}"
        source_map[binding["source_id"]] = source_id
        artifact = primary_artifact(binding)
        graph["sources"].append({
            "source_id": source_id,
            "citation_key": f"combops_internal_{index - 25:03d}",
            "title": binding["title"],
            "authors": "Internal authorship not independently verified",
            "year": 2026,
            "source_type": binding["source_kind"],
            "venue_publisher": "Internal research corpus",
            "peer_reviewed": "Not asserted",
            "evidence_class": f"{binding['evidence_stage']}; internal lineage only",
            "verification_status": "Exact artifact path and SHA-256 bound in accepted COMPOBS-1 overlay",
            "local_path": artifact["path"],
            "doi": "",
            "url": "",
            "notes": f"Original binding {binding['source_id']}; {len(anchor_by_source[binding['source_id']])} selected decision anchor(s); not external support.",
        })

    for index, binding in enumerate(bindings, start=497):
        selected = sorted(anchor_by_source[binding["source_id"]], key=lambda row: row["anchor_id"])
        graph["edges"].append({
            "edge_id": f"EDGE-{index:04d}",
            "node_id": "COMPOBS-1",
            "source_id": source_map[binding["source_id"]],
            "role": "Internal decision lineage",
            "polarity": "Provenance / contextual",
            "evidentiary_fit": "E0/E1 internal lineage only; not external support",
            "scope": "; ".join(row["anchor_id"] for row in selected),
            "warrant": "Hash-bound selected internal anchors; no external claim or node warrant",
            "review_status": "Human graph integration accepted",
            "array_status": "Integrated in v0.5",
            "notes": f"Source binding {binding['source_id']} contributes {len(selected)} selected anchor(s).",
        })

    graph["search_packets"].append({
        "packet_id": "SEARCH-175",
        "node_id": "COMPOBS-1",
        "review_stream": node["review_stream"],
        "priority_tier": node["priority_tier"],
        "primary_query": "(computational observability OR resource-bounded prediction OR predictive equivalence OR lumpability) AND (cost model OR verifier OR controlled benchmark)",
        "alternate_query": "computational irreducibility reducibility pockets no observed shortcut AND (baseline OR rival OR null OR limitation)",
        "target_databases": "Crossref; Google Scholar; Semantic Scholar; ACM Digital Library; IEEE Xplore; arXiv; OpenReview",
        "inclusion_criteria": "Primary or authoritative source with explicit fit to the declared relation, method, resource accounting, verification, or rival boundary.",
        "exclusion_criteria": "Analogy-only material; claims of global irreducibility from a bounded search; sources that omit the declared algorithm class or cost boundary.",
        "required_comparison": "Controlled baseline and rival or null conditions with full resource accounting before any validated reducibility-pocket claim.",
        "stop_condition": "Stop only after the declared relation is frozen and two consecutive rounds add no new construct, method, rival mechanism, or evidence class.",
        "search_status": "Bounded relation-level appraisal complete; composite node warrant remains withheld",
        "last_searched": GENERATED_DATE,
        "notes": "Twenty-five sources were appraised and thirteen exact relations warranted; four bounded claim warrants do not compose into a node warrant.",
    })
    graph["coverage"].append({
        "node_id": "COMPOBS-1",
        "title": node["title"],
        "priority_tier": node["priority_tier"],
        "review_stream": node["review_stream"],
        "seed_edge_count": 8,
        "external_anchor_count": 7,
        "method_source_count": 2,
        "rival_source_count": 6,
        "null_source_count": 0,
        "anchor_target": node["anchor_target"],
        "method_target": node["method_target"],
        "rival_target": node["rival_target"],
        "null_target": node["null_target"],
        "coverage_status": "Relation-level appraisal complete; composite node warrant withheld",
    })

    seeded = {edge["node_id"] for edge in graph["edges"]}
    summary = graph["summary"]
    summary.update({
        "version": "0.5",
        "generated_date": GENERATED_DATE,
        "node_count": len(graph["nodes"]),
        "source_count": len(graph["sources"]),
        "edge_count": len(graph["edges"]),
        "search_packet_count": len(graph["search_packets"]),
        "orphan_node_count": len(graph["nodes"]) - len(seeded),
        "seeded_node_count": len(seeded),
        "unseeded_node_count": len(graph["nodes"]) - len(seeded),
        "external_anchor_count": 7,
        "external_review_status": "COMPOBS-1 relation-level review integrated; global external review remains incomplete",
        "claim_boundary": "Internal graph edges record lineage. COMPOBS-1 has thirteen separate external relation warrants, four bounded claim warrants, nine claim withholdings, and no node warrant.",
    })
    return graph


def combops_brittleness() -> dict:
    node = json.loads((COMPOBS / "canonical-node.json").read_text(encoding="utf-8"))["node_row"]
    anchors = read_jsonl(COMPOBS / "internal-decision-anchors.jsonl")
    bindings = read_jsonl(COMPOBS / "internal-source-bindings.jsonl")
    inherited = read_jsonl(COMPOBS / "inherited-citation-provenance.jsonl")
    sources = read_jsonl(COMPOBS / "external-source-registry.jsonl")
    roles = read_jsonl(COMPOBS / "appraisal-role-coverage.jsonl")
    warrants = read_jsonl(COMPOBS / "edge-warrants.jsonl")
    node_status = read_jsonl(COMPOBS / "node-warrant-status.jsonl")[0]
    return {
        "node_id": "COMPOBS-1",
        "title": node["title"],
        "family": node["family"],
        "claim_type": node["claim_type"],
        "evidence_stage": node["evidence_stage"],
        "priority_tier": node["priority_tier"],
        "review_stream": node["review_stream"],
        "internal_candidate_passages": len(anchors),
        "internal_candidate_sources": len(bindings),
        "exact_phrase_passages": 0,
        "strong_semantic_passages": len(anchors),
        "best_internal_strength": "Selected exact decision anchors",
        "resolved_internal_reference_ids": "; ".join(row["citation_id"] for row in inherited),
        "resolved_internal_reference_count": len(inherited),
        "direct_external_candidates": len(sources),
        "paper_level_inherited_candidates": len(inherited),
        "external_discovery_candidates": len(sources) - len(inherited),
        "total_external_candidates": len(sources),
        "candidate_role_count": len(roles),
        "measurement_method_candidates": sum(row["warrant_class"] == "BOUNDED_METHOD_WARRANT" for row in warrants),
        "rival_limitation_candidates": sum(row["positive_support_counting"] is False for row in warrants),
        **{component: 0 for component in COMPONENTS},
        "brittleness_score": 0,
        "brittleness_band": "Low",
        "appraisal_gate": "COMPLETED BOUNDED RELATION-LEVEL APPRAISAL — composite node warrant remains withheld",
        "warrant_status": "NO_NODE_WARRANT",
        "recommended_next_action": node_status["remaining_gap"],
        "interpretation_boundary": "A zero Low score means the generic evidence-chain coverage buckets are populated. It is not truth, scientific validity, operational readiness, safety, or authority.",
        "brittleness_overlay_id": "COMPOBS-V05-BRITTLE-BASELINE-0001",
        "accepted_internal_anchor_count": len(anchors),
        "appraised_source_count": len(sources),
        "edge_warrant_count": len(warrants),
        "positive_edge_warrant_count": sum(row["positive_support_counting"] is True for row in warrants),
        "bounded_method_warrant_count": sum(row["warrant_class"] == "BOUNDED_METHOD_WARRANT" for row in warrants),
        "boundary_relation_warrant_count": sum(row["positive_support_counting"] is False for row in warrants),
        "fault_status": "NO_DIRECT_FAULT_BINDING_IDENTIFIED",
    }


def combops_external_coverage() -> dict:
    claims = read_jsonl(COMPOBS / "claim-warrant-status.jsonl")
    return {
        "node_id": "COMPOBS-1",
        "title": "Computational Observability Is Relational and Budget-Indexed",
        "priority_tier": "T1 - kill-gate support",
        "review_stream": "K1 - recoverability",
        "direct_passage_citations": 20,
        "paper_level_inherited_candidates": 20,
        "external_discovery_candidates": 5,
        "total_external_reading_candidates": 25,
        "candidate_role_count": 8,
        "appraised_sources": 25,
        "warranted_edges": 13,
        "positive_edge_warrants": 7,
        "bounded_method_warrants": 2,
        "boundary_relation_warrants": 6,
        "full_claim_warrants": sum(row["claim_warrant_granted"] is True for row in claims),
        "node_warrant_granted": False,
        "brittleness_state": "Low 0: generic evidence-chain buckets populated; composite node warrant withheld",
        "array_status": "Critically appraised at relation level; four bounded claims warranted, nine withheld, node unwarranted",
        "brittleness_overlay_id": "COMPOBS-V05-BRITTLE-BASELINE-0001",
        "fault_status": "NO_DIRECT_FAULT_BINDING_IDENTIFIED",
    }


def priority_order(row: dict) -> int:
    tier = str(row.get("priority_tier", ""))
    if tier.startswith("T0 - canonical"):
        return 0
    if tier.startswith("T0 - repair"):
        return 1
    if tier.startswith("T1"):
        return 2
    return 3


def build_rerank(brittleness: list[dict]) -> tuple[list[dict], list[dict]]:
    ordered = sorted(brittleness, key=lambda row: (-int(row["brittleness_score"]), priority_order(row), str(row["node_id"])))
    critical_rank = 0
    eligible_rank = 0
    rows = []
    for row in ordered:
        is_critical = row["brittleness_band"] == "Critical"
        if is_critical:
            critical_rank += 1
        prior = PRIOR_REVIEW_PACKAGES.get(row["node_id"])
        tier = str(row.get("priority_tier", ""))
        if not is_critical:
            disposition = "OUTSIDE_CRITICAL_BAND"
        elif prior:
            disposition = "PRIOR_APPRAISAL_AND_FORMAL_REPAIR_COMPLETE_SCORE_NOT_RECALCULATED"
        elif tier.startswith("T0 - repair"):
            disposition = "ROUTE_TO_GRAPH_REPAIR_REGISTRY_BEFORE_LITERATURE_REVIEW"
        else:
            disposition = "ELIGIBLE_FOR_NEXT_CRITICAL_BAND_REVIEW"
            eligible_rank += 1
        rows.append({
            "node_id": row["node_id"],
            "title": row["title"],
            "brittleness_score": row["brittleness_score"],
            "brittleness_band": row["brittleness_band"],
            "critical_rank": critical_rank if is_critical else None,
            "eligible_rank": eligible_rank if disposition == "ELIGIBLE_FOR_NEXT_CRITICAL_BAND_REVIEW" else None,
            "priority_tier": row.get("priority_tier"),
            "review_stream": row.get("review_stream"),
            "review_state": "COMPLETED_CONSTRAINED_CANONICAL_INTEGRATION" if row["node_id"] == "COMPOBS-1" else ("COMPLETED_BOUNDED_REVIEW" if prior else "NOT_REVIEWED_IN_DEDICATED_CRITICAL_PACKAGE"),
            "prior_review_package": prior,
            "routing_disposition": disposition,
            "combops_integration_status": "INTEGRATED_V0_5_NO_NODE_WARRANT" if row["node_id"] == "COMPOBS-1" else "NOT_APPLICABLE",
            "score_interpretation": "Evidence-chain incompleteness only; not truth, scientific validity, or node authority.",
        })

    routes = [
        {
            "route_id": "EA-V05-ROUTE-001",
            "route_class": "COMPOBS_CANONICAL_INTEGRATION_READBACK",
            "status": "COMPLETED_IN_V0_5",
            "target": "COMPOBS-1",
            "reason": "The accepted constrained node, internal lineage, external appraisals, exact relation warrants, claim decisions, node withholding, and initial completeness baseline are now materialized in the full seed.",
            "provisional_node_cluster": ["COMPOBS-1"],
            "score_effect": "INITIAL_BASELINE_0_LOW_NO_PRIOR_DELTA",
            "next_action": "Retain the composite node withholding until the declared controlled benchmark, full cost accounting, verification, and rival or null requirements are satisfied.",
        },
        {
            "route_id": "EA-V05-ROUTE-002",
            "route_class": "NEXT_CRITICAL_BAND_SELECTION",
            "status": "PENDING_SEPARATE_SELECTION",
            "target": "Eligible Critical band",
            "reason": "The v0.5 seed is rebuilt and can now support a fresh bounded selection from the 66 eligible Critical nodes.",
            "provisional_node_cluster": [],
            "score_effect": "NONE_SELECTION_NOT_EXECUTED",
            "next_action": "Choose one coherent bounded Critical-band slice using current rank, review history, graph-repair routing, and source availability.",
        },
        {
            "route_id": "EA-V05-ROUTE-003",
            "route_class": "STALE_CRITICAL_SCORE_READBACK",
            "status": "DO_NOT_RESELECT_AS_UNREVIEWED",
            "target": "FOG-2; FOG-3; PRJ-1; PSH-1; OBS-2; QFG-2",
            "reason": "Each node already has a bounded evidence appraisal and formal-repair package. Its unchanged raw score is a seed-integration backlog, not evidence that review has not begun.",
            "provisional_node_cluster": sorted(PRIOR_REVIEW_PACKAGES),
            "score_effect": "NONE_IN_V0.5",
            "next_action": "Integrate approved node-specific overlays in later versions; do not infer scientific validation from completed formal repair.",
        },
    ]
    return rows, routes


def build_import(brittleness: list[dict], rerank: list[dict], routing: list[dict], node: dict) -> list[dict]:
    records = []
    for original in read_jsonl(BASE / "epistemic-array-import-v0.4.jsonl"):
        if original["record_type"] in {"protocol", "critical_band_rerank", "critical_band_route"}:
            continue
        records.append(original)
    records.append({"record_type": "claim_node", "record_id": "COMPOBS-1", "payload": node})
    records.append({"record_type": "node_brittleness", "record_id": "COMPOBS-1", "payload": brittleness[-1]})
    for record in read_jsonl(COMPOBS / "epistemic-array-overlay-import-v0.5.jsonl"):
        if record["record_type"] != "protocol":
            records.append(record)
    for row in rerank:
        records.append({"record_type": "critical_band_rerank", "record_id": row["node_id"], "payload": row})
    for row in routing:
        records.append({"record_type": "critical_band_route", "record_id": row["route_id"], "payload": row})
    records.append({
        "record_type": "protocol",
        "record_id": "EA-SEED-V0.5-PROTOCOL",
        "payload": {
            "version": "0.5",
            "generated_date": GENERATED_DATE,
            "parent_seed": "v0.4",
            "claim_boundary": "COMPOBS-1 is admitted as a constrained research node with thirteen relation warrants and four bounded claim warrants; nine claims and the composite node remain unwarranted.",
            "fault_status": "UNCHANGED_NO_COMPOBS_FAULT_BINDING",
            "next_gate": NEXT_GATE,
        },
    })
    return records


def write_methodology(brittleness: list[dict], rerank: list[dict]) -> None:
    bands = Counter(row["brittleness_band"] for row in brittleness)
    eligible = sum(row["routing_disposition"] == "ELIGIBLE_FOR_NEXT_CRITICAL_BAND_REVIEW" for row in rerank)
    text = f"""# Epistemic Array Evidence Seed v0.5 — Methodology and Delta Report

Generated {GENERATED_DATE}.

## Outcome

Version 0.5 is a provenance-bound rebuild of the frozen v0.4 seed. It materializes the eight accepted COMPOBS-1 graph-integration recommendations without modifying v0.4.

## Integrated COMPOBS-1 record

- 1 constrained canonical node
- 8 hash-bound internal source bindings and 16 selected decision anchors
- 25 appraised external sources, 20 verified inherited citation identities, and 8 review roles
- 13 typed external relations and exact relation warrants: 7 positive bounded and 6 non-positive boundary warrants
- 4 bounded standalone claim warrants and 9 standalone claim withholdings
- 1 composite node warrant withheld
- initial evidence-chain completeness baseline: 0 Low, with no prior-score delta
- no fault mapping, fault status change, fault closure, monograph edit, scientific result, action authority, or publication authority

The zero score means the existing generic evidence-chain coverage buckets are populated. It does not mean the composite node is true, scientifically valid, operationally ready, safe, or authoritative.

## Seed geometry

The derivative graph contains 175 nodes, 33 internal lineage sources, and 504 internal lineage edges. COMPOBS-1 receives eight internal lineage edges. Its thirteen external relations remain explicitly typed and warranted in their own evidence tables rather than being collapsed into internal graph provenance.

The rebuilt brittleness bands are: Critical {bands['Critical']}; High {bands['High']}; Medium {bands['Medium']}; Low {bands['Low']}. The Critical band still contains 75 nodes, and {eligible} are eligible for a new dedicated review.

## Next gate

`{NEXT_GATE}`. Selection is a separate decision; v0.5 does not silently choose a node, create a ticket, modify a fault, edit the monograph, commit, or push.
"""
    (OUT / "evidence-seed-methodology-v0.5.md").write_text(text, encoding="utf-8")


def write_readme() -> None:
    PACKAGE.mkdir(parents=True, exist_ok=True)
    (PACKAGE / "README.md").write_text(
        """# Epistemic Array Evidence Seed v0.5

This package rebuilds the frozen v0.4 seed with the accepted COMPOBS-1 constrained canonical integration. It does not rewrite v0.4.

## Start here

1. Open `artifacts/epistemic-array-evidence-seed-v0.5.xlsx`.
2. Read the COMPOBS overview, internal lineage, source, relation, claim, and boundary sheets together.
3. Keep the four bounded claim warrants separate from the nine withheld claims and the withheld composite node warrant.
4. Use `Critical Rerank` and `Routing State` only for the next bounded selection.

The package is a research and review substrate. It creates no scientific result, fault closure, operational authority, publication authority, commit, or push.
""",
        encoding="utf-8",
    )


def prepare() -> None:
    require_hashes()
    if PACKAGE.exists():
        shutil.rmtree(PACKAGE)
    OUT.mkdir(parents=True, exist_ok=True)
    base_manifest = json.loads((BASE / "manifest-v0.4.json").read_text(encoding="utf-8"))
    for item in base_manifest["files"]:
        name = item["file"]
        if name in BASE_EXCLUDES:
            continue
        source = BASE / name
        if sha256(source) != item["sha256"]:
            raise RuntimeError(f"frozen v0.4 artifact hash mismatch: {name}")
        shutil.copyfile(source, OUT / name)
    for source_name, destination_name in COMPOBS_COPIES.items():
        shutil.copyfile(COMPOBS / source_name, OUT / destination_name)

    graph = build_graph()
    (OUT / "claim-graph-spine-data.json").write_text(json.dumps(graph, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    combops_brittle = combops_brittleness()
    brittleness = read_jsonl(BASE / "node-brittleness.jsonl") + [combops_brittle]
    coverage = read_jsonl(BASE / "node-external-coverage.jsonl") + [combops_external_coverage()]
    claim_status = read_jsonl(BASE / "claim-warrant-status.jsonl") + read_jsonl(COMPOBS / "claim-warrant-status.jsonl")
    node_status = read_jsonl(BASE / "node-warrant-status.jsonl") + read_jsonl(COMPOBS / "node-warrant-status.jsonl")
    rerank, routing = build_rerank(brittleness)
    write_jsonl(OUT / "node-brittleness.jsonl", brittleness)
    write_jsonl(OUT / "node-external-coverage.jsonl", coverage)
    write_jsonl(OUT / "claim-warrant-status.jsonl", claim_status)
    write_jsonl(OUT / "node-warrant-status.jsonl", node_status)
    write_jsonl(OUT / "critical-band-rerank-v0.5.jsonl", rerank)
    write_jsonl(OUT / "critical-band-routing-v0.5.jsonl", routing)
    write_jsonl(OUT / "epistemic-array-import-v0.5.jsonl", build_import(brittleness, rerank, routing, graph["nodes"][-1]))
    write_methodology(brittleness, rerank)
    write_readme()

    bands = Counter(row["brittleness_band"] for row in brittleness)
    state = {
        "artifact": "epistemic-array-evidence-seed-state-v0.5",
        "generated_date": GENERATED_DATE,
        "status": STATUS,
        "base_seed_version": "v0.4",
        "nodes": len(brittleness),
        "graph_sources": len(graph["sources"]),
        "graph_internal_edges": len(graph["edges"]),
        "combops": {
            "canonical_nodes": 1,
            "internal_sources": 8,
            "internal_anchors": 16,
            "external_sources_appraised": 25,
            "typed_edges": 13,
            "edge_warrants": 13,
            "positive_edge_warrants": 7,
            "non_positive_boundary_warrants": 6,
            "bounded_claim_warrants": 4,
            "withheld_claim_warrants": 9,
            "node_warrants": 0,
            "initial_brittleness_score": 0,
            "initial_brittleness_band": "Low",
        },
        "brittleness_bands": dict(sorted(bands.items())),
        "critical_nodes": bands["Critical"],
        "critical_nodes_eligible_for_new_review": sum(row["routing_disposition"] == "ELIGIBLE_FOR_NEXT_CRITICAL_BAND_REVIEW" for row in rerank),
        "fault_status": "UNCHANGED_NO_COMPOBS_FAULT_BINDING",
        "authority_boundary": {
            "frozen_v0_4_seed_modified": False,
            "frozen_v0_4_claim_graph_modified": False,
            "v0_5_derivative_graph_created": True,
            "combops_node_warrant_granted": False,
            "fault_status_changed": False,
            "fault_closed": False,
            "monograph_edited": False,
            "scientific_result_created": False,
            "action_authority_granted": False,
            "publication_authorized": False,
            "commit_created": False,
            "pushed": False,
        },
        "next_gate": NEXT_GATE,
        "parent_bindings": parent_bindings(),
    }
    (OUT / "seed-state-v0.5.json").write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"prepared": str(OUT), "graph": graph["summary"], "brittleness_bands": state["brittleness_bands"]}, indent=2))


def write_deterministic_zip(source: Path, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in sorted(source.rglob("*")):
            if not path.is_file():
                continue
            arcname = Path(source.name) / path.relative_to(source)
            info = zipfile.ZipInfo(str(arcname), date_time=(2026, 8, 27, 12, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)


def finalize() -> None:
    require_hashes()
    workbook = OUT / "epistemic-array-evidence-seed-v0.5.xlsx"
    inspect_file = OUT / "epistemic-array-evidence-seed-v0.5.xlsx.inspect.ndjson"
    if not workbook.is_file() or not inspect_file.is_file():
        raise RuntimeError("v0.5 workbook or inspect record missing")
    files = []
    for path in sorted(OUT.iterdir()):
        if path.is_file() and path.name not in {"manifest-v0.5.json", "seed.lock.json"}:
            files.append({"file": path.name, "bytes": path.stat().st_size, "sha256": sha256(path)})
    state = json.loads((OUT / "seed-state-v0.5.json").read_text(encoding="utf-8"))
    import_counts = Counter(row["record_type"] for row in read_jsonl(OUT / "epistemic-array-import-v0.5.jsonl"))
    manifest = {
        "package": "epistemic-array-evidence-seed-v0.5",
        "generated_date": GENERATED_DATE,
        "status": STATUS,
        "parent_bindings": parent_bindings(),
        "counts": {
            "nodes": state["nodes"],
            "graph_sources": state["graph_sources"],
            "graph_internal_edges": state["graph_internal_edges"],
            "combops": state["combops"],
            "critical_nodes": state["critical_nodes"],
            "critical_nodes_eligible_for_new_review": state["critical_nodes_eligible_for_new_review"],
            "brittleness_bands": state["brittleness_bands"],
            "import_records": sum(import_counts.values()),
            "workbook_sheets": 31,
        },
        "claim_boundary": "COMPOBS-1 has thirteen exact relation warrants and four bounded claim warrants, but nine claims and the composite node remain unwarranted. The zero Low baseline is evidence-chain completeness only.",
        "fault_status": "UNCHANGED_NO_COMPOBS_FAULT_BINDING",
        "next_gate": NEXT_GATE,
        "files": files,
    }
    manifest_path = OUT / "manifest-v0.5.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    lock = {
        "artifact": "epistemic-array-evidence-seed-lock-v0.5",
        "locked_date": GENERATED_DATE,
        "manifest_sha256": sha256(manifest_path),
        "parent_bindings": parent_bindings(),
        "artifact_hashes": {item["file"]: item["sha256"] for item in files},
        "frozen_v0_4_seed_modified": False,
        "frozen_v0_4_claim_graph_modified": False,
        "combops_node_warrant_count": 0,
        "faults_closed": 0,
        "monograph_edited": False,
        "commit_created": False,
        "pushed": False,
        "next_gate": NEXT_GATE,
    }
    (OUT / "seed.lock.json").write_text(json.dumps(lock, indent=2) + "\n", encoding="utf-8")
    write_deterministic_zip(PACKAGE, RELEASE)
    print(json.dumps({"manifest": str(manifest_path), "release": str(RELEASE), "counts": manifest["counts"]}, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=("prepare", "finalize"))
    args = parser.parse_args()
    prepare() if args.stage == "prepare" else finalize()


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Build Epistemic Array evidence seed v0.6 from frozen v0.5 and the accepted MOF overlay."""

from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import shutil
import zipfile


ROOT = Path(__file__).resolve().parents[2]
MONOGRAPH = ROOT / "projects" / "structural-observability-theory" / "research-monograph"
BASE_PACKAGE = MONOGRAPH / "epistemic-array-evidence-seed-v0.5"
BASE = BASE_PACKAGE / "artifacts"
OVERLAY = MONOGRAPH / "critical-band-node-warrant-brittleness-integration-mof-1-mof-2-mof-3-v0.1"
INTERNAL = MONOGRAPH / "critical-band-internal-adjudication-mof-1-mof-2-mof-3-v0.1"
EXTERNAL = MONOGRAPH / "critical-band-external-appraisal-mof-1-mof-2-mof-3-v0.1"
TYPED = MONOGRAPH / "critical-band-typed-source-edge-integration-mof-1-mof-2-mof-3-v0.1"
WARRANT = MONOGRAPH / "critical-band-typed-source-edge-warrant-integration-mof-1-mof-2-mof-3-v0.1"
PACKAGE = MONOGRAPH / "epistemic-array-evidence-seed-v0.6"
OUT = PACKAGE / "artifacts"
RELEASE = MONOGRAPH / "releases" / "epistemic-array-evidence-seed-v0.6.zip"
GENERATED_DATE = "2026-08-28"
STATUS = "REBUILT_FROM_FROZEN_V0_5_AND_ACCEPTED_MOF123_CLAIM_NODE_BRITTLENESS_OVERLAY"
NEXT_GATE = "SELECT_NEXT_CRITICAL_BAND_SLICE_AFTER_V0_6"
MOF_NODE_IDS = {"MOF-1", "MOF-2", "MOF-3"}

PARENT_HASHES = {
    BASE / "manifest-v0.5.json": "d064b2b8337d4416d7d3d28f423853b5f138c48c0192060a3bd9b12e75e9c84c",
    BASE / "seed.lock.json": "fe7a8affb53e8509cf5e381960c06cca87e5f7e054dcea0b766ecc67b57fcfad",
    BASE / "claim-graph-spine-data.json": "cb004f64bb50b737154d5240dd8baee24dbe01feecc4c71be83870d413511dfc",
    BASE / "node-brittleness.jsonl": "36ff848ede25389d5be5d548e6886c8a983c5feec4b8343d9de093a1e2f4d7fb",
    BASE / "claim-warrant-status.jsonl": "588435501be05d432f6624ef48061652cb84d1c20772202f9d37f6bea17b1d45",
    BASE / "node-warrant-status.jsonl": "06471bc14d016ccd94bfab4c6ffe9cad2dac2ff1a24f8cb694037caad61071a1",
    OVERLAY / "manifest.json": "6c876f3969ca522762153719cd6ac6791ccbd5ea9957e0a51446cd10a652bee2",
    OVERLAY / "integration.lock.json": "fb88cf09064171d1baf50c229ee875b275364590f8efe42cb7c0207d0abc5398",
    INTERNAL / "manifest.json": "dc160c8c344bb666376dc819908aff9a0a74e16ddefaed1eca3841c82cea23cc",
    INTERNAL / "adjudication.lock.json": "decae2dfcb7eff6a59b87ebce2fcbb3d303efdec6b4c09e883f6e055fa750ee2",
    EXTERNAL / "manifest.json": "1a23de24f0a483ed4b1d9c2babde8d5ff97e749ea6c6e847adf4c8ba2330fd6d",
    EXTERNAL / "appraisal.lock.json": "2c57cda093483cc2ffdee4380fa1b89353336135228d9456b8138b8e96b13629",
    TYPED / "manifest.json": "5afcec8db781f9d98532f9a7976d5fb5e3b9a1400399d3db96006efb15baffde",
    TYPED / "integration.lock.json": "a49426a44897b8711ad63b3b67e490aac78b248240d1a599384f9ddadcad18d8",
    WARRANT / "manifest.json": "dba202da1bf7105916a742f19b525dba86257b8a8f52f4c5a3d2c800be6c73cb",
    WARRANT / "integration.lock.json": "031883b3d38eb6cb910b8c278e7ddd656031fcc9c27cee57fa5dd6cbf7214f4a",
}

BASE_EXCLUDES = {
    "manifest-v0.5.json",
    "seed.lock.json",
    "seed-state-v0.5.json",
    "epistemic-array-evidence-seed-v0.5.xlsx",
    "epistemic-array-evidence-seed-v0.5.xlsx.inspect.ndjson",
    "epistemic-array-import-v0.5.jsonl",
    "evidence-seed-methodology-v0.5.md",
    "node-brittleness.jsonl",
    "claim-warrant-status.jsonl",
    "node-warrant-status.jsonl",
    "critical-band-rerank-v0.5.jsonl",
    "critical-band-routing-v0.5.jsonl",
}

OVERLAY_COPIES = {
    "array-overlay-state.json": "mof123-array-overlay-state.json",
    "claim-warrant-status.jsonl": "mof123-claim-warrant-status.jsonl",
    "claim-warrant.schema.json": "mof123-claim-warrant.schema.json",
    "fault-routing-readback.jsonl": "mof123-fault-routing-readback.jsonl",
    "integration-contract.json": "mof123-integration-contract.json",
    "integration.lock.json": "mof123-integration.lock.json",
    "manifest.json": "mof123-integration-manifest.json",
    "node-brittleness-overlay.jsonl": "mof123-node-brittleness-overlay.jsonl",
    "node-brittleness-overlay.schema.json": "mof123-node-brittleness-overlay.schema.json",
    "node-warrant-status.jsonl": "mof123-node-warrant-status.jsonl",
    "non-positive-boundary-status.jsonl": "mof123-non-positive-boundary-status.jsonl",
    "resolution-events.jsonl": "mof123-resolution-events.jsonl",
}

SUPPORT_COPIES = {
    INTERNAL / "selected-internal-anchors.jsonl": "mof123-selected-internal-anchors.jsonl",
    EXTERNAL / "discovered-source-registry.jsonl": "mof123-discovered-source-registry.jsonl",
    EXTERNAL / "full-text-source-appraisals.jsonl": "mof123-full-text-source-appraisals.jsonl",
    EXTERNAL / "role-coverage.jsonl": "mof123-role-coverage.jsonl",
    EXTERNAL / "source-excerpts.jsonl": "mof123-source-excerpts.jsonl",
    EXTERNAL / "reading-list.jsonl": "mof123-reading-list.jsonl",
    EXTERNAL / "unresolved-access-and-identity.jsonl": "mof123-unresolved-access-and-identity.jsonl",
    TYPED / "typed-source-edges.jsonl": "mof123-typed-source-edges.jsonl",
    TYPED / "claim-edge-summary.jsonl": "mof123-claim-edge-summary.jsonl",
    WARRANT / "edge-warrants.jsonl": "mof123-edge-warrants.jsonl",
    WARRANT / "claim-edge-warrant-summary.jsonl": "mof123-claim-edge-warrant-summary.jsonl",
    WARRANT / "deferred-no-edge-readback.jsonl": "mof123-deferred-no-edge-readback.jsonl",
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


def band(score: int) -> str:
    if score >= 75:
        return "Critical"
    if score >= 50:
        return "High"
    if score >= 25:
        return "Medium"
    return "Low"


def rebuild_brittleness() -> list[dict]:
    rows = read_jsonl(BASE / "node-brittleness.jsonl")
    overlays = {row["node_id"]: row for row in read_jsonl(OVERLAY / "node-brittleness-overlay.jsonl")}
    node_status = {row["node_id"]: row for row in read_jsonl(OVERLAY / "node-warrant-status.jsonl")}
    claims = read_jsonl(OVERLAY / "claim-warrant-status.jsonl")
    claims_by_node = {node_id: [row for row in claims if row["node_id"] == node_id] for node_id in MOF_NODE_IDS}

    rebuilt = []
    for original in rows:
        node_id = original["node_id"]
        if node_id not in overlays:
            rebuilt.append(original)
            continue
        overlay = overlays[node_id]
        status = node_status[node_id]
        node_claims = claims_by_node[node_id]
        row = dict(original)
        for component in COMPONENTS:
            row[component] = overlay["recalculated_components"][component]
        score = sum(int(row[component]) for component in COMPONENTS)
        if score != overlay["recalculated_score"] or band(score) != overlay["recalculated_band"]:
            raise RuntimeError(f"overlay arithmetic mismatch: {node_id}")
        inputs = overlay["evidence_inputs"]
        row.update({
            "exact_phrase_passages": inputs["exact_primary_internal_anchor_count"],
            "best_internal_strength": "Exact primary internal anchor accepted; passage citation remains unresolved",
            "direct_external_candidates": inputs["positive_edge_warrant_count"],
            "candidate_role_count": inputs["distinct_warrant_class_count"],
            "measurement_method_candidates": sum(
                any(value in {"BOUNDED_METHOD_WARRANT", "BOUNDED_EMPIRICAL_WARRANT"} for value in claim["warrant_classes"])
                for claim in node_claims if claim["claim_warrant_granted"] is True
            ),
            "rival_limitation_candidates": inputs["boundary_relation_warrant_count"],
            "appraised_source_count": inputs["warranted_edge_count"] + inputs["preserved_no_edge_candidate_count"],
            "edge_warrant_count": inputs["warranted_edge_count"],
            "positive_edge_warrant_count": inputs["positive_edge_warrant_count"],
            "boundary_relation_warrant_count": inputs["boundary_relation_warrant_count"],
            "standalone_claim_warrant_count": status["standalone_claim_warrant_count"],
            "standalone_claim_warrant_withheld_count": status["standalone_claim_warrant_withheld_count"],
            "node_warrant_granted": False,
            "base_brittleness_score": overlay["base_score"],
            "base_brittleness_band": overlay["base_band"],
            "brittleness_score_change": overlay["score_change"],
            "brittleness_overlay_id": overlay["overlay_id"],
            "brittleness_score": score,
            "brittleness_band": band(score),
            "appraisal_gate": "COMPLETED BOUNDED CLAIM-LEVEL APPRAISAL — whole-node warrant remains withheld",
            "warrant_status": "BOUNDED_CLAIM_WARRANTS_PRESENT_NODE_WARRANT_WITHHELD",
            "recommended_next_action": status["remaining_gap"],
            "interpretation_boundary": overlay["interpretation_boundary"],
        })
        rebuilt.append(row)
    return rebuilt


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
        node_id = row["node_id"]
        is_critical = row["brittleness_band"] == "Critical"
        if is_critical:
            critical_rank += 1
        prior = PRIOR_REVIEW_PACKAGES.get(node_id)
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
        if node_id in MOF_NODE_IDS:
            review_state = "COMPLETED_BOUNDED_CLAIM_LEVEL_REVIEW_NODE_WITHHELD"
            review_package = OVERLAY.name
            integration_status = "INTEGRATED_V0_6_CLAIMS_AND_SCORE_NODE_WITHHELD"
        elif node_id == "COMPOBS-1":
            review_state = "COMPLETED_CONSTRAINED_CANONICAL_INTEGRATION"
            review_package = None
            integration_status = "INTEGRATED_V0_5_NO_NODE_WARRANT"
        elif prior:
            review_state = "COMPLETED_BOUNDED_REVIEW"
            review_package = prior
            integration_status = "NOT_APPLICABLE"
        else:
            review_state = "NOT_REVIEWED_IN_DEDICATED_CRITICAL_PACKAGE"
            review_package = None
            integration_status = "NOT_APPLICABLE"
        rows.append({
            "node_id": node_id,
            "title": row["title"],
            "brittleness_score": row["brittleness_score"],
            "brittleness_band": row["brittleness_band"],
            "critical_rank": critical_rank if is_critical else None,
            "eligible_rank": eligible_rank if disposition == "ELIGIBLE_FOR_NEXT_CRITICAL_BAND_REVIEW" else None,
            "priority_tier": row.get("priority_tier"),
            "review_stream": row.get("review_stream"),
            "review_state": review_state,
            "prior_review_package": review_package,
            "routing_disposition": disposition,
            "integration_status": integration_status,
            "score_interpretation": "Evidence-chain incompleteness only; not truth, scientific validity, or node authority.",
        })

    eligible = sum(row["routing_disposition"] == "ELIGIBLE_FOR_NEXT_CRITICAL_BAND_REVIEW" for row in rows)
    routes = [
        {
            "route_id": "EA-V06-ROUTE-001",
            "route_class": "MOF123_ACCEPTED_OVERLAY_READBACK",
            "status": "COMPLETED_IN_V0_6",
            "target": "MOF-1; MOF-2; MOF-3",
            "reason": "Nine bounded claim warrants, two non-positive boundaries, three node withholdings, and three accepted evidence-chain score recalculations are materialized in the derivative seed.",
            "provisional_node_cluster": ["MOF-1", "MOF-2", "MOF-3"],
            "score_effect": "MOF-1 90 Critical to 50 High; MOF-2 75 Critical to 25 Medium; MOF-3 97 Critical to 25 Medium",
            "next_action": "Retain all three node withholdings and the source-specific limits attached to every bounded claim warrant.",
        },
        {
            "route_id": "EA-V06-ROUTE-002",
            "route_class": "NEXT_CRITICAL_BAND_SELECTION",
            "status": "PENDING_SEPARATE_SELECTION",
            "target": "Eligible Critical band",
            "reason": f"The v0.6 seed is rebuilt and can support a fresh bounded selection from {eligible} eligible Critical nodes.",
            "provisional_node_cluster": [],
            "score_effect": "NONE_SELECTION_NOT_EXECUTED",
            "next_action": "Choose one coherent bounded Critical-band slice using current rank, review history, graph-repair routing, and source availability.",
        },
        {
            "route_id": "EA-V06-ROUTE-003",
            "route_class": "STALE_CRITICAL_SCORE_READBACK",
            "status": "DO_NOT_RESELECT_AS_UNREVIEWED",
            "target": "FOG-2; FOG-3; PRJ-1; PSH-1; OBS-2; QFG-2",
            "reason": "Each node already has a bounded evidence appraisal and formal-repair package. Its unchanged raw score is a seed-integration backlog, not evidence that review has not begun.",
            "provisional_node_cluster": sorted(PRIOR_REVIEW_PACKAGES),
            "score_effect": "NONE_IN_V0.6",
            "next_action": "Integrate any separately approved node-specific overlays in later versions; do not infer scientific validation from completed formal repair.",
        },
    ]
    return rows, routes


def build_import(brittleness: list[dict], rerank: list[dict], routing: list[dict]) -> list[dict]:
    records = []
    for original in read_jsonl(BASE / "epistemic-array-import-v0.5.jsonl"):
        if original["record_type"] in {"protocol", "critical_band_rerank", "critical_band_route"}:
            continue
        if original["record_type"] == "node_brittleness" and original["record_id"] in MOF_NODE_IDS:
            continue
        records.append(original)
    brittle_by_node = {row["node_id"]: row for row in brittleness}
    for node_id in sorted(MOF_NODE_IDS):
        records.append({"record_type": "node_brittleness", "record_id": node_id, "payload": brittle_by_node[node_id]})
    import_sets = (
        ("mof123_internal_anchor", OUT / "mof123-selected-internal-anchors.jsonl", "anchor_id"),
        ("mof123_external_source", OUT / "mof123-discovered-source-registry.jsonl", "source_id"),
        ("mof123_source_appraisal", OUT / "mof123-full-text-source-appraisals.jsonl", "appraisal_id"),
        ("mof123_reading_item", OUT / "mof123-reading-list.jsonl", "source_id"),
        ("mof123_typed_external_edge", OUT / "mof123-typed-source-edges.jsonl", "edge_id"),
        ("mof123_external_edge_warrant", OUT / "mof123-edge-warrants.jsonl", "warrant_id"),
        ("mof123_claim_warrant_status", OUT / "mof123-claim-warrant-status.jsonl", "claim_id"),
        ("mof123_node_warrant_status", OUT / "mof123-node-warrant-status.jsonl", "node_id"),
        ("mof123_brittleness_overlay", OUT / "mof123-node-brittleness-overlay.jsonl", "overlay_id"),
        ("mof123_non_positive_boundary", OUT / "mof123-non-positive-boundary-status.jsonl", "boundary_status_id"),
        ("mof123_deferred_no_edge", OUT / "mof123-deferred-no-edge-readback.jsonl", "deferred_id"),
        ("mof123_fault_readback", OUT / "mof123-fault-routing-readback.jsonl", "route_id"),
        ("mof123_resolution_event", OUT / "mof123-resolution-events.jsonl", "event_id"),
    )
    for record_type, path, id_key in import_sets:
        for index, row in enumerate(read_jsonl(path), start=1):
            records.append({"record_type": record_type, "record_id": row.get(id_key, f"{record_type}-{index:04d}"), "payload": row})
    for row in rerank:
        records.append({"record_type": "critical_band_rerank", "record_id": row["node_id"], "payload": row})
    for row in routing:
        records.append({"record_type": "critical_band_route", "record_id": row["route_id"], "payload": row})
    records.append({
        "record_type": "protocol",
        "record_id": "EA-SEED-V0.6-PROTOCOL",
        "payload": {
            "version": "0.6",
            "generated_date": GENERATED_DATE,
            "parent_seed": "v0.5",
            "claim_boundary": "Nine MOF claims are warranted only within their exact source-bound scopes; two non-positive boundaries and all three whole-node withholdings remain in force.",
            "fault_status": "UNCHANGED_NO_DIRECT_MOF123_FAULT_BINDING",
            "next_gate": NEXT_GATE,
        },
    })
    return records


def write_methodology(brittleness: list[dict], rerank: list[dict]) -> None:
    bands = Counter(row["brittleness_band"] for row in brittleness)
    eligible = sum(row["routing_disposition"] == "ELIGIBLE_FOR_NEXT_CRITICAL_BAND_REVIEW" for row in rerank)
    text = f"""# Epistemic Array Evidence Seed v0.6 — Methodology and Delta Report

## Derivation

This derivative seed is rebuilt from the frozen v0.5 package and the accepted MOF-1 / MOF-2 / MOF-3 claim, node-status, and brittleness overlay. The v0.5 graph is byte-identical in v0.6; only the evidence registers, derivative score/routing views, and versioned review surfaces change.

## Accepted MOF delta

- 9 exact source-bounded standalone claim warrants are integrated.
- 2 non-positive boundaries remain zero-positive-support and unwarranted as standalone claims.
- 3 whole-node warrants remain withheld.
- MOF-1 moves from 90 Critical to 50 High.
- MOF-2 moves from 75 Critical to 25 Medium.
- MOF-3 moves from 97 Critical to 25 Medium.
- 3 no-edge sources remain reading-list-only and warrant-ineligible.

The rebuilt bands are Critical {bands['Critical']}; High {bands['High']}; Medium {bands['Medium']}; Low {bands['Low']}. There are {eligible} nodes eligible for a new bounded Critical-band review.

## Interpretation ceiling

Lower brittleness means fewer generic missing links in the evidence chain. It does not establish truth, construct validity, whole-node warrant, scientific validation, operational readiness, action authority, fault closure, or publication authority. Claim-level warrants do not compose automatically into a whole-node warrant.

## Next gate

`{NEXT_GATE}`. Selection is a separate decision; v0.6 does not silently select a node, change a fault, edit the monograph, commit, or push.
"""
    (OUT / "evidence-seed-methodology-v0.6.md").write_text(text, encoding="utf-8")


def write_readme() -> None:
    PACKAGE.mkdir(parents=True, exist_ok=True)
    (PACKAGE / "README.md").write_text(
        """# Epistemic Array Evidence Seed v0.6

This package rebuilds the frozen v0.5 array from the accepted MOF-1 / MOF-2 / MOF-3 claim, node-status, and brittleness overlay.

1. Open `artifacts/epistemic-array-evidence-seed-v0.6.xlsx` for the review surface.
2. Read the MOF Overview, Internal, Sources, Reading, Relations, Claims, Node Status, Brittleness, and Boundaries sheets together.
3. Keep the nine bounded claim warrants separate from the two non-positive boundaries and the three withheld whole-node warrants.
4. Treat the 50 / 25 / 25 scores as evidence-chain completeness only.

The v0.5 package and graph remain unchanged. No fault was changed or closed, no monograph text was edited, and no commit or push is authorized by this package.
""",
        encoding="utf-8",
    )


def prepare() -> None:
    require_hashes()
    if PACKAGE.exists():
        shutil.rmtree(PACKAGE)
    OUT.mkdir(parents=True, exist_ok=True)
    write_readme()

    base_manifest = json.loads((BASE / "manifest-v0.5.json").read_text(encoding="utf-8"))
    for item in base_manifest["files"]:
        name = item["file"]
        if name not in BASE_EXCLUDES:
            shutil.copy2(BASE / name, OUT / name)
    shutil.copy2(BASE / "claim-graph-spine-data.json", OUT / "claim-graph-spine-data.json")

    for source, destination in OVERLAY_COPIES.items():
        shutil.copy2(OVERLAY / source, OUT / destination)
    for source, destination in SUPPORT_COPIES.items():
        shutil.copy2(source, OUT / destination)

    brittleness = rebuild_brittleness()
    claims = read_jsonl(BASE / "claim-warrant-status.jsonl") + read_jsonl(OVERLAY / "claim-warrant-status.jsonl")
    nodes = read_jsonl(BASE / "node-warrant-status.jsonl") + read_jsonl(OVERLAY / "node-warrant-status.jsonl")
    rerank, routing = build_rerank(brittleness)
    write_jsonl(OUT / "node-brittleness.jsonl", brittleness)
    write_jsonl(OUT / "claim-warrant-status.jsonl", claims)
    write_jsonl(OUT / "node-warrant-status.jsonl", nodes)
    write_jsonl(OUT / "critical-band-rerank-v0.6.jsonl", rerank)
    write_jsonl(OUT / "critical-band-routing-v0.6.jsonl", routing)
    write_jsonl(OUT / "epistemic-array-import-v0.6.jsonl", build_import(brittleness, rerank, routing))
    write_methodology(brittleness, rerank)

    graph = json.loads((OUT / "claim-graph-spine-data.json").read_text(encoding="utf-8"))
    bands = Counter(row["brittleness_band"] for row in brittleness)
    eligible = sum(row["routing_disposition"] == "ELIGIBLE_FOR_NEXT_CRITICAL_BAND_REVIEW" for row in rerank)
    state = {
        "artifact": "epistemic-array-evidence-seed-state-v0.6",
        "generated_date": GENERATED_DATE,
        "status": STATUS,
        "base_seed_version": "v0.5",
        "nodes": len(brittleness),
        "graph_sources": len(graph["sources"]),
        "graph_internal_edges": len(graph["edges"]),
        "mof123": {
            "selected_nodes": 3,
            "selected_internal_anchors": len(read_jsonl(OUT / "mof123-selected-internal-anchors.jsonl")),
            "external_sources": len(read_jsonl(OUT / "mof123-discovered-source-registry.jsonl")),
            "reading_items": len(read_jsonl(OUT / "mof123-reading-list.jsonl")),
            "typed_edges": len(read_jsonl(OUT / "mof123-typed-source-edges.jsonl")),
            "edge_warrants": len(read_jsonl(OUT / "mof123-edge-warrants.jsonl")),
            "positive_edge_warrants": 9,
            "non_positive_boundary_warrants": 2,
            "bounded_claim_warrants": 9,
            "withheld_claim_warrants": 2,
            "node_warrants": 0,
            "node_warrant_withholdings": 3,
            "deferred_no_edge_sources": 3,
            "scores": {"MOF-1": 50, "MOF-2": 25, "MOF-3": 25},
        },
        "brittleness_bands": dict(sorted(bands.items())),
        "critical_nodes": bands["Critical"],
        "critical_nodes_eligible_for_new_review": eligible,
        "fault_status": "UNCHANGED_NO_DIRECT_MOF123_FAULT_BINDING",
        "authority_boundary": {
            "frozen_v0_5_seed_modified": False,
            "frozen_v0_5_claim_graph_modified": False,
            "v0_6_derivative_registers_created": True,
            "nine_bounded_claim_warrants_integrated": True,
            "two_non_positive_boundaries_preserved": True,
            "three_mof_node_warrants_granted": False,
            "three_mof_node_warrants_withheld": True,
            "three_brittleness_scores_recalculated": True,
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
    (OUT / "seed-state-v0.6.json").write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"prepared": str(OUT), "brittleness_bands": state["brittleness_bands"], "eligible": eligible}, indent=2))


def write_deterministic_zip(source: Path, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        destination.unlink()
    with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in sorted(source.rglob("*")):
            if path.is_file():
                info = zipfile.ZipInfo(str(path.relative_to(source.parent)).replace("\\", "/"))
                info.date_time = (2026, 8, 28, 12, 0, 0)
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o100644 << 16
                archive.writestr(info, path.read_bytes())


def finalize() -> None:
    workbook = OUT / "epistemic-array-evidence-seed-v0.6.xlsx"
    inspect_file = OUT / "epistemic-array-evidence-seed-v0.6.xlsx.inspect.ndjson"
    if not workbook.is_file() or not inspect_file.is_file():
        raise RuntimeError("v0.6 workbook or inspect record missing")

    files = []
    for path in sorted(OUT.iterdir()):
        if path.is_file() and path.name not in {"manifest-v0.6.json", "seed.lock.json"}:
            files.append({"file": path.name, "sha256": sha256(path), "bytes": path.stat().st_size})
    state = json.loads((OUT / "seed-state-v0.6.json").read_text(encoding="utf-8"))
    import_counts = Counter(row["record_type"] for row in read_jsonl(OUT / "epistemic-array-import-v0.6.jsonl"))
    manifest = {
        "package": "epistemic-array-evidence-seed-v0.6",
        "generated_date": GENERATED_DATE,
        "status": STATUS,
        "next_gate": NEXT_GATE,
        "parent_bindings": parent_bindings(),
        "files": files,
        "counts": {
            "nodes": state["nodes"],
            "graph_sources": state["graph_sources"],
            "graph_internal_edges": state["graph_internal_edges"],
            "mof123": state["mof123"],
            "critical_nodes": state["critical_nodes"],
            "critical_nodes_eligible_for_new_review": state["critical_nodes_eligible_for_new_review"],
            "brittleness_bands": state["brittleness_bands"],
            "import_records": sum(import_counts.values()),
            "workbook_sheets": 40,
        },
        "claim_boundary": "Nine exact MOF claims carry bounded source-specific warrants; two non-positive boundaries and all three whole-node withholdings remain in force. Score reduction is evidence-chain completeness only.",
        "authority": state["authority_boundary"],
    }
    manifest_path = OUT / "manifest-v0.6.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    artifact_hashes = {item["file"]: item["sha256"] for item in files}
    lock = {
        "artifact": "epistemic-array-evidence-seed-lock-v0.6",
        "generated_date": GENERATED_DATE,
        "manifest_sha256": sha256(manifest_path),
        "artifact_hashes": artifact_hashes,
        "parent_bindings": parent_bindings(),
        "v0_5_graph_sha256": sha256(BASE / "claim-graph-spine-data.json"),
        "v0_6_graph_sha256": sha256(OUT / "claim-graph-spine-data.json"),
        "mof123_bounded_claim_warrant_count": 9,
        "mof123_node_warrant_count": 0,
        "fault_status_change_count": 0,
        "next_gate": NEXT_GATE,
    }
    (OUT / "seed.lock.json").write_text(json.dumps(lock, indent=2) + "\n", encoding="utf-8")
    write_deterministic_zip(PACKAGE, RELEASE)
    print(json.dumps({"manifest": str(manifest_path), "release": str(RELEASE), "counts": manifest["counts"]}, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=("prepare", "finalize"))
    args = parser.parse_args()
    if args.phase == "prepare":
        prepare()
    else:
        finalize()


if __name__ == "__main__":
    main()

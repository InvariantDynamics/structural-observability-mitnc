#!/usr/bin/env python3
"""Build Epistemic Array evidence seed v0.4 from v0.3 and the approved REF-5/REF-8 overlay."""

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
BASE_PACKAGE = MONOGRAPH / "epistemic-array-evidence-seed-v0.3"
BASE = BASE_PACKAGE / "artifacts"
REF58_OVERLAY = MONOGRAPH / "critical-band-node-warrant-brittleness-integration-ref-5-ref-8-v0.1"
REF58_APPRAISAL = MONOGRAPH / "critical-band-external-appraisal-ref-5-ref-8-v0.1"
REF58_INTERNAL = MONOGRAPH / "critical-band-internal-adjudication-ref-5-ref-8-v0.1"
REF58_TYPED = MONOGRAPH / "critical-band-typed-source-edge-integration-ref-5-ref-8-v0.1"
REF58_WARRANT = MONOGRAPH / "critical-band-typed-source-edge-warrant-integration-ref-5-ref-8-v0.1"
PACKAGE = MONOGRAPH / "epistemic-array-evidence-seed-v0.4"
OUT = PACKAGE / "artifacts"
RELEASE = MONOGRAPH / "releases" / "epistemic-array-evidence-seed-v0.4.zip"
GENERATED_DATE = "2026-08-26"

PARENT_HASHES = {
    BASE / "manifest-v0.3.json": "3c062561cd575ea15019bcdaf9fe5dab697ac66c49bb8d6a9467085cc16a9e1b",
    BASE / "seed.lock.json": "d2ea8c925f7c2fd8dbfb249fca6ffeb8ebc1556b819afc19190d530dbe2be827",
    REF58_OVERLAY / "manifest.json": "1c0a75ec91c20c68438f8e86d2f8562a0daffd86babe757da084a0c5d9dfa94d",
    REF58_OVERLAY / "integration.lock.json": "2806b12879aff91182889da1b97658a50b0479c09b564bedb2d089975bb1fa59",
    REF58_APPRAISAL / "manifest.json": "e8e10055be999147295e5909c807cbd4c676784807eb45349f5af8e90edfd297",
    REF58_INTERNAL / "manifest.json": "3fdb61cc66fa2b3322cdbd79d98289405c1b15292f8c7b8325e41bb7c11fc239",
    REF58_TYPED / "manifest.json": "7e4371cf3a03ed9c0bc860b417a01b88072702c7b6cfffc424c5f12f8ac133ca",
    REF58_WARRANT / "manifest.json": "29d38aa04c14d97c6b3146e10c2d7f684678077d48a341f4459a5a93826d7b23",
}

SOURCE_HASHES = {
    REF58_APPRAISAL / "discovered-source-registry.jsonl": "93f191fd79fe71567d55936e6520cf3c17e3fc7333ed60b7ec12b669a7088cd7",
    REF58_APPRAISAL / "full-text-source-appraisals.jsonl": "3a1a0714d7863c521a0d09e4f48fa815773b627b84d30870c12fa2100cc43a37",
    REF58_APPRAISAL / "source-excerpts.jsonl": "e761d71075d50e229d4a1134b8356ccaaf1a9e2bfaf596fce924768f9020e70c",
    REF58_APPRAISAL / "reading-list.jsonl": "54e8885102450159964ea1fcb613cf117e3e8a79e2aeca4919ee0a63d6acb1b4",
    REF58_APPRAISAL / "unresolved-access-and-identity.jsonl": "4db5365421657d27de8108d09a7973fbe65fd4159dc42da7dfbfec48501a1f05",
    REF58_INTERNAL / "selected-internal-anchors.jsonl": "81a27533bdeccf174f96e29224eb057551c238fc99cd7086d6823b6a66689cc8",
    REF58_TYPED / "typed-source-edges.jsonl": "c1306a049c65788f0d710ceecb9c4f4c0dc2eb7be459e8426ccab8298a54fcb6",
    REF58_TYPED / "claim-edge-summary.jsonl": "0c86b8549475107906cf4d3a3fe4ee151cb564be6816c8db88b6882193803dab",
    REF58_TYPED / "deferred-no-edge-readback.jsonl": "7365f0fabb38ad09a06c8d01535f565c2722ca8caebba569e2ae3c36ed0cbf98",
    REF58_WARRANT / "edge-warrants.jsonl": "7918d5147abf79557aceb67cd700c7a48724442091a39aa60e535b646a3fc173",
    REF58_WARRANT / "claim-edge-warrant-summary.jsonl": "ef81dfd6d5266c4b82fc278db3aaa1bb821a94cf76dc0d433d4842544765c100",
    REF58_WARRANT / "deferred-no-edge-readback.jsonl": "ac6018a6cb374e1fdac31fd20d78950d049b1ea29fb36737a52255e0c04831ea",
    REF58_OVERLAY / "claim-warrant-status.jsonl": "0d981bc4825e5674d7c73046f6a3ff21968cc4595b2d2d4f7c56ee677a902f52",
    REF58_OVERLAY / "node-warrant-status.jsonl": "79917534698dc5f7f1e8d06195933dda3fa61a39c38a5d145870398932d82d11",
    REF58_OVERLAY / "node-brittleness-overlay.jsonl": "242304ea680307227361f9069fa6ec611a277b44ff378c67ad9dc107632538c5",
    REF58_OVERLAY / "fault-findings.jsonl": "b99a9a8371106310d57fafc2174ccb3a0ac16df8ac72660dd3bdc0f07125c200",
}

BASE_EXCLUDES = {
    "manifest-v0.3.json",
    "seed.lock.json",
    "seed-state-v0.3.json",
    "epistemic-array-evidence-seed-v0.3.xlsx",
    "epistemic-array-import-v0.3.jsonl",
    "evidence-seed-methodology-v0.3.md",
    "node-brittleness.jsonl",
    "node-external-coverage.jsonl",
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

NOTE_FIT_NODES = {
    "FND-1",
    "TRN-1",
    "ABS-1",
    "PS-1",
    "FRM-3",
    "REC-1",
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
    mismatches = [
        str(path)
        for path, expected in {**PARENT_HASHES, **SOURCE_HASHES}.items()
        if not path.is_file() or sha256(path) != expected
    ]
    if mismatches:
        raise RuntimeError(f"parent or source binding mismatch: {mismatches}")


def parent_bindings() -> list[dict]:
    return [
        {"path": str(path.relative_to(ROOT)), "sha256": expected}
        for path, expected in PARENT_HASHES.items()
    ]


def fault_status_by_id() -> dict[str, str]:
    return {row["fault_id"]: row["status"] for row in read_jsonl(REF58_OVERLAY / "fault-findings.jsonl")}


def updated_brittleness() -> list[dict]:
    overlays = {row["node_id"]: row for row in read_jsonl(REF58_OVERLAY / "node-brittleness-overlay.jsonl")}
    node_status = {row["node_id"]: row for row in read_jsonl(REF58_OVERLAY / "node-warrant-status.jsonl")}
    faults = fault_status_by_id()
    result = []
    for original in read_jsonl(BASE / "node-brittleness.jsonl"):
        row = dict(original)
        overlay = overlays.get(row["node_id"])
        if overlay:
            status = node_status[row["node_id"]]
            evidence = overlay["evidence_inputs"]
            row.update(overlay["recalculated_components"])
            row.update({
                "base_seed_version": "v0.3",
                "base_brittleness_score": overlay["base_score"],
                "base_brittleness_band": overlay["base_band"],
                "brittleness_score": overlay["recalculated_score"],
                "brittleness_band": overlay["recalculated_band"],
                "brittleness_overlay_id": overlay["overlay_id"],
                "accepted_internal_anchor_count": evidence["exact_primary_internal_anchor_count"],
                "appraised_source_count": evidence.get("appraised_source_count", evidence.get("appraised_core_source_count", 0)),
                "edge_warrant_count": evidence["warranted_edge_count"],
                "positive_edge_warrant_count": evidence["positive_edge_warrant_count"],
                "bounded_method_warrant_count": evidence["bounded_method_warrant_count"],
                "boundary_relation_warrant_count": evidence["boundary_relation_warrant_count"],
                "appraisal_gate": "BOUNDED — exact REF-5/REF-8 relations appraised; standalone claims and both nodes remain unwarranted",
                "warrant_status": "NO_NODE_WARRANT",
                "recommended_next_action": status["remaining_gap"],
                "interpretation_boundary": overlay["interpretation_boundary"],
                "fault_status": "; ".join(f"{fault_id}={faults[fault_id]}" for fault_id in status["fault_routes"]),
            })
            row["evidence_stage"] = status["evidence_stage_after"]
            if sum(int(row[name]) for name in COMPONENTS) != row["brittleness_score"]:
                raise RuntimeError(f"component sum mismatch for {row['node_id']}")
        result.append(row)
    return result


def updated_external_coverage() -> list[dict]:
    overlays = {row["node_id"]: row for row in read_jsonl(REF58_OVERLAY / "node-brittleness-overlay.jsonl")}
    node_status = {row["node_id"]: row for row in read_jsonl(REF58_OVERLAY / "node-warrant-status.jsonl")}
    faults = fault_status_by_id()
    result = []
    for original in read_jsonl(BASE / "node-external-coverage.jsonl"):
        row = dict(original)
        overlay = overlays.get(row["node_id"])
        if overlay:
            status = node_status[row["node_id"]]
            evidence = overlay["evidence_inputs"]
            row.update({
                "appraised_sources": evidence.get("appraised_source_count", evidence.get("appraised_core_source_count", 0)),
                "warranted_edges": evidence["warranted_edge_count"],
                "positive_edge_warrants": evidence["positive_edge_warrant_count"],
                "bounded_method_warrants": evidence["bounded_method_warrant_count"],
                "boundary_relation_warrants": evidence["boundary_relation_warrant_count"],
                "full_claim_warrants": 0,
                "node_warrant_granted": False,
                "brittleness_state": f"{overlay['recalculated_band']}: exact internal and external relation work integrated; citation-resolution gap remains",
                "array_status": "Critically appraised at relation level; standalone claim and node warrants withheld",
                "brittleness_overlay_id": overlay["overlay_id"],
                "fault_status": "; ".join(f"{fault_id}={faults[fault_id]}" for fault_id in status["fault_routes"]),
            })
        result.append(row)
    return result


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
    ordered = sorted(
        brittleness,
        key=lambda row: (-int(row["brittleness_score"]), priority_order(row), str(row["node_id"])),
    )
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
            "review_state": "COMPLETED_BOUNDED_REVIEW" if prior else "NOT_REVIEWED_IN_DEDICATED_CRITICAL_PACKAGE",
            "prior_review_package": prior,
            "routing_disposition": disposition,
            "new_note_tentative_fit": row["node_id"] in NOTE_FIT_NODES,
            "score_interpretation": "Evidence-chain incompleteness only; not truth, scientific validity, or node authority.",
        })

    routing = [
        {
            "route_id": "EA-V04-ROUTE-001",
            "route_class": "IMMEDIATE_INTERNAL_SOURCE_INTAKE",
            "status": "READY_PENDING_TEXT_FREEZE",
            "target": "Computational Holography and Observer-Conditioned Reality",
            "reason": "The user supplied a new internal theory-development note after the REF-5/REF-8 overlay was approved. It must be frozen, typed, and claim-extracted before it can alter node coverage or scores.",
            "provisional_node_cluster": ["TRN-1", "FND-1", "ABS-1", "PS-1", "FRM-3", "REC-1"],
            "score_effect": "NONE_IN_V0.4",
            "next_action": "Freeze the exact note as an internal source, assign source and passage IDs, extract candidate claims, map them to existing and proposed nodes, and verify the cited bibliography before any edge or score decision.",
        },
        {
            "route_id": "EA-V04-ROUTE-002",
            "route_class": "PROVISIONAL_COHERENT_CRITICAL_PAIR_AFTER_NOTE_INTAKE",
            "status": "PENDING_INTERNAL_ADJUDICATION",
            "target": "TRN-1 + FND-1",
            "reason": "TRN-1 is an untouched 95-point Critical node and FND-1 is a 90-point T0 canonical Critical node. The new note contains candidate direct language about rewrite transformations, persistent invariants, states, relations, and transformations, but that fit has not yet been adjudicated.",
            "provisional_node_cluster": ["TRN-1", "FND-1"],
            "score_effect": "NONE_IN_V0.4",
            "next_action": "Select this pair only if exact passage adjudication confirms a coherent shared claim boundary; otherwise return to the eligible rerank without changing scores.",
        },
        {
            "route_id": "EA-V04-ROUTE-003",
            "route_class": "STALE_CRITICAL_SCORE_READBACK",
            "status": "DO_NOT_RESELECT_AS_UNREVIEWED",
            "target": "FOG-2; FOG-3; PRJ-1; PSH-1; OBS-2; QFG-2",
            "reason": "Each node already has a bounded evidence appraisal and formal-repair package. Its unchanged raw score is a seed-integration backlog, not evidence that review has not begun.",
            "provisional_node_cluster": sorted(PRIOR_REVIEW_PACKAGES),
            "score_effect": "NONE_IN_V0.4",
            "next_action": "Integrate any approved node-specific score overlay in a later version; do not infer scientific validation from completed formal repair.",
        },
    ]
    return rows, routing


def build_import(brittleness: list[dict], rerank: list[dict], routing: list[dict]) -> list[dict]:
    brittle_by_id = {row["node_id"]: row for row in brittleness}
    records = []
    for original in read_jsonl(BASE / "epistemic-array-import-v0.3.jsonl"):
        if original["record_type"] == "protocol":
            continue
        record = dict(original)
        if record["record_type"] == "node_brittleness":
            record["payload"] = brittle_by_id[record["record_id"]]
        records.append(record)

    additions = [
        ("ref58_external_source", OUT / "ref58-discovered-source-registry.jsonl", "source_id"),
        ("ref58_source_appraisal", OUT / "ref58-source-appraisals.jsonl", "source_id"),
        ("ref58_source_excerpt", OUT / "ref58-source-excerpts.jsonl", "excerpt_id"),
        ("ref58_reading_item", OUT / "ref58-reading-list.jsonl", "reading_id"),
        ("ref58_unresolved_source", OUT / "ref58-unresolved-access-and-identity.jsonl", "issue_id"),
        ("ref58_internal_anchor", OUT / "ref58-selected-internal-anchors.jsonl", "anchor_id"),
        ("ref58_typed_external_edge", OUT / "ref58-typed-source-edges.jsonl", "edge_id"),
        ("ref58_external_edge_warrant", OUT / "ref58-edge-warrants.jsonl", "warrant_id"),
        ("ref58_claim_warrant_status", OUT / "ref58-claim-warrant-status.jsonl", "claim_id"),
        ("ref58_node_warrant_status", OUT / "ref58-node-warrant-status.jsonl", "node_id"),
        ("ref58_brittleness_overlay", OUT / "ref58-brittleness-overlay.jsonl", "overlay_id"),
        ("ref58_fault_readback", OUT / "ref58-fault-findings.jsonl", "fault_id"),
        ("critical_band_rerank", OUT / "critical-band-rerank-v0.4.jsonl", "node_id"),
        ("critical_band_route", OUT / "critical-band-routing-v0.4.jsonl", "route_id"),
    ]
    for record_type, path, id_key in additions:
        for row in read_jsonl(path):
            records.append({"record_type": record_type, "record_id": row[id_key], "payload": row})
    records.append({
        "record_type": "protocol",
        "record_id": "EA-SEED-V0.4-PROTOCOL",
        "payload": {
            "version": "0.4",
            "generated_date": GENERATED_DATE,
            "parent_seed": "v0.3",
            "claim_boundary": "The approved REF-5/REF-8 overlay changes two evidence-chain scores and preserves nine exact relation warrants. Nine standalone claim warrants and both node warrants remain withheld.",
            "fault_status": "F04_IN_REVIEW_F18_AND_F33_BACKLOG_NONE_CLOSED",
            "new_note_status": "ROUTED_FOR_SEPARATE_INTERNAL_SOURCE_INTAKE_NO_SCORE_EFFECT",
            "next_gate": "FREEZE_AND_INTAKE_COMPUTATIONAL_HOLOGRAPHY_NOTE",
        },
    })
    return records


def write_methodology(brittleness: list[dict], rerank: list[dict]) -> None:
    bands = Counter(row["brittleness_band"] for row in brittleness)
    critical = [row for row in rerank if row["brittleness_band"] == "Critical"]
    eligible = [row for row in critical if row["routing_disposition"] == "ELIGIBLE_FOR_NEXT_CRITICAL_BAND_REVIEW"]
    text = f"""# Epistemic Array Evidence Seed v0.4 — Methodology and Delta Report

Generated {GENERATED_DATE}.

## Outcome

Version 0.4 is a provenance-bound rebuild of the frozen v0.3 seed. It integrates only the approved REF-5 / REF-8 relation-level evidence and brittleness overlay. The v0.3 package and claim graph remain unchanged.

## Integrated REF-5 / REF-8 overlay

- 8 discovered full-text source appraisals carried forward
- 9 exact relation warrants: 7 positive bounded warrants and 2 non-positive boundary warrants
- 9 standalone claim warrants withheld
- 2 node warrants withheld
- REF-5 brittleness: 97 Critical → 27 Medium
- REF-8 brittleness: 92 Critical → 25 Medium
- F04 remains In Review; F18 and F33 remain Backlog; no fault is closed

The rebuilt bands are: Critical {bands['Critical']}; High {bands['High']}; Medium {bands['Medium']}; Low {bands['Low']}.

## Rerank rule

All 174 nodes are sorted by current evidence-chain brittleness score, then by priority tier and node ID. The Critical band contains {len(critical)} nodes, of which {len(eligible)} remain eligible for a new dedicated critical-band review. Nodes with completed appraisal and formal-repair packages remain visible but are marked as prior work rather than silently treated as untouched. T0 repair-registry nodes are routed to graph repair before literature review.

The score measures incompleteness of the evidence chain. It is not a truth score, scientific-validity score, construct-validity result, claim warrant, node warrant, fault closure, or action authority.

## New internal note boundary

The user supplied **Computational Holography and Observer-Conditioned Reality** on {GENERATED_DATE}. This v0.4 rebuild records only an intake route. The note is not counted as an internal anchor, citation, external source, edge warrant, or score input. Its tentative mappings to TRN-1, FND-1, ABS-1, PS-1, FRM-3, and REC-1 must be adjudicated passage by passage after the exact text is frozen.

## Next gate

`FREEZE_AND_INTAKE_COMPUTATIONAL_HOLOGRAPHY_NOTE`, followed provisionally by a coherent TRN-1 / FND-1 review slice if exact passage adjudication supports that pairing.
"""
    (OUT / "evidence-seed-methodology-v0.4.md").write_text(text, encoding="utf-8")


def write_package_readme() -> None:
    text = """# Epistemic Array Evidence Seed v0.4

This package rebuilds the frozen v0.3 evidence seed from the approved REF-5 / REF-8 overlay. It does not rewrite v0.3.

## What changed

- REF-5 moves from 97 Critical to 27 Medium.
- REF-8 moves from 92 Critical to 25 Medium.
- Eight source appraisals and nine exact relation warrants are carried into the seed.
- All nine reviewed standalone claims and both affected nodes remain unwarranted.
- The Critical band falls from 77 to 75 nodes.
- The rerank distinguishes untouched nodes, prior completed reviews, and repair-registry routes.

## Start here

1. Open `artifacts/epistemic-array-evidence-seed-v0.4.xlsx` when present.
2. Read the REF-5 / REF-8 source, warrant, claim-status, and node-status sheets before interpreting either score change.
3. Use `Critical Rerank` and `Routing State` to choose work; do not use raw rank as a validity claim.
4. Treat the computational-holography note as a pending internal-source intake with no v0.4 score effect.

The package is a review substrate, not scientific authority. It creates no scientific result, fault closure, publication authority, or action authority.
"""
    PACKAGE.mkdir(parents=True, exist_ok=True)
    (PACKAGE / "README.md").write_text(text, encoding="utf-8")


def prepare() -> None:
    require_hashes()
    OUT.mkdir(parents=True, exist_ok=True)
    base_manifest = json.loads((BASE / "manifest-v0.3.json").read_text(encoding="utf-8"))
    for item in base_manifest["files"]:
        name = item["file"]
        if name in BASE_EXCLUDES:
            continue
        source = BASE / name
        if sha256(source) != item["sha256"]:
            raise RuntimeError(f"frozen v0.3 artifact hash mismatch: {name}")
        shutil.copyfile(source, OUT / name)

    source_copies = {
        REF58_APPRAISAL / "discovered-source-registry.jsonl": OUT / "ref58-discovered-source-registry.jsonl",
        REF58_APPRAISAL / "full-text-source-appraisals.jsonl": OUT / "ref58-source-appraisals.jsonl",
        REF58_APPRAISAL / "source-excerpts.jsonl": OUT / "ref58-source-excerpts.jsonl",
        REF58_APPRAISAL / "reading-list.jsonl": OUT / "ref58-reading-list.jsonl",
        REF58_APPRAISAL / "unresolved-access-and-identity.jsonl": OUT / "ref58-unresolved-access-and-identity.jsonl",
        REF58_INTERNAL / "selected-internal-anchors.jsonl": OUT / "ref58-selected-internal-anchors.jsonl",
        REF58_TYPED / "typed-source-edges.jsonl": OUT / "ref58-typed-source-edges.jsonl",
        REF58_TYPED / "claim-edge-summary.jsonl": OUT / "ref58-claim-edge-summary.jsonl",
        REF58_TYPED / "deferred-no-edge-readback.jsonl": OUT / "ref58-deferred-no-edge.jsonl",
        REF58_WARRANT / "edge-warrants.jsonl": OUT / "ref58-edge-warrants.jsonl",
        REF58_WARRANT / "claim-edge-warrant-summary.jsonl": OUT / "ref58-claim-edge-warrant-summary.jsonl",
        REF58_WARRANT / "deferred-no-edge-readback.jsonl": OUT / "ref58-deferred-no-warrant.jsonl",
        REF58_OVERLAY / "claim-warrant-status.jsonl": OUT / "ref58-claim-warrant-status.jsonl",
        REF58_OVERLAY / "node-warrant-status.jsonl": OUT / "ref58-node-warrant-status.jsonl",
        REF58_OVERLAY / "node-brittleness-overlay.jsonl": OUT / "ref58-brittleness-overlay.jsonl",
        REF58_OVERLAY / "fault-findings.jsonl": OUT / "ref58-fault-findings.jsonl",
    }
    for source, destination in source_copies.items():
        shutil.copyfile(source, destination)

    brittleness = updated_brittleness()
    coverage = updated_external_coverage()
    rerank, routing = build_rerank(brittleness)
    write_jsonl(OUT / "node-brittleness.jsonl", brittleness)
    write_jsonl(OUT / "node-external-coverage.jsonl", coverage)
    write_jsonl(OUT / "critical-band-rerank-v0.4.jsonl", rerank)
    write_jsonl(OUT / "critical-band-routing-v0.4.jsonl", routing)
    write_jsonl(OUT / "epistemic-array-import-v0.4.jsonl", build_import(brittleness, rerank, routing))
    write_methodology(brittleness, rerank)
    state = {
        "artifact": "epistemic-array-evidence-seed-state-v0.4",
        "generated_date": GENERATED_DATE,
        "status": "REBUILT_FROM_V0_3_AND_APPROVED_REF58_OVERLAY",
        "base_seed_version": "v0.3",
        "nodes": 174,
        "ref58_full_text_appraised_sources": 8,
        "ref58_edge_warrants": 9,
        "ref58_positive_edge_warrants": 7,
        "ref58_non_positive_boundary_warrants": 2,
        "ref58_standalone_claim_warrants": 0,
        "ref58_node_warrants": 0,
        "brittleness_recalculations": 2,
        "critical_nodes": sum(row["brittleness_band"] == "Critical" for row in brittleness),
        "fault_status": {"F04": "In Review", "F18": "Backlog", "F33": "Backlog"},
        "new_internal_note": {
            "title": "Computational Holography and Observer-Conditioned Reality",
            "status": "ROUTED_FOR_SEPARATE_INTAKE_NO_SCORE_EFFECT",
            "source_kind": "USER_AUTHORED_INTERNAL_THEORY_DEVELOPMENT_NOTE",
        },
        "authority_boundary": {
            "base_seed_modified": False,
            "claim_graph_modified": False,
            "scientific_result_created": False,
            "fault_closed": False,
            "publication_authorized": False,
            "action_authority_granted": False,
        },
        "next_gate": "FREEZE_AND_INTAKE_COMPUTATIONAL_HOLOGRAPHY_NOTE",
        "parent_bindings": parent_bindings(),
    }
    (OUT / "seed-state-v0.4.json").write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
    write_package_readme()
    print(json.dumps({"prepared": str(OUT), "nodes": len(brittleness), "critical_nodes": state["critical_nodes"]}, indent=2))


def finalize() -> None:
    require_hashes()
    workbook = OUT / "epistemic-array-evidence-seed-v0.4.xlsx"
    if not workbook.is_file():
        raise RuntimeError(f"workbook missing: {workbook}")
    files = []
    for path in sorted(OUT.iterdir()):
        if not path.is_file() or path.name in {"manifest-v0.4.json", "seed.lock.json"}:
            continue
        files.append({"file": path.name, "bytes": path.stat().st_size, "sha256": sha256(path)})
    brittleness = read_jsonl(OUT / "node-brittleness.jsonl")
    rerank = read_jsonl(OUT / "critical-band-rerank-v0.4.jsonl")
    bands = Counter(row["brittleness_band"] for row in brittleness)
    counts = {
        "nodes": len(brittleness),
        "ref58_discovered_sources": len(read_jsonl(OUT / "ref58-discovered-source-registry.jsonl")),
        "ref58_full_text_appraisals": len(read_jsonl(OUT / "ref58-source-appraisals.jsonl")),
        "ref58_typed_edges": len(read_jsonl(OUT / "ref58-typed-source-edges.jsonl")),
        "ref58_edge_warrants": len(read_jsonl(OUT / "ref58-edge-warrants.jsonl")),
        "ref58_positive_edge_warrants": sum(row["positive_support_counting"] is True for row in read_jsonl(OUT / "ref58-edge-warrants.jsonl")),
        "ref58_non_positive_boundary_warrants": sum(row["positive_support_counting"] is False for row in read_jsonl(OUT / "ref58-edge-warrants.jsonl")),
        "ref58_standalone_claim_warrants": 0,
        "ref58_node_warrants": 0,
        "brittleness_recalculations": 2,
        "critical_nodes": sum(row["brittleness_band"] == "Critical" for row in brittleness),
        "critical_nodes_eligible_for_new_review": sum(row["routing_disposition"] == "ELIGIBLE_FOR_NEXT_CRITICAL_BAND_REVIEW" for row in rerank),
        "brittleness_bands": dict(sorted(bands.items())),
    }
    manifest = {
        "package": "epistemic-array-evidence-seed-v0.4",
        "generated_date": GENERATED_DATE,
        "status": "REBUILT_FROM_V0_3_AND_APPROVED_REF58_OVERLAY",
        "parent_bindings": parent_bindings(),
        "counts": counts,
        "claim_boundary": "Nine exact REF-5/REF-8 relation warrants are integrated, but nine standalone claims and both affected nodes remain unwarranted. No scientific result, fault closure, publication authority, or action authority is created.",
        "new_note_boundary": "The computational-holography note is routed for separate internal-source intake and has no v0.4 score or warrant effect.",
        "fault_status": {"F04": "In Review", "F18": "Backlog", "F33": "Backlog"},
        "next_gate": "FREEZE_AND_INTAKE_COMPUTATIONAL_HOLOGRAPHY_NOTE",
        "files": files,
    }
    manifest_path = OUT / "manifest-v0.4.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    lock = {
        "artifact": "epistemic-array-evidence-seed-lock-v0.4",
        "locked_date": GENERATED_DATE,
        "manifest_sha256": sha256(manifest_path),
        "parent_bindings": parent_bindings(),
        "artifact_hashes": {item["file"]: item["sha256"] for item in files},
        "base_seed_modified": False,
        "claim_graph_modified": False,
        "ref58_standalone_claim_warrant_count": 0,
        "ref58_node_warrant_count": 0,
        "faults_closed": 0,
        "new_note_score_effect": False,
        "next_gate": "FREEZE_AND_INTAKE_COMPUTATIONAL_HOLOGRAPHY_NOTE",
    }
    (OUT / "seed.lock.json").write_text(json.dumps(lock, indent=2) + "\n", encoding="utf-8")

    RELEASE.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(RELEASE, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in sorted(PACKAGE.rglob("*")):
            if path.is_file():
                archive.write(path, Path(PACKAGE.name) / path.relative_to(PACKAGE))
    print(json.dumps({"manifest": str(manifest_path), "release": str(RELEASE), "counts": counts}, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=("prepare", "finalize"))
    args = parser.parse_args()
    if args.stage == "prepare":
        prepare()
    else:
        finalize()


if __name__ == "__main__":
    main()

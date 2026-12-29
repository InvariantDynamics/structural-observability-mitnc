#!/usr/bin/env python3
"""Build Epistemic Array evidence seed v0.7 from frozen v0.6 and accepted PHF/PBRO/EBCL intake."""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re
import shutil
import zipfile


ROOT = Path(__file__).resolve().parents[2]
MONOGRAPH = ROOT / "projects" / "structural-observability-theory" / "research-monograph"
BASE_PACKAGE = MONOGRAPH / "epistemic-array-evidence-seed-v0.6"
BASE = BASE_PACKAGE / "artifacts"
INTAKE = MONOGRAPH / "phf-pbro-ebcl-array-intake-v0.1"
DECISION = MONOGRAPH / "phf-pbro-ebcl-array-intake-review-decision-v0.1"
PACKAGE = MONOGRAPH / "epistemic-array-evidence-seed-v0.7"
OUT = PACKAGE / "artifacts"
RELEASE = MONOGRAPH / "releases" / "epistemic-array-evidence-seed-v0.7.zip"
ICLOUD = Path("<local-home>/Library/Mobile Documents/com~apple~CloudDocs")
GENERATED_DATE = "2026-09-02"
STATUS = "REBUILT_FROM_FROZEN_V0_6_AND_ACCEPTED_PHF_PBRO_EBCL_INTERNAL_SEED_INTEGRATION"
NEXT_GATE = "COMPLETE_EXTERNAL_IDENTITY_RESOLUTION_DEDUPLICATION_AND_FULL_TEXT_APPRAISAL"

PARENT_HASHES = {
    BASE / "manifest-v0.6.json": "ffb9756abe401dbd60dfe84c090a95b42bd97b061b4c736f89a593b61a20f501",
    BASE / "seed.lock.json": "f68813ffcff13a705545ac43e06737be2eabf67f6c0d75471e90f07609d24010",
    BASE / "claim-graph-spine-data.json": "cb004f64bb50b737154d5240dd8baee24dbe01feecc4c71be83870d413511dfc",
    BASE / "internal-source-registry.jsonl": "2a11bbc1c4fb06520c7b9959f93bb599fc6a756a5d4aa0b17562f035b4d3e770",
    BASE / "internal-passages.jsonl": "1eb78cfe5fd6e55dc7244ee1039f57c0c8e4f3519bcda63c70a8c1854e5cd932",
    INTAKE / "manifest.json": "8e3a21d17078d751ac39d590617ff09763f02fc7b8e3b89abc6f0b82927ad549",
    INTAKE / "intake.lock.json": "03869a2419a4433d7c1a1b4ef82404f7e8c8e10b9387466d6eb29ef48c31d495",
    DECISION / "manifest.json": "3cd4e895844064eee9571130c367b93e7bef160a64cf055db01b9146832823ab",
    DECISION / "decision.lock.json": "a15e832585726af895103f3c2e867ed49a415afa46434f70d43a744823f03129",
    DECISION / "decision-record.json": "a4c42e336fef63ae16299b11f5e569b8b83e5b5ce1f6ac460797a650339ca874",
}

PROMOTIONS = {
    "PROPOSED-PHF-1": "PHF-1",
    "PROPOSED-PHF-2": "PHF-2",
    "PROPOSED-PBRO-1": "PBRO-1",
    "PROPOSED-PBRO-2": "PBRO-2",
    "PROPOSED-EBCL-1": "EBCL-1",
    "PROPOSED-EBCL-2": "EBCL-2",
}

NODE_METADATA = {
    "PHF-1": ("D/A", "E0 formal; bounded E1/E2 internal artifacts; G2 not promoted"),
    "PHF-2": ("M/H", "E0 promotion criterion; bounded controls; comparative generality unvalidated"),
    "PBRO-1": ("D/A", "E0 conceptual and formal"),
    "PBRO-2": ("D/M", "E0 conceptual and formal"),
    "EBCL-1": ("D/A", "E0 formal; bounded E1 implementation"),
    "EBCL-2": ("M/H", "E1 bounded single-author implementation; Phase 2R not begun"),
}

BASE_EXCLUDES = {
    "manifest-v0.6.json", "seed.lock.json", "seed-state-v0.6.json",
    "epistemic-array-evidence-seed-v0.6.xlsx", "epistemic-array-evidence-seed-v0.6.xlsx.inspect.ndjson",
    "epistemic-array-import-v0.6.jsonl", "evidence-seed-methodology-v0.6.md",
    "claim-graph-spine-data.json", "internal-source-registry.jsonl", "internal-passages.jsonl",
    "node-internal-passage-mappings.jsonl", "node-internal-coverage.jsonl",
    "node-brittleness.jsonl", "claim-warrant-status.jsonl", "node-warrant-status.jsonl",
    "critical-band-rerank-v0.6.jsonl", "critical-band-routing-v0.6.jsonl",
}

COMPONENTS = (
    "internal_grounding_gap", "citation_resolution_gap", "direct_external_gap", "method_gap",
    "rival_gap", "role_diversity_gap", "candidate_volume_gap", "inherited_provenance_gap",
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


def band(score: int) -> str:
    if score >= 75:
        return "Critical"
    if score >= 50:
        return "High"
    if score >= 25:
        return "Medium"
    return "Low"


def require_bindings() -> None:
    mismatches = [str(path) for path, expected in PARENT_HASHES.items() if not path.is_file() or sha256(path) != expected]
    if mismatches:
        raise RuntimeError(f"parent binding mismatch: {mismatches}")
    decisions = read_jsonl(DECISION / "decisions.jsonl")
    if len(decisions) != 294 or any(row.get("decision") != "ACCEPT_AS_PROPOSED" for row in decisions):
        raise RuntimeError("accepted review decision roster mismatch")


def parent_bindings() -> list[dict]:
    return [{"path": str(path.relative_to(ROOT)), "sha256": expected} for path, expected in PARENT_HASHES.items()]


def canonical_node_id(node_id: str) -> str:
    return PROMOTIONS.get(node_id, node_id)


def stable_source_path(row: dict) -> Path:
    name = re.sub(r"^\d+-", "", Path(row["path"]).name)
    return ICLOUD / name


def normalize_sources() -> list[dict]:
    result = []
    for row in read_jsonl(INTAKE / "candidate-internal-sources.jsonl"):
        stable = stable_source_path(row)
        if not stable.is_file() or sha256(stable) != row["sha256"] or stable.stat().st_size != row["file_size"]:
            raise RuntimeError(f"durable source binding mismatch: {row['source_id']}")
        result.append({
            "source_id": row["source_id"],
            "catalog_id": row["catalog_id"],
            "title": row["title"],
            "version": row.get("version"),
            "date": row.get("date"),
            "origin": "Accepted PHF/PBRO/EBCL internal-paper intake v0.1",
            "path": str(stable),
            "primary_snapshot": str(stable),
            "sha256": row["sha256"],
            "file_size": row["file_size"],
            "available": True,
            "source_state": "HASH_VERIFIED_DURABLE_ICLOUD_PDF",
            "status": "ACCEPTED_INTERNAL_SOURCE_EXTERNAL_WARRANT_PENDING",
            "evidence_class": row["evidence_class"],
            "extraction_status": "ACCEPTED_PDF_PAGE_TEXT_EXTRACTION",
            "passage_count": row["passage_count"],
            "inherited_reference_count": 0,
            "lineage": row["maturity_boundary"],
            "family": row["family"],
            "authors": row.get("authors"),
            "page_count": row.get("page_count"),
            "maturity_boundary": row["maturity_boundary"],
            "review_status": "ACCEPTED_AS_PROPOSED_2026_09_02",
            "warrant_status": "NO_WARRANT",
        })
    return result


def normalize_passages(source_by_id: dict[str, dict]) -> list[dict]:
    return [{
        "passage_id": row["passage_id"],
        "source_id": row["source_id"],
        "title": source_by_id[row["source_id"]]["title"],
        "section": row["passage_role"],
        "locator": row["locator"],
        "text": row["text"],
        "citation_markers": [],
        "extraction_method": row["extraction_method"],
        "pdf_page": row["pdf_page"],
        "text_sha256": row["text_sha256"],
        "review_status": "ACCEPTED_INTERNAL_PASSAGE_2026_09_02",
        "warrant_status": "NO_WARRANT",
    } for row in read_jsonl(INTAKE / "candidate-internal-passages.jsonl")]


def normalize_claims() -> list[dict]:
    rows = []
    for row in read_jsonl(INTAKE / "candidate-claim-fragments.jsonl"):
        node_ids = [canonical_node_id(node_id) for node_id in row["candidate_node_ids"]]
        rows.append({
            **row,
            "candidate_node_ids": node_ids,
            "source_candidate_node_ids": row["candidate_node_ids"],
            "adjudication_status": "ACCEPTED_AS_PROPOSED_2026_09_02",
            "support_status": "ACCEPTED_INTERNAL_SOURCE_PASSAGE_ONLY",
            "warrant_status": "NO_WARRANT_EXTERNAL_APPRAISAL_PENDING",
            "typed_edge_created": False,
            "claim_warrant_granted": False,
        })
    return rows


def normalize_routes(claim_by_id: dict[str, dict], passage_by_id: dict[str, dict], title_by_node: dict[str, str]) -> list[dict]:
    rows = []
    for row in read_jsonl(INTAKE / "candidate-node-routes.jsonl"):
        node_id = canonical_node_id(row["node_id"])
        source_mapping_id = row["mapping_id"]
        mapping_id = source_mapping_id
        for proposed, canonical in PROMOTIONS.items():
            mapping_id = mapping_id.replace(proposed, canonical)
        claim = claim_by_id[row["claim_id"]]
        passage = passage_by_id[row["passage_id"]]
        rows.append({
            "mapping_id": mapping_id,
            "source_mapping_id": source_mapping_id,
            "node_id": node_id,
            "claim_id": row["claim_id"],
            "claim_title": title_by_node[node_id],
            "source_id": row["source_id"],
            "passage_id": row["passage_id"],
            "section": passage["section"],
            "locator": passage["locator"],
            "passage_text": passage["text"],
            "citation_markers": [],
            "resolved_internal_reference_ids": [],
            "mapping_role": "Accepted internal claim route",
            "candidate_strength": "Accepted exact source-bound claim passage",
            "claim_boundary": claim["claim_boundary"],
            "review_status": "ACCEPTED_INTERNAL_ROUTE_EXTERNAL_WARRANT_PENDING",
            "fit_class": row["fit_class"],
            "node_status": "PROMOTED_IN_V0_7" if row["node_id"] in PROMOTIONS else "EXISTING_V0_6_NODE",
            "typed_edge_created": False,
            "warrant_status": "NO_WARRANT",
            "bm25_score": None,
            "relative_score": None,
            "title_token_coverage": None,
            "exact_title_phrase": False,
            "legacy_source_prior": False,
        })
    return rows


def normalize_reading() -> list[dict]:
    return [{
        **row,
        "candidate_node_ids": [canonical_node_id(node_id) for node_id in row["candidate_node_ids"]],
        "source_candidate_node_ids": row["candidate_node_ids"],
        "review_status": "ACCEPTED_FOR_STAGED_EXTERNAL_APPRAISAL",
        "identity_verification": "NOT_VERIFIED_IN_THIS_SLICE",
        "full_text_appraisal_status": "NOT_STARTED",
        "support_status": "NOT_APPRAISED",
        "typed_edge_created": False,
        "warrant_status": "NO_WARRANT",
    } for row in read_jsonl(INTAKE / "priority-reading-list-candidates.jsonl")]


def build_graph(proposals: list[dict], routes: list[dict]) -> dict:
    graph = json.loads((BASE / "claim-graph-spine-data.json").read_text(encoding="utf-8"))
    title_by_node = {row["node_id"]: row["title"] for row in graph["nodes"]}
    route_counts = Counter(row["node_id"] for row in routes)
    for proposal in proposals:
        node_id = canonical_node_id(proposal["node_id"])
        claim_type, stage = NODE_METADATA[node_id]
        family = node_id.split("-")[0]
        node = {
            "node_id": node_id,
            "title": proposal["title"],
            "origin": "Accepted PHF/PBRO/EBCL intake v0.1",
            "source_page": "PHF/PBRO/EBCL intake v0.1",
            "claim_type": claim_type,
            "evidence_stage": stage,
            "provenance_note": "Promoted through explicit v0.7 ID map from an author-accepted proposed node; internal evidence only.",
            "definition_status": "Accepted node promotion",
            "family": family,
            "disposition": "Retained bounded branch",
            "successor_constraint_ids": "",
            "review_stream": "Later bounded branch",
            "priority_tier": "T2 - bounded branch",
            "evidence_requirement": "Resolve and appraise external identity, method, rival, and limitation sources before any warrant consideration.",
            "search_vocabulary": proposal["candidate_definition"],
            "anchor_target": 1,
            "method_target": 1,
            "rival_target": 1,
            "null_target": 1,
            "review_status": "Internal source routes accepted; external appraisal pending",
            "array_status": "Internally seeded in v0.7",
            "notes": proposal["candidate_definition"],
        }
        graph["nodes"].append(node)
        title_by_node[node_id] = proposal["title"]
        graph["search_packets"].append({
            "packet_id": f"SP-{node_id}",
            "node_id": node_id,
            "review_stream": "Later bounded branch",
            "priority_tier": "T2 - bounded branch",
            "primary_query": f"{proposal['title']} method evidence",
            "alternate_query": f"{proposal['candidate_definition']} limitations rival",
            "target_databases": "Crossref; OpenAlex; Semantic Scholar; arXiv; publisher platforms",
            "inclusion_criteria": "Primary or authoritative source directly bearing on the exact bounded claim, method, or rival explanation.",
            "exclusion_criteria": "Analogy-only fit, unverified identity, inherited citation alone, or source lacking inspectable claim-bearing text.",
            "required_comparison": "Internal claim against direct external method, rival, and limitation evidence.",
            "stop_condition": "At least one appraised direct source plus method and rival coverage, or an explicit unresolved-access disposition.",
            "search_status": "Not started",
            "last_searched": None,
            "notes": "Forty-eight inherited candidates are staged across the six-node branch; none is yet an external source edge or warrant.",
        })
        graph["coverage"].append({
            "node_id": node_id,
            "title": proposal["title"],
            "priority_tier": "T2 - bounded branch",
            "review_stream": "Later bounded branch",
            "seed_edge_count": 0,
            "external_anchor_count": 0,
            "method_source_count": 0,
            "rival_source_count": 0,
            "null_source_count": 0,
            "anchor_target": 1,
            "method_target": 1,
            "rival_target": 1,
            "null_target": 1,
            "accepted_internal_route_count": route_counts[node_id],
            "coverage_status": "Accepted internal-source routes; no graph-lineage edge inferred",
        })
    graph["summary"] = {
        **graph["summary"],
        "version": "0.7",
        "generated_date": GENERATED_DATE,
        "node_count": len(graph["nodes"]),
        "search_packet_count": len(graph["search_packets"]),
        "orphan_node_count": 11,
        "seeded_node_count": 170,
        "unseeded_node_count": 11,
        "internally_evidence_seeded_node_count": 176,
        "accepted_phf_pbro_ebcl_route_count": len(routes),
        "external_review_status": "PHF/PBRO/EBCL internal seed accepted; forty-eight external candidates remain unverified and unappraised",
        "claim_boundary": "The six new nodes are internally seeded through accepted source passages. No new graph-lineage edge, external typed edge, claim warrant, node warrant, or scientific validation is inferred.",
    }
    return graph


def build_coverage(graph: dict, mappings: list[dict]) -> list[dict]:
    base = {row["node_id"]: row for row in read_jsonl(BASE / "node-internal-coverage.jsonl")}
    by_node: dict[str, list[dict]] = defaultdict(list)
    for row in mappings:
        by_node[row["node_id"]].append(row)
    results = []
    for node in graph["nodes"]:
        node_id = node["node_id"]
        node_maps = by_node.get(node_id, [])
        if node_id in base:
            row = dict(base[node_id])
            if any(item.get("review_status") == "ACCEPTED_INTERNAL_ROUTE_EXTERNAL_WARRANT_PENDING" for item in node_maps):
                row.update({
                    "candidate_passages": len({item["passage_id"] for item in node_maps}),
                    "candidate_sources": len({item["source_id"] for item in node_maps}),
                    "human_review_status": "Accepted PHF/PBRO/EBCL internal routes; external appraisal pending",
                    "internal_seed_state": "accepted internal route added; no external warrant",
                })
        elif node_id == "COMPOBS-1":
            row = {
                "node_id": node_id, "title": node["title"], "priority_tier": node["priority_tier"],
                "review_stream": node["review_stream"], "candidate_passages": 0, "candidate_sources": 0,
                "resolved_inherited_citations": 0,
                "human_review_status": "Separate accepted COMPOBS overlay; core mapping registry intentionally empty",
                "internal_seed_state": "separate overlay evidence; no core internal-passage mapping",
            }
        else:
            row = {
                "node_id": node_id, "title": node["title"], "priority_tier": node["priority_tier"],
                "review_stream": node["review_stream"],
                "candidate_passages": len({item["passage_id"] for item in node_maps}),
                "candidate_sources": len({item["source_id"] for item in node_maps}),
                "resolved_inherited_citations": 0,
                "human_review_status": "Accepted PHF/PBRO/EBCL internal routes; external appraisal pending",
                "internal_seed_state": "accepted exact internal source passage; no external warrant",
            }
        results.append(row)
    return results


def build_claim_status(claims: list[dict]) -> list[dict]:
    rows = read_jsonl(BASE / "claim-warrant-status.jsonl")
    for claim in claims:
        new_nodes = [node_id for node_id in claim["candidate_node_ids"] if node_id in NODE_METADATA]
        primary = new_nodes[0] if new_nodes else claim["candidate_node_ids"][0]
        rows.append({
            "claim_id": claim["claim_id"],
            "node_id": primary,
            "candidate_node_ids": claim["candidate_node_ids"],
            "claim_warrant_granted": False,
            "status": "ACCEPTED_INTERNAL_CLAIM_EXTERNAL_APPRAISAL_PENDING",
            "exact_claim": claim["claim_summary"],
            "warrant_scope": "Internal source passage and routing only",
            "warrant_classes": [],
            "positive_edge_warrant_count": 0,
            "boundary_edge_warrant_count": 0,
            "edge_warrant_ids": [],
            "source_bindings": [{"source_id": claim["source_id"], "passage_id": claim["passage_id"], "locator": claim["locator"]}],
            "remaining_gap": "Verify external identities, inspect full text, adjudicate claim fit and limitations, and create a typed edge only if warranted.",
            "prohibited_inferences": claim["claim_boundary"],
            "node_warrant_changed": False,
            "external_source_warrant_changed": False,
            "claim_graph_modified": bool(new_nodes),
            "brittleness_effect": "NONE_UNTIL_EXTERNAL_APPRAISAL",
            "decision_disposition": "ACCEPT_AS_PROPOSED",
            "canonical_integration_status": "INTEGRATED_V0_7_INTERNAL_ONLY",
        })
    return rows


def build_node_status(proposals: list[dict], routes: list[dict], claims: list[dict]) -> list[dict]:
    rows = read_jsonl(BASE / "node-warrant-status.jsonl")
    route_counts = Counter(row["node_id"] for row in routes)
    for proposal in proposals:
        node_id = canonical_node_id(proposal["node_id"])
        node_claims = [row["claim_id"] for row in claims if node_id in row["candidate_node_ids"]]
        rows.append({
            "node_id": node_id,
            "node_title": proposal["title"],
            "node_warrant_granted": False,
            "status": "NEW_NODE_INTERNALLY_SEEDED_NODE_WARRANT_WITHHELD",
            "claim_ids": node_claims,
            "claim_fragment_count": len(node_claims),
            "accepted_internal_route_count": route_counts[node_id],
            "standalone_claim_warrant_count": 0,
            "standalone_claim_warrant_withheld_count": len(node_claims),
            "edge_warrant_count": 0,
            "positive_edge_warrant_count": 0,
            "boundary_edge_warrant_count": 0,
            "evidence_stage_after": NODE_METADATA[node_id][1],
            "noncomposition_boundary": "Accepted internal passages and routes do not compose into a scientific or whole-node warrant.",
            "remaining_gap": "External identity resolution, full-text appraisal, typed relation adjudication, methods/rival coverage, and explicit node-warrant review.",
            "canonical_overlay_materialized": True,
            "present_in_released_v0_5_seed": False,
            "present_in_canonical_v0_6_graph": False,
            "claim_graph_modified": True,
            "decision_disposition": "ACCEPT_AS_PROPOSED",
            "canonical_integration_status": "PROMOTED_IN_V0_7",
        })
    return rows


def initial_brittleness(proposals: list[dict], routes: list[dict], reading: list[dict]) -> list[dict]:
    route_by_node: dict[str, list[dict]] = defaultdict(list)
    for row in routes:
        route_by_node[row["node_id"]].append(row)
    reading_by_node: dict[str, list[dict]] = defaultdict(list)
    for row in reading:
        for node_id in row["candidate_node_ids"]:
            reading_by_node[node_id].append(row)
    results = []
    for proposal in proposals:
        node_id = canonical_node_id(proposal["node_id"])
        route_rows = route_by_node[node_id]
        reading_rows = reading_by_node[node_id]
        components = {
            "internal_grounding_gap": 0,
            "citation_resolution_gap": 25,
            "direct_external_gap": 15,
            "method_gap": 10,
            "rival_gap": 10,
            "role_diversity_gap": 5,
            "candidate_volume_gap": 0,
            "inherited_provenance_gap": 0,
        }
        score = sum(components.values())
        result = {
            "node_id": node_id, "title": proposal["title"], "family": node_id.split("-")[0],
            "claim_type": NODE_METADATA[node_id][0], "evidence_stage": NODE_METADATA[node_id][1],
            "priority_tier": "T2 - bounded branch", "review_stream": "Later bounded branch",
            "internal_candidate_passages": len({row["passage_id"] for row in route_rows}),
            "internal_candidate_sources": len({row["source_id"] for row in route_rows}),
            "exact_phrase_passages": 0, "strong_semantic_passages": len(route_rows),
            "best_internal_strength": "Accepted exact source-bound claim passages",
            "resolved_internal_reference_count": 0, "resolved_internal_reference_ids": [],
            "direct_external_candidates": len(reading_rows), "paper_level_inherited_candidates": 0,
            "external_discovery_candidates": len(reading_rows), "total_external_candidates": len(reading_rows),
            "candidate_role_count": len({row["fit_class"] for row in reading_rows}),
            "measurement_method_candidates": sum("METHOD" in row["fit_class"] for row in reading_rows),
            "rival_limitation_candidates": sum("RIVAL" in row["fit_class"] or "LIMIT" in row["fit_class"] for row in reading_rows),
            **components,
            "brittleness_score": score, "brittleness_band": band(score),
            "base_brittleness_score": score, "base_brittleness_band": band(score),
            "base_seed_version": "v0.7 initial", "brittleness_score_change": 0,
            "brittleness_overlay_id": f"PHF-PBRO-EBCL-V07-INITIAL-{node_id}",
            "accepted_internal_anchor_count": len(route_rows), "appraised_source_count": 0,
            "edge_warrant_count": 0, "positive_edge_warrant_count": 0, "boundary_relation_warrant_count": 0,
            "bounded_method_warrant_count": 0, "standalone_claim_warrant_count": 0,
            "standalone_claim_warrant_withheld_count": 0, "node_warrant_granted": False,
            "appraisal_gate": "PENDING_EXTERNAL_IDENTITY_RESOLUTION_AND_FULL_TEXT_APPRAISAL",
            "warrant_status": "NO_WARRANT_INTERNAL_SEED_ONLY",
            "fault_status": "NOT_ASSESSED_NEW_NODE",
            "recommended_next_action": "Resolve and deduplicate the staged external candidates, inspect full text, and adjudicate typed source edges before recalculation.",
            "interpretation_boundary": "Initial score measures generic evidence-chain incompleteness only; it is not truth, scientific validity, construct validity, operational readiness, safety, action authority, or node warrant.",
        }
        if sum(int(result[key]) for key in COMPONENTS) != result["brittleness_score"]:
            raise RuntimeError(f"brittleness arithmetic mismatch: {node_id}")
        results.append(result)
    return results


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
    critical_rank = eligible_rank = 0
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
        if node_id in NODE_METADATA:
            review_state = "INTERNAL_SEED_ACCEPTED_EXTERNAL_APPRAISAL_PENDING"
            review_package = PACKAGE.name
            integration_status = "PROMOTED_AND_INTERNALLY_SEEDED_V0_7_NO_WARRANT"
        elif node_id in {"MOF-1", "MOF-2", "MOF-3"}:
            review_state = "COMPLETED_BOUNDED_CLAIM_LEVEL_REVIEW_NODE_WITHHELD"
            review_package = "critical-band-node-warrant-brittleness-integration-mof-1-mof-2-mof-3-v0.1"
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
            "node_id": node_id, "title": row["title"], "brittleness_score": row["brittleness_score"],
            "brittleness_band": row["brittleness_band"], "critical_rank": critical_rank if is_critical else None,
            "eligible_rank": eligible_rank if disposition == "ELIGIBLE_FOR_NEXT_CRITICAL_BAND_REVIEW" else None,
            "priority_tier": row.get("priority_tier"), "review_stream": row.get("review_stream"),
            "review_state": review_state, "prior_review_package": review_package,
            "routing_disposition": disposition, "integration_status": integration_status,
            "score_interpretation": "Evidence-chain incompleteness only; not truth, scientific validity, or node authority.",
        })
    routes = [
        {
            "route_id": "EA-V07-ROUTE-001", "route_class": "PHF_PBRO_EBCL_ACCEPTED_INTERNAL_SEED_INTEGRATION",
            "status": "COMPLETED_IN_V0_7", "target": "; ".join(NODE_METADATA),
            "reason": "Six node promotions, thirteen exact internal sources, eighty-one passages, thirty-three claims, and 109 accepted routes are materialized.",
            "provisional_node_cluster": list(NODE_METADATA), "score_effect": "SIX_NEW_INITIAL_65_HIGH_BASELINES_ONLY",
            "next_action": "Preserve internal boundaries while completing external identity and full-text appraisal.",
        },
        {
            "route_id": "EA-V07-ROUTE-002", "route_class": "EXTERNAL_CANDIDATE_APPRAISAL",
            "status": "PENDING_SEPARATE_APPRAISAL", "target": "48 staged external reading candidates",
            "reason": "Inherited bibliography candidates have not been identity-verified, deduplicated, or appraised from full text.",
            "provisional_node_cluster": [], "score_effect": "NONE_CANDIDATES_ARE_NOT_WARRANTS",
            "next_action": NEXT_GATE,
        },
        {
            "route_id": "EA-V07-ROUTE-003", "route_class": "EXISTING_NODE_BRITTLENESS_RECALCULATION",
            "status": "DEFERRED_UNTIL_EXTERNAL_APPRAISAL", "target": "Existing v0.6 nodes receiving accepted internal routes",
            "reason": "Internal route acceptance alone is insufficient to recalculate existing-node evidence-chain gaps.",
            "provisional_node_cluster": [], "score_effect": "NONE_EXISTING_175_ROWS_PRESERVED",
            "next_action": "Recalculate only after an accepted source-edge appraisal and explicit score review.",
        },
        {
            "route_id": "EA-V07-ROUTE-004", "route_class": "NEXT_CRITICAL_BAND_SELECTION",
            "status": "NOT_EXECUTED_IN_THIS_SLICE", "target": "Eligible Critical band",
            "reason": "This slice integrates the accepted internal branch and does not select or appraise a Critical-band node.",
            "provisional_node_cluster": [], "score_effect": "NONE_SELECTION_NOT_EXECUTED",
            "next_action": "Return to Critical-band selection only after the current external-appraisal gate or an explicit reprioritization.",
        },
    ]
    return rows, routes


def build_import(graph: dict, sources: list[dict], passages: list[dict], mappings: list[dict], claims: list[dict],
                 reading: list[dict], promotions: list[dict], brittleness: list[dict], claim_status: list[dict],
                 node_status: list[dict], rerank: list[dict], routing: list[dict]) -> list[dict]:
    records = []
    for row in read_jsonl(BASE / "epistemic-array-import-v0.6.jsonl"):
        if row["record_type"] in {"protocol", "critical_band_rerank", "critical_band_route"}:
            continue
        row = dict(row)
        payload = row.get("payload", {})
        if row["record_type"] == "internal_passage":
            row["record_id"] = payload["passage_id"]
        elif row["record_type"] == "node_internal_mapping":
            row["record_id"] = payload["mapping_id"]
        elif row["record_type"] == "node_external_edge":
            row["record_id"] = payload["edge_id"]
        elif row["record_type"] == "mof123_reading_item":
            row["record_id"] = f"{payload['source_id']}::{payload['node_id']}"
        records.append(row)
    for node in graph["nodes"]:
        if node["node_id"] in NODE_METADATA:
            records.append({"record_type": "claim_node", "record_id": node["node_id"], "payload": node})
    sets = (
        ("internal_source", sources, "source_id"),
        ("internal_passage", passages, "passage_id"),
        ("node_internal_mapping", mappings, "mapping_id"),
        ("phf_pbro_ebcl_claim", claims, "claim_id"),
        ("phf_pbro_ebcl_external_candidate", reading, "external_source_id"),
        ("phf_pbro_ebcl_node_promotion", promotions, "canonical_node_id"),
    )
    for record_type, rows, key in sets:
        for row in rows:
            records.append({"record_type": record_type, "record_id": row[key], "payload": row})
    for row in brittleness:
        if row["node_id"] in NODE_METADATA:
            records.append({"record_type": "node_brittleness", "record_id": row["node_id"], "payload": row})
    for row in claim_status[-len(claims):]:
        records.append({"record_type": "phf_pbro_ebcl_claim_warrant_status", "record_id": row["claim_id"], "payload": row})
    for row in node_status[-len(NODE_METADATA):]:
        records.append({"record_type": "phf_pbro_ebcl_node_warrant_status", "record_id": row["node_id"], "payload": row})
    for row in rerank:
        records.append({"record_type": "critical_band_rerank", "record_id": row["node_id"], "payload": row})
    for row in routing:
        records.append({"record_type": "critical_band_route", "record_id": row["route_id"], "payload": row})
    records.append({
        "record_type": "protocol", "record_id": "EA-SEED-V0.7-PROTOCOL",
        "payload": {
            "version": "0.7", "generated_date": GENERATED_DATE, "parent_seed": "v0.6",
            "claim_boundary": "Accepted internal evidence and node promotion do not create external support, typed edges, claim or node warrants, scientific validation, or authority.",
            "next_gate": NEXT_GATE,
        },
    })
    seen = set()
    for row in records:
        key = (row["record_type"], row["record_id"])
        if key in seen:
            raise RuntimeError(f"duplicate import record: {key}")
        seen.add(key)
    return records


def write_methodology(brittleness: list[dict], rerank: list[dict]) -> None:
    bands = Counter(row["brittleness_band"] for row in brittleness)
    eligible = sum(row["routing_disposition"] == "ELIGIBLE_FOR_NEXT_CRITICAL_BAND_REVIEW" for row in rerank)
    (OUT / "evidence-seed-methodology-v0.7.md").write_text(f"""# Epistemic Array Evidence Seed v0.7 — Methodology and Delta Report

## Derivation

This derivative seed preserves every v0.6 artifact unless the v0.7 integration must extend or regenerate it. It binds the accepted 294-record PHF/PBRO/EBCL review decision and separately verifies all thirteen source PDFs against durable iCloud copies by SHA-256 and byte size.

## Accepted internal delta

- 6 proposed nodes are promoted through an explicit ID map: PHF-1, PHF-2, PBRO-1, PBRO-2, EBCL-1, and EBCL-2.
- 13 hash-verified internal PDFs, 81 page passages, 33 claim fragments, and 109 claim-to-node routes are integrated.
- 48 external bibliography candidates are staged for identity resolution and full-text appraisal.
- No external candidate becomes a canonical external source, typed edge, or warrant in this slice.
- The 175 existing brittleness rows remain unchanged. Six new nodes receive initial 65 High evidence-chain baselines only.

The rebuilt bands are Critical {bands['Critical']}; High {bands['High']}; Medium {bands['Medium']}; Low {bands['Low']}. There are {eligible} Critical nodes eligible for a separately authorized bounded review.

## Interpretation ceiling

Internal source acceptance establishes provenance and routing within the author's corpus. It does not establish independent external support, construct validity, comparative advantage, scientific validation, runtime activation, operational readiness, action authority, fault closure, or publication authority.

## Next gate

`{NEXT_GATE}`. The v0.7 package does not perform that appraisal, recalculate existing-node brittleness, select a Critical-band slice, edit the monograph body, commit, push, or merge.
""", encoding="utf-8")


def write_readme() -> None:
    PACKAGE.mkdir(parents=True, exist_ok=True)
    (PACKAGE / "README.md").write_text("""# Epistemic Array Evidence Seed v0.7

This review candidate extends the frozen v0.6 seed with the author-accepted PHF, PBRO, and EBCL internal-evidence branch.

1. Open `artifacts/epistemic-array-evidence-seed-v0.7.xlsx` for the review surface.
2. Read the eight `PHF-PBRO-EBCL` sheets together with Dashboard, Node Brittleness, Critical Rerank, Routing State, Protocol, and Release State.
3. Treat the 13 internal sources, 81 passages, 33 claims, and 109 routes as accepted internal provenance—not independent external warrant.
4. Treat the 48 external entries as a staged reading/appraisal queue only.
5. Treat each new score of 65 High as an initial evidence-chain incompleteness baseline, not a validity result.

The v0.6 package is not modified. No external typed edge, claim warrant, node warrant, scientific result, runtime activation, fault closure, monograph edit, action authority, publication authority, commit, push, or merge is created by this package.
""", encoding="utf-8")


def prepare() -> None:
    require_bindings()
    if PACKAGE.exists():
        shutil.rmtree(PACKAGE)
    OUT.mkdir(parents=True, exist_ok=True)
    write_readme()

    base_manifest = json.loads((BASE / "manifest-v0.6.json").read_text(encoding="utf-8"))
    for item in base_manifest["files"]:
        if item["file"] not in BASE_EXCLUDES:
            shutil.copy2(BASE / item["file"], OUT / item["file"])

    sources = normalize_sources()
    source_by_id = {row["source_id"]: row for row in sources}
    passages = normalize_passages(source_by_id)
    passage_by_id = {row["passage_id"]: row for row in passages}
    claims = normalize_claims()
    claim_by_id = {row["claim_id"]: row for row in claims}
    proposals = read_jsonl(INTAKE / "proposed-nodes.jsonl")
    title_by_node = {row["node_id"]: row["title"] for row in json.loads((BASE / "claim-graph-spine-data.json").read_text(encoding="utf-8"))["nodes"]}
    title_by_node.update({canonical_node_id(row["node_id"]): row["title"] for row in proposals})
    routes = normalize_routes(claim_by_id, passage_by_id, title_by_node)
    reading = normalize_reading()
    promotions = [{
        "source_node_id": row["node_id"], "canonical_node_id": canonical_node_id(row["node_id"]),
        "title": row["title"], "decision": "ACCEPT_AS_PROPOSED", "promotion_status": "PROMOTED_IN_V0_7",
        "node_warrant_granted": False, "warrant_status": "NO_WARRANT",
    } for row in proposals]

    graph = build_graph(proposals, routes)
    all_sources = read_jsonl(BASE / "internal-source-registry.jsonl") + sources
    all_passages = read_jsonl(BASE / "internal-passages.jsonl") + passages
    all_mappings = read_jsonl(BASE / "node-internal-passage-mappings.jsonl") + routes
    coverage = build_coverage(graph, all_mappings)
    new_brittleness = initial_brittleness(proposals, routes, reading)
    brittleness = read_jsonl(BASE / "node-brittleness.jsonl") + new_brittleness
    claim_status = build_claim_status(claims)
    node_status = build_node_status(proposals, routes, claims)
    rerank, routing = build_rerank(brittleness)

    (OUT / "claim-graph-spine-data.json").write_text(json.dumps(graph, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    write_jsonl(OUT / "internal-source-registry.jsonl", all_sources)
    write_jsonl(OUT / "internal-passages.jsonl", all_passages)
    write_jsonl(OUT / "node-internal-passage-mappings.jsonl", all_mappings)
    write_jsonl(OUT / "node-internal-coverage.jsonl", coverage)
    write_jsonl(OUT / "node-brittleness.jsonl", brittleness)
    write_jsonl(OUT / "claim-warrant-status.jsonl", claim_status)
    write_jsonl(OUT / "node-warrant-status.jsonl", node_status)
    write_jsonl(OUT / "critical-band-rerank-v0.7.jsonl", rerank)
    write_jsonl(OUT / "critical-band-routing-v0.7.jsonl", routing)

    write_jsonl(OUT / "phf-pbro-ebcl-node-promotions.jsonl", promotions)
    write_jsonl(OUT / "phf-pbro-ebcl-internal-sources.jsonl", sources)
    write_jsonl(OUT / "phf-pbro-ebcl-internal-passages.jsonl", passages)
    write_jsonl(OUT / "phf-pbro-ebcl-claim-fragments.jsonl", claims)
    write_jsonl(OUT / "phf-pbro-ebcl-claim-node-routes.jsonl", routes)
    write_jsonl(OUT / "phf-pbro-ebcl-priority-reading-candidates.jsonl", reading)
    write_jsonl(OUT / "phf-pbro-ebcl-bibliography-page-index.jsonl", read_jsonl(INTAKE / "inherited-bibliography-page-index.jsonl"))
    write_jsonl(OUT / "phf-pbro-ebcl-open-exclusions.jsonl", read_jsonl(INTAKE / "open-and-excluded-items.jsonl"))
    write_jsonl(OUT / "phf-pbro-ebcl-review-decisions.jsonl", read_jsonl(DECISION / "decisions.jsonl"))

    write_jsonl(OUT / "epistemic-array-import-v0.7.jsonl", build_import(
        graph, sources, passages, routes, claims, reading, promotions, brittleness, claim_status, node_status, rerank, routing,
    ))
    write_methodology(brittleness, rerank)

    sidecar_names = [
        "phf-pbro-ebcl-node-promotions.jsonl", "phf-pbro-ebcl-internal-sources.jsonl",
        "phf-pbro-ebcl-internal-passages.jsonl", "phf-pbro-ebcl-claim-fragments.jsonl",
        "phf-pbro-ebcl-claim-node-routes.jsonl", "phf-pbro-ebcl-priority-reading-candidates.jsonl",
        "phf-pbro-ebcl-bibliography-page-index.jsonl", "phf-pbro-ebcl-open-exclusions.jsonl",
        "phf-pbro-ebcl-review-decisions.jsonl",
    ]
    integration_hashes = {name: sha256(OUT / name) for name in sidecar_names}
    integration_state = {
        "artifact": "phf-pbro-ebcl-internal-seed-integration-v0.7", "generated_date": GENERATED_DATE,
        "status": "ACCEPTED_INTERNAL_EVIDENCE_INTEGRATED_EXTERNAL_APPRAISAL_PENDING",
        "counts": {"sources": 13, "passages": 81, "claims": 33, "routes": 109, "nodes": 6, "external_candidates": 48, "review_decisions": 294},
        "durable_source_verification": {"count": 13, "hash_and_size_matches": 13, "source_bytes_copied_into_git": False},
        "external_boundary": {"identity_verified": 0, "full_text_appraised": 0, "typed_edges_created": 0, "claim_warrants_granted": 0, "node_warrants_granted": 0},
        "next_gate": NEXT_GATE,
    }
    (OUT / "phf-pbro-ebcl-integration-state.json").write_text(json.dumps(integration_state, indent=2) + "\n", encoding="utf-8")
    integration_hashes["phf-pbro-ebcl-integration-state.json"] = sha256(OUT / "phf-pbro-ebcl-integration-state.json")
    (OUT / "phf-pbro-ebcl-integration.lock.json").write_text(json.dumps({
        "artifact": "phf-pbro-ebcl-internal-seed-integration-lock-v0.7", "generated_date": GENERATED_DATE,
        "parent_bindings": parent_bindings(), "artifact_hashes": integration_hashes,
        "durable_source_hashes": {row["source_id"]: row["sha256"] for row in sources},
        "next_gate": NEXT_GATE,
    }, indent=2) + "\n", encoding="utf-8")

    bands = Counter(row["brittleness_band"] for row in brittleness)
    eligible = sum(row["routing_disposition"] == "ELIGIBLE_FOR_NEXT_CRITICAL_BAND_REVIEW" for row in rerank)
    state = {
        "artifact": "epistemic-array-evidence-seed-state-v0.7", "generated_date": GENERATED_DATE,
        "status": STATUS, "base_seed_version": "v0.6", "nodes": len(graph["nodes"]),
        "graph_sources": len(graph["sources"]), "graph_internal_edges": len(graph["edges"]),
        "internal_sources": len(all_sources), "internal_passages": len(all_passages), "internal_mappings": len(all_mappings),
        "phf_pbro_ebcl": integration_state["counts"], "brittleness_bands": dict(sorted(bands.items())),
        "critical_nodes": bands["Critical"], "critical_nodes_eligible_for_new_review": eligible,
        "fault_status": "UNCHANGED_NO_FAULT_CLOSED_OR_RECLASSIFIED",
        "authority_boundary": {
            "frozen_v0_6_seed_modified": False, "six_nodes_promoted_in_v0_7": True,
            "internal_source_routes_integrated": True, "external_source_registry_changed": False,
            "external_identity_verification_completed": False, "external_full_text_appraisal_completed": False,
            "typed_external_edges_created": False, "claim_warrants_granted": False, "node_warrants_granted": False,
            "existing_175_brittleness_rows_changed": False, "six_initial_new_node_baselines_created": True,
            "fault_status_changed": False, "fault_closed": False, "monograph_edited": False,
            "scientific_result_created": False, "runtime_activation_claimed": False,
            "action_authority_granted": False, "publication_authorized": False,
            "commit_created": False, "pushed": False, "merged": False,
        },
        "next_gate": NEXT_GATE, "parent_bindings": parent_bindings(),
    }
    (OUT / "seed-state-v0.7.json").write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"prepared": str(OUT), "counts": integration_state["counts"], "bands": state["brittleness_bands"], "eligible": eligible}, indent=2))


def deterministic_zip(source: Path, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        destination.unlink()
    with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in sorted(source.rglob("*")):
            if path.is_file():
                info = zipfile.ZipInfo(str(path.relative_to(source.parent)).replace("\\", "/"))
                info.date_time = (2026, 9, 2, 12, 0, 0)
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = 0o100644 << 16
                archive.writestr(info, path.read_bytes())


def finalize() -> None:
    workbook = OUT / "epistemic-array-evidence-seed-v0.7.xlsx"
    inspect_file = OUT / "epistemic-array-evidence-seed-v0.7.xlsx.inspect.ndjson"
    if not workbook.is_file() or not inspect_file.is_file():
        raise RuntimeError("v0.7 workbook or inspect record missing")
    files = []
    for path in sorted(OUT.iterdir()):
        if path.is_file() and path.name not in {"manifest-v0.7.json", "seed.lock.json"}:
            files.append({"file": path.name, "sha256": sha256(path), "bytes": path.stat().st_size})
    state = json.loads((OUT / "seed-state-v0.7.json").read_text(encoding="utf-8"))
    import_counts = Counter(row["record_type"] for row in read_jsonl(OUT / "epistemic-array-import-v0.7.jsonl"))
    manifest = {
        "package": "epistemic-array-evidence-seed-v0.7", "generated_date": GENERATED_DATE,
        "status": STATUS, "next_gate": NEXT_GATE, "parent_bindings": parent_bindings(), "files": files,
        "counts": {
            "nodes": state["nodes"], "graph_sources": state["graph_sources"],
            "graph_internal_edges": state["graph_internal_edges"], "internal_sources": state["internal_sources"],
            "internal_passages": state["internal_passages"], "internal_mappings": state["internal_mappings"],
            "phf_pbro_ebcl": state["phf_pbro_ebcl"], "critical_nodes": state["critical_nodes"],
            "critical_nodes_eligible_for_new_review": state["critical_nodes_eligible_for_new_review"],
            "brittleness_bands": state["brittleness_bands"], "import_records": sum(import_counts.values()),
            "workbook_sheets": 48,
        },
        "claim_boundary": "Accepted internal evidence and node promotion do not create independent external support, typed edges, claim or node warrants, scientific validation, runtime activation, or authority.",
        "authority": state["authority_boundary"],
    }
    manifest_path = OUT / "manifest-v0.7.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    artifact_hashes = {item["file"]: item["sha256"] for item in files}
    lock = {
        "artifact": "epistemic-array-evidence-seed-lock-v0.7", "generated_date": GENERATED_DATE,
        "manifest_sha256": sha256(manifest_path), "artifact_hashes": artifact_hashes,
        "parent_bindings": parent_bindings(), "v0_6_graph_sha256": sha256(BASE / "claim-graph-spine-data.json"),
        "v0_7_graph_sha256": sha256(OUT / "claim-graph-spine-data.json"),
        "accepted_internal_source_count": 13, "accepted_internal_passage_count": 81,
        "accepted_internal_claim_count": 33, "accepted_internal_route_count": 109,
        "promoted_node_count": 6, "staged_external_candidate_count": 48,
        "typed_external_edge_count": 0, "claim_warrant_count": 0, "node_warrant_count": 0,
        "fault_status_change_count": 0, "next_gate": NEXT_GATE,
    }
    (OUT / "seed.lock.json").write_text(json.dumps(lock, indent=2) + "\n", encoding="utf-8")
    deterministic_zip(PACKAGE, RELEASE)
    print(json.dumps({"manifest": str(manifest_path), "release": str(RELEASE), "counts": manifest["counts"]}, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=("prepare", "finalize"))
    args = parser.parse_args()
    prepare() if args.phase == "prepare" else finalize()


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Build the review-ready Epistemic Array seed package from extracted evidence."""

from __future__ import annotations

import csv
import hashlib
import json
import os
import re
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path


ROOT = Path(os.environ.get("EA_ROOT", Path.cwd()))
OUT = Path(os.environ.get("EA_OUT", ROOT / "outputs/epistemic-array-evidence-seed-v0.2"))
SPINE = Path(os.environ.get("EA_SPINE", ROOT / "work/bibliographic-spine-v0.1/spine-data.json"))
TODAY = date.today().isoformat()


def read_jsonl(name: str) -> list[dict]:
    path = OUT / name
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def write_jsonl(name: str, rows: list[dict]) -> None:
    with (OUT / name).open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def one_line(value: object) -> str:
    return re.sub(r"\s+", " ", str(value or "")).strip()


def md_escape(value: object) -> str:
    return one_line(value).replace("|", "\\|")


def bib_escape(value: object) -> str:
    return one_line(value).replace("\\", "\\textbackslash{}") .replace("{", "\\{").replace("}", "\\}").replace("&", "\\&")


def strength_rank(value: str) -> int:
    return {
        "Weak retrieval candidate": 1,
        "Partial semantic candidate": 2,
        "Strong semantic candidate": 3,
        "Exact phrase candidate": 4,
    }.get(value, 0)


def build_brittleness(nodes: list[dict], mappings: list[dict], edges: list[dict]) -> list[dict]:
    mappings_by_node: dict[str, list[dict]] = defaultdict(list)
    edges_by_node: dict[str, list[dict]] = defaultdict(list)
    for row in mappings:
        mappings_by_node[row["node_id"]].append(row)
    for row in edges:
        edges_by_node[row["node_id"]].append(row)

    rows = []
    for node in nodes:
        node_mappings = mappings_by_node[node["node_id"]]
        node_edges = edges_by_node[node["node_id"]]
        strength_counts = Counter(row["candidate_strength"] for row in node_mappings)
        exact = strength_counts["Exact phrase candidate"]
        strong = strength_counts["Strong semantic candidate"]
        resolved_ids = sorted({ref_id for row in node_mappings for ref_id in row.get("resolved_internal_reference_ids", [])})
        path_counts = Counter(row["relationship_path"] for row in node_edges)
        role_counts = Counter(row["source_role"] for row in node_edges)
        direct = path_counts["direct passage citation"]
        inherited = path_counts["paper-level inherited bibliography"]
        discovered = path_counts["node-level external discovery"]
        methods = sum(count for role, count in role_counts.items() if role.startswith("Measurement/method"))
        rivals = sum(count for role, count in role_counts.items() if role.startswith("Rival/limitation"))

        internal_grounding_gap = 25 if exact + strong == 0 else (12 if exact == 0 else 0)
        citation_resolution_gap = 25 if len(resolved_ids) == 0 else (10 if len(resolved_ids) == 1 else 0)
        direct_external_gap = 15 if direct == 0 else (5 if direct == 1 else 0)
        method_gap = 10 if methods == 0 else 0
        rival_gap = 10 if rivals == 0 else 0
        role_diversity_gap = 5 if len(role_counts) < 2 else (2 if len(role_counts) == 2 else 0)
        candidate_volume_gap = 5 if len(node_edges) < 3 else (2 if len(node_edges) < 6 else 0)
        inherited_provenance_gap = 5 if direct + inherited == 0 else 0
        score = sum([
            internal_grounding_gap,
            citation_resolution_gap,
            direct_external_gap,
            method_gap,
            rival_gap,
            role_diversity_gap,
            candidate_volume_gap,
            inherited_provenance_gap,
        ])
        band = "Critical" if score >= 75 else ("High" if score >= 50 else ("Medium" if score >= 25 else "Low"))
        if exact + strong == 0:
            action = "Validate or locate an exact/strong internal claim passage."
        elif not resolved_ids:
            action = "Resolve citations attached to the strongest internal passages."
        elif direct == 0:
            action = "Verify inherited citations and bind exact external sources to the claim passage."
        elif methods == 0:
            action = "Add and appraise a measurement or method source."
        elif rivals == 0:
            action = "Add and appraise a rival, limitation, or falsification source."
        else:
            action = "Appraise the highest-priority primary sources for exact claim fit."
        rows.append({
            "node_id": node["node_id"],
            "title": node["title"],
            "family": node["family"],
            "claim_type": node["claim_type"],
            "evidence_stage": node["evidence_stage"],
            "priority_tier": node["priority_tier"],
            "review_stream": node["review_stream"],
            "internal_candidate_passages": len(node_mappings),
            "internal_candidate_sources": len({row["source_id"] for row in node_mappings}),
            "exact_phrase_passages": exact,
            "strong_semantic_passages": strong,
            "best_internal_strength": max((row["candidate_strength"] for row in node_mappings), key=strength_rank, default="None"),
            "resolved_internal_reference_ids": "; ".join(resolved_ids),
            "resolved_internal_reference_count": len(resolved_ids),
            "direct_external_candidates": direct,
            "paper_level_inherited_candidates": inherited,
            "external_discovery_candidates": discovered,
            "total_external_candidates": len(node_edges),
            "candidate_role_count": len(role_counts),
            "measurement_method_candidates": methods,
            "rival_limitation_candidates": rivals,
            "internal_grounding_gap": internal_grounding_gap,
            "citation_resolution_gap": citation_resolution_gap,
            "direct_external_gap": direct_external_gap,
            "method_gap": method_gap,
            "rival_gap": rival_gap,
            "role_diversity_gap": role_diversity_gap,
            "candidate_volume_gap": candidate_volume_gap,
            "inherited_provenance_gap": inherited_provenance_gap,
            "brittleness_score": score,
            "brittleness_band": band,
            "appraisal_gate": "PENDING — primary-content review has not begun",
            "warrant_status": "NO_WARRANT",
            "recommended_next_action": action,
            "interpretation_boundary": "Score measures evidence-chain incompleteness, not whether the claim is true or false.",
        })
    return sorted(rows, key=lambda row: (-row["brittleness_score"], row["node_id"]))


def write_internal_map(nodes: list[dict], mappings: list[dict], sources: list[dict]) -> None:
    by_node: dict[str, list[dict]] = defaultdict(list)
    for row in mappings:
        by_node[row["node_id"]].append(row)
    source_by_id = {row["source_id"]: row for row in sources}
    lines = [
        "# Internal Evidence Map by Node",
        "",
        f"Generated {TODAY}. Every passage is a machine-ranked candidate requiring human confirmation. Citation markers are inherited from the cited internal passage; they do not establish external warrant.",
        "",
    ]
    for node in nodes:
        lines += [f"## {node['node_id']} — {node['title']}", ""]
        ordered = sorted(by_node[node["node_id"]], key=lambda row: (strength_rank(row["candidate_strength"]), row["bm25_score"]), reverse=True)
        for index, row in enumerate(ordered, 1):
            source = source_by_id.get(row["source_id"], {})
            refs = ", ".join(row.get("resolved_internal_reference_ids", [])) or "none resolved"
            excerpt = re.sub(r"\s+", " ", row["passage_text"]).strip()
            if len(excerpt) > 900:
                excerpt = excerpt[:897] + "…"
            lines += [
                f"### {index}. {row['candidate_strength']} — {row['source_id']}",
                "",
                f"- Internal paper: {source.get('title', row['source_id'])}",
                f"- Locator: {row['locator']} · section: {row['section']}",
                f"- Passage ID: `{row['passage_id']}` · mapping ID: `{row['mapping_id']}`",
                f"- Resolved inherited references: {refs}",
                "",
                f"> {excerpt}",
                "",
            ]
    (OUT / "internal-evidence-map-by-node.md").write_text("\n".join(lines), encoding="utf-8")


def write_reading_list(nodes: list[dict], edges: list[dict], sources: list[dict]) -> None:
    by_node: dict[str, list[dict]] = defaultdict(list)
    source_by_id = {row["external_source_id"]: row for row in sources}
    for row in edges:
        by_node[row["node_id"]].append(row)
    lines = [
        "# External Reading List by Claim-Graph Node",
        "",
        f"Generated {TODAY}. These are discovery and inherited-bibliography candidates, not accepted support. Every edge remains `NO_WARRANT` until primary-content appraisal records claim fit, scope, methods, polarity, and limitations.",
        "",
        "Relationship paths: direct passage citation; paper-level inherited bibliography; node-level external discovery.",
        "",
    ]
    for node in nodes:
        rows = sorted(by_node[node["node_id"]], key=lambda row: ({"direct passage citation": 3, "paper-level inherited bibliography": 2, "node-level external discovery": 1}.get(row["relationship_path"], 0), row["candidate_score"]), reverse=True)
        lines += [f"## {node['node_id']} — {node['title']}", "", f"Review stream: {node['review_stream']} · priority: {node['priority_tier']}", ""]
        for index, edge in enumerate(rows, 1):
            source = source_by_id[edge["external_source_id"]]
            label = md_escape(source.get("title") or source["external_source_id"])
            url = str(source.get("landing_page_url") or (f"https://doi.org/{source['doi']}" if source.get("doi") else "")).strip()
            title = f"[{label}]({url})" if url else label
            lines += [
                f"{index}. {title}",
                f"   - {md_escape(source.get('authors') or 'Authors unresolved')} ({source.get('publication_year') or 'year unresolved'})",
                f"   - Path: {edge['relationship_path']} · role: {edge['source_role']} · candidate score: {edge['candidate_score']}",
                f"   - Metadata: {source['metadata_verification']} · appraisal: {edge['appraisal_status']} · warrant: `{edge['warrant_status']}`",
            ]
        lines.append("")
    (OUT / "external-reading-list-by-node.md").write_text("\n".join(lines), encoding="utf-8")


def write_bibliography(sources: list[dict]) -> None:
    csl = []
    bib = ["% Epistemic Array external bibliography seed v0.2", "% Candidate records only; primary content has not been appraised.", ""]
    used_keys = set()
    for source in sources:
        authors = [name.strip() for name in source.get("authors", "").split(";") if name.strip()]
        item = {
            "id": source["external_source_id"],
            "type": "article-journal" if "journal" in source.get("work_type", "") else ("book" if "book" in source.get("work_type", "") else "document"),
            "title": source.get("title", ""),
            "author": [{"literal": author} for author in authors],
            "issued": {"date-parts": [[int(source["publication_year"])]]} if str(source.get("publication_year", "")).isdigit() else {},
            "container-title": source.get("venue", ""),
            "DOI": source.get("doi", ""),
            "URL": source.get("landing_page_url", ""),
            "note": f"{source['metadata_verification']}; {source['warrant_status']}; {source['appraisal_status']}",
        }
        csl.append({key: value for key, value in item.items() if value not in ("", [], {})})
        base_key = re.sub(r"[^A-Za-z0-9]+", "", source["external_source_id"].replace("EXT-", ""))[:60] or "source"
        key = base_key
        suffix = 2
        while key in used_keys:
            key = f"{base_key}{suffix}"
            suffix += 1
        used_keys.add(key)
        fields = [
            ("title", source.get("title", "")),
            ("author", " and ".join(authors)),
            ("year", source.get("publication_year", "")),
            ("howpublished", source.get("venue", "")),
            ("doi", source.get("doi", "")),
            ("url", source.get("landing_page_url", "")),
            ("note", f"{source['metadata_verification']}; {source['warrant_status']}; {source['appraisal_status']}"),
        ]
        bib.append(f"@misc{{{key},")
        for field, value in fields:
            if value not in (None, ""):
                bib.append(f"  {field} = {{{bib_escape(value)}}},")
        bib += ["}", ""]
    (OUT / "external-bibliography.csl.json").write_text(json.dumps(csl, ensure_ascii=False, indent=2), encoding="utf-8")
    (OUT / "external-bibliography.bib").write_text("\n".join(bib), encoding="utf-8")


def write_review_queue(edges: list[dict], sources: list[dict], nodes: list[dict]) -> None:
    source_by_id = {row["external_source_id"]: row for row in sources}
    node_by_id = {row["node_id"]: row for row in nodes}
    fields = [
        "edge_id", "node_id", "claim_title", "review_stream", "priority_tier", "external_source_id", "source_title",
        "authors", "publication_year", "doi", "url", "relationship_path", "internal_source_id", "passage_id",
        "inherited_reference_id", "source_role", "polarity", "candidate_score", "include_in_review", "primary_content_read",
        "claim_fit", "methods_fit", "scope_fit", "evidence_class", "appraisal_status", "warrant_decision", "reviewer_notes",
    ]
    with (OUT / "external-review-queue.csv").open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for edge in edges:
            source = source_by_id[edge["external_source_id"]]
            node = node_by_id[edge["node_id"]]
            record = {
                **{key: edge.get(key, "") for key in fields},
                "claim_title": node["title"],
                "review_stream": node["review_stream"],
                "priority_tier": node["priority_tier"],
                "source_title": source.get("title", ""),
                "authors": source.get("authors", ""),
                "publication_year": source.get("publication_year", ""),
                "doi": source.get("doi", ""),
                "url": source.get("landing_page_url", ""),
                "include_in_review": "Unreviewed",
                "primary_content_read": "No",
                "claim_fit": "Unassessed",
                "methods_fit": "Unassessed",
                "scope_fit": "Unassessed",
                "evidence_class": "Unclassified",
                "appraisal_status": "Not appraised",
                "warrant_decision": "NO_WARRANT",
                "reviewer_notes": "",
            }
            writer.writerow({key: one_line(value) if isinstance(value, str) else value for key, value in record.items()})


def write_methodology(nodes: list[dict], internal_sources: list[dict], mappings: list[dict], refs: list[dict], verifications: list[dict], external_sources: list[dict], edges: list[dict], brittle: list[dict]) -> None:
    bands = Counter(row["brittleness_band"] for row in brittle)
    path_counts = Counter(row["relationship_path"] for row in edges)
    top = sorted(brittle, key=lambda row: (-row["brittleness_score"], row["node_id"]))[:25]
    lines = [
        "# Epistemic Array Evidence Seed v0.2 — Methodology and Gap Report",
        "",
        f"Generated {TODAY}.",
        "",
        "## Outcome",
        "",
        "This package seeds every claim-graph node with (1) machine-ranked passages from the internal paper corpus, (2) citations inherited from those papers, and (3) external reading candidates discovered or recovered through the inherited bibliographies. It is a review substrate, not a completed literature review.",
        "",
        "## Coverage",
        "",
        f"- Claim-graph nodes: {len(nodes)}",
        f"- Internal source records: {len(internal_sources)} ({sum(bool(row.get('available')) for row in internal_sources)} available; {sum(not bool(row.get('available')) for row in internal_sources)} unavailable)",
        f"- Node-to-internal-passage candidates: {len(mappings)}",
        f"- Inherited internal-reference occurrences: {len(refs)}",
        f"- Canonical inherited-reference groups: {len(verifications)}",
        f"- Verified inherited metadata matches: {sum(row.get('verification_status') == 'Verified metadata match' for row in verifications)}",
        f"- External source records after DOI/title-year deduplication: {len(external_sources)}",
        f"- Node-to-external reading edges: {len(edges)}",
        f"- Nodes with external candidates: {len({row['node_id'] for row in edges})}",
        f"- Nodes with direct-passage external candidates: {len({row['node_id'] for row in edges if row['relationship_path'] == 'direct passage citation'})}",
        "- Appraised external sources: 0",
        "- Warranted external edges: 0",
        "",
        "## Three provenance paths",
        "",
        f"- Direct passage citation: {path_counts['direct passage citation']} edges. A mapped internal passage contains a citation marker that resolves to an inherited bibliography entry and external record.",
        f"- Paper-level inherited bibliography: {path_counts['paper-level inherited bibliography']} edges. A mapped internal paper cites the source, but the exact passage does not yet carry a resolved marker.",
        f"- Node-level external discovery: {path_counts['node-level external discovery']} edges. Crossref search returned a metadata candidate based on node vocabulary; exact relevance is unconfirmed.",
        "",
        "## Brittleness model",
        "",
        "The 0–100 brittleness score measures evidence-chain incompleteness, not truth. Points are added for absent exact/strong internal grounding (25), unresolved passage citations (25), no direct external binding (15), no method candidate (10), no rival/limitation candidate (10), low role diversity (5), a thin candidate set (5), and discovery-only provenance (5). All sources remain behind a separate primary-content appraisal gate.",
        "",
        f"Bands: Critical {bands['Critical']}; High {bands['High']}; Medium {bands['Medium']}; Low {bands['Low']}.",
        "",
        "## Highest-priority brittle nodes",
        "",
        "| Node | Score | Band | Internal strength | Resolved passage refs | External paths | Recommended next action |",
        "|---|---:|---|---|---:|---|---|",
    ]
    for row in top:
        paths = f"direct {row['direct_external_candidates']}; inherited {row['paper_level_inherited_candidates']}; discovery {row['external_discovery_candidates']}"
        lines.append(f"| {row['node_id']} | {row['brittleness_score']} | {row['brittleness_band']} | {md_escape(row['best_internal_strength'])} | {row['resolved_internal_reference_count']} | {paths} | {md_escape(row['recommended_next_action'])} |")
    lines += [
        "",
        "## Required review protocol",
        "",
        "1. Confirm that the mapped internal passage actually expresses the node claim; reject false lexical matches.",
        "2. Resolve the passage's citation marker to the exact bibliography entry and verify DOI/title/authors/year.",
        "3. Read the primary external source. Record evidence class, methods, population/system, scope, assumptions, limitations, and polarity toward the exact node claim.",
        "4. Add at least one method source and one rival, limitation, null, or falsification source where the node's evidence requirement calls for them.",
        "5. Promote an edge from `NO_WARRANT` only after the review record supports a typed warrant; preserve disagreement and negative results.",
        "6. Recalculate brittleness and route the remaining critical/high nodes into the next reading slice.",
        "",
        "## Known gaps",
        "",
        "- `SRC-014` (Distributed Perception Architecture v0.2) and `SRC-019` (Neural Observatory BCI instrumentation materials) were named by the graph but not found in the available corpus.",
        "- Crossref/OpenAlex metadata matches and search ranks are discovery aids; generic terminology can produce semantically weak candidates.",
        "- PDF and document citation extraction is heuristic. The raw internal reference, source ID, passage ID, and locator are retained so each binding can be audited.",
        "- A generated bibliography does not constitute a completed literature review. The review queue begins with every record unappraised and every edge `NO_WARRANT`.",
    ]
    (OUT / "evidence-seed-methodology-v0.2.md").write_text("\n".join(lines), encoding="utf-8")


def write_import(nodes: list[dict], collections: list[tuple[str, list[dict]]], brittle: list[dict]) -> None:
    records = []
    for node in nodes:
        records.append({"record_type": "claim_node", "record_id": node["node_id"], "payload": node})
    for record_type, rows in collections:
        for index, row in enumerate(rows, 1):
            record_id = next((row.get(key) for key in ("source_id", "passage_id", "mapping_id", "internal_reference_id", "canonical_reference_key", "external_source_id", "edge_id") if row.get(key)), f"{record_type}-{index:06d}")
            records.append({"record_type": record_type, "record_id": record_id, "payload": row})
    for row in brittle:
        records.append({"record_type": "node_brittleness", "record_id": row["node_id"], "payload": row})
    records.append({
        "record_type": "protocol",
        "record_id": "EA-SEED-V0.2-PROTOCOL",
        "payload": {
            "version": "0.2",
            "generated_date": TODAY,
            "claim_boundary": "Seeded evidence candidates only; no primary-content appraisal and no scientific warrant.",
            "promotion_gate": "Confirm internal claim fit, verify citation metadata, appraise primary source, type polarity/evidence/methods/scope, then decide warrant.",
        },
    })
    write_jsonl("epistemic-array-import-v0.2.jsonl", records)


def write_manifest(counts: dict) -> None:
    files = []
    for path in sorted(OUT.iterdir()):
        if not path.is_file() or path.name in {"manifest-v0.2.json", "epistemic-array-evidence-seed-v0.2.zip"}:
            continue
        files.append({
            "file": path.name,
            "bytes": path.stat().st_size,
            "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        })
    manifest = {
        "package": "epistemic-array-evidence-seed-v0.2",
        "generated_date": TODAY,
        "counts": counts,
        "claim_boundary": "This is a comprehensive candidate seed and review queue, not a completed scientific literature review. All external edges remain NO_WARRANT until primary-source appraisal.",
        "files": files,
    }
    (OUT / "manifest-v0.2.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")


def main() -> None:
    spine = json.loads(SPINE.read_text(encoding="utf-8"))
    nodes = spine["nodes"]
    internal_sources = read_jsonl("internal-source-registry.jsonl")
    passages = read_jsonl("internal-passages.jsonl")
    mappings = read_jsonl("node-internal-passage-mappings.jsonl")
    references = read_jsonl("internal-inherited-references.jsonl")
    verifications = read_jsonl("inherited-reference-verification.jsonl")
    external_sources = read_jsonl("external-source-registry.jsonl")
    edges = read_jsonl("node-external-reading-edges.jsonl")
    brittle = build_brittleness(nodes, mappings, edges)
    write_jsonl("node-brittleness.jsonl", brittle)
    write_internal_map(nodes, mappings, internal_sources)
    write_reading_list(nodes, edges, external_sources)
    write_bibliography(external_sources)
    write_review_queue(edges, external_sources, nodes)
    write_methodology(nodes, internal_sources, mappings, references, verifications, external_sources, edges, brittle)
    write_import(nodes, [
        ("internal_source", internal_sources),
        ("internal_passage", passages),
        ("node_internal_mapping", mappings),
        ("internal_reference", references),
        ("inherited_reference_verification", verifications),
        ("external_source", external_sources),
        ("node_external_edge", edges),
    ], brittle)
    counts = {
        "nodes": len(nodes),
        "internal_sources": len(internal_sources),
        "internal_passages": len(passages),
        "node_internal_mappings": len(mappings),
        "inherited_reference_occurrences": len(references),
        "inherited_reference_groups": len(verifications),
        "external_sources": len(external_sources),
        "node_external_edges": len(edges),
        "node_brittleness_records": len(brittle),
        "appraised_sources": 0,
        "warranted_edges": 0,
    }
    write_manifest(counts)
    print(json.dumps({"generated": counts, "brittleness_bands": Counter(row["brittleness_band"] for row in brittle)}, indent=2))


if __name__ == "__main__":
    main()

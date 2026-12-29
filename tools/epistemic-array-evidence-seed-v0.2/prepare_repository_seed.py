#!/usr/bin/env python3
"""Prepare a repository-safe seed without restricted or machine-local material."""

from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path


RESTRICTED_SOURCE_IDS = {"INT-B03"}


def sanitize(value):
    if isinstance(value, str):
        value = re.sub(
            r"/tmp/codex-remote-attachments/[^\s]+/(?:\d+-)?field_theory_claim_graph_v0_2\.pdf",
            "attachment://field_theory_claim_graph_v0_2.pdf",
            value,
        )
        value = re.sub(
            r"/Users/[^/]+/Projects/writing-projects/major-academic-scientific-works-[^/]+/",
            "corpus://major-academic-scientific-works/",
            value,
        )
        value = re.sub(
            r"/Users/[^/]+/Library/Mobile Documents/com~apple~CloudDocs/",
            "corpus://icloud/",
            value,
        )
        value = re.sub(
            r"/Users/[^/]+/Documents/Codex/[^/]+/referenced-chatgpt-conversation-this-is-an/",
            "workspace://epistemic-array-evidence-seed-v0.2/",
            value,
        )
        value = re.sub(r"/Users/[^/]+/", "local-user://", value)
        return value
    if isinstance(value, list):
        return [sanitize(item) for item in value]
    if isinstance(value, dict):
        return {key: sanitize(item) for key, item in value.items()}
    return value


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def write_jsonl(path: Path, rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(sanitize(row), ensure_ascii=False) + "\n")


def allowed(row: dict) -> bool:
    if row.get("source_id") in RESTRICTED_SOURCE_IDS:
        return False
    if row.get("citing_source_id") in RESTRICTED_SOURCE_IDS:
        return False
    if RESTRICTED_SOURCE_IDS.intersection(row.get("citing_source_ids", [])):
        row["citing_source_ids"] = [item for item in row["citing_source_ids"] if item not in RESTRICTED_SOURCE_IDS]
        row["internal_reference_ids"] = [item for item in row.get("internal_reference_ids", []) if not any(item.startswith(f"IREF-{source_id}-") for source_id in RESTRICTED_SOURCE_IDS)]
        if not row["citing_source_ids"]:
            return False
    return True


def main() -> None:
    if len(sys.argv) != 4:
        raise SystemExit("usage: prepare_repository_seed.py SOURCE_OUTPUT_DIR DEST_OUTPUT_DIR SPINE_JSON")
    source = Path(sys.argv[1]).resolve()
    destination = Path(sys.argv[2]).resolve()
    spine_path = Path(sys.argv[3]).resolve()
    destination.mkdir(parents=True, exist_ok=True)

    filtered_jsonl = {
        "internal-source-registry.jsonl",
        "internal-passages.jsonl",
        "internal-inherited-references.jsonl",
        "node-internal-passage-mappings.jsonl",
        "inherited-reference-verification.jsonl",
    }
    copied_jsonl = {
        "extraction-errors.jsonl",
        "external-source-registry.jsonl",
        "node-external-discovery.jsonl",
        "node-external-reading-edges.jsonl",
        "node-external-coverage.jsonl",
    }
    for name in sorted(filtered_jsonl):
        rows = [row for row in read_jsonl(source / name) if allowed(row)]
        write_jsonl(destination / name, rows)
    for name in sorted(copied_jsonl):
        write_jsonl(destination / name, read_jsonl(source / name))

    for name in ("external-seed-summary.json",):
        payload = sanitize(json.loads((source / name).read_text(encoding="utf-8")))
        (destination / name).write_text(json.dumps(payload, indent=2), encoding="utf-8")

    sources = read_jsonl(destination / "internal-source-registry.jsonl")
    passages = read_jsonl(destination / "internal-passages.jsonl")
    references = read_jsonl(destination / "internal-inherited-references.jsonl")
    mappings = read_jsonl(destination / "node-internal-passage-mappings.jsonl")
    original_summary = json.loads((source / "internal-seed-summary.json").read_text(encoding="utf-8"))
    nodes = json.loads(spine_path.read_text(encoding="utf-8"))["nodes"]
    mappings_by_node = defaultdict(list)
    for mapping in mappings:
        mappings_by_node[mapping["node_id"]].append(mapping)
    coverage = []
    for node in nodes:
        rows = mappings_by_node[node["node_id"]]
        resolved = {item for row in rows for item in row.get("resolved_internal_reference_ids", [])}
        coverage.append({
            "node_id": node["node_id"],
            "title": node["title"],
            "priority_tier": node["priority_tier"],
            "review_stream": node["review_stream"],
            "candidate_passages": len(rows),
            "candidate_sources": len({row["source_id"] for row in rows}),
            "resolved_inherited_citations": len(resolved),
            "internal_seed_state": "candidate passage with resolved inherited citation" if resolved else "candidate passage; no resolved inherited citation",
            "human_review_status": "Not started",
        })
    write_jsonl(destination / "node-internal-coverage.jsonl", coverage)
    summary = {
        "version": "0.2-repository-safe-internal-pass",
        "generated_date": "2026-08-21",
        "node_count": len(nodes),
        "internal_source_records": len(sources),
        "available_internal_sources": sum(bool(row.get("available")) for row in sources),
        "extracted_internal_sources": sum(row.get("extraction_status") == "extracted" for row in sources),
        "restricted_sources_excluded_from_repository": sorted(RESTRICTED_SOURCE_IDS),
        "unavailable_sources": [row["source_id"] for row in sources if not row.get("available")],
        "passage_count": len(passages),
        "inherited_reference_occurrences": len(references),
        # INT-B03 has no inherited-reference rows, so the deduplicated count is unchanged.
        "approximate_unique_inherited_references": original_summary["approximate_unique_inherited_references"],
        "node_passage_mapping_count": len(mappings),
        "nodes_with_candidate_passages": len({row["node_id"] for row in mappings}),
        "nodes_with_resolved_inherited_citations": len({row["node_id"] for row in mappings if row.get("resolved_internal_reference_ids")}),
        "extraction_error_count": len(read_jsonl(destination / "extraction-errors.jsonl")),
        "claim_boundary": "All mappings remain machine-ranked review candidates. Restricted sources are excluded from the repository release. Inherited citations require external verification and node-specific appraisal before becoming evidence edges.",
    }
    (destination / "internal-seed-summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

    # Preserve the graph data used to regenerate reports without embedding machine-local paths.
    safe_spine = sanitize(json.loads(spine_path.read_text(encoding="utf-8")))
    (destination / "claim-graph-spine-data.json").write_text(
        json.dumps(safe_spine, indent=2),
        encoding="utf-8",
    )
    print(json.dumps({
        "sources": len(sources),
        "passages": len(passages),
        "mappings": len(mappings),
        "nodes_with_mappings": len({row["node_id"] for row in mappings}),
        "restricted_sources_excluded": sorted(RESTRICTED_SOURCE_IDS),
    }, indent=2))


if __name__ == "__main__":
    main()

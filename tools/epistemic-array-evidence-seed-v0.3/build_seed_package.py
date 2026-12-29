#!/usr/bin/env python3
"""Build Epistemic Array evidence seed v0.3 from the frozen v0.2 seed and approved overlay."""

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
BASE = MONOGRAPH / "epistemic-array-evidence-seed-v0.2" / "artifacts"
OVERLAY = MONOGRAPH / "ps3-natural-frame-methods-node-warrant-brittleness-integration-v0.1"
EDGE = MONOGRAPH / "ps3-natural-frame-methods-edge-warrant-integration-v0.1"
TYPED_EDGE = MONOGRAPH / "ps3-natural-frame-methods-typed-edge-integration-v0.1"
TRANCHE = MONOGRAPH / "ps3-natural-frame-methods-appraisal-tranche-01-v0.1"
PACKAGE = MONOGRAPH / "epistemic-array-evidence-seed-v0.3"
OUT = PACKAGE / "artifacts"
RELEASE = MONOGRAPH / "releases" / "epistemic-array-evidence-seed-v0.3.zip"
GENERATED_DATE = "2026-08-25"

PARENT_HASHES = {
    BASE / "manifest-v0.2.json": "83cd982202fd0fffbaf438b8c79ae27e580f2f84d63117ca5bb75e0aa799a3d7",
    OVERLAY / "manifest.json": "c802838df66d80ae6c498677df119ede03d37b725ab26cb41bdf40ce05a08bc0",
    OVERLAY / "integration.lock.json": "a475dbe62d7d4e6dca7d10036f2158178f70d1b52cd4c5090d78f125352be05e",
    EDGE / "edge-warrants.jsonl": "fa9a66eba67c8013d2dfb04007ed5e1b26abe3ad32aec06706fea41c1a9ab616",
    TYPED_EDGE / "typed-edges.jsonl": "5e5fea6198cae4e12c7e1b036b1852f7f77e19a422808c4c35cc1ac8de532588",
    TRANCHE / "manifest.json": "f2235197e5422fef28769dd0211cc01c177aacdacf409d75ea4f1cffbee9692a",
    TRANCHE / "source-candidates.jsonl": "cd936e74b41070169cde9f8fa6a061089660d8a5caf379713fe00670c6d94ed3",
    TRANCHE / "source-appraisals.jsonl": "47dab3071cd6f254f8e15b4ea4c582ba73904c049726fa0891d8b7149384b3e0",
}

BASE_EXCLUDES = {
    "manifest-v0.2.json",
    "epistemic-array-evidence-seed-v0.2.xlsx",
    "epistemic-array-import-v0.2.jsonl",
    "evidence-seed-methodology-v0.2.md",
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def write_jsonl(path: Path, rows: list[dict]) -> None:
    path.write_text("".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for row in rows), encoding="utf-8")


def require_parent_hashes() -> None:
    mismatches = [str(path) for path, expected in PARENT_HASHES.items() if not path.is_file() or sha256(path) != expected]
    if mismatches:
        raise RuntimeError(f"parent binding mismatch: {mismatches}")


def parent_bindings() -> list[dict]:
    return [
        {"path": str(path.relative_to(ROOT)), "sha256": expected}
        for path, expected in PARENT_HASHES.items()
    ]


def updated_brittleness() -> list[dict]:
    base_rows = read_jsonl(BASE / "node-brittleness.jsonl")
    overlays = {row["node_id"]: row for row in read_jsonl(OVERLAY / "node-brittleness-overlay.jsonl")}
    node_status = {row["node_id"]: row for row in read_jsonl(OVERLAY / "node-warrant-status.jsonl")}
    result = []
    for original in base_rows:
        row = dict(original)
        overlay = overlays.get(row["node_id"])
        if overlay:
            status = node_status[row["node_id"]]
            row.update(overlay["recalculated_components"])
            row.update({
                "base_seed_version": "v0.2",
                "base_brittleness_score": overlay["base_score"],
                "base_brittleness_band": overlay["base_band"],
                "brittleness_score": overlay["recalculated_score"],
                "brittleness_band": overlay["recalculated_band"],
                "brittleness_overlay_id": overlay["overlay_id"],
                "accepted_internal_anchor_count": 1 if row["node_id"] == "REF-3" else 0,
                "appraised_source_count": overlay["evidence_inputs"]["appraised_source_count"],
                "edge_warrant_count": overlay["evidence_inputs"]["warranted_edge_count"],
                "bounded_method_warrant_count": overlay["evidence_inputs"]["bounded_method_warrant_count"],
                "boundary_relation_warrant_count": overlay["evidence_inputs"]["boundary_relation_warrant_count"],
                "appraisal_gate": "BOUNDED — 6 full-text appraisals and 8 exact relation warrants; full claim and node warrants withheld",
                "warrant_status": "NO_NODE_WARRANT",
                "recommended_next_action": status["remaining_gap"],
                "interpretation_boundary": overlay["interpretation_boundary"],
                "fault_status": status["fault_status"],
            })
            row["evidence_stage"] = status["evidence_stage_after"]
        result.append(row)
    return result


def updated_external_coverage() -> list[dict]:
    overlays = {row["node_id"]: row for row in read_jsonl(OVERLAY / "node-brittleness-overlay.jsonl")}
    node_status = {row["node_id"]: row for row in read_jsonl(OVERLAY / "node-warrant-status.jsonl")}
    result = []
    for original in read_jsonl(BASE / "node-external-coverage.jsonl"):
        row = dict(original)
        overlay = overlays.get(row["node_id"])
        if overlay:
            status = node_status[row["node_id"]]
            row.update({
                "appraised_sources": 6,
                "warranted_edges": 8,
                "bounded_method_warrants": 5,
                "boundary_relation_warrants": 3,
                "full_claim_warrants": 0,
                "node_warrant_granted": False,
                "brittleness_state": "Medium: bounded method and boundary relations appraised; citation-resolution gap remains",
                "array_status": "Critically appraised in bounded methods tranche; full claim and node warrants withheld",
                "brittleness_overlay_id": overlay["overlay_id"],
                "fault_status": status["fault_status"],
            })
        result.append(row)
    return result


def build_import(brittleness: list[dict]) -> list[dict]:
    brittle_by_id = {row["node_id"]: row for row in brittleness}
    records = []
    for record in read_jsonl(BASE / "epistemic-array-import-v0.2.jsonl"):
        if record["record_type"] == "protocol":
            continue
        if record["record_type"] == "node_brittleness":
            record = dict(record)
            record["payload"] = brittle_by_id[record["record_id"]]
        records.append(record)

    additions = [
        ("methods_source_candidate", OUT / "methods-source-candidates.jsonl", "candidate_id"),
        ("source_appraisal", OUT / "source-appraisals.jsonl", "appraisal_id"),
        ("typed_external_edge", OUT / "appraised-typed-edges.jsonl", "edge_id"),
        ("external_edge_warrant", OUT / "appraised-edge-warrants.jsonl", "warrant_id"),
        ("claim_warrant_status", OUT / "claim-warrant-status.jsonl", "claim_id"),
        ("node_warrant_status", OUT / "node-warrant-status.jsonl", "node_id"),
        ("brittleness_overlay", OUT / "overlay-changes.jsonl", "overlay_id"),
        ("internal_anchor_adjudication", OUT / "appraised-internal-anchors.jsonl", "node_id"),
    ]
    for record_type, path, id_key in additions:
        for row in read_jsonl(path):
            records.append({"record_type": record_type, "record_id": row[id_key], "payload": row})
    records.append({
        "record_type": "protocol",
        "record_id": "EA-SEED-V0.3-PROTOCOL",
        "payload": {
            "version": "0.3",
            "generated_date": GENERATED_DATE,
            "parent_seed": "v0.2",
            "claim_boundary": "Six full-text appraisals and eight exact relation warrants are integrated. Five full claims and both affected nodes remain unwarranted; no natural-frame empirical result exists.",
            "fault_status": "OPEN_BLOCKING",
            "next_gate": "SELECT_NEXT_CRITICAL_BAND_BRITTLE_NODE_SLICE",
        },
    })
    return records


def write_methodology(brittleness: list[dict]) -> None:
    bands = Counter(row["brittleness_band"] for row in brittleness)
    text = f"""# Epistemic Array Evidence Seed v0.3 — Methodology and Delta Report

Generated {GENERATED_DATE}.

## Outcome

Version 0.3 is a provenance-bound rebuild of the frozen v0.2 evidence seed. It preserves the 174-node claim graph, internal corpus extraction, inherited citations, external discovery registry, and base review queue. It then integrates only the accepted PS-3 / REF-3 methods overlay.

## Integrated overlay

- 8 methods-source candidates, including 6 complete full-text appraisals and 2 preserved incomplete items
- 8 exact relation warrants: 5 bounded method warrants and 3 non-positive boundary warrants
- 5 full-claim warrants withheld
- 2 node warrants withheld
- PS-3 brittleness: 62 High → 25 Medium
- REF-3 brittleness: 65 High → 25 Medium
- REF-3 exact internal anchor accepted at lines 73–88 of the frozen method addendum

The recalculated bands are: Critical {bands['Critical']}; High {bands['High']}; Medium {bands['Medium']}; Low {bands['Low']}.

## Scoring rule

The eight component values remain the v0.2 evidence-chain incompleteness model. For PS-3 and REF-3, the accepted overlay supplies the adjudicated component values; raw v0.2 discovery-candidate counts remain visible and unchanged for provenance. The workbook score is the sum of those component values. Brittleness is not truth, construct validity, empirical support, or node warrant.

## Authority boundary

The relation warrants apply only to their exact typed relations. Five permit bounded positive method support; three are limiting boundary relations and do not count as positive support. No full claim warrant, node warrant, natural-frame empirical result, fault closure, publication authority, or external-validity claim is created.

## Remaining gate

`PS3-FINDING-NATURAL-FRAME-07` remains `OPEN_BLOCKING`. With v0.3 rebuilt, the next bounded action is to select the next Critical-band brittle-node slice while preserving the same claim-by-claim review protocol.
"""
    (OUT / "evidence-seed-methodology-v0.3.md").write_text(text, encoding="utf-8")


def write_package_readme() -> None:
    text = """# Epistemic Array Evidence Seed v0.3

This is the current working evidence seed for the Structural Observability research monograph. It rebuilds the frozen v0.2 seed from the approved PS-3 / REF-3 overlay without rewriting the v0.2 package.

## What changed

- six complete primary-source appraisals are now represented;
- eight exact relation warrants are integrated, split into five bounded method warrants and three non-positive boundary warrants;
- all five reviewed full claims and both affected nodes remain unwarranted;
- PS-3 and REF-3 each move to a brittleness score of 25 (`Medium`);
- the natural-frame fault remains open and blocking.

## Start here

1. Open `artifacts/epistemic-array-evidence-seed-v0.3.xlsx`.
2. Read `Overlay Changes`, `Appraised Sources`, and `Edge Warrants` before interpreting the two score changes.
3. Use `Claim Status` and `Node Status` to see what was explicitly withheld.
4. Return to `Node Brittleness` to select the next Critical-band slice.

The workbook and machine import are review substrates, not scientific authority. The frozen v0.2 package remains the base lineage record.
"""
    PACKAGE.mkdir(parents=True, exist_ok=True)
    (PACKAGE / "README.md").write_text(text, encoding="utf-8")


def prepare() -> None:
    require_parent_hashes()
    OUT.mkdir(parents=True, exist_ok=True)
    base_manifest = json.loads((BASE / "manifest-v0.2.json").read_text(encoding="utf-8"))
    for item in base_manifest["files"]:
        name = item["file"]
        if name in BASE_EXCLUDES:
            continue
        source = BASE / name
        if sha256(source) != item["sha256"]:
            raise RuntimeError(f"frozen v0.2 artifact hash mismatch: {name}")
        shutil.copyfile(source, OUT / name)

    source_copies = {
        TRANCHE / "source-candidates.jsonl": OUT / "methods-source-candidates.jsonl",
        TRANCHE / "source-appraisals.jsonl": OUT / "source-appraisals.jsonl",
        TRANCHE / "bibliography.bib": OUT / "appraised-methods-bibliography.bib",
        TYPED_EDGE / "typed-edges.jsonl": OUT / "appraised-typed-edges.jsonl",
        EDGE / "edge-warrants.jsonl": OUT / "appraised-edge-warrants.jsonl",
        OVERLAY / "claim-warrant-status.jsonl": OUT / "claim-warrant-status.jsonl",
        OVERLAY / "node-warrant-status.jsonl": OUT / "node-warrant-status.jsonl",
        OVERLAY / "node-brittleness-overlay.jsonl": OUT / "overlay-changes.jsonl",
    }
    for source, destination in source_copies.items():
        shutil.copyfile(source, destination)
    anchor = json.loads((OVERLAY / "ref3-internal-anchor-adjudication.json").read_text(encoding="utf-8"))
    write_jsonl(OUT / "appraised-internal-anchors.jsonl", [anchor])

    brittleness = updated_brittleness()
    write_jsonl(OUT / "node-brittleness.jsonl", brittleness)
    write_jsonl(OUT / "node-external-coverage.jsonl", updated_external_coverage())
    write_jsonl(OUT / "epistemic-array-import-v0.3.jsonl", build_import(brittleness))
    write_methodology(brittleness)
    state = {
        "artifact": "epistemic-array-evidence-seed-state-v0.3",
        "generated_date": GENERATED_DATE,
        "status": "REBUILT_FROM_APPROVED_OVERLAY",
        "base_seed_version": "v0.2",
        "nodes": 174,
        "full_text_appraised_sources": 6,
        "incomplete_source_items": 2,
        "edge_warrants": 8,
        "bounded_method_warrants": 5,
        "non_positive_boundary_warrants": 3,
        "full_claim_warrants": 0,
        "node_warrants": 0,
        "brittleness_recalculations": 2,
        "fault_status": "OPEN_BLOCKING",
        "authority_boundary": {
            "base_seed_modified": False,
            "claim_graph_modified": False,
            "scientific_result_created": False,
            "fault_closed": False,
            "publication_authorized": False,
        },
        "next_gate": "SELECT_NEXT_CRITICAL_BAND_BRITTLE_NODE_SLICE",
        "parent_bindings": parent_bindings(),
    }
    (OUT / "seed-state-v0.3.json").write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
    write_package_readme()
    print(json.dumps({"prepared": str(OUT), "nodes": len(brittleness)}, indent=2))


def finalize() -> None:
    require_parent_hashes()
    workbook = OUT / "epistemic-array-evidence-seed-v0.3.xlsx"
    if not workbook.is_file():
        raise RuntimeError(f"workbook missing: {workbook}")
    files = []
    for path in sorted(OUT.iterdir()):
        if not path.is_file() or path.name in {"manifest-v0.3.json", "seed.lock.json"}:
            continue
        files.append({"file": path.name, "bytes": path.stat().st_size, "sha256": sha256(path)})
    brittleness = read_jsonl(OUT / "node-brittleness.jsonl")
    bands = Counter(row["brittleness_band"] for row in brittleness)
    counts = {
        "nodes": 174,
        "internal_sources": 48,
        "internal_passages": 3031,
        "node_internal_mappings": 1382,
        "inherited_reference_occurrences": 825,
        "inherited_reference_groups": 601,
        "base_external_source_candidates": 1445,
        "base_external_reading_edges": 1810,
        "methods_source_candidates": 8,
        "full_text_appraised_sources": 6,
        "incomplete_source_items": 2,
        "typed_appraised_edges": 8,
        "edge_warrants": 8,
        "bounded_method_warrants": 5,
        "non_positive_boundary_warrants": 3,
        "full_claim_warrants": 0,
        "node_warrants": 0,
        "brittleness_recalculations": 2,
        "brittleness_bands": dict(sorted(bands.items())),
    }
    manifest = {
        "package": "epistemic-array-evidence-seed-v0.3",
        "generated_date": GENERATED_DATE,
        "status": "REBUILT_FROM_APPROVED_OVERLAY",
        "parent_bindings": parent_bindings(),
        "counts": counts,
        "claim_boundary": "Eight exact relation warrants are integrated, but five full claims and both affected nodes remain unwarranted. No natural-frame empirical result, fault closure, or publication authority is created.",
        "fault_status": "OPEN_BLOCKING",
        "next_gate": "SELECT_NEXT_CRITICAL_BAND_BRITTLE_NODE_SLICE",
        "files": files,
    }
    manifest_path = OUT / "manifest-v0.3.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    lock = {
        "artifact": "epistemic-array-evidence-seed-lock-v0.3",
        "locked_date": GENERATED_DATE,
        "manifest_sha256": sha256(manifest_path),
        "parent_bindings": parent_bindings(),
        "artifact_hashes": {item["file"]: item["sha256"] for item in files},
        "base_seed_modified": False,
        "claim_graph_modified": False,
        "full_claim_warrant_count": 0,
        "node_warrant_count": 0,
        "fault_status": "OPEN_BLOCKING",
        "next_gate": "SELECT_NEXT_CRITICAL_BAND_BRITTLE_NODE_SLICE",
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

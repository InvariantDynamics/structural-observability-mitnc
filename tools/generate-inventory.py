#!/usr/bin/env python3
"""
Generate corpus inventory and .org site library catalog for the Structural Observability repo.

Usage:
  python3 tools/generate-inventory.py
  python3 tools/generate-inventory.py --write-library-catalog
  python3 tools/generate-inventory.py --write-library-catalog --skip-corpus-inventory
  python3 tools/generate-inventory.py --write-corpus-map
"""

from __future__ import annotations

import argparse
import csv
import io
import subprocess
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Sequence, Tuple


@dataclass(frozen=True)
class ClassifiedFile:
    path: str
    layer: str
    status: str
    notes: str


@dataclass(frozen=True)
class LibraryEntry:
    path: str
    collection: str
    resource: str
    maturity: str
    ip_flag: str
    access_tier: str
    controls: str
    notes: str


LAYER_ORDER = [
    "Layer 1 — Foundational Theory",
    "Layer 2 — Philosophy & Genealogy",
    "Layer 3 — Frameworks & Models (Applied)",
    "Layer 4 — Experiments & Computational Validation",
    "Layer 5 — Translation, Ops, Distribution",
    "Archive / Reference / Originals",
]

LIBRARY_EXTENSIONS = {
    ".md",
    ".pdf",
    ".tex",
    ".bib",
    ".ipynb",
    ".py",
    ".png",
    ".jpg",
    ".jpeg",
    ".svg",
    ".html",
    ".zip",
    ".doc",
    ".docx",
    ".pages",
    ".rtf",
    ".json",
}

LIBRARY_EXCLUDED_PREFIXES = (
    ".github/",
    ".versions/",
    "inventory/",
    "meta/decisions/",
    "tools/",
    "templates/",
    "ops/",
    "software/",
    "framework/",
    "observability/",
    "exploratory/",
    "latex_working/",
)

LIBRARY_ROOT_EXCLUSIONS = {
    "README.md",
    "CODEX.md",
    "CONTEXT.md",
    "PROJECTS.md",
    "ROLLBACK_AUDIT.md",
    "repo-tree.txt",
    "repotree.txt",
}

LIBRARY_COLLECTION_ORDER = [
    "Structural Observability",
    "Perceptual Shadows",
    "Decision String Theory",
    "Decision Geometry / IFM",
    "Historiography & Antipatterns",
    "Experiments & Computational",
    "Working Notes",
    "Visual Assets",
    "Reference Corpus",
    "Archive / Originals",
    "General Corpus",
]

ACCESS_ORDER = [
    "public_candidate",
    "collaborator_only",
    "restricted_collaborators",
]

ACCESS_CONTROL_MAP = {
    "public_candidate": "Public pages with attribution metadata and canonical URLs",
    "collaborator_only": "Authenticated workspace, no indexing, role-based access group",
    "restricted_collaborators": "Private storage, signed URLs, MFA, and download audit logs",
}


def git_ls_files() -> List[str]:
    r = subprocess.run(
        ["git", "-c", "core.quotePath=false", "ls-files"],
        check=True,
        capture_output=True,
        text=True,
    )
    return [line.strip() for line in r.stdout.splitlines() if line.strip()]


def classify(path: str) -> Tuple[str, str, str]:
    """
    Return (layer, status, notes).
    status: canonical | supporting | utility | archive
    """
    p = path.replace("\\", "/")

    # Hard archive buckets
    if p.startswith("archive/") or p.startswith("docs/archive/") or p.startswith("originals/"):
        return ("Archive / Reference / Originals", "archive", "Archived / original source material")
    if p.startswith("ARCHIVED-"):
        return ("Archive / Reference / Originals", "archive", "Archived bundle stub")

    if p.startswith("docs/reference/") or p.startswith("bibliography/") or p.startswith("controls/"):
        return ("Archive / Reference / Originals", "supporting", "Reference / bibliography / controls")

    # Experiments
    if p.startswith("experiments/"):
        return ("Layer 4 — Experiments & Computational Validation", "canonical", "Experimental suite / notebooks / src")

    # Projects (scoped sub-repos inside monorepo)
    if p.startswith("projects/decision-geometry-framework/"):
        return ("Layer 3 — Frameworks & Models (Applied)", "canonical", "DGF is the forward framework (ex-IFM)")
    if p.startswith("projects/perceptual-shadows/"):
        return ("Layer 1 — Foundational Theory", "canonical", "Perceptual Shadows project nucleus")
    if p.startswith("projects/structural-observability-theory/"):
        return ("Layer 1 — Foundational Theory", "supporting", "Theory project scaffold (ensure single spine later)")
    if p.startswith("projects/experiments/"):
        return ("Layer 4 — Experiments & Computational Validation", "supporting", "Experimental project notes/inbox")
    if p.startswith("projects/historiography/"):
        return ("Layer 2 — Philosophy & Genealogy", "supporting", "Historiography project scaffold")
    if p.startswith("projects/ops/"):
        return ("Layer 5 — Translation, Ops, Distribution", "utility", "Ops project scaffold")

    # Docs/frameworks are applied unless clearly theory
    if p.startswith("docs/frameworks/"):
        return ("Layer 3 — Frameworks & Models (Applied)", "canonical", "Framework package (migrate IFM naming -> DGF)")

    # Docs/papers – classify by subfolder
    if p.startswith("docs/papers/"):
        if "/perceptual-shadows" in p or p.endswith("perceptual_shadows.pdf") or "/theory/" in p:
            return ("Layer 1 — Foundational Theory", "canonical", "Paper / theory / PS nucleus")
        if "/decision-string-theory/" in p or "/decision-strings/" in p or "/structural-observability/" in p:
            return ("Layer 1 — Foundational Theory", "supporting", "Core theory line (likely consolidates into spine)")
        if "/ifm/" in p or "/integrated-forces-model/" in p:
            return ("Layer 3 — Frameworks & Models (Applied)", "supporting", "IFM-era material (content retained; name deprecated)")
        if "/concepts/" in p or "/lemmas/" in p:
            return ("Layer 1 — Foundational Theory", "supporting", "Concept/lemma staging")
        if "/bibliography/" in p:
            return ("Archive / Reference / Originals", "supporting", "Paper bibliography")
        # default papers bucket
        return ("Layer 1 — Foundational Theory", "supporting", "Paper staging (review classification)")

    # Antipatterns and case studies
    if p.startswith("antipatterns/"):
        return ("Layer 2 — Philosophy & Genealogy", "supporting", "Failure modes / patterns / case studies")

    # Meta decisions
    if p.startswith("meta/decisions/"):
        return ("Layer 5 — Translation, Ops, Distribution", "utility", "Governance decisions for the repo")

    # Ops/tools/software/framework folders
    if p.startswith("tools/") or p.startswith("ops/") or p.startswith("software/") or p.startswith("framework/") or p.startswith("observability/") or p.startswith("exploratory/") or p.startswith("latex_working/"):
        return ("Layer 5 — Translation, Ops, Distribution", "utility", "Operational scaffolding")

    # Assets
    if p.startswith("assets/") or p.startswith("docs/_assets/"):
        return ("Layer 5 — Translation, Ops, Distribution", "utility", "Assets (diagrams/images)")

    # Top-level governance docs
    if p in {"CODEX.md", "CONTEXT.md", "PROJECTS.md", "ROLLBACK_AUDIT.md"}:
        return ("Layer 5 — Translation, Ops, Distribution", "utility", "Repo governance / meta")

    if p == "README.md" or p.startswith("docs/README.md"):
        return ("Layer 5 — Translation, Ops, Distribution", "utility", "Readme / navigation")

    # Default
    return ("Layer 5 — Translation, Ops, Distribution", "utility", "Unclassified default")


def generate_inventory_md(classified: List[ClassifiedFile]) -> str:
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines: List[str] = []
    lines.append("# Corpus Inventory")
    lines.append("")
    lines.append(f"_Generated: {now}_")
    lines.append("")
    lines.append("This file is the authoritative index of artifacts in the repository, grouped by corpus layer.")
    lines.append("It is intentionally mechanical: it reflects what exists today, not what we wish existed.")
    lines.append("")
    lines.append("Status meanings:")
    lines.append("- **canonical**: upstream authority for its layer")
    lines.append("- **supporting**: legitimate but not the spine")
    lines.append("- **utility**: operational/helper artifact")
    lines.append("- **archive**: preserved, non-authoritative")
    lines.append("")

    by_layer = {layer: [] for layer in LAYER_ORDER}
    for cf in classified:
        by_layer.setdefault(cf.layer, []).append(cf)

    for layer in LAYER_ORDER:
        items = by_layer.get(layer, [])
        if not items:
            continue
        items = sorted(items, key=lambda x: x.path)
        lines.append(f"## {layer}")
        lines.append("")
        lines.append("| Path | Status | Notes |")
        lines.append("|---|---:|---|")
        for it in items:
            lines.append(f"| `{it.path}` | **{it.status}** | {it.notes} |")
        lines.append("")

    return "\n".join(lines)


def corpus_map_md() -> str:
    return """# Structural Observability Corpus Map v1.0

This document is the naming and layering authority for the repository.

## Canonical Layers (Upstream -> Downstream)

### Layer 1 — Foundational Theory
Defines structure, observability, projection, constraint, and core claims.

Rules:
- No experiments define theory
- Minimal operational guidance
- Must not cite Layer 4 or 5

### Layer 2 — Philosophy & Genealogy
Explains why the theory exists: intellectual lineage, historiography, failure genealogies.

Rules:
- May cite Layer 1
- Must not cite Layer 4 or 5

### Layer 3 — Frameworks & Models (Applied)
Reusable applied constructs derived from theory (e.g., Decision Geometry Framework).

Rules:
- May cite Layers 1-2
- May cite Layer 4 only as illustration

Naming lock:
- IFM is deprecated as a primary name
- DGF is the forward name

### Layer 4 — Experiments & Computational Validation
Simulation and empirical scaffolding: notebooks, code, surfaces, cartography.

Rules:
- May cite Layers 1-3
- Must not be cited by Layers 1-2

### Layer 5 — Translation, Ops, Distribution
Executive decks, articles, talks, repo governance, operational scaffolds.

Rules:
- May cite Layers 1-4
- Must never be cited upstream

## Active vs Archive
- `archive/`, `docs/archive/`, and `originals/` are non-authoritative by default.
"""


def is_library_candidate(path: str) -> bool:
    p = path.replace("\\", "/")
    if Path(p).name.startswith("."):
        return False
    if p in LIBRARY_ROOT_EXCLUSIONS:
        return False
    if p.startswith(LIBRARY_EXCLUDED_PREFIXES):
        return False

    in_content_zone = (
        p.startswith("docs/")
        or p.startswith("projects/")
        or p.startswith("originals/")
        or p.startswith("archive/")
        or p.startswith("ARCHIVED-")
        or p.startswith("assets/")
        or p.startswith("experiments/")
        or p.startswith("antipatterns/")
        or p.startswith("meta-historiography/")
        or p.startswith("bibliography/")
        or p.startswith("controls/")
        or p == "structural_observability_research_assessment_and_strategic_guidance.md"
    )
    if not in_content_zone:
        return False

    ext = Path(p).suffix.lower()
    if ext and ext not in LIBRARY_EXTENSIONS:
        return False
    return True


def library_collection(path: str) -> str:
    p = path.replace("\\", "/")
    if p.startswith("docs/papers/structural-observability/") or p.startswith("projects/structural-observability-theory/") or p == "docs/papers/structural_observability_theory.md":
        return "Structural Observability"
    if p.startswith("docs/papers/perceptual-shadows/") or p.startswith("projects/perceptual-shadows/"):
        return "Perceptual Shadows"
    if "/decision-string-theory/" in p or "/decision-strings/" in p:
        return "Decision String Theory"
    if p.startswith("docs/frameworks/") or p.startswith("projects/decision-geometry-framework/"):
        return "Decision Geometry / IFM"
    if "/ifm/" in p or "/integrated-forces-model/" in p:
        return "Decision Geometry / IFM"
    if p.startswith("antipatterns/") or p.startswith("meta-historiography/") or p.startswith("projects/historiography/"):
        return "Historiography & Antipatterns"
    if p.startswith("experiments/") or p.startswith("projects/experiments/"):
        return "Experiments & Computational"
    if p.startswith("docs/notes/"):
        return "Working Notes"
    if p.startswith("assets/") or p.startswith("docs/_assets/"):
        return "Visual Assets"
    if p.startswith("docs/reference/") or p.startswith("bibliography/") or p.startswith("controls/"):
        return "Reference Corpus"
    if p.startswith("originals/") or p.startswith("archive/") or p.startswith("ARCHIVED-") or p.startswith("docs/archive/"):
        return "Archive / Originals"
    return "General Corpus"


def resource_kind(path: str) -> str:
    p = path.replace("\\", "/")
    ext = Path(p).suffix.lower()

    if ext in {".md", ".rtf", ".doc", ".docx", ".pages"}:
        if Path(p).name.lower() == "readme.md":
            return "readme"
        return "manuscript"
    if ext == ".pdf":
        return "paper-pdf"
    if ext == ".tex":
        return "latex-source"
    if ext == ".bib":
        return "bibliography"
    if ext == ".ipynb":
        return "notebook"
    if ext == ".py":
        return "source-code"
    if ext in {".png", ".jpg", ".jpeg", ".svg"}:
        return "image"
    if ext == ".html":
        return "interactive-asset"
    if ext == ".zip":
        return "release-bundle"
    if ext == ".json":
        return "config"
    return "resource"


def maturity_level(path: str) -> str:
    p = path.replace("\\", "/")
    l = p.lower()
    if (
        "/inbox/" in l
        or "draft" in l
        or "working memo" in l
        or "_v0" in l
        or "template" in l
        or "patched" in l
        or "iteration" in l
    ):
        return "draft"
    if p.startswith("archive/") or p.startswith("ARCHIVED-") or p.startswith("docs/archive/") or p.startswith("originals/"):
        return "archived"
    if "/releases/" in l:
        return "release"
    return "active"


def classify_ip_and_access(path: str, collection: str, resource: str, maturity: str) -> Tuple[str, str, str, str]:
    p = path.replace("\\", "/")
    l = p.lower()

    if collection == "Reference Corpus":
        return (
            "third-party-rights",
            "collaborator_only",
            ACCESS_CONTROL_MAP["collaborator_only"],
            "Reference artifact; verify redistribution rights first.",
        )

    if p.startswith("originals/") or p.startswith("archive/") or p.startswith("ARCHIVED-") or p.startswith("docs/archive/"):
        return (
            "author-ip",
            "restricted_collaborators",
            ACCESS_CONTROL_MAP["restricted_collaborators"],
            "Original or archived source material.",
        )

    if any(term in l for term in ("finops", "master-plan", "maturity-scorecard", "policy-suite", "software spend")):
        return (
            "author-ip",
            "restricted_collaborators",
            ACCESS_CONTROL_MAP["restricted_collaborators"],
            "Potentially business-sensitive planning content.",
        )

    if maturity == "draft":
        return (
            "author-ip",
            "restricted_collaborators",
            ACCESS_CONTROL_MAP["restricted_collaborators"],
            "Unpublished draft/workshop content.",
        )

    if resource in {"notebook", "source-code", "release-bundle", "latex-source", "config"}:
        return (
            "author-ip",
            "restricted_collaborators",
            ACCESS_CONTROL_MAP["restricted_collaborators"],
            "Source artifact or bundle; keep restricted by default.",
        )

    if collection == "Visual Assets":
        return (
            "author-ip",
            "collaborator_only",
            ACCESS_CONTROL_MAP["collaborator_only"],
            "Visual asset ownership/licensing should be verified.",
        )

    if Path(p).name.lower() == "readme.md":
        return (
            "none",
            "public_candidate",
            ACCESS_CONTROL_MAP["public_candidate"],
            "Navigation content.",
        )

    if resource in {"manuscript", "paper-pdf"} and collection in {
        "Structural Observability",
        "Perceptual Shadows",
        "Decision String Theory",
        "Decision Geometry / IFM",
        "Historiography & Antipatterns",
    }:
        return (
            "author-ip",
            "public_candidate",
            ACCESS_CONTROL_MAP["public_candidate"],
            "Primary manuscript candidate for public library publication.",
        )

    return (
        "author-ip",
        "collaborator_only",
        ACCESS_CONTROL_MAP["collaborator_only"],
        "Authored artifact; protect until explicitly approved for public release.",
    )


def mirror_note(path: str, all_files: Sequence[str]) -> str:
    file_set = set(all_files)
    p = path.replace("\\", "/")
    if p.startswith("projects/perceptual-shadows/papers/"):
        suffix = p.removeprefix("projects/perceptual-shadows/papers/")
        mirror = f"docs/papers/perceptual-shadows/{suffix}"
        if mirror in file_set:
            return f"Mirrors `{mirror}`; prefer docs path for site indexing."
    if p.startswith("docs/papers/perceptual-shadows/"):
        suffix = p.removeprefix("docs/papers/perceptual-shadows/")
        mirror = f"projects/perceptual-shadows/papers/{suffix}"
        if mirror in file_set:
            return f"Canonical docs copy; duplicate exists at `{mirror}`."
    return ""


def build_library_entries(files: Sequence[str]) -> List[LibraryEntry]:
    entries: List[LibraryEntry] = []
    for path in sorted(files):
        if not is_library_candidate(path):
            continue

        collection = library_collection(path)
        resource = resource_kind(path)
        maturity = maturity_level(path)
        ip_flag, access_tier, controls, notes = classify_ip_and_access(path, collection, resource, maturity)
        duplicate = mirror_note(path, files)
        if duplicate:
            notes = f"{notes} {duplicate}"

        entries.append(
            LibraryEntry(
                path=path,
                collection=collection,
                resource=resource,
                maturity=maturity,
                ip_flag=ip_flag,
                access_tier=access_tier,
                controls=controls,
                notes=notes,
            )
        )
    return entries


def generate_library_catalog_md(entries: Sequence[LibraryEntry], total_files: int) -> str:
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines: List[str] = []
    lines.append("# .org Site Library Catalog")
    lines.append("")
    lines.append(f"_Generated: {now}_")
    lines.append("")
    lines.append("This inventory is scoped to writing and supporting resources that may be included in the `.org` site library.")
    lines.append("Potential IP and rights-sensitive content is explicitly flagged with recommended access controls.")
    lines.append("")

    access_counts = Counter(e.access_tier for e in entries)
    ip_counts = Counter(e.ip_flag for e in entries)
    collection_counts = Counter(e.collection for e in entries)

    lines.append("## Summary")
    lines.append("")
    lines.append(f"- Repository files scanned: **{total_files}**")
    lines.append(f"- Library candidates cataloged: **{len(entries)}**")
    for access in ACCESS_ORDER:
        if access in access_counts:
            lines.append(f"- `{access}`: **{access_counts[access]}**")
    for ip in sorted(ip_counts):
        lines.append(f"- IP flag `{ip}`: **{ip_counts[ip]}**")
    lines.append("")

    lines.append("## Access Tier Definitions")
    lines.append("")
    lines.append("- `public_candidate`: content can be published openly after normal editorial review.")
    lines.append("- `collaborator_only`: requires authenticated collaborator access; not indexed publicly.")
    lines.append("- `restricted_collaborators`: high-sensitivity IP; restrict to named collaborators only.")
    lines.append("")

    by_collection: Dict[str, List[LibraryEntry]] = defaultdict(list)
    for entry in entries:
        by_collection[entry.collection].append(entry)

    ordered_collections = [c for c in LIBRARY_COLLECTION_ORDER if c in by_collection]
    for coll in sorted(by_collection):
        if coll not in ordered_collections:
            ordered_collections.append(coll)

    lines.append("## Collections")
    lines.append("")
    for coll in ordered_collections:
        count = collection_counts[coll]
        lines.append(f"### {coll} ({count})")
        lines.append("")
        lines.append("| Path | Resource | Maturity | IP Flag | Access Tier | Controls | Notes |")
        lines.append("|---|---|---|---|---|---|---|")
        for item in sorted(by_collection[coll], key=lambda x: x.path):
            lines.append(
                f"| `{item.path}` | `{item.resource}` | `{item.maturity}` | `{item.ip_flag}` | "
                f"`{item.access_tier}` | {item.controls} | {item.notes} |"
            )
        lines.append("")

    return "\n".join(lines)


def generate_library_catalog_csv(entries: Sequence[LibraryEntry]) -> str:
    stream = io.StringIO()
    writer = csv.writer(stream)
    writer.writerow(["path", "collection", "resource", "maturity", "ip_flag", "access_tier", "controls", "notes"])
    for item in entries:
        writer.writerow(
            [
                item.path,
                item.collection,
                item.resource,
                item.maturity,
                item.ip_flag,
                item.access_tier,
                item.controls,
                item.notes,
            ]
        )
    return stream.getvalue()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write-corpus-map", action="store_true", help="Write meta/corpus-map.md if missing")
    ap.add_argument(
        "--write-library-catalog",
        action="store_true",
        help="Write inventory/site-library-catalog.md and inventory/site-library-catalog.csv",
    )
    ap.add_argument(
        "--skip-corpus-inventory",
        action="store_true",
        help="Skip writing inventory/corpus-inventory.md",
    )
    args = ap.parse_args()

    files = git_ls_files()
    classified: List[ClassifiedFile] = []
    for f in files:
        layer, status, notes = classify(f)
        classified.append(ClassifiedFile(path=f, layer=layer, status=status, notes=notes))

    if not args.skip_corpus_inventory:
        out_dir = Path("inventory")
        out_dir.mkdir(parents=True, exist_ok=True)
        inv_path = out_dir / "corpus-inventory.md"
        inv_path.write_text(generate_inventory_md(classified), encoding="utf-8")
        print(f"Wrote {inv_path}")

    if args.write_corpus_map:
        meta_dir = Path("meta")
        meta_dir.mkdir(parents=True, exist_ok=True)
        cm_path = meta_dir / "corpus-map.md"
        if not cm_path.exists():
            cm_path.write_text(corpus_map_md(), encoding="utf-8")
            print(f"Wrote {cm_path}")
        else:
            print(f"Skipped {cm_path} (already exists)")

    if args.write_library_catalog:
        out_dir = Path("inventory")
        out_dir.mkdir(parents=True, exist_ok=True)
        library_entries = build_library_entries(files)
        md_path = out_dir / "site-library-catalog.md"
        csv_path = out_dir / "site-library-catalog.csv"
        md_path.write_text(generate_library_catalog_md(library_entries, total_files=len(files)), encoding="utf-8")
        csv_path.write_text(generate_library_catalog_csv(library_entries), encoding="utf-8")
        print(f"Wrote {md_path}")
        print(f"Wrote {csv_path}")


if __name__ == "__main__":
    main()

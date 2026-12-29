#!/usr/bin/env python3
"""Build passage-level internal evidence and inherited-citation seeds.

This is deliberately conservative. Similarity creates review candidates, not
scientific support. Every output record retains its source locator, extraction
method, candidate score, citation markers, and review state.
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import os
import re
from datetime import date
import statistics
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

from docx import Document
from pypdf import PdfReader


ROOT = Path(os.environ.get("EA_ROOT", Path.cwd()))
WORK = Path(os.environ.get("EA_WORK", ROOT / "work/epistemic-array-evidence-seed-v0.2"))
OUT = Path(os.environ.get("EA_OUT", ROOT / "outputs/epistemic-array-evidence-seed-v0.2"))
CATALOG_ROOT = Path(os.environ.get(
    "EA_CATALOG_ROOT",
    ROOT / "corpus/major-academic-scientific-works",
))
CATALOG_PATH = CATALOG_ROOT / "catalog/catalog.json"
SPINE_PATH = Path(os.environ.get("EA_SPINE", ROOT / "work/bibliographic-spine-v0.1/spine-data.json"))
ICLOUD = Path(os.environ.get("EA_ICLOUD_ROOT", ROOT / "corpus/internal-papers"))


SOURCE_ALIASES = {
    "P01": "SRC-018",
    "P02": "SRC-004",
    "P03": "SRC-002",
    "P07": "SRC-003",
    "P10": "SRC-005",
    "B02": "SRC-007",
}


EXTRA_SOURCES = [
    {
        "source_id": "SRC-001",
        "title": "The Quantified Fog: An Information-Theoretic Primer for Structural Observability",
        "status": "Internal paper",
        "evidence_class": "Theoretical and information-theoretic framing; not empirical validation",
        "path": ICLOUD / "The Quantified Fog_ An Information-Theoretic Primer for Structural Observability.md",
    },
    {
        "source_id": "SRC-006",
        "title": "Post-Sacrificial Systems and the Crisis of Navigation: Perceptual Shadows in Modern Sociotechnical Orders",
        "status": "Internal paper",
        "evidence_class": "Sociotechnical theoretical application",
        "path": ICLOUD / "Post-Sacrificial Systems and the Crisis of Navigation_ Perceptual Shadows in Modern Sociotechnical Orders .md",
    },
    {
        "source_id": "SRC-008",
        "title": "Historiography as Systems Intelligence: Historical Reasoning, Recursive Warrant, and the Economics of Judgment in the Age of AI",
        "status": "Working Draft v0.4 Chicago",
        "evidence_class": "Humanities and systems-intelligence synthesis",
        "path": ICLOUD / "Historiography_as_Systems_Intelligence_Working_Draft_v0.4_Chicago.pdf",
    },
    {
        "source_id": "SRC-009",
        "title": "More Data Is Not More Perspective: Structural Blindness, Observer Frames, and Architectural Pluralism in Artificial Intelligence",
        "status": "Formal Paper v0.3",
        "evidence_class": "Architecture and interpretability argument",
        "path": ICLOUD / "More_Data_Is_Not_More_Perspective_Formal_Paper_v0.3.docx",
    },
    {
        "source_id": "SRC-010",
        "title": "Neural Flights: A Systems Architecture for Governed Collective Machine Intelligence",
        "status": "Foundational Theory v0.2",
        "evidence_class": "Theory-forming architecture paper",
        "path": ICLOUD / "Neural_Flights_Foundational_Theory_v0.2.pdf",
    },
    {
        "source_id": "SRC-011",
        "title": "From Observer Frames to Neural Flights",
        "status": "v0.1",
        "evidence_class": "Internal architecture synthesis",
        "path": ICLOUD / "From_Observer_Frames_to_Neural_Flights_v0.1.pdf",
    },
    {
        "source_id": "SRC-012",
        "title": "Epistemic Arrays",
        "status": "v0.2",
        "evidence_class": "Epistemic architecture and research-governance paper",
        "path": ICLOUD / "Epistemic_Arrays_v0.2.pdf",
    },
    {
        "source_id": "SRC-013",
        "title": "Brennan Epistemic Array and DSSM Briefing",
        "status": "v0.2",
        "evidence_class": "Internal briefing and application architecture",
        "path": ICLOUD / "Brennan_Epistemic_Array_Trajectory_Model_Briefing_v0.2.pdf",
    },
    {
        "source_id": "SRC-015",
        "title": "Predict, Measure, Recompile: Residual-Driven Learning and Multi-Resolution Surrogacy in Horizon",
        "status": "Internal paper",
        "evidence_class": "Architecture and research-program description",
        "path": ICLOUD / "03_Residual_Driven_Multi_Resolution_Learning.docx",
    },
    {
        "source_id": "SRC-016",
        "title": "Intelligence Outside the Model: Observer Frame Systems as a Control Plane for Cost-Aware Distributed Inference",
        "status": "Internal paper",
        "evidence_class": "Architecture and inference-control argument",
        "path": ICLOUD / "01_Intelligence_Outside_the_Model.docx",
    },
    {
        "source_id": "SRC-017",
        "title": "Horizon AI: A Provenance-Preserving Complex Systems Intelligence Architecture",
        "status": "Internal paper",
        "evidence_class": "Architecture paper",
        "path": ICLOUD / "02_Horizon_AI_Complex_Systems_Intelligence.docx",
    },
    {
        "source_id": "SRC-020",
        "title": "The Observer Lemma",
        "status": "Internal paper with associated verification artifacts",
        "evidence_class": "Quarantined physics/mathematics claim family pending independent review",
        "path": ICLOUD / "Reference/Papers/observer-lemma/2_The Observer Lemma .pdf",
    },
    {
        "source_id": "SRC-021",
        "title": "Field Theory Claim Graph v0.2",
        "status": "Prior claim graph",
        "evidence_class": "Registry and synthesis artifact; not scientific support",
        "path": Path(os.environ.get("EA_PRIOR_GRAPH_PATH", "/tmp/codex-remote-attachments/01a0218e-3f3a-7431-9e68-9b3894c0240f/023AC997-5C37-4FF7-8EE8-C3AADF67F93E/1-field_theory_claim_graph_v0_2.pdf")),
    },
    {
        "source_id": "SRC-022",
        "title": "Structural Observability Claim Graph v3 core",
        "status": "Working claim graph",
        "evidence_class": "Registry and formal synthesis artifact; not scientific support",
        "path": ROOT / "outputs/structural-observability-claim-graph-v3.pdf",
    },
    {
        "source_id": "SRC-023",
        "title": "Field Theory Claim Graph and Research Ledger v3 expanded",
        "status": "Working expanded claim graph",
        "evidence_class": "Registry and research-ledger artifact; not scientific support",
        "path": ROOT / "outputs/field-theory-claim-graph-and-research-ledger-v3-expanded.pdf",
    },
    {
        "source_id": "SRC-024",
        "title": "Recursive Command Architecture for OFS",
        "status": "Completed internal architecture paper",
        "evidence_class": "Architecture paper; not empirical validation",
        "path": ICLOUD / "Recursive_Command_Architecture_for_OFS.pdf",
    },
    {
        "source_id": "SRC-025",
        "title": "OFS as an Organizational Intelligence and Neuralspace Command Architecture",
        "status": "Completed internal concept paper v0.1",
        "evidence_class": "Architecture paper; not empirical validation",
        "path": ICLOUD / "OFS_Neuralspace_Command_Architecture_v0.1.pdf",
    },
    {
        "source_id": "INT-SR-2.0",
        "title": "Toward a Theory of System Resonance",
        "status": "Draft 2.0 successor",
        "evidence_class": "Theoretical synthesis; not empirical validation",
        "path": ICLOUD / "Toward-a-Theory-of-System-Resonance-Draft-2.0.pdf",
    },
]


UNAVAILABLE_GRAPH_SOURCES = {
    "SRC-014": "Distributed Perception Architecture, version 0.2",
    "SRC-019": "Neural Observatory BCI instrumentation materials",
}


TOKEN_RE = re.compile(r"[A-Za-z][A-Za-z0-9_-]{2,}")
YEAR_RE = re.compile(r"\b(?:18|19|20)\d{2}[a-z]?\b")
DOI_RE = re.compile(r"10\.\d{4,9}/[-._;()/:A-Za-z0-9]+", re.I)
URL_RE = re.compile(r"https?://[^\s)\]}>,]+", re.I)
AUTHOR_YEAR_BRACKET_RE = re.compile(r"\[([^\]]*?(?:18|19|20)\d{2}[^\]]*?)\]")
AUTHOR_YEAR_PAREN_RE = re.compile(r"\(([^)]*?(?:18|19|20)\d{2}[^)]*?)\)")
NUMERIC_CITE_RE = re.compile(r"\[(\d{1,3}(?:\s*[-,]\s*\d{1,3})*)\]")
FOOTNOTE_RE = re.compile(r"\[\^(\d+)\]")
LATEX_CITE_RE = re.compile(r"\\cite[a-zA-Z*]*\{([^}]+)\}")


STOP = {
    "the", "and", "for", "with", "that", "this", "from", "into", "under", "over", "are", "is", "be",
    "of", "to", "in", "on", "a", "an", "or", "as", "by", "it", "its", "their", "through", "toward",
    "claim", "node", "paper", "theory", "system", "systems", "model", "models", "framework", "formal",
}


@dataclass
class Passage:
    passage_id: str
    source_id: str
    title: str
    section: str
    locator: str
    text: str
    extraction_method: str
    citation_markers: list[str]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")[:80]


def tokenize(text: str) -> list[str]:
    tokens = [t.lower().replace("_", "-") for t in TOKEN_RE.findall(text)]
    return [t for t in tokens if t not in STOP]


def clean_text(text: str) -> str:
    text = text.replace("\u00ad", "").replace("\u00a0", " ")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def citation_markers(text: str) -> list[str]:
    markers: list[str] = []
    for pattern in (LATEX_CITE_RE, FOOTNOTE_RE, NUMERIC_CITE_RE, AUTHOR_YEAR_BRACKET_RE, AUTHOR_YEAR_PAREN_RE):
        for match in pattern.finditer(text):
            value = match.group(0).strip()
            if pattern is NUMERIC_CITE_RE:
                numbers = [int(number) for number in re.findall(r"\d+", match.group(1))]
                if len(numbers) != 1 or numbers[0] == 0 or "```" in text:
                    continue
            if pattern in (AUTHOR_YEAR_BRACKET_RE, AUTHOR_YEAR_PAREN_RE):
                content = match.group(1)
                if not re.search(r"[A-Za-z]{3,}", content):
                    continue
            if value not in markers:
                markers.append(value)
    return markers[:20]


def paragraph_chunks(blocks: Iterable[tuple[str, str]], source_id: str, title: str, method: str) -> list[Passage]:
    passages: list[Passage] = []
    section = "Front matter"
    buffer: list[tuple[str, str]] = []

    def flush() -> None:
        nonlocal buffer
        if not buffer:
            return
        locator = buffer[0][0] if len(buffer) == 1 else f"{buffer[0][0]}-{buffer[-1][0]}"
        text = clean_text("\n\n".join(item[1] for item in buffer))
        if len(text) >= 80:
            pid = f"PASS-{source_id}-{len(passages)+1:05d}"
            passages.append(Passage(pid, source_id, title, section, locator, text, method, citation_markers(text)))
        buffer = []

    for locator, raw in blocks:
        text = clean_text(raw)
        if not text:
            flush()
            continue
        heading = re.match(r"^(?:#{1,6}\s+|(?:PART|CHAPTER|APPENDIX)\s+)(.+)$", text, re.I)
        if heading and len(text) < 180:
            flush()
            section = re.sub(r"^#{1,6}\s+", "", text).strip()
            continue
        buffer.append((locator, text))
        if sum(len(p[1]) for p in buffer) >= 1100:
            flush()
    flush()
    return passages


def extract_markdown(path: Path, source_id: str, title: str) -> list[Passage]:
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    blocks: list[tuple[str, str]] = []
    current: list[str] = []
    start = 1
    for index, line in enumerate(lines, 1):
        if line.strip().startswith("#"):
            if current:
                blocks.append((f"lines {start}-{index-1}", "\n".join(current)))
                current = []
            blocks.append((f"line {index}", line.strip()))
            start = index + 1
        elif not line.strip():
            if current:
                blocks.append((f"lines {start}-{index-1}", "\n".join(current)))
                current = []
            start = index + 1
        else:
            if not current:
                start = index
            current.append(line)
    if current:
        blocks.append((f"lines {start}-{len(lines)}", "\n".join(current)))
    return paragraph_chunks(blocks, source_id, title, f"text:{path.suffix.lower()}")


def extract_docx(path: Path, source_id: str, title: str) -> list[Passage]:
    doc = Document(path)
    blocks: list[tuple[str, str]] = []
    for index, paragraph in enumerate(doc.paragraphs, 1):
        text = clean_text(paragraph.text)
        if not text:
            continue
        style = paragraph.style.name if paragraph.style else ""
        if style.lower().startswith("heading"):
            text = "# " + text
        blocks.append((f"paragraph {index}", text))
    return paragraph_chunks(blocks, source_id, title, "docx:paragraph")


def extract_pdf(path: Path, source_id: str, title: str) -> list[Passage]:
    reader = PdfReader(path)
    passages: list[Passage] = []
    current_section = "Front matter"
    for page_index, page in enumerate(reader.pages, 1):
        text = clean_text(page.extract_text() or "")
        if len(text) < 60:
            continue
        chunks = re.split(r"\n\s*\n|(?<=\.)\s+(?=[A-Z][A-Za-z])", text)
        page_buffer: list[str] = []
        for chunk in chunks:
            chunk = clean_text(chunk)
            if not chunk:
                continue
            if len(chunk) < 140 and re.match(r"^(?:\d+(?:\.\d+)*\s+)?[A-Z][A-Za-z0-9 ,:/&-]{3,}$", chunk):
                current_section = chunk[:160]
            page_buffer.append(chunk)
            if sum(len(x) for x in page_buffer) >= 1100:
                passage_text = clean_text(" ".join(page_buffer))
                pid = f"PASS-{source_id}-{len(passages)+1:05d}"
                passages.append(Passage(pid, source_id, title, current_section, f"page {page_index}", passage_text, "pdf:pypdf", citation_markers(passage_text)))
                page_buffer = []
        if page_buffer:
            passage_text = clean_text(" ".join(page_buffer))
            if len(passage_text) >= 80:
                pid = f"PASS-{source_id}-{len(passages)+1:05d}"
                passages.append(Passage(pid, source_id, title, current_section, f"page {page_index}", passage_text, "pdf:pypdf", citation_markers(passage_text)))
    return passages


def extract_passages(path: Path, source_id: str, title: str) -> list[Passage]:
    suffix = path.suffix.lower()
    if suffix in {".md", ".txt", ".tex"}:
        return extract_markdown(path, source_id, title)
    if suffix == ".docx":
        return extract_docx(path, source_id, title)
    if suffix == ".pdf":
        return extract_pdf(path, source_id, title)
    return []


def pick_catalog_source(work: dict) -> Path:
    work_dir = CATALOG_ROOT / Path(work["primary_snapshot"]).parent
    candidates: list[Path] = []
    for pattern in ("*.md", "*.txt", "*.tex", "*.docx", "*.pdf"):
        candidates.extend(sorted(work_dir.glob(pattern)))
    candidates = [
        p for p in candidates
        if not re.search(r"readme|listening|qa|source-readme|predecessor", p.name, re.I)
    ]
    priority = {".md": 0, ".txt": 1, ".tex": 2, ".docx": 3, ".pdf": 4}
    if candidates:
        candidates.sort(key=lambda p: (priority.get(p.suffix.lower(), 9), -p.stat().st_size))
        return candidates[0]
    return CATALOG_ROOT / work["primary_snapshot"]


def load_sources() -> list[dict]:
    catalog = json.loads(CATALOG_PATH.read_text())
    sources: dict[str, dict] = {}
    for work in catalog["works"]:
        sid = SOURCE_ALIASES.get(work["id"], f"INT-{work['id']}")
        selected = pick_catalog_source(work)
        sources[sid] = {
            "source_id": sid,
            "catalog_id": work["id"],
            "title": work["title"],
            "version": work.get("version", ""),
            "date": work.get("date", ""),
            "status": work.get("status", ""),
            "evidence_class": work.get("evidence_class", ""),
            "source_state": work.get("source_state", "catalog snapshot"),
            "lineage": work.get("lineage", ""),
            "path": str(selected),
            "primary_snapshot": str(CATALOG_ROOT / work["primary_snapshot"]),
            "origin": "canonical 26-work catalog" if work.get("core") else "catalog boundary item",
            "available": selected.exists(),
        }
    for item in EXTRA_SOURCES:
        sid = item["source_id"]
        path = Path(item["path"])
        base = sources.get(sid, {})
        if base and base.get("available"):
            base["legacy_graph_title"] = item["title"]
            continue
        sources[sid] = {
            **base,
            **{k: v for k, v in item.items() if k != "path"},
            "path": str(path),
            "origin": "post-catalog or graph-referenced internal source",
            "available": path.exists(),
        }
    for sid, title in UNAVAILABLE_GRAPH_SOURCES.items():
        sources.setdefault(sid, {
            "source_id": sid,
            "title": title,
            "status": "Referenced in graph; canonical artifact not located",
            "evidence_class": "Unavailable for passage-level audit",
            "path": "",
            "origin": "graph source registry",
            "available": False,
        })
    for source in sources.values():
        p = Path(source["path"]) if source.get("path") else None
        source["sha256"] = sha256(p) if p and p.exists() and p.is_file() else ""
        source["file_size"] = p.stat().st_size if p and p.exists() and p.is_file() else 0
        source["extraction_status"] = "pending" if source["available"] else "unavailable"
    return sorted(sources.values(), key=lambda s: s["source_id"])


def split_reference_entries(text: str) -> list[str]:
    text = clean_text(text)
    entries: list[str] = []
    for line in text.splitlines():
        line = re.sub(r"^[-*•]\s+", "", line.strip())
        line = re.sub(r"^\[?\d+\]?\.?\s+", "", line)
        if len(line) >= 35 and YEAR_RE.search(line):
            entries.append(line)
    if len(entries) < 3:
        parts = re.split(r"\n\s*\n|(?<=\.)\s+(?=[A-Z][A-Za-z'’-]+,\s+[A-Z])", text)
        entries.extend(p.strip() for p in parts if len(p.strip()) >= 45 and YEAR_RE.search(p))
    # PDF extraction often joins an entire references page into one paragraph.
    # Split at likely first-author boundaries only when a year follows nearby.
    flat_text = " ".join(text.split())
    author_boundary = re.compile(
        r"(?<![A-Z]\.)(?<![A-Z] \.)(?<=\.)\s+(?=[A-Z][A-Za-zÀ-ÖØ-öø-ÿ'’.-]{2,}(?:,|\s+et\s+al\.)(?=.{0,180}?\b(?:18|19|20)\d{2}\b))"
    )
    pdf_parts = [p.strip() for p in author_boundary.split(flat_text) if len(p.strip()) >= 45 and YEAR_RE.search(p)]
    if len(pdf_parts) >= max(3, math.ceil(len(entries) * 0.5)):
        entries = pdf_parts
    deduped: list[str] = []
    seen = set()
    for entry in entries:
        normalized = re.sub(r"\W+", "", entry.lower())
        if normalized and normalized not in seen:
            seen.add(normalized)
            deduped.append(entry)
    return deduped


def split_pdf_reference_entries(pages: list[str], start_page: int) -> list[str]:
    """Reconstruct wrapped PDF bibliography entries without treating each line as a citation."""
    raw_lines: list[str] = []
    for page_index, page_text in enumerate(pages[start_page:], start_page):
        lines = [clean_text(line) for line in page_text.splitlines()]
        if page_index == start_page:
            for index, line in enumerate(lines):
                if re.match(r"^\s*(references|bibliography|works cited)\b", line, re.I):
                    lines = lines[index + 1:]
                    break
        for line in lines:
            if not line or re.fullmatch(r"\d{1,4}", line):
                continue
            if re.match(r"^(references|bibliography|works cited)$", line, re.I):
                continue
            raw_lines.append(line)

    author_start = re.compile(
        r"^(?:\[?\d+\]?\.?\s+)?(?:[A-Z][A-Za-zÀ-ÖØ-öø-ÿ'’.-]+(?:,|\s+et\s+al\.)|"
        r"[A-Z][A-Za-z&.'’ -]{2,60}\.)"
    )
    entries: list[str] = []
    current = ""
    for line in raw_lines:
        starts_entry = bool(author_start.match(line)) and bool(YEAR_RE.search(line[:260]))
        if starts_entry and current:
            entries.append(current)
            current = ""
        current = (current + " " + line).strip()
    if current:
        entries.append(current)

    # Fall back to the general splitter when extraction did not preserve useful line starts.
    usable = [entry for entry in entries if len(entry) >= 35 and YEAR_RE.search(entry)]
    return usable if len(usable) >= 3 else split_reference_entries("\n".join(raw_lines))


def extract_reference_records(source: dict, passages: list[Passage]) -> list[dict]:
    records: list[dict] = []
    path = Path(source.get("path", ""))
    entries: list[str] = []
    suffix = path.suffix.lower()
    heading_re = re.compile(r"^(?:#{1,6}\s*)?(references|bibliography|works cited)\b", re.I)
    if suffix in {".md", ".txt", ".tex"}:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        starts = [i for i, line in enumerate(lines) if heading_re.match(line.strip())]
        if starts:
            section_lines = lines[starts[-1] + 1:]
            raw_entries: list[str] = []
            current = ""
            for line in section_lines:
                stripped = line.strip()
                if not stripped:
                    if current:
                        raw_entries.append(current)
                        current = ""
                    continue
                new_entry = bool(re.match(r"^[-*•]\s+", stripped)) or bool(re.match(r"^[A-Z][A-Za-z'’.-]+,.*\b(?:18|19|20)\d{2}", stripped))
                if new_entry and current:
                    raw_entries.append(current)
                    current = ""
                current = (current + " " + re.sub(r"^[-*•]\s+", "", stripped)).strip()
            if current:
                raw_entries.append(current)
            for raw in raw_entries:
                split = split_reference_entries(raw)
                entries.extend(split if split else ([raw] if YEAR_RE.search(raw) and len(raw) >= 35 else []))
    elif suffix == ".docx":
        doc = Document(path)
        paragraphs = [clean_text(p.text) for p in doc.paragraphs]
        starts = [i for i, text in enumerate(paragraphs) if heading_re.match(text)]
        if starts:
            for raw in paragraphs[starts[-1] + 1:]:
                if len(raw) < 35 or not YEAR_RE.search(raw):
                    continue
                split = split_reference_entries(raw)
                entries.extend(split if split else [raw])
    elif suffix == ".pdf":
        reader = PdfReader(path)
        pages = [(page.extract_text() or "") for page in reader.pages]
        starts = [i for i, text in enumerate(pages) if re.search(r"(?:^|\n)\s*(references|bibliography|works cited)\b", text, re.I)]
        if starts:
            entries = split_pdf_reference_entries(pages, starts[-1])
    if not entries:
        start_indexes = [
            i for i, p in enumerate(passages)
            if re.search(r"\b(references|bibliography|works cited|discursive endnotes)\b", p.section, re.I)
            or re.match(r"^(references|bibliography|works cited)\b", p.text, re.I)
        ]
        reference_passages = passages[min(start_indexes):] if start_indexes else []
        if not reference_passages and passages:
            reference_passages = passages[max(0, int(len(passages) * 0.82)):]
        combined = "\n\n".join(p.text for p in reference_passages)
        entries = split_reference_entries(combined)
    # De-duplicate within a single source while retaining bibliography order.
    deduped_entries = []
    seen_entries = set()
    for entry in entries:
        normalized = re.sub(r"\W+", "", entry.lower())
        if normalized and normalized not in seen_entries:
            seen_entries.add(normalized)
            deduped_entries.append(entry)
    entries = deduped_entries
    for index, entry in enumerate(entries, 1):
        entry = re.sub(r"(?<=[A-Za-z0-9])-\s+(?=[A-Za-z0-9])", "-", entry)
        years = YEAR_RE.findall(entry)
        urls = URL_RE.findall(entry)
        dois = DOI_RE.findall(entry)
        records.append({
            "internal_reference_id": f"IREF-{source['source_id']}-{index:04d}",
            "citing_source_id": source["source_id"],
            "raw_citation": entry,
            "year": years[0] if years else "",
            "doi": dois[0].rstrip(".") if dois else "",
            "url": urls[0].rstrip(".") if urls else "",
            "extraction_method": "reference-section heuristic",
            "verification_status": "Inherited from internal bibliography; external verification required",
            "duplicate_group": "",
            "reference_sequence": index,
        })
    return records


def load_audit_register() -> list[dict]:
    path = CATALOG_ROOT / "works/papers-monographs/2026-05-13_neural-geometry-canonical-program/Neural_Geometry_Citation_Audit_Register_v1_2.csv"
    if not path.exists():
        return []
    result = []
    with path.open(newline="", encoding="utf-8-sig") as f:
        for index, row in enumerate(csv.DictReader(f), 1):
            raw = ". ".join(filter(None, [row.get("authors", ""), row.get("title", ""), row.get("year", "")]))
            result.append({
                "internal_reference_id": f"IREF-SRC-018-AUDIT-{index:04d}",
                "citing_source_id": "SRC-018",
                "raw_citation": raw,
                "year": str(row.get("year", "")).replace(".0", ""),
                "doi": (DOI_RE.search(row.get("url_or_doi", "")) or [""])[0] if DOI_RE.search(row.get("url_or_doi", "")) else "",
                "url": row.get("url_or_doi", ""),
                "extraction_method": "canonical citation audit register",
                "verification_status": row.get("independent_verification_status", ""),
                "evidence_class": row.get("evidence_class", ""),
                "exact_claim_supported": row.get("exact_claim_supported", ""),
                "source_class": row.get("source_class", ""),
                "duplicate_group": "",
                "reference_sequence": index,
            })
    return result


def canonical_key(citation: dict) -> str:
    doi = citation.get("doi", "").lower().strip()
    if doi:
        return "doi:" + doi
    raw = citation.get("raw_citation", "")
    raw = URL_RE.sub("", raw)
    raw = re.sub(r"\b(?:18|19|20)\d{2}[a-z]?\b", "", raw)
    toks = [t for t in tokenize(raw) if len(t) > 3][:18]
    return "text:" + " ".join(toks)


def dedupe_references(references: list[dict]) -> None:
    groups: dict[str, list[dict]] = defaultdict(list)
    for ref in references:
        groups[canonical_key(ref)].append(ref)
    group_counter = 0
    for key, items in groups.items():
        if not key or len(items) < 2:
            continue
        group_counter += 1
        gid = f"DUP-{group_counter:04d}"
        for item in items:
            item["duplicate_group"] = gid


def bm25_index(passages: list[Passage]):
    docs = [tokenize(p.text + " " + p.section + " " + p.title) for p in passages]
    dfs = Counter()
    for doc in docs:
        dfs.update(set(doc))
    n = max(1, len(docs))
    avgdl = statistics.mean(len(doc) for doc in docs) if docs else 1.0
    idf = {term: math.log(1 + (n - df + 0.5) / (df + 0.5)) for term, df in dfs.items()}
    tfs = [Counter(doc) for doc in docs]
    return docs, tfs, idf, avgdl


def bm25_score(query_tokens: list[str], doc: list[str], tf: Counter, idf: dict[str, float], avgdl: float) -> float:
    k1 = 1.5
    b = 0.75
    score = 0.0
    for term in set(query_tokens):
        freq = tf.get(term, 0)
        if not freq:
            continue
        denom = freq + k1 * (1 - b + b * len(doc) / max(avgdl, 1))
        score += idf.get(term, 0.0) * (freq * (k1 + 1) / denom)
    return score


def resolve_marker(marker: str, source_refs: list[dict]) -> list[str]:
    marker_lower = marker.lower()
    numeric = NUMERIC_CITE_RE.fullmatch(marker.strip()) or FOOTNOTE_RE.fullmatch(marker.strip())
    if numeric:
        numbers = [int(n) for n in re.findall(r"\d+", numeric.group(1))]
        return [
            ref["internal_reference_id"]
            for ref in source_refs
            if ref.get("reference_sequence") in numbers
        ][:12]
    latex = LATEX_CITE_RE.fullmatch(marker.strip())
    if latex:
        keys = [k.strip().lower() for k in latex.group(1).split(",")]
        return [
            ref["internal_reference_id"]
            for ref in source_refs
            if any(key and key in ref["raw_citation"].lower() for key in keys)
        ][:12]
    years = set(YEAR_RE.findall(marker_lower))
    names = [t for t in tokenize(marker_lower) if len(t) >= 4 and not t.isdigit()]
    if not years or not names:
        return []
    resolved: list[tuple[float, str]] = []
    for ref in source_refs:
        raw = ref["raw_citation"].lower()
        score = 0.0
        if any(year in raw for year in years):
            score += 2.0
        score += sum(1 for name in names[:8] if name in raw) * 1.0
        if score >= 3.0:
            resolved.append((score, ref["internal_reference_id"]))
    resolved.sort(reverse=True)
    return [rid for _, rid in resolved[:5]]


def map_nodes(nodes: list[dict], passages: list[Passage], references: list[dict], legacy_edges: list[dict]) -> list[dict]:
    graph_source_ids = {"SRC-021", "SRC-022", "SRC-023"}
    eligible_passages = [p for p in passages if p.source_id not in graph_source_ids]
    docs, tfs, idf, avgdl = bm25_index(eligible_passages)
    source_to_refs: dict[str, list[dict]] = defaultdict(list)
    for ref in references:
        source_to_refs[ref["citing_source_id"]].append(ref)
    node_seed_sources: dict[str, set[str]] = defaultdict(set)
    for edge in legacy_edges:
        node_seed_sources[edge["node_id"]].add(edge["source_id"])
    mappings: list[dict] = []
    for node in nodes:
        query_text = " ".join(filter(None, [
            node["title"], node["title"], node["title"], node.get("search_vocabulary", ""), node.get("family", "")
        ]))
        q_tokens = tokenize(query_text)
        title_tokens = set(tokenize(node["title"]))
        preferred = node_seed_sources.get(node["node_id"], set())
        ranked: list[tuple[float, int]] = []
        for i, passage in enumerate(eligible_passages):
            base = bm25_score(q_tokens, docs[i], tfs[i], idf, avgdl)
            if passage.source_id in preferred:
                base *= 1.35
            if node["title"].lower() in passage.text.lower():
                base += 8.0
            if base > 0:
                ranked.append((base, i))
        ranked.sort(reverse=True)
        selected: list[tuple[float, int]] = []
        selected_indexes: set[int] = set()
        seen_sources: Counter = Counter()
        # Preserve the graph's declared internal lineage by taking the strongest
        # passage candidate from every available preferred paper first.
        for preferred_source in sorted(preferred - graph_source_ids):
            source_ranked = [(score, index) for score, index in ranked if eligible_passages[index].source_id == preferred_source]
            if source_ranked:
                score, index = source_ranked[0]
                selected.append((score, index))
                selected_indexes.add(index)
                seen_sources[preferred_source] += 1
        for score, index in ranked:
            if index in selected_indexes:
                continue
            source_id = eligible_passages[index].source_id
            if seen_sources[source_id] >= 2:
                continue
            selected.append((score, index))
            selected_indexes.add(index)
            seen_sources[source_id] += 1
            if len(selected) >= 8:
                break
        selected.sort(reverse=True)
        selected = selected[:8]
        top = selected[0][0] if selected else 0.0
        for rank, (score, index) in enumerate(selected, 1):
            passage = eligible_passages[index]
            passage_tokens = set(tokenize(passage.text + " " + passage.section))
            title_coverage = len(title_tokens & passage_tokens) / max(1, len(title_tokens))
            phrase_match = node["title"].lower() in passage.text.lower()
            resolved = []
            for marker in passage.citation_markers:
                resolved.extend(resolve_marker(marker, source_to_refs.get(passage.source_id, [])))
            resolved = list(dict.fromkeys(resolved))
            normalized = score / top if top else 0.0
            mappings.append({
                "mapping_id": f"MAP-{node['node_id']}-{rank:02d}",
                "node_id": node["node_id"],
                "claim_title": node["title"],
                "source_id": passage.source_id,
                "passage_id": passage.passage_id,
                "section": passage.section,
                "locator": passage.locator,
                "passage_text": passage.text,
                "citation_markers": passage.citation_markers,
                "resolved_internal_reference_ids": resolved,
                "bm25_score": round(score, 4),
                "relative_score": round(normalized, 4),
                "title_token_coverage": round(title_coverage, 4),
                "exact_title_phrase": phrase_match,
                "legacy_source_prior": passage.source_id in preferred,
                "mapping_role": "Candidate internal claim passage",
                "candidate_strength": (
                    "Exact phrase candidate" if phrase_match
                    else "Strong semantic candidate" if title_coverage >= 0.75
                    else "Partial semantic candidate" if title_coverage >= 0.5
                    else "Weak retrieval candidate"
                ),
                "review_status": "Machine-ranked candidate; exact claim fit requires human review",
                "claim_boundary": "Passage proximity and inherited citations do not establish external support.",
            })
    return mappings


def write_jsonl(path: Path, rows: Iterable[dict]) -> None:
    with path.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")


def main() -> None:
    WORK.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    spine = json.loads(SPINE_PATH.read_text())
    sources = load_sources()
    all_passages: list[Passage] = []
    all_refs: list[dict] = []
    extraction_errors: list[dict] = []
    for source in sources:
        if not source["available"]:
            continue
        path = Path(source["path"])
        try:
            passages = extract_passages(path, source["source_id"], source["title"])
            source["extraction_status"] = "extracted" if passages else "no passages recovered"
            source["passage_count"] = len(passages)
            refs = extract_reference_records(source, passages)
            source["inherited_reference_count"] = len(refs)
            all_passages.extend(passages)
            all_refs.extend(refs)
        except Exception as exc:  # fail-soft per source; exposed in audit
            source["extraction_status"] = "error"
            source["passage_count"] = 0
            source["inherited_reference_count"] = 0
            extraction_errors.append({"source_id": source["source_id"], "path": source["path"], "error": repr(exc)})
    all_refs.extend(load_audit_register())
    dedupe_references(all_refs)
    mappings = map_nodes(spine["nodes"], all_passages, all_refs, spine["edges"])

    passage_rows = [p.__dict__ for p in all_passages]
    write_jsonl(OUT / "internal-source-registry.jsonl", sources)
    write_jsonl(OUT / "internal-passages.jsonl", passage_rows)
    write_jsonl(OUT / "internal-inherited-references.jsonl", all_refs)
    write_jsonl(OUT / "node-internal-passage-mappings.jsonl", mappings)
    write_jsonl(OUT / "extraction-errors.jsonl", extraction_errors)

    mapped_nodes = {m["node_id"] for m in mappings}
    nodes_with_resolved_citations = {
        m["node_id"] for m in mappings if m["resolved_internal_reference_ids"]
    }
    available_sources = [s for s in sources if s["available"]]
    extracted_sources = [s for s in sources if s["extraction_status"] == "extracted"]
    inherited_unique_groups = len({canonical_key(r) for r in all_refs if canonical_key(r)})
    summary = {
        "version": "0.2-internal-pass",
        "generated_date": date.today().isoformat(),
        "node_count": len(spine["nodes"]),
        "internal_source_records": len(sources),
        "available_internal_sources": len(available_sources),
        "extracted_internal_sources": len(extracted_sources),
        "unavailable_sources": [s["source_id"] for s in sources if not s["available"]],
        "passage_count": len(all_passages),
        "inherited_reference_occurrences": len(all_refs),
        "approximate_unique_inherited_references": inherited_unique_groups,
        "node_passage_mapping_count": len(mappings),
        "nodes_with_candidate_passages": len(mapped_nodes),
        "nodes_with_resolved_inherited_citations": len(nodes_with_resolved_citations),
        "extraction_error_count": len(extraction_errors),
        "claim_boundary": "All passage mappings are machine-ranked review candidates. Inherited citations require external verification and node-specific appraisal before becoming evidence edges.",
    }
    (OUT / "internal-seed-summary.json").write_text(json.dumps(summary, indent=2) + "\n")

    gap_nodes = []
    per_node = defaultdict(list)
    for mapping in mappings:
        per_node[mapping["node_id"]].append(mapping)
    for node in spine["nodes"]:
        candidates = per_node.get(node["node_id"], [])
        gap_nodes.append({
            "node_id": node["node_id"],
            "title": node["title"],
            "priority_tier": node["priority_tier"],
            "review_stream": node["review_stream"],
            "candidate_passages": len(candidates),
            "candidate_sources": len({m["source_id"] for m in candidates}),
            "resolved_inherited_citations": len({rid for m in candidates for rid in m["resolved_internal_reference_ids"]}),
            "internal_seed_state": (
                "candidate passage plus inherited citation" if any(m["resolved_internal_reference_ids"] for m in candidates)
                else "candidate passage; no resolved inherited citation" if candidates
                else "no internal passage candidate"
            ),
            "human_review_status": "Not started",
        })
    write_jsonl(OUT / "node-internal-coverage.jsonl", gap_nodes)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

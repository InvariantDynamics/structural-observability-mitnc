#!/usr/bin/env python3
"""Verify inherited references and discover node-level external reading candidates.

OpenAlex is used as a metadata/discovery index. Records remain NO_WARRANT until
primary content is critically appraised for the exact node claim.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import date
from pathlib import Path


ROOT = Path(os.environ.get("EA_ROOT", Path.cwd()))
WORK = Path(os.environ.get("EA_WORK", ROOT / "work/epistemic-array-evidence-seed-v0.2"))
OUT = Path(os.environ.get("EA_OUT", ROOT / "outputs/epistemic-array-evidence-seed-v0.2"))
SPINE = Path(os.environ.get("EA_SPINE", ROOT / "work/bibliographic-spine-v0.1/spine-data.json"))
CACHE = WORK / "openalex-cache"
CROSSREF_CACHE = WORK / "crossref-cache"

TOKEN_RE = re.compile(r"[A-Za-z][A-Za-z0-9_-]{2,}")
DOI_RE = re.compile(r"10\.\d{4,9}/[-._;()/:A-Za-z0-9]+", re.I)
ARXIV_RE = re.compile(r"(?:arXiv:|arxiv\.org/(?:abs|pdf)/)(\d{4}\.\d{4,5}(?:v\d+)?)", re.I)
QUOTED_RE = re.compile(r"[\"“](.{12,240}?)[\"”]")
YEAR_RE = re.compile(r"\b(?:18|19|20)\d{2}[a-z]?\b")
SELF_REFERENCE_RE = re.compile(r"\b(?:Nickens|Invariant Dynamics|Resonance Systems|Structural Observability Claim Graph)\b", re.I)

STOP = {
    "the", "and", "for", "with", "that", "this", "from", "into", "under", "over", "are", "is", "be", "of",
    "to", "in", "on", "a", "an", "or", "as", "by", "it", "its", "their", "through", "toward", "paper", "study",
    "journal", "proceedings", "press", "university", "vol", "volume", "issue", "pages", "et", "al", "doi", "arxiv",
}

FAMILY_QUERY_OVERRIDES = {
    "REF": "reference state taxonomy oracle empirical counterfactual target state forecast evaluation causal inference",
    "REC": "scientific reconstruction versioned evidence empirical readback state estimation data assimilation",
    "FND": "embedded observers partial observability relational state measurement limitations systems epistemology",
    "PHY": "observer dependence measurement theory quantum foundations relational quantum mechanics operationalism",
    "INTP": "human centered explainable AI intelligibility mental models decision support explanation evaluation",
    "CMD": "recursive organizations multi-agent institutions delegation authority jurisdiction distributed control",
}


def read_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def write_jsonl(path: Path, rows: list[dict]) -> None:
    with path.open("w", encoding="utf-8") as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")


def tokens(text: str) -> set[str]:
    return {t.lower() for t in TOKEN_RE.findall(text) if t.lower() not in STOP}


def jaccard(a: str, b: str) -> float:
    ta, tb = tokens(a), tokens(b)
    return len(ta & tb) / max(1, len(ta | tb))


def containment(a: str, b: str) -> float:
    ta, tb = tokens(a), tokens(b)
    return len(ta & tb) / max(1, min(len(ta), len(tb)))


def canonical_reference_key(ref: dict) -> str:
    doi = (ref.get("doi") or "").lower().rstrip(".")
    if doi:
        return "doi:" + doi
    arxiv = ARXIV_RE.search((ref.get("url") or "") + " " + ref.get("raw_citation", ""))
    if arxiv:
        return "arxiv:" + re.sub(r"v\d+$", "", arxiv.group(1).lower())
    raw = re.sub(r"https?://\S+", "", ref.get("raw_citation", ""))
    raw = YEAR_RE.sub("", raw)
    return "text:" + " ".join(sorted(tokens(raw))[:28])


def extract_query_title(raw: str) -> str:
    quoted = [q.strip() for q in QUOTED_RE.findall(raw) if len(q.strip()) >= 12]
    if quoted:
        return max(quoted, key=len)
    cleaned = re.sub(r"https?://\S+", "", raw)
    cleaned = re.sub(r"\bdoi:\s*10\.\S+", "", cleaned, flags=re.I)
    after_year = re.search(r"\b(?:18|19|20)\d{2}[a-z]?\.?\s+(.+?)(?:\.\s+|$)", cleaned)
    if after_year and len(after_year.group(1).strip()) >= 8:
        return after_year.group(1).strip()[:280]
    parts = [p.strip() for p in re.split(r"\.\s+", cleaned) if len(p.strip()) >= 12]
    titleish = [p for p in parts if not re.fullmatch(r".*\b(?:18|19|20)\d{2}[a-z]?", p)]
    if titleish:
        return max(titleish[:4], key=len)[:280]
    return cleaned[:280]


def cache_path(kind: str, query: str) -> Path:
    digest = hashlib.sha256((kind + "\0" + query).encode()).hexdigest()
    return CACHE / kind / f"{digest}.json"


def openalex_request(kind: str, query: str, params: dict, retries: int = 4) -> dict:
    target = cache_path(kind, query)
    if target.exists():
        return json.loads(target.read_text())
    target.parent.mkdir(parents=True, exist_ok=True)
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode(params)
    request = urllib.request.Request(url, headers={"User-Agent": "EpistemicArrayResearch/0.2 (metadata discovery; no automated claims)"})
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                payload = json.load(response)
            target.write_text(json.dumps(payload))
            return payload
        except urllib.error.HTTPError as exc:
            if exc.code not in {429, 500, 502, 503, 504} or attempt == retries - 1:
                return {"error": f"HTTP {exc.code}", "results": []}
            time.sleep(1.5 * (attempt + 1))
        except Exception as exc:
            if attempt == retries - 1:
                return {"error": repr(exc), "results": []}
            time.sleep(1.0 * (attempt + 1))
    return {"results": []}


def crossref_node_request(node_id: str, query: str) -> dict:
    digest = hashlib.sha256((node_id + "\0" + query).encode()).hexdigest()
    target = CROSSREF_CACHE / f"{digest}.json"
    if target.exists():
        return json.loads(target.read_text())
    CROSSREF_CACHE.mkdir(parents=True, exist_ok=True)
    params = {
        "query.bibliographic": query,
        "rows": 8,
        "select": "DOI,title,author,published,published-online,published-print,type,container-title,URL,is-referenced-by-count",
    }
    url = "https://api.crossref.org/works?" + urllib.parse.urlencode(params)
    request = urllib.request.Request(url, headers={"User-Agent": "EpistemicArrayResearch/0.2"})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            payload = json.load(response)
        target.write_text(json.dumps(payload))
        time.sleep(1.05)
        return payload
    except Exception as exc:
        time.sleep(1.05)
        return {"error": repr(exc), "message": {"items": []}}


def crossref_doi_request(doi: str) -> dict:
    digest = hashlib.sha256(doi.lower().encode()).hexdigest()
    target = CROSSREF_CACHE / "inherited-doi" / f"{digest}.json"
    if target.exists():
        return json.loads(target.read_text())
    target.parent.mkdir(parents=True, exist_ok=True)
    url = "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="")
    request = urllib.request.Request(url, headers={"User-Agent": "EpistemicArrayResearch/0.2 (citation metadata verification)"})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            payload = json.load(response)
        target.write_text(json.dumps(payload))
        time.sleep(0.25)
        return payload
    except Exception as exc:
        time.sleep(0.25)
        return {"error": repr(exc), "message": {}}


def abstract_from_index(index: dict | None) -> str:
    if not index:
        return ""
    positions = []
    for word, locs in index.items():
        for loc in locs:
            positions.append((loc, word))
    positions.sort()
    return " ".join(word for _, word in positions)


def external_source_id(doi: str, fallback: str) -> str:
    doi = (doi or "").lower().strip().replace("https://doi.org/", "").rstrip(".")
    if doi:
        return ("EXT-DOI-" + re.sub(r"[^A-Z0-9]+", "-", doi.upper()).strip("-"))[:120]
    return fallback


def normalize_work(work: dict, discovery_query: str, discovery_path: str) -> dict:
    authors = [
        a.get("author", {}).get("display_name", "")
        for a in work.get("authorships", [])
        if a.get("author", {}).get("display_name")
    ]
    location = work.get("primary_location") or {}
    source = location.get("source") or {}
    topics = [t.get("display_name", "") for t in (work.get("topics") or []) if t.get("display_name")]
    oa_id = (work.get("id") or "").rsplit("/", 1)[-1]
    doi = (work.get("doi") or "").replace("https://doi.org/", "")
    abstract = abstract_from_index(work.get("abstract_inverted_index"))
    return {
        "external_source_id": external_source_id(doi, f"EXT-OA-{oa_id}" if oa_id else ""),
        "openalex_id": work.get("id", ""),
        "title": work.get("display_name", ""),
        "authors": "; ".join(authors),
        "publication_year": work.get("publication_year") or "",
        "publication_date": work.get("publication_date") or "",
        "work_type": work.get("type", ""),
        "venue": source.get("display_name", ""),
        "doi": doi,
        "landing_page_url": location.get("landing_page_url") or (f"https://doi.org/{doi}" if doi else work.get("id", "")),
        "open_access": (work.get("open_access") or {}).get("is_oa", False),
        "cited_by_count": work.get("cited_by_count", 0),
        "is_retracted": work.get("is_retracted", False),
        "topics": "; ".join(topics[:8]),
        "abstract_available": bool(abstract),
        "_matching_text": " ".join([work.get("display_name", ""), abstract, " ".join(topics)]),
        "discovery_query": discovery_query,
        "discovery_path": discovery_path,
        "metadata_verification": "Matched in OpenAlex; primary content not appraised",
        "appraisal_status": "Not appraised",
        "warrant_status": "NO_WARRANT",
    }


def normalize_crossref_work(item: dict, discovery_query: str, discovery_path: str = "node-level Crossref discovery") -> dict:
    title = (item.get("title") or [""])[0]
    authors = []
    for author in item.get("author") or []:
        name = " ".join(filter(None, [author.get("given", ""), author.get("family", "")])).strip()
        if name:
            authors.append(name)
    date_parts = []
    for field in ("published", "published-print", "published-online"):
        date_parts = ((item.get(field) or {}).get("date-parts") or [])
        if date_parts:
            break
    date = date_parts[0] if date_parts else []
    year = date[0] if date else ""
    date_text = "-".join(str(value).zfill(2) if index else str(value) for index, value in enumerate(date))
    doi = (item.get("DOI") or "").lower()
    source_id = external_source_id(doi, "EXT-CR-" + hashlib.sha256((title + str(year)).encode()).hexdigest()[:12].upper())
    subjects = item.get("subject") or []
    return {
        "external_source_id": source_id[:120],
        "openalex_id": "",
        "title": title,
        "authors": "; ".join(authors),
        "publication_year": year,
        "publication_date": date_text,
        "work_type": item.get("type", ""),
        "venue": (item.get("container-title") or [""])[0],
        "doi": doi,
        "landing_page_url": item.get("URL") or (f"https://doi.org/{doi}" if doi else ""),
        "open_access": False,
        "cited_by_count": item.get("is-referenced-by-count", 0) or 0,
        "is_retracted": False,
        "topics": "; ".join(subjects[:8]),
        "abstract_available": False,
        "_matching_text": " ".join([title, " ".join(subjects)]),
        "discovery_query": discovery_query,
        "discovery_path": discovery_path,
        "metadata_verification": "Matched in Crossref; primary content not appraised",
        "appraisal_status": "Not appraised",
        "warrant_status": "NO_WARRANT",
    }


SELECT = ",".join([
    "id", "display_name", "doi", "publication_year", "publication_date", "type", "primary_location", "cited_by_count",
    "authorships", "abstract_inverted_index", "topics", "open_access", "is_retracted",
])


def verify_reference(group: dict) -> dict:
    raw = group["representative"]["raw_citation"]
    doi = (group["representative"].get("doi") or "").lower().rstrip(".")
    query_title = extract_query_title(raw)
    cache_kind = "doi" if doi else "reference"
    cache_query = doi if doi else query_title
    target = cache_path(cache_kind, cache_query)
    if target.exists():
        payload = json.loads(target.read_text())
    else:
        payload = {"results": []}
    candidates = payload.get("results") or []
    best = None
    best_score = 0.0
    for candidate in candidates:
        title = candidate.get("display_name", "")
        score = max(jaccard(query_title, title), containment(query_title, title) * 0.85)
        candidate_doi = (candidate.get("doi") or "").replace("https://doi.org/", "").lower()
        if doi and candidate_doi == doi:
            score = 1.0
        if score > best_score:
            best_score = score
            best = candidate
    accepted = bool(best) and (best_score >= 0.48 or (doi and best_score == 1.0))
    crossref_work = None
    if not accepted and doi:
        crossref_payload = crossref_doi_request(doi)
        crossref_item = crossref_payload.get("message") or {}
        crossref_doi = (crossref_item.get("DOI") or "").lower()
        if crossref_doi == doi:
            crossref_work = normalize_crossref_work(crossref_item, query_title, "inherited internal bibliography; DOI verified in Crossref")
    result = {
        "canonical_reference_key": group["key"],
        "query_title": query_title,
        "raw_citation": raw,
        "internal_reference_ids": group["internal_reference_ids"],
        "citing_source_ids": group["citing_source_ids"],
        "openalex_match_score": round(best_score, 4),
        "verification_status": "Verified metadata match" if accepted or crossref_work else ("Persistent DOI inherited; metadata lookup pending" if doi else "Unresolved inherited citation; metadata lookup pending"),
        "warrant_status": "NO_WARRANT",
        "appraisal_status": "Not appraised",
    }
    if accepted:
        result["work"] = normalize_work(best, query_title, "inherited internal bibliography")
    elif crossref_work:
        result["openalex_match_score"] = 0.0
        result["work"] = crossref_work
    else:
        inherited_doi = doi or ((DOI_RE.search(raw) or [""])[0] if DOI_RE.search(raw) else "")
        result["work"] = {
            "external_source_id": external_source_id(inherited_doi, "EXT-UNRES-" + hashlib.sha256(group["key"].encode()).hexdigest()[:12].upper()),
            "openalex_id": "",
            "title": query_title,
            "authors": "",
            "publication_year": (YEAR_RE.search(raw) or [""])[0] if YEAR_RE.search(raw) else "",
            "publication_date": "",
            "work_type": "unresolved citation",
            "venue": "",
            "doi": inherited_doi,
            "landing_page_url": f"https://doi.org/{inherited_doi}" if inherited_doi else "",
            "open_access": False,
            "cited_by_count": 0,
            "is_retracted": False,
            "topics": "",
            "abstract_available": False,
            "_matching_text": query_title,
            "discovery_query": query_title,
            "discovery_path": "inherited internal bibliography; unresolved metadata",
            "metadata_verification": result["verification_status"],
            "appraisal_status": "Not appraised",
            "warrant_status": "NO_WARRANT",
        }
    return result


def group_inherited_references(refs: list[dict], internal_titles: list[str]) -> list[dict]:
    grouped = defaultdict(list)
    for ref in refs:
        raw = ref.get("raw_citation", "")
        raw_tokens = tokens(raw)
        title_overlap = max((len(raw_tokens & tokens(title)) / max(1, len(tokens(title))) for title in internal_titles), default=0.0)
        if SELF_REFERENCE_RE.search(raw) or "this source defines" in raw.lower() or title_overlap >= 0.82:
            continue
        grouped[canonical_reference_key(ref)].append(ref)
    result = []
    for key, items in grouped.items():
        representative = max(items, key=lambda r: (bool(r.get("doi")), bool(r.get("url")), len(r.get("raw_citation", ""))))
        result.append({
            "key": key,
            "representative": representative,
            "internal_reference_ids": sorted({r["internal_reference_id"] for r in items}),
            "citing_source_ids": sorted({r["citing_source_id"] for r in items}),
        })
    return result


def node_query(node: dict) -> str:
    override = FAMILY_QUERY_OVERRIDES.get(node["family"], "")
    return " ".join(filter(None, [node["title"], node.get("search_vocabulary", ""), override]))[:500]


def discover_node(node: dict) -> dict:
    query = node_query(node)
    payload = crossref_node_request(node["node_id"], query)
    works = [normalize_crossref_work(work, query) for work in ((payload.get("message") or {}).get("items") or [])]
    for work in works:
        work["node_query_score"] = round(max(
            jaccard(node["title"] + " " + node.get("search_vocabulary", ""), work["_matching_text"]),
            containment(node["title"], work["title"]) * 0.8,
        ), 4)
    works.sort(key=lambda w: (w["node_query_score"], w["cited_by_count"]), reverse=True)
    return {"node_id": node["node_id"], "query": query, "works": works[:8], "error": payload.get("error", "")}


def source_role(work: dict) -> tuple[str, str]:
    text = (work.get("title", "") + " " + work.get("topics", "")).lower()
    if re.search(r"\b(fail|failure|limitation|limits|unreliable|bias|pitfall|counterexample|impossib|critique)\b", text):
        return "Rival/limitation candidate", "Critical or limiting candidate"
    if re.search(r"\b(survey|review|overview|meta-analysis|systematic review)\b", text):
        return "Review/synthesis candidate", "Contextual candidate"
    if re.search(r"\b(measure|measurement|metric|estimat|algorithm|method|protocol|identif|reconstruct|tomograph|benchmark)\b", text):
        return "Measurement/method candidate", "Unknown pending appraisal"
    year = work.get("publication_year")
    if isinstance(year, int) and year <= 1995:
        return "Foundational precedent candidate", "Unknown pending appraisal"
    return "Conceptual or empirical precedent candidate", "Unknown pending appraisal"


def merge_work(existing: dict | None, incoming: dict) -> dict:
    """Merge duplicate metadata records keyed by DOI while preserving the richer record."""
    if not existing:
        return incoming
    def richness(work: dict) -> tuple[int, int, int, int]:
        return (
            int(work.get("metadata_verification", "").startswith("Matched in OpenAlex")),
            int(bool(work.get("authors"))) + int(bool(work.get("venue"))) + int(bool(work.get("topics"))),
            int(bool(work.get("abstract_available"))),
            len(work.get("title", "")),
        )
    primary, secondary = (incoming, existing) if richness(incoming) > richness(existing) else (existing, incoming)
    merged = dict(primary)
    for key, value in secondary.items():
        if merged.get(key) in (None, "", False, 0, []):
            merged[key] = value
    paths = {p.strip() for p in (str(existing.get("discovery_path", "")) + "; " + str(incoming.get("discovery_path", ""))).split(";") if p.strip()}
    merged["discovery_path"] = "; ".join(sorted(paths))
    return merged


def canonicalize_external_sources(records: dict[str, dict]) -> tuple[dict[str, dict], dict[str, str]]:
    """Collapse exact title-year duplicates, preferring a DOI-bearing canonical identity."""
    grouped = defaultdict(list)
    for work in records.values():
        title_key = re.sub(r"[^a-z0-9]+", "", work.get("title", "").lower())
        year_key = str(work.get("publication_year", ""))
        key = (title_key, year_key) if title_key else (work["external_source_id"], "")
        grouped[key].append(work)
    canonical: dict[str, dict] = {}
    aliases: dict[str, str] = {}
    for items in grouped.values():
        preferred = max(items, key=lambda w: (bool(w.get("doi")), bool(w.get("openalex_id")), len(w.get("authors", "")), len(w.get("title", ""))))
        canonical_id = external_source_id(preferred.get("doi", ""), preferred["external_source_id"])
        merged = None
        for item in items:
            aliases[item["external_source_id"]] = canonical_id
            merged = merge_work(merged, item)
        merged["external_source_id"] = canonical_id
        canonical[canonical_id] = merge_work(canonical.get(canonical_id), merged)
    return canonical, aliases


def main() -> None:
    CACHE.mkdir(parents=True, exist_ok=True)
    spine = json.loads(SPINE.read_text())
    refs = read_jsonl(OUT / "internal-inherited-references.jsonl")
    mappings = read_jsonl(OUT / "node-internal-passage-mappings.jsonl")
    internal_titles = [row.get("title", "") for row in read_jsonl(OUT / "internal-source-registry.jsonl") if row.get("title")]
    groups = group_inherited_references(refs, internal_titles)

    verified_refs = []
    for index, group in enumerate(groups, 1):
        try:
            verified_refs.append(verify_reference(group))
        except Exception as exc:
            verified_refs.append({"canonical_reference_key": group["key"], "verification_status": "Error", "error": repr(exc), "work": {}})
        if index % 100 == 0:
            print(f"resolved inherited reference state: {index}/{len(groups)}", flush=True)
    verified_refs.sort(key=lambda r: r["canonical_reference_key"])
    write_jsonl(OUT / "inherited-reference-verification.jsonl", verified_refs)

    node_discovery = []
    for index, node in enumerate(spine["nodes"], 1):
        try:
            node_discovery.append(discover_node(node))
        except Exception as exc:
            node_discovery.append({"node_id": node["node_id"], "query": "", "works": [], "error": repr(exc)})
        if index % 20 == 0:
            print(f"searched nodes: {index}/{len(spine['nodes'])}", flush=True)
    node_discovery.sort(key=lambda r: r["node_id"])
    write_jsonl(OUT / "node-external-discovery.jsonl", node_discovery)

    verified_by_iref = {}
    source_bibliographies = defaultdict(list)
    external_sources = {}
    for record in verified_refs:
        work = record.get("work") or {}
        if not work.get("external_source_id"):
            continue
        external_sources[work["external_source_id"]] = merge_work(external_sources.get(work["external_source_id"]), work)
        for iref in record.get("internal_reference_ids", []):
            verified_by_iref[iref] = work
        for sid in record.get("citing_source_ids", []):
            source_bibliographies[sid].append(work)
    for discovery in node_discovery:
        for work in discovery["works"]:
            if work.get("external_source_id"):
                external_sources[work["external_source_id"]] = merge_work(external_sources.get(work["external_source_id"]), work)

    external_sources, aliases = canonicalize_external_sources(external_sources)
    for work in verified_by_iref.values():
        work["external_source_id"] = aliases.get(work["external_source_id"], work["external_source_id"])
    for works in source_bibliographies.values():
        for work in works:
            work["external_source_id"] = aliases.get(work["external_source_id"], work["external_source_id"])
    for discovery in node_discovery:
        for work in discovery["works"]:
            work["external_source_id"] = aliases.get(work.get("external_source_id", ""), work.get("external_source_id", ""))

    mappings_by_node = defaultdict(list)
    for mapping in mappings:
        mappings_by_node[mapping["node_id"]].append(mapping)
    discovery_by_node = {d["node_id"]: d for d in node_discovery}
    reading_edges = []
    edge_counter = 0
    for node in spine["nodes"]:
        candidates = {}

        def admit(work: dict, path: str, internal_source_id: str = "", passage_id: str = "", inherited_ref_id: str = "", score: float = 0.0):
            nonlocal edge_counter
            ext_id = work.get("external_source_id")
            if not ext_id:
                return
            existing = candidates.get(ext_id)
            priority = {"direct passage citation": 3, "paper-level inherited bibliography": 2, "node-level external discovery": 1}.get(path, 0)
            if existing and existing["_priority"] >= priority and existing["candidate_score"] >= score:
                return
            role, polarity = source_role(work)
            candidates[ext_id] = {
                "node_id": node["node_id"],
                "external_source_id": ext_id,
                "relationship_path": path,
                "internal_source_id": internal_source_id,
                "passage_id": passage_id,
                "inherited_reference_id": inherited_ref_id,
                "source_role": role,
                "polarity": polarity,
                "candidate_score": round(score, 4),
                "appraisal_status": "Not appraised",
                "warrant_status": "NO_WARRANT",
                "review_status": "Reading candidate; exact node fit and primary content require review",
                "_priority": priority,
            }

        for mapping in mappings_by_node[node["node_id"]]:
            for iref in mapping.get("resolved_internal_reference_ids", []):
                work = verified_by_iref.get(iref)
                if work:
                    admit(work, "direct passage citation", mapping["source_id"], mapping["passage_id"], iref, 1.0)

        node_text = node["title"] + " " + node.get("search_vocabulary", "")
        internal_source_ids = {m["source_id"] for m in mappings_by_node[node["node_id"]] if m.get("candidate_strength") != "Weak retrieval candidate"}
        inherited_candidates = []
        for sid in sorted(internal_source_ids):
            for work in source_bibliographies.get(sid, []):
                score = max(jaccard(node_text, work.get("_matching_text", "")), containment(node["title"], work.get("title", "")) * 0.75)
                if score >= 0.05:
                    inherited_candidates.append((score, sid, work))
        inherited_candidates.sort(key=lambda item: (item[0], item[2].get("cited_by_count", 0), item[2].get("external_source_id", "")), reverse=True)
        for score, sid, work in inherited_candidates[:6]:
            admit(work, "paper-level inherited bibliography", sid, score=score)

        for work in discovery_by_node.get(node["node_id"], {}).get("works", []):
            if work.get("node_query_score", 0.0) >= 0.08:
                admit(work, "node-level external discovery", score=work.get("node_query_score", 0.0))

        ordered = sorted(candidates.values(), key=lambda e: (e["_priority"], e["candidate_score"], external_sources[e["external_source_id"]].get("cited_by_count", 0), e["external_source_id"]), reverse=True)
        for edge in ordered[:15]:
            edge_counter += 1
            edge.pop("_priority", None)
            edge["edge_id"] = f"EXTEDGE-{edge_counter:05d}"
            reading_edges.append(edge)

    for work in external_sources.values():
        work.pop("_matching_text", None)
    source_rows = sorted(external_sources.values(), key=lambda w: w["external_source_id"])
    write_jsonl(OUT / "external-source-registry.jsonl", source_rows)
    write_jsonl(OUT / "node-external-reading-edges.jsonl", reading_edges)

    edge_by_node = defaultdict(list)
    for edge in reading_edges:
        edge_by_node[edge["node_id"]].append(edge)
    coverage = []
    for node in spine["nodes"]:
        edges = edge_by_node[node["node_id"]]
        direct = [e for e in edges if e["relationship_path"] == "direct passage citation"]
        inherited = [e for e in edges if e["relationship_path"] == "paper-level inherited bibliography"]
        discovered = [e for e in edges if e["relationship_path"] == "node-level external discovery"]
        roles = Counter(e["source_role"] for e in edges)
        coverage.append({
            "node_id": node["node_id"],
            "title": node["title"],
            "priority_tier": node["priority_tier"],
            "review_stream": node["review_stream"],
            "direct_passage_citations": len(direct),
            "paper_level_inherited_candidates": len(inherited),
            "external_discovery_candidates": len(discovered),
            "total_external_reading_candidates": len(edges),
            "candidate_role_count": len(roles),
            "appraised_sources": 0,
            "warranted_edges": 0,
            "brittleness_state": (
                "Critical: no external candidate" if not edges
                else "High: candidates only; no direct inherited citation" if not direct
                else "High: direct citation recovered; primary appraisal absent"
            ),
            "array_status": "Seeded; not run through critical appraisal",
        })
    write_jsonl(OUT / "node-external-coverage.jsonl", coverage)

    summary = {
        "generated_date": date.today().isoformat(),
        "inherited_reference_groups": len(groups),
        "verified_inherited_metadata_matches": sum(r.get("verification_status") == "Verified metadata match" for r in verified_refs),
        "unresolved_inherited_metadata": sum(r.get("verification_status") != "Verified metadata match" for r in verified_refs),
        "node_searches": len(node_discovery),
        "node_search_errors": sum(bool(d.get("error")) for d in node_discovery),
        "external_source_records": len(source_rows),
        "node_external_reading_edges": len(reading_edges),
        "nodes_with_external_candidates": sum(c["total_external_reading_candidates"] > 0 for c in coverage),
        "nodes_with_direct_passage_citations": sum(c["direct_passage_citations"] > 0 for c in coverage),
        "appraised_sources": 0,
        "warranted_edges": 0,
        "claim_boundary": "OpenAlex and Crossref verify or discover metadata only. Every external edge is a NO_WARRANT reading candidate until primary-content appraisal establishes exact claim fit, methods, scope, and polarity.",
    }
    (OUT / "external-seed-summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

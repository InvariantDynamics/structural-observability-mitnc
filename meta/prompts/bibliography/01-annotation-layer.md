# Bibliography Annotation Layer

## Purpose

Build an annotated companion to the active `references.bib` so that every citekey carries enough substantive commentary for a reviewer, collaborator, or later-self to understand *why* the entry is in the corpus and *how* it is being used. An unannotated bibliography is adequate for compilation; it is not adequate for scholarly defense under peer review. This prompt produces the annotation layer without touching the `.bib` file itself, preserving build stability.

## Prerequisites

Read, in order:

1. [`CODEX.md`](../../../CODEX.md) — "Citation rules (strict)", especially the prohibition on inventing entries.
2. The active `references.bib` at `projects/perceptual-shadows/papers/v4/references.bib`.
3. Any prior annotated bibliographies under `projects/structural-observability-theory/bibliography/` or `docs/bibliography/`.
4. The canonical papers that cite into the `.bib`: `projects/perceptual-shadows/papers/v4/` section files, `docs/papers/structural_observability_theory.md`, `docs/papers/Structural Observability — Mathematical Foundations.md`, `docs/papers/org_curve_budgets_v2.md`.
5. Committed PDFs of cited works, wherever they live in the tree (typically under `assets/` or `docs/bibliography/`).

## Task

For every citekey in `references.bib`, produce an annotation block with the following fields:

- **Citekey** — verbatim.
- **Canonical citation** — author, year, title, venue (copied from the `.bib`, not rewritten).
- **Accessible copy** — path to a committed PDF if one exists in the repo, else `not committed` (do not link to external URLs; citations are judged by committed evidence).
- **One-sentence relevance** — why this reference is in the corpus. If you cannot articulate this from either a prior annotation or the cited work itself, mark the annotation `UNJUSTIFIED` — this is a real finding, not an embarrassment.
- **Usage map** — the specific locations in the active spine where this citekey is cited, with file path and line number. If the citekey is not cited anywhere in the active spine, mark `ORPHAN`.
- **Claim the citation supports** — the specific claim (quoted, ≤ 30 words) that the citation backs in each usage location. If a citation is used ambiguously (e.g., at the end of a paragraph covering multiple claims), name the ambiguity and pick the most defensible single anchor.
- **Classification** — one of:
  - `foundational` — a primary source the program builds on.
  - `adjacent` — related work whose territory overlaps.
  - `contested` — a position the program explicitly argues against or reframes.
  - `illustrative` — a source used for example/context, not theoretical load-bearing.
  - `provenance` — a source cited for historical/genealogical reasons.
- **Tension note** — if the cited work and the program are in any tension (terminological, methodological, metaphysical), record the tension in one sentence. "No tension" is an acceptable answer but requires justification.

Produce:

1. **The annotated bibliography** at `projects/perceptual-shadows/papers/v4/references-annotated.md`, sorted by citekey, every entry populated. This file is the annotation layer; `references.bib` remains the build-critical source.
2. **A coverage report** at `meta/reports/bibliography-coverage-{{YYYY-MM-DD}}.md` summarizing: total entries, count committed as PDFs, count with prior annotations, count marked `UNJUSTIFIED`, count marked `ORPHAN`, classification breakdown.
3. **A recommended-action list** inside the coverage report: for each `UNJUSTIFIED` and each `ORPHAN`, the concrete next step — cite the work in a specific location, demote to an "archive" section of the bibliography, or remove from the active bibliography in a follow-up cleanup task.

## Governance constraints

- Do **not** edit `references.bib`. The annotation layer is a separate Markdown file.
- Do **not** invent access details, page numbers, or abstracts for entries whose PDFs are not committed. If the only source material is the `.bib` entry, work from that alone and mark the relevance note accordingly.
- Do **not** retroactively reinterpret a citation to rescue an orphan. An orphan is a finding — either the citation is relevant and belongs in the spine (then propose where), or it is not and belongs in a cleanup queue.
- Do **not** soften `UNJUSTIFIED` markers. A reviewer-defensible bibliography is one where every entry earns its place; unearned entries must be visible.

## Output specification

Two files:

1. `projects/perceptual-shadows/papers/v4/references-annotated.md` — full annotation layer.
2. `meta/reports/bibliography-coverage-{{YYYY-MM-DD}}.md` — summary and recommended actions.

Use a consistent per-entry template so the annotated file is machine-parseable for future extensions (e.g., a script that flags new `references.bib` entries lacking annotations).

## Quality gates

- Every citekey in `references.bib` appears in the annotated file exactly once.
- Every `Usage map` entry resolves to the file and line shown.
- No `One-sentence relevance` is generic filler ("discusses related concepts"). Either substantive or `UNJUSTIFIED`.
- The coverage report's recommended-action list is actionable, not aspirational.

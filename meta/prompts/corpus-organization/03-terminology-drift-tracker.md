# Terminology Drift Tracker

## Purpose

Detect and document terminology shifts across the corpus — especially between legacy v3 Perceptual Shadows material, the v4 scaffold, the DGF reframing (formerly IFM), and the ongoing Decision Strings / PSST / mesh coherence workshop material. Where the **Primitive Consistency Check** prompt focuses narrowly on the six core primitives, this prompt covers the broader lexical surface: secondary technical terms, schematic names, and operational vocabulary.

## Prerequisites

Read, in order:

1. [`CONTEXT.md`](../../../CONTEXT.md) and [`CODEX.md`](../../../CODEX.md).
2. [`meta/decisions/2026-01-ifm-to-dgf-migration.md`](../../decisions/2026-01-ifm-to-dgf-migration.md) — the canonical record of the IFM → DGF reframing.
3. Any other `meta/decisions/*.md` that touch naming.
4. The current DGF master plan at `projects/decision-geometry-framework/frameworks/01-decision-geometry-master-plan.md`.
5. The v4 Perceptual Shadows main file and its section files at `projects/perceptual-shadows/papers/v4/`.
6. The legacy v3 appendices inside `ARCHIVED-perceptual_shadows_with_genealogy_compiled_package/` for the v3 vocabulary baseline.
7. Every file under `docs/papers/inbox/` — these workshop pieces are the most likely origin of new vocabulary.

## Task

1. **Build a lexical baseline.** For each of the following term families, collect every surface form that appears anywhere in the corpus, with counts per location (canonical vs exploratory vs archived):
   - MOF family: `MOF`, `Mutual Observability Field`, `mutual-observability`, `MOFrame`, `observability field` (generic).
   - Shadow family: `Perceptual Shadow`, `shadow field`, `projective shadow`, `shadow region`.
   - Time family: `Dimensional-Time`, `dim-time`, `projection time`, any other time-like constructs.
   - Curvature family: `noise-as-curvature`, `curvature budget`, `organizational curvature`, `projection mismatch`.
   - Decision family: `decision string`, `decision trajectory`, `geodesic decision path`, `decision geometry`.
   - Framework family: `IFM`, `Integrated Forces Model`, `DGF`, `Decision Geometry Framework`.
   - Emerging family: `PSST`, `Post-Sacrificial Systems Theory`, `mesh coherence`, `projection discipline`, `abstraction mobility`, `navigability`.
2. **Classify each surface form** as `canonical`, `deprecated`, `superseded`, `emerging`, or `ambiguous`. Cite a decision record, a governance document, or an explicit marker in the source to justify anything other than `ambiguous`.
3. **Produce a supersession graph.** For every deprecated/superseded term, record the canonical replacement and the authoritative source of the replacement. If a term has no clear replacement, flag it.
4. **Flag co-occurrence violations.** Identify every file in which a deprecated term co-occurs with its canonical replacement, or in which two supposedly-equivalent terms are used interchangeably. These are the leading indicators of future reader confusion.
5. **Propose a controlled vocabulary.** In a final section, draft a controlled-vocabulary table that could be adopted repo-wide: canonical term → accepted abbreviation → status → authoritative source. Present it as a proposal, not a fait accompli.

## Governance constraints

- Do **not** rename or edit any file. The output is a report + proposal.
- Do **not** declare a term `deprecated` without either (a) a decision record or (b) a clear statement in [`CONTEXT.md`](../../../CONTEXT.md) or [`CODEX.md`](../../../CODEX.md). Where neither exists, the term is `ambiguous`, and adopting it as deprecated requires a new decision record.
- Do **not** normalize legacy v3 or archived material. Flag its terminology for awareness; do not treat it as a violation.
- When proposing the controlled vocabulary, respect the core primitives as immutable. The vocabulary table may add structure around them but must not redefine them.

## Output specification

Write the report to `meta/reports/terminology-drift-{{YYYY-MM-DD}}.md`. Structure:

```
# Terminology Drift Report — {{date}}

## Summary
{{total surface forms tracked, count of deprecated-still-in-use, count of co-occurrence violations, count of ambiguous terms needing adjudication}}

## Lexical baseline
{{one table per term family}}

## Supersession graph
{{list of deprecated → canonical pairs with authoritative sources}}

## Co-occurrence violations
{{file-by-file list of interchangeable-usage cases}}

## Proposed controlled vocabulary
{{table: canonical term | abbreviation | status | authoritative source}}

## Recommended decision records
{{list of new meta/decisions/ records that would need to exist for the proposal to be adoptable}}
```

## Quality gates

- Every surface-form count is reproducible from a grep of the working tree (spot-check three families).
- Every `deprecated` classification cites a governance source.
- The supersession graph has no cycles.
- The proposed controlled vocabulary contains **no** silent redefinition of the six core primitives.
- The recommended decision records section is concrete: each item names the file that would be created and the question it would resolve.

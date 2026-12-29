# Primitive Consistency Check

## Purpose

Verify that the six core primitives of the Structural Observability research program — **Mutual Observability Field (MOF)**, **Perceptual Shadow**, **Dimensional-Time**, **Noise as curvature induced by projection**, **Structural Observability**, and **Decision Strings / Decision Trajectories** — are used consistently across the canonical spine. Surface drift, silent redefinition, or terminological substitution (e.g., "observability field" standing in for "Mutual Observability Field").

## Prerequisites

Read, in order:

1. [`CONTEXT.md`](../../../CONTEXT.md), especially the "Core primitives" section.
2. [`CODEX.md`](../../../CODEX.md), especially the rule that refactoring a primitive requires a decision record, a consistent spine update, and an `INVENTORY.md` note.
3. The four artifacts that jointly define the primitives (find and read the *current* canonical versions — do not rely on cached memory):
   - `docs/papers/structural_observability_theory.md`
   - `docs/papers/Structural Observability — Mathematical Foundations.md`
   - `docs/papers/org_curve_budgets_v2.md`
   - `projects/perceptual-shadows/papers/v4/main.tex` and its included section files
4. Every decision record under `meta/decisions/`.

## Task

For each of the six primitives, do the following:

1. **Locate the canonical definition.** Identify the single passage in a single document that should be treated as authoritative. If multiple candidates exist, name them and explain which you are treating as authoritative and why — grounded in [`CONTEXT.md`](../../../CONTEXT.md) or a decision record, not personal aesthetics.
2. **Enumerate every use.** Grep the repository (excluding `archive/`, `ARCHIVED-*`, and `exploratory/` unless they shadow a canonical file) for every substantive reference to the primitive — not just the exact phrase, but near-synonyms (e.g., `observability field`, `mutual-observability`, `MOF`, `MOFrame`).
3. **Extract the local definition or usage.** For each occurrence, copy the sentence in which it appears (plus one sentence of context if needed) and note the path and line number.
4. **Classify each usage** as one of:
   - `canonical` — matches the authoritative definition.
   - `consistent-derivative` — uses the primitive correctly in an applied context; no redefinition.
   - `drift` — subtly shifts the meaning (e.g., from "mutual" to "generic" observability field).
   - `silent-redefinition` — introduces a new definition without a decision record.
   - `legacy` — appears in archived / v3 material and is not expected to match current usage.
5. **Produce a drift report** for each primitive with: authoritative source, count of each classification, and a bulleted list of every `drift` and `silent-redefinition` occurrence with its path, line, and the specific tension.

## Governance constraints

- Do **not** edit any source file during this task. The output is a read-only report. Proposed fixes live in a follow-up prompt.
- Do **not** retroactively normalize terminology in v3 / archived material. Those are immutable for provenance; flag legacy usages but do not treat them as drift.
- Do **not** invent a canonical definition where none exists. If you judge that a primitive lacks a clear canonical definition (a real risk for **Dimensional-Time** and possibly **Decision Strings** per the current state of the corpus), say so explicitly and recommend that a new decision record be opened under `meta/decisions/`.

## Output specification

Write the report to `meta/reports/primitive-consistency-{{YYYY-MM-DD}}.md`. Structure:

```
# Primitive Consistency Report — {{date}}

## Executive summary
{{3-5 bullets: total primitives checked, total drift occurrences, top-priority fixes}}

## Per-primitive findings
### Mutual Observability Field (MOF)
- **Authoritative source:** …
- **Occurrence counts:** canonical N, consistent-derivative N, drift N, silent-redefinition N, legacy N
- **Drift list:** …
- **Recommended action:** …

{{repeat for each primitive}}

## Cross-cutting observations
{{patterns across primitives — e.g., a specific document is a repeat offender}}

## Recommended follow-up
{{ordered list of follow-up tasks, each referencing an existing prompt or recommending a new one}}
```

## Quality gates

The report is acceptable only if **all** of the following hold:

- Every occurrence listed resolves to the file and line shown (sanity-check at least five randomly-chosen entries).
- No classification is given without the quoted sentence that justifies it.
- The authoritative definition for each primitive is either pinpointed to a single document-and-section or explicitly declared absent.
- The cross-cutting observations section names specific documents, not vague trends.
- The follow-up list is actionable: each item names the prompt to invoke and the target file(s).

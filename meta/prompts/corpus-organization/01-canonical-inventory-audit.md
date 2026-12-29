# Canonical Inventory Audit

## Purpose

Produce or refresh an authoritative `INVENTORY.md` that classifies every non-trivial artifact in the Structural Observability monorepo as **canonical**, **exploratory**, **archived**, or **operational**, and flags ambiguous cases for human adjudication. This is the foundation on which every other governance task (primitive consistency, terminology drift, archive discipline) depends.

## Prerequisites

Read, in order:

1. [`CONTEXT.md`](../../../CONTEXT.md) — the stated repository intent, the canonical spine, and the core primitives.
2. [`CODEX.md`](../../../CODEX.md) — authority rules, especially the rule that a file marked **canonical** in `INVENTORY.md` must be edited rather than duplicated.
3. [`README.md`](../../../README.md) and [`PROJECTS.md`](../../../PROJECTS.md) — the monorepo project map.
4. Any existing `INVENTORY.md` at the repo root or inside project folders.
5. [`ROLLBACK_AUDIT.md`](../../../ROLLBACK_AUDIT.md) — so you do not silently reintroduce artifacts that were deliberately rolled back.
6. Every `meta/decisions/*.md` file.

## Task

Walk the tree under each of: `projects/`, `docs/`, `framework/`, `controls/`, `observability/`, `exploratory/`, `archive/`, `ARCHIVED-*`, and `originals/`. For each substantive artifact (prose document ≥ 500 words, any `.tex` / `.bib` / `.ipynb`, any figure referenced from a paper, any decision record), record:

- **Path** (repo-relative).
- **Classification**: `canonical` | `exploratory` | `archived` | `operational` | `ambiguous`.
- **Project** it belongs to (one of the six in [`PROJECTS.md`](../../../PROJECTS.md), or `cross-cutting`).
- **Flagship role**: is this the canonical definition of a primitive, the flagship paper of a project, a derivative essay, a workshop piece, an experiment, a release bundle, or supporting material?
- **Supersession relation**: if this artifact supersedes or is superseded by another, record both paths.
- **Last substantive revision** (from `git log --follow -1 --format=%cs`).
- **One-line summary** (≤ 25 words), written from the artifact itself, not paraphrased from a sibling.

Then produce four sections:

1. **Canonical spine** — one list, in reading order, of the artifacts a new collaborator should read first.
2. **Project tables** — one table per project, listing every artifact with its classification and flagship role.
3. **Supersession map** — a directed list of `A supersedes B` pairs.
4. **Ambiguous cases** — every artifact you could not confidently classify, with a one-paragraph note explaining the ambiguity and the specific human decision needed.

## Governance constraints

- Do **not** reclassify anything currently marked `canonical` without a corresponding decision record. If you believe a reclassification is warranted, surface it only in the **Ambiguous cases** section.
- Do **not** move files as part of this task. Inventory is read-only. Moves belong to a follow-up task with its own decision record.
- Do **not** invent summaries. If you cannot open or parse a file, mark its summary `TODO: unreadable — {{reason}}`.
- When a file exists in more than one location (e.g., root, `docs/`, `originals/`), treat `docs/` as authoritative per [`CODEX.md`](../../../CODEX.md) and note the duplicates as supersession candidates.

## Output specification

Write the inventory to `INVENTORY.md` at the repo root (overwriting if it exists, preserving any hand-authored top-matter). Use GitHub-flavored Markdown. Tables must be sorted by path within each project. Include a top block with: generation date, total artifact count by classification, and a pointer to this prompt as the source of the procedure.

## Quality gates

The output is acceptable only if **all** of the following hold:

- Every path in the inventory resolves to a file that exists in the working tree.
- No citation or primitive definition has been invented, paraphrased, or merged across sources.
- Every `canonical` artifact traces to either (a) its explicit listing in [`CONTEXT.md`](../../../CONTEXT.md), (b) a `meta/decisions/*.md` record, or (c) a governance signal in [`CODEX.md`](../../../CODEX.md). Otherwise it goes in **Ambiguous cases**.
- The **Ambiguous cases** section is not empty if any ambiguity exists. Silent classifications are a failure mode.
- A human reviewer can, using only the inventory, locate the flagship artifact for each of the six projects within thirty seconds.

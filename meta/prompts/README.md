# Prompts Library — Structural Observability Research Program

This library contains **PhD-level operational prompts** for working with the Structural Observability research monorepo. Each prompt is a self-contained briefing that an agent (or a human collaborator in a focused session) can execute without pre-loaded context, producing artifacts that respect the governance rules in [`CODEX.md`](../../CODEX.md) and the canonical spine described in [`CONTEXT.md`](../../CONTEXT.md).

## How to use

1. Identify the task at hand (e.g., "I need to audit primitive definitions for drift").
2. Open the relevant prompt file from the taxonomy below.
3. Paste the prompt into a fresh agent/LLM session, substituting the `{{variables}}` marked inside.
4. Supply the read-first files listed under **Prerequisites** as context.
5. Check the agent's output against the **Quality gates** section before merging or citing.

These prompts **are not** a substitute for human judgment on theoretical substance. They are scaffolds that enforce discipline — vocabulary consistency, citation integrity, archival hygiene, paper-craft conventions — so that intellectual attention stays on the hard questions.

## Taxonomy

### 1. Corpus organization
Tools for keeping the repository coherent as it grows.

- [`corpus-organization/01-canonical-inventory-audit.md`](corpus-organization/01-canonical-inventory-audit.md) — Produce/refresh an authoritative inventory of canonical vs. exploratory vs. archived artifacts.
- [`corpus-organization/02-primitive-consistency-check.md`](corpus-organization/02-primitive-consistency-check.md) — Verify the six core primitives are used consistently across the spine.
- [`corpus-organization/03-terminology-drift-tracker.md`](corpus-organization/03-terminology-drift-tracker.md) — Detect and document terminology shifts, especially between legacy v3 and current v4 material.

### 2. Academic writing
Prompts for the craft of formal scholarship.

- [`academic-writing/01-abstract-forging.md`](academic-writing/01-abstract-forging.md) — Generate and iterate abstract candidates for a target paper and venue.
- [`academic-writing/02-literature-review-synthesis.md`](academic-writing/02-literature-review-synthesis.md) — Synthesize a domain literature review grounded in the committed bibliography.
- [`academic-writing/03-theorem-lemma-scaffolding.md`](academic-writing/03-theorem-lemma-scaffolding.md) — Convert prose claims into structured theorem/lemma/proof scaffolds.

### 3. Drafting and migration
Prompts for moving material through the research pipeline.

- [`drafting/01-inbox-to-canonical-migration.md`](drafting/01-inbox-to-canonical-migration.md) — Promote a workshop/diagnostic piece from `docs/papers/inbox/` toward a canonical paper.
- [`drafting/02-markdown-to-latex-conversion.md`](drafting/02-markdown-to-latex-conversion.md) — Convert a canonical Markdown paper into the v4 LaTeX scaffold.
- [`drafting/03-dimensional-time-reconciliation.md`](drafting/03-dimensional-time-reconciliation.md) — Reconcile Dimensional-Time between legacy v3 appendices and the v4 main spine.

### 4. Bibliography and citation
Prompts for reference integrity.

- [`bibliography/01-annotation-layer.md`](bibliography/01-annotation-layer.md) — Build an annotated companion to the active `references.bib`.
- [`bibliography/02-citation-coverage-audit.md`](bibliography/02-citation-coverage-audit.md) — Audit whether every non-trivial claim in a target paper has supporting citations.

### 5. Peer review and pre-submission
Prompts for adversarial stress-testing before submission.

- [`peer-review/01-adversarial-referee-simulation.md`](peer-review/01-adversarial-referee-simulation.md) — Run a multi-voice hostile referee pass against a near-final manuscript.
- [`peer-review/02-claims-to-evidence-map.md`](peer-review/02-claims-to-evidence-map.md) — Build a traceable map from every claim in a paper to its supporting evidence (citation, proof, or experiment).

## Governance conformance

Every prompt in this library respects the following non-negotiable rules from [`CODEX.md`](../../CODEX.md):

- **No invented citations.** References come only from the committed bibliography, annotated bibliographies, or committed PDFs.
- **Primitives are stable.** MOF, Perceptual Shadow, Dimensional-Time, Noise-as-curvature, Structural Observability, and Decision Strings are not silently redefined. Changes require a decision record under `meta/decisions/`.
- **Archive, do not delete.** Superseded material is moved to `archive/` with a stub, not removed.
- **Canonical beats sibling draft.** When multiple versions exist, `docs/` is authoritative.

## Extending the library

New prompts should follow the shared format (see any existing file): **Purpose**, **Prerequisites**, **Task**, **Governance constraints**, **Output specification**, **Quality gates**. Keep each prompt self-contained — an agent invoked cold must be able to execute it from the prompt plus the listed prerequisites alone.

When adding a new category, add a section to this README and cross-link. When retiring a prompt, move it to `meta/prompts/archive/` with a stub, matching the repo-wide archival discipline.

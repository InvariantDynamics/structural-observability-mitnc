# Inbox → Canonical Migration

## Purpose

Promote a workshop, diagnostic, or whitepaper piece currently sitting in `docs/papers/inbox/` toward canonical publication status. "Promotion" here is a multi-step discipline: the piece must first earn its canonical status through primitive-consistency audit, citation grounding, theorem scaffolding, and decision-record creation. This prompt produces the full promotion dossier — not a final paper, but a package from which a final paper can be built with one more focused drafting pass.

## Prerequisites

Read, in order:

1. [`CONTEXT.md`](../../../CONTEXT.md) and [`CODEX.md`](../../../CODEX.md).
2. The source piece: `{{INBOX_PATH}}` (e.g., `docs/papers/inbox/workshop_decision_string_theory.md`).
3. The canonical primitive sources listed in [`CONTEXT.md`](../../../CONTEXT.md).
4. The target canonical-paper exemplar: `docs/papers/structural_observability_theory.md` (for structural comparison).
5. Any existing `meta/decisions/` records touching the source piece's subject matter.
6. The output of the **Primitive Consistency Check** prompt if a recent report exists in `meta/reports/`.

## Variables

- `{{INBOX_PATH}}` — repo-relative path to the source piece.
- `{{TARGET_PROJECT}}` — which of the six projects the promoted paper will belong to.
- `{{TARGET_FORM}}` — one of: `essay` (stays in markdown, lives in `docs/essays/` or the project's essays folder), `framework document` (lives in a project's `frameworks/`), `formal paper` (markdown or LaTeX, lives in a project's `papers/`).

## Task

1. **Faithfully read the source piece.** Summarize in 200 words what it claims, what it does not claim, what its central construct is, and what its exploratory character is. Do not paraphrase the author's voice into something more polished; capture it accurately first.
2. **Primitive audit.** List every core primitive invoked by the source. For each, check whether the source's usage matches the canonical definition. Flag any drift or silent redefinition. If the source introduces a new construct (e.g., PSST, mesh coherence, abstraction mobility), name it explicitly and mark it as `emerging concept — requires decision record for canonical adoption`.
3. **Citation grounding.** Walk the source's claims. For each non-trivial claim, identify whether supporting literature exists in the committed bibliography. Produce:
   - A list of claims with citations already present in the bibliography (and the citekeys to use).
   - A list of claims that will require `[CITATION-NEEDED]` markers, each with a specific description of the kind of reference required.
4. **Structural scaffold.** Using the **Theorem / Lemma Scaffolding** prompt's method, produce a claim inventory for the source. Classify each claim as `definition`, `lemma`, `theorem`, `empirical-generalization`, `undefended-intuition`, etc. Identify which undefended-intuition claims must be either demoted or removed before the piece can be called canonical.
5. **Draft a decision record.** Produce a `meta/decisions/{{YYYY-MM-DD}}-promote-{{slug}}.md` file stating:
   - The piece being promoted, from which path to which path.
   - What new construct (if any) is being adopted as canonical, and the authoritative definition it receives.
   - How the new construct relates to the six core primitives (extension, instantiation, orthogonal).
   - Who signs off (to be filled by a human).
   - What retires or supersedes (if anything).
6. **Produce the promotion dossier.** A single markdown file at `meta/reports/promotion-{{slug}}-{{YYYY-MM-DD}}.md` containing:
   - Faithful read (step 1).
   - Primitive audit (step 2).
   - Citation-grounding tables (step 3).
   - Structural scaffold (step 4).
   - Draft decision record (step 5, quoted inline plus written as its own file).
   - A recommended next action: either `promote` (and the specific drafting tasks remaining), `rework` (and the specific issues blocking promotion), or `retain as exploratory` (with a justification that does not merely defer the question).

## Governance constraints

- Do **not** move `{{INBOX_PATH}}` out of `docs/papers/inbox/` as part of this task. Promotion is proposed here, not executed. The actual move happens only after the decision record is signed off.
- Do **not** silently canonicalize an emerging construct. If the source introduces a new primitive-like construct, the decision record must explicitly acknowledge it as a new addition to the canonical vocabulary.
- Do **not** invent citations to paper over citation gaps in the source. `[CITATION-NEEDED]` markers are the correct response.
- Do **not** rewrite the source's substantive argument during this task. The dossier is about *whether and how* to promote; actual rewriting is a later, focused task.
- Respect the rollback discipline: before proposing promotion, check [`ROLLBACK_AUDIT.md`](../../../ROLLBACK_AUDIT.md) to ensure the piece was not previously promoted and rolled back.

## Output specification

Two files:

1. `meta/reports/promotion-{{slug}}-{{YYYY-MM-DD}}.md` — the dossier.
2. `meta/decisions/{{YYYY-MM-DD}}-promote-{{slug}}.md` — the draft decision record, with sign-off block left blank for a human.

The dossier links to the draft decision record and to the source. The decision record is runnable as-is if the human signs it off.

## Quality gates

- The faithful read does not improve or polish the source; it represents it accurately.
- Every new construct adopted by the promotion has an explicit definition in the decision record, or is left pending with a clearly stated reason.
- Every citation in the final recommended draft is grounded in the committed bibliography, or flagged with a `[CITATION-NEEDED]` marker routed to a bib-gaps report.
- The recommended next action is not a hedge. `rework` and `retain as exploratory` are both acceptable outcomes; "promote with concerns" is not.

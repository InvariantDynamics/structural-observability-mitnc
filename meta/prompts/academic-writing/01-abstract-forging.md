# Abstract Forging

## Purpose

Produce three rigorously distinct abstract candidates for a target paper, each tuned to a specified venue/audience, and iterate against explicit critique criteria until one is defensible at submission quality. The aim is not a single "best" abstract but a decision — a defensible choice among characterized alternatives.

## Prerequisites

Read, in order:

1. [`CONTEXT.md`](../../../CONTEXT.md) — the canonical spine and the core primitives the abstract must not silently redefine.
2. The full target manuscript: `{{PAPER_PATH}}` (e.g., `projects/perceptual-shadows/papers/v4/main.tex`, `docs/papers/structural_observability_theory.md`).
3. The authoritative definitions of any primitives the paper invokes, located per the **Primitive Consistency Check** report if available, else from the sources listed in [`CONTEXT.md`](../../../CONTEXT.md).
4. At least three abstracts published at the target venue `{{VENUE}}` in the last five years, for calibration of register, length, and style. Read these; do not cite them in the abstract itself.

## Variables

- `{{PAPER_PATH}}` — repo-relative path to the paper.
- `{{VENUE}}` — target venue (journal or conference) with its stated abstract constraints (length, structured vs. unstructured).
- `{{AUDIENCE}}` — one of: `theoretical`, `applied / practitioner`, `interdisciplinary generalist`. Governs which results are foregrounded.
- `{{WORD_BUDGET}}` — enforced ceiling (respect venue rules if they are stricter).

## Task

1. **Extract the paper's contribution claims.** From the manuscript, identify (a) the central problem, (b) the main theoretical / empirical contribution, (c) the key novel construct introduced, (d) the relationship to prior work, (e) the principal evidence or proof technique, (f) the scope of applicability and the stated limitations. Quote the sentence(s) in the paper that support each, with line/section references. If a claim is not explicitly supported in the manuscript, mark it `NOT IN PAPER` — do not smuggle it into the abstract.
2. **Forge three candidate abstracts**, each within `{{WORD_BUDGET}}`. They must be *genuinely* distinct in emphasis — not the same abstract with synonym substitutions. Suggested axes:
   - **Candidate A — Theoretical contribution first.** Leads with the formal construct and its properties; empirical or applied payoff arrives late.
   - **Candidate B — Problem-and-consequence first.** Leads with the observational/interpretive problem in complex socio-technical systems and the practical stakes; formal machinery arrives mid-abstract.
   - **Candidate C — Bridge abstract.** Explicitly positions the paper between two existing literatures, foregrounding the bridge itself as the contribution.
3. **Characterize each candidate** along six dimensions: opening hook, foregrounded contribution, implicit audience, risks (e.g., "may feel overclaimed to mathematicians"), the venue norms it conforms/does-not-conform to, and the one sentence a skeptical reader would push back on first.
4. **Run an adversarial pass.** For each candidate, write the single sharpest referee objection an abstract of that shape would invite, in one sentence. Then revise the candidate — if possible — to defuse the objection without resorting to hedging language. If the objection cannot be defused without changing the paper itself, say so and escalate it as a substantive issue, not an abstract-wording issue.
5. **Recommend.** Given `{{VENUE}}` and `{{AUDIENCE}}`, recommend one candidate with a two-paragraph justification that names both (a) the comparative advantage and (b) the specific risk being accepted.

## Governance constraints

- The abstract makes no claim that is not directly supported by the manuscript. Any claim marked `NOT IN PAPER` in step 1 cannot appear in any candidate unless the paper is first amended.
- The abstract does not introduce a primitive not already defined in [`CONTEXT.md`](../../../CONTEXT.md) or in a committed decision record. Emerging concepts (e.g., PSST, mesh coherence) that are still in `docs/papers/inbox/` may be mentioned only if the paper itself is the document promoting them to canonical.
- Citations do **not** appear in abstracts. The paper's bibliographic positioning is summarized, not quoted.
- Write crisp scholarly English. No rhetorical questions, no "In this paper we…" if the venue discourages it, no hedging that weakens a defensible claim.

## Output specification

Write the deliverable to `{{PAPER_DIR}}/abstract-candidates-{{YYYY-MM-DD}}.md`, where `{{PAPER_DIR}}` is the directory containing the manuscript. Structure:

```
# Abstract candidates — {{paper title}}

## Target
- Venue: {{VENUE}}
- Audience: {{AUDIENCE}}
- Word budget: {{WORD_BUDGET}}

## Contribution extraction
{{the six items from step 1, each with a paper-internal citation}}

## Candidate A — {{characterization}}
{{abstract text}}

### Characterization
{{the six dimensions}}

### Adversarial pass
- Objection: …
- Revision: …

{{repeat for B and C}}

## Recommendation
{{two paragraphs}}
```

## Quality gates

- Every claim in every candidate maps to a paper-internal citation in the contribution extraction section.
- The three candidates are not rewordings of each other — independent readers could recognize distinct emphases.
- The word budget is respected to the character.
- Any `NOT IN PAPER` claim is surfaced as a manuscript issue, not hidden behind abstract hedging.
- The recommendation does not read as a politician's choice — the advantage and the accepted risk are both named.

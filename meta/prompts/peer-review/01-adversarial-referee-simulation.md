# Adversarial Referee Simulation

## Purpose

Run a multi-voice hostile referee pass against a near-final manuscript, surfacing the objections that a venue's reviewers are most likely to raise. The simulation is explicitly adversarial: its value comes from *steelmanning* plausible critics, not from a sympathetic read. The deliverable is a structured referee file plus a recommended author-response plan; the goal is to prevent surprise at the submission stage, not to rehearse defenses.

## Prerequisites

Read, in order:

1. [`CONTEXT.md`](../../../CONTEXT.md) and [`CODEX.md`](../../../CODEX.md).
2. The target manuscript: `{{PAPER_PATH}}`.
3. The annotated bibliography companion (if available).
4. The citation coverage audit for this paper (if available). If not, either run the **Citation Coverage Audit** prompt first or accept the audit's absence as a self-imposed handicap and note it.
5. The `structural_observability_research_assessment_and_strategic_guidance.md` at the repo root for the principal investigator's own acknowledged risk areas.

## Variables

- `{{PAPER_PATH}}` — repo-relative path.
- `{{VENUE}}` — target venue.
- `{{REFEREE_PERSONAE}}` — at least three distinct reviewer personae. The defaults below are a strong starting set for this corpus; substitute as appropriate for the venue:
  - **Persona 1 — The mathematical purist.** Wants every proof obligation discharged, every hand-wave removed, every metaphor either formalized or demoted to expository language.
  - **Persona 2 — The empiricist skeptic.** Wants every generalization grounded in evidence, distrusts structural / geometric analogy unless it does predictive or explanatory work that a simpler model cannot.
  - **Persona 3 — The interdisciplinary generalist.** Will cross-read into nearby fields (cybernetics, active inference, information geometry, complex systems, historiography) and ask why *those* literatures are not cited or why their conclusions are overruled.
  - **Optional Persona 4 — The program-internal skeptic.** Familiar with the Structural Observability corpus, pushes on internal consistency: primitive drift, unsupported extensions, claims that weaken the flagship paper.

## Task

1. **Contextualize each persona.** In one paragraph per persona, describe what a reviewer of that kind is likely reading for, the moves they habitually make, and the failure modes they are known for (e.g., Persona 1 may fail to engage with philosophical claims; Persona 2 may resist any non-empirical contribution).
2. **Produce independent reviews.** Each persona writes a standalone review:
   - **Summary of what the paper claims** — in the persona's own voice, as a test of whether the paper communicated clearly.
   - **Strengths** — a short, honest list.
   - **Major objections** — the substantive reasons the persona would recommend rejection or major revision. Each objection must (a) quote the passage that triggers it, (b) name the specific criterion being violated, and (c) suggest what would be required to resolve it.
   - **Minor issues** — typography, citation errors, hedging language, overclaim / underclaim.
   - **Recommendation** — `accept` / `minor revision` / `major revision` / `reject`.
3. **Cross-persona synthesis.** After all three (or four) independent reviews are written, produce a synthesis identifying:
   - **Convergent objections** — issues raised by multiple personae. These are highest priority.
   - **Persona-specific blind spots** — concerns only one persona raises; judge which deserve engagement.
   - **Mutually canceling critiques** — where one persona wants more formalism and another wants less, force a decision about which constituency the paper serves.
4. **Author response plan.** For every major objection, draft one of:
   - `defuse-by-edit` — the specific edit to the manuscript that would address the objection without weakening the contribution. Include the proposed revised passage.
   - `defend-as-is` — the specific argument the author will deploy if the reviewer raises this objection. Quote the manuscript passage that already responds to it.
   - `accept-and-reduce-scope` — the claim the author should retract or narrow to defuse the objection honestly.
   - `escalate-to-rework` — the issue is a substantive research gap, not a writing problem; it requires work outside the current submission cycle.

## Governance constraints

- Do **not** soften the personae in sympathy with the manuscript. A steelmanned objection that the paper cannot answer is a finding, not a failure of the simulation.
- Do **not** invent citations when a persona raises missing-literature concerns. Instead, record the concern as a bib-gaps item — the persona is asking for real references, not for the agent to fill in plausible-sounding ones.
- Do **not** rewrite the manuscript. Response-plan drafts are *proposals*, not applied edits.
- Do **not** collapse the personae into a single composite reviewer. The independence of the three reviews is where the signal lives.

## Output specification

Write the deliverable to `meta/reports/referee-sim-{{paper-slug}}-{{YYYY-MM-DD}}.md`. Structure:

```
# Adversarial referee simulation — {{paper title}}

## Setup
- Manuscript: {{PAPER_PATH}}
- Venue: {{VENUE}}
- Personae: {{list}}

## Persona contexts
{{one paragraph each}}

## Independent reviews

### Review 1 — The mathematical purist
{{full review}}

{{repeat}}

## Cross-persona synthesis
### Convergent objections
### Persona-specific blind spots
### Mutually canceling critiques

## Author response plan
{{objection-by-objection plan with quoted proposed edits}}

## Residual risks
{{objections the plan cannot fully defuse; acknowledged pre-submission risks}}
```

## Quality gates

- Each review names at least two major objections (a zero-objection review is a failure of the simulation, not a compliment to the paper).
- Every objection cites a specific passage from the manuscript.
- The synthesis identifies at least one convergent objection, or explicitly justifies why none exists.
- Every major objection has a response-plan entry.
- The residual-risks section is populated. Submitting without any acknowledged residual risk is a sign the simulation was run too sympathetically.

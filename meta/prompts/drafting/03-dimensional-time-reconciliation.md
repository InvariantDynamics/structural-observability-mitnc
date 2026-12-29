# Dimensional-Time Reconciliation

## Purpose

Reconcile the status of **Dimensional-Time** — a core primitive per [`CONTEXT.md`](../../../CONTEXT.md) yet currently absent from the v4 Perceptual Shadows main spine and preserved only in archived v3 appendices. This prompt produces a *reconciliation proposal*, not a unilateral redefinition. The output is the material a human editor or principal investigator needs in order to decide whether to (a) reintegrate Dimensional-Time into the v4 spine, (b) formally deprecate it and update [`CONTEXT.md`](../../../CONTEXT.md), or (c) retain it as a canonical primitive that lives only in a companion document.

## Prerequisites

Read, in order:

1. [`CONTEXT.md`](../../../CONTEXT.md) — Dimensional-Time is listed among the core primitives.
2. [`CODEX.md`](../../../CODEX.md) — the rule that refactoring a core primitive requires a decision record, a consistent spine update, and an `INVENTORY.md` note.
3. The v3 archived appendices in `ARCHIVED-perceptual_shadows_with_genealogy_compiled_package/appendices/legacy_v3/` — every file that mentions Dimensional-Time, dim-time, or related constructs.
4. The current v4 scaffold: `projects/perceptual-shadows/papers/v4/` — confirm that Dimensional-Time is either absent, mentioned briefly, or implicitly assumed.
5. The current `docs/papers/structural_observability_theory.md` and `docs/papers/Structural Observability — Mathematical Foundations.md` — check for implicit Dimensional-Time reliance (e.g., axioms that only make sense if time is multidimensional).
6. Any workshop or diagnostic pieces in `docs/papers/inbox/` that touch time-like constructs.
7. `ROLLBACK_AUDIT.md` — confirm Dimensional-Time material was not inadvertently lost in PR #16 rollback.

## Task

1. **Historical reconstruction.** From the v3 appendices and any earlier material, reconstruct the canonical v3 definition of Dimensional-Time. Quote the passages that carry definitional weight, with file paths and line numbers. If multiple partially-overlapping definitions exist, name them distinctly and do not collapse them. Produce a single "as-was" definition block that a reader can treat as the v3 authoritative statement, with an explicit note if no such single block existed.
2. **Current-state audit.** Scan the active spine (v4, SOT theory, mathematical foundations, DGF frameworks, inbox) for any reliance on Dimensional-Time, whether explicit, implicit (through axioms that presuppose it), or vestigial (old terminology that slipped through). Produce a three-column table: location, form of reliance, and whether the reliance is load-bearing for a subsequent claim.
3. **Structural classification.** Classify Dimensional-Time's current status:
   - `load-bearing-but-undefined` — the v4 spine relies on it but does not define it.
   - `orphaned-primitive` — listed in `CONTEXT.md` but not invoked anywhere in the active spine.
   - `partially-integrated` — invoked in some active documents, absent from others.
   - `implicitly-superseded` — a newer construct (e.g., projection time, dim-index) has silently taken over its role.
   For each classification the evidence comes from the reliance table in step 2.
4. **Option development.** Produce three options with comparable detail:
   - **Option A — Reintegrate.** Draft the section(s) that would need to exist in the v4 spine to carry Dimensional-Time forward as a canonical primitive, grounded in the v3 definition but updated for consistency with the current mathematical foundations. Name the specific v4 section(s) that would change, the specific definitions that would be added, and the proof obligations or consistency checks that would follow.
   - **Option B — Deprecate.** Draft the decision record that would remove Dimensional-Time from `CONTEXT.md`'s core primitives list, the `INVENTORY.md` notes that would follow, and — critically — the list of active-spine claims that currently rely on Dimensional-Time (from step 2) and would need to be either reformulated or demoted. Deprecation without this list is a broken migration.
   - **Option C — Retain as companion primitive.** Draft the plan for keeping Dimensional-Time canonical but confined to a companion document (e.g., a dedicated `docs/papers/dimensional-time.md`) that the main spine does not invoke. Specify how [`CONTEXT.md`](../../../CONTEXT.md) would describe the primitive's scope change, and what invariant the companion document must maintain to remain a canonical reference.
5. **Recommendation.** State a recommendation among the three options, with a one-paragraph justification that names both the comparative advantage and the specific risk being accepted. The recommendation is explicitly provisional — the human decision authority is the principal investigator, not the agent.

## Governance constraints

- Do **not** edit `CONTEXT.md`, `INVENTORY.md`, or any canonical spine file during this task. All modifications are *drafts* inside the deliverable. Actual edits happen only after a signed decision record.
- Do **not** invent a new Dimensional-Time definition. Reintegration drafts (Option A) must be traceable to v3 definitional material plus consistency requirements with v4's mathematical foundations — not fresh metaphysics.
- Do **not** paper over v3 ambiguity. If the v3 definition was ambiguous, the deliverable shows the ambiguity rather than picking one interpretation silently.
- Respect the rollback discipline: if PR #16 or any prior rollback removed Dimensional-Time integration work, the reconciliation must reference that prior attempt and explain what is different this time.

## Output specification

Write the deliverable to `meta/reports/dimensional-time-reconciliation-{{YYYY-MM-DD}}.md`. Structure:

```
# Dimensional-Time reconciliation — {{date}}

## Historical reconstruction (v3)
{{as-was definition block with sources}}

## Current-state audit
{{reliance table}}

## Structural classification
{{classification + evidence}}

## Option A — Reintegrate
{{full draft of required v4 additions, section by section}}

## Option B — Deprecate
{{draft decision record + list of dependent claims requiring action}}

## Option C — Companion primitive
{{plan + scope specification for CONTEXT.md update}}

## Recommendation
{{provisional recommendation with reasoning}}

## Open questions for the principal investigator
{{concrete questions only the PI can resolve}}
```

## Quality gates

- The as-was definition block cites at least two independent v3 loci, or explicitly declares the v3 definition non-unique.
- The reliance table lists every active-spine location that depends on Dimensional-Time, not a representative sample.
- Each of the three options is developed to comparable depth; none is a strawman.
- The recommendation names both an advantage and an accepted risk.
- The open-questions section is not empty. A reconciliation that claims to have answered everything for the PI is suspicious by construction.

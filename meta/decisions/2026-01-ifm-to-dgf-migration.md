# Decision Record: IFM/IFF → DGF Canonical Migration

**Date:** January 2026
**Status:** Completed
**Impact:** Repository-wide terminology and conceptual reframing

---

## Summary

All content previously labeled under **Integrated Forces Model (IFM)** and **Integrated Forces Framework (IFF)** has been systematically renamed, restructured, and conceptually realigned under the **Decision Geometry Framework (DGF)**.

This is not merely a renaming. It is a **conceptual realignment** from a force-based metaphor to a geometric one.

---

## Rationale

### Why the change?

1. **Geometric framing is more precise**: The "forces" metaphor implied balance, equilibrium, and push/pull dynamics. The geometric framing clarifies that:
   - Constraints define boundaries, not pressures
   - Optimization finds viable trajectories, not equilibrium points
   - Tradeoffs are topological incompatibilities, not competing forces

2. **Alignment with Structural Observability**: The broader research program uses geometric/topological language (curvature, projection, manifolds). DGF now aligns with this vocabulary.

3. **Reduced ambiguity**: "Forces" could be confused with physics metaphors or organizational dynamics. "Constraints" and "decision surfaces" are more operationally specific.

---

## What Changed

### Naming Substitutions

| Legacy Term | DGF Canonical Term |
|-------------|-------------------|
| Integrated Forces Model (IFM) | Decision Geometry Framework (DGF) |
| Integrated Forces Framework (IFF) | Decision Geometry Framework (DGF) |
| Forces (IFM/IFF constructs) | Geometric Constraints |
| Force Integration | Constraint Composition |
| Force Balance | Geometric Feasibility |
| Integration Point | Constraint Intersection |

### Conceptual Reframing

| IFM Framing | DGF Framing |
|-------------|-------------|
| Forces push/pull decisions | Structure constrains navigable paths |
| Optimization balances forces | Optimization finds viable trajectories |
| Tradeoffs as competing forces | Tradeoffs as topological incompatibilities |

### Preserved Terms

The following first-class concepts remain unchanged:
- Structural Observability (SO)
- Mutual Observability Field (MOF)
- Perceptual Shadows
- Decision Strings
- Projection Dominance
- Disciplined Descent

---

## Files Created (DGF Canonical)

### Papers
- `projects/decision-geometry-framework/papers/dgf/dgf_paper_v0.md`
- `projects/decision-geometry-framework/papers/dgf/the-decision-geometry-framework.md`

### Frameworks
- `projects/decision-geometry-framework/frameworks/01-decision-geometry-master-plan.md`
- `projects/decision-geometry-framework/frameworks/02-foundational-philosophy.md` (updated in place)
- `projects/decision-geometry-framework/frameworks/dgf-article-drafts.md`

### Anti-patterns (SOT)
- `projects/structural-observability-theory/antipatterns/patterns/dgf_anti_patterns_structural_failure_modes.md`

### Experiments
- `projects/experiments/inbox/diagnostic_decision_geometry_framework_dgf.md`
- `projects/experiments/inbox/workshop_decision_geometry_framework_dgf.md`

### Configuration
- `projects/decision-geometry-framework/RENAMING.md` (updated with full ruleset)
- `projects/decision-geometry-framework/README.md` (updated)
- `CONTEXT.md` (updated reference)

---

## Files Archived (IFM Legacy)

The following files are retained for provenance but should not be used for new work:

### Papers (preserved in original locations)
- `projects/decision-geometry-framework/papers/integrated-forces-model/ifm_paper_v0.md`
- `projects/decision-geometry-framework/papers/ifm/the-integrated-forces-model.md`
- `projects/decision-geometry-framework/papers/ifm/structural-observability-and-the-integrated-forces-model-ifm-synthesis-*.md`
- `projects/decision-geometry-framework/papers/ifm/the-thermodynamics-of-governance-*.md`

### Frameworks (preserved in original locations)
- `projects/decision-geometry-framework/frameworks/01-integrated-forces-master-plan.md`
- `projects/decision-geometry-framework/frameworks/ifm-article-drafts.md`
- `projects/decision-geometry-framework/frameworks/ifm-visual-diagram.md`

### Anti-patterns (preserved)
- `projects/structural-observability-theory/antipatterns/patterns/ifm_anti_patterns_structural_failure_modes.md`

### Experiments (preserved)
- `projects/experiments/inbox/diagnostic_integrated_forces_model_ifm.md`
- `projects/experiments/inbox/workshop_integrated_forces_model_ifm.md`

### Originals
- `projects/decision-geometry-framework/originals/ifm-article-drafts.md`
- `projects/decision-geometry-framework/originals/ifm-visual-diagram.html`

---

## Migration Quality Criteria

All migrated content adheres to:

1. **Zero loss of substantive meaning** — Arguments preserved faithfully
2. **Faithful migration over stylistic improvement** — No new theory introduced
3. **Explicit ambiguity flags** — Unclear cases noted, not guessed
4. **No new mathematics** — Conceptual reframing only
5. **DGF not collapsed into SO** — Distinct but coupled concepts maintained

---

## Guidance for Future Work

### New content
- Use DGF terminology exclusively
- Reference `RENAMING.md` for canonical substitutions
- Place new papers in `papers/dgf/`
- Place new frameworks in `frameworks/`

### Citations to legacy content
- Keep IFM references when citing older material
- Add parenthetical note: "(legacy name for DGF)"

### Code and identifiers
- Legacy `ifm` identifiers may remain in code for backward compatibility
- New code should use `dgf` identifiers

---

## Approvals

This decision record documents a completed migration. The migration followed the ruleset defined in `projects/decision-geometry-framework/RENAMING.md`.

---

*Decision Geometry Framework: Structure constrains possibility; geometry makes constraint visible.*

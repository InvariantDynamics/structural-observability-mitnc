# Decision Geometry Framework (DGF)

## Disciplined Descent and Multi-Projection Constraint Composition at Decision Points

### Zachary C. Nickens

> **Status:** working draft (v0)
> **Migration note:** Converted from IFM paper v0 (January 2026)

---

## Abstract

This paper develops the **Decision Geometry Framework (DGF)** as an operational discipline for decision-making under partial observability. DGF is designed to prevent **projection dominance**—the failure mode where a single representation (security risk, reliability stability, or financial cost) becomes authoritative by default, inducing curvature and degrading navigability. DGF compels **disciplined descent** at moments of action: surfacing competing projections, requiring explicit constraint composition, and producing commitments that remain robust under representational loss. Unlike prescriptive governance models, DGF does not prescribe outcomes and does not enforce consensus; it enforces a structured composition procedure that preserves the conditions for coordinated action.

---

## 1. Introduction

Organizations repeatedly face the same structural pattern: decisions that are locally "reasonable" inside a silo become globally destructive when their hidden dimensions materialize later as incidents, fragility, security exposure, or runaway spend. The standard response is either to intensify the dominant projection (more controls, more reliability process, more cost-cutting) or to create cross-functional meetings that degrade into negotiation theater.

DGF is a response to this pattern. It treats security, reliability, and financial optimization as **structural constraints that simultaneously bound the decision surface**. DGF's thesis is operational rather than philosophical: if constraint composition is not enforced at commitment time, organizations will drift into projection dominance, and curvature will accumulate until decision strings destabilize.

---

## 2. Positioning within Structural Observability

### 2.1 Structural progression (context)

Structural Observability provides the ontology: bounded agents act via projections; projection loss induces curvature; navigability is the capacity to sustain movement under curvature.

DGF is not a new ontology. It is a **descent discipline** that sits downstream of the ontology:

- it assumes projections are inevitable,
- it assumes loss is irreducible,
- and it treats constraint composition as a necessary action requirement.

### 2.2 DGF's role in the program

Within the program primitives:

- **Decision Strings** explain *movement* (path-level).
- **Abstraction Mobility** explains *capacity* to change projection surfaces (capacity-level).
- **DGF** requires *descent* and multi-projection constraint composition at commitment points (operational method).

---

## 3. Definitions

### 3.1 Projections and constraints

A **projection** is a representational surface used for action (dashboards, models, narratives). Under DGF, a **constraint** is a privileged projection that defines boundaries on the decision surface.

In the canonical DGF configuration for cloud operations:

- **Security Constraint**: projections defining boundaries of acceptable exposure, control coverage, adversarial risk.
- **Reliability Constraint**: projections defining continuity requirements—SLO thresholds, failure mode tolerance, recovery paths.
- **Financial Constraint**: projections defining resource bounds—cost limits, value thresholds, efficiency requirements.

### 3.2 Projection dominance

**Projection dominance** occurs when one constraint becomes de facto authoritative such that:

- competing constraints are not represented at decision time,
- constraint composition is deferred or ritualized,
- and the system becomes fragile to the suppressed dimensions.

Projection dominance is a representational pathology, not a moral failing.

### 3.3 Disciplined descent

**Disciplined descent** is the deliberate requirement that every significant decision must be mapped back into:

- concrete mechanisms,
- measurable consequences,
- and a bounded commitment that can be monitored and revised.

DGF enforces descent by requiring each constraint to make its claims operational enough to be testable (even if only via proxies).

---

## 4. Why geometry, not forces

The geometric framing encodes three operational claims:

1. **Simultaneity**: security, reliability, and cost constraints define the decision surface at the same time—they do not take turns.
2. **Boundary composition**: the joint result is not a balance but a **feasible region**; constraint composition determines what trajectories are navigable.
3. **Dynamic topology**: the decision surface changes as constraints shift; feasibility is maintained by repeated composition at decision points.

The geometric framing replaces the physics metaphor of "forces acting on decisions" with the topological metaphor of "structure constraining navigable paths." This shift matters because:

- Forces suggest equilibrium and balance; geometry suggests feasibility and boundaries.
- Forces imply that tradeoffs are about magnitude; geometry clarifies that tradeoffs are about topological compatibility.
- Forces suggest optimization finds a static state; geometry clarifies that optimization finds viable trajectories.

---

## 5. DGF as a decision procedure

This section specifies DGF as a concrete procedure.

### 5.1 When DGF triggers

DGF is required when a decision:

- changes architecture or deployment process,
- changes exposure or access boundaries,
- changes reliability posture (SLOs, redundancy, recovery),
- changes steady-state spend or unit economics,
- introduces new vendors/tools with long-term lock-in,
- or otherwise changes observability surfaces.

### 5.2 Required inputs

For a decision \(d\), DGF requires:

- a written decision statement (what is being committed to),
- the active projection surfaces for each constraint,
- the best available proxy metrics per constraint,
- a time horizon and revisit trigger,
- named accountable roles.

### 5.3 Constraint composition questions (minimal set)

**Security Constraint**
- What attack surface changes? What control coverage changes?
- What is the detection/response story if the control fails?

**Reliability Constraint**
- What failure modes become more likely? What SLO impact is expected?
- What is the rollback or recovery path?

**Financial Constraint**
- What is the recurring cost and cost-of-not-doing?
- What unit of value is being optimized (not just "spend")?

### 5.4 The composition output

DGF produces an output package:

- the decision and its boundary conditions,
- explicit constraint interactions (if any) and why they were accepted,
- monitoring commitments (what will be watched),
- an escalation criterion (what would trigger revisit).

DGF succeeds when it produces a decision that is **auditable** under each constraint.

---

## 6. Relation to decision strings and learning

DGF can be interpreted as a requirement inserted into decision strings at commitment points. It changes the trajectory by requiring multi-projection representation before irreversible moves.

In incident review, DGF provides a question-set for reconstructing where projection dominance occurred:

- Which constraint was effectively absent at decision time?
- What projection was treated as authoritative?
- What shadowed dimension later reappeared as failure?

---

## 7. Failure modes

### 7.1 Compliance theater

DGF is performed as paperwork; composition does not affect commitments.

### 7.2 Ritualized composition

Constraints are nominally considered but do not provide operationally testable claims; discussion becomes negotiation.

### 7.3 Single-axis metric capture

A single dashboard/KPI becomes a proxy for "composition," collapsing the multi-constraint structure back into a dominant projection.

---

## 8. Operationalization: candidate proxies and metrics

DGF is operationally inert unless it can be instrumented.

Candidate proxy families:

- **Constraint coverage proxies**: how often decisions include explicit inputs from all constraints.
- **Decision rework rate**: reversals and redesigns attributable to missing-constraint surprises.
- **Incident linkage**: fraction of incidents traceable to projection dominance (missing security, reliability, or cost dimension).
- **Lead time under composition**: decision latency changes when DGF is applied (too high may indicate ritualization).
- **Outcome drift**: deviation between expected and realized constraint impacts.

---

## 9. Implementation guidance (brief)

A pragmatic rollout uses:

- a working group with representatives of each constraint,
- a small number of composition points at first (e.g., change approvals, incident review, capacity planning),
- a unified dashboard only after the decision procedure is stable,
- phase gating (crawl/walk/run) to avoid "framework theater."

---

## 10. Limitations and boundary conditions

- DGF does not resolve value conflicts by itself; it makes them explicit.
- DGF cannot create observability where the system structure forbids it.
- DGF can be captured by compliance regimes unless paired with projection discipline.

---

## 11. Conclusion

DGF is a disciplined descent and constraint composition procedure designed to preserve navigability under partial observability. It makes representation explicit, prevents projection dominance at commitment time, and transforms cross-functional tension into auditable decision structure rather than organizational conflict.

---

## References (seeded only from existing workspace materials)

This draft is seeded primarily from your existing DGF operational corpus (policy/checklists/philosophy) and the Structural Observability papers. A formal bibliography will be generated once a target citation style is selected and the set of permissible sources is finalized.

---

## Provenance and related repository artifacts

- **Source seed:** `docs/papers/inbox/whitepaper_integrated_forces_model_ifm.md` (archived)
- **Program framing:** `framework/expanded_framework_specifications_structural_observability_program.md`
- **DGF operational corpus** (workspace root `Documents/`):
  - `02-foundational-philosophy.md`
  - `01-implementation-checklist.md`
  - policy suite docs and README materials
- **Related applied playbook:** `docs/papers/decision-string-theory/structural-observability-and-decision-string-theory-a-methodology-for-complex-socio-technical-systems-initial-applied-pl.md`

---

## Migration Notes

This document was converted from `ifm_paper_v0.md` following the canonical DGF conversion ruleset. Key changes:

1. **Title:** "Integrated Forces Model (IFM)" → "Decision Geometry Framework (DGF)"
2. **Terminology:** "forces" → "constraints"; "force integration" → "constraint composition"; "force balance" → "geometric feasibility"
3. **Conceptual framing:** Replaced force metaphors with geometric language throughout
4. **Section 4:** Renamed from "The forces metaphor" to "Why geometry, not forces" with explicit rationale for the framing change
5. **Preserved:** All substantive arguments, definitions of projection dominance, disciplined descent, and failure modes

The original file is archived in `papers/integrated-forces-model/ifm_paper_v0.md` for provenance.

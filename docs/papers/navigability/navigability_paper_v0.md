# Navigability

## Sustained Movement under Curvature in Partially Observable Systems

### Zachary C. Nickens

> **Status:** working draft (v0)

---

## Abstract

This paper formalizes **navigability** as the central evaluative criterion for action in complex socio-technical systems under partial observability. In such systems, “success,” “correctness,” or “optimality” are unstable or ill-posed objective functions because decision-making is mediated by lossy projections of high-dimensional relational structure. Structural Observability argues that projection loss induces **curvature** in the local manifold of intelligibility, producing regimes in which additional signal can decrease intelligibility (perceptual shadows) and decision trajectories can diverge without any actor being irrational.

Navigability is defined as the **system-level capacity to sustain movement under curvature**—to continue making and revising commitments without collapse, oscillation, or paralysis as conditions change. We distinguish navigability from optimality, describe its dependence on projection discipline and abstraction mobility, and provide candidate proxies suitable for empirical study and organizational diagnostics.

---

## 1. Introduction

Many systems fail not by choosing the “wrong” move, but by losing the ability to move coherently at all. Teams stall, thrash, or fragment under novelty. Traditional evaluative frames—performance, correctness, efficiency—implicitly assume stable objectives, stable representations, and adequate observability. Under partial observability these assumptions do not hold.

Structural Observability proposes a replacement question:

> Can the system sustain coherent movement as its representational constraints change?

Navigability names the capacity that answers this question.

---

## 2. Positioning and non-claims

Navigability is not:
- a synonym for success, profitability, or correctness,
- a claim that objectives do not matter,
- a replacement for reliability engineering, security, finance, or policy constraints.

Navigability is:
- an evaluative criterion for **whether decision-making remains possible** under uncertainty,
- compatible with multiple domain objectives,
- meaningful even when objectives conflict or cannot be measured cleanly.

---

## 3. Ontological grounding: why “movement” is the primitive

Under the program ontology, agents are bounded observers embedded in a mesh. Mutual observation induces a field (MOF), but agents cannot access the field directly. They act through projections: dashboards, narratives, models, alerts, interfaces.

When projected fields are treated as locally continuous, agents navigate a **manifold of intelligibility** in which:
- “distance” corresponds to representational effort (interpretive, cognitive, organizational),
- projection loss induces curvature,
- curvature deforms feasible paths.

In this setting, action is more naturally described as **trajectory** than choice. Navigability is therefore an inherently dynamical capacity.

---

## 4. Definitions

### 4.1 Decision trajectories and movement
A decision is not a point but a **trajectory of commitments** unfolding over time under constraint. These trajectories are described in Decision String Theory.

### 4.2 Navigability (system-level)
**Navigability** is the capacity of an agent or system to traverse decision trajectories under curvature while maintaining coherence.

Operationally, a system is navigable when it can:
- commit and revise without catastrophic discontinuities,
- propagate interpretations sufficiently for coordination,
- absorb novelty without collapse into paralysis or oscillation.

### 4.3 Collapse regimes (failure states)
We treat three core navigability failures as regimes rather than moral categories:
- **Paralysis:** movement halts (no commitment survives scrutiny).
- **Oscillation:** movement reverses repeatedly (commitments cannot stabilize).
- **Novelty collapse:** previously navigable regions become non-navigable after regime shift.

---

## 5. Why navigability is not optimality

Optimization presumes:
1. a stable objective,
2. stable state variables and measurement,
3. a tractable representation of the decision space.

Partial observability breaks these assumptions. Objectives are contested; state is incompletely observed; and projections collapse critical dimensions. As a result:
- “optimal” can be undefined or unstable,
- local improvements can reduce future freedom-to-move,
- success metrics can be achieved while degrading navigability.

Navigability is therefore prior to optimization: a system must remain navigable in order for any objective pursuit to persist.

---

## 6. Dependencies: projection discipline and abstraction mobility

### 6.1 Projection discipline
Projection discipline is the practice of making projection loss explicit and governable. Navigability depends on it because curvature is induced when projections are treated as the system.

Key mechanisms:
- naming the projection surface in use,
- bounding what dimensions are collapsed,
- avoiding projection dominance (single-surface authority).

### 6.2 Abstraction mobility
Abstraction mobility is the capacity to change projection surfaces while preserving navigability. When a region becomes non-navigable under one projection (shadow regime, saturation), abstraction mobility provides a route to a new surface.

At the system level, navigability increases when:
- individuals have mobility,
- seams between groups are coherent (mesh coherence),
- the organization can switch projection regimes without losing operational continuity.

---

## 7. Mechanisms that produce navigability loss

### 7.1 Curvature accumulation
Curvature accumulates when representational compression interacts with mutual observation and time pressure. Symptoms include interpretive disagreement persistence and increased traversal cost.

### 7.2 Perceptual shadows
A perceptual shadow is a regime where adding signal increases curvature rather than intelligibility due to projection saturation or collapsed dimensions. Shadow regimes are a primary cause of novelty collapse.

### 7.3 Premature abstraction (abstraction error)
A core lemma in the corpus: committing to an abstraction before local navigability exceeds a threshold can generate internally coherent but externally divergent decision strings. This is a navigability failure of entry conditions.

---

## 8. Operationalization: candidate proxies

Navigability is not directly observable; it must be proxied. Candidate proxy families:

### 8.1 Decision velocity and throughput
- time-to-decision (median, tail latency),
- decision throughput under comparable load,
- time-to-reversal (oscillation indicator).

### 8.2 Stability under novelty
- rate of decision collapse after regime shifts,
- recovery time from novelty events,
- fraction of decisions requiring escalation under novelty.

### 8.3 Coordination coherence
- rework rate after “decision complete,”
- escalation churn,
- seam-level handoff stability (mesh coherence proxies).

### 8.4 Shadow indicators
- signal volume vs. decision throughput divergence,
- rising meeting/documentation load with falling clarity,
- dashboard disagreement rate.

---

## 9. Methodological use: diagnostics and reinforcement

The navigability workshop and diagnostic offerings treat navigability as an assessable capacity, not as a retrospective judgment about outcomes.

Deliverables include:
- **Navigability Scorecard** (proxy bundle + interpretation),
- **Risk Zones Map** (where collapse/oscillation occur),
- **Reinforcement Plan** (projection redesign, seam repair, integration checkpoints).

---

## 10. Relationship to IFM (disciplined descent)

IFM functions as a concrete mechanism to preserve navigability at decision points by preventing single-axis projection dominance and forcing multi-projection integration before commitment. Where decisions routinely collapse due to cross-force conflicts, IFM can be treated as a navigability reinforcement protocol.

---

## 11. Conclusion

Navigability is a system-level capacity: sustained movement under curvature. It reframes evaluation away from brittle notions of correctness and toward whether agents can continue to make, revise, and coordinate decisions as representational constraints evolve. Under partial observability, navigability is prior: it is the condition for any durable pursuit of objectives.

---

## References (repository sources)

- Seed whitepaper: `docs/papers/inbox/whitepaper_navigability.md`
- Program spec: `framework/expanded_framework_specifications_structural_observability_program.md`
- Ontology discipline: `docs/notes/ontology_compliance_checklist_structural_observability.md`
- Workshop + diagnostic: `docs/papers/inbox/workshop_navigability.md`, `docs/papers/inbox/diagnostic_navigability.md`
- Related lemma: `docs/papers/inbox/lemma_on_abstraction_error_and_navigability.md`
- Companion papers: `docs/papers/perceptual-shadows-curvature/curvature_and_perceptual_shadows_paper_v0.md`, `docs/papers/abstraction-mobility/abstraction_mobility_paper_v0.md`, `docs/papers/decision-strings/decision_string_theory_paper_v0.md`, `docs/papers/integrated-forces-model/ifm_paper_v0.md`

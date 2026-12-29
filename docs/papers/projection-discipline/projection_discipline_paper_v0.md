# Projection Discipline

## Representation, Loss, and the Practice of Governing Projections under Partial Observability

### Zachary C. Nickens

> **Status:** working draft (v0)

---

## Abstract

This paper formalizes **Projection Discipline** as a foundational requirement of Structural Observability. Under partial, local, and reflexive observation, agents never act on systems directly; they act on **projections**—dashboards, models, narratives, metrics, and other representational artifacts. Projection is mandatory and irreducibly lossy: every projection collapses dimensions, privileges salience, and suppresses context. Undisciplined projection use produces predictable pathologies: projection dominance (a single representation becomes authoritative), projection saturation (added signal increases distortion), and drift into moralized explanation.

Projection Discipline is the practice of making projection loss explicit and governable: naming the projection surface in use, bounding what it collapses, maintaining multi-projection comparators, and enforcing descent to concrete commitments when projections disagree. We state binding constraints consistent with the program ontology—**mesh → field (MOF) → projection → local manifold → curvature → navigability**—and we give operational hooks (inventories, adequacy audits, saturation indicators) that allow Projection Discipline to be used in diagnostics and interventions without pretending to remove uncertainty.

---

## 1. Introduction

Organizations routinely treat observability as a data acquisition problem: add instrumentation, add dashboards, add logs, add KPIs. This approach often fails in complex systems. In many regimes, adding signal does not improve action; it worsens it.

Structural Observability explains why: action is mediated by representations, and representation is a projection. A projection is a compression from higher-dimensional relational structure into a usable form. Compression imposes loss. When loss is ignored, the representation is treated as the system itself, and distortion accumulates.

Projection Discipline is the counter-practice: it makes representations explicit objects of governance.

---

## 2. Positioning and non-claims

Projection Discipline is:
- a discipline for **managing representations** used for action,
- applicable to technical, organizational, financial, and narrative representations,
- compatible with conventional observability engineering (it constrains how outputs are interpreted and used).

Projection Discipline is not:
- a promise of global visibility,
- a claim that loss can be eliminated,
- a proposal to stop using models/metrics/narratives.

It asserts only that projection is mandatory and therefore must be governed.

---

## 3. Ontological grounding and progression constraint (binding)

This paper is governed by the program ontology and the MOF patch.

### 3.1 Structural progression

All downstream geometric language is subordinate to the progression:

**mesh → MOF (field) → local manifold (via projection)**

and, for applied work:

**mesh → field → projection → local manifold → curvature → navigability**

### 3.2 Consequence

A claim about curvature, perceptual shadows, or navigability is invalid unless it specifies:
- the projection surface used, and
- at least bounds the dimensions collapsed.

This is a constraint against unmarked omniscience.

---

## 4. Definitions

### 4.1 Projection surface

A **projection surface** is any representational artifact used for reasoning and action, including:
- dashboards (metrics, traces, SLO views),
- models (risk models, capacity models, causal diagrams),
- narratives (strategy stories, incident narratives, status updates),
- classifications (severity levels, priority labels, cost buckets).

A projection surface is characterized by:
- what dimensions it preserves,
- what dimensions it collapses,
- what it treats as “distance” or “difference” (its implicit metric),
- what actions it makes legible.

### 4.2 Projection loss

**Projection loss** is the irreducible information loss induced by compressing high-dimensional structure into a lower-dimensional representation. Loss occurs through:
- aggregation,
- sampling,
- smoothing,
- filtering,
- translation across organizational layers,
- incentive-driven reporting.

### 4.3 Projection discipline

**Projection Discipline** is the practice of:
1. **declaring** projections (naming the surface in use),
2. **bounding** projection loss (stating what is collapsed),
3. **maintaining comparators** (keeping multiple projections alive where necessary),
4. **preventing dominance** (no single surface is treated as reality by default),
5. **enforcing descent** (when projections disagree, force a move to concrete tests/commitments rather than rhetorical reconciliation).

---

## 5. Mechanisms: how projection failure produces curvature

Projection failure produces curvature by creating inconsistent local traversal rules for interpretation and action.

### 5.1 Dimension collapse → inconsistent explanations

When a salient dimension is collapsed, downstream events must be explained without that degree of freedom. The missing variable reappears as:
- apparent randomness,
- persistent disagreement,
- unstable plans.

### 5.2 Projection saturation → signal-to-noise inversion

When the representational channel saturates, added signal introduces more constraints than the projection can carry. The result is a shadow regime: more data → less intelligibility.

### 5.3 Reflexive observation → representation becomes incentive

Metrics and dashboards alter behavior. Once a projection becomes a target, it stops being a measurement (Goodhart-like dynamics). Projection Discipline requires treating reflexivity as a structural feature, not a moral failure.

---

## 6. Failure modes

### 6.1 Dashboard absolutism

A dashboard becomes the system. Teams optimize the display rather than the structure.

### 6.2 Metric dominance

A single metric becomes authoritative, collapsing multi-dimensional reality into one axis. This is a special case of projection dominance.

### 6.3 Narrative lock-in

A story becomes the projection surface, and evidence is interpreted only through that story. Disagreement becomes moralized.

### 6.4 Projection saturation

Signal volume increases while decision throughput decreases. New dashboards proliferate without improving navigability.

---

## 7. Operational hooks (non-commitment)

Projection Discipline can be applied via three repeatable instruments already present in the corpus.

### 7.1 Projection Inventory

Maintain a living inventory:
- projection name,
- owner,
- decision(s) it supports,
- dimensions preserved,
- likely collapsed dimensions,
- known failure modes.

### 7.2 Projection–Decision Fit (adequacy)

For each major recurring decision, ask:
- what projection(s) are actually used?
- what must be true for this projection to be adequate?
- what is the cost of its blind spots?

### 7.3 Saturation indicators

Track early indicators of projection saturation:
- growing dashboard count with stagnant decision quality,
- decision latency inflation under increasing telemetry,
- disagreement persistence despite shared data,
- escalation churn and rework.

---

## 8. Relationship to adjacent constructs

- **Curvature / perceptual shadows:** Projection Discipline specifies the causal precondition (unmanaged projection loss) that induces curvature and shadow regimes.
- **Decision Strings:** Decision strings must be reconstructed relative to the projection surfaces in play; otherwise reconstruction collapses into narrative drift.
- **Abstraction Mobility:** Mobility is projection switching with navigability preservation; Projection Discipline is what makes switching legible and safe.
- **IFM:** IFM can be read as an operational projection-discipline mechanism: it forces multi-projection integration and prevents dominance at decision points.

---

## 9. Limitations and boundary conditions

- Projection Discipline cannot produce global truth; it can only prevent unmarked substitution.
- Not all uncertainty is representational; exogenous randomness exists.
- A projection can be disciplined and still be wrong; discipline is about governance of loss, not correctness guarantees.

---

## 10. Conclusion

Projection Discipline is a necessary condition for Structural Observability: because projection is mandatory, projection governance is mandatory. Without it, observability efforts predictably increase distortion by saturating representational channels and allowing single projections to dominate. With it, organizations can treat representations as tools rather than reality and preserve navigability under uncertainty.

---

## Provenance and related repository artifacts

- Seed whitepaper: `docs/papers/inbox/whitepaper_projection_discipline.md`
- Workshop + diagnostic: `docs/papers/inbox/workshop_projection_discipline.md`, `docs/papers/inbox/diagnostic_projection_discipline.md`
- Ontology/MOF constraints: `docs/notes/mof_patch_addendum_field_induction_and_projection_discipline.md`, `docs/notes/ontology_compliance_checklist_structural_observability.md`
- Companion drafts: `docs/papers/structural-observability/structural_observability_paper_v0.md`, `docs/papers/perceptual-shadows-curvature/curvature_and_perceptual_shadows_paper_v0.md`, `docs/papers/decision-strings/decision_string_theory_paper_v0.md`, `docs/papers/abstraction-mobility/abstraction_mobility_paper_v0.md`, `docs/papers/integrated-forces-model/ifm_paper_v0.md`

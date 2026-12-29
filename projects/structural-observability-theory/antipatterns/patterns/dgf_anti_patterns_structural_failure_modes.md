# Decision Geometry Framework (DGF)
## Anti-Patterns — Structural Failure Modes

> **Status:** Canonical diagnostic document
>
> **Authority:** Derived from *DGF Framework v2.0* and *DGF Constraint Definitions — Formal Specification*
>
> **Purpose:** This document defines recurrent structural failure modes that emerge when DGF constraints are misapplied, misrepresented, or allowed to dominate. These anti-patterns are **diagnostic**, not moral judgments. Their presence indicates loss of structural observability and degraded governance.
>
> **Migration note:** Converted from IFM Anti-Patterns (January 2026)

---

## 0. How to Use This Document

- Use anti-patterns to **diagnose** failure, not assign blame
- Anti-patterns often coexist and reinforce each other
- Corrective action targets **structure**, not behavior

Anti-patterns are invariant across domains (cloud, security, finance, military, governance). Names are descriptive, not rhetorical.

---

## 1. Projection Dominance

### Definition
Projection Dominance occurs when one DGF constraint is treated as primary while others are reduced to secondary considerations.

### Structural Cause
- Loss of multidimensional visibility
- Incentive alignment around a single signal
- Organizational simplification under pressure

### Observable Indicators
- Single-metric decision-making
- Escalation framed as "optimization"
- Persistent tradeoffs justified post hoc

### Consequences
- Shadow costs accumulate in suppressed constraints
- Latent risk grows nonlinearly
- System fragility increases despite apparent improvement

### Notes
Projection dominance guarantees eventual corrective failure, often sudden and severe.

---

## 2. Metric Absolutism

### Definition
Metric Absolutism is the substitution of quantitative indicators for structural understanding.

### Structural Cause
- Abstraction-induced information loss
- Overreliance on lagging or aggregated signals
- Comfort with numerical certainty

### Observable Indicators
- Dashboards replacing dialogue
- Targets treated as ground truth
- Disagreement framed as "data denial"

### Consequences
- Epistemic substitution
- Misallocation of effort
- False confidence preceding failure

### Notes
Metrics compress reality; treating them as exhaustive representations violates observability constraints.

---

## 3. Epistemic Substitution

### Definition
Epistemic Substitution occurs when representations are treated as substitutes for understanding rather than aids to judgment.

### Structural Cause
- Rate–distortion limits exceeded
- Governance distance from signal sources
- Narrative legitimacy pressure

### Observable Indicators
- "Green" status masking instability
- Surprise during failure events
- Resistance to anomalous signals

### Consequences
- High KL-divergence between model and reality
- Violent corrective events
- Loss of institutional trust

### Notes
Epistemic substitution is the most dangerous anti-pattern because it produces confidence without comprehension.

---

## 4. Centralized Illusion of Control

### Definition
The belief that increased centralization restores navigability under uncertainty.

### Structural Cause
- Degraded signal fidelity across layers
- Fear of distributed judgment
- Desire for narrative coherence

### Observable Indicators
- Decision bottlenecks
- Proliferation of approval gates
- Tooling used to enforce compliance

### Consequences
- Further signal degradation
- Slower response under stress
- Escalating governance overhead

### Notes
Centralization increases distance from high-fidelity signals and worsens observability.

---

## 5. Compensatory Escalation

### Definition
Escalation of constraint enforcement in response to uncertainty rather than understanding.

### Structural Cause
- Inability to model system response
- Pressure for visible action
- Fear of appearing passive

### Observable Indicators
- Over-hardening after incidents
- Blanket policy responses
- Resource overcommitment

### Consequences
- Increased coupling
- Reduced adaptability
- Amplified future failure modes

### Notes
Escalation substitutes intensity for insight.

---

## 6. Local Optimization Fallacy

### Definition
Improvement of subsystem performance that degrades system-level behavior.

### Structural Cause
- Siloed representations
- Absence of cross-domain coupling visibility
- Incentive misalignment

### Observable Indicators
- Team-level wins with global regressions
- Redundancy masking fragility
- Cost savings increasing risk

### Consequences
- Emergent failure
- Cross-domain conflict
- Governance paralysis

### Notes
Local optimization is rational behavior under incomplete observability.

---

## 7. Lag Blindness

### Definition
Failure to account for time delays between cause and observable effect.

### Structural Cause
- Financial and security signals lag reality
- Aggregated reporting cycles
- Desire for immediate attribution

### Observable Indicators
- Retrospective surprise
- Delayed corrective action
- Misattribution of causality

### Consequences
- Accumulated technical and organizational debt
- Incorrect interventions
- Reinforced false narratives

### Notes
Lag blindness disproportionately affects financial and security constraints.

---

## 8. Governance Theater

### Definition
Performative governance that preserves legitimacy without improving system understanding.

### Structural Cause
- Pressure to appear in control
- Metric-centric reporting
- Risk aversion to admitting uncertainty

### Observable Indicators
- Ritualized reviews
- Proliferation of status artifacts
- Absence of learning loops

### Consequences
- Masked degradation
- Cultural cynicism
- Sudden legitimacy collapse

### Notes
Governance theater is often indistinguishable from governance until failure occurs.

---

## 9. Anti-Pattern Interactions

Anti-patterns reinforce each other:
- Metric Absolutism enables Epistemic Substitution
- Centralization accelerates Lag Blindness
- Projection Dominance drives Compensatory Escalation

Diagnosis should consider **clusters**, not isolated symptoms.

---

## 10. Relationship to DGF Constraint Boundaries

Anti-patterns define the **negative space** within which constraint boundaries must be drawn.

Control mechanisms that reproduce these patterns are structurally invalid, regardless of intent or tooling quality.

---

## 11. Corrective Orientation (Preview)

Correction requires:
- Restoring multidimensional visibility
- Repositioning decisions closer to signal sources
- Explicit constraint interaction reasoning

Prescriptive remedies are defined in *DGF Control Boundaries*.

---

## 12. Version Control

- Anti-pattern definitions are stable
- Amendments require evidence of new structural failure modes
- Terminology changes require backward compatibility mapping

---

## Migration Notes

This document was converted from "IFM Anti-Patterns — Structural Failure Modes" following the canonical DGF conversion ruleset. Key changes:

1. **Title:** "Integrated Forces Model (IFM)" → "Decision Geometry Framework (DGF)"
2. **Terminology:** "forces" → "constraints"; "Force Dominance" → "Projection Dominance"
3. **References:** "IFM Framework v2.0" → "DGF Framework v2.0"; "IFM Force Definitions" → "DGF Constraint Definitions"
4. **Section 10:** "IFM Control Boundaries" → "DGF Constraint Boundaries"

The original file is archived at `antipatterns/patterns/ifm_anti_patterns_structural_failure_modes.md` for provenance.

---

*End of DGF Anti-Patterns — Structural Failure Modes*

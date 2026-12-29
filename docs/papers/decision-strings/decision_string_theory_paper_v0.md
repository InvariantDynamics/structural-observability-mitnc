# Decision String Theory

## Decision Trajectories as Reconstruction under Partial Observability and Curvature

### Zachary C. Nickens

> **Status:** working draft (v0)

---

## Abstract

This paper formalizes **Decision String Theory** as a path-level account of decision-making in complex systems: decisions are not isolated choices but **trajectories** traced through a locally intelligible representational space under partial, local, and reflexive observability. Because agents act on projections (dashboards, models, narratives) rather than on systems directly, representation induces **curvature**—traversal cost and instability—whose effects are not removable by adding signal. Decision strings are reconstructed sequences of analogical moves, categorization steps, and commitments that were locally rational given the agent’s observability horizon, projection surface, and action constraints. The theory is explicitly **reconstructive** (explanatory and diagnostic) rather than predictive; it is designed to support learning without retrospective moralization. We state an ontological discipline consistent with Structural Observability (mesh → field → projection → local manifold → curvature → navigability), define decision strings and their boundary conditions, and propose an operational methodology for post-incident analysis that preserves projection context and distinguishes path-level explanations from capacity-level constructs such as abstraction mobility.

---

## 1. Introduction

Analyses of failure in sociotechnical systems frequently collapse into two unstable poles:

1. **Outcome-first evaluation**: the decision was “bad” because the result was bad.
2. **Actor-first evaluation**: the decision was “bad” because the actor was biased, incompetent, or irrational.

Both poles routinely destroy learning. Outcome-first evaluation ignores uncertainty, nonstationarity, and luck; actor-first evaluation ignores representational constraints and the local structure of observability.

Decision String Theory offers a third frame: decision-making is navigation under constraint. Decisions are **paths**—constructed incrementally—across a curved representational surface induced by projection loss. Divergence between actors is explained as divergence between feasible paths under different local projections, not as failure of reasoning.

---

## 2. Ontology and progression constraints

This paper is subordinate to the Structural Observability ontology.

### 2.1 Structural progression (binding)

All geometric language is earned by an explicit progression:

**mesh → field → projection → local manifold → curvature → navigability**

- The **mesh** is discrete agents and observable relations.
- The induced **field** (MOF) is non-geometric.
- A **projection surface** is the representational map by which agents act.
- The **local manifold** is a modeling move describing the surface as locally continuous.
- **Curvature** is projection-induced distortion in traversal.
- **Navigability** is sustained movement under curvature.

### 2.2 Place of Decision Strings in the program

Decision Strings are path-level constructs:

- they explain *movement*,
- not capacity,
- and are constrained by abstraction mobility (capacity-level).

---

## 3. Definitions

### 3.1 Projection context and observability horizon

Let an agent \(a\) at time \(t\) have:

- an **observability horizon** \(\mathcal{H}_a(t)\) (what can be observed, through what relations),
- a **projection surface** \(\Pi_a(t)\) (dashboards/models/narratives actually used),
- an **action set** \(\mathcal{A}_a(t)\) (what can be done).

These jointly define the agent’s locally intelligible decision neighborhood.

### 3.2 Decision string (core definition)

A **decision string** is a temporally ordered sequence of moves:

```latex
D_a := (m_1, m_2, \dots, m_T)
```

where each move \(m_t\) is an operator acting on the agent’s representational state, such as:

- categorization (compressing to a class),
- analogical mapping (bridging to a known pattern),
- commitment (reducing branching),
- re-projection (switching representations),
- escalation (changing the decision neighborhood by recruiting other agents).

Decision strings are defined relative to projection context; a string without \(\Pi_a(t)\) is under-specified.

### 3.3 Reconstructive status (non-predictive)

Decision Strings are **reconstructed** objects: they are inferred after the fact from traces (communications, commits, incidents, meeting notes) with the goal of preserving local rationality under constraint.

They are not predictive in two senses:

1. they do not claim that the same string would recur under counterfactual conditions,
2. they do not claim that the observer can infer a globally optimal path.

---

## 4. Decision strings as trajectories under curvature

### 4.1 Traversal cost and local rationality

Define a qualitative traversal cost \(c\) capturing the effort required to move between interpretations/actions under the projection surface:

```latex
c(m_t \to m_{t+1} \mid \Pi_a(t))
```

Curvature manifests when these costs become high, unstable, or non-additive (small representational moves produce large downstream re-interpretations).

Local rationality is then defined operationally:

> A move is locally rational if it reduces perceived traversal cost or risk *within* the agent’s projection context and action set, even if it is globally suboptimal.

### 4.2 Geodesic analogy (optional, model-dependent)

When a smooth approximation is defensible, decision strings can be compared to geodesic-like paths: paths of locally minimal traversal cost given a metric induced by the projection’s distinguishability structure.

This is an analogy with teeth: it requires specifying (i) the projection, (ii) the metric/proxy, and (iii) the regime where continuity is a good approximation.

---

## 5. Divergence, disagreement, and non-moral explanation

Decision String Theory explains divergence through structural causes:

- different observability horizons (agents see different slices),
- different projection surfaces (agents compress differently),
- different action sets (agents face different constraints),
- different local curvature (the same move carries different traversal cost).

This allows analysts to treat disagreement as a signal of representational mismatch rather than as proof of irrationality.

---

## 6. Failure modes and misuse cases

### 6.1 Retrospective blame (path erasure)

Replacing reconstruction with outcome judgment collapses the path into a point. This erases the curvature structure that made the path locally coherent.

### 6.2 Outcome-based evaluation (luck laundering)

In high-uncertainty regimes, good decision strings can lead to bad outcomes and vice versa. Outcome-based evaluation inverts the causal direction.

### 6.3 Narrative flattening (story drift)

Treating decision strings as story arcs rather than constrained trajectories produces **narrative drift**: geodesic claims evaporate into post hoc storytelling.

---

## 7. Method: decision string reconstruction protocol (v0)

This section sketches a disciplined method that can be executed in incident review and organizational learning.

1. **Declare the projection surfaces** in play (dashboards, narratives, models).
2. **Bound the observability horizons** for key agents at each phase.
3. **Extract traces** (tickets, logs, chat, diffs, meeting notes) to anchor steps.
4. **Reconstruct moves** as a sequence of operators (categorize, analogize, commit, escalate, re-project).
5. **Annotate curvature markers**: where traversal cost inflated (rework, oscillation, escalation churn).
6. **Identify shadow regimes**: where added signal increased distortion.
7. **Propose interventions** as projection changes or descent disciplines (e.g., IFM checkpoints), not as moral corrections.

---

## 8. Relation to adjacent constructs

### 8.1 Curvature and perceptual shadows

Curvature shapes which decision strings are stable; perceptual shadows describe regimes where added signal increases curvature and destabilizes trajectories.

### 8.2 Abstraction mobility (capacity constraint)

Decision Strings are constrained by abstraction mobility: the capacity to switch projection surfaces while preserving navigability. Decision String Theory must not be inflated into a capacity theory.

### 8.3 IFM as disciplined descent

IFM can be interpreted as an operational constraint on decision strings at commitment points: it forces multi-projection integration and prevents single-axis dominance.

---

## 9. Limitations and research agenda

- Reconstruction is underdetermined; multiple reconstructions may fit the same traces. This is a feature: it supports productive disagreement.
- Proxy operationalization is required for empirical work (latency inflation, escalation churn, rework rates).
- Formalization should prioritize invariants under representation change (what remains stable across different \(\Pi\)).

---

## 10. Conclusion

Decision String Theory reframes decisions as trajectories under constraint and provides a disciplined alternative to blame-based learning. By reconstructing locally rational paths with explicit projection context, it preserves navigational structure and reveals where representation—not motivation—constrained action.

---

## References (seeded only from repository bibliographies)

Seed list drawn from `ARCHIVED-perceptual_shadows_camera_ready_v2_bundle/bib/`:

- Hofstadter (1979; 2013)
- Kahneman (2011)
- Tversky & Kahneman (1973; 1974)
- Simon (1955; 1996)
- Ashby (1956)
- Beer (1972; 1979)
- Scott (1998)
- Kuhn (1962)
- Polanyi (1966)

(Full formatted bibliography to be produced once you select a target style and bib file.)

---

## Provenance and related repository artifacts

- Source seed: `docs/papers/inbox/whitepaper_decision_string_theory.md`
- Position paper substrate: `docs/papers/decision-string-theory/decision_strings_analogy_and_structural_observability_a_position_paper_v2.md`
- Program primitives: `framework/expanded_framework_specifications_structural_observability_program.md`
- Ontology discipline: `docs/notes/ontology_compliance_checklist_structural_observability.md`
- Companion drafts: `docs/papers/perceptual-shadows-curvature/curvature_and_perceptual_shadows_paper_v0.md`, `docs/papers/abstraction-mobility/abstraction_mobility_paper_v0.md`

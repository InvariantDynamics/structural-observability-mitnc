# Curvature and Perceptual Shadows

## Projection-Induced Distortion and the Limits of Adding Signal under Partial Observability

### Zachary C. Nickens

> **Status:** working draft (v0)

---

## Abstract

This paper develops a rigorous account of **curvature** and **perceptual shadows** as structural consequences of representation in complex socio-technical systems. Under partial, local, and reflexive observability, agents act on projections—dashboards, models, narratives—rather than on systems directly. Projection is mandatory and irreducibly lossy. When agents treat the resulting representations as locally continuous, they induce a **manifold of intelligibility** on which interpretation and action proceed. We argue that projection loss manifests as **curvature**: increased effort required to traverse between interpretations, decisions, or actions, and increased instability of decision trajectories. **Perceptual shadows** arise when additional signal increases curvature rather than reducing it, typically because projection capacity is saturated or because critical dimensions have been collapsed. The framework is compatible with control-theoretic observability, information-theoretic bounds, and (when a smooth approximation is defensible) differential- and information-geometric notions of curvature. We emphasize an ontological discipline—**mesh → field → manifold (via projection) → curvature → navigability**—to prevent metaphor inflation, and we propose proxy operationalizations (e.g., disagreement persistence under increasing telemetry, decision latency inflation under signal growth, and embedding field-inconsistency scores) that admit empirical testing.

---

## 1. Introduction

Organizations and engineered systems often respond to uncertainty by adding data: more instrumentation, more dashboards, more reporting layers, more “visibility.” Yet, in many regimes, added signal correlates with slower decisions, increased conflict, and reduced coordination. This pattern is typically attributed to human limitations (bias, incompetence, misaligned incentives) or to failures of process.

This paper advances a different claim: the observed distortion is frequently **structural**. When representation is necessarily compressive, adding signal can amplify the mismatch between what the system is doing and what the projection can coherently encode. The result is not merely “too much information,” but a deformation of the representational surface on which agents navigate.

We provide definitions and constraints for two related constructs:

- **Curvature**: projection-induced distortion of the manifold of intelligibility, experienced as increased traversal cost and instability.
- **Perceptual shadow**: a regime in which added signal increases curvature and decreases intelligibility due to projection saturation or collapsed dimensions.

We treat these as diagnostic constructs subordinate to the program ontology and we specify what they do *not* claim.

---

## 2. Ontological commitments and progression constraints

This paper is binding to the Structural Observability ontology and its progression constraint.

### 2.1 Mesh → field → manifold (via projection)

- A **mesh** consists of bounded agents (nodes) and observable relations (edges).
- A **Mutual Observability Field (MOF)** is an induced *field-level* construct describing how influence and expectation propagate through mutual observation. The MOF is not directly accessible to cognition and is not itself geometric.
- A **projection surface** (dashboard/model/narrative/metric suite) is a representational map by which agents act.
- Only after projection is specified may a **local manifold** approximation be used as a modeling move; geometric language is earned, not assumed.

Any claim about curvature or shadows must identify the projection surface and at least bound the dimensions collapsed.

### 2.2 Non-claims

We do not claim:

- that curvature is a moral or motivational diagnosis,
- that disagreement implies irrationality,
- that more data is always harmful,
- that the MOF is literally a Riemannian manifold in all applications.

We instead claim a conditional: *if* action proceeds on a locally continuous representation, then projection loss induces predictable distortion that can be modeled as curvature and diagnosed via shadows.

---

## 3. Related work and conceptual lineage (brief)

The construct set bridges multiple traditions:

- **Control and observability**: observability/identifiability constraints formalize what can be inferred from outputs, distinguishing structural limits from estimation error.
- **Information theory and inference**: entropy, divergence, and Fisher-information metrics formalize distinguishability under compression.
- **Information geometry**: curvature of statistical manifolds measures mismatch between model class and data-generating process.
- **Sociotechnical/STS and legibility critiques**: abstraction and measurement are governance tools that suppress local dimensions.

Within this repository, the primary formal substrate is the *Perceptual Shadows* manuscript and its mathematical appendix; the present paper is a focused elaboration of curvature/shadow mechanics and operational diagnostics.

---

## 4. Formal definitions

### 4.1 Projection and projection loss

Let the (field-level) state of mutual observability at time \(t\) be \(MO(t)\) as a modeling placeholder for the induced relational field. Agents do not act on \(MO(t)\) directly; they act on a projection \(\Pi_k\) into a representational space of dimension \(k\):

```latex
\Pi_k: MO(t) \to \mathcal{R}_k
```

Projection loss is irreducible: \(\Pi_k\) suppresses dimensions, alters salience, and introduces coordinate artifacts.

### 4.2 Manifold of intelligibility (local modeling move)

When agents treat \(\mathcal{R}_k\) as locally continuous, interpretation and action occur on a “manifold of intelligibility” \(\mathcal{M}_k\) (a local approximation). This is not a claim that \(MO(t)\) is intrinsically smooth; it is a claim that the *representation is navigated as if it were*.

### 4.3 Curvature (conceptual + formal)

**Curvature** is the degree to which projection loss deforms local traversal on \(\mathcal{M}_k\), producing:

- increased effort to translate between interpretations,
- increased instability of decision trajectories,
- increased sensitivity to coordinate choice and representation updates.

When a smooth approximation is used, curvature can be represented by a curvature tensor \(R\) induced by an (application-specific) metric \(g\) on \(\mathcal{M}_k\). Operationally, we often need a scalar proxy (a “curvature magnitude”):

```latex
N(t) := \lVert R(t) \rVert
```

The choice of norm (Frobenius, Ricci scalar summaries, sectional curvature statistics) is application-dependent.

### 4.4 Perceptual shadow

A **perceptual shadow** is a regime (region in representational space, time interval, or organizational neighborhood) in which increasing signal density decreases intelligibility because the projection is saturated or mis-specified.

We can express “shadow” as a projection residual in the smooth approximation framing:

```latex
PS(t) := \Pi_k(MO(t)) - MO(t)
```

Interpretation: the residual is suppressed structure that remains causally active. The shadow is “felt” as conflict, rework, oscillation, and narrative instability.

---

## 5. Mechanisms: how curvature arises from projection

### 5.1 Dimension collapse and constraint mismatch

If \(\Pi_k\) collapses a dimension that is behaviorally salient (e.g., incentive gradients, hidden coupling, timing dependencies), then the induced representation must “explain” outcomes without that degree of freedom. The missing dimension reappears as:

- inconsistent local explanations,
- path dependence,
- apparent randomness.

### 5.2 Projection saturation and the signal-to-noise inversion

When the representational channel is saturated (cognitive, organizational, or computational bandwidth), added telemetry increases the number of inconsistent constraints without increasing representational degrees of freedom. Empirically this appears as:

- more meetings and escalations,
- longer decision cycles,
- persistent disagreement despite shared data,
- growing model churn.

This is the perceptual shadow regime: more signal → more curvature.

### 5.3 Reflexivity and moving targets

Under mutual observation, measurement changes behavior. Representations become incentives; dashboards become objectives; narratives become strategies. This creates feedback loops in which the projection both observes and shapes the field, increasing the likelihood of curvature blow-ups during regime change.

---

## 6. Diagnostics: identifying curvature and perceptual shadows

This section proposes disciplined, falsifiable diagnostics rather than metaphor.

### 6.1 Candidate curvature proxies (organizational)

- **Decision latency inflation** as signal volume increases.
- **Escalation churn** (frequency of decision reversals or re-litigation).
- **Rework rate** after “decision complete.”
- **Disagreement persistence** after shared access to the same telemetry.

### 6.2 Candidate curvature proxies (observability / telemetry)

- **Alert volume vs. resolution throughput** divergence.
- **Metric disagreement** (multiple dashboards disagreeing about system health).
- **Model drift** frequency (rapid retuning of thresholds/queries due to lost interpretability).

### 6.3 Candidate computational proxies (embedding / manifold-learning surrogates)

When approximating structure from observability graphs, curvature can be proxied by **field inconsistency / flow turbulence** measures derived from embeddings or guidance vector fields (as explored in repository experiments). The goal is not “true curvature,” but an operational scalar that rises in shadow regimes.

---

## 7. Implications for intervention design

### 7.1 Why adding data can fail

If the projection is the bottleneck, adding data increases constraint load without expanding representational degrees of freedom. The correct intervention is not “more telemetry,” but:

- projection redesign (change \(\Pi_k\)),
- ontology change (add a missing dimension),
- aggregation revision (reduce conflicting constraints),
- disciplined multi-projection integration (IFM-like descent checkpoints).

### 7.2 Relationship to navigability and abstraction mobility

- **Navigability** is the system-level capacity to sustain movement under curvature.
- **Abstraction mobility** is the capacity to switch projections while preserving navigability.

Curvature/shadows describe why motion fails; abstraction mobility describes one class of response.

---

## 8. Limitations and boundary conditions

- Not all noise is curvature; exogenous randomness exists.
- Curvature proxies are context-sensitive; multiple proxies should be triangulated.
- Smooth-geometry language is a modeling move that must be justified by local regularity assumptions; discrete analogs (graph curvature, embedding inconsistency) may be more appropriate.

---

## 9. Conclusion

Curvature and perceptual shadows provide a structural explanation for why increased visibility can degrade decision-making under partial observability. When projections are treated as locally continuous, projection loss induces distortions that manifest as traversal cost, instability, and conflict. Perceptual shadows identify regimes where adding signal is counterproductive, pointing interventions toward projection discipline, ontology repair, and multi-projection integration rather than further instrumentation.

---

## References (from repository bibliographies)

The following are seeded from existing repository BibTeX bundles to avoid citation fabrication:

- Shannon (1948)
- Jaynes (2003)
- Ashby (1956)
- Kalman (1960)
- Hermann & Krener (1977)
- Isidori (1995)
- Amari & Nagaoka (2000)
- Kullback & Leibler (1951)
- do Carmo (1992)
- Lee (2018)
- Petersen (2006)
- Ollivier (2009)
- Forman (2003)
- Tenenbaum et al. (2000)
- Coifman & Lafon (2006)
- von Luxburg (2007)

(Full formatted bibliography to be generated when you choose a target citation style and bibliography file.)

---

## Provenance and related repository artifacts

- Source seed: `docs/papers/inbox/whitepaper_curvature_and_perceptual_shadows.md`
- Ontology constraint: `docs/notes/mof_patch_addendum_field_induction_and_projection_discipline.md` and `docs/notes/ontology_compliance_checklist_structural_observability.md`
- Formal substrate: `ARCHIVED-perceptual_shadows_authoritative_referee_bundle/appendices/appendix_math.tex`
- Companion constructs: `docs/papers/inbox/whitepaper_projection_discipline.md`, `docs/papers/inbox/whitepaper_navigability.md`, `docs/papers/abstraction-mobility/abstraction_mobility_paper_v0.md`

# Abstraction Mobility

## Projection Switching and Navigability Preservation under Partial Observability

### Zachary C. Nickens

> **Status:** working draft (v0)

---

## Abstract

This paper formalizes **abstraction mobility** as a capacity-level property of agents and collectives: the ability to **change projection surfaces** (i.e., shift representational levels and coordinate systems) while preserving **navigability**—sustained movement and decision continuity—under partial observability. Building on the Structural Observability research program, we model cognition and coordination as action on representations rather than direct access to systems. Projection is mandatory and induces irreducible loss; loss manifests as curvature in the Mutual Observability Field (MOF) and yields perceptual shadows where added signal increases confusion. Abstraction mobility is therefore not a generic synonym for “intelligence” but a constrained capability: it requires disciplined transitions between projections, coherence-preserving mappings, and reliable descent back into action.

We provide (i) definitions for projection surfaces, abstraction ladders, and mobility operators; (ii) a taxonomy distinguishing **vertical mobility** (across abstraction levels) from **lateral mobility** (analogical transfer across domains); (iii) characteristic failure modes (abstraction lock, context loss, domain drift) interpreted as curvature traps and mis-seaming between local hyperstructures; and (iv) candidate operational proxies (time-to-reframe, cross-domain transfer success rate, descent fidelity, and stability under novelty). We argue that many organizational pathologies—siloing, polarization, dashboard absolutism, and post-sacrificial dynamics—are better explained as systemic collapses of abstraction mobility than as deficits of motivation or information. Finally, we relate abstraction mobility to decision strings as the observable traces of successful projection switching under constraint.

---

## 1. Introduction

Complex socio-technical systems are navigated through representations: metrics, dashboards, narratives, models, roles, and categories. Agents do not act on the system directly; they act on **projections** of relational structure into cognitively usable spaces. Under partial observability, correctness is often undecidable; nevertheless, systems must continue to move. The Structural Observability program proposes **navigability**—the capacity to sustain movement without collapse under uncertainty—as the primary evaluative criterion.

A persistent phenomenon across domains is that effective learning, coordination, and strategy require movement across representational levels. Engineers alternate between logs and causal stories; leaders move between a quarterly narrative and a concrete execution plan; researchers shuttle between formal proofs and intuitive models. These moves are not free. Each shift changes what is preserved, what is discarded, and what becomes salient. Projection loss is irreducible; treating a projection as reality creates curvature that cannot be solved by adding signal.

This paper isolates a core capacity governing whether such representational movement is possible without breakdown: **abstraction mobility**.

### 1.1 Contributions

1. A formalization of abstraction mobility as **projection switching with navigability preservation**.
2. A distinction between capacity and correctness: mobility can be high even when beliefs are wrong, and low even when beliefs are locally correct.
3. A geometric interpretation of failure modes as curvature traps, saturation, and mis-seaming between local manifolds.
4. Operational proxies that allow the construct to be used in audit, diagnosis, and intervention.

### 1.2 Relation to the Structural Observability spine

The canonical spine of the repository is *Perceptual Shadows: Noise as a Mutual Observability Field in Complex Systems* (Nickens). In that paper, projection-induced curvature is treated as noise, and decision strings are modeled as geodesic-like trajectories through the induced manifold. Here we treat abstraction shifts as **changes of projection** and ask when sequences of such changes remain traversable.

---

## 2. Background and Program Primitives

### 2.1 Structural Observability and projection discipline

Structural Observability frames observability as local, partial, and reflexive. Agents maintain local views through representational artifacts. **Projection discipline** is the practice of explicitly managing projection loss rather than allowing projections to become authoritative.

Key constraints (Projection Discipline whitepaper):

- No projection is neutral.
- No projection is complete.
- Competing projections preserve incompatible dimensions.

Thus, “more data” can increase distortion when it reinforces a saturated projection.

### 2.2 Mutual Observability Field, curvature, and perceptual shadows

In *Perceptual Shadows*, the Mutual Observability Field MO(t) is induced from an observability graph and projected into k-dimensional representational spaces. Noise is defined as curvature induced by projection, and perceptual shadow as projection loss.

This paper uses the same interpretive commitments: curvature is not merely error but the geometric consequence of mandatory projection under reflexive observation.

### 2.3 Decision strings as traces of constrained navigation

Decision strings are the realized trajectories of action taken under local observability constraints. The expanded framework specification states: “Decision Strings are constrained by abstraction mobility,” and “IFM operationalizes abstraction mobility.” (expanded framework specifications).

We treat decision strings as observable artifacts: sequences of ascent, lateral traversal, and descent whose viability depends on the agent’s capacity to move across projections without coherence collapse.

---

## 3. Formal Definitions

This section keeps definitions minimal and composable with the repository’s existing primitives.

### 3.1 Systems, agents, and representations

Let a system consist of agents \(A\) embedded in an evolving relational structure. Each agent acts through a representational state \(r\) constructed from projections of available signals, social cues, and internal models.

A **projection** is any mapping from a higher-dimensional relational structure (including time-evolving dependencies) into a lower-dimensional representational space usable for decision.

### 3.2 Projection surfaces

A **projection surface** \(\Pi\) is a chosen representational frame (e.g., “SLO dashboard,” “threat model,” “user journey narrative,” “P&L lens,” “causal graph”) that:

1. selects dimensions and suppresses others,
2. defines local coordinates for reasoning,
3. induces a local metric on what counts as “near,” “similar,” or “relevant.”

Projection surfaces are not required to be mathematical manifolds to be useful; the formal claim is that they behave like coordinate charts in practice, with privileged directions and blind spots.

### 3.3 Abstraction ladders

An **abstraction ladder** for an agent is an ordered family of projection surfaces \(\{\Pi^{(0)}, \Pi^{(1)}, \dots, \Pi^{(L)}\}\) where low indices denote more concrete/action-near frames and high indices denote more pattern/structure frames.

### 3.4 Mobility operators

A **mobility operator** is a transformation \(T\) that changes the active projection surface:

- **Vertical shift:** \(T_{\uparrow}\) (ascent) or \(T_{\downarrow}\) (descent) between levels \(\Pi^{(i)}\leftrightarrow\Pi^{(i+1)}\).
- **Lateral shift:** \(T_{\rightarrow}\) between domains at comparable altitude (analogy/transfer).

### 3.5 Abstraction mobility (capacity)

**Definition (Abstraction Mobility).** Abstraction mobility is the capacity of an agent (or collective) to execute sequences of mobility operators \(T\) that change projection surfaces while preserving:

1. **coherence** (internal consistency of commitments under the new projection), and
2. **navigability** (continued ability to select and execute actions without paralysis, oscillation, or collapse).

This definition separates mobility from truth: the agent can preserve coherence relative to a projection while still being wrong about the external system.

---

## 4. Geometry of Abstraction Shifts

### 4.1 Projection switching as curvature management

A projection switch changes what dimensions are retained, thereby changing the induced curvature and shadowing profile experienced by the agent. A successful switch reduces effective curvature in the neighborhood relevant to action; an unsuccessful switch increases curvature, producing confusion, conflict, or lock-in.

### 4.2 Coherence preservation vs. information preservation

A projection switch cannot preserve all information. Mobility requires preserving **task-relevant invariants**: enough structure to continue moving and to later return (descend) without catastrophic loss.

This yields a practical criterion: a projection is acceptable if it preserves the invariants needed to descend back into action.

### 4.3 Symmetric failures: over-abstraction and over-concretization

Two symmetric pathologies follow from the ladder structure:

- **Excess abstraction:** persistent ascent without descent; explanation replaces action.
- **Over-concretization:** persistent descent without ascent; local optimization replaces pattern recognition.

In both cases, mobility collapses because traversal becomes one-way.

---

## 5. Taxonomy: Vertical and Lateral Mobility

### 5.1 Vertical abstraction mobility

Vertical mobility is the ability to move between concrete execution frames and higher-order pattern frames while:

- not losing anchoring in the action substrate,
- not converting the shift into mere rhetoric,
- maintaining the ability to return to specific constraints and commitments.

### 5.2 Lateral abstraction mobility (analogical transfer)

Lateral mobility is the ability to transfer structure across domains via analogy while:

- respecting domain constraints,
- avoiding superficial resemblance,
- and producing actionable descent in the target domain.

The key operational test of lateral mobility is **descent fidelity**: after transfer, can the agent produce correct-enough concrete moves, or does the analogy collapse on contact?

---

## 6. Failure Modes

We interpret standard failure modes in the repository as failures of mobility operators, often caused by curvature traps or mis-seaming between local hyperstructures.

### 6.1 Abstraction lock

Abstraction lock is inability to shift projections when the active projection saturates. It appears as:

- repeated reframing within a single lens,
- argumentative stasis despite increasing evidence,
- escalation of signal without increased intelligibility.

Geometrically: the agent is trapped in a basin where all nearby moves (in representational coordinates) worsen curvature.

### 6.2 Context loss

Context loss is failure to preserve descent invariants during ascent, or failure to preserve ascent invariants during descent. It appears as:

- plans that cannot be executed,
- execution that cannot be explained,
- brittle handoffs between levels (strategy ↔ operations).

### 6.3 Domain drift

Domain drift is lateral transfer where the mapping preserves rhetoric but not structure, producing misapplication. It appears as:

- importing fashionable frameworks without grounding,
- analogies that fail under stress,
- interventions that are symbolically coherent but operationally destructive.

---

## 7. Relation to Decision Strings, Mesh Coherence, and IFM

### 7.1 Decision strings as realized mobility

Decision strings are the traces left by successful mobility under constraint: ascent to reframe, lateral traversal to import structure, and descent into action. When abstraction mobility is low, decision strings fragment, collide, or terminate.

### 7.2 Mesh coherence and multi-agent mobility

In teams and organizations, mobility depends on whether local hyperstructures seam together with low deformation. High mesh coherence supplies shared coordinates that make projection switching legible across agents.

### 7.3 IFM as disciplined descent

The Integrated Forces Model is explicitly described in the repository as an operational discipline that prevents single-projection dominance at decision points. In this paper’s language, IFM provides a structured constraint on mobility sequences: it forces descent into competing projections before commitment.

---

## 8. Candidate Operational Proxies and Measurement

The framework audit proposes proxy operationalization. Here we refine them into measurable candidates.

### 8.1 Time-to-reframe

Measure the latency between a recognized failure of the current frame (e.g., persistent disagreement, escalating signal, stalled execution) and adoption of a new projection that restores coordinated action.

### 8.2 Cross-domain transfer success rate

Given a set of attempted analogical transfers (e.g., “apply incident response playbooks to product launches”), measure what fraction produce sustained improvements without generating new failure modes.

### 8.3 Descent fidelity

After an ascent or lateral shift, measure whether concrete commitments can be made that remain stable under stress (i.e., do not immediately require further redefinition).

### 8.4 Stability under novelty

When confronted with novel conditions, measure whether the agent/collective:

- maintains decision continuity,
- avoids oscillation,
- and avoids collapse into symbolic conflict.

---

## 9. Implications

### 9.1 Expertise as motion, not position

Expertise is often framed as depth (possession of low-level detail) or breadth (knowledge across domains). Abstraction mobility reframes expertise as the **capacity to move** across these levels and domains without losing navigability.

### 9.2 Organizational design as mobility support

Organizations can be evaluated by whether their artifacts and norms:

- enable explicit projection switching,
- preserve descent paths,
- and minimize curvature at seams.

### 9.3 Pathologies as mobility collapse

Many failures normally attributed to incentives or information deficits can be reframed as collapses of abstraction mobility: the system cannot change representational frames without losing coherence.

---

## 10. Conclusion

Abstraction mobility is the capacity to traverse representational levels and domains by switching projection surfaces while preserving navigability. Because projection loss is irreducible, mobility is fundamentally a curvature-management problem: transitions must preserve task-relevant invariants and maintain descent paths. This framing makes abstraction mobility operationally relevant for diagnosis, team design, and organizational intervention, and it connects naturally to decision strings as the observable trajectories of successful navigation under constraint.

---

## References (seed from repository bibliographies)

*This section is a seed list drawn from repository bibliographies and will be expanded and normalized into a consistent citation style as the draft matures.*

- Ashby, W. Ross. *An Introduction to Cybernetics*. 1956.
- Bateson, Gregory. *Steps to an Ecology of Mind*. 1972.
- Clark, Andy. *Supersizing the Mind: Embodiment, Action, and Cognitive Extension*. 2008.
- Hofstadter, Douglas R. *Gödel, Escher, Bach*. 1979.
- Hutchins, Edwin. *Cognition in the Wild*. 1995.
- Kahneman, Daniel. *Thinking, Fast and Slow*. 2011.
- Kant, Immanuel. *Critique of Pure Reason*. 1781.
- Kuhn, Thomas S. *The Structure of Scientific Revolutions*. 1962.
- Lakatos, Imre. *Proofs and Refutations*. 1976.
- Latour, Bruno. *Reassembling the Social*. 2005.
- Merleau-Ponty, Maurice. *Phenomenology of Perception*. 1945.
- Polanyi, Michael. *The Tacit Dimension*. 1966.
- Porter, Theodore M. *Trust in Numbers*. 1995.
- Scott, James C. *Seeing Like a State*. 1998.
- Shannon, Claude E. “A Mathematical Theory of Communication.” 1948.
- Tufte, Edward R. *The Visual Display of Quantitative Information*. 2001.

---

### Appendix A. Mapping to existing repository drafts

- Source seed: `docs/papers/inbox/whitepaper_abstraction_mobility.md`
- Related: `docs/papers/decision-string-theory/abstraction_mobility_and_organizational_coherence.md`
- Audit framing: `docs/papers/decision-string-theory/framework_audit_via_abstraction_mobility.md`
- Program primitives: `framework/expanded_framework_specifications_structural_observability_program.md`
- Background: `docs/papers/perceptual_shadows.pdf` and `docs/papers/inbox/whitepaper_projection_discipline.md`

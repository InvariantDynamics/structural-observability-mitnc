# OBS-2 and QFG-2 Formal Repair v0.1

**Status:** canonical type correction and experimental taxonomy; E0 science

**Claim boundary:** deterministic tests validate definitions and failure gates.
They do not establish an empirical fog-regime taxonomy, a universal observer
geometry, or scientific truth for either node.

## 1. OBS-2 - exact equivalence and approximate indistinguishability

Let a declared frame induce an observation kernel

$$
Q_F(\mathrm dy\mid x).
$$

Exact observational equivalence is kernel equality:

$$
\boxed{
x\sim_F x'
\iff
Q_F(\cdot\mid x)=Q_F(\cdot\mid x')
}
$$

Equality is reflexive, symmetric, and transitive, so this relation induces a
well-defined quotient of the state space. Rothenberg's equality of observable
probability laws and Hermann and Krener's state indistinguishability are the
closest external formal precedents identified in this slice.

For a declared purpose-sensitive divergence $D_P$ and tolerance $\epsilon$,
define approximate indistinguishability instead:

$$
\boxed{
x\approx_{F,P,\epsilon}x'
\iff
D_P\!\left(Q_F(\cdot\mid x),Q_F(\cdot\mid x')\right)\leq\epsilon
}
$$

This is a typed tolerance relation, not automatically an equivalence relation.
It is reflexive only when $D_P(q,q)=0$, symmetric only when the chosen
divergence or test is symmetric, and generally not transitive even when
$D_P$ is a metric. For total variation, kernels at distances $0.4$, $0.4$,
and $0.8$ give the counterexample $a\approx b$, $b\approx c$, but
$a\not\approx c$ at $\epsilon=0.5$.

If a quotient is operationally required, its construction must be named. The
executable repair uses connected components of a symmetrized epsilon-neighbor
graph. This produces a true partition but can merge endpoints whose divergence
exceeds epsilon. Every component therefore records its maximum pairwise
divergence and a `chain_merged` flag. That closure is a design decision, not a
fact about pointwise indistinguishability.

## 2. QFG-2 - diagnostic conditions, not established regimes

Let an experimental condition carry separately estimated quantities:

$$
C=(V_F,I_F,R_F,R_F^{\mathrm{oracle}},\rho,U),
$$

where $V_F$ is observation volume or complexity, $I_F$ is task-relevant
information, $R_F$ is bounded recoverability, $R_F^{\mathrm{oracle}}$ is an
oracle or high-resource reference when needed, $\rho$ is the resource and
access profile, and $U$ records uncertainty. Thresholds are declared before
classification. An uncertainty interval that crosses a threshold produces
`AMBIGUOUS_THRESHOLD`.

The permitted diagnostic labels are:

1. `SCARCITY_CANDIDATE`: $V_F$, $I_F$, and bounded $R_F$ are all below their
   declared thresholds;
2. `VOLUME_RELEVANCE_IMBALANCE`: $V_F$ is high while $I_F$ is low; this does
   not by itself establish saturation or degraded performance;
3. `BOUNDED_RECOVERY_GAP`: $I_F$ is high, bounded $R_F$ is low, and a declared
   oracle or high-resource control attains adequate recovery; and
4. `REPRESENTATION_GAIN_CANDIDATE`: recoverability improves while volume,
   task information, task, accessible data, capacity, compute, training
   effort, access, and estimator family are matched within declared
   tolerances.

The Information Bottleneck supplies a formal precedent for defining relevance
relative to a target variable rather than raw signal size. Hughes supplies a
narrow finite-sample precedent for performance decline as measurement
complexity grows under a particular plug-in classifier. Blackwell supplies the
rival boundary for a more-informative experiment under optimal decision use.
None establishes these four cells as universal or stable natural regimes.

## 3. Validation

Run from the repository root:

```bash
PYTHONPATH=experiments/src python3 -m unittest \
  experiments.tests.test_observational_relations \
  experiments.tests.test_fog_regimes -v
```

The tests cover exact partitions, failure of transitivity, asymmetric
divergence, chain-closure broadening, threshold ambiguity, the oracle gate,
and matched-control representation comparisons.

## 4. Promotion gates

OBS-2 requires domain-specific justification for the chosen kernel,
divergence, tolerance, and any quotient construction. QFG-2 requires
preregistered thresholds, independent estimation of $V_F$, $I_F$, and $R_F$,
matched resources and access, null and rival mechanisms, calibration, and
independent replication. Until those gates are satisfied, OBS-2 retains only a
formal-definition warrant and QFG-2 retains no empirical regime warrant.

# Observer-Relative Computational Reducibility Contract

**Version:** v0.1

**Status:** canonical methodological contract

**Evidence class:** formal and executable specification with a bounded,
hash-validated synthetic ECA result

**Canonicalization decision:**
[`2026-08-computational-reducibility-canonical-promotion.md`](../../../meta/decisions/2026-08-computational-reducibility-canonical-promotion.md)

## 1. Purpose

This contract extends Structural Observability with a controlled way to ask
whether a declared observer frame exposes a computational shortcut for a fixed
query. It separates three failures that must not be conflated:

1. **observability failure:** the frame does not retain information needed to
   answer the query at the required fidelity;
2. **shortcut failure:** the tested algorithm class does not answer more
   cheaply than the declared baseline;
3. **control failure:** an apparent gain is not distinguishable from an
   artifact exposed by the required controls.

A shortcut failure is recorded as `no_observed_shortcut`. It is not evidence of
absolute computational irreducibility.

## 2. Relational object

The trial object is

$$
\mathcal{T} =
(\mathcal{S},\mathcal{F},q,h,\epsilon,\mathcal{D},\mathcal{A},\mathcal{C}),
$$

where:

- $\mathcal{S}$ is the system and declared dynamics;
- $\mathcal{F}$ is the observer frame;
- $q$ is the fixed query or observable;
- $h$ is the prediction or intervention horizon;
- $\epsilon$ is the tolerated error;
- $\mathcal{D}$ is the evaluation distribution or held-out test set;
- $\mathcal{A}$ is the tested shortcut algorithm class; and
- $\mathcal{C}$ is the cost model.

Every empirical statement must retain this conditioning. The contract does not
permit the result of one trial to be promoted into a global property of
$\mathcal{S}$.

## 3. Required records

### 3.1 `ReducibilityQuery`

The query freezes the object being predicted and the conditions under which
the answer is accepted:

```text
query_id
observable
horizon
tolerance
error_metric
evaluation_distribution_id
```

The baseline and shortcut must use the same values. A coarse-grained query is
valid, but it is a different query from exact microstate prediction.

### 3.2 `CostModel`

Cost units must not be silently mixed. A trial selects one declared unit, such
as wall time, CPU time, estimated FLOPs, or joules.

For $N$ held-out evaluation queries and an amortization horizon $A$, define:

$$
C_{\mathrm{base/query}} =
\frac{C_{\mathrm{base,exec}}+C_{\mathrm{base,verify}}}{N},
$$

$$
C_{\mathrm{shortcut/query}} =
\frac{C_{\mathrm{frame}}+C_{\mathrm{train}}}{A}
+
\frac{C_{\mathrm{infer}}+C_{\mathrm{shortcut,verify}}}{N}.
$$

The observer-relative shortcut gain is:

$$
\mathrm{CRG} =
\log\left(
\frac{C_{\mathrm{base/query}}}
{C_{\mathrm{shortcut/query}}}
\right).
$$

Positive CRG means that the tested shortcut is cheaper under the declared
accounting model. It does not by itself establish a valid shortcut.

Construction and training costs may be amortized only when the amortization
query count is declared. Reported wall time, FLOPs, energy, and financial cost
must remain separate trials rather than being combined into an undocumented
scalar.

### 3.3 `ShortcutTrial`

A trial binds the query and cost model to:

- the system, observer frame, and tested algorithm class;
- baseline and shortcut error;
- baseline and shortcut coverage;
- a minimum coverage threshold;
- explicit query, evaluation-set, metric, and tolerance comparability flags;
- held-out evaluation state;
- required negative controls and their results; and
- the minimum log-gain threshold.

### 3.4 `ReducibilityAtlasEntry`

An atlas entry is a bounded positive result derived from a trial. It records:

- the system, frame, and query identities;
- the region or state-space scope;
- horizon, tolerance, error metric, and cost unit;
- measured shortcut gain and coverage;
- `candidate_reducibility` or `supported_reducibility`;
- a prose validity scope; and
- the evidence artifact.

Failed or incomparable trials remain in the experiment record but cannot
produce atlas entries.

## 4. Assessment states

Assessment order is significant.

| Status | Meaning |
|---|---|
| `invalid_comparison` | Query, evaluation set, error metric, or tolerance differs between baseline and shortcut. |
| `baseline_failure` | The baseline does not meet the declared fidelity or coverage gate. |
| `fidelity_failure` | The shortcut does not meet the declared fidelity or coverage gate. |
| `no_observed_shortcut` | Fidelity is acceptable, but cost gain does not exceed the threshold. |
| `control_failure` | A required, present negative control fails. |
| `candidate_reducibility` | Positive gain exists, but held-out evaluation, measured costs, or required controls are incomplete. |
| `supported_reducibility` | Matched comparison, fidelity, coverage, positive measured gain, held-out evaluation, and all required controls pass. |

The word “supported” applies only inside the recorded validity scope.

## 5. Invariants

### I1. Query identity

The baseline and shortcut answer the same $q$ at the same $h$ and $\epsilon$.
Changing from exact microstate prediction to a macro-observable is a query
change, not a shortcut.

### I2. Evaluation identity

The baseline and shortcut are evaluated on the same held-out cases with the
same metric and coverage calculation.

### I3. Honest cost boundary

Frame construction, training, inference, and verification are included.
One-time cost is amortized only over a declared query count.

### I4. Fidelity before gain

CRG is interpreted only after the baseline and shortcut satisfy the declared
error and coverage thresholds.

### I5. Positive-result controls

At least one negative control is required. A benchmark should normally include
multiple controls selected for its failure modes, such as:

- randomized or information-destroying frames;
- time-permuted trajectories;
- shuffled targets;
- no-geometry or raw-coordinate ablations;
- capacity-matched surrogate baselines; and
- distribution-shift tests.

### I6. Restricted negative conclusion

`no_observed_shortcut` means no qualifying shortcut was found in the tested
algorithm class and resource model. It must not be restated as “the system is
computationally irreducible.”

### I7. Artifact provenance

An atlas entry points to a durable experiment artifact containing the
configuration, seeds, split identity, raw metrics, controls, and cost
measurements.

## 6. First benchmark gate

The first claim-bearing implementation should use elementary cellular automata
because the dynamics and full-rollout baseline are deterministic and cheap to
audit.

The frozen v0.1 preregistration is
[`protocols/eca-reducibility-benchmark.v0.1.json`](protocols/eca-reducibility-benchmark.v0.1.json).
Its governance alignment to the sibling neural-geometry repo is documented in
[`neural-geometry-alignment.md`](neural-geometry-alignment.md).

Minimum benchmark matrix:

- more structurally simple rules plus Rule 30 and Rule 110;
- exact-state and coarse-observable queries treated as distinct tasks;
- at least two horizons;
- raw, block-coarse, and randomized frames;
- a full-rollout baseline and a capacity-matched simple surrogate;
- entity-disjoint or seed-disjoint train/test initial conditions;
- time-permuted and randomized-frame controls; and
- complete `ShortcutTrial` artifacts.

The benchmark gate is passed when at least one outside-Git run produces a
hash-validated package with reproducible split digests, a complete 36-trial
matrix, preserved negative results, valid trial records, and all classification
branches under unit-test coverage. It does not require a positive reducibility
result.

## 7. Canonical status and boundary

This v0.1 contract is canonical as a Structural Observability methodological
extension. It does not add or redefine an ontological primitive. The canonical
terms are the typed relational records, ordered assessment states, CRG after
the fidelity gate, and bounded reducibility-atlas entries defined above.

The supporting Rule 90 result validates the operation of the method for one
synthetic known algebraic shortcut. It does not authorize any of the following:

- a global reducibility classification for Rule 90 or another system;
- an absolute computational irreducibility conclusion after a failed search;
- an architecture-independent interpretation of wall-clock CRG;
- a population confidence-interval interpretation of paired repeat quantiles;
- validation of Projection Shadow, Structural Observability, LGD, LGDisc, OME,
  or another Neural Geometry metric; or
- a navigation or intervention claim without a separate contract.

The repository decision record binds this status to the reviewed protocol,
implementation commit, calibration lock, held-out artifact, and canonical
hashes while leaving generated measurement payloads outside Git.

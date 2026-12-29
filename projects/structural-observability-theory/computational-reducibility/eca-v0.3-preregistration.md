# ECA v0.3 Non-Identity Shortcut Preregistration

**Status:** frozen contract; execution not authorized

**Evidence class:** preregistration only

**Canonical protocol:** `protocols/eca-reducibility-benchmark.v0.3.json`

## Goal

ECA v0.1 preserved a complete negative benchmark matrix, while v0.2 showed
that the harness can admit Rule 204 as a nonconstant identity-system positive
control. Neither slice establishes that the harness can validate an
instance-specific shortcut whose answer is not simply the observed input.

ECA v0.3 preregisters that next test. Rule 90 is an additive cellular
automaton over \(GF(2)\). Its one-step evolution can be represented by the
shift operator

$$
F_{90} = \sigma + \sigma^{-1}.
$$

For power-of-two horizons, the Frobenius identity in characteristic two gives

$$
F_{90}^{2^k}
=
\sigma^{2^k} + \sigma^{-2^k},
$$

so the exact future state can be computed with two periodic shifts and one XOR
instead of replaying every intermediate cellular-automaton step.

This algebraic basis is established independently of the benchmark. Rule 90
is treated as a linear cellular automaton in
[Martin, Odlyzko, and Wolfram (1984)](https://doi.org/10.1007/BF01223745)
and its finite periodic dynamics are studied by
[Tadaki and Matsufuji (1993)](https://doi.org/10.1143/ptp/89.2.325).
These sources motivate the positive control; they are not evidence that this
implementation passes its preregistered gates.

## Boundary

The protocol freezes:

- Rule 90 as the sole candidate system;
- Rules 30 and 110 as guardrails;
- periodic width 521, chosen so the two power-of-two shifts do not alias;
- exact-state queries at horizons 32, 64, 128, and 256;
- zero tolerated cell error;
- one supplied two-shift XOR algorithm with no fitted parameters;
- four disjoint split roles and four disjoint semantic seed namespaces;
- nuisance transforms that construct the realized system initial state before
  evolution, followed by exact observation of that realized state;
- single-shift, permuted-frame, and independent-Bernoulli controls;
- paired host-relative timing with a frozen positive-interval rule; and
- a digest-bound artifact chain before held-out execution.

This is a known-structure benchmark. It tests whether the reducibility harness
can validate a non-identity algebraic shortcut; it does not test whether an
observer can discover that shortcut blindly. It is also not a
partial-observation experiment: the pre-nuisance latent state is not the
scoring truth, and the raw observer receives the realized system state exactly.

## Neural Geometry alignment

The protocol reuses Neural Geometry's governance semantics, not its metric
definitions:

- contract-only work does not authorize measurement;
- generator validation precedes a pre-calibration analysis specification;
- calibration access precedes a frozen calibration lock;
- primary and replication execution bind the entire preceding artifact chain;
- measured objects and semantic seeds remain split-disjoint;
- observer inputs exclude truth, future state, scoring targets, and expected
  control decisions;
- failure and abstention remain preserved; and
- generated payloads remain outside Git.

CRG remains distinct from PS, SO, LGD, LGDisc, and OME. Passing this ECA
experiment would not validate any neural-representation metric or neural
geometry claim.

## Falsifiable gate

A future held-out execution may produce a bounded Rule 90 atlas entry only if:

1. primary and replication splits independently reach zero cell error at all
   four horizons;
2. all destructive and no-geometry controls reject;
3. Rules 30 and 110 produce no supported atlas entry under the fixed Rule 90
   shortcut;
4. the lower paired timing-gain quantile is positive for at least three
   adjacent horizons in both primary and replication; and
5. every generated artifact validates against the canonical digest chain.

Any failure is preserved. Horizons, width, tolerances, controls, timing
repeats, and the gain threshold must not be widened after calibration or
held-out access.

## Cost boundary

Wall-clock seconds are the only atlas-eligible cost unit. Deterministic counts
of baseline cell updates, shifted cells, and XOR cells are emitted as separate
diagnostics. Those operation classes are not collapsed into one scalar, and
the benchmark cannot support an architecture-independent complexity claim.

## Ordered next artifacts

This slice intentionally stops before fixture generation or timing. The next
implementation slice must emit, in order:

1. `so.eca_rule90_generator_validation.v0.3`;
2. `so.eca_rule90_analysis_spec.v0.3`;
3. `so.eca_rule90_calibration_lock.v0.3`; and
4. `so.eca_rule90_held_out_execution.v0.3`.

The analysis specification must exist before any calibration payload is read.
Primary and replication results remain unauthorized until the first three
artifacts validate and their canonical hashes are frozen.

## Validation

From the repository root:

```bash
PYTHONPATH=experiments/src python3 -m \
  ps_suite.eca_reducibility_protocol_v0_3 \
  --protocol projects/structural-observability-theory/computational-reducibility/protocols/eca-reducibility-benchmark.v0.3.json

PYTHONPATH=experiments/src python3 -m unittest \
  experiments.tests.test_eca_reducibility_v0_3 -v
```

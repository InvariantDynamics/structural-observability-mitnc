# Neural Geometry Reducibility Bridge Preregistration v0.1

**Status:** contract only; no model or measurement execution authorized

**Evidence class:** proposed methodological bridge, not neural measurement or
computational-reducibility evidence

**Protocol:**
[`neural-geometry-reducibility-bridge.v0.1.json`](protocols/neural-geometry-reducibility-bridge.v0.1.json)

**Consumer binding:** the execution-blocked first design is frozen in
[`neural-geometry-reducibility-consumer-binding.md`](neural-geometry-reducibility-consumer-binding.md)
and
[`neural-geometry-reducibility-consumer-binding.v0.1.json`](protocols/neural-geometry-reducibility-consumer-binding.v0.1.json).
It makes only metadata roster and successor-conformance validation eligible;
it does not authorize prompt or model access.

## Goal

Preregister the interface by which a future neural experiment may test whether
a bounded observer frame exposes a cheaper procedure for one fixed neural
query. The bridge preserves the canonical Structural Observability definition
of Computational Reducibility Gain (CRG) and the committed Neural Geometry
metric, split, control, lineage, and artifact semantics without making either
contract evidence for the other.

## Boundary

This slice is payload-free. It neither loads a model nor reads activations,
prompts, logits, outputs, calibration data, primary data, or replication data.
It does not fit a frame or shortcut, run timing, admit an atlas entry, or
authorize a scientific claim.

A separately reviewed consumer binding must freeze the model snapshot, source
and target layers, token rule, query vector, observer frame, candidate
algorithm, data roster, splits, thresholds, cost profiles, and implementation
before any model or activation access. Structural Observability and Neural
Geometry remain separate repositories with no runtime dependency.

## Non-goals

- No global model, architecture, layer, or system reducibility classification.
- No claim that geometry causes, explains, or guarantees a shortcut.
- No redefinition or validation of Neural Geometry metrics.
- No navigation, steering, intervention, safety, mechanism, transfer, scaling,
  resonance, or allometry claim.
- No reuse of a prior consumed primary or replication split.

## Assumptions

- The future frozen model continuation is deterministic under the bound runtime
  and numerical policy.
- The source-layer state is a complete residual-stream sequence, while the
  observer receives only the declared final-token activation and frozen
  metadata.
- A bounded predictive success is evidence only for the specified system,
  frame, query, horizon, distribution, candidate class, tolerance, and cost
  model.
- Failure of the tested candidate is not evidence of computational
  irreducibility.

## Measured object and query

The proposed system is a frozen transformer continuation from a complete
source-layer residual-stream sequence. A frozen rule selects the final
non-padding token. The observer frame receives only that token's activation at
the source layer plus declared metadata.

The single query family is:

> Predict the frozen model's final-layer, final-token residual vector.

The direct baseline continues the complete source-layer sequence state through
the frozen model and returns that exact vector. The shortcut receives only the
observer-frame input and predicts the identical ordered vector under the same
error, tolerance, coverage, and evaluation cases. The consumer binding must
freeze the vector dimension, coordinate order, unit, source and target layers,
token rule, error metric, tolerance, and minimum coverage.

The horizon is the target-layer index minus the source-layer index. This is a
conditional query beginning at the shared source state; any end-to-end profile
must include upstream source-state generation equally for both procedures.

## Hypotheses

- **H_NG_CR_1 — shortcut:** the one frozen candidate meets fidelity and
  coverage gates and has positive CRG independently on primary evaluation and
  replication in the frozen primary cost unit.
- **H_NG_CR_2 — geometry context:** valid formal-v1 Neural Geometry metrics
  are co-reported as descriptors, never substituted for CRG.
- **H_NG_CR_3 — geometry attribution:** a geometry-specific interpretation is
  permitted only if a separately frozen comparator-advantage gate succeeds
  against capacity-matched raw-coordinate and randomized-frame surrogates.

## Observer and shortcut firewall

Allowed observer inputs are the source-layer final-token activation, frozen
token-position metadata, and frozen frame parameters. Target activations,
downstream outputs, the scoring target, split role, expected control decision,
and evaluation metrics are forbidden.

The consumer binding may name one candidate algorithm class and a finite
hyperparameter grid. Frame and shortcut fitting use only `METRIC_TRAINING`;
selection uses only `CALIBRATION`; no post-calibration refit or post-hoc class
expansion is allowed. Geometry scores cannot be used for candidate fitting or
selection.

## Baselines and controls

The cost baseline is full direct continuation from the same complete source
state to the same query. Before cost comparison, direct replay must reproduce
the frozen model continuation under the consumer-bound numerical policy.

Required predictive baselines are:

- training-target mean;
- capacity-matched raw-coordinate surrogate.

Required negative controls are:

- shuffled training targets;
- per-example coordinate permutation;
- independent Gaussian no-geometry features with the same dimension and
  predictor capacity.

A successful raw-coordinate surrogate may support a bounded neural shortcut,
but not geometry-specific attribution. Any failed negative control is
preserved and blocks atlas admission.

## Metric crosswalk

CRG remains owned by Structural Observability:

$$
\mathrm{CRG}
=
\log
\frac{C_{\mathrm{baseline/query}}}
{C_{\mathrm{shortcut/query}}}.
$$

It is evaluated only after fixed fidelity, coverage, and comparability gates.
It is not a Neural Geometry metric.

| Metric | Role | Direction |
|---|---|---|
| `PSE_v1` | required frame descriptor | lower is better |
| `PS_v1` | required frame descriptor | higher is better |
| `SO_v1` | required frame descriptor | higher is better |
| `LGD_v1` | required frame descriptor | lower is better |
| `LGDisc_v1` | optional frame descriptor | lower is better |

All reported values must validate under the bound
`sno_formal_metrics_v1_reference_contract`. Metric validity is not established
by this preregistration, and no metric threshold gates shortcut admission.
`OME` remains deferred and unbound because the reviewed Neural Geometry commit
does not expose a formal v1 OME contract. This protocol will not invent one.

## Splits and leakage

The exact roles are `METRIC_TRAINING`, `CALIBRATION`, `PRIMARY_EVALUATION`, and
`REPLICATION`. Assignment occurs at the leakage-group level. The training role
is further partitioned into disjoint `FRAME_FIT`, `SHORTCUT_FIT`, and
`METRIC_SCALE_FIT` supports.

Prompt, template, group, and seed overlap across roles must each be zero;
matched conditions remain in one group. Primary and replication are opened in
order, evaluated independently, and never pooled. Group rosters, assignment
hashes, and an attestation that prior consumed roles were not reused must be
frozen in the consumer binding.

Prior G4, Stage 2G, or other Neural Geometry results are design context only.
They cannot set new thresholds, select the new primary query, satisfy the new
primary or replication gates, or be relabeled as bridge confirmation.

## Cost and analysis policy

Cold-start fully burdened and warm recurring profiles must report baseline
execution and verification, frame construction, shortcut training, shortcut
inference, and shortcut verification. Wall time, CPU time, FLOP estimate, and
joules are separate trials; they cannot be scalarized into one score. The
primary unit and amortization query count are frozen before access.

Paired timing alternates baseline and shortcut order, with at least five
warmups and 51 paired repeats. Uncertainty is resampled by leakage group, not
prompt row. Multiple layers, queries, or cost units require a frozen
multiplicity policy. All prespecified queries and failures are reported.

## Admission gate and interpretation

Primary and replication must each independently satisfy the frozen fidelity,
coverage, CRG, paired-interval, control, and complete-cost gates. The lower
paired CRG interval must be positive. Formal-v1 metric records are required as
descriptive context but do not gate shortcut existence. Geometry-specific
attribution has its own comparator-advantage gate.

Failure is preserved without refitting or widening scope. The proper negative
interpretation is that the tested candidate failed in the declared setting,
not that the system is computationally irreducible.

## Artifact lineage and authorization

The ordered lineage is:

1. consumer binding;
2. roster and generator validation;
3. pre-calibration analysis specification;
4. calibration lock;
5. primary evaluation;
6. replication evaluation.

Every artifact binds all preceding identifiers and canonical JSON hashes.
Missing or mismatched lineage fails closed. Each consuming stage requires a
separate explicit authorization; this preregistration grants none.

Generated payloads must remain outside Git in an absent or empty destination.
Only aggregate, metadata, validation, and lineage records may be proposed for
Git. Raw activations, logits, prompts, and model outputs are forbidden.

## Ontology compliance

**Classification:** proposed methodological bridge, not an ontological
framework.

The system and observer are explicitly bounded; observation is relational and
non-global; the projection surface and hidden dimensions must be declared; and
the frame is not treated as the system. Field, manifold, curvature,
navigability, and intervention claims are not invoked by the CRG trial.
Failure and non-claim boundaries are explicit.

## Validation

From the repository root:

```bash
PYTHONPATH=experiments/src python3 -m \
  ps_suite.neural_geometry_reducibility_protocol_v0_1 \
  --protocol projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-bridge.v0.1.json

PYTHONPATH=experiments/src python3 -m unittest \
  experiments.tests.test_neural_geometry_reducibility_protocol_v0_1 -v
```

These commands validate a result-free contract. They do not load a model,
access activations, execute measurements, or authorize the next stage.

## Risks and rollback

- **Contract drift:** either repository may revise its contracts. Bind a new
  reviewed commit and hashes in a new protocol version; do not silently update
  this one.
- **Query leakage:** final-token-only observers may accidentally receive
  downstream or sequence-wide target information. The consumer validator must
  reject undeclared inputs and bind generation lineage.
- **Cost ambiguity:** preprocessing or verification may be omitted. Preserve
  component-level and profile-level costs and fail closed on incomplete data.
- **Geometry overclaim:** a shortcut may exist in raw coordinates. Keep CRG and
  geometry-attribution decisions separate.
- **Rollback:** remove this preregistration, protocol, validator, tests, and
  index links. No neural model, generated payload, canonical primitive, or
  Neural Geometry file is changed by this slice.

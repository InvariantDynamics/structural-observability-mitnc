# Neural Geometry Reducibility Consumer Binding v0.1

**Status:** frozen design; execution blocked

**Evidence class:** consumer design contract, not neural measurement or
computational-reducibility evidence

**Binding:**
[`neural-geometry-reducibility-consumer-binding.v0.1.json`](protocols/neural-geometry-reducibility-consumer-binding.v0.1.json)

**Parent bridge:**
[`neural-geometry-reducibility-bridge.v0.1.json`](protocols/neural-geometry-reducibility-bridge.v0.1.json),
canonical SHA-256
`54a13045aa4338efb8be9914cd93bba8641e321bbedd1bdc51be2727e72004b6`

## Goal

Freeze the first concrete consumer design for the Neural Geometry reducibility
bridge while retaining a hard stop before prompt materialization, model-byte
access, activation generation, shortcut fitting, calibration, primary
evaluation, or replication.

The binding resolves choices that would otherwise remain degrees of freedom:
model revision, layer boundary, target vector, observer frame, candidate
algorithm, metadata roster, claim thresholds, controls, metric supports, cost
profile, and analysis policy. It does not pretend that the downstream
implementation or required attestations already exist.

## Bound system and query

The expected producer is the committed Neural Geometry Pythia-410M entry:

| Field | Bound value |
|---|---|
| Model | `EleutherAI/pythia-410m-deduped` |
| Revision | `c4fc8d586d62df497f1f9b69d66d3ca419992d3e` |
| Architecture | GPT-NeoX, 24 blocks, width 1024 |
| Source | hidden-state index 12, after block 11 and before block 12 |
| Target | hidden-state index 24, after block 23 and final layer norm |
| Token | final non-padding token from `attention_mask.sum() - 1` |
| Runtime design | CPU, PyTorch eager, float32, batch 1, no cache, eval mode |

The model identity is bound through the committed Neural Geometry model
registry and a read-only config digest. That is metadata evidence only. No
weight digest or model availability claim is made; a separately hash-bound
snapshot byte attestation remains mandatory.

The direct baseline receives the complete layer-12 sequence state, attention
mask, position IDs, and causal-mask reconstruction inputs. It replays blocks
12 through 23 and final layer normalization. The observer receives only the
layer-12 final-token vector, token-position metadata, and frozen frame
parameters.

The single query is to predict the identical 1024-coordinate layer-24
final-token residual vector. Error is:

$$
e_i
=
\frac{\lVert \hat y_i-y_i\rVert_2}
{\max(\lVert y_i\rVert_2,10^{-12})}.
$$

The confirmatory fidelity gate requires:

- macro mean of group-mean error at most `0.15`;
- pooled example error 95th percentile at most `0.30`;
- coverage exactly `1.0`;
- finite values and no abstention.

These are claim thresholds fixed before any access. Calibration may choose one
ridge penalty from the finite grid and nothing else.

## Observer frame and shortcut

The frame is a deterministic standardized PCA projection from 1024 dimensions
to 64 dimensions. Coordinate means, standard deviations, and PCA components
are fit only on `FRAME_FIT`. The SVD runs in float64, components are ordered by
descending singular value, and a deterministic loading-sign rule removes sign
ambiguity. The 960-dimensional orthogonal complement is the declared hidden
surface.

The sole candidate class is multi-output affine ridge regression from 64 frame
coordinates to the 1024-coordinate target. It has 66,560 trainable parameters,
fits only on `SHORTCUT_FIT`, and selects one penalty on `CALIBRATION` from:

```text
1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1, 10, 100
```

Ties choose the largest penalty. No post-calibration refit, algorithm-class
expansion, or primary/replication feedback is allowed.

## Metadata-only roster

The validator reconstructs 100 leakage-group records without creating prompt
text or token IDs. Each group contains 16 future examples, for an expected
1,600-example distribution across four balanced synthetic domains:

- weekday offset;
- month offset;
- letter offset;
- modular integer.

The exact roles are:

| Role | Groups | Index range |
|---|---:|---|
| `METRIC_TRAINING` | 60 | 000–059 |
| `CALIBRATION` | 15 | 060–074 |
| `PRIMARY_EVALUATION` | 15 | 075–089 |
| `REPLICATION` | 10 | 090–099 |

Training is partitioned into 30 `FRAME_FIT`, 20 `SHORTCUT_FIT`, and 10
`METRIC_SCALE_FIT` groups. Group, template, and seed identities are unique by
construction. Prompt overlap cannot be evaluated until a generator exists, so
the next artifact must verify zero overlap after materialization. It must also
bind a prior-consumed-role disposition artifact; a self-attested boolean is
insufficient.

The ordered roster hash is
`4a44429878b33a35325856eeeb2d0628455189ad1d37a3ca96e77ba3a4b98251`.
Assignment, template, seed, role, and training-subpartition hashes are retained
separately in the machine-readable binding.

## Formal metric support

Formal-v1 metrics remain descriptive frame context, not shortcut gates.

- `d_M` is Euclidean distance in the raw float64 layer-12 final-token vector.
- `d_F` is Euclidean distance in the float64 PCA-64 frame.
- Pair support contains all uniformly weighted unordered pairs within each
  leakage group and never crosses a group or role.
- The formal-v1 scale is fit only on `METRIC_SCALE_FIT`.
- `PSE_v1` and `PS_v1` are required once their supports conform.
- `LGD_v1` uses the 0.10 quantile of positive intrinsic distances on
  `METRIC_SCALE_FIT` as its frozen local-radius rule.
- `SO_v1` computes coverage separately for each evaluated role and uses the
  base PCA frame plus two training-only bootstrap perturbation frames.

`SO_v1` remains blocked until the named k-nearest-neighbor topology adapter
produces a bound result ID and digest. `LGDisc_v1` remains deferred because no
multiple oriented-guidance-source contract is frozen. OME remains deferred
because the reviewed Neural Geometry formal-v1 contract does not define it.

## Baselines, controls, and attribution

Required predictive baselines are the `SHORTCUT_FIT` target mean and a
capacity-matched 64-coordinate raw-input ridge surrogate. The raw surrogate
uses the same output dimension, 66,560 parameters, ridge grid, solver, training
budget, and inference-cost ceiling.

Negative controls are:

- shuffled training targets;
- a different hidden source-coordinate permutation for every example;
- independent Gaussian 64-dimensional features.

Transform seeds are not visible to predictors. Each negative control must fail
the fidelity gate; failure is preserved and blocks atlas admission.

Geometry-specific attribution is separate from shortcut admission. It requires
the candidate macro error to be at least `0.02` lower than the raw comparator
and the lower paired group-bootstrap interval for raw-minus-candidate error to
remain positive.

## Cost and analysis binding

The primary cost unit is wall time under a single-process, single-thread CPU
profile. Both cold-start fully burdened and warm recurring profiles retain:

- baseline execution and verification;
- frame construction;
- shortcut training;
- shortcut inference and verification.

The primary gate uses warm-recurring cost with a frozen amortization count of
10,000 queries. Hidden amortization is forbidden. Timing uses
`time.perf_counter_ns`, an untimed warm-cache pass, at least five warmups, and
51 alternating paired repeats.

CRG must exceed zero and its lower paired interval must be positive. The
interval is a 10,000-resample paired percentile bootstrap over leakage groups,
with frozen seed `70001` and quantiles 0.025 and 0.975. Primary and replication
must pass independently and cannot be pooled.

## Unresolved execution blockers

A valid binding intentionally retains all of these blockers:

1. model-snapshot byte attestation is unbound;
2. prior-consumed-role disposition is unbound;
3. prompt roster and generator conformance are absent;
4. formal-metric support and topology attestation are absent;
5. the consumer runner implementation and immutable source hashes are absent;
6. the pre-calibration analysis specification is absent.

The binding validator returns
`roster_and_generator_validation_eligible = true`, but returns prompt,
model/measurement execution, and scientific-claim authority as false.

The successor
[`neural-geometry-reducibility-roster-support-conformance.v0.1.json`](protocols/neural-geometry-reducibility-roster-support-conformance.v0.1.json)
now freezes metadata support identities and synthetic topology-adapter
behavior. It does not retroactively change this binding's authority or bind an
actual topology result.

## Validation

From the repository root:

```bash
PYTHONPATH=experiments/src python3 -m \
  ps_suite.neural_geometry_reducibility_consumer_binding_v0_1 \
  --binding projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-consumer-binding.v0.1.json \
  --bridge projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-bridge.v0.1.json

PYTHONPATH=experiments/src python3 -m unittest \
  experiments.tests.test_neural_geometry_reducibility_consumer_binding_v0_1 -v
```

These commands reconstruct only metadata and validate contracts. They do not
generate prompts, read weights, load a model, create activations, train a
shortcut, run timing, or open any scientific split.

## Ontology and rollback

**Classification:** proposed methodological consumer binding, not an
ontological framework.

The system, observer, projection surface, and hidden dimensions are explicit.
Observation remains relational and non-global, and the frame is not treated as
the system. Navigation, intervention, mechanism, transfer, scaling, safety,
and global reducibility claims are not invoked.

Rollback removes this binding, validator, tests, document, and index links.
No canonical primitive, Neural Geometry file, model payload, or generated
scientific artifact is changed by this slice.

# ECA v0.3 Generator Validation and Analysis Freeze

**Status:** implemented training-only lineage slice

**Evidence class:** generator software validation and frozen analysis contract

**Canonical protocol:** `protocols/eca-reducibility-benchmark.v0.3.json`

**Execution boundary:** no calibration payload read, no timing execution, and
no primary or replication evaluation

## Purpose

This slice implements the first two artifacts required by the frozen ECA v0.3
lineage. It validates the deterministic fixture constructors and the supplied
Rule 90 power-of-two identity on `METRIC_TRAINING` fixtures, then emits a
digest-bound analysis specification before any calibration payload can be
read. It does not estimate Computational Reducibility Gain, evaluate atlas
admission, or provide scientific evidence that the shortcut passes on held-out
fixtures or under the declared host-relative timing gate.

The implementation is intentionally separate from the frozen preregistration.
The protocol remains the authority for the measured object, split roles,
semantic seed namespaces, controls, timing rule, cost boundary, and ordered
artifact chain. This module realizes only the training-side software-validation
stage authorized by that contract.

## Emitted artifacts

The command emits an exact four-file package outside Git:

| File | Schema | Function |
|---|---|---|
| `generator_validation.json` | `so.eca_rule90_generator_validation.v0.3` | Binds the canonical protocol, records deterministic training semantic digests, and verifies the supplied Rule 90 identity at every frozen horizon. |
| `analysis_spec.json` | `so.eca_rule90_analysis_spec.v0.3` | Binds the generator artifact and freezes fidelity, timing, controls, failure handling, and interpretation before calibration access. |
| `validation.json` | `so.eca_rule90_lineage_validation.v0.3` | Reconstructs both artifacts and records whether calibration-lock generation is eligible. |
| `manifest.json` | `so.eca_rule90_lineage_manifest.v0.3` | Freezes the exact file set, file hashes, and non-evidence claim boundary. |

The generator artifact records only semantic digests and declared seed values.
It does not write latent states, realized initial states, future states, timing
samples, or evaluation results. Its access audit must identify
`METRIC_TRAINING` as the sole role read and must keep calibration, primary, and
replication access false.

## Training-only identity check

For each frozen training seed tuple, nuisance policies first construct the
realized system initial state. Both the full Rule 90 rollout and the supplied
two-shift XOR procedure receive that same realized state. At each horizon
\(h \in \{32,64,128,256\}\), validation requires byte-equivalent future-state
digests across every training fixture:

$$
F_{90}^{h}(x)
=
\sigma^{h}(x) \oplus \sigma^{-h}(x).
$$

This establishes that the implementation agrees with the known algebraic
identity on the training fixtures. It is a software-validation result, not a
held-out fidelity result and not evidence of a positive timing gain.

The same stage also verifies deterministic regeneration, semantic seed
effects, binary values, fixed shape, matched control construction, and the
absence of raw-state fields. A failed semantic, algebraic, control, access, or
manifest check invalidates the lineage package.

## Frozen analysis boundary

The analysis artifact is reconstructed exactly from the canonical protocol and
the canonical hash of the generator artifact. It freezes:

- the realized-state input and exact future-state target;
- the full rollout baseline and the supplied Rule 90 shortcut;
- zero cell error at every declared horizon;
- the paired repeat timing statistic and empirical quantile interval;
- three adjacent horizons with a strictly positive lower timing-gain quantile;
- destructive, no-geometry, replication, timing, and guardrail controls;
- fail-closed ties and preserved negative results;
- machine-relative wall-clock interpretation; and
- explicit prohibitions on absolute irreducibility, neural-geometry
  validation, and architecture-independent complexity claims.

Any change to these fields after calibration access would create a different
artifact hash and fail the frozen lineage binding.

## Neural Geometry alignment

This slice implements the same governance order named in the reviewed Neural
Geometry known-geometry contracts:

1. generator validation;
2. pre-calibration analysis specification;
3. calibration lock; and
4. held-out execution.

It also preserves the four split roles, four semantic seed namespaces,
outside-Git payload rule, exact artifact binding, failure preservation, and
claim-classification discipline used by that work. No Neural Geometry runtime
code is imported, no sibling-repository file is changed, and no ECA result can
validate PS, SO, LGD, LGDisc, OME, or a neural representation claim.

## Stop condition and next gate

This slice stops when the package validates and
`calibration_lock_generation_eligible` is true while
`calibration_payload_read`, `primary_evaluation_authorized`,
`replication_authorized`, and `scientific_claim_ready` remain false.

The next slice may implement `so.eca_rule90_calibration_lock.v0.3`. That work
may read only the `CALIBRATION` split, execute the already-frozen timing
harness without tuning, and bind both artifacts emitted here. Primary and
replication remain unauthorized until the calibration lock itself validates.

## Validation

From the repository root:

```bash
OUTPUT_ROOT="$(mktemp -d /tmp/so-eca-rule90-lineage.XXXXXX)"
PYTHONPATH=experiments/src python3 -m \
  ps_suite.eca_reducibility_lineage_v0_3 \
  --protocol projects/structural-observability-theory/computational-reducibility/protocols/eca-reducibility-benchmark.v0.3.json \
  --output-dir "$OUTPUT_ROOT/report" \
  --repo-root .

PYTHONPATH=experiments/src python3 -m unittest \
  experiments.tests.test_eca_reducibility_lineage_v0_3 -v
```

Generated files belong in the temporary output directory and must not be
committed.

# ECA v0.3 Calibration Lock

**Status:** implemented calibration-only timing slice

**Evidence class:** host-relative calibration observation and no-tuning lock

**Canonical protocol:** `protocols/eca-reducibility-benchmark.v0.3.json`

**Execution boundary:** `CALIBRATION` measurement only; primary evaluation,
replication, atlas admission, and scientific claims remain unauthorized

## Purpose

This slice implements the third artifact in the frozen ECA v0.3 lineage:
`so.eca_rule90_calibration_lock.v0.3`. It accepts the validated generator and
pre-calibration analysis package, verifies their canonical bindings, constructs
only the frozen `CALIBRATION` fixtures, executes the already-declared timing
harness without tuning, and binds the observed host-relative samples into a
calibration lock.

The canonical preregistration remains unchanged and result-free. Its
contract-only stage flags describe the preregistration artifact itself; the
downstream calibration runner advances only after the generator and analysis
artifacts validate and the analysis artifact records calibration-lock
eligibility. This does not retroactively insert results or execution authority
into the protocol.

## Inputs and access boundary

The runner requires:

1. the canonical v0.3 protocol;
2. an outside-Git lineage directory emitted by
   `ps_suite.eca_reducibility_lineage_v0_3`; and
3. a separate absent or empty outside-Git output directory.

Prerequisite validation reconstructs the `METRIC_TRAINING` generator artifact.
The measurement path then materializes only the `CALIBRATION` role using seeds
in the `62xxx` namespaces. Primary and replication seeds and payloads are
forbidden. The calibration artifact records this distinction explicitly:

- `roles_read_for_prerequisite_validation = ["METRIC_TRAINING"]`;
- `roles_read_for_measurement = ["CALIBRATION"]`;
- `primary_evaluation_payload_read = false`; and
- `replication_payload_read = false`.

Latent, realized, and future-state arrays remain in memory. The package records
semantic digests, seeds, shape, and binary-state validation without writing raw
states.

## Frozen measurement

For each horizon \(h \in \{32,64,128,256\}\), the runner constructs the exact
Rule 90 scoring target once as evaluation setup. It then performs five warmups
and 51 paired repeats. Even repeats execute the full rollout before the
two-shift XOR shortcut; odd repeats reverse that order. Both timed algorithms
include exact comparison against the same scoring target.

For paired repeat \(i\), the recorded host-relative log gain is:

$$
g_i
=
\log
\frac{t_{\mathrm{full},i}}
{t_{\mathrm{shortcut},i}}.
$$

The calibration profile preserves every baseline time, shortcut time, order,
exactness result, and paired log gain. It then applies the frozen empirical
quantiles \(0.025\), \(0.5\), and \(0.975\). These are repeat-level empirical
quantiles, not a population confidence interval.

Operation counts remain separate diagnostics:

- baseline cell updates;
- shortcut shifted cells; and
- shortcut XOR cells.

They cannot be scalarized across operation classes and cannot independently
create an atlas entry.

## No-tuning lock

The calibration artifact must record an empty `frozen_parameter_changes` list
and keep every change flag false. In particular, the runner cannot change:

- horizons or width;
- fidelity tolerance;
- controls;
- timing repeats, order, quantiles, or gain threshold;
- decision rules; or
- failure interpretation.

Observed calibration intervals are descriptive. A positive or negative
calibration result is preserved, but neither result changes the frozen
protocol. Calibration does not evaluate the primary-and-replication gate and
does not support a Structural Observability, Neural Geometry, general
reducibility, or absolute irreducibility claim.

## Emitted package

The outside-Git output contains exactly:

| File | Function |
|---|---|
| `generator_validation.json` | Exact prerequisite generator artifact. |
| `analysis_spec.json` | Exact prerequisite pre-calibration analysis artifact. |
| `calibration_lock.json` | Raw paired timing samples, semantic digests, machine metadata, no-tuning record, and canonical lineage bindings. |
| `validation.json` | Fail-closed calibration-lock validation and canonical lock hash. |
| `manifest.json` | Exact file set, file hashes, and non-upgrading claim boundary. |

The validator rejects lineage drift, calibration seed drift, held-out seeds,
timing-order or arithmetic mutations, missing raw repeat samples, tuning,
result injection, manifest tampering, claim upgrades, and premature primary or
replication authority.

## Neural Geometry alignment

This slice realizes the calibration-lock position in the reviewed Neural
Geometry governance chain without importing sibling runtime code or metric
semantics. It preserves split-disjoint measured objects, semantic seed
namespaces, canonical artifact binding, outside-Git raw payloads, no post-hoc
tuning, failure preservation, and explicit evidence classification.

Computational Reducibility Gain remains distinct from PS, SO, LGD, LGDisc,
OME, and other neural-representation metrics. A valid ECA calibration lock
does not validate any Neural Geometry construct.

## Stop condition and next gate

This slice stops when the calibration package validates and the artifact chain
is complete through the calibration lock while:

- `primary_evaluation_authorized = false`;
- `replication_authorized = false`;
- `held_out_gate_evaluated = false`;
- `atlas_admission_evaluated = false`; and
- `scientific_claim_ready = false`.

The next slice may implement the one-time held-out execution artifact only
after separate explicit authorization. It must bind this calibration lock,
evaluate primary and replication independently under the same frozen rules,
preserve all negative outcomes, and avoid reopening calibration or tuning.

## Validation

From the repository root:

```bash
RUN_ROOT="$(mktemp -d /tmp/so-eca-rule90-calibration.XXXXXX)"

PYTHONPATH=experiments/src python3 -m \
  ps_suite.eca_reducibility_lineage_v0_3 \
  --protocol projects/structural-observability-theory/computational-reducibility/protocols/eca-reducibility-benchmark.v0.3.json \
  --output-dir "$RUN_ROOT/lineage" \
  --repo-root .

PYTHONPATH=experiments/src python3 -m \
  ps_suite.eca_reducibility_calibration_v0_3 \
  --protocol projects/structural-observability-theory/computational-reducibility/protocols/eca-reducibility-benchmark.v0.3.json \
  --lineage-dir "$RUN_ROOT/lineage" \
  --output-dir "$RUN_ROOT/calibration" \
  --repo-root .

PYTHONPATH=experiments/src python3 -m unittest \
  experiments.tests.test_eca_reducibility_calibration_v0_3 -v
```

Generated lineage and calibration files must remain outside Git.

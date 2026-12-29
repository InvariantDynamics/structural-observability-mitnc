# ECA v0.2 Positive-Control Calibration

**Status:** preregistered synthetic calibration slice

**Evidence class:** positive-control benchmark only

**Canonical protocol:** `protocols/eca-reducibility-benchmark.v0.2.json`

## Purpose

ECA v0.1 demonstrated that the reducibility harness could preserve negative
results and block apparent shortcuts when fidelity, cost, or controls failed.
It did not demonstrate that the same harness could admit a legitimate,
bounded shortcut. ECA v0.2 tests that missing capability.

The positive control is Rule 204. For varied binary initial states, Rule 204
preserves the state at every horizon:

$$
F_{204}^{h}(x) = x.
$$

Unlike Rule 0, this control does not collapse every input to one constant
output. A raw identity frame should therefore retain useful instance-specific
information, while label-permuted and independent-Gaussian controls should not.

Passing this calibration means only that the synthetic harness can distinguish
one declared positive control from its matched controls. It does not establish
global reducibility, irreducibility, neural geometry, or Structural Neural
Observability.

## Frozen experiment frame

| Element | v0.2 contract |
|---|---|
| Systems | Rules 0, 30, 110, and positive-control Rule 204 |
| Width | 64 cells, periodic boundary |
| Query | Exact binary state at horizons 32, 64, and 128 |
| Tolerance | Cell error rate at or below 0.05 |
| Frame | Raw identity only |
| Algorithm | Fixed closed-form ridge with alpha 0.1 |
| Splits | Metric training, reserved calibration, primary evaluation, replication |
| Nuisance | Fixed 0.01 bit-flip and 0.01 missingness probabilities |
| Controls | Label permutation, matched no-geometry, replication, positive timing interval |
| Timing | 3 warm-ups, 31 paired repeats, median components |
| Interval | Empirical 0.025 and 0.975 repeat quantiles |
| Amortization | 16, 64, 256, 1024, 4096, and 16384 queries |
| Claim cost unit | Measured wall-clock seconds only |

The calibration split remains reserved. It cannot be used to revise
tolerances, ridge parameters, timing repetitions, workloads, or the
amortization grid after primary or replication results are observed.

## Cost and timing gate

For repeat \(r\), evaluation count \(N\), and amortization count \(A\):

$$
C_{\mathrm{base/query}}^{(r)}
=
\frac{
C_{\mathrm{base,exec}}^{(r)}
+
C_{\mathrm{base,verify}}^{(r)}
}{N},
$$

$$
C_{\mathrm{shortcut/query}}^{(r)}
=
\frac{
C_{\mathrm{frame}}^{(r)}
+
C_{\mathrm{train}}^{(r)}
}{A}
+
\frac{
C_{\mathrm{infer}}^{(r)}
+
C_{\mathrm{shortcut,verify}}^{(r)}
}{N},
$$

and

$$
\mathrm{CRG}^{(r)}
=
\log
\frac{
C_{\mathrm{base/query}}^{(r)}
}{
C_{\mathrm{shortcut/query}}^{(r)}
}.
$$

The `timing_interval_positive` control passes only when the empirical 0.025
quantile of repeat-level CRG is strictly greater than the preregistered minimum
log gain of zero. Median component costs populate the `CostModel`; the
repeat-level interval remains a separate admission control.

## Calibration gate

At the frozen amortization point of 16,384 queries:

1. Rule 204 must reach `supported_reducibility` on at least two adjacent
   ordered workloads among horizons 32, 64, and 128.
2. Rules 0, 30, and 110 may produce no supported entry at that same gate.
3. Every qualifying trial must pass fidelity, coverage, label-permuted,
   no-geometry, replication, and timing-interval controls.
4. The complete package must validate with its protocol binding and manifest
   hashes.

If this gate fails, the declared action is to stop and diagnose the benchmark.
The algorithm class, tolerances, workloads, and cost threshold must not be
widened merely to manufacture a positive result.

## Operation-count boundary

The report records ECA cell-update counts and dense-design sizes as separate
non-claim diagnostics. It does not collapse ECA updates, matrix
pseudoinversion, and feature copies into one scalar because those operation
classes are not directly comparable. Only the measured wall-clock trial is
atlas-eligible in v0.2.

## Neural-geometry boundary

The v0.2 protocol retains the same governance-level bindings as v0.1:
disjoint split roles, semantic seed namespaces, matched controls,
observer/truth firewall, outside-Git artifacts, failure preservation, and
canonical contract hashes. CRG remains distinct from PS, SO, LGD, and OME.

No neural-geometry source, protocol, threshold, or evidence state is changed by
this slice.

## Execution

From the repository root:

```bash
PYTHONPATH=experiments/src python3 -m \
  ps_suite.eca_reducibility_protocol_v0_2 \
  --protocol projects/structural-observability-theory/computational-reducibility/protocols/eca-reducibility-benchmark.v0.2.json

OUTPUT_DIR="$(mktemp -d /tmp/so-eca-reducibility-v0-2.XXXXXX)"
PYTHONPATH=experiments/src python3 -m \
  ps_suite.eca_reducibility_benchmark_v0_2 \
  --protocol projects/structural-observability-theory/computational-reducibility/protocols/eca-reducibility-benchmark.v0.2.json \
  --output-dir "$OUTPUT_DIR/report" \
  --repo-root .
```

The output directory must be absent or empty and outside the Git repository.
Raw latent and observed states are never written. Timing component samples are
written because they are required to audit the empirical interval.

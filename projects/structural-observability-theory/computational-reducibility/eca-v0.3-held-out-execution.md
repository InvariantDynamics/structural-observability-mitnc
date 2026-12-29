# ECA v0.3 one-time held-out execution

**Artifact schema:** `so.eca_rule90_held_out_execution.v0.3`

**Execution state in Git:** runner implemented; generated measurement payloads
remain outside Git

**Claim boundary:** a passing artifact supports only the preregistered,
synthetic Rule 90 algebraic shortcut on the declared primary and replication
distributions, horizons, host, and implementation. It does not validate Neural
Geometry metrics and does not establish global reducibility or irreducibility.

## Frozen execution boundary

The runner consumes a preserved, validated v0.3 calibration package. It checks
an exact authorization phrase before it validates prerequisites or calls the
held-out fixture materializer. The production materializer accepts only
`PRIMARY_EVALUATION` and `REPLICATION`, and the access audit records one
execution for each role.

The two roles remain independent. Each reports:

- per-instance cell error at horizons 32, 64, 128, and 256;
- digest-only target, candidate, control, and guardrail predictions;
- all three destructive or no-geometry controls;
- fixed-formula rejection against Rules 30 and 110;
- 51 paired wall-clock repeats after five warmups; and
- a separate paired empirical log-gain interval.

No raw latent, realized, or future state is written. Raw timing pairs are
retained because they are required to reconstruct the frozen timing decision.

## Admission gate

Atlas admission is global and fail-closed. Both roles must independently have:

1. zero Rule 90 cell error at all four horizons;
2. rejection of the single-shift, permuted-frame, and independent-Bernoulli
   controls under the same zero-error gate;
3. rejection of Rules 30 and 110 under the unchanged Rule 90 formula; and
4. a strictly positive lower timing-gain quantile for at least three adjacent
   horizons.

The lineage through the calibration lock must also validate, and Rule 54 must
remain `ABSTAIN`. Only supported Rule 90 trials may become atlas entries. A
failure emits no atlas entry and preserves the preregistered negative
interpretation without tuning or protocol widening.

## Implementation/test separation

Default tests never call the held-out fixture materializer. They use a
`METRIC_TRAINING` seed for a small software rehearsal and synthetic summary
records for gate, mutation, trial, and atlas validation. This proves that:

- missing authorization stops before fixture access;
- nonadjacent timing successes do not satisfy the gate;
- a failed control or replication result blocks atlas admission;
- lineage, raw-state, and claim upgrades fail validation; and
- typed `ShortcutTrial` assessment and `ReducibilityAtlasEntry` admission
  remain consistent with the report.

## One-time execution

First preserve a fresh lineage and calibration package in a durable directory
outside Git. Then, from an immutable reviewed commit, run the following command
once with a new empty output directory:

```bash
PYTHONPATH=experiments/src python3 -m \
  ps_suite.eca_reducibility_held_out_v0_3 \
  --protocol projects/structural-observability-theory/computational-reducibility/protocols/eca-reducibility-benchmark.v0.3.json \
  --calibration-dir <preserved-calibration-directory-outside-git> \
  --output-dir <new-empty-held-out-directory-outside-git> \
  --repo-root . \
  --authorize-held-out-once I_AUTHORIZE_PRIMARY_AND_REPLICATION_ONCE
```

Do not rerun the command to seek a more favorable timing interval. Preserve
either outcome.

The exact output set is:

- `generator_validation.json`
- `analysis_spec.json`
- `calibration_lock.json`
- `held_out_report.json`
- `validation.json`
- `summary.md`
- `manifest.json`

The package validator re-hashes the copied prerequisites and manifest and
recomputes the gate, typed trials, atlas entries, timing arithmetic, and claim
boundary from stored non-state evidence. It does not regenerate either
held-out fixture.

## Neural Geometry alignment

This artifact realizes the reviewed split, semantic seed namespace, negative
control, digest lineage, outside-Git payload, and evidence-classification
semantics. It imports no Neural Geometry runtime code. Computational
Reducibility Gain remains distinct from PS, SO, LGD, LGDisc, OME, and other
neural-representation metrics.

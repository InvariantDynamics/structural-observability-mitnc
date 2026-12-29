# Computational Reducibility under Structural Observability

**Status:** canonical Structural Observability methodological contract

**Contract versions:** v0.1 benchmark, v0.2 identity-system calibration, and
v0.3 non-identity shortcut lineage through one-time held-out execution

**Claim state:** synthetic calibration evidence only in Git; the held-out
runner writes generated evidence outside Git; no general reducibility,
irreducibility, or neural-geometry result

**Canonicalization decision:**
[`2026-08-computational-reducibility-canonical-promotion.md`](../../../meta/decisions/2026-08-computational-reducibility-canonical-promotion.md)

This submodule studies when an observer frame exposes a computational shortcut
for a fixed question about a system. It does not classify whole systems as
globally reducible or irreducible.

The operative unit is:

$$
(\text{system},\text{frame},\text{query},\text{horizon},
\text{tolerance},\text{distribution},\text{cost model}).
$$

## Contents

- [`formal-spec.md`](formal-spec.md) defines the v0.1 claim boundary,
  cost equation, trial states, controls, and promotion gate.
- [`eca-v0.2-calibration.md`](eca-v0.2-calibration.md) defines the additive
  Rule 204 positive-control, repeated-timing, and amortization-crossover gate.
- [`eca-v0.3-preregistration.md`](eca-v0.3-preregistration.md) freezes a
  non-identity Rule 90 algebraic-shortcut experiment and blocks execution
  until its generator, analysis-specification, and calibration-lock artifacts
  exist and validate.
- [`eca-v0.3-generator-analysis.md`](eca-v0.3-generator-analysis.md)
  implements the training-only generator validation and freezes the
  digest-bound analysis specification before calibration access.
- [`eca-v0.3-calibration-lock.md`](eca-v0.3-calibration-lock.md) executes the
  frozen calibration-only timing harness, records raw paired repeats, and
  emits a no-tuning lock while held-out execution remains unauthorized.
- [`eca-v0.3-held-out-execution.md`](eca-v0.3-held-out-execution.md) defines
  the capability-gated, one-time primary and replication runner, exact
  outside-Git package, independent split gates, and bounded interpretation.
- [`neural-geometry-alignment.md`](neural-geometry-alignment.md) binds the ECA
  benchmark to the sibling repo's split, seed, control, lineage, artifact, and
  claim-boundary semantics without treating ECA evidence as neural validation.
- [`neural-geometry-reducibility-preregistration.md`](neural-geometry-reducibility-preregistration.md)
  freezes a payload-free bridge for one future neural shortcut query, with
  exact metric semantics, controls, split isolation, costs, and ordered
  authorization. It does not authorize model or measurement execution.
- [`neural-geometry-reducibility-consumer-binding.md`](neural-geometry-reducibility-consumer-binding.md)
  freezes the first Pythia-410M layer-12-to-24 consumer design, deterministic
  metadata roster, PCA-64/ridge candidate, thresholds, metric supports, costs,
  and unresolved execution blockers.
- [`neural-geometry-reducibility-roster-support-conformance.md`](neural-geometry-reducibility-roster-support-conformance.md)
  freezes the metadata support identities and executable synthetic behavior of
  the group-local topology adapter while retaining every neural execution gate.
- [`neural-geometry-reducibility-preaccess-requirements.md`](neural-geometry-reducibility-preaccess-requirements.md)
  freezes the role-blind semantic roster plus future prompt, snapshot, and
  prior-role evidence requirements without opening any access boundary.
- [`protocols/eca-reducibility-benchmark.v0.1.json`](protocols/eca-reducibility-benchmark.v0.1.json)
  is the result-free, fail-closed benchmark preregistration.
- [`protocols/eca-reducibility-benchmark.v0.2.json`](protocols/eca-reducibility-benchmark.v0.2.json)
  is the result-free positive-control calibration preregistration. It does not
  modify or retroactively tune v0.1.
- [`protocols/eca-reducibility-benchmark.v0.3.json`](protocols/eca-reducibility-benchmark.v0.3.json)
  is the result-free non-identity shortcut preregistration. It does not
  authorize measurement execution.
- [`protocols/neural-geometry-reducibility-bridge.v0.1.json`](protocols/neural-geometry-reducibility-bridge.v0.1.json)
  is the result-free Neural Geometry bridge contract.
- [`protocols/neural-geometry-reducibility-consumer-binding.v0.1.json`](protocols/neural-geometry-reducibility-consumer-binding.v0.1.json)
  is the exact consumer design binding. It makes only the next conformance
  artifact eligible and grants no prompt, model, or measurement access.
- [`protocols/neural-geometry-reducibility-roster-support-conformance.v0.1.json`](protocols/neural-geometry-reducibility-roster-support-conformance.v0.1.json)
  freezes metadata support identities and the synthetic behavior of the named
  topology adapter. Actual topology, prompt, model, and measurement authority
  remain unbound.
- [`protocols/neural-geometry-reducibility-preaccess-requirements.v0.1.json`](protocols/neural-geometry-reducibility-preaccess-requirements.v0.1.json)
  freezes semantic generation and the schemas that future prompt, model
  snapshot, and prior-role attestations must satisfy. No such attestation is
  bound by the contract.
- [`schemas/`](schemas/) contains JSON Schema contracts for
  `ReducibilityQuery`, `CostModel`, `ShortcutTrial`, and
  `ReducibilityAtlasEntry`.
- [`fixtures/`](fixtures/) contains contract fixtures. They are synthetic
  examples and are not evidence.
- [`experiments/src/ps_suite/reducibility.py`](../../../experiments/src/ps_suite/reducibility.py)
  implements the typed records and semantic assessment.
- [`experiments/tests/test_reducibility.py`](../../../experiments/tests/test_reducibility.py)
  checks cost accounting, status transitions, and atlas-entry admission.

## Validation

From the repository root:

```bash
python3 -m json.tool \
  projects/structural-observability-theory/computational-reducibility/fixtures/supported-shortcut-trial.v0.1.json \
  >/dev/null
PYTHONPATH=experiments/src python3 -m unittest discover \
  -s experiments/tests -p 'test_*reducibility*.py' -v
```

The v0.2 protocol and runner are additive:

```bash
PYTHONPATH=experiments/src python3 -m \
  ps_suite.eca_reducibility_protocol_v0_2 \
  --protocol projects/structural-observability-theory/computational-reducibility/protocols/eca-reducibility-benchmark.v0.2.json
```

Validate the frozen v0.3 contract:

```bash
PYTHONPATH=experiments/src python3 -m \
  ps_suite.eca_reducibility_protocol_v0_3 \
  --protocol projects/structural-observability-theory/computational-reducibility/protocols/eca-reducibility-benchmark.v0.3.json
```

Validate the result-free Neural Geometry bridge:

```bash
PYTHONPATH=experiments/src python3 -m \
  ps_suite.neural_geometry_reducibility_protocol_v0_1 \
  --protocol projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-bridge.v0.1.json
```

This command validates only the preregistration. It does not load a model,
access activations, fit a shortcut, run timing, or authorize a consuming stage.

Validate the execution-blocked consumer design:

```bash
PYTHONPATH=experiments/src python3 -m \
  ps_suite.neural_geometry_reducibility_consumer_binding_v0_1 \
  --binding projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-consumer-binding.v0.1.json \
  --bridge projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-bridge.v0.1.json
```

This reconstructs metadata only. Prompt materialization, model-byte access,
activation generation, shortcut fitting, and all evaluation roles remain
unauthorized.

Validate the metadata-only roster runner and support conformance:

```bash
PYTHONPATH=experiments/src python3 -m \
  ps_suite.neural_geometry_reducibility_roster_support_conformance_v0_1 \
  --contract projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-roster-support-conformance.v0.1.json \
  --binding projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-consumer-binding.v0.1.json \
  --bridge projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-bridge.v0.1.json
```

This validates exact support membership and synthetic adapter behavior only.
It does not bind neural distances, metric values, topology results, or any
execution authority.

Validate the payload-free pre-access requirements:

```bash
PYTHONPATH=experiments/src python3 -m \
  ps_suite.neural_geometry_reducibility_preaccess_requirements_v0_1 \
  --requirements projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-preaccess-requirements.v0.1.json \
  --parent-conformance projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-roster-support-conformance.v0.1.json \
  --binding projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-consumer-binding.v0.1.json \
  --bridge projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-bridge.v0.1.json
```

This reconstructs semantic metadata only. It does not materialize prompts,
instantiate a tokenizer, read snapshot bytes, inspect prior prompt inventories,
or create evidence.

Generate its training-only lineage package outside Git:

```bash
OUTPUT_DIR="$(mktemp -d /tmp/so-eca-rule90-lineage.XXXXXX)"
PYTHONPATH=experiments/src python3 -m \
  ps_suite.eca_reducibility_lineage_v0_3 \
  --protocol projects/structural-observability-theory/computational-reducibility/protocols/eca-reducibility-benchmark.v0.3.json \
  --output-dir "$OUTPUT_DIR/report" \
  --repo-root .
```

This command reads only `METRIC_TRAINING` seeds. It emits no raw states, does
not read calibration payloads, does not run timing, and does not authorize
primary or replication evaluation.

Advance a validated lineage through the calibration lock:

```bash
CALIBRATION_DIR="$(mktemp -d /tmp/so-eca-rule90-calibration.XXXXXX)"
PYTHONPATH=experiments/src python3 -m \
  ps_suite.eca_reducibility_lineage_v0_3 \
  --protocol projects/structural-observability-theory/computational-reducibility/protocols/eca-reducibility-benchmark.v0.3.json \
  --output-dir "$CALIBRATION_DIR/lineage" \
  --repo-root .
PYTHONPATH=experiments/src python3 -m \
  ps_suite.eca_reducibility_calibration_v0_3 \
  --protocol projects/structural-observability-theory/computational-reducibility/protocols/eca-reducibility-benchmark.v0.3.json \
  --lineage-dir "$CALIBRATION_DIR/lineage" \
  --output-dir "$CALIBRATION_DIR/calibration" \
  --repo-root .
```

The second command measures only `CALIBRATION`, applies no tuning, and keeps
primary evaluation, replication, atlas admission, and scientific claims
unauthorized.

After preserving a valid calibration package, the held-out runner may be
invoked once from an immutable reviewed commit with the exact authorization
phrase documented in `eca-v0.3-held-out-execution.md`. Default tests do not
materialize either held-out fixture.

## Canonical promotion record

The canonical promotion gate was completed on August 5, 2026:

1. the records and cost semantics survive review;
2. the controlled ECA benchmark emits and validates them;
3. null and negative controls are implemented;
4. results remain explicitly relative to the tested frame, query, algorithm
   class, evaluation distribution, and resource model; and
5. the repository decision record and canonical-index updates were made.

Canonical status applies to the observer-relative measurement contract, typed
records, assessment states, CRG semantics, and bounded atlas admission rules.
It does not promote the synthetic ECA result into a general system property or
authorize a Neural Geometry claim.

Generate a benchmark package outside Git:

```bash
OUTPUT_DIR="$(mktemp -d /tmp/so-eca-reducibility.XXXXXX)"
PYTHONPATH=experiments/src python3 -m \
  ps_suite.eca_reducibility_benchmark \
  --protocol projects/structural-observability-theory/computational-reducibility/protocols/eca-reducibility-benchmark.v0.1.json \
  --output-dir "$OUTPUT_DIR/report" \
  --repo-root .
```

Generate the v0.2 calibration package with the same outside-Git boundary:

```bash
OUTPUT_DIR="$(mktemp -d /tmp/so-eca-reducibility-v0-2.XXXXXX)"
PYTHONPATH=experiments/src python3 -m \
  ps_suite.eca_reducibility_benchmark_v0_2 \
  --protocol projects/structural-observability-theory/computational-reducibility/protocols/eca-reducibility-benchmark.v0.2.json \
  --output-dir "$OUTPUT_DIR/report" \
  --repo-root .
```

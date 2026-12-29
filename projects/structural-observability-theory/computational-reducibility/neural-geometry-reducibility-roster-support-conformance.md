# Neural Geometry Roster Runner and Support Conformance v0.1

**Status:** software conformant; neural execution blocked

**Evidence class:** metadata and synthetic software conformance, not neural
measurement or computational-reducibility evidence

**Contract:**
[`neural-geometry-reducibility-roster-support-conformance.v0.1.json`](protocols/neural-geometry-reducibility-roster-support-conformance.v0.1.json)

**Parent binding:**
[`neural-geometry-reducibility-consumer-binding.v0.1.json`](protocols/neural-geometry-reducibility-consumer-binding.v0.1.json),
canonical SHA-256
`680a3f3238a23f09ecabff352fca7f9cc8b7ca24595b7747f81e96f99897922b`

## Goal and boundary

This slice closes two pre-execution ambiguities in the frozen Pythia-410M
consumer design:

1. the exact metadata identities supplied to each formal metric support;
2. the executable semantics of the named k-nearest-neighbor topology adapter.

The runner can reconstruct and optionally write a metadata-only support
manifest to a new empty directory outside Git. Its synthetic fixtures exercise
adapter behavior. It cannot create prompts or token IDs, import or load a
model, read weights or activations, compute neural metric values, fit a
shortcut, inspect calibration or held-out roles, or bind a topology result.

## Deterministic support identities

Each of the 100 frozen leakage groups expands to 16 metadata example IDs. Each
group contributes all 120 unordered within-group pairs. Pair ordering is group
index, left example index, then right example index. Cross-group and cross-role
pairs are impossible by construction.

| Support | Groups | Examples | Pairs |
|---|---:|---:|---:|
| `METRIC_SCALE_FIT` | 10 | 160 | 1,200 |
| `CALIBRATION` | 15 | 240 | 1,800 |
| `PRIMARY_EVALUATION` | 15 | 240 | 1,800 |
| `REPLICATION` | 10 | 160 | 1,200 |
| Full metadata roster | 100 | 1,600 | 12,000 |

The canonical metadata-only support-manifest digest is
`6d499cc96521c15279c470cadfaf982da4171ef92c4e4b7a045264b565601673`.
Role-local example and pair digests, complete-row digests, and the two
training-only bootstrap membership digests are frozen in the contract.

The two perturbation frames draw 30 `FRAME_FIT` groups with replacement using
a SHA-256-indexed sampler at seeds `64002` and `64003`. No calibration,
primary, or replication group can enter frame construction.

## Formal metric binding

The support manifest supplies identities for the reviewed Neural Geometry
formal-v1 contract:

- evaluation and coverage supports are role-local;
- scale calibration uses only `METRIC_SCALE_FIT` and is disjoint from all
  evaluated roles;
- stability begins with the base frame and then the two frozen training-only
  bootstrap frames;
- the `LGD_v1` local radius is the linear type-7 0.10 quantile of positive
  intrinsic `METRIC_SCALE_FIT` distances;
- zero intrinsic-distance pairs remain in evaluation support.

No distance or metric value is present in this slice.

The Neural Geometry builder requires the first stability-frame identifier to
be the literal `base`. The conformance contract therefore freezes an explicit
alias from consumer frame `training_only_standardized_pca64_v0_1` to that
producer sentinel; it does not rename or silently substitute the consumer
frame.

The alignment review exposed one deliberate blocker: Neural Geometry's
monolithic `build_formal_sno_metrics` entry point also requires the four
`LGDisc_v1` guidance fields. The consumer binding defers `LGDisc_v1` because it
has no frozen multi-source oriented-guidance contract. This conformance artifact
therefore binds the PSE, PS, LGD, and SO input identities but leaves the
guidance inputs and the observer frame's `guidance_coordinate_frame` unbound,
and does not authorize the monolithic report builder. That mismatch must be
resolved explicitly; placeholder guidance values are forbidden.

## Topology adapter

`knn10_component_and_edge_preservation_v0_1` operates independently inside
each 16-example evaluation group:

- exclude self and choose ten neighbors by ascending distance, breaking ties
  by example index;
- compute per-node Jaccard similarity on directed neighbor sets;
- compute connected components on the undirected union of directed k-NN
  edges;
- require equal intrinsic and frame component counts in every group;
- require the mean per-node neighbor Jaccard over the role to be at least
  `0.80`.

Missing, nonfinite, negative, nonsquare, nonzero-diagonal, or asymmetric
distance inputs fail closed.

The deterministic conformance suite contains one identity-preserving case and
one destructive node-relabeling case. The first must pass and the second must
fail. Passing these fixtures establishes software behavior only. The actual
Neural Geometry topology result ID and digest remain null.

Neural Geometry's reviewed `topology_reports.py` is bound only as the source
pattern for synthetic conformance and claim labeling. It implements a
threshold-graph synthetic adapter, not this k-NN adapter, and is not represented
as the implementation source for `knn10_component_and_edge_preservation_v0_1`.

## Remaining blockers

This slice does not resolve:

1. the model-snapshot byte attestation;
2. prior-consumed-role disposition;
3. prompt-generator and materialized-roster conformance;
4. an activation-backed topology attestation;
5. the consumer model runner implementation;
6. the pre-calibration analysis specification;
7. the formal-v1 guidance-field mismatch described above.

All prompt, model, measurement, calibration, primary, replication, atlas, and
scientific-claim authorities remain false.

The successor
[`neural-geometry-reducibility-preaccess-requirements.v0.1.json`](protocols/neural-geometry-reducibility-preaccess-requirements.v0.1.json)
now freezes the semantic roster and the evidence schemas for prompt, snapshot,
and prior-role conformance. It binds no evidence and does not change this
artifact's access boundary.

## Validation and optional emission

Validate without writing an artifact:

```bash
PYTHONPATH=experiments/src python3 -m \
  ps_suite.neural_geometry_reducibility_roster_support_conformance_v0_1 \
  --contract projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-roster-support-conformance.v0.1.json \
  --binding projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-consumer-binding.v0.1.json \
  --bridge projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-bridge.v0.1.json
```

Optionally add `--output-dir <new-empty-directory-outside-git>` to emit only:

- `support-manifest.json`;
- `synthetic-topology-conformance.json`.

The runner rejects repository-local and nonempty destinations.

## Ontology and rollback

**Classification:** software conformance for one observer-relative proposed
method, not an ontological framework.

The system, state, frame, support, and query remain bounded. Synthetic adapter
behavior is not neural topology evidence, and no local result is promoted into
a general property of the model or system.

Rollback removes this contract, validator/runner, tests, document, and index
links. No Neural Geometry file or generated scientific artifact is changed.

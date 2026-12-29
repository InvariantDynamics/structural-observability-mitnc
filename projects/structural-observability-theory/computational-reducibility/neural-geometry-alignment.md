# Neural Geometry Alignment Snapshot

**Initial review:** 2026-07-23

**v0.3 re-review:** 2026-07-30

**Neural bridge re-review:** 2026-08-05

**Status:** reviewed alignment contract; no neural-geometry repo mutation

**Evidence class:** repo-local protocol and implementation crosswalk

**Structural Observability slices:** ECA reducibility benchmarks v0.1-v0.3
and Neural Geometry reducibility bridge v0.1

## Goal

Keep the computational-reducibility experiment compatible with the scientific
and governance discipline already implemented in the sibling
`InvariantDynamics/neural-geometry` repository, while preserving a strict
distinction between:

- Structural Observability theory;
- observer-relative computational shortcut measurement;
- Structural Neural Observability metrics; and
- neural-system empirical validation.

## Boundary

The review used the neural-geometry repository on branch
`codex/stage2-known-geometry-preregistration`, with reviewed `HEAD`
`111bcd6fa29afacee262c7c16660f946c1c614ee`. That worktree contained active
uncommitted Stage 2A changes, so it was treated as read-only.

The exact protocol bindings used by the ECA contract are:

| Neural-geometry artifact | Canonical JSON SHA-256 |
|---|---|
| `protocols/measurement_contracts/known_geometry_measurement_protocol_v1.json` | `e1bcfbca779a8a6461f2b436e93691a8f9b050526e894b7da33047b3f73e1d70` |
| `protocols/metric_contracts/sno_formal_metrics_v1.json` | `de241a2a32e0799ea6e9555e82d4a607a6e19d2035f7bc82bf88596c4cb5fbe1` |

These hashes bind the reviewed contract semantics. They do not imply that the
neural-geometry branch or its uncommitted work was released.

The v0.3 re-review confirmed the same canonical hashes against the live
read-only Neural Geometry worktree. It adds a stricter, ordered artifact chain
without changing either sibling repository contract.

The bridge re-review used a clean, detached read-only worktree at committed
Neural Geometry revision `603b236552482479463f246892e0b538be06afd1` and
confirmed the same two canonical hashes. The active Neural Geometry worktree
contained unrelated uncommitted work and remained untouched. The bridge is
defined by
[`neural-geometry-reducibility-preregistration.md`](neural-geometry-reducibility-preregistration.md)
and its exact
[`v0.1 protocol`](protocols/neural-geometry-reducibility-bridge.v0.1.json).

## Non-goals

- Do not import neural-geometry code as a runtime dependency.
- Do not redefine PS, SO, LGD, OME, SAT, OSTR, OSTER, or active tomography.
- Do not treat ECA results as validation of neural representation geometry.
- Do not infer that a shared protocol shape establishes a shared scientific
  mechanism.
- Do not promote the current ECA tolerance values into neural calibration
  thresholds.
- Do not treat a bridge contract as permission to load a model, access an
  activation, fit a shortcut, or open any held-out split.

## Alignment crosswalk

| Neural-geometry control | ECA reducibility implementation |
|---|---|
| Contract-only preregistration | Committed ECA protocol contains no results and is validated fail-closed before execution. |
| Four split roles | Exact `METRIC_TRAINING`, `CALIBRATION`, `PRIMARY_EVALUATION`, and `REPLICATION` roles are preserved. |
| Four semantic seed namespaces | Exact `latent_generation`, `observation_noise`, `missingness`, and `control_transform` namespaces are preserved and disjoint across roles. |
| Semantic seed effect | Same configuration and seeds reproduce identical semantic digests; changed latent seeds must change the latent digest. |
| Matched controls | Raw identity is the preserving control; label permutation is destructive; independent Gaussian features are the no-geometry control. |
| Recognition boundary | Rules 0, 30, and 110 are in the declared library; Rule 54 is recorded as out-of-library and must `ABSTAIN`. |
| Truth/observer firewall | Frame constructors receive observed state only; future state, scoring target, and expected control decisions are forbidden inputs. |
| Threshold leakage prevention | Ridge parameters and query tolerances are fixed in the protocol; primary and replication data cannot tune them. |
| Primary/replication separation | Primary and replication errors are computed and reported separately. |
| Outside-Git payload policy | Generated report packages must be written outside the repository to an absent or empty directory. |
| Failure preservation | Fidelity, cost, control, and replication failures remain in the report and block atlas admission. |
| Canonical binding | Reports bind the ECA protocol's canonical JSON hash and retain the neural-geometry protocol hashes. |
| Claim classification | Protocol, generated report, validation, and manifest each carry non-upgrading claim classifications. |
| Pre-calibration analysis | v0.3 requires a digest-bound analysis specification before any calibration payload is read. |
| Ordered lineage | v0.3 freezes generator validation, analysis specification, calibration lock, and held-out execution as a fail-closed digest chain. |
| Execution authority | The v0.3 preregistration explicitly keeps calibration read, primary evaluation, and replication unauthorized. |
| Semantic nuisance seeds | v0.3 nuisance seeds construct the realized system initial state before evolution; the observer receives that state exactly, so seed effects are semantic without creating an undeclared partial-observation claim. |
| Neural query identity | Bridge v0.1 fixes one query family and requires the future consumer binding to freeze exact source/target layers, token rule, vector order and unit, error, tolerance, and coverage before access. |
| Metric/shortcut separation | Formal-v1 Neural Geometry metrics are co-reported descriptors; CRG remains a separate Structural Observability cost comparison. |
| Neural split isolation | Bridge v0.1 preserves the four roles and adds disjoint frame-fit, shortcut-fit, and metric-scale-fit training subpartitions. |
| Prior-evidence firewall | Past G4, Stage 2G, and other consumed measurements are design context only and cannot satisfy the bridge primary or replication gates. |

## Metric boundary

Computational Reducibility Gain is:

$$
\mathrm{CRG}
=
\log
\frac{C_{\mathrm{baseline/query}}}
{C_{\mathrm{shortcut/query}}}.
$$

CRG is a cost comparison after a fixed-fidelity gate. It is not a replacement
or alias for:

- Projection Shadow;
- Structural Observability;
- Local Geodesic Distortion; or
- Off-Manifold Energy.

Those metrics characterize information, geometry, and validity properties of
an observer frame. CRG asks whether a qualifying frame-conditioned procedure is
cheaper than a declared baseline. A future neural experiment may report these
quantities together, but each must retain its own semantics, calibration, and
failure state.

The reviewed formal-v1 metric contract implements `PSE_v1`, `PS_v1`, `SO_v1`,
`LGD_v1`, and `LGDisc_v1`. `PSE_v1`, `LGD_v1`, and `LGDisc_v1` are
lower-is-better; `PS_v1` and `SO_v1` are higher-is-better. `OME` is not present
as a formal v1 metric in that contract, so bridge v0.1 defers it instead of
inventing a binding or treating its absence as a pass.

## Assumptions

- Elementary cellular automata are a synthetic audit surface, not a proxy that
  automatically transfers to neural networks.
- Single-process wall-clock timing is sufficient for an initial engineering
  benchmark but not for architecture-independent complexity claims.
- Fixed ridge regression is an intentionally weak baseline and does not exhaust
  possible shortcut algorithms.
- Calibration is reserved but unused in ECA v0.1; tolerances are fixed in the
  protocol before primary evaluation.

## Validation path

1. Validate the result-free ECA protocol and its neural-geometry bindings.
2. Verify split and seed isolation plus semantic reproducibility.
3. For v0.3, validate generator identity and freeze the analysis specification
   before reading calibration data.
4. Bind the no-tuning calibration lock before authorizing primary or
   replication execution.
5. Execute an authorized benchmark into an outside-Git empty directory.
6. Validate all emitted `ShortcutTrial` records and atlas-entry admission.
7. Verify the exact report-package file set and hashes.
8. Preserve all negative results and confirm that raw states are absent.

## Risks and rollback

- **Timing instability:** wall-clock CRG may change across hosts. Retain the
  machine-relative claim and add CPU/FLOP trials separately rather than mixing
  units.
- **Control weakness:** constant-output systems can make destructive controls
  uninformative. Preserve control failures; do not force a positive atlas
  entry.
- **Contract drift:** neural-geometry hashes may change. Update the binding only
  after reviewing the new canonical contracts and rerunning mutation tests.
- **Overgeneralization:** ECA results may be rhetorically overextended to neural
  systems. The report and validator keep neural validation authorization false.
- **Rollback:** remove the proposed ECA module and runner files. No canonical
  Structural Observability primitive or neural-geometry file was modified.

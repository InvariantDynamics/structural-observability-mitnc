# Experiments (Structural Observability)

Conventions:
- Put notebooks in `notebooks/`.
- Put reusable code in `src/` and import it from notebooks.
- Write outputs (figures/tables/caches) to `artifacts/`.
- Keep raw inputs in `data/`.

Environment:
- Python 3.
- Install deps from `requirements.txt`.

## Epistemic Array evidence seed v0.6

Validate the frozen-v0.5-plus-accepted-MOF rebuild, its exact three-node
evidence-register delta, 40-sheet workbook, manifest, lock, and local release
archive with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_epistemic_array_seed_v06.py
```

The validator requires the v0.5 graph and every non-MOF brittleness row to
remain unchanged. It requires nine bounded standalone MOF claim warrants, two
non-positive claim withholdings, all three whole-node withholdings, and the
accepted 50 High / 25 Medium / 25 Medium evidence-chain scores. The Critical
band contains 72 nodes, 63 of which are eligible for a separate next review.
No node is silently selected, and no fault, monograph, scientific-result,
action-authority, publication, commit, or push effect is created.

## MOF-1 / MOF-2 / MOF-3 claim, node-status, and brittleness integration

Validate the accepted sidecar overlay with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_critical_band_mof123_node_warrant_brittleness_integration.py
```

The overlay grants nine exact source-bounded standalone claim warrants,
preserves two non-positive boundaries, withholds all three whole-node warrants,
and recalculates MOF-1 to 50 High, MOF-2 to 25 Medium, and MOF-3 to 25 Medium.
The frozen v0.5 graph and base registers remain byte-identical. The overlay is
approved input for a later v0.6 rebuild and creates no fault, monograph,
publication, commit, or push effect.

## MOF-1 / MOF-2 / MOF-3 node-warrant and brittleness review decision

Validate the accepted seventeen-item human decision with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_critical_band_mof123_node_warrant_brittleness_review_decision.py
```

The decision accepts all recommendations exactly as proposed: nine bounded
standalone claim-warrant recommendations for later integration, two
boundary-based claim-warrant withholdings, all three whole-node warrant
withholdings, and all three evidence-chain score proposals. Acceptance opens
only a separate integration gate; it does not itself apply a claim warrant,
node status, score, brittleness, graph, fault, monograph, publication, commit,
or push change.

## MOF-1 / MOF-2 / MOF-3 node-warrant and brittleness review

Validate the pending seventeen-item human review with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_critical_band_mof123_node_warrant_brittleness_review.py
```

The review recommends nine exact, source-bounded standalone claim warrants,
preserves two non-positive boundaries, and withholds all three whole-node
warrants. It also proposes unapplied evidence-chain score changes: MOF-1 from
90 Critical to 50 High, MOF-2 from 75 Critical to 25 Medium, and MOF-3 from 97
Critical to 25 Medium. These scores measure generic evidence-chain
completeness, not node truth or scientific validity. The package changes no
claim, node, graph, score, brittleness, fault, monograph, publication, commit,
or push state.

## MOF-1 / MOF-2 / MOF-3 typed-edge warrant integration

Validate the eleven exact relation-level warrants with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_critical_band_mof123_edge_warrant_integration.py
```

The sidecar creates nine narrowly positive relation warrants and two
zero-positive-support boundary warrants. Kocák, TarMAC, and representational
similarity analysis remain no-edge and warrant-ineligible. It grants no
blanket source, standalone claim, or node warrant and changes no node stage,
graph, score, brittleness, fault, monograph, publication, commit, or push
state. Its next gate is a separate node-warrant and brittleness review.

## MOF-1 / MOF-2 / MOF-3 typed-edge warrant review decision

Validate the accepted eleven-item human decision with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_critical_band_mof123_edge_warrant_review_decision.py
```

The decision records all eleven recommendations as accepted exactly as
proposed: nine narrowly positive relations and two zero-positive-support
boundaries. Kocák, TarMAC, and RSA remain no-edge and warrant-ineligible.
Review completion opens only a separate warrant-integration gate; this package
creates no warrant or node, graph, stage, score, brittleness, fault, monograph,
publication, commit, or push effect.

## MOF-1 / MOF-2 / MOF-3 typed-edge warrant review

Validate the pending eleven-item human review with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_critical_band_mof123_edge_warrant_review.py
```

The review recommends nine narrowly positive relation warrants and two
zero-positive-support boundary warrants. Kocák, TarMAC, and RSA remain
no-edge and warrant-ineligible. All eleven decisions remain pending, and the
package grants no warrant or node, graph, stage, score, brittleness, fault,
monograph, publication, commit, or push effect.

## MOF-1 / MOF-2 / MOF-3 typed source-edge integration

Validate the separate accepted-relation overlay with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_critical_band_mof123_typed_edge_integration.py
```

The overlay materializes eleven typed relationships: nine narrowly positive
and two non-positive boundaries. It preserves three accepted
`DEFERRED_NO_EDGE` sources in the reading list. Every edge remains
`NO_WARRANT_EDGE_TYPED_ONLY`; node stages, the canonical graph, scores,
brittleness, faults, the monograph, publication, commit, and push state remain
unchanged. Its next gate is a separate edge-warrant review package.

## MOF-1 / MOF-2 / MOF-3 typed source-edge review decision

Validate the completed fourteen-item human decision with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_critical_band_mof123_typed_edge_review_decision.py
```

The decision accepts eleven active proposals exactly as written and preserves
three `DEFERRED_NO_EDGE` outcomes. It opens only the separate integration-
overlay gate and creates no edge, warrant, score, fault, graph, or monograph
change.

## MOF-1 / MOF-2 / MOF-3 typed source-edge proposals

Validate the pending human-review package with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_critical_band_mof123_typed_edge_proposals.py
```

The package contains eleven narrow proposals from nine core sources and three
explicit supplemental no-edge routes. All fourteen review items remain
pending. It creates no typed edge or warrant and does not change node stages,
brittleness, faults, the monograph, commit state, or remote state.

## MOF-1 / MOF-2 / MOF-3 external appraisal

Validate the bounded primary-source search and full-text appraisal for the
Mutual Observability Field family with:

```bash
PYTHONPATH=experiments/src python3 experiments/scripts/validate_critical_band_mof123_external_appraisal.py
```

This package appraises twelve full-text sources and all 27 inherited external
candidates, records partial precedents and limitations, and preserves the
unresolved MOF-3 operationalization and E2-proxy link. It does not create typed
edges or warrants, recalculate brittleness, change faults, edit the monograph,
commit, or push.

## MOF-1 / MOF-2 / MOF-3 internal adjudication

Validate the passage-by-passage review of the Mutual Observability Field
family with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_critical_band_mof123_internal_adjudication.py
```

The package adjudicates all 34 staged passages, retains 24 typed anchors,
excludes ten non-probative candidates, and freezes separate claim boundaries
for MOF formation, observer-relative distance, and the proposed
steepness-to-difficulty relationship. It does not begin external literature
review or change warrants, scores, faults, the monograph, commit state, or
remote state.

## MOF-1 / MOF-2 / MOF-3 Critical-band intake

Validate the selection-only package for the three-node Mutual Observability
Field family with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_critical_band_mof123_intake.py
```

The package selects MOF-3 as the highest eligible Critical node and includes
MOF-1 and MOF-2 as its definitional and metric dependencies. It stages 24
machine-ranked passages, ten supplemental exact/formal candidates, and 27
external metadata edges without adjudication, search, appraisal, warrants,
score changes, fault changes, monograph edits, commit, or push.

## Epistemic Array evidence seed v0.5

Validate the frozen-v0.4-plus-COMPOBS-1 rebuild, its exact one-node graph
delta, 13 relation warrants, four bounded claim warrants, nine claim
withholdings, withheld composite node warrant, 31-sheet workbook, manifest,
lock, and local release archive with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_epistemic_array_seed_v05.py
```

The validator requires the v0.4 node, source, edge, search, coverage, and
brittleness rows to remain unchanged. It also requires the next Critical-band
slice to remain unselected and preserves no fault mapping, monograph edit,
scientific result, action authority, publication authority, commit, or push.

## Epistemic Array evidence seed v0.4

Validate the v0.3-plus-REF-5/REF-8 rebuild, its exact two-node score delta,
withheld claim and node warrants, Critical-band routing, 25-sheet workbook,
manifest, lock, and release archive with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_epistemic_array_seed_v04.py
```

The computational-holography note is represented only as a pending
internal-source intake route and has no v0.4 score or warrant effect.

Validate that intake with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_computational_holography_intake.py
```

Validate the follow-on internal recovery across the computational
irreducibility manuscript, Structural Similitude papers, and executable OFS
primitives with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_computational_equivalence_recovery.py
```

The recovery validator requires nine equivalence senses to remain separate and
keeps the Wolfram placeholder, external appraisal, graph integration, warrants,
scores, and fault closure open.

Validate the author-adjudicated one-node boundary and typed vocabulary with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_computational_observability_node_adjudication.py
```

This validator requires the node to remain outside v0.4, treats Structural
Similitude as an acceptance relation unless equivalence properties are proved,
and keeps all inherited citations unappraised and unselected.

Validate the follow-on bounded external search and full-text appraisal with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_computational_observability_external_appraisal.py
```

This validator requires all eight evidence roles to retain candidate coverage,
checks 20 inherited and five newly discovered sources, and keeps source
selection, edges, warrants, graph changes, scores, fault closure, monograph
editing, commit, and push outside this slice.

Validate the subsequent typed source-edge proposal package with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_computational_observability_typed_edge_proposals.py
```

The package routes all 25 appraised sources into thirteen narrow active
proposals and twelve explicit no-edge items. All 25 decisions remain pending;
the validator creates no edge or warrant and preserves the separate human
review gate.

Validate the subsequent accept-all-25 human decision with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_computational_observability_typed_edge_review_decision.py
```

The decision completes human review and opens only the separate typed-edge
integration-overlay gate. It does not create an edge or warrant, modify the
graph, change scores or faults, edit the monograph, commit, or push.

Validate the resulting typed-edge integration overlay with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_computational_observability_typed_edge_integration.py
```

The overlay materializes thirteen accepted relations, preserves twelve
no-edge routes, and leaves `CB-COMPOBS-009` without an external edge. It grants
no edge or node warrant and does not mutate the canonical graph, scores,
brittleness, faults, monograph, publication state, commit state, or remote.

Validate the pending relation-warrant review package with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_computational_observability_edge_warrant_review.py
```

The package recommends four bounded formal warrants, two bounded method
warrants, one bounded engineering warrant, and six zero-positive-support
boundary warrants. All thirteen decisions remain pending and no warrant is
granted by this review package.

Validate the accepted thirteen-item review decision with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_computational_observability_edge_warrant_review_decision.py
```

The decision opens only a separate warrant-integration gate. It does not grant
an edge or node warrant or alter the graph, scores, brittleness, faults,
monograph, publication state, commit state, or remote.

Validate the resulting exact-relation warrant integration with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_computational_observability_edge_warrant_integration.py
```

The integration grants thirteen relation-level warrants: seven bounded
positive warrants and six zero-positive-support boundary warrants. It does not
grant a blanket source or full-node warrant, promote any of the twelve no-edge
sources, or change the canonical graph, scores, brittleness, faults, monograph,
publication state, commit state, or remote.

Validate the pending COMPOBS-1 node-warrant and brittleness review with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_computational_observability_node_warrant_brittleness_review.py
```

The package recommends four exact source-bounded standalone claim warrants,
withholds nine standalone claim warrants and the composite node warrant, and
defers numerical brittleness scoring because COMPOBS-1 is not in the canonical
v0.4 graph. All fifteen decisions remain pending and no recommendation is
applied.

Validate the accepted fifteen-item human decision with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_computational_observability_node_warrant_brittleness_review_decision.py
```

The decision opens only the separate integration-artifact gate. It does not
apply a claim warrant, change the node, create a brittleness score, assign a
fault, modify the graph or monograph, commit, or push.

Validate the accepted four-claim integration overlay with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_computational_observability_node_warrant_brittleness_integration.py
```

The overlay grants only fragments 02, 09, 10, and 12 under their exact source
limits. Nine claim warrants and the COMPOBS-1 node warrant remain withheld;
brittleness remains unscored; and the canonical v0.4 graph, array seed, faults,
monograph, publication state, commit state, and remote remain unchanged.

Validate the pending COMPOBS-1 canonical graph-integration review with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_computational_observability_canonical_graph_integration_review.py
```

The package recommends admitting one constrained T1/K1 research node with no
node warrant, importing the reviewed sidecar lineage, and assigning an initial
0/Low evidence-chain-completeness baseline. All eight decisions remain pending;
v0.4, the canonical graph, brittleness scores, faults, monograph, commit state,
and remote remain unchanged.

Validate Zac's accepted eight-item graph-integration review decision with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_computational_observability_canonical_graph_integration_review_decision.py
```

The locked decision opens only a separate v0.5 integration-artifact gate. It
does not admit the node, grant a node warrant, apply the accepted 0/Low
completeness baseline, modify v0.4, change a fault, edit the monograph, commit,
or push.

Validate the accepted COMPOBS-1 v0.5 canonical integration overlay with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_computational_observability_canonical_graph_integration.py
```

The overlay materializes one import-ready canonical node row, the reviewed
lineage and evidence records, four bounded claim warrants, nine withholdings,
the node-warrant withholding, and the initial 0/Low completeness baseline. It
does not modify v0.4 or build the full v0.5 seed, graph, workbook, or release.

## REF-5 / REF-8 external literature appraisal

Validate the locked bounded-search and full-text-appraisal package with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_critical_band_ref58_external_appraisal.py
```

The validator checks parent lineage, all eight inherited dispositions, the
arXiv title/identifier mismatch, full-text hashes and locators, all eight search
roles, and the closed edge, warrant, brittleness, fault, monograph, commit, and
push gates.

Validate the subsequent unreviewed typed source-edge proposal package with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_critical_band_ref58_typed_edge_proposals.py
```

This validates nine narrow active proposals, three no-edge routes, and twelve
pending review items. It does not approve or integrate an edge.

Validate the completed eleven-accept, one-revision human decision with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_critical_band_ref58_typed_edge_review_decision.py
```

The decision accepts eight active proposals and three no-edge deferrals, while
requiring a narrower constraint-admissibility formulation for item 02. It
creates no edge or warrant and keeps integration closed until that revision is
materialized in a separate artifact.

Validate the materialized item-02 revision with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_critical_band_ref58_typed_edge_revision.py
```

The revision preserves the relation as a non-positive boundary, resolves all
twelve reviewed outcomes, and opens only a separate integration-artifact build
gate. It does not create typed edges or warrants.

Validate the separate typed source-edge integration overlay with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_critical_band_ref58_typed_edge_integration.py
```

The overlay materializes seven bounded positive relations and two non-positive
boundaries, while preserving three accepted no-edge routes. Every record stays
at `NO_WARRANT_EDGE_TYPED_ONLY`; node warrant, brittleness, fault, claim-graph,
base-array, monograph, scientific-result, action-authority, publication,
commit, and push gates remain unchanged. Its next gate is a separate human
edge-warrant review package.

Validate the pending nine-item human edge-warrant review package with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_critical_band_ref58_edge_warrant_review.py
```

The review proposes seven narrowly bounded positive relation warrants and two
non-positive boundary warrants, while leaving all nine decisions pending and
three no-edge sources ineligible. The review record cannot itself grant a
warrant or change node warrant, brittleness, fault, graph, base-array,
monograph, scientific-result, action-authority, publication, commit, or push
state.

Validate the subsequent accept-all-nine human decision with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_critical_band_ref58_edge_warrant_review_decision.py
```

The decision completes the human review and opens only a separate warrant-
integration artifact gate. It does not grant an edge or source warrant, change
node warrant or brittleness, alter faults, the graph, base array, or monograph,
create a scientific result, grant action authority, authorize publication, or
perform a commit or push.

## Structural Observability v4.4 source freeze

The reusable 64-trial runner is now in `src/ps_suite/runner.py`, with its
scenario grid in `src/ps_suite/scenarios.py` and CLI in
`scripts/run_structural_observability_suite.py`.

Create an isolated environment from `requirements-v4.4-lock.txt`, then run the
frozen suite with:

```bash
PYTHONHASHSEED=0 \
OMP_NUM_THREADS=1 \
OPENBLAS_NUM_THREADS=1 \
VECLIB_MAXIMUM_THREADS=1 \
python experiments/scripts/run_structural_observability_suite.py \
  --full \
  --max-configs 16 \
  --n-trials 4 \
  --base-seed 202 \
  --json-report <outside-git-output-dir>/structural_observability_suite.json \
  --md-report <outside-git-output-dir>/structural_observability_suite.md
```

Verify the result against the compact primary reference without committing the
13 MB raw report:

```bash
python experiments/scripts/verify_structural_observability_freeze.py \
  --report <outside-git-output-dir>/structural_observability_suite.json \
  --contract experiments/contracts/structural_observability_v4_4_reference.json
```

The historical v4.4 reference excludes the four chart-family fields that were
unstable in that version. It remains the parent result contract.

## Structural Observability v4.4.1 chart stabilization

The v4.4.1 runner replaces coordinate-direction comparison with local
log-distance strain, applies a declared precision tie rule, records PCA
rank/degeneracy diagnostics, and abstains from spectral before/after ranking
when both labels use the same incident affinity operator. Raw coordinates stay
diagnostic and non-claim-bearing.

Verify the stabilized 64-trial report with:

```bash
python experiments/scripts/verify_structural_observability_chart_stability.py \
  --report <outside-git-output-dir>/structural_observability_suite_chart_stable.json \
  --contract experiments/contracts/structural_observability_v4_4_1_chart_reference.json
```

The v4.4.1 reference excludes only raw chart coordinates. Chart comparison
scores, ranks, abstentions, degeneracy records, and every primary field remain
inside the digest. A pass verifies the bounded execution contract only; it does
not grant PS-3 causal, external-replication, or domain-general warrant.

## PS-3 v4.4.2 paired attribution

The prospectively locked full/sham/restricted experiment is executed with:

```bash
PYTHONHASHSEED=0 \
OMP_NUM_THREADS=1 \
OPENBLAS_NUM_THREADS=1 \
VECLIB_MAXIMUM_THREADS=1 \
python experiments/scripts/run_ps3_paired_attribution.py \
  --json-report <outside-git-output-dir>/ps3_paired_attribution.json \
  --md-report <outside-git-output-dir>/ps3_paired_attribution.md
```

Verify the immutable abstaining result with:

```bash
python experiments/scripts/verify_ps3_paired_attribution.py \
  --report <outside-git-output-dir>/ps3_paired_attribution.json \
  --contract experiments/contracts/ps3_paired_attribution_v4_4_2_reference.json
```

The locked execution passes access and resource-parity checks but abstains
because its PS-1 distinction proxy has zero eligible cases. The paired effect
also opposes the hypothesis. This is preserved as a negative measurement-design
result, not repaired or promoted after outcome inspection.

## PS-1 v4.4.3 constructed-collapse calibration

The additive calibration uses paired worlds whose task distinction is known by
construction. It does not compare Structural Observability against telemetry:
the richer frame is a reference observation, and the declared restriction
removes the only task-label signature.

Execute the locked 32-pair calibration with:

```bash
python experiments/scripts/run_ps1_constructed_collapse.py \
  --json-report <outside-git-output-dir>/ps1_constructed_collapse_calibration.json \
  --md-report <outside-git-output-dir>/ps1_constructed_collapse_calibration.md
```

Verify the immutable result with:

```bash
python experiments/scripts/verify_ps1_constructed_collapse.py \
  --report <outside-git-output-dir>/ps1_constructed_collapse_calibration.json \
  --reference experiments/contracts/ps1_constructed_collapse_v4_4_3_reference.json
```

A pass calibrates only the PS-1 measurement implementation. It does not grant
PS-2 distortion, PS-3 attribution, Structural Observability superiority,
natural-frame, external, real-incident, domain-general, or intervention
warrant. At calibration time, the future held-out seed 404 remained unread.

The separately locked, result-free seed-404 confirmation contract is in
`projects/structural-observability-theory/research-monograph/ps1-heldout-confirmation-v0.1/`.
Validate its hashes and access boundary without running the experiment:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_ps1_heldout_confirmation.py
```

That gate was later opened once. The preserved seed-404 execution is indexed by
`projects/structural-observability-theory/research-monograph/ps1-heldout-confirmation-execution-v0.1/`.
Verify it without rerunning the experiment:

```bash
python3 experiments/scripts/verify_ps1_heldout_confirmation.py \
  --raw-dir <outside-git-workspace>/ps1-v4.4.4-heldout-confirmation-seed404 \
  --reference experiments/contracts/ps1_heldout_confirmation_v4_4_4_reference.json
```

Seed 404 is consumed and no rerun is authorized. The passing result confirms
only same-generator synthetic PS-1 measurement behavior; PS-3 remains open.

The next result-free PS-3 design contract is in
`projects/structural-observability-theory/research-monograph/ps3-constructed-guidance-attribution-v0.1/`.
It freezes matched full/sham/restricted guidance-loss attribution around unread
seed 505. The contract was validated before access with:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_ps3_constructed_guidance_contract.py
```

The authorized one-time execution later failed after seed access because the
production adapter passed the PS-3 gate schema into a frozen PS-1 case function
that also required `minimum_full_observation_distance`. Seed 505 is consumed,
no rerun or scientific PS-3 result exists, and the failure is preserved in
`projects/structural-observability-theory/research-monograph/ps3-constructed-guidance-attribution-attempt-v0.1/`.
Verify the failure without rerunning:

```bash
python3 experiments/scripts/verify_ps3_seed505_failure.py \
  --raw-dir <outside-git-workspace>/ps3-v4.4.5-constructed-guidance-seed505 \
  --reference experiments/contracts/ps3_constructed_guidance_v4_4_5_failure_reference.json
```

The old abstention and opposite-direction paired effect remain immutable.

The additive v4.4.6 adapter repair is recorded in
`projects/structural-observability-theory/research-monograph/ps3-constructed-guidance-adapter-rehearsal-v0.1/`.
It supplies the three frozen PS-1 measurement gates through a separate adapter
and passed the real 32-row production path on previously used calibration seed
303. This is a non-held-out engineering rehearsal: no PS-3 effect was computed,
seed 505 was not rerun, seed 606 was not accessed, and
`PS3-FINDING-DESIGN-03` remains open.

Run the rehearsal only to reproduce that non-claim-bearing interface check,
using a new empty output directory outside Git:

```bash
python3 experiments/scripts/run_ps3_guidance_adapter_rehearsal.py \
  --output-dir <outside-git-workspace>/ps3-v4.4.6-adapter-rehearsal-seed303
```

The next result-free held-out contract is in
`projects/structural-observability-theory/research-monograph/ps3-constructed-guidance-heldout-v0.1/`.
It carries the scientific design forward unchanged and selects seed 606, which
the pre-seed-505 contract had already identified as the future unread seed.
The contract is locked, unaccessed, and execution-blocked. Validate it without
creating rows or importing an execution path:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_ps3_constructed_guidance_heldout_contract.py
```

A valid contract is readiness evidence only. It does not authorize seed-606
access or establish a PS-3 result.

The separately frozen execution-readiness package is in
`projects/structural-observability-theory/research-monograph/ps3-constructed-guidance-heldout-execution-readiness-v0.1/`.
It binds the guarded one-time CLI, seed-606-specific analysis, exact source
hashes, and fake-loader safety tests. The real measurement loader was not
called, seed 606 remains unread, and execution remains unauthorized. Validate
readiness without running the experiment:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_ps3_constructed_guidance_heldout_readiness.py
```

The execution CLI exists but must not be invoked without a new explicit user
instruction opening the one-time seed-606 access gate.

That gate was subsequently opened once. The immutable execution result is
indexed by
`projects/structural-observability-theory/research-monograph/ps3-constructed-guidance-heldout-execution-v0.1/`.
Seed 606 is consumed and no rerun is authorized. All locked design and outcome
gates passed: restricted-minus-sham pair-mean guidance loss and guidance
divergence were both `1.0` with paired 95% intervals `[1.0, 1.0]`, while
sham-minus-full loss was `0.0`. Verify the result without rerunning:

```bash
python3 experiments/scripts/verify_ps3_guidance_seed606_result.py \
  --raw-dir <outside-git-workspace>/ps3-v4.4.7-constructed-guidance-seed606 \
  --reference experiments/contracts/ps3_constructed_guidance_seed606_v4_4_7_reference.json
```

The result supports only an internal same-generator constructed PS-3
candidate. Complete telemetry remains the calibration reference; natural-frame,
superiority, external, operational, and intervention warrants remain withheld.

Notes:
- `data/` and `artifacts/` are ignored by default in `.gitignore`.

Validation:
- Run focused reducibility contract tests with
  `PYTHONPATH=experiments/src python3 -m unittest discover -s experiments/tests -p 'test_*reducibility*.py' -v`.
- Validate the payload-free Neural Geometry reducibility bridge with
  `PYTHONPATH=experiments/src python3 -m ps_suite.neural_geometry_reducibility_protocol_v0_1 --protocol projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-bridge.v0.1.json`.
  This command validates a result-free contract and grants no model,
  activation, training, calibration, primary, or replication authority.
- Validate the execution-blocked Pythia-410M consumer design with
  `PYTHONPATH=experiments/src python3 -m ps_suite.neural_geometry_reducibility_consumer_binding_v0_1 --binding projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-consumer-binding.v0.1.json --bridge projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-bridge.v0.1.json`.
  This reconstructs only the metadata roster. Prompt materialization, model
  loading, activations, fitting, timing, and scientific evaluation stay false.
- Validate the metadata-only support identities and synthetic topology-adapter
  behavior with
  `PYTHONPATH=experiments/src python3 -m ps_suite.neural_geometry_reducibility_roster_support_conformance_v0_1 --contract projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-roster-support-conformance.v0.1.json --binding projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-consumer-binding.v0.1.json --bridge projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-bridge.v0.1.json`.
  An optional outside-Git empty output directory receives only a support
  manifest and synthetic conformance summary. Neural topology and every model
  or measurement authority remain unbound.
- Validate the semantic roster and future attestation requirements with
  `PYTHONPATH=experiments/src python3 -m ps_suite.neural_geometry_reducibility_preaccess_requirements_v0_1 --requirements projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-preaccess-requirements.v0.1.json --parent-conformance projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-roster-support-conformance.v0.1.json --binding projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-consumer-binding.v0.1.json --bridge projects/structural-observability-theory/computational-reducibility/protocols/neural-geometry-reducibility-bridge.v0.1.json`.
  This command emits validation metadata only. It cannot render prompts,
  tokenize, inspect cached model bytes, scan prior prompt inventories, or bind
  an attestation.
- Validate and execute the ECA benchmark with
  `PYTHONPATH=experiments/src python3 -m ps_suite.eca_reducibility_protocol --protocol projects/structural-observability-theory/computational-reducibility/protocols/eca-reducibility-benchmark.v0.1.json`
  followed by
  `PYTHONPATH=experiments/src python3 -m ps_suite.eca_reducibility_benchmark --protocol projects/structural-observability-theory/computational-reducibility/protocols/eca-reducibility-benchmark.v0.1.json --output-dir <empty-directory-outside-git> --repo-root .`.
- Validate and execute the additive Rule 204 calibration with
  `PYTHONPATH=experiments/src python3 -m ps_suite.eca_reducibility_protocol_v0_2 --protocol projects/structural-observability-theory/computational-reducibility/protocols/eca-reducibility-benchmark.v0.2.json`
  followed by
  `PYTHONPATH=experiments/src python3 -m ps_suite.eca_reducibility_benchmark_v0_2 --protocol projects/structural-observability-theory/computational-reducibility/protocols/eca-reducibility-benchmark.v0.2.json --output-dir <empty-directory-outside-git> --repo-root .`.
- Validate the contract-only Rule 90 preregistration with
  `PYTHONPATH=experiments/src python3 -m ps_suite.eca_reducibility_protocol_v0_3 --protocol projects/structural-observability-theory/computational-reducibility/protocols/eca-reducibility-benchmark.v0.3.json`.
  This command does not generate fixtures, read calibration data, run timing,
  or authorize primary and replication execution.
- Generate the Rule 90 training-only generator and frozen analysis lineage with
  `PYTHONPATH=experiments/src python3 -m ps_suite.eca_reducibility_lineage_v0_3 --protocol projects/structural-observability-theory/computational-reducibility/protocols/eca-reducibility-benchmark.v0.3.json --output-dir <empty-directory-outside-git> --repo-root .`.
  This command reads only `METRIC_TRAINING` seeds, writes only digests and
  contracts, and keeps calibration, timing, primary, and replication access
  false.
- Generate the Rule 90 calibration lock from that validated outside-Git
  lineage with
  `PYTHONPATH=experiments/src python3 -m ps_suite.eca_reducibility_calibration_v0_3 --protocol projects/structural-observability-theory/computational-reducibility/protocols/eca-reducibility-benchmark.v0.3.json --lineage-dir <validated-lineage-directory-outside-git> --output-dir <empty-directory-outside-git> --repo-root .`.
  This command reads only `CALIBRATION` fixtures for measurement, records the
  frozen paired timing samples without tuning, and does not read or authorize
  primary and replication execution.
- Execute the separately authorized Rule 90 primary and replication roles once
  with
  `PYTHONPATH=experiments/src python3 -m ps_suite.eca_reducibility_held_out_v0_3 --protocol projects/structural-observability-theory/computational-reducibility/protocols/eca-reducibility-benchmark.v0.3.json --calibration-dir <preserved-calibration-directory-outside-git> --output-dir <new-empty-held-out-directory-outside-git> --repo-root . --authorize-held-out-once I_AUTHORIZE_PRIMARY_AND_REPLICATION_ONCE`.
  Run it only from the immutable reviewed implementation. The command reports
  primary and replication independently, preserves either outcome, writes no
  raw states, and does not authorize a Neural Geometry or global complexity
  claim.

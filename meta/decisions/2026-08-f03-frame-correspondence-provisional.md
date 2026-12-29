# Decision Record: F03 Frame Correspondence Provisional Repair

**Date:** August 21, 2026

**Status:** Proposed / In Review

**Classification:** Provisional formal repair; not a canonical primitive

## Decision

Admit the `frame-correspondence` module as the bounded review artifact for F03.
It retains the graph's CMP-1 tuple and supplies executable semantics for two
correspondence families:

- invertible affine coordinate changes; and
- source-to-target stochastic coarse-graining kernels.

The module must fail closed as `Incomparable` when translation warrant or
semantic alignment is absent and as `InsufficientAperture` when the declared
comparison support is unavailable. A failed gate cannot emit a distance.

This decision does not accept the module as canonical. Independent
mathematical review is still required.

## Rationale

F03 is the earliest unresolved urgent dependency in the formal core. It
conditions cross-frame reference evaluation, Perceptual Shadow measurement,
intelligibility, gluing, scale transfer, and recursive Command projection.
The graph had a typed tuple but no mature executable map family or heterogeneous
acceptance fixtures.

Two deliberately different families are enough to test the contract boundary:
an invertible map where comparison can be bidirectional and a lossy kernel
where inverse use is prohibited. The missing-warrant negative control ensures
numerical coincidence is not treated as semantic identity.

## Evidence and acceptance state

The provisional gate requires:

1. JSON Schema conformance for all fixtures;
2. exact positive results for one affine and one kernel fixture;
3. an `Incomparable` result with no divergence for the negative control;
4. rejection of singular affine maps and invalid stochastic kernels; and
5. independent mathematical review of the contract and implementation.

Local tests may satisfy items 1–4. Item 5 remains an external review gate.
Accordingly, F03 may be recorded as `In Review / Provisional closure`, not
`Done`, `Accepted`, or `Formalized`.

## Non-claims

- The contract is not a complete taxonomy of heterogeneous correspondences.
- The fixtures are synthetic validation artifacts, not scientific evidence.
- A stochastic kernel does not warrant inversion or recover erased detail.
- Contract composition is specified as a gate but is not yet implemented;
  recursive composition remains open under F32.
- This repair does not promote any claim-graph node or external reference to a
  stronger evidence stage.

## Consequences

- F04 and other F03-dependent work can bind to an executable, versioned review
  surface instead of an untyped comparison placeholder.
- Unsupported map families must remain `Incomparable`; callers may not silently
  fall back to a generic distance.
- The fault ledger records the validation artifact and review date while
  preserving the independent-review requirement.
- Critical-band Epistemic Array intake can be queued separately after this
  formal fault gate without treating fault status as evidence-chain warrant.

## Governance boundary

`CODEX.md` references a root `INVENTORY.md`, but that index is absent from this
checkout. This proposed decision updates the live project README without
inventing or silently replacing the missing canonical index. Repairing that
pre-existing governance debt remains separate work.

## Rollback

If mathematical review rejects the family semantics or gates, revert the
project-index and fault-ledger status changes while preserving this decision,
fixtures, and test history as a rejected formalization attempt.

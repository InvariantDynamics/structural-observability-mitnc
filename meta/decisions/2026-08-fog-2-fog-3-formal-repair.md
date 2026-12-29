# Decision: Canonicalize the FOG-2 and FOG-3 formal repair

**Date:** 2026-08-21

**Decision:** accepted as a canonical measurement and type correction; no
scientific-warrant promotion

## Context

The Critical-band appraisal found that FOG-2 conflated signal quantity with
task information and that FOG-3 called a path derivative a gradient without
declaring the structures required by either smooth or discrete observer space.

## Decision

1. Replace the general FOG-2 formula with a resource-, estimator-, access-,
   task-, and loss-conditioned event based on independently measured
   observation volume and recoverability.
2. Permit a positive task-information delta only when measured independently;
   never infer it from measurement complexity.
3. Define FOG-3 in smooth settings as `dI_F(dot(gamma))` and in discrete
   settings as an edge difference.
4. Reserve `grad I_F` for a declared metric and bind cross-path comparisons to
   a fixed parameterization or normalization.
5. Retain FOG-2 at raw brittleness 95 with `NO_GENERAL_WARRANT` and FOG-3 at E0
   with `NO_SCIENTIFIC_WARRANT`.

## Evidence and validation boundary

The executable examples establish that the revised types are coherent and
that the declared finite-sample mechanism can occur in one synthetic model.
They do not establish the generality, empirical existence, causal mechanism,
physicality, or novelty of either construct.

The two reference papers received on 2026-08-21 are routed separately. The
cluster-corrected tensor-network paper is adjacent to later local-to-global
correction and fixed-point work; the OT-security paper is adjacent to domain
instrumentation and SOC-Mesh comparison. Neither changes this decision's FOG
warrants.

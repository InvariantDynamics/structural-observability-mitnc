# F03 Frame Correspondence Contract v0.1

**Status:** provisional formal repair; independent mathematical review required

**Fault:** F03 — Define admissible frame comparison and alignment

**Claim boundary:** executable contract semantics and synthetic fixtures only;
no empirical or external-literature warrant is granted

## Purpose

No comparison is legal merely because two objects look state-like. This module
turns the graph's partial CMP-1 tuple into a fail-closed operational contract:

$$
\mathsf C_{A\rightarrow B}
=(P,\Omega_{AB},T_{A\rightarrow B},D_P,\tau,W_T).
$$

Here $P$ is the declared purpose; $\Omega_{AB}$ is the comparison domain;
$T_{A\rightarrow B}$ is the typed correspondence; $D_P$ is the declared
divergence; $\tau$ is tolerance; and $W_T$ is the translation warrant. The
executable record additionally binds frame identities, directionality,
semantic alignment, aperture, uncertainty propagation, validity scope, and
non-claims.

## Admissibility conditions

A comparison may produce a divergence only if all of the following hold:

1. **Purpose:** the question answered by the comparison is explicit.
2. **Domain:** source and target supports and time windows are declared.
3. **Typed correspondence:** the transform belongs to an implemented family
   and satisfies that family's invariants.
4. **Directionality:** inverse use is prohibited unless the family warrants an
   inverse.
5. **Semantic alignment:** units are compatible or explicitly converted and
   temporal semantics are aligned or bounded by a declared lag.
6. **Aperture:** both frames retain the support needed for the declared
   comparison.
7. **Translation warrant:** the mapping basis is present and warranted.
8. **Evaluation rule:** divergence, units, tolerance, uncertainty propagation,
   scope, and non-claims are declared.

The ordered failure states are:

$$
\mathrm{Incomparable}
\prec
\mathrm{InsufficientAperture}
\prec
\mathrm{Comparable}
\rightarrow
\{\mathrm{WithinTolerance},\mathrm{OutsideTolerance}\}.
$$

`Incomparable` records missing warrant or incompatible semantic alignment.
`InsufficientAperture` records a declared support failure. Neither state emits
a manufactured distance.

## Implemented correspondence families

| Family | Map | Direction | Divergence | Required invariant |
|---|---|---|---|---|
| Affine bijection | $y=Ax+b$ | Bidirectional | Euclidean $L_2$ | $A$ is square and nonsingular |
| Stochastic kernel | $q_j=\sum_i p_iK_{ij}$ | Source to target | Total variation | Every row of $K$ is nonnegative and sums to one |

The affine family covers a change of coordinates with a warranted inverse. The
kernel family covers a lossy coarse-graining and never implies a target-to-
source inverse.

## Composition rule

Two contracts may compose only when the first codomain matches the second
domain and their purpose, directionality, units, time semantics, aperture,
warrant, and uncertainty rules compose. Composition cannot improve warrant or
recover information discarded by a non-invertible kernel. Until a separate
composition validator is accepted, recursive Command paths remain subject to
F32 and must be reviewed edge by edge.

## Validation fixtures

- `affine-coordinate-frame-pair.v0.1.json` validates an exact rotation and
  origin shift between two planar coordinate frames.
- `coarse-graining-kernel-frame-pair.v0.1.json` validates an exact pushforward
  from three categories to a declared two-category partition.
- `missing-warrant-negative-control.v0.1.json` preserves a numerical match as
  `Incomparable` because no translation warrant exists.

These fixtures satisfy F03's bounded done condition of two heterogeneous frame
pairs with a mathematically legal comparison. They do not establish that CMP-1
is complete for relations, spans, invariant correspondences, nonlinear maps,
continuous kernels, uncertain maps, or recursive composition.

## Promotion gate

F03 may move from `In Progress / Open formal problem` to
`In Review / Provisional closure` when:

1. both positive fixtures validate against JSON Schema and reach
   `within_tolerance`;
2. the missing-warrant control reaches `incomparable` with no divergence;
3. invalid affine and stochastic transforms are rejected; and
4. this decision and contract receive independent mathematical review.

Local executable validation satisfies items 1–3 only. Item 4 remains open, so
this module is not canonical.

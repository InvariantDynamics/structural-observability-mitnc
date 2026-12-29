# Correspondence-Gated Projection and Perceptual Shadow

**Version:** v0.1  
**Date:** 2026-08-21  
**Status:** Canonical graph-level type correction; provisional executable
interpretation while CMP-1/F03 remains open  
**Scientific stage:** E0

## PRJ-1 repair

Let a warranted CMP-1 contract translate a declared reference-frame
observation into a candidate frame:

\[
\mathsf C_{R\rightarrow F}
=(P,\Omega_{RF},T_{R\rightarrow F},D_P,\tau,W_T).
\]

Only after admissibility may representation discrepancy be measured:

\[
\boxed{
E_{\mathrm{repr}}(R,F)
=D_P\!\left(T_{R\rightarrow F}(Y_R),Y_F\right)
}.
\]

If translation warrant, semantic alignment, temporal alignment, or aperture
fails, the result is `INCOMPARABLE` or `INSUFFICIENT_APERTURE`, not a number.
The reference object must retain its Oracle, Realized Empirical,
Counterfactual, or Desired/Admissible type and warrant.

The legacy implication

\[
\lVert\Delta A_F\rVert\uparrow
\Rightarrow
E_{\mathrm{proj}}\uparrow
\]

is rejected. A nonzero perturbation may lie in a local null direction, and
nonlinearities or symmetries may make the response nonmonotone. Under a
declared local Lipschitz condition, a bounded upper sensitivity statement is
permitted:

\[
E_{\mathrm{repr}}
\le L\lVert\Delta a\rVert+\epsilon_{\mathrm{corr}}+
\epsilon_{\mathrm{est}}.
\]

Observed discrepancy does not identify frame misalignment as the cause.
Causal attribution requires a matched perturbation or intervention design,
negative controls, uncertainty, and rival tests for estimator noise, model
mismatch, correspondence error, and reference error.

## PSH-1 lineage and PS hierarchy

The legacy PSH-1 definition is superseded with lineage retained:

1. **PS-1 Distinguishability collapse:** a task-relevant distinction becomes
   observationally indistinguishable under the declared frame.
2. **PS-2 Representation distortion:** after admissible correspondence, an
   inferred relation differs beyond a declared tolerance.
3. **PS-3 Perceptual Shadow candidate:** PS-1 is present, downstream
   representation or guidance divergence is present, and a matched control
   supports bounded attribution of that divergence to the collapsed
   distinction.

Collapse without downstream divergence is blindness only. Downstream
divergence without a matched attribution control is underdetermined. Dropping
task-irrelevant information is neither collapse nor shadow for the declared
task. Safe or bounded state abstraction is therefore an explicit rival, not
an exception to be discarded.

## Measurement separation

Representation and decision effects remain distinct:

\[
E_{\mathrm{repr}}
=D_P\!\left(T^R_{R\rightarrow F}(g_R(x)),g_F(y)\right),
\]

\[
E_{\mathrm{decision}}
=D_A\!\left(T^A_{R\rightarrow F}(a_R),a_F\right).
\]

Each comparison requires its own admissible correspondence, tolerance,
uncertainty method, and validity scope. Neither value alone proves a
Perceptual Shadow mechanism.

## Deterministic controls

The executable suite verifies:

- missing translation warrant produces no distance;
- a discrepancy does not assign a cause;
- a nonzero frame perturbation can lie in a null direction;
- task-irrelevant information loss is not a shadow;
- collapse without downstream divergence is blindness only;
- divergence without an attribution control remains underdetermined;
- a matched control yields only a Perceptual Shadow candidate; and
- cross-frame incomparability is preserved.

These checks validate the local type behavior only. They do not re-execute the
internal v4.4 synthetic experiment, validate the construct externally, or
change the raw Critical-band brittleness scores.

# Fog Formalism

**Status:** canonical measurement/type repair; scientific claims remain E0

This module repairs FOG-2 and FOG-3 without changing their raw evidence-chain
brittleness or granting scientific warrant.

## Contents

- [`formal-spec.md`](formal-spec.md) separates observation volume, task
  information, and bounded recoverability, then defines smooth and discrete
  path-conditioned fidelity change.
- [`fixtures/`](fixtures/) contains the finite-sample, smooth-path, and
  discrete-path validation records.
- [`experiments/src/ps_suite/fog_formalism.py`](../../../experiments/src/ps_suite/fog_formalism.py)
  implements the bounded semantics.
- [`experiments/tests/test_fog_formalism.py`](../../../experiments/tests/test_fog_formalism.py)
  verifies the resource-conditioned null, metric gate, parameterization
  behavior, and discrete differences.

The module is canonical only as a correction to the graph's definitions and
notation. The larger empirical program remains gated by the appraisals in
[`critical-band-review-fog-2-fog-3-v0.1/`](../research-monograph/critical-band-review-fog-2-fog-3-v0.1/).

# OBS-2 and QFG-2 Formal Repair

**Status:** canonical type correction and experimental taxonomy; scientific
claims remain E0

This module repairs the mathematical relation in OBS-2 and the premature
regime language in QFG-2. It does not change either node's raw evidence-chain
brittleness score or grant empirical regime warrant.

## Contents

- [`formal-spec.md`](formal-spec.md) gives the corrected definitions,
  construction choices, controls, and promotion gates.
- [`experiments/src/ps_suite/observational_relations.py`](../../../experiments/src/ps_suite/observational_relations.py)
  implements exact classes, approximate neighborhoods, and explicit chain
  closure with a chaining diagnostic.
- [`experiments/src/ps_suite/fog_regimes.py`](../../../experiments/src/ps_suite/fog_regimes.py)
  implements uncertainty-aware candidate conditions and matched representation
  comparisons.
- [`experiments/tests/test_observational_relations.py`](../../../experiments/tests/test_observational_relations.py)
  and [`experiments/tests/test_fog_regimes.py`](../../../experiments/tests/test_fog_regimes.py)
  verify the bounded semantics.

The associated evidence appraisal is in
[`critical-band-review-obs-2-qfg-2-v0.1/`](../research-monograph/critical-band-review-obs-2-qfg-2-v0.1/).

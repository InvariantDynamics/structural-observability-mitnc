# Frame Correspondence

**Status:** provisional F03 repair; not canonical

This module makes the graph's CMP-1 correspondence contract executable for two
bounded map families while preserving explicit `Incomparable` and
`InsufficientAperture` outcomes.

## Contents

- [`formal-spec.md`](formal-spec.md) defines the contract, admissibility gates,
  implemented map families, composition boundary, and promotion gate.
- [`schemas/`](schemas/) contains JSON Schema records for contracts and
  fixtures.
- [`fixtures/`](fixtures/) contains two positive synthetic frame pairs and one
  fail-closed negative control.
- [`experiments/src/ps_suite/correspondence.py`](../../../experiments/src/ps_suite/correspondence.py)
  implements the provisional comparison semantics.
- [`experiments/tests/test_frame_correspondence.py`](../../../experiments/tests/test_frame_correspondence.py)
  verifies schema conformance and failure preservation.

## Validation

From the repository root:

```bash
PYTHONPATH=experiments/src python3 -m unittest \
  experiments.tests.test_frame_correspondence -v
```

Passing tests establish local contract behavior only. Independent mathematical
review remains required before canonical promotion.

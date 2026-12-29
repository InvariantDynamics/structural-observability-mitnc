# REF-5 / REF-8 Critical-Band Intake Builder

Run from the repository root:

```bash
python3 tools/critical-band-intake-ref-5-ref-8-v0.1/build_intake.py
python3 experiments/scripts/validate_critical_band_ref58_intake.py
```

The builder verifies every frozen v0.3 and fault-ledger parent hash before it
writes the package. It selects only REF-5 and REF-8, pulls through their frozen
node, passage, source, and external-metadata records, stages exact claim-graph
anchors missed by the machine ranking, and emits a manifest and lock.

Building the package does not adjudicate an internal passage, execute a
literature search, appraise a source, create an evidence edge or warrant,
change brittleness, close a fault, edit monograph prose, or grant action or
publication authority.

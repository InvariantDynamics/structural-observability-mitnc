# Epistemic Array evidence seed v0.5 builder

This deterministic builder derives v0.5 from the frozen v0.4 seed and the
accepted COMPOBS-1 canonical integration overlay.

```bash
python3 tools/epistemic-array-evidence-seed-v0.5/build_seed_package.py prepare
# Build the workbook with the bundled spreadsheet runtime.
python3 tools/epistemic-array-evidence-seed-v0.5/build_seed_package.py finalize
```

The builder creates a new derivative graph and package. It does not mutate
v0.4, grant the COMPOBS-1 node warrant, change or close a fault, edit the
monograph, commit, or push.

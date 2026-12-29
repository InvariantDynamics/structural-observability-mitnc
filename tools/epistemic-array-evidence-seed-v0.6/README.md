# Epistemic Array evidence seed v0.6 builder

This deterministic builder derives v0.6 from the frozen v0.5 seed and the
accepted MOF-1 / MOF-2 / MOF-3 claim, node-status, and brittleness overlay.

```bash
python3 tools/epistemic-array-evidence-seed-v0.6/build_seed_package.py prepare
# Build the workbook with the bundled spreadsheet runtime.
python3 tools/epistemic-array-evidence-seed-v0.6/build_seed_package.py finalize
```

The builder creates a derivative package. It does not mutate v0.5, modify the
claim graph, grant a whole-node warrant, change or close a fault, edit the
monograph, commit, or push.

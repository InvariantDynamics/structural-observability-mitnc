# Epistemic Array evidence seed v0.7 builder

Build the derivative review candidate in four steps:

```bash
python3 tools/epistemic-array-evidence-seed-v0.7/build_seed_package.py prepare
node tools/epistemic-array-evidence-seed-v0.7/build_workbook.mjs
cp outputs/01a0218e-3f3a-7431-9e68-9b3894c0240f/epistemic-array-evidence-seed-v0.7.xlsx projects/structural-observability-theory/research-monograph/epistemic-array-evidence-seed-v0.7/artifacts/
python3 tools/epistemic-array-evidence-seed-v0.7/build_seed_package.py finalize
```

The builder fails closed if the frozen v0.6 bindings, accepted intake/review bindings, or any of the thirteen durable source-PDF hashes differ.

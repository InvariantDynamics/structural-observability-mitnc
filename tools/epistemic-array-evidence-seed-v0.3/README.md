# Epistemic Array Evidence Seed v0.3 tooling

This tooling rebuilds v0.3 from the frozen v0.2 artifact package and the accepted PS-3 / REF-3 overlay.

Run in order:

1. `python tools/epistemic-array-evidence-seed-v0.3/build_seed_package.py prepare`
2. build `build_workbook.mjs` with the bundled `@oai/artifact-tool` runtime
3. `python tools/epistemic-array-evidence-seed-v0.3/build_seed_package.py finalize`
4. `python experiments/scripts/validate_epistemic_array_seed_v03.py`

The build is fail-closed against the locked parent hashes. It does not modify v0.2, grant a full-claim or node warrant, close the natural-frame fault, or create publication authority.

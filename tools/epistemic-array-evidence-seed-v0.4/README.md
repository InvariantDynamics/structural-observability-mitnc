# Epistemic Array Evidence Seed v0.4 Builder

This builder derives v0.4 from the hash-locked v0.3 seed and the approved
REF-5 / REF-8 overlay. It fails closed on parent or source drift.

From the repository root:

```bash
python3 tools/epistemic-array-evidence-seed-v0.4/build_seed_package.py prepare
node tools/epistemic-array-evidence-seed-v0.4/build_workbook.mjs
python3 tools/epistemic-array-evidence-seed-v0.4/build_seed_package.py finalize
PYTHONPATH=experiments/src python3 experiments/scripts/validate_epistemic_array_seed_v04.py
```

The generated package changes only REF-5 and REF-8 relative to v0.3. The
critical-band rerank is a work-routing instrument, not a scientific ranking.
The computational-holography note remains a pending internal-source intake
with no v0.4 score or warrant effect.

# REF-5 / REF-8 Internal Adjudication Builder

Run from the repository root:

```bash
python3 tools/critical-band-internal-adjudication-ref-5-ref-8-v0.1/build_adjudication.py
python3 experiments/scripts/validate_critical_band_ref58_internal_adjudication.py
```

The builder verifies the locked intake lineage, adjudicates all 20 staged
passages, freezes the two claim boundaries, records source read-back, and pulls
through only citations actually attached to retained passages.

It does not search external literature, appraise external full text, create
typed evidence edges or warrants, recalculate brittleness, close faults, edit
monograph prose, commit, or push.

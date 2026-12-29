# MOF-1 / MOF-2 / MOF-3 Node-Warrant and Brittleness Review Builder

`build_review.py` deterministically prepares the pending human review that
follows the eleven accepted MOF-family relation warrants.

It recommends nine exact, source-bounded standalone claim warrants, preserves
two non-positive boundaries, withholds all three whole-node warrants, and
proposes three evidence-chain brittleness recalculations. It does not apply any
claim, node, graph, score, brittleness, fault, monograph, publication, commit,
or push change.

Run from the repository root:

```bash
python3 tools/critical-band-node-warrant-brittleness-review-mof-1-mof-2-mof-3-v0.1/build_review.py
```

Then validate the locked package:

```bash
PYTHONPATH=experiments/src python3 \
  experiments/scripts/validate_critical_band_mof123_node_warrant_brittleness_review.py
```

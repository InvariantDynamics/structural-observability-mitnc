# MOF-1 / MOF-2 / MOF-3 Claim, Node-Status, and Brittleness Overlay Builder

`build_integration.py` materializes the seventeen accepted review decisions as
a sidecar overlay. It grants nine bounded claim warrants, preserves two
non-positive boundaries, withholds all three whole-node warrants, and records
three evidence-chain score recalculations.

The builder does not rewrite the frozen v0.5 claim graph or base registers and
does not change faults, the monograph, publication state, Git history, or a
remote.

Run from the repository root:

```bash
python3 tools/critical-band-node-warrant-brittleness-integration-mof-1-mof-2-mof-3-v0.1/build_integration.py
```

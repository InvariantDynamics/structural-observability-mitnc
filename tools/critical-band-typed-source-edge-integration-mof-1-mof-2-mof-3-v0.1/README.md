# MOF-1 / MOF-2 / MOF-3 Typed Source-Edge Integration Builder

Run `build_integration.py` from any directory to deterministically rebuild the
locked eleven-edge sidecar overlay from the frozen proposal, appraisal, and
accepted human-decision packages.

The builder fails if a parent hash or accepted relation changes. It creates no
edge warrant, canonical graph mutation, node or fault change, monograph edit,
commit, or push.

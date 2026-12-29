# MOF-family typed source-edge proposal builder

Run `build_proposals.py` from the repository root to deterministically rebuild
the bounded MOF-1 / MOF-2 / MOF-3 typed source-edge proposal package.

The builder binds every proposal to the locked external appraisal, an exact
source excerpt, and one or more selected internal anchors. It creates review
items only. It does not create typed edges, warrants, score or fault changes,
monograph edits, commits, or remote changes.

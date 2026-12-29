# Claims-to-Evidence Map

## Purpose

Build a traceable map from every substantive claim in a target paper to its supporting evidence — where evidence is one of: a cited source, a proof or proof sketch, an experiment or dataset, a worked example, or an explicit acknowledgment of assumption. This map is the author's defensive posture in one artifact: a reviewer or collaborator should be able to ask "where does this come from?" of any claim and receive a direct answer.

Where the **Citation Coverage Audit** focuses on whether citations exist, this prompt focuses on whether the *whole argumentative chain* is load-bearing end-to-end, including non-citation forms of support (proofs, experiments, defined primitives).

## Prerequisites

Read, in order:

1. The target paper: `{{PAPER_PATH}}`.
2. The citation coverage audit report for this paper, if one exists.
3. The theorem/lemma scaffold for this paper, if one exists.
4. The annotated bibliography companion, if one exists.
5. Any committed experimental material referenced by the paper (notebooks under `experiments/` or `projects/experiments/`, data files).
6. The canonical primitive definitions so that "supported by a defined primitive" is checkable.

## Task

1. **Enumerate every substantive claim.** A substantive claim is any assertion that (a) could be disputed, (b) is not a trivial restatement of a definition, and (c) carries argumentative weight for a later conclusion. Quote each claim (≤ 50 words) with path:line.
2. **Classify the claim's evidence type** — not the *existence* of evidence, but its *kind*:
   - `cited-evidence` — supported by one or more bibliography entries.
   - `proof` — supported by an explicit proof in the paper.
   - `proof-sketch` — supported by an informal proof outline in the paper.
   - `experiment` — supported by a committed experiment (path to the notebook or data).
   - `worked-example` — supported by an in-paper worked example.
   - `from-definition` — true by a primitive's definition, not an independent claim.
   - `from-axiom` — follows from one of the listed axioms in `docs/papers/structural_observability_theory.md` (name the axiom).
   - `assumption-acknowledged` — the paper explicitly assumes it, flagging the assumption.
   - `assumption-unacknowledged` — the paper relies on it without flagging; a finding.
   - `unsupported` — the paper asserts but does not support; a finding.
3. **Record the support chain.** For claims that depend on other claims within the paper (typical of theorems depending on lemmas), record the chain: Claim 12 ← Lemma 4 ← Definition 3 ← Axiom A2. Surface any chain that terminates in `assumption-unacknowledged` or `unsupported`.
4. **Cross-check against external sources.** For every `cited-evidence` claim, verify (from committed PDFs or the annotated bibliography) that the cited work actually supports the claim. Record: `verified`, `ambiguous — cited work is thematically related but does not directly support`, or `mismatch — cited work does not support`. A `mismatch` is always a finding.
5. **Produce the map.** Present as a table keyed by claim, with columns: #, path:line, claim (quoted), evidence type, evidence locator (citekey / lemma number / notebook path / axiom number), verification status, upstream support chain.
6. **Produce a findings digest.** A short section naming: (a) all unsupported claims, (b) all unacknowledged assumptions, (c) all mismatches between claim and cited evidence, (d) all support chains that terminate in a finding. Order by argumentative criticality — a broken chain under a theorem is more urgent than a broken chain under an illustrative aside.

## Governance constraints

- Do **not** invent evidence to close a gap. If a claim is `unsupported`, the finding is the deliverable; closing the gap is a downstream task.
- Do **not** treat a primitive's definition as "evidence" for a claim that goes beyond the definition. `from-definition` applies only when the claim is a direct consequence of how the term is defined.
- Do **not** merge support into a cited work unless the cited work is directly verifiable from a committed PDF or annotated bibliography note. If verification is not possible, record `ambiguous` and surface the verification gap.
- Do **not** downgrade an `unacknowledged` assumption to an `acknowledged` assumption without an in-paper flag. If the paper does not flag it, the paper's hygiene is the finding — do not launder it through the map.

## Output specification

Write to `meta/reports/claims-map-{{paper-slug}}-{{YYYY-MM-DD}}.md`. Structure:

```
# Claims-to-evidence map — {{paper title}}

## Scope
- Path: {{PAPER_PATH}}
- Claims mapped: N
- Evidence-type breakdown: {{counts}}

## Claims map
{{the full table}}

## Support chains
{{selected chains showing multi-step dependencies, especially those with findings}}

## Findings digest
### Unsupported claims
### Unacknowledged assumptions
### Claim-citation mismatches
### Broken support chains

## Recommended follow-up
{{ordered list}}
```

## Quality gates

- Every non-trivial claim in the paper appears in the map.
- Every `cited-evidence` verification is either confirmed against a committed source or marked `ambiguous` with a reason.
- No assumption is left as `assumption-acknowledged` unless the paper explicitly flags it; a random spot-check of three acknowledgments must pass.
- Findings are not vague. Each names the claim, the nature of the gap, and the minimum action that would close it.
- The map is sufficient, alone, for a reader to answer "where does claim N come from?" without re-reading the paper.

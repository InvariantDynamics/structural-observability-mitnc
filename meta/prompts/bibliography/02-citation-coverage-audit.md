# Citation Coverage Audit

## Purpose

Audit whether every non-trivial claim in a target paper has supporting citations — and, symmetrically, whether every citation in the paper is actually load-bearing. This is the discipline that separates a paper that will survive peer review from one that will collect "citation needed" flags on the first hostile read. The audit does not propose citations; it identifies gaps and surplus so that later, focused work can close them.

## Prerequisites

Read, in order:

1. [`CODEX.md`](../../../CODEX.md) — "Citation rules (strict)".
2. The target paper: `{{PAPER_PATH}}`.
3. The active `references.bib` that the paper uses.
4. The annotated bibliography companion (if one exists per the **Bibliography Annotation Layer** prompt).
5. Any prior bib-gaps reports under `meta/reports/bib-gaps-*.md`.

## Variables

- `{{PAPER_PATH}}` — repo-relative path to the paper (Markdown or LaTeX).
- `{{AUDIT_DEPTH}}` — one of:
  - `structural` — every section's central claim, and every theorem/lemma statement. Fastest.
  - `full-paragraph` — every paragraph's topic sentence. Recommended for near-submission audits.
  - `claim-granular` — every distinct non-trivial claim, sentence-by-sentence. Slowest and most thorough; reserve for flagship papers approaching final submission.

## Task

1. **Extract the claim set.** At the chosen `{{AUDIT_DEPTH}}`, enumerate every claim in the paper that (a) asserts a fact about the world, (b) asserts a property of a construct, (c) makes a comparative claim, (d) attributes a position to another author, or (e) asserts empirical regularity. For each claim record: path:line, the quoted claim (≤ 50 words), and a claim-type classification.
2. **Classify each claim's citation status.**
   - `cited-well` — citation(s) present, and the cited work actually supports the claim (cross-check against committed PDFs or annotated bibliography notes where available).
   - `cited-weakly` — citation present but the cited work only tangentially supports the claim.
   - `cited-wrong` — citation present but does not support the claim (either misremembered or drift between drafts).
   - `uncited-defensible` — no citation present and none needed (e.g., the paper's own defined constructs, a trivial mathematical step, a claim about the paper's own contribution).
   - `uncited-needed` — no citation present but one is clearly needed.
   - `attribution-only` — a claim attributed to another author (e.g., "X argues…") without a citation; always a fault.
3. **Symmetric audit: every citation must pull its weight.** For every `\cite{…}` / `[@…]` / `\parencite{…}` in the paper, record the claim it supports and classify:
   - `load-bearing` — removing the citation would weaken a claim.
   - `illustrative` — the citation is a useful pointer but does not carry argumentative weight.
   - `decorative` — the citation neither supports a claim nor offers an illustrative pointer; likely carried over from an earlier draft and should be removed.
4. **Cross-reference against the annotated bibliography.** Entries the target paper cites should appear in the annotation layer with consistent usage mapping. Mismatches (e.g., the annotation claims `foundational` but the paper uses the citation `illustrative`, or vice versa) go in a findings section.
5. **Produce two deliverables**:
   - A **claims report** listing every claim with status.
   - A **citations report** listing every citation with weight class.
   Plus a **gap list**: every `uncited-needed`, `cited-wrong`, `attribution-only`, and `decorative` item, each with a concrete remediation (add citation / find replacement / remove citation / rewrite claim).

## Governance constraints

- Do **not** modify the paper during this task. Add no citations, remove no citations. Only report.
- Do **not** invent citations to close `uncited-needed` gaps. The remediation is either "cite existing bibliography entry N", "cite a committed PDF not yet in `references.bib` (with bibliography addition task)", or "flag for citation gap research — no candidate in corpus". Invented citekeys are a terminal failure.
- Do **not** silently downgrade the `{{AUDIT_DEPTH}}` if the paper is long. If `claim-granular` on a long paper exceeds the available time, either break the audit into sections (each with its own report) or explicitly declare a partial audit with the boundary named.

## Output specification

Write deliverables to:

- `meta/reports/citation-audit-{{paper-slug}}-{{YYYY-MM-DD}}.md` — contains the claims report, citations report, annotation cross-reference findings, and gap list with remediations.
- Append any new citation gaps to `meta/reports/bib-gaps-{{YYYY-MM-DD}}.md` (create if absent).

Structure:

```
# Citation coverage audit — {{paper title}}

## Scope
- Path: {{PAPER_PATH}}
- Audit depth: {{AUDIT_DEPTH}}
- Claims extracted: N
- Citations audited: M

## Claims report
| # | Path:line | Claim (quoted) | Type | Status | Notes |
|---|---|---|---|---|---|
| 1 | … | … | attributional | cited-well | supports explicit quote |

## Citations report
| Citekey | Used at | Claim supported | Weight | Annotation cross-ref |

## Annotation cross-reference findings
{{mismatches}}

## Gap list
{{ordered table: remediation type | path:line | concrete action}}

## Summary
{{counts + top-priority remediations}}
```

## Quality gates

- Every claim and every citation from the paper appears in the report.
- No status assignment lacks justification; spot-check five random `cited-well` entries against the cited work.
- Every `cited-wrong` finding includes a quote from both the paper's claim and the cited work showing the mismatch.
- Every gap-list item has a concrete remediation, not "address later".
- If the paper has *no* gaps (rare), the report still enumerates every claim and every citation — a silent pass is not acceptable evidence.

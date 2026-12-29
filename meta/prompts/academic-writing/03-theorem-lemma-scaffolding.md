# Theorem / Lemma Scaffolding

## Purpose

Convert prose claims in a target paper into a structured scaffold of `definition → lemma → theorem → corollary`, with proof obligations made explicit. The output is not a finished proof section; it is a *plan of record* that surfaces which claims are formal theorems, which are informal empirical generalizations, and which are undefended intuitions masquerading as results. This scaffold is the prerequisite for any later formalization work.

## Prerequisites

Read, in order:

1. [`CONTEXT.md`](../../../CONTEXT.md) — the core primitives.
2. [`CODEX.md`](../../../CODEX.md) — especially the rules governing refactoring of primitives.
3. The target paper: `{{PAPER_PATH}}`.
4. `docs/papers/Structural Observability — Mathematical Foundations.md` for the existing mathematical substrate (Hilbert-space embedding, MOF construction, proof sketches).
5. `docs/papers/structural_observability_theory.md` for the axiomatic foundation, especially the numbered axioms.

## Variables

- `{{PAPER_PATH}}` — repo-relative path to the paper.
- `{{SCOPE}}` — either the whole paper or a specific section identifier.
- `{{FORMALISM_LEVEL}}` — one of: `informal` (propositions in natural language with proof sketches), `semi-formal` (statements with defined terms, proofs in prose with named lemmas), `formal` (statements in mathematical notation, explicit proof obligations, named conventions for quantifiers and universes). Pick based on the paper's venue and the current maturity of the claims — do not over-formalize an exploratory piece.

## Task

1. **Extract every claim** in `{{SCOPE}}` that (a) asserts a general property, (b) states an equivalence or implication, (c) asserts existence or non-existence, (d) claims a bound, or (e) claims uniqueness. Quote the sentence and record its location.
2. **Classify each claim** as:
   - `definition` — introduces a term and its meaning.
   - `axiom` — stated without proof; should trace back to, or explicitly extend, the axioms of `structural_observability_theory.md`.
   - `lemma` — provable from definitions and axioms, used as a step toward a theorem.
   - `theorem` — principal result, with proof obligation.
   - `corollary` — near-immediate consequence of a theorem.
   - `empirical-generalization` — a pattern claimed from observation, not deduction; should be labeled as such in the paper, not disguised as a theorem.
   - `undefended-intuition` — a claim currently lacking both proof and empirical backing; flag for either demotion, deferral, or removal.
3. **Construct a dependency DAG.** For each claim, list the definitions, axioms, and lemmas it depends on. Surface circular dependencies and claims that silently rely on primitives not yet rigorously defined (especially **Dimensional-Time** and **Decision Strings** per current corpus state).
4. **For each theorem**, write a proof-obligation block:
   - **Given:** the precise preconditions, stated in the chosen `{{FORMALISM_LEVEL}}`.
   - **To show:** the precise conclusion, at the same level.
   - **Available machinery:** the lemmas, axioms, and prior theorems the proof may use.
   - **Proof sketch:** one to five sentences outlining the strategy. If the strategy is not yet clear, say `STRATEGY-OPEN` with a paragraph explaining what it depends on.
5. **Flag structural problems.** In a final section, raise:
   - Any `theorem` whose preconditions import a primitive lacking a canonical definition.
   - Any `empirical-generalization` currently dressed as a theorem.
   - Any claim whose proof would require machinery not present in the corpus (e.g., a topological assumption not established elsewhere).

## Governance constraints

- Do **not** strengthen a claim beyond what the paper's prose supports. If a claim is hedged in prose, preserve the hedge in the scaffold.
- Do **not** invent definitions to close gaps. If a theorem's preconditions require a term that lacks a canonical definition, stop and flag it — do not write a new definition without a decision record.
- Do **not** convert an informal paper to full formalism against the author's register. Match `{{FORMALISM_LEVEL}}` to the paper's voice.
- Do **not** silently reclassify axioms. The numbered axioms in `structural_observability_theory.md` are the authoritative axiom set; adding a new axiom requires a decision record.

## Output specification

Write the scaffold to `{{PAPER_DIR}}/theorem-scaffold-{{YYYY-MM-DD}}.md`. Structure:

```
# Theorem scaffold — {{paper title}} ({{SCOPE}})

## Formalism level
{{level + justification}}

## Claim inventory
| # | Path:line | Quoted claim | Classification | Depends on |
|---|---|---|---|---|
| 1 | … | … | lemma | D1, A3 |
| 2 | … | … | theorem | L1, L2 |

## Dependency DAG
{{mermaid or ascii graph showing definition/axiom/lemma/theorem dependencies}}

## Proof-obligation blocks
### Theorem T1 — {{name}}
- Given: …
- To show: …
- Available machinery: …
- Proof sketch: … (or STRATEGY-OPEN)

{{repeat}}

## Structural problems
{{list}}

## Recommended follow-up
{{ordered list of what needs to happen before the paper is proof-complete}}
```

## Quality gates

- Every claim in `{{SCOPE}}` of the types listed in step 1 appears in the Claim inventory, with its quote and location.
- The Dependency DAG has no cycles. Any cycles found must be surfaced in the Structural problems section, not silently broken.
- No theorem's preconditions rely on an undefined primitive without being flagged.
- No claim labeled `theorem` is actually an `empirical-generalization` once the quoted prose is read carefully.
- The follow-up list is ordered so that earlier items unblock later ones.

# Literature Review Synthesis

## Purpose

Produce a defensible, *grounded* literature review for a specified topic intersecting the Structural Observability research program — one that positions the program's contribution honestly against extant literature, identifies genuine interlocutors (not straw figures), and surfaces the specific gap the program addresses. Every citation must trace to the committed bibliography or a committed PDF; inventing references is a terminal failure mode in this corpus.

## Prerequisites

Read, in order:

1. [`CODEX.md`](../../../CODEX.md), especially the "Citation rules (strict)" section.
2. The active authoritative bibliography at `projects/perceptual-shadows/papers/v4/references.bib` and any annotated bibliographies under `projects/structural-observability-theory/bibliography/` or `docs/bibliography/`.
3. The canonical primitive sources listed in [`CONTEXT.md`](../../../CONTEXT.md).
4. The target-paper section or manuscript for which the review is being produced: `{{TARGET_PATH}}`.
5. Any prior literature reviews in the corpus on adjacent topics, to avoid duplication and to respect earlier framings.

## Variables

- `{{TOPIC}}` — the specific intellectual territory of the review (e.g., "observability under partial feedback in complex socio-technical systems", "curvature analogies in information geometry", "projection as loss of epistemic access").
- `{{TARGET_PATH}}` — the paper section the review will support.
- `{{LENGTH_BUDGET}}` — target length in words; governs compression vs. comprehensiveness.

## Task

1. **Enumerate the bibliographic universe.** From the bibliography files and committed PDFs, list every entry that plausibly relates to `{{TOPIC}}`. For each, record: citekey, authors, year, venue, a one-sentence relevance note drawn from either the PDF abstract or the annotated-bibliography note, and a classification: `foundational`, `adjacent`, `contested`, `applied`, or `contrastive`. If an entry is ambiguous, place it in `adjacent` and note the ambiguity.
2. **Identify missing interlocutors.** Based on the target paper's claims, name the fields or conversations that *should* be cited but are not represented in the current bibliography. Produce a TODO list of missing references in `meta/reports/bib-gaps-{{YYYY-MM-DD}}.md` with: the specific claim in the target paper, the kind of reference needed, and the expected source (journal, subfield). Do **not** invent citekeys; list gaps only.
3. **Organize the review thematically**, not chronologically. Choose three to five themes that carve the literature in a way that clarifies — rather than obscures — where the Structural Observability program sits. For each theme:
   - State the shared question or claim the cited works address.
   - Summarize the dominant positions, naming at least two distinct positions per theme where possible (a monolithic "everyone agrees" theme is a red flag).
   - Name the specific tension or unresolved question.
4. **Position the program's contribution.** In one paragraph per theme, state — without overclaiming — how the Structural Observability program relates: does it resolve the tension, reformulate it, sidestep it, or deliberately decline to engage with it? If the honest answer is "the program does not currently engage with this theme," say so.
5. **Write the review prose.** Produce the finished review in scholarly register, at `{{LENGTH_BUDGET}}`, with inline citations in the target paper's citation style (BibLaTeX authoryear for the v4 PS scaffold; whatever the target uses otherwise).

## Governance constraints

- Cite **only** entries present in the committed bibliography or the committed PDFs. If a claim needs a citation that does not exist in the corpus, write the claim with a `[CITATION-NEEDED]` marker and add the need to the bib-gaps report. Do not paraphrase around the missing citation to hide it.
- Do not fabricate positions for authors. Every attributed claim must trace to a specific page or section in the cited work. If you cannot find the claim in the cited work after genuine effort, attribute it to the most you can defend (e.g., "commonly associated with X's framework" rather than "X argues").
- Do not retrofit the Structural Observability vocabulary onto cited authors. If Friston does not use "perceptual shadow," do not write as if he does. Translate carefully; mark translations explicitly.
- Where the program's contribution is genuinely contested or unresolved (e.g., Dimensional-Time's status, Decision Strings' formalization), reflect that honestly. An overclaimed literature review is worse than an underclaimed one for this corpus's peer-review trajectory.

## Output specification

Write the review to `{{TARGET_DIR}}/related-work-{{YYYY-MM-DD}}.md` (or insert into the target paper if explicitly instructed, preserving surrounding structure). Accompany it with `meta/reports/bib-gaps-{{YYYY-MM-DD}}.md` as specified in step 2. Structure the review as:

```
# Related work — {{TOPIC}}

## Bibliographic coverage
{{one-paragraph summary: N entries surveyed, classification breakdown, confidence level}}

## Theme 1 — {{title}}
{{prose}}

{{repeat for each theme}}

## Position of the Structural Observability program
{{synthetic paragraph — names the gap, the move, and the acknowledged limits}}

## Open interlocutors
{{list of bib-gap items with pointer to the gaps report}}
```

## Quality gates

- Zero citations without a corresponding `.bib` entry in the committed bibliography.
- Every `[CITATION-NEEDED]` marker has a line in the bib-gaps report.
- No theme is monolithic; each shows at least one internal tension.
- The "Position" paragraph does not overclaim; a skeptical reader can check each attribution against the cited work.
- The review reads as scholarship, not as marketing. Trigger-phrases to audit and eliminate: "paradigm shift," "we are the first to," "fundamentally changes," "unprecedented."

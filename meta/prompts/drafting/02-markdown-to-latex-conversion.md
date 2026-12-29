# Markdown → LaTeX Conversion (v4 scaffold)

## Purpose

Convert a canonical Markdown paper (or an approved-for-promotion piece) into the v4 LaTeX scaffold at `projects/perceptual-shadows/papers/v4/`, preserving the original's substance exactly while adopting the scaffold's conventions for sectioning, math environments, citation style (biblatex with biber), cross-references, and appendix structure. This prompt assumes the source has already passed the **Inbox → Canonical Migration** gate if it originated from `inbox/`.

## Prerequisites

Read, in order:

1. [`CONTEXT.md`](../../../CONTEXT.md) and [`CODEX.md`](../../../CODEX.md), especially the editing-style rule that requires equations to be preserved verbatim and paraphrasing to be avoided unless explicitly requested.
2. The v4 scaffold root: `projects/perceptual-shadows/papers/v4/main.tex` and every file it `\input`s or `\include`s.
3. The v4 bibliography: `projects/perceptual-shadows/papers/v4/references.bib`.
4. The v4 `custom.tex` / template file (or `templates/custom.tex` at repo root).
5. Any archived v2 / v3 bundles in `archive/` and `ARCHIVED-*` for prior LaTeX conventions — use these for pattern reference, not as authoritative formatting.
6. The source Markdown: `{{SOURCE_PATH}}`.

## Variables

- `{{SOURCE_PATH}}` — repo-relative path to the Markdown source.
- `{{TARGET_SECTION}}` — either an existing scaffold section file to replace, or a new section file to be created with `\input` wired into `main.tex`.
- `{{BIB_STYLE}}` — one of `authoryear` (default for v4), `numeric` (if the target venue requires). Do not deviate from the scaffold's stated style without justification.

## Task

1. **Structural mapping.** Map every Markdown heading in the source to a LaTeX sectioning command appropriate for its depth (`\section`, `\subsection`, `\subsubsection`, `\paragraph`). Where the Markdown uses heading weight that does not map cleanly, prefer fewer levels over more. Record the mapping as a table in the conversion log.
2. **Math conversion.** For every Markdown math block (`$…$`, `$$…$$`, fenced `math`), convert to the scaffold's preferred environments:
   - Inline math → `\(\)` or `$…$` consistent with the scaffold.
   - Display math without label → `\[…\]`.
   - Display math requiring reference → `\begin{equation}\label{eq:…}…\end{equation}`.
   - Aligned multiline → `\begin{align}…\end{align}`.
   Preserve every symbol, subscript, superscript, and operator. If the source uses ambiguous notation (e.g., `∂` without a specified operator), flag it in the conversion log rather than silently resolving it.
3. **Citation conversion.** Replace every inline citation (e.g., `(Friston 2010)`, `[^1]` footnotes, prose-named references) with the appropriate biblatex command (`\parencite{…}`, `\textcite{…}`, `\autocite{…}`) using existing citekeys in `references.bib`. If a citation in the source does not resolve to an existing citekey:
   - Do **not** invent a citekey.
   - Do **not** guess at matching a `.bib` entry by approximate author/year.
   - Insert a `\todo[color=red]{CITATION: {{exact source text}}}` marker and add the need to `meta/reports/bib-gaps-{{YYYY-MM-DD}}.md`.
4. **Cross-reference conversion.** Convert every Markdown internal link and "see section X" prose pointer into `\cref` / `\Cref` targeting the corresponding `\label{…}`. Introduce labels as needed, using the scaffold's naming convention (`sec:`, `eq:`, `fig:`, `thm:`, `lem:`, `def:`).
5. **Figure and table conversion.** For each figure:
   - Place the asset in the scaffold's `figures/` folder, preserving the original filename unless it conflicts.
   - Wrap in `\begin{figure}…\end{figure}` with a caption drawn verbatim from the Markdown, a label, and appropriate placement specifiers (`[ht]`).
   - Convert Markdown tables to `booktabs` `\begin{tabular}…\end{tabular}` inside `\begin{table}…\end{table}`.
6. **Theorem-like environments.** If the source contains theorem / lemma / definition / corollary blocks (either from the Markdown convention or produced by the **Theorem / Lemma Scaffolding** prompt), wrap them in the scaffold's declared environments. Do not introduce new theorem environments without modifying `custom.tex`.
7. **Build verification.** Run the scaffold's build (per `tools/build_docs.sh` or the documented incantation) and resolve any LaTeX errors introduced by the conversion. Do **not** suppress errors with workarounds that mask a real conversion issue.
8. **Write a conversion log** at `{{TARGET_DIR}}/conversion-log-{{YYYY-MM-DD}}.md` recording: heading map, math-block count and any flagged items, citation conversions (resolved vs. `CITATION-NEEDED`), figures/tables moved, new labels introduced, build status, and a list of every human-readable change made beyond mechanical conversion (there should be few or none).

## Governance constraints

- Do **not** paraphrase prose. The rule from [`CODEX.md`](../../../CODEX.md) — "do not paraphrase unless explicitly asked" — is strict.
- Do **not** introduce new mathematical notation or symbols not present in the source.
- Do **not** silently add citations. If the source does not cite a claim, the LaTeX version does not either, and the citation gap goes into the bib-gaps report.
- Do **not** merge multiple source sections into one, or split one source section into many, without explicit instruction.
- Do **not** edit `references.bib`. Citation additions belong to a separate bibliography prompt with its own discipline.

## Output specification

- `{{TARGET_SECTION_PATH}}.tex` — the converted section, wired into `main.tex` via `\input` if new.
- `{{TARGET_DIR}}/conversion-log-{{YYYY-MM-DD}}.md` — the conversion log.
- `meta/reports/bib-gaps-{{YYYY-MM-DD}}.md` — appended if any citations were unresolved.

## Quality gates

- The scaffold builds cleanly with the new section `\input`-ed in.
- A diff between the source prose and the converted prose shows only formatting/markup changes; no word substitutions, no rearrangements, no quiet edits.
- Every `CITATION-NEEDED` marker has an entry in the bib-gaps report.
- No new theorem-like environment has been declared outside `custom.tex`.
- The conversion log is complete enough that a reviewer can audit every non-mechanical change in under fifteen minutes.

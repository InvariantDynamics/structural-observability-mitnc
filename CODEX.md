# CODEX — Instructions for Codex

These are repository-local operating constraints for Codex.

## Read-first files

Before making changes, read:

1. `CONTEXT.md`
2. `INVENTORY.md`
3. `README.md`
4. Any relevant `meta/decisions/*` records

## Authority rules (do not violate)

* Do not create competing “canonical” versions of the same document.
* If a file is marked **canonical** in `INVENTORY.md`, prefer editing that file rather than creating a new sibling draft.
* If multiple versions exist (e.g., root + `docs/` + `originals/`), treat `docs/` as authoritative and demote others to `archive/` unless instructed otherwise.

## Citation rules (strict)

* Never invent citations or bibliographic entries.
* Build BibTeX entries only from:

  * existing annotated bibliographies,
  * committed PDFs,
  * or explicit bibliographic metadata present in repo files.
* If a reference is implied but not present, create a TODO note instead of fabricating.

## Content safety and scope rules

* Do not merge personal documents into research artifacts.
* Do not refactor core primitives (MOF, perceptual shadow, dimensional-time, structural observability, decision strings) without:

  1. creating/updating a decision record under `meta/decisions/`,
  2. updating definitions consistently across the canonical spine,
  3. noting the change in `INVENTORY.md`.

## Editing style rules

* Prefer Markdown for prose and planning documents.
* Prefer LaTeX only for formal papers in `docs/papers/`.
* When converting from .docx to .md:

  * preserve headings and section order,
  * do not paraphrase unless explicitly asked,
  * keep equations verbatim where possible.

## Repo hygiene rules

* No deletions unless explicitly instructed. Prefer moving to `archive/`.
* When moving files:

  * leave a short alias/stub at the old path if it might be linked,
  * update `INVENTORY.md`.

## Output expectations

* When proposing changes, include:

  * a move plan,
  * a brief rationale,
  * and a list of files touched.

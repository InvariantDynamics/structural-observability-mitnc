# Structural Observability Research — Context

## What this repository is

This repository is the canonical research workspace for the Structural Observability Research Program. It contains formal papers, conceptual essays, applied frameworks, bibliographies, diagrams, and governance notes that collectively develop a geometric/epistemic approach to understanding complex socio-technical systems.

The repo is intentionally interdisciplinary: it spans systems engineering, observability, decision-making under partial observability, historiography/interpretation, and mathematical analogies (e.g., curvature, projection, approximation).

## What this repository is NOT

* It is not a single monolithic manuscript.
* It is not a dumping ground for unrelated personal or financial documents.
* It is not a place to “rewrite everything” from scratch.
* It is not a citation generator: references must be sourced from existing bibliographies and PDFs, not invented.

## Canonical spine

The canonical paper spine is:

* **Perceptual Shadows: Noise as a Mutual Observability Field in Complex Systems**

Other documents may *explain*, *apply*, or *extend* this spine, but they should not silently redefine the core primitives without an explicit change record.

## Core primitives (must remain consistent across the repo)

* **Mutual Observability Field (MOF)**
* **Perceptual Shadow**
* **Dimensional-Time**
* **Noise as curvature induced by projection**
* **Structural Observability**
* **Decision Strings / Decision Trajectories (geodesic analogy)**

## Canonical methodological extensions

These contracts operationalize questions about the core primitives without
redefining them:

* **Observer-Relative Computational Reducibility** — typed shortcut trials,
  fidelity-first Computational Reducibility Gain, and bounded reducibility
  atlas admission under explicit system, frame, query, horizon, tolerance,
  distribution, algorithm, and cost-model conditions.

Its canonical status is governed by
`meta/decisions/2026-08-computational-reducibility-canonical-promotion.md`.
It is not a global reducibility classification or a Neural Geometry result.

## Repository intent

The intent is to keep:

1. A stable set of canonical documents suitable for publication and collaboration.
2. A separate space for exploration and drafts.
3. An auditable history of decisions, supersessions, and terminology changes.

## Where things live (high level)

* `docs/papers/` — canonical papers (PDF/LaTeX/MD)
* `docs/frameworks/` — Structural Observability + DGF + Decision String Theory models and playbooks
* `docs/essays/` — longform and popular exposition
* `docs/bibliography/` — annotated bibliographies + reference PDFs
* `meta/` — historiography, decision records, issues
* `exploratory/` — drafts and experiments (non-canonical)
* `archive/` — demoted originals/superseded artifacts (kept for traceability)

## Change discipline (simple rule)

If a change affects a core primitive, rename, or canonical location:

* record it in `meta/decisions/` (or equivalent),
* and update `INVENTORY.md`.

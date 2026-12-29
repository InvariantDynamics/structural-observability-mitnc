# Decision Geometry Framework (DGF)

Formerly referred to as the Integrated Forces Model (IFM). Operational decision framework for navigating multi-constraint decision spaces.

## Overview

The Decision Geometry Framework provides an operational discipline for decision-making under partial observability. DGF treats security, reliability, and financial optimization as **geometric constraints** that compose to define a feasible decision surface, rather than competing forces that require balance.

## Key Concepts

- **Constraints** (not forces): Security, Reliability, and Financial as boundary conditions
- **Composition** (not integration): Finding navigable paths within constraint intersections
- **Feasibility** (not balance): Decision surfaces with viable trajectories
- **Projection Dominance**: Failure mode where single constraints become authoritative

## Structure

```
decision-geometry-framework/
├── RENAMING.md          # Canonical conversion ruleset (IFM → DGF)
├── frameworks/          # Applied frameworks and operational guides
│   ├── 01-decision-geometry-master-plan.md
│   ├── 02-foundational-philosophy.md
│   ├── dgf-article-drafts.md
│   └── [other operational documents]
├── papers/
│   ├── dgf/             # Canonical DGF papers
│   │   ├── dgf_paper_v0.md
│   │   └── the-decision-geometry-framework.md
│   ├── ifm/             # Archived IFM papers (provenance)
│   └── integrated-forces-model/  # Archived (provenance)
└── originals/           # Source artifacts for traceability
```

## Relationship to Structural Observability

DGF sits within the Structural Observability Research Program hierarchy:

1. **Structural Observability Theory (SOT)** — Why structure can or cannot be seen
2. **Decision Geometry Framework (DGF)** — How structure constrains decision space
3. **Mutual Observability Field (MOF)** — How observation induces curvature
4. **Perceptual Shadows** — What is lost under projection
5. **Decision Strings** — Trajectories through constrained space

DGF is operationally focused; it assumes the ontology provided by Structural Observability and provides a discipline for commitment-point decisions.

## Migration Status

All IFM/IFF content has been migrated to DGF nomenclature as of January 2026. See `RENAMING.md` for the canonical conversion ruleset.

Legacy files are preserved in `originals/` and archived `ifm/` directories for provenance.

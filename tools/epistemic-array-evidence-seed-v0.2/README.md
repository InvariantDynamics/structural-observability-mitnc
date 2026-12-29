# Epistemic Array Evidence Seed Tools

These scripts generate and package the Structural Observability research
monograph evidence seed. They intentionally separate candidate discovery from
primary-content appraisal and warrant.

## Stages

- `build_internal_evidence_seed.py` extracts internal passages and inherited
  citation candidates.
- `build_external_bibliography.py` verifies bibliographic metadata where
  possible and creates external discovery candidates.
- `prepare_repository_seed.py` filters restricted source material and replaces
  machine-local paths before publication.
- `build_seed_package.py` creates the review queue, reading lists,
  bibliography exports, brittleness records, import file, and manifest.
- `build_workbook.mjs` renders the working `.xlsx` review surface.

Set `EA_ROOT`, `EA_WORK`, `EA_OUT`, and `EA_SPINE` for all stages. Internal
extraction also uses `EA_CATALOG_ROOT` and `EA_ICLOUD_ROOT`. Keep source corpora
outside the repository and provide only explicitly governed paths.

All generated external edges remain `NO_WARRANT` until a reviewer reads the
primary source and records a typed, claim-specific appraisal.

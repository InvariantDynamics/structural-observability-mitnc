# .org Site Library Access Policy

This policy governs how repository artifacts are exposed through the `.org` library.

## Classification Levels

| Tier | Typical Content | Access Rule |
|---|---|---|
| `public_candidate` | publication-ready manuscripts, public-facing papers, selected READMEs | Publicly accessible after editorial approval |
| `collaborator_only` | working assets, references requiring rights checks, visual assets pending licensing review | Authenticated collaborators only |
| `restricted_collaborators` | drafts, notebooks/code, archives, originals, release bundles, commercially sensitive strategy documents | Explicit allow-list collaborators only |

## IP Flag Semantics

| IP Flag | Meaning | Required Action |
|---|---|---|
| `author-ip` | Original authored intellectual property | Keep protected by default; only promote to public after deliberate release decision |
| `third-party-rights` | Potential third-party copyright or redistribution constraints | Verify rights before any public publishing |
| `none` | Administrative/navigation content with low IP risk | Can be public if useful |

## Required Site Controls

| Tier | Minimum Controls |
|---|---|
| `public_candidate` | Canonical URL, attribution metadata, optional watermarking |
| `collaborator_only` | Auth required, robots noindex, role-based access groups |
| `restricted_collaborators` | Private storage, signed URLs, MFA required, download logging and periodic access review |

## Operational Rules

1. New artifacts default to `restricted_collaborators` until triaged.
2. Promotion from restricted tiers must be an explicit content decision, not an ingestion default.
3. Archive/original folders (`archive/`, `docs/archive/`, `originals/`, `ARCHIVED-*`) are never auto-published.
4. Files flagged `third-party-rights` remain non-public until rights verification is documented.
5. Duplicate mirrors (for example `projects/` and `docs/` copies) should designate one canonical path for indexing.

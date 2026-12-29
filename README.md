# Structural Observability

Structural Observability is the research and theory monorepo for **Structural Observability Theory (SOT)**, the **Decision Geometry Framework (DGF)**, and **Perceptual Shadows**: formal definitions, observer-frame records, mutual observability fields (MOF), and the associated experiments and diagnostics.

This repository is the **clean-room public release** distributed under the **MIT + No Capture License (`MITNC-1.1`)** (`SPDX-License-Identifier: LicenseRef-MITNC-1.1`).

## Public release scope

Included:

- `docs/` — papers, theory notes, formal definitions, bibliographies, and reading material.
- `projects/structural-observability-theory/` — theory, formalism, controls, observability notes, and computational-reducibility contracts.
- `projects/decision-geometry-framework/` — Decision Geometry Framework papers and philosophy.
- `projects/perceptual-shadows/` — Perceptual Shadows papers and source bundles.
- `projects/experiments/`, `projects/ops/`, `projects/historiography/` — research support material.
- `experiments/` — the `ps_suite` implementation, scripts, contracts, and the curated public test suite.
- `schemas/`, `templates/`, `bibliography/`, `assets/`, `archive/`, and the top-level formal definition documents.

Excluded from this clean-room export (kept in private repositories):

- `projects/structural-observability-theory/research-monograph/` and the tests, tools, and scripts that depend on its frozen SHA-256 provenance packages.
- Internal business, consulting, and personal source materials.
- Private raw data, credentials, and local machine paths.

## Validation

The public test suite uses Python 3.12 with optional scientific dependencies:

```sh
PYTHONPATH=experiments/src uv run \
  --with numpy --with pandas --with networkx --with matplotlib \
  --with scikit-learn --with jsonschema --with scipy --with referencing --with pytest \
  --python 3.12 \
  python -m unittest discover -s experiments/tests -q
```

The remaining tests validate the `ps_suite` contracts, synthetic controls, observer-frame records, and reproducibility helpers that do not depend on the excluded research-monograph artifacts.

## License

This repository (code, research, prose, documentation, schemas, and benchmarks) is licensed under the **MIT + No Capture License (`MITNC-1.1`)** (`SPDX-License-Identifier: LicenseRef-MITNC-1.1`). See [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE).

- `MITNC-1.1` is a **source-available** license, not an OSI-approved Open Source license.
- Open-source developers, citizen scientists, researchers, and non-excluded organizations may use, modify, distribute, and build commercially without restriction.
- Any Controlled Group that trains or commissions a general-purpose AI model on public works and imposes asymmetric research restrictions or asymmetric VIP gating is excluded under Section 2 of `LICENSE`. All text and data mining rights are expressly reserved under EU Directive 2019/790 Art. 4(3) and equivalent laws worldwide.

# Contributing to Structural Observability

This repository is distributed under the **MIT + No Capture License (`MITNC-1.1`)** (`SPDX-License-Identifier: LicenseRef-MITNC-1.1`). It is source-available, not OSI open source.

By submitting a pull request or patch you confirm you hold the rights to contribute under `MITNC-1.1`, add no secrets or private data, and are not acting for an Excluded Party as defined in Section 2 of `LICENSE`.

## Local Validation

```sh
PYTHONPATH=experiments/src uv run \
  --with numpy --with pandas --with networkx --with matplotlib \
  --with scikit-learn --with jsonschema --with scipy --with referencing --with pytest \
  --python 3.12 \
  python -m unittest discover -s experiments/tests -q
```

## Claim Discipline

- Preserve explicit claim boundaries and evidence classes.
- Do not remove or rewrite recorded negative results.
- Do not commit raw data, secrets, or private machine paths.

## License

See [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE).

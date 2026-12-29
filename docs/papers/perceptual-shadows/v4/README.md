# Perceptual Shadows v4 (Scaffold)

This is the experiment-aligned v4 scaffold for *Perceptual Shadows*, structured as a root `main.tex` that inputs modular section files under `sections/` and appendices under `appendices/`.

## Build

This version uses **biblatex + biber** (modern citations).

### Option A: latexmk (recommended)

```bash
latexmk -pdf main.tex
```

Artifacts are written to `build/` via `latexmkrc`.

### Option B: manual

```bash
pdflatex -interaction=nonstopmode main.tex
biber main
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
```

## Structure

- `main.tex` – root document (inputs sections/appendices)
- `preamble.tex` – packages, macros, biblatex config
- `sections/` – main paper sections
- `appendices/` – appendices and preserved v3 legacy material
- `references.bib` – bibliography database (authoritative)
- `references.tex` – retained from v3 for provenance only (not compiled)
- `figures/` – bound figures for the paper
- `run.json`, `params.json`, `config_snapshot.json` – experiment provenance

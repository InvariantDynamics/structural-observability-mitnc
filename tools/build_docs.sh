#!/usr/bin/env bash

set -euo pipefail
IFS=$'\n\t'

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "${REPO_ROOT}"

PDF_DIR="${REPO_ROOT}/build/pdf"
HTML_DIR="${REPO_ROOT}/build/html"
SANITIZED_DIR="${REPO_ROOT}/build/sanitized-markdown"
MANIFEST="${REPO_ROOT}/tools/manifest.txt"
CUSTOM_HEADER="${REPO_ROOT}/templates/custom.tex"

BIB_FILE="${REPO_ROOT}/bibliography/references.bib"
CSL_FILE="${REPO_ROOT}/bibliography/chicago.csl"

mkdir -p "${PDF_DIR}" "${HTML_DIR}" "${SANITIZED_DIR}"

pandoc_common_base=(
  --standalone
  --from=markdown+tex_math_dollars+tex_math_single_backslash
  --citeproc
)
[[ -f "${BIB_FILE}" ]] && pandoc_common_base+=(--bibliography "${BIB_FILE}")
[[ -f "${CSL_FILE}" ]] && pandoc_common_base+=(--csl "${CSL_FILE}")

pandoc_pdf_args=(--pdf-engine=xelatex -V geometry:margin=1in -V mainfont="TeX Gyre Pagella")
[[ -f "${CUSTOM_HEADER}" ]] && pandoc_pdf_args+=(-H "${CUSTOM_HEADER}")
pandoc_html_args=(--mathjax)

mapfile -d '' -t md_files < <(
  git -c safe.directory="${REPO_ROOT}" ls-files -z -- '*.md'
)

if [[ ${#md_files[@]} -eq 0 ]]; then
  echo "No tracked Markdown files found to process." >&2
  exit 1
fi

build_file() {
  local md_file="$1"
  local base_name="${md_file%.md}"
  local pdf_out="${PDF_DIR}/${base_name}.pdf"
  local html_out="${HTML_DIR}/${base_name}.html"
  local sanitized_input="${SANITIZED_DIR}/${md_file}"
  local resource_path=".:assets:${REPO_ROOT}:${REPO_ROOT}/assets:${REPO_ROOT}/$(dirname "${md_file}")"

  mkdir -p "$(dirname "${pdf_out}")" "$(dirname "${html_out}")" "$(dirname "${sanitized_input}")"

  # Extracted evidence passages may contain non-printing control bytes that are
  # valid provenance data but invalid TeX input. Remove only those bytes from
  # the reader-grade build copy; preserve tabs, newlines, carriage returns, and
  # every canonical source artifact unchanged.
  LC_ALL=C tr -d '\000-\010\013\014\016-\037\177' < "${md_file}" > "${sanitized_input}"

  echo "Building PDF for ${md_file}"
  pandoc "${pandoc_common_base[@]}" "${pandoc_pdf_args[@]}" \
    --resource-path="${resource_path}" \
    --output "${pdf_out}" \
    "${sanitized_input}"

  echo "Building HTML for ${md_file}"
  pandoc "${pandoc_common_base[@]}" "${pandoc_html_args[@]}" \
    --resource-path="${resource_path}" \
    --output "${html_out}" \
    "${sanitized_input}"
}

is_non_reader_extraction_ledger() {
  local md_file="$1"
  case "${md_file}" in
    projects/structural-observability-theory/research-monograph/epistemic-array-evidence-seed-v*/artifacts/internal-evidence-map-by-node.md)
      return 0
      ;;
    *)
      return 1
      ;;
  esac
}

build_canonical_pdf() {
  if [[ ! -f "${MANIFEST}" ]]; then
    echo "Manifest not found; skipping canonical corpus build."
    return
  fi

  mapfile -t manifest_entries < <(grep -Ev '^\s*(#|$)' "${MANIFEST}")
  if [[ ${#manifest_entries[@]} -eq 0 ]]; then
    echo "Manifest is empty after filtering; skipping canonical corpus build."
    return
  fi

  local inputs=()
  declare -A canonical_paths=()
  canonical_paths["."]=1
  canonical_paths["assets"]=1
  canonical_paths["${REPO_ROOT}"]=1
  canonical_paths["${REPO_ROOT}/assets"]=1

  for entry in "${manifest_entries[@]}"; do
    if [[ -f "${entry}" ]]; then
      if [[ "${entry}" == *.md ]]; then
        local sanitized_entry="${SANITIZED_DIR}/${entry}"
        if [[ ! -f "${sanitized_entry}" ]]; then
          mkdir -p "$(dirname "${sanitized_entry}")"
          LC_ALL=C tr -d '\000-\010\013\014\016-\037\177' < "${entry}" > "${sanitized_entry}"
        fi
        inputs+=("${sanitized_entry}")
      else
        inputs+=("${entry}")
      fi
      canonical_paths["${REPO_ROOT}/$(dirname "${entry}")"]=1
    else
      echo "Warning: manifest entry '${entry}' not found; skipping."
    fi
  done

  if [[ ${#inputs[@]} -eq 0 ]]; then
    echo "No valid files found from manifest; skipping canonical corpus build."
    return
  fi

  local canonical_pdf="${PDF_DIR}/STRUCTURAL_OBSERVABILITY_CANON.pdf"
  local sorted_paths
  IFS=$'\n' sorted_paths=($(printf '%s\n' "${!canonical_paths[@]}" | sort))
  local canonical_resource_path
  canonical_resource_path=$(IFS=:; echo "${sorted_paths[*]}")

  echo "Building canonical PDF at ${canonical_pdf}"
  pandoc "${pandoc_common_base[@]}" "${pandoc_pdf_args[@]}" \
    --resource-path="${canonical_resource_path}" \
    --output "${canonical_pdf}" \
    "${inputs[@]}"
}

for md in "${md_files[@]}"; do
  if is_non_reader_extraction_ledger "${md}"; then
    echo "Skipping non-reader extraction ledger ${md}"
    continue
  fi
  build_file "${md}"
done

build_canonical_pdf

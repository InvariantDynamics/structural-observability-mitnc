import fs from "node:fs/promises";
import path from "node:path";
import { SpreadsheetFile, Workbook } from "@oai/artifact-tool";

const ROOT = process.env.EA_ROOT || process.cwd();
const OUT = process.env.EA_OUT || path.join(ROOT, "outputs/epistemic-array-evidence-seed-v0.2");
const PREVIEW = process.env.EA_PREVIEW || path.join(ROOT, "work/epistemic-array-evidence-seed-v0.2/previews");
const OUTPUT_FILE = process.env.EA_WORKBOOK || path.join(OUT, "epistemic-array-evidence-seed-v0.2.xlsx");

const COLORS = {
  navy: "#102A43",
  navy2: "#243B53",
  teal: "#0F766E",
  tealLight: "#D9F0ED",
  blueLight: "#E8F1F8",
  red: "#B42318",
  redLight: "#FEE4E2",
  amber: "#B54708",
  amberLight: "#FEF0C7",
  green: "#027A48",
  greenLight: "#D1FADF",
  gray: "#52606D",
  light: "#F5F7FA",
  border: "#CBD2D9",
  white: "#FFFFFF",
};

function parseJsonl(text) {
  return text.split(/\r?\n/).filter(Boolean).map((line) => JSON.parse(line));
}

async function loadJsonl(name) {
  return parseJsonl(await fs.readFile(path.join(OUT, name), "utf8"));
}

function columnName(index) {
  let value = index + 1;
  let name = "";
  while (value > 0) {
    const rem = (value - 1) % 26;
    name = String.fromCharCode(65 + rem) + name;
    value = Math.floor((value - 1) / 26);
  }
  return name;
}

function normalizeCell(value) {
  const sanitize = (text) => String(text).replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\uFFFE\uFFFF]/g, "");
  if (Array.isArray(value)) return sanitize(value.join("; "));
  if (value === undefined || value === null) return "";
  if (typeof value === "object") return sanitize(JSON.stringify(value));
  return typeof value === "string" ? sanitize(value) : value;
}

function addDataSheet(workbook, config) {
  const sheet = workbook.worksheets.add(config.name);
  sheet.showGridLines = false;
  const headers = config.columns.map((col) => col.header);
  const rows = config.rows.map((row) => config.columns.map((col) => normalizeCell(typeof col.value === "function" ? col.value(row) : row[col.value])));
  const matrix = [headers, ...rows];
  const endCol = columnName(headers.length - 1);
  const endRow = rows.length + 1;
  const range = sheet.getRange(`A1:${endCol}${endRow}`);
  range.values = matrix;
  range.format.font = { name: "Aptos", size: 9, color: COLORS.navy2 };
  range.format.verticalAlignment = "top";
  range.format.borders = { preset: "all", style: "thin", color: COLORS.border };
  const header = sheet.getRange(`A1:${endCol}1`);
  header.format = {
    fill: COLORS.navy,
    font: { name: "Aptos Display", size: 10, bold: true, color: COLORS.white },
    verticalAlignment: "center",
    wrapText: true,
    borders: { preset: "all", style: "thin", color: COLORS.navy2 },
  };
  header.format.rowHeight = 32;
  config.columns.forEach((col, index) => {
    const colRange = sheet.getRange(`${columnName(index)}1:${columnName(index)}${endRow}`);
    colRange.format.columnWidth = col.width || 14;
    if (col.wrap) colRange.format.wrapText = true;
    if (col.numberFormat) colRange.format.numberFormat = col.numberFormat;
  });
  sheet.freezePanes.freezeRows(1);
  if (config.freezeColumns) sheet.freezePanes.freezeColumns(config.freezeColumns);
  const table = sheet.tables.add(`A1:${endCol}${endRow}`, true, config.tableName);
  table.style = config.tableStyle || "TableStyleMedium2";
  table.showFilterButton = true;
  return { sheet, endRow, endCol };
}

const [
  internalSources,
  mappings,
  inheritedRefs,
  externalSources,
  edges,
  brittle,
] = await Promise.all([
  loadJsonl("internal-source-registry.jsonl"),
  loadJsonl("node-internal-passage-mappings.jsonl"),
  loadJsonl("internal-inherited-references.jsonl"),
  loadJsonl("external-source-registry.jsonl"),
  loadJsonl("node-external-reading-edges.jsonl"),
  loadJsonl("node-brittleness.jsonl"),
]);

const externalById = new Map(externalSources.map((row) => [row.external_source_id, row]));
const nodeById = new Map(brittle.map((row) => [row.node_id, row]));

const workbook = Workbook.create();

// Create every formula target before formulas are assigned.
const dashboard = workbook.worksheets.add("Dashboard");

const nodeSheetInfo = addDataSheet(workbook, {
  name: "Node Brittleness",
  tableName: "NodeBrittlenessTable",
  rows: brittle,
  freezeColumns: 2,
  columns: [
    { header: "Node ID", value: "node_id", width: 11 },
    { header: "Claim / Node", value: "title", width: 42, wrap: true },
    { header: "Family", value: "family", width: 10 },
    { header: "Claim Type", value: "claim_type", width: 10 },
    { header: "Evidence Stage", value: "evidence_stage", width: 12 },
    { header: "Priority", value: "priority_tier", width: 20, wrap: true },
    { header: "Review Stream", value: "review_stream", width: 24, wrap: true },
    { header: "Internal Passages", value: "internal_candidate_passages", width: 12 },
    { header: "Internal Sources", value: "internal_candidate_sources", width: 12 },
    { header: "Exact Phrase", value: "exact_phrase_passages", width: 11 },
    { header: "Strong Semantic", value: "strong_semantic_passages", width: 12 },
    { header: "Best Internal Strength", value: "best_internal_strength", width: 22, wrap: true },
    { header: "Resolved Passage Refs", value: "resolved_internal_reference_count", width: 13 },
    { header: "Direct External", value: "direct_external_candidates", width: 11 },
    { header: "Inherited External", value: "paper_level_inherited_candidates", width: 12 },
    { header: "Discovery External", value: "external_discovery_candidates", width: 12 },
    { header: "Total External", value: "total_external_candidates", width: 11 },
    { header: "Candidate Roles", value: "candidate_role_count", width: 11 },
    { header: "Method Candidates", value: "measurement_method_candidates", width: 12 },
    { header: "Rival Candidates", value: "rival_limitation_candidates", width: 12 },
    { header: "Internal Grounding Gap", value: () => "", width: 12 },
    { header: "Citation Resolution Gap", value: () => "", width: 12 },
    { header: "Direct External Gap", value: () => "", width: 12 },
    { header: "Method Gap", value: () => "", width: 10 },
    { header: "Rival Gap", value: () => "", width: 10 },
    { header: "Role Diversity Gap", value: () => "", width: 11 },
    { header: "Candidate Volume Gap", value: () => "", width: 12 },
    { header: "Inherited Provenance Gap", value: () => "", width: 13 },
    { header: "Brittleness Score", value: () => "", width: 12 },
    { header: "Brittleness Band", value: () => "", width: 12 },
    { header: "Appraisal Gate", value: "appraisal_gate", width: 28, wrap: true },
    { header: "Warrant", value: "warrant_status", width: 12 },
    { header: "Recommended Next Action", value: "recommended_next_action", width: 46, wrap: true },
    { header: "Interpretation Boundary", value: "interpretation_boundary", width: 42, wrap: true },
  ],
});

const nodeEnd = nodeSheetInfo.endRow;
const nodeSheet = nodeSheetInfo.sheet;
nodeSheet.getRange("U2").formulas = [["=IF(J2+K2=0,25,IF(J2=0,12,0))"]];
nodeSheet.getRange(`U2:U${nodeEnd}`).fillDown();
nodeSheet.getRange("V2").formulas = [["=IF(M2=0,25,IF(M2=1,10,0))"]];
nodeSheet.getRange(`V2:V${nodeEnd}`).fillDown();
nodeSheet.getRange("W2").formulas = [["=IF(N2=0,15,IF(N2=1,5,0))"]];
nodeSheet.getRange(`W2:W${nodeEnd}`).fillDown();
nodeSheet.getRange("X2").formulas = [["=IF(S2=0,10,0)"]];
nodeSheet.getRange(`X2:X${nodeEnd}`).fillDown();
nodeSheet.getRange("Y2").formulas = [["=IF(T2=0,10,0)"]];
nodeSheet.getRange(`Y2:Y${nodeEnd}`).fillDown();
nodeSheet.getRange("Z2").formulas = [["=IF(R2<2,5,IF(R2=2,2,0))"]];
nodeSheet.getRange(`Z2:Z${nodeEnd}`).fillDown();
nodeSheet.getRange("AA2").formulas = [["=IF(Q2<3,5,IF(Q2<6,2,0))"]];
nodeSheet.getRange(`AA2:AA${nodeEnd}`).fillDown();
nodeSheet.getRange("AB2").formulas = [["=IF(N2+O2=0,5,0)"]];
nodeSheet.getRange(`AB2:AB${nodeEnd}`).fillDown();
nodeSheet.getRange("AC2").formulas = [["=SUM(U2:AB2)"]];
nodeSheet.getRange(`AC2:AC${nodeEnd}`).fillDown();
nodeSheet.getRange("AD2").formulas = [["=IF(AC2>=75,\"Critical\",IF(AC2>=50,\"High\",IF(AC2>=25,\"Medium\",\"Low\")))"]];
nodeSheet.getRange(`AD2:AD${nodeEnd}`).fillDown();
nodeSheet.getRange(`AC2:AC${nodeEnd}`).format.numberFormat = "0";
nodeSheet.getRange(`AC2:AC${nodeEnd}`).conditionalFormats.add("colorScale", {
  criteria: [
    { type: "lowestValue", color: COLORS.greenLight },
    { type: "percentile", value: 50, color: COLORS.amberLight },
    { type: "highestValue", color: COLORS.redLight },
  ],
});
nodeSheet.getRange(`AD2:AD${nodeEnd}`).conditionalFormats.add("containsText", { text: "Critical", format: { fill: COLORS.redLight, font: { bold: true, color: COLORS.red } } });
nodeSheet.getRange(`AD2:AD${nodeEnd}`).conditionalFormats.add("containsText", { text: "High", format: { fill: COLORS.amberLight, font: { bold: true, color: COLORS.amber } } });
nodeSheet.getRange(`AD2:AD${nodeEnd}`).conditionalFormats.add("containsText", { text: "Low", format: { fill: COLORS.greenLight, font: { bold: true, color: COLORS.green } } });

const internalInfo = addDataSheet(workbook, {
  name: "Internal Sources",
  tableName: "InternalSourcesTable",
  rows: internalSources,
  freezeColumns: 2,
  columns: [
    { header: "Source ID", value: "source_id", width: 12 },
    { header: "Internal Paper", value: "title", width: 48, wrap: true },
    { header: "Version", value: "version", width: 12 },
    { header: "Date", value: "date", width: 12 },
    { header: "Status", value: "status", width: 24, wrap: true },
    { header: "Evidence Class", value: "evidence_class", width: 38, wrap: true },
    { header: "Origin", value: "origin", width: 24, wrap: true },
    { header: "Available", value: (row) => row.available ? "Yes" : "No", width: 10 },
    { header: "Extraction Status", value: "extraction_status", width: 16 },
    { header: "Passages", value: "passage_count", width: 10 },
    { header: "Inherited Refs", value: "inherited_reference_count", width: 12 },
    { header: "Canonical Path", value: "path", width: 72, wrap: true },
    { header: "SHA-256", value: "sha256", width: 40 },
    { header: "Lineage / Notes", value: (row) => [row.source_state, row.lineage].filter(Boolean).join(" · "), width: 48, wrap: true },
  ],
});
internalInfo.sheet.getRange(`H2:H${internalInfo.endRow}`).conditionalFormats.add("containsText", { text: "No", format: { fill: COLORS.redLight, font: { bold: true, color: COLORS.red } } });

addDataSheet(workbook, {
  name: "Claim Passages",
  tableName: "ClaimPassagesTable",
  rows: mappings,
  freezeColumns: 3,
  columns: [
    { header: "Mapping ID", value: "mapping_id", width: 18 },
    { header: "Node ID", value: "node_id", width: 11 },
    { header: "Claim / Node", value: "claim_title", width: 40, wrap: true },
    { header: "Internal Source", value: "source_id", width: 12 },
    { header: "Passage ID", value: "passage_id", width: 22 },
    { header: "Section", value: "section", width: 30, wrap: true },
    { header: "Exact Locator", value: "locator", width: 24, wrap: true },
    { header: "Candidate Strength", value: "candidate_strength", width: 22, wrap: true },
    { header: "BM25 Score", value: "bm25_score", width: 11, numberFormat: "0.0000" },
    { header: "Relative Score", value: "relative_score", width: 11, numberFormat: "0.0000" },
    { header: "Title Coverage", value: "title_token_coverage", width: 11, numberFormat: "0.0000" },
    { header: "Exact Phrase", value: "exact_title_phrase", width: 10 },
    { header: "Legacy Prior", value: "legacy_source_prior", width: 10 },
    { header: "Citation Markers", value: (row) => row.citation_markers, width: 28, wrap: true },
    { header: "Resolved Internal Reference IDs", value: (row) => row.resolved_internal_reference_ids, width: 36, wrap: true },
    { header: "Passage Text", value: "passage_text", width: 90, wrap: true },
    { header: "Review Status", value: "review_status", width: 42, wrap: true },
    { header: "Claim Boundary", value: "claim_boundary", width: 42, wrap: true },
  ],
});

addDataSheet(workbook, {
  name: "Inherited Refs",
  tableName: "InheritedReferencesTable",
  rows: inheritedRefs,
  freezeColumns: 2,
  columns: [
    { header: "Internal Reference ID", value: "internal_reference_id", width: 24 },
    { header: "Citing Internal Source", value: "citing_source_id", width: 14 },
    { header: "Raw Citation Pulled Through", value: "raw_citation", width: 90, wrap: true },
    { header: "Year", value: "year", width: 9 },
    { header: "DOI", value: "doi", width: 34 },
    { header: "URL", value: "url", width: 54, wrap: true },
    { header: "Extraction Method", value: "extraction_method", width: 26, wrap: true },
    { header: "Verification State", value: "verification_status", width: 40, wrap: true },
    { header: "Sequence", value: "reference_sequence", width: 10 },
  ],
});

addDataSheet(workbook, {
  name: "External Sources",
  tableName: "ExternalSourcesTable",
  rows: externalSources,
  freezeColumns: 2,
  columns: [
    { header: "External Source ID", value: "external_source_id", width: 38 },
    { header: "Title", value: "title", width: 60, wrap: true },
    { header: "Authors", value: "authors", width: 48, wrap: true },
    { header: "Year", value: "publication_year", width: 9 },
    { header: "Date", value: "publication_date", width: 13 },
    { header: "Type", value: "work_type", width: 18 },
    { header: "Venue", value: "venue", width: 32, wrap: true },
    { header: "DOI", value: "doi", width: 34 },
    { header: "Landing Page", value: "landing_page_url", width: 58, wrap: true },
    { header: "OpenAlex ID", value: "openalex_id", width: 34 },
    { header: "Cited By", value: "cited_by_count", width: 10 },
    { header: "Open Access", value: "open_access", width: 10 },
    { header: "Retracted", value: "is_retracted", width: 10 },
    { header: "Topics", value: "topics", width: 42, wrap: true },
    { header: "Metadata Verification", value: "metadata_verification", width: 40, wrap: true },
    { header: "Discovery Path", value: "discovery_path", width: 42, wrap: true },
    { header: "Appraisal", value: "appraisal_status", width: 16 },
    { header: "Warrant", value: "warrant_status", width: 14 },
  ],
});

const readingRows = edges.map((edge) => {
  const source = externalById.get(edge.external_source_id) || {};
  const node = nodeById.get(edge.node_id) || {};
  return { ...edge, claim_title: node.title || "", review_stream: node.review_stream || "", priority_tier: node.priority_tier || "", source_title: source.title || "", authors: source.authors || "", year: source.publication_year || "", doi: source.doi || "", url: source.landing_page_url || "", metadata_verification: source.metadata_verification || "" };
});

addDataSheet(workbook, {
  name: "Reading List",
  tableName: "ReadingListTable",
  rows: readingRows,
  freezeColumns: 3,
  columns: [
    { header: "Edge ID", value: "edge_id", width: 16 },
    { header: "Node ID", value: "node_id", width: 11 },
    { header: "Claim / Node", value: "claim_title", width: 40, wrap: true },
    { header: "Review Stream", value: "review_stream", width: 24, wrap: true },
    { header: "Priority", value: "priority_tier", width: 19, wrap: true },
    { header: "External Source ID", value: "external_source_id", width: 36 },
    { header: "External Source", value: "source_title", width: 58, wrap: true },
    { header: "Authors", value: "authors", width: 44, wrap: true },
    { header: "Year", value: "year", width: 9 },
    { header: "DOI", value: "doi", width: 32 },
    { header: "URL", value: "url", width: 56, wrap: true },
    { header: "Relationship Path", value: "relationship_path", width: 30, wrap: true },
    { header: "Internal Source", value: "internal_source_id", width: 13 },
    { header: "Passage ID", value: "passage_id", width: 22 },
    { header: "Inherited Reference ID", value: "inherited_reference_id", width: 25 },
    { header: "Candidate Role", value: "source_role", width: 34, wrap: true },
    { header: "Polarity", value: "polarity", width: 28, wrap: true },
    { header: "Candidate Score", value: "candidate_score", width: 12, numberFormat: "0.0000" },
    { header: "Metadata Verification", value: "metadata_verification", width: 38, wrap: true },
    { header: "Appraisal", value: "appraisal_status", width: 16 },
    { header: "Warrant", value: "warrant_status", width: 14 },
    { header: "Review Status", value: "review_status", width: 46, wrap: true },
  ],
});

const reviewRows = readingRows.map((row) => ({
  ...row,
  include_in_review: "Unreviewed",
  primary_content_read: "No",
  claim_fit: "Unassessed",
  methods_fit: "Unassessed",
  scope_fit: "Unassessed",
  evidence_class: "Unclassified",
  appraisal_status_editable: "Not appraised",
  warrant_decision: "NO_WARRANT",
  reviewer_notes: "",
}));

const reviewInfo = addDataSheet(workbook, {
  name: "Review Queue",
  tableName: "ReviewQueueTable",
  rows: reviewRows,
  freezeColumns: 3,
  tableStyle: "TableStyleMedium4",
  columns: [
    { header: "Edge ID", value: "edge_id", width: 16 },
    { header: "Node ID", value: "node_id", width: 11 },
    { header: "Claim / Node", value: "claim_title", width: 38, wrap: true },
    { header: "Review Stream", value: "review_stream", width: 23, wrap: true },
    { header: "Priority", value: "priority_tier", width: 18, wrap: true },
    { header: "External Source ID", value: "external_source_id", width: 34 },
    { header: "Source Title", value: "source_title", width: 54, wrap: true },
    { header: "Authors", value: "authors", width: 42, wrap: true },
    { header: "Year", value: "year", width: 9 },
    { header: "DOI", value: "doi", width: 31 },
    { header: "URL", value: "url", width: 52, wrap: true },
    { header: "Relationship Path", value: "relationship_path", width: 28, wrap: true },
    { header: "Internal Source", value: "internal_source_id", width: 13 },
    { header: "Passage ID", value: "passage_id", width: 22 },
    { header: "Inherited Ref ID", value: "inherited_reference_id", width: 24 },
    { header: "Candidate Role", value: "source_role", width: 32, wrap: true },
    { header: "Polarity", value: "polarity", width: 26, wrap: true },
    { header: "Candidate Score", value: "candidate_score", width: 12, numberFormat: "0.0000" },
    { header: "Include?", value: "include_in_review", width: 14 },
    { header: "Primary Content Read?", value: "primary_content_read", width: 17 },
    { header: "Claim Fit", value: "claim_fit", width: 13 },
    { header: "Methods Fit", value: "methods_fit", width: 13 },
    { header: "Scope Fit", value: "scope_fit", width: 13 },
    { header: "Evidence Class", value: "evidence_class", width: 17 },
    { header: "Appraisal Status", value: "appraisal_status_editable", width: 17 },
    { header: "Warrant Decision", value: "warrant_decision", width: 20 },
    { header: "Reviewer Notes", value: "reviewer_notes", width: 58, wrap: true },
  ],
});
const reviewEnd = reviewInfo.endRow;
const reviewSheet = reviewInfo.sheet;
reviewSheet.getRange(`S2:AA${reviewEnd}`).format.fill = "#FFFBEA";
reviewSheet.getRange(`S2:S${reviewEnd}`).dataValidation = { rule: { type: "list", values: ["Unreviewed", "Include", "Exclude", "Hold"] } };
reviewSheet.getRange(`T2:T${reviewEnd}`).dataValidation = { rule: { type: "list", values: ["No", "Partial", "Yes"] } };
for (const col of ["U", "V", "W"]) {
  reviewSheet.getRange(`${col}2:${col}${reviewEnd}`).dataValidation = { rule: { type: "list", values: ["Unassessed", "Strong", "Moderate", "Weak", "No fit"] } };
}
reviewSheet.getRange(`X2:X${reviewEnd}`).dataValidation = { rule: { type: "list", values: ["Unclassified", "Formal", "Empirical", "Methodological", "Review", "Theoretical", "Critical", "Standard"] } };
reviewSheet.getRange(`Y2:Y${reviewEnd}`).dataValidation = { rule: { type: "list", values: ["Not appraised", "In progress", "Appraised", "Rejected"] } };
reviewSheet.getRange(`Z2:Z${reviewEnd}`).dataValidation = { rule: { type: "list", values: ["NO_WARRANT", "WARRANT_CANDIDATE", "SUPPORTED", "CONTRADICTED", "MIXED", "OUT_OF_SCOPE"] } };
reviewSheet.getRange(`Z2:Z${reviewEnd}`).conditionalFormats.add("containsText", { text: "NO_WARRANT", format: { fill: COLORS.redLight, font: { bold: true, color: COLORS.red } } });

const protocol = workbook.worksheets.add("Protocol");
protocol.showGridLines = false;
protocol.getRange("A1:H2").merge();
protocol.getRange("A1").values = [["Epistemic Array Review Protocol"]];
protocol.getRange("A1:H2").format = { fill: COLORS.navy, font: { name: "Aptos Display", size: 22, bold: true, color: COLORS.white }, verticalAlignment: "center" };
protocol.getRange("A4:H4").merge();
protocol.getRange("A4").values = [["Purpose"]];
protocol.getRange("A5:H7").merge();
protocol.getRange("A5").values = [["This workbook seeds each claim-graph node from Zac's internal papers and their inherited citations, then adds an external reading queue. It is an auditable research substrate—not a completed literature review and not evidence that any claim is true."]];
protocol.getRange("A9:C9").values = [["Relationship path", "Meaning", "Review implication"]];
protocol.getRange("A10:C12").values = [
  ["Direct passage citation", "A mapped internal passage carries a citation marker resolved to an external record.", "Verify the exact citation and appraise primary content."],
  ["Paper-level inherited bibliography", "The mapped internal paper cites the source, but the exact passage marker is not resolved.", "Confirm the source is actually relevant to the node."],
  ["Node-level external discovery", "Crossref returned a candidate from node vocabulary.", "Treat as a search lead; generic terms can be noisy."],
];
protocol.getRange("A14:H14").merge();
protocol.getRange("A14").values = [["Required node-by-node process"]];
protocol.getRange("A15:H20").values = [
  ["1", "Confirm the internal passage expresses the node claim; reject lexical false matches.", "", "", "", "", "", ""],
  ["2", "Resolve the passage citation marker to the exact internal bibliography entry.", "", "", "", "", "", ""],
  ["3", "Verify title, authors, year, DOI/URL and obtain the primary external source.", "", "", "", "", "", ""],
  ["4", "Read and record evidence class, methods, scope, assumptions, limitations, and polarity.", "", "", "", "", "", ""],
  ["5", "Add method and rival/falsification sources where required; preserve disagreement and negative results.", "", "", "", "", "", ""],
  ["6", "Promote from NO_WARRANT only after a typed warrant is justified, then recalculate brittleness.", "", "", "", "", "", ""],
];
for (let row = 15; row <= 20; row += 1) protocol.getRange(`B${row}:H${row}`).merge();
protocol.getRange("A22:H22").merge();
protocol.getRange("A22").values = [["Brittleness score (0–100 evidence-chain incompleteness)"]];
protocol.getRange("A23:H27").merge();
protocol.getRange("A23").values = [["Points: absent exact/strong internal grounding 25; unresolved passage citations 25; no direct external binding 15; no method candidate 10; no rival/limitation candidate 10; low role diversity 5; thin candidate volume 5; discovery-only provenance 5. The score does not measure truth. Every edge remains behind the primary-content appraisal gate."]];
protocol.getRange("A29:H31").merge();
protocol.getRange("A29").values = [["Known missing internal sources: SRC-014 — Distributed Perception Architecture v0.2; SRC-019 — Neural Observatory BCI instrumentation materials. They remain explicit corpus gaps and were not fabricated."]];
for (const rangeAddress of ["A4:H4", "A14:H14", "A22:H22"]) {
  protocol.getRange(rangeAddress).format = { fill: COLORS.teal, font: { name: "Aptos Display", size: 12, bold: true, color: COLORS.white }, verticalAlignment: "center" };
}
protocol.getRange("A5:H31").format = { font: { name: "Aptos", size: 11, color: COLORS.navy2 }, wrapText: true, verticalAlignment: "top", borders: { preset: "all", style: "thin", color: COLORS.border } };
protocol.getRange("A9:C9").format = { fill: COLORS.navy2, font: { bold: true, color: COLORS.white }, wrapText: true };
protocol.getRange("A9:C12").format.columnWidth = 32;
protocol.getRange("A1:H31").format.rowHeight = 24;
protocol.getRange("A5:H7").format.rowHeight = 38;
protocol.getRange("A10:H12").format.rowHeight = 42;
protocol.getRange("A23:H27").format.rowHeight = 32;
protocol.getRange("A29:H31").format = { fill: COLORS.redLight, font: { bold: true, color: COLORS.red }, wrapText: true, verticalAlignment: "center", borders: { preset: "all", style: "thin", color: COLORS.red } };
protocol.getRange("A1:H31").format.columnWidth = 16;
protocol.getRange("A1:A31").format.columnWidth = 24;
protocol.getRange("B1:B31").format.columnWidth = 44;
protocol.getRange("C1:C31").format.columnWidth = 44;
for (const rangeAddress of ["A4:H4", "A14:H14", "A22:H22"]) {
  protocol.getRange(rangeAddress).format = { fill: COLORS.teal, font: { name: "Aptos Display", size: 12, bold: true, color: COLORS.white }, verticalAlignment: "center" };
}

const lists = workbook.worksheets.add("Lists");
lists.getRange("A1:H9").values = [
  ["Include?", "Primary Read?", "Fit", "Evidence Class", "Appraisal", "Warrant", "Brittleness Band", "Relationship Path"],
  ["Unreviewed", "No", "Unassessed", "Unclassified", "Not appraised", "NO_WARRANT", "Critical", "direct passage citation"],
  ["Include", "Partial", "Strong", "Formal", "In progress", "WARRANT_CANDIDATE", "High", "paper-level inherited bibliography"],
  ["Exclude", "Yes", "Moderate", "Empirical", "Appraised", "SUPPORTED", "Medium", "node-level external discovery"],
  ["Hold", "", "Weak", "Methodological", "Rejected", "CONTRADICTED", "Low", ""],
  ["", "", "No fit", "Review", "", "MIXED", "", ""],
  ["", "", "", "Theoretical", "", "OUT_OF_SCOPE", "", ""],
  ["", "", "", "Critical", "", "", "", ""],
  ["", "", "", "Standard", "", "", "", ""],
];
lists.getRange("A1:H1").format = { fill: COLORS.navy, font: { bold: true, color: COLORS.white }, wrapText: true };
lists.getRange("A1:H9").format.borders = { preset: "all", style: "thin", color: COLORS.border };
lists.getRange("A:H").format.columnWidth = 24;
lists.freezePanes.freezeRows(1);

// Dashboard last so formulas point to established sheets.
dashboard.showGridLines = false;
dashboard.getRange("A1:P2").merge();
dashboard.getRange("A1").values = [["Epistemic Array Evidence Seed v0.2"]];
dashboard.getRange("A1:P2").format = { fill: COLORS.navy, font: { name: "Aptos Display", size: 24, bold: true, color: COLORS.white }, verticalAlignment: "center" };
dashboard.getRange("A3:P3").merge();
dashboard.getRange("A3").values = [["Internal claim passages → inherited citations → external reading candidates → primary-content appraisal"]];
dashboard.getRange("A3:P3").format = { fill: COLORS.teal, font: { name: "Aptos", size: 11, bold: true, color: COLORS.white }, verticalAlignment: "center" };

function card(labelRange, valueRange, label, formula, fill = COLORS.blueLight) {
  dashboard.getRange(labelRange).merge();
  dashboard.getRange(valueRange).merge();
  dashboard.getRange(labelRange.split(":")[0]).values = [[label]];
  dashboard.getRange(valueRange.split(":")[0]).formulas = [[formula]];
  dashboard.getRange(labelRange).format = { fill: COLORS.navy2, font: { size: 9, bold: true, color: COLORS.white }, horizontalAlignment: "center", verticalAlignment: "center", wrapText: true };
  dashboard.getRange(valueRange).format = { fill, font: { name: "Aptos Display", size: 21, bold: true, color: COLORS.navy }, horizontalAlignment: "center", verticalAlignment: "center", borders: { preset: "outside", style: "thin", color: COLORS.border } };
}

card("A5:B5", "A6:B7", "CLAIM-GRAPH NODES", `=COUNTA('Node Brittleness'!$A$2:$A$${nodeEnd})`);
card("C5:D5", "C6:D7", "INTERNAL SOURCES", `=COUNTA('Internal Sources'!$A$2:$A$${internalInfo.endRow})`);
card("E5:F5", "E6:F7", "AVAILABLE INTERNAL", `=COUNTIF('Internal Sources'!$H$2:$H$${internalInfo.endRow},\"Yes\")`, COLORS.greenLight);
card("G5:H5", "G6:H7", "CLAIM–PASSAGE MAPS", `=COUNTA('Claim Passages'!$A$2:$A$${mappings.length + 1})`);
card("A9:B9", "A10:B11", "INHERITED REFS", `=COUNTA('Inherited Refs'!$A$2:$A$${inheritedRefs.length + 1})`);
card("C9:D9", "C10:D11", "EXTERNAL SOURCES", `=COUNTA('External Sources'!$A$2:$A$${externalSources.length + 1})`);
card("E9:F9", "E10:F11", "READING EDGES", `=COUNTA('Reading List'!$A$2:$A$${edges.length + 1})`);
card("G9:H9", "G10:H11", "APPRAISED / WARRANTED", `=COUNTIF('Review Queue'!$Y$2:$Y$${reviewEnd},\"Appraised\")`, COLORS.redLight);
dashboard.getRange("A13:H16").merge();
dashboard.getRange("A13").values = [["Claim boundary: this is a comprehensive evidence seed and review queue, not a completed literature review. Every external edge begins at NO_WARRANT. Brittleness identifies incomplete evidence chains; it does not label claims true or false."]];
dashboard.getRange("A13:H16").format = { fill: COLORS.amberLight, font: { size: 11, bold: true, color: COLORS.amber }, wrapText: true, verticalAlignment: "center", borders: { preset: "outside", style: "medium", color: COLORS.amber } };
dashboard.getRange("A18:H18").merge();
dashboard.getRange("A18").values = [["Start in Node Brittleness, open the strongest internal passage, then work the corresponding Review Queue rows."]];
dashboard.getRange("A18:H18").format = { fill: COLORS.tealLight, font: { size: 11, bold: true, color: COLORS.teal }, wrapText: true };

dashboard.getRange("J4:K8").values = [["Brittleness Band", "Nodes"], ["Critical", ""], ["High", ""], ["Medium", ""], ["Low", ""]];
for (let row = 5; row <= 8; row += 1) dashboard.getRange(`K${row}`).formulas = [[`=COUNTIF('Node Brittleness'!$AD$2:$AD$${nodeEnd},J${row})`]];
dashboard.getRange("J4:K4").format = { fill: COLORS.navy2, font: { bold: true, color: COLORS.white } };
dashboard.getRange("J4:K8").format.borders = { preset: "all", style: "thin", color: COLORS.border };
const bandChart = dashboard.charts.add("bar", dashboard.getRange("J4:K8"));
bandChart.title = "Evidence-chain brittleness by node";
bandChart.hasLegend = false;
bandChart.xAxis = { axisType: "textAxis" };
bandChart.yAxis = { numberFormatCode: "0" };
bandChart.setPosition("J10", "P25");
dashboard.getRange("J27:P30").merge();
dashboard.getRange("J27").values = [["Current appraisal gate: 0 primary external sources appraised; 0 evidence edges warranted. The Review Queue is intentionally editable while the source and provenance sheets remain stable reference layers."]];
dashboard.getRange("J27:P30").format = { fill: COLORS.redLight, font: { bold: true, color: COLORS.red }, wrapText: true, verticalAlignment: "center", borders: { preset: "outside", style: "thin", color: COLORS.red } };
dashboard.getRange("A1:P30").format.font.name = "Aptos";
dashboard.getRange("A1:P30").format.columnWidth = 13;
dashboard.getRange("A1:P30").format.rowHeight = 22;
dashboard.getRange("A1:P2").format.rowHeight = 32;
dashboard.freezePanes.freezeRows(3);

await fs.mkdir(PREVIEW, { recursive: true });
const overview = await workbook.inspect({ kind: "workbook,sheet,table", maxChars: 9000, tableMaxRows: 3, tableMaxCols: 6, tableMaxCellChars: 60 });
await fs.writeFile(path.join(PREVIEW, "workbook-inspect.ndjson"), overview.ndjson || String(overview), "utf8");
const formulaInspect = await workbook.inspect({ kind: "formula", sheetId: "Node Brittleness", range: "U1:AD12", maxChars: 6000, options: { maxResults: 120 } });
await fs.writeFile(path.join(PREVIEW, "formula-inspect.ndjson"), formulaInspect.ndjson || String(formulaInspect), "utf8");
const dashboardPreview = await workbook.render({ sheetName: "Dashboard", autoCrop: "all", scale: 1, format: "png" });
await fs.writeFile(path.join(PREVIEW, "dashboard.png"), new Uint8Array(await dashboardPreview.arrayBuffer()));
const protocolPreview = await workbook.render({ sheetName: "Protocol", autoCrop: "all", scale: 0.9, format: "png" });
await fs.writeFile(path.join(PREVIEW, "protocol.png"), new Uint8Array(await protocolPreview.arrayBuffer()));

const output = await SpreadsheetFile.exportXlsx(workbook);
await output.save(OUTPUT_FILE);
console.log(JSON.stringify({ output: OUTPUT_FILE, sheets: 10, nodes: brittle.length, mappings: mappings.length, externalSources: externalSources.length, readingEdges: edges.length }, null, 2));

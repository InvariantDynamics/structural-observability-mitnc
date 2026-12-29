import fs from "node:fs/promises";
import path from "node:path";
import { FileBlob, SpreadsheetFile } from "@oai/artifact-tool";

const ROOT = process.env.EA_ROOT || process.cwd();
const MONOGRAPH = path.join(ROOT, "projects/structural-observability-theory/research-monograph");
const OUT = process.env.EA_OUT || path.join(MONOGRAPH, "epistemic-array-evidence-seed-v0.6/artifacts");
const BASE_WORKBOOK = process.env.EA_BASE_WORKBOOK || path.join(MONOGRAPH, "epistemic-array-evidence-seed-v0.5/artifacts/epistemic-array-evidence-seed-v0.5.xlsx");
const OUTPUT_FILE = process.env.EA_WORKBOOK || path.join(ROOT, "outputs/01a0218e-3f3a-7431-9e68-9b3894c0240f/epistemic-array-evidence-seed-v0.6.xlsx");
const PREVIEW = process.env.EA_PREVIEW || path.join(ROOT, "work/epistemic-array-evidence-seed-v0.6/previews");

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
  border: "#CBD2D9",
  white: "#FFFFFF",
};

function parseJsonl(text) {
  return text.split(/\r?\n/).filter((line) => line.trim()).map((line) => JSON.parse(line));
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
  const existing = workbook.worksheets.items.find((item) => item.name === config.name);
  if (existing) throw new Error(`sheet already exists: ${config.name}`);
  const sheet = workbook.worksheets.add(config.name);
  sheet.showGridLines = false;
  const headers = config.columns.map((column) => column.header);
  const rows = config.rows.map((row) => config.columns.map((column) => normalizeCell(typeof column.value === "function" ? column.value(row) : row[column.value])));
  const endCol = columnName(headers.length - 1);
  const endRow = rows.length + 1;
  sheet.getRange(`A1:${endCol}${endRow}`).values = [headers, ...rows];
  sheet.getRange(`A1:${endCol}${endRow}`).format = {
    font: { name: "Aptos", size: 9, color: COLORS.navy2 },
    verticalAlignment: "top",
    borders: { preset: "all", style: "thin", color: COLORS.border },
  };
  sheet.getRange(`A1:${endCol}1`).format = {
    fill: COLORS.navy,
    font: { name: "Aptos Display", size: 10, bold: true, color: COLORS.white },
    verticalAlignment: "center",
    wrapText: true,
    borders: { preset: "all", style: "thin", color: COLORS.navy2 },
  };
  sheet.getRange(`A1:${endCol}1`).format.rowHeight = 34;
  config.columns.forEach((column, index) => {
    const letter = columnName(index);
    const range = sheet.getRange(`${letter}1:${letter}${endRow}`);
    range.format.columnWidth = column.width || 14;
    if (column.wrap) range.format.wrapText = true;
    if (column.numberFormat) range.format.numberFormat = column.numberFormat;
  });
  sheet.freezePanes.freezeRows(1);
  if (config.freezeColumns) sheet.freezePanes.freezeColumns(config.freezeColumns);
  const table = sheet.tables.add(`A1:${endCol}${endRow}`, true, config.tableName);
  table.style = config.tableStyle || "TableStyleMedium2";
  table.showFilterButton = true;
  return { sheet, endRow, endCol };
}

const [
  brittleness,
  rerank,
  routing,
  internalAnchors,
  externalSources,
  sourceAppraisals,
  roleCoverage,
  readingList,
  typedEdges,
  edgeWarrants,
  claimStatus,
  nodeStatus,
  brittleOverlay,
  boundaries,
  deferredNoEdge,
] = await Promise.all([
  loadJsonl("node-brittleness.jsonl"),
  loadJsonl("critical-band-rerank-v0.6.jsonl"),
  loadJsonl("critical-band-routing-v0.6.jsonl"),
  loadJsonl("mof123-selected-internal-anchors.jsonl"),
  loadJsonl("mof123-discovered-source-registry.jsonl"),
  loadJsonl("mof123-full-text-source-appraisals.jsonl"),
  loadJsonl("mof123-role-coverage.jsonl"),
  loadJsonl("mof123-reading-list.jsonl"),
  loadJsonl("mof123-typed-source-edges.jsonl"),
  loadJsonl("mof123-edge-warrants.jsonl"),
  loadJsonl("mof123-claim-warrant-status.jsonl"),
  loadJsonl("mof123-node-warrant-status.jsonl"),
  loadJsonl("mof123-node-brittleness-overlay.jsonl"),
  loadJsonl("mof123-non-positive-boundary-status.jsonl"),
  loadJsonl("mof123-deferred-no-edge-readback.jsonl"),
]);
const seedState = JSON.parse(await fs.readFile(path.join(OUT, "seed-state-v0.6.json"), "utf8"));
const workbook = await SpreadsheetFile.importXlsx(await FileBlob.load(BASE_WORKBOOK));

const appraisalBySource = new Map();
for (const appraisal of sourceAppraisals) {
  if (!appraisalBySource.has(appraisal.source_id)) appraisalBySource.set(appraisal.source_id, []);
  appraisalBySource.get(appraisal.source_id).push(appraisal);
}
const rolesBySource = new Map();
for (const coverage of roleCoverage) {
  for (const sourceId of coverage.source_ids || []) {
    if (!rolesBySource.has(sourceId)) rolesBySource.set(sourceId, []);
    rolesBySource.get(sourceId).push(`${coverage.node_id}: ${coverage.role}`);
  }
}
const edgeById = new Map(typedEdges.map((row) => [row.edge_id, row]));
const claimById = new Map(claimStatus.map((row) => [row.claim_id, row]));
const overlayByNode = new Map(brittleOverlay.map((row) => [row.node_id, row]));
const nodeById = new Map(nodeStatus.map((row) => [row.node_id, row]));

const overviewRows = [
  ["Selected nodes", "MOF-1; MOF-2; MOF-3"],
  ["Selected internal anchors", internalAnchors.length],
  ["External source records", externalSources.length],
  ["Reading-list records", readingList.length],
  ["Typed external relations", typedEdges.length],
  ["Exact relation warrants", edgeWarrants.length],
  ["Positive bounded relation warrants", edgeWarrants.filter((row) => row.positive_support_counting === true).length],
  ["Non-positive boundary warrants", edgeWarrants.filter((row) => row.positive_support_counting === false).length],
  ["Bounded standalone claim warrants", claimStatus.filter((row) => row.claim_warrant_granted === true).length],
  ["Withheld standalone claim warrants", claimStatus.filter((row) => row.claim_warrant_granted === false).length],
  ["Whole-node warrants", "0 — all three WITHHELD"],
  ["MOF-1 score", "90 Critical → 50 High"],
  ["MOF-2 score", "75 Critical → 25 Medium"],
  ["MOF-3 score", "97 Critical → 25 Medium"],
  ["Deferred no-edge sources", `${deferredNoEdge.length} — reading-list-only and warrant-ineligible`],
  ["Fault status", seedState.fault_status],
  ["Next gate", seedState.next_gate],
  ["Authority boundary", "Claim-level, source-specific integration only; no node authority, scientific validation, fault closure, publication authority, commit, or push."],
];
const overview = addDataSheet(workbook, {
  name: "MOF Overview",
  tableName: "MOFOverviewTable",
  rows: overviewRows.map(([field, value]) => ({ field, value })),
  columns: [
    { header: "Field", value: "field", width: 32 },
    { header: "Value", value: "value", width: 94, wrap: true },
  ],
});
overview.sheet.getRange(`A2:A${overview.endRow}`).format.font.bold = true;
overview.sheet.getRange("B12:B14").format = { fill: COLORS.tealLight, font: { bold: true, color: COLORS.teal } };
overview.sheet.getRange("B10:B11").format = { fill: COLORS.redLight, font: { bold: true, color: COLORS.red } };

addDataSheet(workbook, {
  name: "MOF Internal",
  tableName: "MOFInternalTable",
  rows: internalAnchors,
  freezeColumns: 3,
  columns: [
    { header: "Anchor ID", value: "anchor_id", width: 26 },
    { header: "Node", value: "node_id", width: 10 },
    { header: "Source", value: "source_id", width: 12 },
    { header: "Passage", value: "passage_id", width: 22 },
    { header: "Section", value: "section", width: 22 },
    { header: "Locator", value: "locator", width: 14 },
    { header: "Fit Class", value: "fit_class", width: 30, wrap: true },
    { header: "Anchor Role", value: "anchor_role", width: 34, wrap: true },
    { header: "Passage Text", value: "passage_text", width: 88, wrap: true },
    { header: "Claim Boundary", value: "claim_boundary", width: 70, wrap: true },
    { header: "Citation Pullthrough", value: "citation_pullthrough_status", width: 34, wrap: true },
    { header: "Warrant Status", value: "warrant_status", width: 20 },
  ],
});

const sourceRows = externalSources.map((source) => {
  const appraisals = appraisalBySource.get(source.source_id) || [];
  return {
    ...source,
    roles: rolesBySource.get(source.source_id) || [],
    fit: appraisals.map((row) => row.claim_fit),
    limitations: appraisals.map((row) => row.limitation),
    decisions: appraisals.map((row) => row.decision),
  };
});
addDataSheet(workbook, {
  name: "MOF Sources",
  tableName: "MOFSourcesTable",
  rows: sourceRows,
  freezeColumns: 2,
  columns: [
    { header: "Source ID", value: "source_id", width: 31 },
    { header: "Node(s)", value: "nodes", width: 16 },
    { header: "Title", value: "title", width: 48, wrap: true },
    { header: "Authors", value: "authors", width: 38, wrap: true },
    { header: "Year", value: "year", width: 10, numberFormat: "0" },
    { header: "Venue", value: "venue", width: 34, wrap: true },
    { header: "DOI", value: "doi", width: 27 },
    { header: "Roles", value: "roles", width: 42, wrap: true },
    { header: "Appraised Claim Fit", value: "fit", width: 70, wrap: true },
    { header: "Limitations", value: "limitations", width: 72, wrap: true },
    { header: "Appraisal Decision", value: "decisions", width: 40, wrap: true },
    { header: "Reading Priority", value: "reading_priority", width: 16 },
    { header: "Landing Page", value: "landing_page_url", width: 44, wrap: true },
    { header: "Full Text SHA-256", value: "full_text_sha256", width: 68 },
  ],
});

addDataSheet(workbook, {
  name: "MOF Reading",
  tableName: "MOFReadingTable",
  rows: readingList,
  freezeColumns: 2,
  columns: [
    { header: "Node", value: "node_id", width: 10 },
    { header: "Source ID", value: "source_id", width: 31 },
    { header: "Priority", value: "priority", width: 14 },
    { header: "Fit Class", value: "fit_class", width: 46, wrap: true },
    { header: "Route", value: "route", width: 50, wrap: true },
    { header: "Warrant Status", value: "warrant_status", width: 24 },
  ],
});

const relationRows = edgeWarrants.map((warrant) => ({ warrant, edge: edgeById.get(warrant.edge_id) || {} }));
const relations = addDataSheet(workbook, {
  name: "MOF Relations",
  tableName: "MOFRelationsTable",
  rows: relationRows,
  freezeColumns: 3,
  columns: [
    { header: "Warrant ID", value: (row) => row.warrant.warrant_id, width: 30 },
    { header: "Edge ID", value: (row) => row.warrant.edge_id, width: 27 },
    { header: "Node", value: (row) => row.warrant.node_id, width: 10 },
    { header: "Claim Fragment", value: (row) => row.warrant.claim_fragment_id, width: 22 },
    { header: "External Source", value: (row) => row.warrant.external_source_id, width: 34 },
    { header: "Relation Type", value: (row) => row.warrant.relation_type, width: 36, wrap: true },
    { header: "Polarity", value: (row) => row.warrant.polarity, width: 20 },
    { header: "Warrant Class", value: (row) => row.warrant.warrant_class, width: 34 },
    { header: "Positive Support", value: (row) => row.warrant.positive_support_counting, width: 16 },
    { header: "Exact Internal Claim", value: (row) => row.warrant.exact_internal_claim, width: 78, wrap: true },
    { header: "Warrant Scope", value: (row) => row.warrant.warrant_scope, width: 80, wrap: true },
    { header: "Scope Statement", value: (row) => row.warrant.scope_statement, width: 76, wrap: true },
    { header: "Limitation", value: (row) => row.warrant.limitation, width: 72, wrap: true },
    { header: "Prohibited Inferences", value: (row) => row.warrant.prohibited_inferences, width: 68, wrap: true },
    { header: "Status", value: (row) => row.warrant.warrant_status, width: 42, wrap: true },
  ],
});
relations.sheet.getRange(`I2:I${relations.endRow}`).format = { fill: COLORS.blueLight, font: { bold: true, color: COLORS.navy } };

const claims = addDataSheet(workbook, {
  name: "MOF Claims",
  tableName: "MOFClaimsTable",
  rows: claimStatus,
  freezeColumns: 3,
  columns: [
    { header: "Claim ID", value: "claim_id", width: 22 },
    { header: "Node", value: "node_id", width: 10 },
    { header: "Claim Warrant ID", value: "claim_warrant_id", width: 30 },
    { header: "Granted", value: "claim_warrant_granted", width: 12 },
    { header: "Decision Status", value: "status", width: 48, wrap: true },
    { header: "Warrant Classes", value: "warrant_classes", width: 36 },
    { header: "Positive Edges", value: "positive_edge_warrant_count", width: 14, numberFormat: "0" },
    { header: "Boundary Edges", value: "boundary_edge_warrant_count", width: 14, numberFormat: "0" },
    { header: "Exact Claim", value: "exact_claim", width: 82, wrap: true },
    { header: "Warrant Scope", value: "warrant_scope", width: 82, wrap: true },
    {
      header: "Source Bindings",
      value: (row) => (row.source_bindings || []).map((binding) =>
        `${binding.external_source_id} | ${binding.source_citation} | limitation: ${binding.limitation}`
      ),
      width: 90,
      wrap: true,
    },
    { header: "Remaining Gap", value: "remaining_gap", width: 76, wrap: true },
    { header: "Prohibited Inferences", value: "prohibited_inferences", width: 70, wrap: true },
    { header: "Node Warrant Changed", value: "node_warrant_changed", width: 20 },
    { header: "Graph Modified", value: "claim_graph_modified", width: 16 },
  ],
});
claims.sheet.getRange(`D2:D${claims.endRow}`).format = { fill: COLORS.tealLight, font: { bold: true, color: COLORS.teal } };

const nodes = addDataSheet(workbook, {
  name: "MOF Node Status",
  tableName: "MOFNodeStatusTable",
  rows: nodeStatus,
  freezeColumns: 2,
  columns: [
    { header: "Node", value: "node_id", width: 10 },
    { header: "Title", value: "node_title", width: 48, wrap: true },
    { header: "Node Warrant Granted", value: "node_warrant_granted", width: 20 },
    { header: "Status", value: "status", width: 60, wrap: true },
    { header: "Granted Claims", value: "standalone_claim_warrant_count", width: 14, numberFormat: "0" },
    { header: "Withheld Claims", value: "standalone_claim_warrant_withheld_count", width: 14, numberFormat: "0" },
    { header: "Noncomposition Boundary", value: "noncomposition_boundary", width: 72, wrap: true },
    { header: "Evidence Stage After", value: "evidence_stage_after", width: 42, wrap: true },
    { header: "Remaining Gap", value: "remaining_gap", width: 88, wrap: true },
    { header: "Graph Modified", value: "claim_graph_modified", width: 16 },
  ],
});
nodes.sheet.getRange(`C2:D${nodes.endRow}`).format = { fill: COLORS.redLight, font: { bold: true, color: COLORS.red } };

const brittleRows = brittleOverlay.map((row) => ({ ...row, node: nodeById.get(row.node_id) || {} }));
const brittle = addDataSheet(workbook, {
  name: "MOF Brittleness",
  tableName: "MOFBrittlenessTable",
  rows: brittleRows,
  freezeColumns: 2,
  columns: [
    { header: "Node", value: "node_id", width: 10 },
    { header: "Overlay ID", value: "overlay_id", width: 34 },
    { header: "Base Score", value: "base_score", width: 12, numberFormat: "0" },
    { header: "Base Band", value: "base_band", width: 14 },
    { header: "Recalculated Score", value: "recalculated_score", width: 18, numberFormat: "0" },
    { header: "Recalculated Band", value: "recalculated_band", width: 18 },
    { header: "Score Change", value: "score_change", width: 14, numberFormat: "+0;-0;0" },
    { header: "Base Components", value: "base_components", width: 72, wrap: true },
    { header: "Recalculated Components", value: "recalculated_components", width: 72, wrap: true },
    { header: "Evidence Inputs", value: "evidence_inputs", width: 70, wrap: true },
    { header: "Anchor Status", value: "anchor_status", width: 48, wrap: true },
    { header: "Recalculation Assumption", value: "recalculation_assumption", width: 92, wrap: true },
    { header: "Node Warrant Granted", value: "node_warrant_granted", width: 20 },
    { header: "Remaining Gap", value: (row) => row.node.remaining_gap, width: 88, wrap: true },
    { header: "Interpretation Boundary", value: "interpretation_boundary", width: 88, wrap: true },
  ],
});
brittle.sheet.getRange(`E2:G${brittle.endRow}`).format = { fill: COLORS.tealLight, font: { bold: true, color: COLORS.teal } };
brittle.sheet.getRange(`M2:M${brittle.endRow}`).format = { fill: COLORS.redLight, font: { bold: true, color: COLORS.red } };

const boundaryRows = boundaries.map((row) => ({ ...row, claim: claimById.get(row.claim_id) || {} }));
const boundarySheet = addDataSheet(workbook, {
  name: "MOF Boundaries",
  tableName: "MOFBoundariesTable",
  rows: boundaryRows,
  columns: [
    { header: "Boundary ID", value: "boundary_status_id", width: 28 },
    { header: "Node", value: "node_id", width: 10 },
    { header: "Claim ID", value: "claim_id", width: 22 },
    { header: "Edge Warrant", value: "edge_warrant_id", width: 30 },
    { header: "Status", value: "status", width: 55, wrap: true },
    { header: "Positive Support", value: "positive_support_counting", width: 17 },
    { header: "Claim Warrant Granted", value: "claim_warrant_granted", width: 22 },
    { header: "Exact Claim", value: (row) => row.claim.exact_claim, width: 86, wrap: true },
    { header: "Remaining Gap", value: (row) => row.claim.remaining_gap, width: 80, wrap: true },
  ],
});
boundarySheet.sheet.getRange(`E2:G${boundarySheet.endRow}`).format = { fill: COLORS.redLight, font: { bold: true, color: COLORS.red } };

for (const nodeId of ["MOF-1", "MOF-2", "MOF-3"]) {
  const node = brittleness.find((row) => row.node_id === nodeId);
  const rowNumber = brittleness.findIndex((row) => row.node_id === nodeId) + 2;
  const values = [
    node.node_id,
    node.title,
    node.family,
    node.claim_type,
    node.evidence_stage,
    node.priority_tier,
    node.review_stream,
    node.internal_candidate_passages,
    node.internal_candidate_sources,
    node.exact_phrase_passages,
    node.strong_semantic_passages,
    node.best_internal_strength,
    node.resolved_internal_reference_count,
    node.direct_external_candidates,
    node.paper_level_inherited_candidates,
    node.external_discovery_candidates,
    node.total_external_candidates,
    node.candidate_role_count,
    node.measurement_method_candidates,
    node.rival_limitation_candidates,
    node.internal_grounding_gap,
    node.citation_resolution_gap,
    node.direct_external_gap,
    node.method_gap,
    node.rival_gap,
    node.role_diversity_gap,
    node.candidate_volume_gap,
    node.inherited_provenance_gap,
  ];
  const nodeSheet = workbook.worksheets.getItem("Node Brittleness");
  nodeSheet.getRange(`A${rowNumber}:AB${rowNumber}`).values = [values];
  nodeSheet.getRange(`AC${rowNumber}`).formulas = [[`=SUM(U${rowNumber}:AB${rowNumber})`]];
  nodeSheet.getRange(`AD${rowNumber}`).formulas = [[`=IF(AC${rowNumber}>=75,"Critical",IF(AC${rowNumber}>=50,"High",IF(AC${rowNumber}>=25,"Medium","Low")))`]];
  nodeSheet.getRange(`AE${rowNumber}:AH${rowNumber}`).values = [[node.appraisal_gate, node.warrant_status, node.recommended_next_action, node.interpretation_boundary]];
  nodeSheet.getRange(`U${rowNumber}:AH${rowNumber}`).format.fill = COLORS.tealLight;
  nodeSheet.getRange(`AF${rowNumber}`).format = { fill: COLORS.redLight, font: { bold: true, color: COLORS.red } };
}

const criticalRows = rerank.filter((row) => row.brittleness_band === "Critical").map((row) => [
  row.critical_rank,
  row.eligible_rank,
  row.node_id,
  row.title,
  row.brittleness_score,
  row.brittleness_band,
  row.priority_tier,
  row.review_stream,
  row.review_state,
  row.prior_review_package,
  row.routing_disposition,
  row.integration_status,
  row.score_interpretation,
]);
const rerankSheet = workbook.worksheets.getItem("Critical Rerank");
for (const table of [...rerankSheet.tables.items]) table.delete();
rerankSheet.getRange("A1:M76").clear({ applyTo: "contents" });
rerankSheet.getRange(`A1:M${criticalRows.length + 1}`).values = [[
  "Critical Rank", "Eligible Rank", "Node ID", "Title", "Score", "Band", "Priority Tier", "Review Stream", "Review State", "Prior Review Package", "Routing Disposition", "Integration Status", "Score Interpretation",
], ...criticalRows];
rerankSheet.tables.add(`A1:M${criticalRows.length + 1}`, true, "CriticalRerankV06Table").style = "TableStyleMedium2";

const routingRows = routing.map((row) => [
  row.route_id,
  row.route_class,
  row.status,
  row.target,
  row.reason,
  row.provisional_node_cluster.join("; "),
  row.score_effect,
  row.next_action,
]);
const routingSheet = workbook.worksheets.getItem("Routing State");
for (const table of [...routingSheet.tables.items]) table.delete();
routingSheet.getRange("A1:H8").clear({ applyTo: "contents" });
routingSheet.getRange(`A1:H${routingRows.length + 1}`).values = [["Route ID", "Route Class", "Status", "Target", "Reason", "Provisional Node Cluster", "Score Effect", "Next Action"], ...routingRows];
routingSheet.tables.add(`A1:H${routingRows.length + 1}`, true, "RoutingStateV06Table").style = "TableStyleMedium2";
routingSheet.getRange(`G2:G${routingRows.length + 1}`).format = { fill: COLORS.redLight, font: { bold: true, color: COLORS.red } };

const dashboard = workbook.worksheets.getItem("Dashboard");
dashboard.getRange("A1").values = [["Epistemic Array Evidence Seed v0.6"]];
dashboard.getRange("A3").values = [["Frozen v0.5 seed → accepted MOF-1 / MOF-2 / MOF-3 claim and brittleness overlay → v0.6 rebuild → next bounded Critical-band selection"]];
dashboard.getRange("C10").formulas = [["=COUNTA('External Sources'!$A$2:$A$1446)+COUNTA('COMPOBS Sources'!$A$2:$A$26)+COUNTA('MOF Sources'!$A$2:$A$13)"]];
dashboard.getRange("E10").formulas = [["=COUNTA('Reading List'!$A$2:$A$1811)+COUNTA('COMPOBS Sources'!$A$2:$A$26)+COUNTA('MOF Reading'!$A$2:$A$15)"]];
dashboard.getRange("G10").values = [["53 / 41"]];
dashboard.getRange("A13").values = [["Claim boundary: v0.6 integrates nine exact, source-bounded MOF claim warrants. Two non-positive boundaries remain zero-positive-support and all three whole-node warrants remain withheld. The 50 High / 25 Medium / 25 Medium scores measure evidence-chain completeness only—not truth, construct validity, scientific validation, operational readiness, or authority."]];
dashboard.getRange("A18").values = [["Read all nine MOF sheets together. The lower scores and bounded claim warrants do not compose into MOF-1, MOF-2, or MOF-3 node authority."]];
dashboard.getRange("J27").values = [["Current gate: v0.6 preserves 175 graph nodes and reduces the Critical band from 75 to 72 through the accepted MOF evidence-chain recalculations. Sixty-three Critical nodes are eligible for a separate bounded review. No node selection, fault change, monograph edit, commit, or push has been executed."]];

const protocol = workbook.worksheets.getItem("Protocol");
protocol.getRange("A1").values = [["Epistemic Array Review Protocol v0.6"]];
protocol.getRange("A5").values = [["This workbook preserves the frozen v0.5 graph and integrates the accepted MOF claim, node-status, boundary, and brittleness sidecar into derivative registers. Internal anchors, source appraisals, typed relations, relation warrants, claim warrants, whole-node status, score changes, and fault status remain separate."]];
protocol.getRange("A23").values = [["The score still sums eight evidence-chain incompleteness components. The accepted MOF recalculations reduce three scores because specific generic evidence buckets are now populated. That is not a truth claim, scientific result, construct-validity result, whole-node warrant, fault closure, publication authority, or action authority."]];
protocol.getRange("A29").values = [["Open boundary: nine bounded standalone MOF claims are warranted, two non-positive boundaries remain unwarranted, and all three whole nodes remain withheld. Three sources remain reading-list-only without typed edges. The next gate is a separate bounded Critical-band selection."]];

const releaseRows = [
  ["Package", "epistemic-array-evidence-seed-v0.6"],
  ["Status", seedState.status],
  ["Base seed", seedState.base_seed_version],
  ["Nodes", seedState.nodes],
  ["Graph internal sources", seedState.graph_sources],
  ["Graph internal lineage edges", seedState.graph_internal_edges],
  ["MOF selected nodes", seedState.mof123.selected_nodes],
  ["MOF selected internal anchors", seedState.mof123.selected_internal_anchors],
  ["MOF external sources", seedState.mof123.external_sources],
  ["MOF reading items", seedState.mof123.reading_items],
  ["MOF typed edges", seedState.mof123.typed_edges],
  ["MOF edge warrants", seedState.mof123.edge_warrants],
  ["MOF bounded claim warrants", seedState.mof123.bounded_claim_warrants],
  ["MOF withheld claims", seedState.mof123.withheld_claim_warrants],
  ["MOF node warrants", seedState.mof123.node_warrants],
  ["MOF node withholdings", seedState.mof123.node_warrant_withholdings],
  ["MOF recalculated scores", JSON.stringify(seedState.mof123.scores)],
  ["Critical nodes", seedState.critical_nodes],
  ["Eligible Critical nodes", seedState.critical_nodes_eligible_for_new_review],
  ["Fault status", seedState.fault_status],
  ["Next gate", seedState.next_gate],
  ["Authority boundary", "No scientific result, whole-node warrant, fault closure, monograph edit, action authority, publication authority, commit, push, or v0.5 mutation."],
];
for (const binding of seedState.parent_bindings) releaseRows.push([`Parent: ${binding.path}`, binding.sha256]);
const releaseSheet = workbook.worksheets.getItem("Release State");
for (const table of [...releaseSheet.tables.items]) table.delete();
releaseSheet.getRange("A1:B60").clear({ applyTo: "contents" });
releaseSheet.getRange(`A1:B${releaseRows.length + 1}`).values = [["Field", "Value"], ...releaseRows];
releaseSheet.getRange(`A1:B${releaseRows.length + 1}`).format = {
  font: { name: "Aptos", size: 9, color: COLORS.navy2 },
  verticalAlignment: "top",
  wrapText: true,
  borders: { preset: "all", style: "thin", color: COLORS.border },
};
releaseSheet.getRange("A1:B1").format = { fill: COLORS.navy, font: { name: "Aptos Display", size: 10, bold: true, color: COLORS.white } };
releaseSheet.getRange(`A2:A${releaseRows.length + 1}`).format.font.bold = true;
releaseSheet.tables.add(`A1:B${releaseRows.length + 1}`, true, "ReleaseStateV06Table").style = "TableStyleMedium2";

await fs.mkdir(PREVIEW, { recursive: true });
await fs.mkdir(path.dirname(OUTPUT_FILE), { recursive: true });
const inspect = await workbook.inspect({ kind: "workbook,sheet,table", maxChars: 36000, tableMaxRows: 4, tableMaxCols: 10, tableMaxCellChars: 90 });
await fs.writeFile(path.join(OUT, "epistemic-array-evidence-seed-v0.6.xlsx.inspect.ndjson"), inspect.ndjson || String(inspect), "utf8");
await fs.writeFile(path.join(PREVIEW, "workbook-inspect.ndjson"), inspect.ndjson || String(inspect), "utf8");
const dashboardInspect = await workbook.inspect({ kind: "region", sheetId: "Dashboard", range: "A1:P30", maxChars: 8000 });
await fs.writeFile(path.join(PREVIEW, "dashboard-inspect.ndjson"), dashboardInspect.ndjson || String(dashboardInspect), "utf8");
const mofInspect = await workbook.inspect({ kind: "region", sheetId: "MOF Overview", range: "A1:B19", maxChars: 8000 });
await fs.writeFile(path.join(PREVIEW, "mof-overview-inspect.ndjson"), mofInspect.ndjson || String(mofInspect), "utf8");
const errors = await workbook.inspect({
  kind: "match",
  searchTerm: "#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A",
  options: { useRegex: true, maxResults: 500 },
  summary: "final formula error scan",
});
await fs.writeFile(path.join(PREVIEW, "formula-error-scan.ndjson"), errors.ndjson || String(errors), "utf8");

for (const sheetName of workbook.worksheets.items.map((sheet) => sheet.name)) {
  const safe = sheetName.replace(/[^A-Za-z0-9_-]+/g, "_");
  const preview = await workbook.render({ sheetName, range: "A1:H12", scale: 0.55, format: "png", headers: true });
  await fs.writeFile(path.join(PREVIEW, `all_${safe}.png`), new Uint8Array(await preview.arrayBuffer()));
}
for (const [sheetName, range] of [
  ["Dashboard", "A1:P30"],
  ["Node Brittleness", "A70:AH176"],
  ["MOF Overview", "A1:B19"],
  ["MOF Internal", "A1:L13"],
  ["MOF Sources", "A1:N13"],
  ["MOF Reading", "A1:F15"],
  ["MOF Relations", "A1:O12"],
  ["MOF Claims", "A1:O12"],
  ["MOF Node Status", "A1:J4"],
  ["MOF Brittleness", "A1:O4"],
  ["MOF Boundaries", "A1:I3"],
  ["Critical Rerank", "A1:M18"],
  ["Routing State", "A1:H4"],
  ["Release State", "A1:B40"],
]) {
  const preview = await workbook.render({ sheetName, range, scale: 0.7, format: "png", headers: true });
  await fs.writeFile(path.join(PREVIEW, `${sheetName.replace(/[^A-Za-z0-9_-]+/g, "_")}.png`), new Uint8Array(await preview.arrayBuffer()));
}

const output = await SpreadsheetFile.exportXlsx(workbook);
await output.save(OUTPUT_FILE);
console.log(JSON.stringify({
  output: OUTPUT_FILE,
  sheets: workbook.worksheets.items.length,
  nodes: brittleness.length,
  mofExternalSources: externalSources.length,
  mofReadingItems: readingList.length,
  mofEdgeWarrants: edgeWarrants.length,
  mofBoundedClaimWarrants: claimStatus.filter((row) => row.claim_warrant_granted === true).length,
  mofNodeWarrants: nodeStatus.filter((row) => row.node_warrant_granted === true).length,
  criticalNodes: rerank.filter((row) => row.brittleness_band === "Critical").length,
  eligibleCriticalNodes: rerank.filter((row) => row.routing_disposition === "ELIGIBLE_FOR_NEXT_CRITICAL_BAND_REVIEW").length,
}, null, 2));

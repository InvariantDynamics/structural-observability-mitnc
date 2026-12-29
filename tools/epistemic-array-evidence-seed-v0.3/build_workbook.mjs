import fs from "node:fs/promises";
import path from "node:path";
import { FileBlob, SpreadsheetFile } from "@oai/artifact-tool";

const ROOT = process.env.EA_ROOT || process.cwd();
const MONOGRAPH = path.join(ROOT, "projects/structural-observability-theory/research-monograph");
const OUT = process.env.EA_OUT || path.join(MONOGRAPH, "epistemic-array-evidence-seed-v0.3/artifacts");
const BASE_WORKBOOK = process.env.EA_BASE_WORKBOOK || path.join(MONOGRAPH, "epistemic-array-evidence-seed-v0.2/artifacts/epistemic-array-evidence-seed-v0.2.xlsx");
const OUTPUT_FILE = process.env.EA_WORKBOOK || path.join(OUT, "epistemic-array-evidence-seed-v0.3.xlsx");
const PREVIEW = process.env.EA_PREVIEW || path.join(ROOT, "work/epistemic-array-evidence-seed-v0.3/previews");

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
  overlays,
  sourceCandidates,
  appraisals,
  edgeWarrants,
  claimStatus,
  nodeStatus,
  anchors,
] = await Promise.all([
  loadJsonl("node-brittleness.jsonl"),
  loadJsonl("overlay-changes.jsonl"),
  loadJsonl("methods-source-candidates.jsonl"),
  loadJsonl("source-appraisals.jsonl"),
  loadJsonl("appraised-edge-warrants.jsonl"),
  loadJsonl("claim-warrant-status.jsonl"),
  loadJsonl("node-warrant-status.jsonl"),
  loadJsonl("appraised-internal-anchors.jsonl"),
]);
const seedState = JSON.parse(await fs.readFile(path.join(OUT, "seed-state-v0.3.json"), "utf8"));
const workbook = await SpreadsheetFile.importXlsx(await FileBlob.load(BASE_WORKBOOK));

const appraisalByCandidate = new Map(appraisals.map((row) => [row.candidate_id, row]));
const warrantsByCandidate = new Map();
for (const warrant of edgeWarrants) {
  const rows = warrantsByCandidate.get(warrant.source_candidate_id) || [];
  rows.push(warrant);
  warrantsByCandidate.set(warrant.source_candidate_id, rows);
}

const overlayInfo = addDataSheet(workbook, {
  name: "Overlay Changes",
  tableName: "OverlayChangesTable",
  rows: overlays,
  freezeColumns: 2,
  columns: [
    { header: "Node ID", value: "node_id", width: 11 },
    { header: "Overlay ID", value: "overlay_id", width: 32 },
    { header: "Base Score", value: "base_score", width: 11 },
    { header: "Base Band", value: "base_band", width: 11 },
    { header: "Recalculated Score", value: "recalculated_score", width: 15 },
    { header: "Recalculated Band", value: "recalculated_band", width: 15 },
    { header: "Score Change", value: "score_change", width: 12 },
    { header: "Internal Gap", value: (row) => row.recalculated_components.internal_grounding_gap, width: 11 },
    { header: "Citation Gap", value: (row) => row.recalculated_components.citation_resolution_gap, width: 11 },
    { header: "Direct Gap", value: (row) => row.recalculated_components.direct_external_gap, width: 10 },
    { header: "Method Gap", value: (row) => row.recalculated_components.method_gap, width: 10 },
    { header: "Rival Gap", value: (row) => row.recalculated_components.rival_gap, width: 10 },
    { header: "Role Gap", value: (row) => row.recalculated_components.role_diversity_gap, width: 10 },
    { header: "Volume Gap", value: (row) => row.recalculated_components.candidate_volume_gap, width: 10 },
    { header: "Provenance Gap", value: (row) => row.recalculated_components.inherited_provenance_gap, width: 12 },
    { header: "Appraised Sources", value: (row) => row.evidence_inputs.appraised_source_count, width: 14 },
    { header: "Edge Warrants", value: (row) => row.evidence_inputs.warranted_edge_count, width: 12 },
    { header: "Method Warrants", value: (row) => row.evidence_inputs.bounded_method_warrant_count, width: 13 },
    { header: "Boundary Warrants", value: (row) => row.evidence_inputs.boundary_relation_warrant_count, width: 14 },
    { header: "Anchor Status", value: "anchor_status", width: 34, wrap: true },
    { header: "Node Warrant Granted", value: (row) => row.node_warrant_granted ? "Yes" : "No", width: 17 },
    { header: "Decision Item", value: "decision_item_id", width: 14 },
    { header: "Interpretation Boundary", value: "interpretation_boundary", width: 60, wrap: true },
  ],
});
overlayInfo.sheet.getRange(`E2:F${overlayInfo.endRow}`).format = { fill: COLORS.tealLight, font: { bold: true, color: COLORS.teal } };
overlayInfo.sheet.getRange(`U2:U${overlayInfo.endRow}`).format = { fill: COLORS.redLight, font: { bold: true, color: COLORS.red } };

const appraisedRows = sourceCandidates.map((candidate) => {
  const appraisal = appraisalByCandidate.get(candidate.candidate_id);
  const identity = candidate.source_identity || {};
  const warrants = warrantsByCandidate.get(candidate.candidate_id) || [];
  return { candidate, identity, appraisal, warrants };
});
const appraisedInfo = addDataSheet(workbook, {
  name: "Appraised Sources",
  tableName: "AppraisedSourcesTable",
  rows: appraisedRows,
  freezeColumns: 2,
  columns: [
    { header: "Candidate ID", value: (row) => row.candidate.candidate_id, width: 22 },
    { header: "Title", value: (row) => row.identity.title, width: 62, wrap: true },
    { header: "Authors", value: (row) => row.identity.authors, width: 48, wrap: true },
    { header: "Year", value: (row) => row.identity.year, width: 9 },
    { header: "Source Class", value: (row) => row.candidate.source_class, width: 28, wrap: true },
    { header: "Candidate Role", value: (row) => row.candidate.candidate_role, width: 28, wrap: true },
    { header: "Identifier Type", value: (row) => row.identity.canonical_identifier_type, width: 24 },
    { header: "Canonical Identifier", value: (row) => row.identity.canonical_identifier, width: 38, wrap: true },
    { header: "Stable Locator", value: (row) => row.identity.stable_locator, width: 56, wrap: true },
    { header: "Full Text Appraised", value: (row) => row.appraisal ? "Yes" : "No", width: 16 },
    { header: "Appraisal ID", value: (row) => row.appraisal?.appraisal_id || "", width: 22 },
    { header: "Claim IDs", value: (row) => row.appraisal?.internal_claim_ids || "", width: 28, wrap: true },
    { header: "Polarity", value: (row) => row.appraisal?.polarity || "INCOMPLETE", width: 13 },
    { header: "Edge Disposition", value: (row) => row.appraisal?.edge_disposition || "INELIGIBLE_PENDING_COMPLETE_OBJECT", width: 36, wrap: true },
    { header: "Edge Warrants", value: (row) => row.warrants.length, width: 12 },
    { header: "Claim Supported", value: (row) => row.appraisal?.claim_supported || "", width: 72, wrap: true },
    { header: "Claim Not Supported", value: (row) => row.appraisal?.claim_not_supported || row.candidate.eligibility_reason, width: 72, wrap: true },
    { header: "Rivals / Limitations", value: (row) => row.appraisal?.rivals_and_limitations || "Complete full-text appraisal object not obtained.", width: 72, wrap: true },
  ],
});
appraisedInfo.sheet.getRange(`J2:J${appraisedInfo.endRow}`).conditionalFormats.add("containsText", { text: "Yes", format: { fill: COLORS.greenLight, font: { bold: true, color: COLORS.green } } });
appraisedInfo.sheet.getRange(`J2:J${appraisedInfo.endRow}`).conditionalFormats.add("containsText", { text: "No", format: { fill: COLORS.amberLight, font: { bold: true, color: COLORS.amber } } });

const edgeInfo = addDataSheet(workbook, {
  name: "Edge Warrants",
  tableName: "EdgeWarrantsTable",
  rows: edgeWarrants,
  freezeColumns: 3,
  columns: [
    { header: "Warrant ID", value: "warrant_id", width: 24 },
    { header: "Typed Edge ID", value: "edge_id", width: 22 },
    { header: "Claim ID", value: "claim_id", width: 24 },
    { header: "Node IDs", value: "node_ids", width: 18 },
    { header: "Source Candidate", value: "source_candidate_id", width: 24 },
    { header: "Source Appraisal", value: "source_appraisal_id", width: 24 },
    { header: "Edge Class", value: "edge_class", width: 26, wrap: true },
    { header: "Edge Type", value: "edge_type", width: 40, wrap: true },
    { header: "Polarity", value: "edge_polarity", width: 28, wrap: true },
    { header: "Warrant Class", value: "warrant_class", width: 28, wrap: true },
    { header: "Positive Support?", value: (row) => row.positive_support_counting ? "Yes" : "No", width: 16 },
    { header: "Warrant Scope", value: "warrant_scope", width: 72, wrap: true },
    { header: "Explicit Non-Support", value: "explicit_non_support", width: 72, wrap: true },
    { header: "Transfer / Limitation", value: "transfer_or_limitation", width: 72, wrap: true },
    { header: "Warrant Status", value: "warrant_status", width: 42, wrap: true },
    { header: "Claim Warrant Granted", value: (row) => row.authority_boundary.claim_warrant_granted ? "Yes" : "No", width: 18 },
    { header: "Node Warrant Changed", value: (row) => row.authority_boundary.node_warrant_changed ? "Yes" : "No", width: 18 },
  ],
});
edgeInfo.sheet.getRange(`K2:K${edgeInfo.endRow}`).conditionalFormats.add("containsText", { text: "Yes", format: { fill: COLORS.greenLight, font: { bold: true, color: COLORS.green } } });
edgeInfo.sheet.getRange(`K2:K${edgeInfo.endRow}`).conditionalFormats.add("containsText", { text: "No", format: { fill: COLORS.blueLight, font: { bold: true, color: COLORS.navy2 } } });
edgeInfo.sheet.getRange(`P2:Q${edgeInfo.endRow}`).format = { fill: COLORS.redLight, font: { bold: true, color: COLORS.red } };

const claimInfo = addDataSheet(workbook, {
  name: "Claim Status",
  tableName: "ClaimStatusTable",
  rows: claimStatus,
  freezeColumns: 2,
  columns: [
    { header: "Claim ID", value: "claim_id", width: 26 },
    { header: "Status", value: "status", width: 54, wrap: true },
    { header: "Edge Warrant IDs", value: "edge_warrant_ids", width: 52, wrap: true },
    { header: "Remaining Gap", value: "remaining_gap", width: 82, wrap: true },
    { header: "Decision Item", value: "decision_item_id", width: 14 },
    { header: "Decision", value: "decision_disposition", width: 18 },
    { header: "Claim Warrant Granted", value: (row) => row.claim_warrant_granted ? "Yes" : "No", width: 20 },
    { header: "Node Warrant Changed", value: (row) => row.node_warrant_changed ? "Yes" : "No", width: 19 },
    { header: "Brittleness Effect", value: "brittleness_effect", width: 42, wrap: true },
  ],
});
claimInfo.sheet.getRange(`G2:H${claimInfo.endRow}`).format = { fill: COLORS.redLight, font: { bold: true, color: COLORS.red } };

const nodeInfo = addDataSheet(workbook, {
  name: "Node Status",
  tableName: "NodeStatusTable",
  rows: nodeStatus,
  freezeColumns: 2,
  columns: [
    { header: "Node ID", value: "node_id", width: 11 },
    { header: "Node Title", value: "node_title", width: 34 },
    { header: "Status", value: "status", width: 58, wrap: true },
    { header: "Evidence Stage After", value: "evidence_stage_after", width: 38, wrap: true },
    { header: "Edge Warrants", value: "edge_warrant_count", width: 13 },
    { header: "Full Claim Warrants", value: "full_claim_warrant_count", width: 16 },
    { header: "Natural-Frame Results", value: "natural_frame_empirical_result_count", width: 18 },
    { header: "Node Warrant Granted", value: (row) => row.node_warrant_granted ? "Yes" : "No", width: 19 },
    { header: "Remaining Gap", value: "remaining_gap", width: 82, wrap: true },
    { header: "Brittleness Overlay", value: "brittleness_overlay_id", width: 34 },
    { header: "Fault Status", value: "fault_status", width: 18 },
  ],
});
nodeInfo.sheet.getRange(`H2:H${nodeInfo.endRow}`).format = { fill: COLORS.redLight, font: { bold: true, color: COLORS.red } };
nodeInfo.sheet.getRange(`K2:K${nodeInfo.endRow}`).format = { fill: COLORS.redLight, font: { bold: true, color: COLORS.red } };

addDataSheet(workbook, {
  name: "Internal Anchors",
  tableName: "InternalAnchorsTable",
  rows: anchors,
  freezeColumns: 2,
  columns: [
    { header: "Node ID", value: "node_id", width: 11 },
    { header: "Status", value: "status", width: 38 },
    { header: "Path", value: (row) => row.anchor.path, width: 88, wrap: true },
    { header: "SHA-256", value: (row) => row.anchor.sha256, width: 44 },
    { header: "Section", value: (row) => row.anchor.section, width: 38, wrap: true },
    { header: "Line Start", value: (row) => row.anchor.line_start, width: 11 },
    { header: "Line End", value: (row) => row.anchor.line_end, width: 11 },
    { header: "Accepted Strength", value: (row) => row.anchor.accepted_strength, width: 24 },
    { header: "Scope", value: "scope", width: 82, wrap: true },
    { header: "Non-Support", value: "non_support", width: 82, wrap: true },
    { header: "Decision Item", value: "decision_item_id", width: 14 },
  ],
});

const releaseRows = [
  ["Package", "epistemic-array-evidence-seed-v0.3"],
  ["Status", seedState.status],
  ["Base seed", seedState.base_seed_version],
  ["Full-text appraised sources", seedState.full_text_appraised_sources],
  ["Incomplete source items", seedState.incomplete_source_items],
  ["Edge warrants", seedState.edge_warrants],
  ["Bounded method warrants", seedState.bounded_method_warrants],
  ["Non-positive boundary warrants", seedState.non_positive_boundary_warrants],
  ["Full claim warrants", seedState.full_claim_warrants],
  ["Node warrants", seedState.node_warrants],
  ["Fault status", seedState.fault_status],
  ["Next gate", seedState.next_gate],
  ["Authority boundary", "No scientific result, fault closure, publication authority, claim-graph rewrite, or v0.2 mutation."],
];
for (const binding of seedState.parent_bindings) releaseRows.push([`Parent: ${binding.path}`, binding.sha256]);
const releaseInfo = addDataSheet(workbook, {
  name: "Release State",
  tableName: "ReleaseStateTable",
  rows: releaseRows,
  freezeColumns: 1,
  columns: [
    { header: "Field", value: (row) => row[0], width: 72, wrap: true },
    { header: "Value", value: (row) => row[1], width: 96, wrap: true },
  ],
});
releaseInfo.sheet.getRange(`A2:A${releaseInfo.endRow}`).format.font.bold = true;

const nodeSheet = workbook.worksheets.getItem("Node Brittleness");
const nodeIds = nodeSheet.getRange("A2:A175").values.map((row) => String(row[0] || ""));
const overlayByNode = new Map(brittleness.filter((row) => row.brittleness_overlay_id).map((row) => [row.node_id, row]));
for (const [nodeId, record] of overlayByNode.entries()) {
  const rowNumber = nodeIds.indexOf(nodeId) + 2;
  if (rowNumber < 2) throw new Error(`Node not found in imported workbook: ${nodeId}`);
  nodeSheet.getRange(`E${rowNumber}`).values = [[record.evidence_stage]];
  nodeSheet.getRange(`U${rowNumber}:AB${rowNumber}`).values = [[
    record.internal_grounding_gap,
    record.citation_resolution_gap,
    record.direct_external_gap,
    record.method_gap,
    record.rival_gap,
    record.role_diversity_gap,
    record.candidate_volume_gap,
    record.inherited_provenance_gap,
  ]];
  nodeSheet.getRange(`AC${rowNumber}`).formulas = [[`=SUM(U${rowNumber}:AB${rowNumber})`]];
  nodeSheet.getRange(`AD${rowNumber}`).formulas = [[`=IF(AC${rowNumber}>=75,"Critical",IF(AC${rowNumber}>=50,"High",IF(AC${rowNumber}>=25,"Medium","Low")))`]];
  nodeSheet.getRange(`AE${rowNumber}:AH${rowNumber}`).values = [[record.appraisal_gate, record.warrant_status, record.recommended_next_action, record.interpretation_boundary]];
  nodeSheet.getRange(`U${rowNumber}:AH${rowNumber}`).format.fill = COLORS.tealLight;
  nodeSheet.getRange(`AF${rowNumber}`).format = { fill: COLORS.redLight, font: { bold: true, color: COLORS.red } };
}

const dashboard = workbook.worksheets.getItem("Dashboard");
dashboard.getRange("A1").values = [["Epistemic Array Evidence Seed v0.3"]];
dashboard.getRange("A3").values = [["Frozen v0.2 evidence seed → approved PS-3 / REF-3 appraisal overlay → next brittle-node slice"]];
dashboard.getRange("G9").values = [["APPRAISED / EDGE WARRANTS"]];
dashboard.getRange("G10").formulas = [[`=COUNTIF('Appraised Sources'!$J$2:$J$${appraisedInfo.endRow},"Yes")&" / "&COUNTA('Edge Warrants'!$A$2:$A$${edgeInfo.endRow})`]];
dashboard.getRange("A13").values = [["Claim boundary: v0.3 integrates 6 full-text appraisals and 8 exact relation warrants (5 bounded method; 3 non-positive boundary). All 5 reviewed full claims and both affected nodes remain unwarranted. Brittleness measures evidence-chain incompleteness, not truth or scientific validity."]];
dashboard.getRange("A18").values = [["Read Overlay Changes, Appraised Sources, Edge Warrants, Claim Status, and Node Status before using Node Brittleness to choose the next slice."]];
dashboard.getRange("J27").values = [["Current gate: 6 primary sources appraised; 8 exact relation warrants; 0 full-claim warrants; 0 node warrants. PS3-FINDING-NATURAL-FRAME-07 remains OPEN_BLOCKING."]];

const protocol = workbook.worksheets.getItem("Protocol");
protocol.getRange("A1").values = [["Epistemic Array Review Protocol v0.3"]];
protocol.getRange("A5").values = [["This workbook preserves the frozen v0.2 discovery seed and adds the approved PS-3 / REF-3 methods overlay. Candidate counts, full-text appraisals, exact relation warrants, full-claim status, node status, and fault status remain separate so no bounded source relation is mistaken for scientific or node authority."]];
protocol.getRange("A23").values = [["The score still sums eight evidence-chain incompleteness components. For PS-3 and REF-3, the accepted overlay supplies the component values while raw v0.2 discovery counts remain visible. A lower score is not a truth claim, scientific result, construct-validity result, or node warrant."]];
protocol.getRange("A29").values = [["Open boundary: six sources are fully appraised and eight exact relations are warranted, but five full claims and both nodes remain unwarranted. The natural-frame empirical result count is zero, the fault remains OPEN_BLOCKING, and the next gate is selection of the next Critical-band brittle-node slice."]];

await fs.mkdir(PREVIEW, { recursive: true });
const inspect = await workbook.inspect({ kind: "workbook,sheet,table", maxChars: 14000, tableMaxRows: 4, tableMaxCols: 8, tableMaxCellChars: 80 });
await fs.writeFile(path.join(PREVIEW, "workbook-inspect.ndjson"), inspect.ndjson || String(inspect), "utf8");
for (const [sheetName, range] of [
  ["Dashboard", "A1:P30"],
  ["Overlay Changes", "A1:W4"],
  ["Appraised Sources", "A1:R10"],
  ["Edge Warrants", "A1:Q10"],
  ["Node Status", "A1:K4"],
]) {
  const preview = await workbook.render({ sheetName, range, scale: 0.7, format: "png", headers: true });
  await fs.writeFile(path.join(PREVIEW, `${sheetName.replace(/[^A-Za-z0-9_-]+/g, "_")}.png`), new Uint8Array(await preview.arrayBuffer()));
}

const output = await SpreadsheetFile.exportXlsx(workbook);
await output.save(OUTPUT_FILE);
console.log(JSON.stringify({ output: OUTPUT_FILE, sheets: workbook.worksheets.items.length, appraisedSources: appraisals.length, edgeWarrants: edgeWarrants.length }, null, 2));

import fs from "node:fs/promises";
import path from "node:path";
import { FileBlob, SpreadsheetFile } from "@oai/artifact-tool";

const ROOT = process.env.EA_ROOT || process.cwd();
const MONOGRAPH = path.join(ROOT, "projects/structural-observability-theory/research-monograph");
const OUT = process.env.EA_OUT || path.join(MONOGRAPH, "epistemic-array-evidence-seed-v0.4/artifacts");
const BASE_WORKBOOK = process.env.EA_BASE_WORKBOOK || path.join(MONOGRAPH, "epistemic-array-evidence-seed-v0.3/artifacts/epistemic-array-evidence-seed-v0.3.xlsx");
const OUTPUT_FILE = process.env.EA_WORKBOOK || path.join(OUT, "epistemic-array-evidence-seed-v0.4.xlsx");
const PREVIEW = process.env.EA_PREVIEW || path.join(ROOT, "work/epistemic-array-evidence-seed-v0.4/previews");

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
  sources,
  appraisals,
  edgeWarrants,
  claimStatus,
  nodeStatus,
  anchors,
  rerank,
  routing,
] = await Promise.all([
  loadJsonl("node-brittleness.jsonl"),
  loadJsonl("ref58-brittleness-overlay.jsonl"),
  loadJsonl("ref58-discovered-source-registry.jsonl"),
  loadJsonl("ref58-source-appraisals.jsonl"),
  loadJsonl("ref58-edge-warrants.jsonl"),
  loadJsonl("ref58-claim-warrant-status.jsonl"),
  loadJsonl("ref58-node-warrant-status.jsonl"),
  loadJsonl("ref58-selected-internal-anchors.jsonl"),
  loadJsonl("critical-band-rerank-v0.4.jsonl"),
  loadJsonl("critical-band-routing-v0.4.jsonl"),
]);
const seedState = JSON.parse(await fs.readFile(path.join(OUT, "seed-state-v0.4.json"), "utf8"));
const workbook = await SpreadsheetFile.importXlsx(await FileBlob.load(BASE_WORKBOOK));
const appraisalBySource = new Map(appraisals.map((row) => [row.source_id, row]));

const overlayInfo = addDataSheet(workbook, {
  name: "REF58 Overlay",
  tableName: "REF58OverlayTable",
  rows: overlays,
  freezeColumns: 2,
  columns: [
    { header: "Node ID", value: "node_id", width: 11 },
    { header: "Overlay ID", value: "overlay_id", width: 34 },
    { header: "Base Score", value: "base_score", width: 11 },
    { header: "Base Band", value: "base_band", width: 11 },
    { header: "Recalculated Score", value: "recalculated_score", width: 16 },
    { header: "Recalculated Band", value: "recalculated_band", width: 16 },
    { header: "Score Change", value: "score_change", width: 12 },
    { header: "Internal Gap", value: (row) => row.recalculated_components.internal_grounding_gap, width: 11 },
    { header: "Citation Gap", value: (row) => row.recalculated_components.citation_resolution_gap, width: 11 },
    { header: "Direct Gap", value: (row) => row.recalculated_components.direct_external_gap, width: 10 },
    { header: "Method Gap", value: (row) => row.recalculated_components.method_gap, width: 10 },
    { header: "Rival Gap", value: (row) => row.recalculated_components.rival_gap, width: 10 },
    { header: "Role Gap", value: (row) => row.recalculated_components.role_diversity_gap, width: 10 },
    { header: "Volume Gap", value: (row) => row.recalculated_components.candidate_volume_gap, width: 10 },
    { header: "Provenance Gap", value: (row) => row.recalculated_components.inherited_provenance_gap, width: 12 },
    { header: "Appraised Sources", value: (row) => row.evidence_inputs.appraised_source_count ?? row.evidence_inputs.appraised_core_source_count, width: 15 },
    { header: "Edge Warrants", value: (row) => row.evidence_inputs.warranted_edge_count, width: 13 },
    { header: "Positive Warrants", value: (row) => row.evidence_inputs.positive_edge_warrant_count, width: 15 },
    { header: "Method Warrants", value: (row) => row.evidence_inputs.bounded_method_warrant_count, width: 15 },
    { header: "Boundary Warrants", value: (row) => row.evidence_inputs.boundary_relation_warrant_count, width: 16 },
    { header: "Anchor Status", value: "anchor_status", width: 42, wrap: true },
    { header: "Node Warrant Granted", value: (row) => row.node_warrant_granted ? "Yes" : "No", width: 19 },
    { header: "Decision Item", value: "decision_item_id", width: 16 },
    { header: "Interpretation Boundary", value: "interpretation_boundary", width: 70, wrap: true },
  ],
});
overlayInfo.sheet.getRange(`E2:F${overlayInfo.endRow}`).format = { fill: COLORS.tealLight, font: { bold: true, color: COLORS.teal } };
overlayInfo.sheet.getRange(`V2:V${overlayInfo.endRow}`).format = { fill: COLORS.redLight, font: { bold: true, color: COLORS.red } };

const sourceRows = sources.map((source) => ({ source, appraisal: appraisalBySource.get(source.source_id) || {} }));
const sourceInfo = addDataSheet(workbook, {
  name: "REF58 Sources",
  tableName: "REF58SourcesTable",
  rows: sourceRows,
  freezeColumns: 2,
  columns: [
    { header: "Source ID", value: (row) => row.source.source_id, width: 28 },
    { header: "Node IDs", value: (row) => row.source.node_ids, width: 13 },
    { header: "Title", value: (row) => row.source.title, width: 64, wrap: true },
    { header: "Authors", value: (row) => row.source.authors, width: 54, wrap: true },
    { header: "Year", value: (row) => row.source.publication_year, width: 9 },
    { header: "Source Type", value: (row) => row.source.source_type, width: 28, wrap: true },
    { header: "Venue", value: (row) => row.source.venue, width: 38, wrap: true },
    { header: "DOI", value: (row) => row.source.doi, width: 31 },
    { header: "Landing Page", value: (row) => row.source.landing_page_url, width: 52, wrap: true },
    { header: "Full Text URL", value: (row) => row.source.full_text_url, width: 58, wrap: true },
    { header: "Full Text Status", value: (row) => row.appraisal.full_text_status, width: 22 },
    { header: "Fit Class", value: (row) => row.appraisal.fit_class, width: 40, wrap: true },
    { header: "Claim Fit", value: (row) => row.appraisal.claim_fit, width: 76, wrap: true },
    { header: "Limitation", value: (row) => row.appraisal.limitation, width: 76, wrap: true },
    { header: "Decision", value: (row) => row.appraisal.decision, width: 46, wrap: true },
  ],
});
sourceInfo.sheet.getRange(`K2:K${sourceInfo.endRow}`).conditionalFormats.add("containsText", { text: "FULL_TEXT_APPRAISED", format: { fill: COLORS.greenLight, font: { bold: true, color: COLORS.green } } });

const warrantInfo = addDataSheet(workbook, {
  name: "REF58 Warrants",
  tableName: "REF58WarrantsTable",
  rows: edgeWarrants,
  freezeColumns: 3,
  columns: [
    { header: "Warrant ID", value: "warrant_id", width: 28 },
    { header: "Typed Edge ID", value: "edge_id", width: 25 },
    { header: "Node ID", value: "node_id", width: 11 },
    { header: "Claim Fragment", value: "claim_fragment_id", width: 24 },
    { header: "External Source", value: "external_source_id", width: 30 },
    { header: "Relation Type", value: "relation_type", width: 38, wrap: true },
    { header: "Polarity", value: "polarity", width: 24 },
    { header: "Warrant Class", value: "warrant_class", width: 38, wrap: true },
    { header: "Positive Support?", value: (row) => row.positive_support_counting ? "Yes" : "No", width: 16 },
    { header: "Warrant Scope", value: "warrant_scope", width: 78, wrap: true },
    { header: "Limitation", value: "limitation", width: 78, wrap: true },
    { header: "Prohibited Inferences", value: "prohibited_inferences", width: 78, wrap: true },
    { header: "Warrant Status", value: "warrant_status", width: 46, wrap: true },
    { header: "Full Claim Warrant", value: (row) => row.authority_boundary.full_claim_warrant_granted ? "Yes" : "No", width: 18 },
    { header: "Node Warrant Changed", value: (row) => row.authority_boundary.node_warrant_changed ? "Yes" : "No", width: 20 },
  ],
});
warrantInfo.sheet.getRange(`I2:I${warrantInfo.endRow}`).conditionalFormats.add("containsText", { text: "Yes", format: { fill: COLORS.greenLight, font: { bold: true, color: COLORS.green } } });
warrantInfo.sheet.getRange(`I2:I${warrantInfo.endRow}`).conditionalFormats.add("containsText", { text: "No", format: { fill: COLORS.blueLight, font: { bold: true, color: COLORS.navy2 } } });
warrantInfo.sheet.getRange(`N2:O${warrantInfo.endRow}`).format = { fill: COLORS.redLight, font: { bold: true, color: COLORS.red } };

const claimInfo = addDataSheet(workbook, {
  name: "REF58 Claim Status",
  tableName: "REF58ClaimStatusTable",
  rows: claimStatus,
  freezeColumns: 2,
  columns: [
    { header: "Claim ID", value: "claim_id", width: 25 },
    { header: "Node ID", value: "node_id", width: 11 },
    { header: "Status", value: "status", width: 58, wrap: true },
    { header: "Edge Warrant IDs", value: "edge_warrant_ids", width: 56, wrap: true },
    { header: "Positive Edges", value: "positive_edge_warrant_count", width: 14 },
    { header: "Boundary Edges", value: "boundary_edge_warrant_count", width: 15 },
    { header: "Remaining Gap", value: "remaining_gap", width: 82, wrap: true },
    { header: "Decision Item", value: "decision_item_id", width: 16 },
    { header: "Decision", value: "decision_disposition", width: 18 },
    { header: "Claim Warrant Granted", value: (row) => row.claim_warrant_granted ? "Yes" : "No", width: 20 },
    { header: "Node Warrant Changed", value: (row) => row.node_warrant_changed ? "Yes" : "No", width: 20 },
    { header: "Brittleness Effect", value: "brittleness_effect", width: 44, wrap: true },
  ],
});
claimInfo.sheet.getRange(`J2:K${claimInfo.endRow}`).format = { fill: COLORS.redLight, font: { bold: true, color: COLORS.red } };

const nodeInfo = addDataSheet(workbook, {
  name: "REF58 Node Status",
  tableName: "REF58NodeStatusTable",
  rows: nodeStatus,
  freezeColumns: 2,
  columns: [
    { header: "Node ID", value: "node_id", width: 11 },
    { header: "Node Title", value: "node_title", width: 36 },
    { header: "Status", value: "status", width: 58, wrap: true },
    { header: "Evidence Stage After", value: "evidence_stage_after", width: 40, wrap: true },
    { header: "Edge Warrants", value: "edge_warrant_count", width: 13 },
    { header: "Positive Edges", value: "positive_edge_warrant_count", width: 14 },
    { header: "Boundary Edges", value: "boundary_edge_warrant_count", width: 15 },
    { header: "Standalone Claim Warrants", value: "standalone_claim_warrant_count", width: 21 },
    { header: "Node Warrant Granted", value: (row) => row.node_warrant_granted ? "Yes" : "No", width: 19 },
    { header: "Remaining Gap", value: "remaining_gap", width: 82, wrap: true },
    { header: "Brittleness Overlay", value: "brittleness_overlay_id", width: 35 },
    { header: "Fault Routes", value: "fault_routes", width: 20 },
  ],
});
nodeInfo.sheet.getRange(`H2:I${nodeInfo.endRow}`).format = { fill: COLORS.redLight, font: { bold: true, color: COLORS.red } };

addDataSheet(workbook, {
  name: "REF58 Anchors",
  tableName: "REF58AnchorsTable",
  rows: anchors,
  freezeColumns: 2,
  columns: [
    { header: "Anchor ID", value: "anchor_id", width: 26 },
    { header: "Node ID", value: "node_id", width: 11 },
    { header: "Source ID", value: "source_id", width: 14 },
    { header: "Passage ID", value: "passage_id", width: 26 },
    { header: "Section", value: "section", width: 36, wrap: true },
    { header: "Locator", value: "locator", width: 18 },
    { header: "Passage Text", value: "passage_text", width: 90, wrap: true },
    { header: "Fit Class", value: "fit_class", width: 32, wrap: true },
    { header: "Anchor Role", value: "anchor_role", width: 34, wrap: true },
    { header: "Citation Pullthrough", value: "citation_pullthrough_status", width: 42, wrap: true },
    { header: "Warrant Status", value: "warrant_status", width: 30 },
  ],
});

const rerankInfo = addDataSheet(workbook, {
  name: "Critical Rerank",
  tableName: "CriticalRerankTable",
  rows: rerank.filter((row) => row.brittleness_band === "Critical"),
  freezeColumns: 3,
  columns: [
    { header: "Critical Rank", value: "critical_rank", width: 13 },
    { header: "Eligible Rank", value: "eligible_rank", width: 13 },
    { header: "Node ID", value: "node_id", width: 11 },
    { header: "Title", value: "title", width: 56, wrap: true },
    { header: "Score", value: "brittleness_score", width: 9 },
    { header: "Band", value: "brittleness_band", width: 11 },
    { header: "Priority Tier", value: "priority_tier", width: 24 },
    { header: "Review Stream", value: "review_stream", width: 28 },
    { header: "Review State", value: "review_state", width: 38, wrap: true },
    { header: "Prior Review Package", value: "prior_review_package", width: 48, wrap: true },
    { header: "Routing Disposition", value: "routing_disposition", width: 62, wrap: true },
    { header: "New Note Tentative Fit", value: (row) => row.new_note_tentative_fit ? "Yes" : "No", width: 20 },
    { header: "Score Interpretation", value: "score_interpretation", width: 70, wrap: true },
  ],
});
rerankInfo.sheet.getRange(`K2:K${rerankInfo.endRow}`).conditionalFormats.add("containsText", { text: "ELIGIBLE", format: { fill: COLORS.greenLight, font: { bold: true, color: COLORS.green } } });
rerankInfo.sheet.getRange(`K2:K${rerankInfo.endRow}`).conditionalFormats.add("containsText", { text: "PRIOR_APPRAISAL", format: { fill: COLORS.blueLight, font: { bold: true, color: COLORS.navy2 } } });
rerankInfo.sheet.getRange(`K2:K${rerankInfo.endRow}`).conditionalFormats.add("containsText", { text: "GRAPH_REPAIR", format: { fill: COLORS.amberLight, font: { bold: true, color: COLORS.amber } } });
rerankInfo.sheet.getRange(`L2:L${rerankInfo.endRow}`).conditionalFormats.add("containsText", { text: "Yes", format: { fill: COLORS.tealLight, font: { bold: true, color: COLORS.teal } } });

const routingInfo = addDataSheet(workbook, {
  name: "Routing State",
  tableName: "RoutingStateTable",
  rows: routing,
  freezeColumns: 2,
  columns: [
    { header: "Route ID", value: "route_id", width: 20 },
    { header: "Route Class", value: "route_class", width: 48, wrap: true },
    { header: "Status", value: "status", width: 36, wrap: true },
    { header: "Target", value: "target", width: 58, wrap: true },
    { header: "Reason", value: "reason", width: 90, wrap: true },
    { header: "Provisional Node Cluster", value: "provisional_node_cluster", width: 40, wrap: true },
    { header: "Score Effect", value: "score_effect", width: 20 },
    { header: "Next Action", value: "next_action", width: 92, wrap: true },
  ],
});
routingInfo.sheet.getRange(`G2:G${routingInfo.endRow}`).format = { fill: COLORS.redLight, font: { bold: true, color: COLORS.red } };

const nodeSheet = workbook.worksheets.getItem("Node Brittleness");
const nodeIds = nodeSheet.getRange("A2:A175").values.map((row) => String(row[0] || ""));
const overlayByNode = new Map(brittleness.filter((row) => String(row.brittleness_overlay_id || "").startsWith("REF58-")).map((row) => [row.node_id, row]));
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
dashboard.getRange("A1").values = [["Epistemic Array Evidence Seed v0.4"]];
dashboard.getRange("A3").values = [["Frozen v0.3 seed → approved REF-5 / REF-8 relation overlay → critical-band rerank → next internal-source intake"]];
dashboard.getRange("G9").values = [["APPRAISED / EDGE WARRANTS"]];
dashboard.getRange("G10").formulas = [[`=(COUNTA('Appraised Sources'!$A$2:$A$7)+COUNTA('REF58 Sources'!$A$2:$A$9))&" / "&(COUNTA('Edge Warrants'!$A$2:$A$9)+COUNTA('REF58 Warrants'!$A$2:$A$10))`]];
dashboard.getRange("A13").values = [["Claim boundary: v0.4 adds 8 REF-5/REF-8 full-text appraisals and 9 exact relation warrants (7 positive bounded; 2 non-positive boundary). All 9 reviewed standalone claims and both affected nodes remain unwarranted. Brittleness measures evidence-chain incompleteness, not truth or scientific validity."]];
dashboard.getRange("A18").values = [["Read REF58 Overlay, REF58 Sources, REF58 Warrants, REF58 Claim Status, REF58 Node Status, Critical Rerank, and Routing State before choosing work."]];
dashboard.getRange("J27").values = [["Current gate: REF-5 = 27 Medium; REF-8 = 25 Medium; 75 Critical nodes remain. F04 is In Review; F18 and F33 are Backlog; no faults are closed. The new computational-holography note is routed for intake with no v0.4 score effect."]];

const protocol = workbook.worksheets.getItem("Protocol");
protocol.getRange("A1").values = [["Epistemic Array Review Protocol v0.4"]];
protocol.getRange("A5").values = [["This workbook preserves the frozen v0.3 seed and adds only the approved REF-5 / REF-8 relation-level evidence and score overlay. Source appraisals, exact relation warrants, standalone claim status, node status, fault status, prior completed reviews, and pending internal-source intake remain separate."]];
protocol.getRange("A23").values = [["The score still sums eight evidence-chain incompleteness components. For REF-5 and REF-8, the accepted overlay supplies the component values. A lower score is not a truth claim, scientific result, construct-validity result, claim warrant, node warrant, fault closure, publication authority, or action authority."]];
protocol.getRange("A29").values = [["Open boundary: REF-5 and REF-8 have exact relation warrants but no standalone claim or node warrants. The computational-holography note is not yet a frozen internal source and has no v0.4 score effect. The next gate is exact-text intake and passage-level adjudication."]];

const releaseRows = [
  ["Package", "epistemic-array-evidence-seed-v0.4"],
  ["Status", seedState.status],
  ["Base seed", seedState.base_seed_version],
  ["REF58 full-text appraised sources", seedState.ref58_full_text_appraised_sources],
  ["REF58 edge warrants", seedState.ref58_edge_warrants],
  ["REF58 positive edge warrants", seedState.ref58_positive_edge_warrants],
  ["REF58 non-positive boundary warrants", seedState.ref58_non_positive_boundary_warrants],
  ["REF58 standalone claim warrants", seedState.ref58_standalone_claim_warrants],
  ["REF58 node warrants", seedState.ref58_node_warrants],
  ["Critical nodes", seedState.critical_nodes],
  ["Fault status", JSON.stringify(seedState.fault_status)],
  ["New internal note", `${seedState.new_internal_note.title}: ${seedState.new_internal_note.status}`],
  ["Next gate", seedState.next_gate],
  ["Authority boundary", "No scientific result, fault closure, publication authority, action authority, claim-graph rewrite, or v0.3 mutation."],
];
for (const binding of seedState.parent_bindings) releaseRows.push([`Parent: ${binding.path}`, binding.sha256]);
const release = workbook.worksheets.getItem("Release State");
release.getRange("A2:B30").clear({ applyTo: "contents" });
release.getRange(`A2:B${releaseRows.length + 1}`).values = releaseRows;

await fs.mkdir(PREVIEW, { recursive: true });
const inspect = await workbook.inspect({ kind: "workbook,sheet,table", maxChars: 18000, tableMaxRows: 4, tableMaxCols: 8, tableMaxCellChars: 80 });
await fs.writeFile(path.join(PREVIEW, "workbook-inspect.ndjson"), inspect.ndjson || String(inspect), "utf8");
const keyCheck = await workbook.inspect({ kind: "region", sheetId: "Dashboard", range: "A1:P30", maxChars: 6000 });
await fs.writeFile(path.join(PREVIEW, "dashboard-inspect.ndjson"), keyCheck.ndjson || String(keyCheck), "utf8");
const errors = await workbook.inspect({
  kind: "match",
  searchTerm: "#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A",
  options: { useRegex: true, maxResults: 300 },
  summary: "final formula error scan",
});
await fs.writeFile(path.join(PREVIEW, "formula-error-scan.ndjson"), errors.ndjson || String(errors), "utf8");

const visualSheets = workbook.worksheets.items.map((sheet) => sheet.name);
for (const sheetName of visualSheets) {
  const safe = sheetName.replace(/[^A-Za-z0-9_-]+/g, "_");
  const preview = await workbook.render({ sheetName, range: "A1:H12", scale: 0.55, format: "png", headers: true });
  await fs.writeFile(path.join(PREVIEW, `all_${safe}.png`), new Uint8Array(await preview.arrayBuffer()));
}
for (const [sheetName, range] of [
  ["Dashboard", "A1:P30"],
  ["REF58 Overlay", "A1:X4"],
  ["REF58 Sources", "A1:O10"],
  ["REF58 Warrants", "A1:O11"],
  ["Critical Rerank", "A1:M18"],
  ["Routing State", "A1:H4"],
]) {
  const preview = await workbook.render({ sheetName, range, scale: 0.7, format: "png", headers: true });
  await fs.writeFile(path.join(PREVIEW, `${sheetName.replace(/[^A-Za-z0-9_-]+/g, "_")}.png`), new Uint8Array(await preview.arrayBuffer()));
}

const output = await SpreadsheetFile.exportXlsx(workbook);
await output.save(OUTPUT_FILE);
console.log(JSON.stringify({
  output: OUTPUT_FILE,
  sheets: workbook.worksheets.items.length,
  ref58Sources: sources.length,
  ref58EdgeWarrants: edgeWarrants.length,
  criticalNodes: rerank.filter((row) => row.brittleness_band === "Critical").length,
}, null, 2));

import fs from "node:fs/promises";
import path from "node:path";
import { FileBlob, SpreadsheetFile } from "@oai/artifact-tool";

const ROOT = process.env.EA_ROOT || process.cwd();
const MONOGRAPH = path.join(ROOT, "projects/structural-observability-theory/research-monograph");
const OUT = process.env.EA_OUT || path.join(MONOGRAPH, "epistemic-array-evidence-seed-v0.5/artifacts");
const BASE_WORKBOOK = process.env.EA_BASE_WORKBOOK || path.join(MONOGRAPH, "epistemic-array-evidence-seed-v0.4/artifacts/epistemic-array-evidence-seed-v0.4.xlsx");
const OUTPUT_FILE = process.env.EA_WORKBOOK || path.join(OUT, "epistemic-array-evidence-seed-v0.5.xlsx");
const PREVIEW = process.env.EA_PREVIEW || path.join(ROOT, "work/epistemic-array-evidence-seed-v0.5/previews");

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
  rerank,
  routing,
  internalSources,
  internalAnchors,
  externalSources,
  externalAppraisals,
  inheritedCitations,
  roles,
  typedEdges,
  edgeWarrants,
  claimStatus,
  nodeStatus,
  boundaries,
] = await Promise.all([
  loadJsonl("node-brittleness.jsonl"),
  loadJsonl("critical-band-rerank-v0.5.jsonl"),
  loadJsonl("critical-band-routing-v0.5.jsonl"),
  loadJsonl("combops-internal-source-bindings.jsonl"),
  loadJsonl("combops-internal-decision-anchors.jsonl"),
  loadJsonl("combops-external-source-registry.jsonl"),
  loadJsonl("combops-external-source-appraisals.jsonl"),
  loadJsonl("combops-inherited-citation-provenance.jsonl"),
  loadJsonl("combops-appraisal-role-coverage.jsonl"),
  loadJsonl("combops-typed-source-edges.jsonl"),
  loadJsonl("combops-edge-warrants.jsonl"),
  loadJsonl("combops-claim-warrant-status.jsonl"),
  loadJsonl("combops-node-warrant-status.jsonl"),
  loadJsonl("combops-semantic-boundaries.jsonl"),
]);
const seedState = JSON.parse(await fs.readFile(path.join(OUT, "seed-state-v0.5.json"), "utf8"));
const canonical = JSON.parse(await fs.readFile(path.join(OUT, "combops-canonical-node.json"), "utf8"));
const faultReadback = JSON.parse(await fs.readFile(path.join(OUT, "combops-fault-routing-readback.json"), "utf8"));
const workbook = await SpreadsheetFile.importXlsx(await FileBlob.load(BASE_WORKBOOK));

const sourceById = new Map(internalSources.map((row) => [row.source_id, row]));
const appraisalById = new Map(externalAppraisals.map((row) => [row.source_id, row]));
const edgeById = new Map(typedEdges.map((row) => [row.edge_id, row]));
const roleBySource = new Map();
for (const role of roles) {
  for (const sourceId of role.source_ids) {
    if (!roleBySource.has(sourceId)) roleBySource.set(sourceId, []);
    roleBySource.get(sourceId).push(role.role);
  }
}
const inheritedBySource = new Map(inheritedCitations.map((row) => [row.source_id, row]));

const overviewRows = [
  ["Canonical node", "COMPOBS-1"],
  ["Title", canonical.node_row.title],
  ["Exact claim", canonical.exact_claim],
  ["Internal source bindings", internalSources.length],
  ["Selected internal decision anchors", internalAnchors.length],
  ["Appraised external sources", externalSources.length],
  ["Verified inherited citation identities", inheritedCitations.length],
  ["Review roles", roles.length],
  ["Typed external relations", typedEdges.length],
  ["Exact relation warrants", edgeWarrants.length],
  ["Positive bounded relation warrants", edgeWarrants.filter((row) => row.positive_support_counting === true).length],
  ["Non-positive boundary warrants", edgeWarrants.filter((row) => row.positive_support_counting === false).length],
  ["Bounded claim warrants", claimStatus.filter((row) => row.claim_warrant_granted === true).length],
  ["Withheld claim warrants", claimStatus.filter((row) => row.claim_warrant_granted === false).length],
  ["Composite node warrant", nodeStatus[0].node_warrant_granted ? "Granted" : "WITHHELD"],
  ["Initial brittleness baseline", "0 Low — evidence-chain completeness only"],
  ["Fault mapping", faultReadback.fault_mapping_status],
  ["Fault status changes", faultReadback.fault_status_change_count],
  ["Next gate", seedState.next_gate],
  ["Authority boundary", "No scientific result, fault closure, monograph edit, operational authority, publication authority, commit, or push."],
];
const overviewInfo = addDataSheet(workbook, {
  name: "COMPOBS Overview",
  tableName: "COMPOBSOverviewTable",
  rows: overviewRows,
  freezeColumns: 1,
  columns: [
    { header: "Field", value: (row) => row[0], width: 38, wrap: true },
    { header: "Value", value: (row) => row[1], width: 100, wrap: true },
  ],
});
overviewInfo.sheet.getRange(`A2:A${overviewInfo.endRow}`).format.font.bold = true;
overviewInfo.sheet.getRange("B16:B17").format = { fill: COLORS.redLight, font: { bold: true, color: COLORS.red } };

const internalRows = internalAnchors.map((anchor) => ({ anchor, source: sourceById.get(anchor.source_id) || {} }));
addDataSheet(workbook, {
  name: "COMPOBS Internal",
  tableName: "COMPOBSInternalTable",
  rows: internalRows,
  freezeColumns: 3,
  columns: [
    { header: "Anchor ID", value: (row) => row.anchor.anchor_id, width: 24 },
    { header: "Source ID", value: (row) => row.anchor.source_id, width: 24 },
    { header: "Source Title", value: (row) => row.source.title, width: 58, wrap: true },
    { header: "Passage ID", value: (row) => row.anchor.passage_id, width: 28 },
    { header: "Source Path", value: (row) => row.anchor.source_path, width: 90, wrap: true },
    { header: "Source SHA-256", value: (row) => row.anchor.source_sha256, width: 46 },
    { header: "Line Start", value: (row) => row.anchor.line_start, width: 11 },
    { header: "Line End", value: (row) => row.anchor.line_end, width: 11 },
    { header: "Anchor Role", value: (row) => row.anchor.anchor_role, width: 34, wrap: true },
    { header: "Selection Reason", value: (row) => row.anchor.selection_reason, width: 76, wrap: true },
    { header: "Selection Status", value: (row) => row.anchor.selection_status, width: 48, wrap: true },
    { header: "Authority", value: (row) => row.source.authority, width: 18 },
  ],
});

const sourceRows = externalSources.map((source) => ({
  source,
  appraisal: appraisalById.get(source.source_id) || {},
  inherited: inheritedBySource.get(source.source_id) || {},
  roles: roleBySource.get(source.source_id) || source.roles || [],
}));
const sourcesInfo = addDataSheet(workbook, {
  name: "COMPOBS Sources",
  tableName: "COMPOBSSourcesTable",
  rows: sourceRows,
  freezeColumns: 2,
  columns: [
    { header: "Source ID", value: (row) => row.source.source_id, width: 34 },
    { header: "Citation", value: (row) => row.source.citation, width: 80, wrap: true },
    { header: "DOI", value: (row) => row.source.doi, width: 34 },
    { header: "Landing Page", value: (row) => row.source.landing_page_url, width: 52, wrap: true },
    { header: "Full Text URL", value: (row) => row.source.full_text_url, width: 58, wrap: true },
    { header: "Access", value: (row) => row.source.full_text_access, width: 24 },
    { header: "Roles", value: (row) => row.roles, width: 42, wrap: true },
    { header: "Inherited Citation ID", value: (row) => row.source.inherited_citation_id, width: 22 },
    { header: "Identity Status", value: (row) => row.inherited.identity_status, width: 24 },
    { header: "Full Text Status", value: (row) => row.appraisal.full_text_status, width: 22 },
    { header: "Locators", value: (row) => row.appraisal.locators, width: 42, wrap: true },
    { header: "Claim Fit", value: (row) => row.appraisal.claim_fit, width: 76, wrap: true },
    { header: "Limitation", value: (row) => row.appraisal.limitation, width: 76, wrap: true },
    { header: "Decision", value: (row) => row.appraisal.decision, width: 42, wrap: true },
  ],
});
sourcesInfo.sheet.getRange(`J2:J${sourcesInfo.endRow}`).conditionalFormats.add("containsText", { text: "FULL_TEXT_APPRAISED", format: { fill: COLORS.greenLight, font: { bold: true, color: COLORS.green } } });

const relationRows = edgeWarrants.map((warrant) => ({ warrant, edge: edgeById.get(warrant.edge_id) || {} }));
const relationInfo = addDataSheet(workbook, {
  name: "COMPOBS Relations",
  tableName: "COMPOBSRelationsTable",
  rows: relationRows,
  freezeColumns: 3,
  columns: [
    { header: "Warrant ID", value: (row) => row.warrant.warrant_id, width: 30 },
    { header: "Edge ID", value: (row) => row.warrant.edge_id, width: 28 },
    { header: "Claim Fragment", value: (row) => row.warrant.claim_fragment_id, width: 24 },
    { header: "Exact Internal Claim", value: (row) => row.warrant.exact_internal_claim, width: 86, wrap: true },
    { header: "External Source", value: (row) => row.warrant.external_source_id, width: 36 },
    { header: "Relation Type", value: (row) => row.warrant.relation_type, width: 38, wrap: true },
    { header: "Polarity", value: (row) => row.warrant.polarity, width: 24 },
    { header: "Warrant Class", value: (row) => row.warrant.warrant_class, width: 38, wrap: true },
    { header: "Positive Support?", value: (row) => row.warrant.positive_support_counting ? "Yes" : "No", width: 16 },
    { header: "Warrant Scope", value: (row) => row.warrant.warrant_scope, width: 84, wrap: true },
    { header: "Limitation", value: (row) => row.warrant.limitation, width: 84, wrap: true },
    { header: "Prohibited Inferences", value: (row) => row.warrant.prohibited_inferences, width: 84, wrap: true },
    { header: "Status", value: (row) => row.warrant.warrant_status, width: 42, wrap: true },
    { header: "Full Node Claim Supported", value: (row) => row.edge.full_node_claim_supported ? "Yes" : "No", width: 22 },
  ],
});
relationInfo.sheet.getRange(`I2:I${relationInfo.endRow}`).conditionalFormats.add("containsText", { text: "Yes", format: { fill: COLORS.greenLight, font: { bold: true, color: COLORS.green } } });
relationInfo.sheet.getRange(`I2:I${relationInfo.endRow}`).conditionalFormats.add("containsText", { text: "No", format: { fill: COLORS.blueLight, font: { bold: true, color: COLORS.navy2 } } });
relationInfo.sheet.getRange(`N2:N${relationInfo.endRow}`).format = { fill: COLORS.redLight, font: { bold: true, color: COLORS.red } };

const claimsInfo = addDataSheet(workbook, {
  name: "COMPOBS Claims",
  tableName: "COMPOBSClaimsTable",
  rows: claimStatus,
  freezeColumns: 2,
  columns: [
    { header: "Claim ID", value: "claim_id", width: 25 },
    { header: "Exact Claim", value: "exact_claim", width: 88, wrap: true },
    { header: "Status", value: "status", width: 58, wrap: true },
    { header: "Edge Warrant IDs", value: "edge_warrant_ids", width: 56, wrap: true },
    { header: "Warrant Classes", value: "warrant_classes", width: 40, wrap: true },
    { header: "Positive Edges", value: "positive_edge_warrant_count", width: 14 },
    { header: "Boundary Edges", value: "boundary_edge_warrant_count", width: 15 },
    { header: "Claim Warrant Granted", value: (row) => row.claim_warrant_granted ? "Yes" : "No", width: 20 },
    { header: "Warrant Scope", value: "warrant_scope", width: 84, wrap: true },
    { header: "Remaining Gap", value: "remaining_gap", width: 84, wrap: true },
    { header: "Prohibited Inferences", value: "prohibited_inferences", width: 84, wrap: true },
    { header: "Brittleness Effect", value: "brittleness_effect", width: 44, wrap: true },
  ],
});
claimsInfo.sheet.getRange(`H2:H${claimsInfo.endRow}`).conditionalFormats.add("containsText", { text: "Yes", format: { fill: COLORS.greenLight, font: { bold: true, color: COLORS.green } } });
claimsInfo.sheet.getRange(`H2:H${claimsInfo.endRow}`).conditionalFormats.add("containsText", { text: "No", format: { fill: COLORS.redLight, font: { bold: true, color: COLORS.red } } });

const boundariesInfo = addDataSheet(workbook, {
  name: "COMPOBS Boundaries",
  tableName: "COMPOBSBoundariesTable",
  rows: boundaries,
  freezeColumns: 2,
  columns: [
    { header: "Boundary ID", value: "boundary_id", width: 22 },
    { header: "Formulation", value: "formulation", width: 92, wrap: true },
    { header: "Decision", value: "decision", width: 40, wrap: true },
    { header: "Reason", value: "reason", width: 76, wrap: true },
    { header: "Passage IDs", value: "passage_ids", width: 52, wrap: true },
    { header: "Warrant Status", value: "warrant_status", width: 22 },
    { header: "Review Recommendation", value: "review_recommendation", width: 34, wrap: true },
    { header: "Integration Status", value: "integration_status", width: 42, wrap: true },
  ],
});
boundariesInfo.sheet.getRange(`F2:F${boundariesInfo.endRow}`).format = { fill: COLORS.redLight, font: { bold: true, color: COLORS.red } };

const combopsBrittle = brittleness.find((row) => row.node_id === "COMPOBS-1");
const nodeSheet = workbook.worksheets.getItem("Node Brittleness");
const nodeTable = nodeSheet.tables.items[0];
const nodeRow = [
  combopsBrittle.node_id,
  combopsBrittle.title,
  combopsBrittle.family,
  combopsBrittle.claim_type,
  combopsBrittle.evidence_stage,
  combopsBrittle.priority_tier,
  combopsBrittle.review_stream,
  combopsBrittle.internal_candidate_passages,
  combopsBrittle.internal_candidate_sources,
  combopsBrittle.exact_phrase_passages,
  combopsBrittle.strong_semantic_passages,
  combopsBrittle.best_internal_strength,
  combopsBrittle.resolved_internal_reference_count,
  combopsBrittle.direct_external_candidates,
  combopsBrittle.paper_level_inherited_candidates,
  combopsBrittle.external_discovery_candidates,
  combopsBrittle.total_external_candidates,
  combopsBrittle.candidate_role_count,
  combopsBrittle.measurement_method_candidates,
  combopsBrittle.rival_limitation_candidates,
  ...Array(10).fill(""),
  combopsBrittle.appraisal_gate,
  combopsBrittle.warrant_status,
  combopsBrittle.recommended_next_action,
  combopsBrittle.interpretation_boundary,
];
nodeTable.rows.add(null, [nodeRow]);
nodeSheet.getRange("U176:AB176").values = [[0, 0, 0, 0, 0, 0, 0, 0]];
nodeSheet.getRange("AC176").formulas = [["=SUM(U176:AB176)"]];
nodeSheet.getRange("AD176").formulas = [[`=IF(AC176>=75,"Critical",IF(AC176>=50,"High",IF(AC176>=25,"Medium","Low")))`]];
nodeSheet.getRange("U176:AH176").format.fill = COLORS.tealLight;
nodeSheet.getRange("AF176").format = { fill: COLORS.redLight, font: { bold: true, color: COLORS.red } };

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
  row.combops_integration_status,
  row.score_interpretation,
]);
const rerankSheet = workbook.worksheets.getItem("Critical Rerank");
rerankSheet.getRange("A1:M76").values = [[
  "Critical Rank", "Eligible Rank", "Node ID", "Title", "Score", "Band", "Priority Tier", "Review Stream", "Review State", "Prior Review Package", "Routing Disposition", "COMPOBS Integration", "Score Interpretation",
], ...criticalRows];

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
routingSheet.getRange("A1:H4").values = [["Route ID", "Route Class", "Status", "Target", "Reason", "Provisional Node Cluster", "Score Effect", "Next Action"], ...routingRows];
routingSheet.getRange("G2:G4").format = { fill: COLORS.redLight, font: { bold: true, color: COLORS.red } };

const dashboard = workbook.worksheets.getItem("Dashboard");
dashboard.getRange("A1").values = [["Epistemic Array Evidence Seed v0.5"]];
dashboard.getRange("A3").values = [["Frozen v0.4 seed → accepted COMPOBS-1 constrained integration → v0.5 rebuild → next bounded Critical-band selection"]];
dashboard.getRange("A6").formulas = [["=COUNTA('Node Brittleness'!$A$2:$A$176)"]];
dashboard.getRange("C6").formulas = [["=COUNTA('Internal Sources'!$A$2:$A$49)+COUNTA('COMPOBS Internal'!$B$2:$B$17)/2"]];
dashboard.getRange("E6").values = [[54]];
dashboard.getRange("G6").formulas = [["=COUNTA('Claim Passages'!$A$2:$A$1383)+COUNTA('COMPOBS Internal'!$A$2:$A$17)"]];
dashboard.getRange("A10").formulas = [["=COUNTA('Inherited Refs'!$A$2:$A$826)+20"]];
dashboard.getRange("C10").formulas = [["=COUNTA('External Sources'!$A$2:$A$1446)+COUNTA('COMPOBS Sources'!$A$2:$A$26)"]];
dashboard.getRange("E10").formulas = [["=COUNTA('Reading List'!$A$2:$A$1811)+COUNTA('COMPOBS Sources'!$A$2:$A$26)"]];
dashboard.getRange("G10").values = [["39 / 30"]];
dashboard.getRange("K5:K8").formulas = [
  ["=COUNTIF('Node Brittleness'!$AD$2:$AD$176,J5)"],
  ["=COUNTIF('Node Brittleness'!$AD$2:$AD$176,J6)"],
  ["=COUNTIF('Node Brittleness'!$AD$2:$AD$176,J7)"],
  ["=COUNTIF('Node Brittleness'!$AD$2:$AD$176,J8)"],
];
dashboard.getRange("A13").values = [["Claim boundary: v0.5 admits COMPOBS-1 as a constrained research node with 13 exact relation warrants (7 positive bounded; 6 non-positive boundary), 4 bounded claim warrants, 9 claim withholdings, and no composite node warrant. Its 0 Low score is evidence-chain completeness only, not truth or scientific validity."]];
dashboard.getRange("A18").values = [["Read COMPOBS Overview, Internal, Sources, Relations, Claims, and Boundaries together before interpreting COMPOBS-1 or selecting new work."]];
dashboard.getRange("J27").values = [["Current gate: v0.5 contains 175 nodes. COMPOBS-1 is integrated at 0 Low with no node warrant and no fault mapping. The Critical band remains 75 nodes, with 66 eligible for a new bounded review. No selection, fault change, monograph edit, commit, or push has been executed."]];

const protocol = workbook.worksheets.getItem("Protocol");
protocol.getRange("A1").values = [["Epistemic Array Review Protocol v0.5"]];
protocol.getRange("A5").values = [["This workbook preserves the frozen v0.4 seed and adds the accepted constrained COMPOBS-1 canonical integration. Internal lineage, external appraisals, exact relation warrants, bounded claim decisions, composite node status, fault status, and the initial evidence-chain baseline remain separate."]];
protocol.getRange("A23").values = [["The score still sums eight evidence-chain incompleteness components. COMPOBS-1 begins at 0 Low because the generic coverage buckets are populated. That is not a truth claim, scientific result, construct-validity result, node warrant, fault closure, publication authority, or action authority."]];
protocol.getRange("A29").values = [["Open boundary: COMPOBS-1 has 13 exact relation warrants and 4 bounded claim warrants, but 9 claims and the composite node remain unwarranted. No controlled benchmark establishes the full node, no fault is mapped, and the next gate is a separate bounded Critical-band selection."]];

const releaseRows = [
  ["Package", "epistemic-array-evidence-seed-v0.5"],
  ["Status", seedState.status],
  ["Base seed", seedState.base_seed_version],
  ["Nodes", seedState.nodes],
  ["Graph internal sources", seedState.graph_sources],
  ["Graph internal lineage edges", seedState.graph_internal_edges],
  ["COMPOBS internal sources", seedState.combops.internal_sources],
  ["COMPOBS internal anchors", seedState.combops.internal_anchors],
  ["COMPOBS appraised external sources", seedState.combops.external_sources_appraised],
  ["COMPOBS edge warrants", seedState.combops.edge_warrants],
  ["COMPOBS bounded claim warrants", seedState.combops.bounded_claim_warrants],
  ["COMPOBS withheld claims", seedState.combops.withheld_claim_warrants],
  ["COMPOBS node warrants", seedState.combops.node_warrants],
  ["COMPOBS initial brittleness", `${seedState.combops.initial_brittleness_score} ${seedState.combops.initial_brittleness_band}`],
  ["Critical nodes", seedState.critical_nodes],
  ["Eligible Critical nodes", seedState.critical_nodes_eligible_for_new_review],
  ["Fault status", seedState.fault_status],
  ["Next gate", seedState.next_gate],
  ["Authority boundary", "No scientific result, fault closure, monograph edit, action authority, publication authority, commit, push, or v0.4 mutation."],
];
for (const binding of seedState.parent_bindings) releaseRows.push([`Parent: ${binding.path}`, binding.sha256]);
const releaseSheet = workbook.worksheets.getItem("Release State");
for (const table of [...releaseSheet.tables.items]) table.delete();
releaseSheet.getRange("A1:B40").clear({ applyTo: "contents" });
releaseSheet.getRange(`A1:B${releaseRows.length + 1}`).values = [["Field", "Value"], ...releaseRows];
releaseSheet.getRange(`A1:B${releaseRows.length + 1}`).format = {
  font: { name: "Aptos", size: 9, color: COLORS.navy2 },
  verticalAlignment: "top",
  wrapText: true,
  borders: { preset: "all", style: "thin", color: COLORS.border },
};
releaseSheet.getRange("A1:B1").format = { fill: COLORS.navy, font: { name: "Aptos Display", size: 10, bold: true, color: COLORS.white } };
releaseSheet.getRange(`A2:A${releaseRows.length + 1}`).format.font.bold = true;
releaseSheet.tables.add(`A1:B${releaseRows.length + 1}`, true, "ReleaseStateV05Table").style = "TableStyleMedium2";

await fs.mkdir(PREVIEW, { recursive: true });
const inspect = await workbook.inspect({ kind: "workbook,sheet,table", maxChars: 26000, tableMaxRows: 4, tableMaxCols: 10, tableMaxCellChars: 90 });
await fs.writeFile(path.join(OUT, "epistemic-array-evidence-seed-v0.5.xlsx.inspect.ndjson"), inspect.ndjson || String(inspect), "utf8");
await fs.writeFile(path.join(PREVIEW, "workbook-inspect.ndjson"), inspect.ndjson || String(inspect), "utf8");
const dashboardInspect = await workbook.inspect({ kind: "region", sheetId: "Dashboard", range: "A1:P30", maxChars: 7000 });
await fs.writeFile(path.join(PREVIEW, "dashboard-inspect.ndjson"), dashboardInspect.ndjson || String(dashboardInspect), "utf8");
const combopsInspect = await workbook.inspect({ kind: "region", sheetId: "Node Brittleness", range: "A176:AH176", maxChars: 7000 });
await fs.writeFile(path.join(PREVIEW, "combops-node-inspect.ndjson"), combopsInspect.ndjson || String(combopsInspect), "utf8");
const errors = await workbook.inspect({
  kind: "match",
  searchTerm: "#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A",
  options: { useRegex: true, maxResults: 300 },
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
  ["Node Brittleness", "A170:AH176"],
  ["COMPOBS Overview", "A1:B21"],
  ["COMPOBS Internal", "A1:L17"],
  ["COMPOBS Sources", "A1:N12"],
  ["COMPOBS Relations", "A1:N14"],
  ["COMPOBS Claims", "A1:L14"],
  ["COMPOBS Boundaries", "A1:H10"],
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
  nodes: brittleness.length,
  combopsExternalSources: externalSources.length,
  combopsEdgeWarrants: edgeWarrants.length,
  combopsClaimWarrants: claimStatus.filter((row) => row.claim_warrant_granted === true).length,
  combopsNodeWarrants: nodeStatus.filter((row) => row.node_warrant_granted === true).length,
  criticalNodes: rerank.filter((row) => row.brittleness_band === "Critical").length,
}, null, 2));

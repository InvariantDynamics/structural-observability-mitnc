import fs from "node:fs/promises";
import path from "node:path";
import { FileBlob, SpreadsheetFile } from "@oai/artifact-tool";

const ROOT = process.env.EA_ROOT || process.cwd();
const MONOGRAPH = path.join(ROOT, "projects/structural-observability-theory/research-monograph");
const OUT = process.env.EA_OUT || path.join(MONOGRAPH, "epistemic-array-evidence-seed-v0.7/artifacts");
const BASE_WORKBOOK = process.env.EA_BASE_WORKBOOK || path.join(MONOGRAPH, "epistemic-array-evidence-seed-v0.6/artifacts/epistemic-array-evidence-seed-v0.6.xlsx");
const OUTPUT_FILE = process.env.EA_WORKBOOK || path.join(ROOT, "outputs/01a0218e-3f3a-7431-9e68-9b3894c0240f/epistemic-array-evidence-seed-v0.7.xlsx");
const PREVIEW = process.env.EA_PREVIEW || path.join(ROOT, "work/epistemic-array-evidence-seed-v0.7/previews");

const COLORS = {
  navy: "#102A43", navy2: "#243B53", teal: "#0F766E", tealLight: "#D9F0ED",
  blueLight: "#E8F1F8", red: "#B42318", redLight: "#FEE4E2",
  amber: "#B54708", amberLight: "#FEF0C7", green: "#027A48", greenLight: "#D1FADF",
  border: "#CBD2D9", white: "#FFFFFF",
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
    font: { name: "Aptos", size: 9, color: COLORS.navy2 }, verticalAlignment: "top",
    borders: { preset: "all", style: "thin", color: COLORS.border },
  };
  sheet.getRange(`A1:${endCol}1`).format = {
    fill: COLORS.navy, font: { name: "Aptos Display", size: 10, bold: true, color: COLORS.white },
    verticalAlignment: "center", wrapText: true,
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
  if (config.bodyRowHeight && endRow > 1) {
    sheet.getRange(`A2:${endCol}${endRow}`).format.rowHeight = config.bodyRowHeight;
  }
  sheet.freezePanes.freezeRows(1);
  if (config.freezeColumns) sheet.freezePanes.freezeColumns(config.freezeColumns);
  const table = sheet.tables.add(`A1:${endCol}${endRow}`, true, config.tableName);
  table.style = config.tableStyle || "TableStyleMedium2";
  table.showFilterButton = true;
  return { sheet, endRow, endCol };
}

function replaceSimpleSheet(sheet, tableName, headers, rows, endCol) {
  for (const table of [...sheet.tables.items]) table.delete();
  sheet.getRange(`A1:${endCol}${Math.max(rows.length + 6, 80)}`).clear({ applyTo: "contents" });
  sheet.getRange(`A1:${endCol}${rows.length + 1}`).values = [headers, ...rows.map((row) => row.map(normalizeCell))];
  sheet.tables.add(`A1:${endCol}${rows.length + 1}`, true, tableName).style = "TableStyleMedium2";
}

const [
  brittleness, rerank, routing, sources, passages, claims, routes, promotions, reading, boundaries, nodeStatus,
] = await Promise.all([
  loadJsonl("node-brittleness.jsonl"),
  loadJsonl("critical-band-rerank-v0.7.jsonl"),
  loadJsonl("critical-band-routing-v0.7.jsonl"),
  loadJsonl("phf-pbro-ebcl-internal-sources.jsonl"),
  loadJsonl("phf-pbro-ebcl-internal-passages.jsonl"),
  loadJsonl("phf-pbro-ebcl-claim-fragments.jsonl"),
  loadJsonl("phf-pbro-ebcl-claim-node-routes.jsonl"),
  loadJsonl("phf-pbro-ebcl-node-promotions.jsonl"),
  loadJsonl("phf-pbro-ebcl-priority-reading-candidates.jsonl"),
  loadJsonl("phf-pbro-ebcl-open-exclusions.jsonl"),
  loadJsonl("node-warrant-status.jsonl"),
]);
const seedState = JSON.parse(await fs.readFile(path.join(OUT, "seed-state-v0.7.json"), "utf8"));
const workbook = await SpreadsheetFile.importXlsx(await FileBlob.load(BASE_WORKBOOK));

const overviewRows = [
  ["Parent seed", "v0.6 — frozen and byte-bound"],
  ["Promoted canonical nodes", promotions.map((row) => row.canonical_node_id).join("; ")],
  ["Hash-verified internal PDFs", sources.length],
  ["Accepted page passages", passages.length],
  ["Accepted internal claim fragments", claims.length],
  ["Accepted claim-to-node routes", routes.length],
  ["Accepted review decisions", 294],
  ["Staged external reading candidates", reading.length],
  ["External identities verified", 0],
  ["External full texts appraised", 0],
  ["Typed external edges", 0],
  ["Claim warrants", 0],
  ["Node warrants", 0],
  ["Existing v0.6 brittleness rows changed", 0],
  ["New-node initial baselines", "6 × 65 High"],
  ["Fault status", seedState.fault_status],
  ["Next gate", seedState.next_gate],
  ["Authority boundary", "Internal provenance and routing only; no scientific validation, runtime activation, fault closure, protected-effect authority, publication authority, commit, push, or merge."],
];
const overview = addDataSheet(workbook, {
  name: "PHF-PBRO-EBCL Overview", tableName: "PHFPBROEBCLOverviewTable",
  rows: overviewRows.map(([field, value]) => ({ field, value })),
  columns: [
    { header: "Field", value: "field", width: 40 },
    { header: "Value", value: "value", width: 100, wrap: true },
  ],
});
overview.sheet.getRange(`A2:A${overview.endRow}`).format.font.bold = true;
overview.sheet.getRange("B10:B14").format = { fill: COLORS.redLight, font: { bold: true, color: COLORS.red } };
overview.sheet.getRange("B16:B16").format = { fill: COLORS.tealLight, font: { bold: true, color: COLORS.teal } };
overview.sheet.getRange("B18:B19").format = { fill: COLORS.amberLight, font: { bold: true, color: COLORS.amber } };

addDataSheet(workbook, {
  name: "PHF-PBRO-EBCL Sources", tableName: "PHFPBROEBCLSourcesTable", rows: sources, freezeColumns: 3, bodyRowHeight: 36,
  columns: [
    { header: "Source ID", value: "source_id", width: 28 },
    { header: "Family", value: "family", width: 10 },
    { header: "Title", value: "title", width: 52, wrap: true },
    { header: "Version", value: "version", width: 12 },
    { header: "Date", value: "date", width: 14 },
    { header: "Pages", value: "page_count", width: 10, numberFormat: "0" },
    { header: "Passages", value: "passage_count", width: 12, numberFormat: "0" },
    { header: "Durable Path", value: "path", width: 88, wrap: true },
    { header: "SHA-256", value: "sha256", width: 68 },
    { header: "Available", value: "available", width: 12 },
    { header: "Source State", value: "source_state", width: 36, wrap: true },
    { header: "Maturity Boundary", value: "maturity_boundary", width: 84, wrap: true },
    { header: "Review Status", value: "review_status", width: 36, wrap: true },
    { header: "Warrant Status", value: "warrant_status", width: 18 },
  ],
});

addDataSheet(workbook, {
  name: "PHF-PBRO-EBCL Passages", tableName: "PHFPBROEBCLPassagesTable", rows: passages, freezeColumns: 3, bodyRowHeight: 72,
  columns: [
    { header: "Passage ID", value: "passage_id", width: 30 },
    { header: "Source ID", value: "source_id", width: 28 },
    { header: "Title", value: "title", width: 48, wrap: true },
    { header: "PDF Page", value: "pdf_page", width: 12, numberFormat: "0" },
    { header: "Locator", value: "locator", width: 16 },
    { header: "Role", value: "section", width: 28 },
    { header: "Passage Text", value: "text", width: 110, wrap: true },
    { header: "Text SHA-256", value: "text_sha256", width: 68 },
    { header: "Review Status", value: "review_status", width: 34, wrap: true },
    { header: "Warrant Status", value: "warrant_status", width: 20 },
  ],
});

addDataSheet(workbook, {
  name: "PHF-PBRO-EBCL Claims", tableName: "PHFPBROEBCLClaimsTable", rows: claims, freezeColumns: 3, bodyRowHeight: 72,
  columns: [
    { header: "Claim ID", value: "claim_id", width: 20 },
    { header: "Source ID", value: "source_id", width: 28 },
    { header: "Passage ID", value: "passage_id", width: 30 },
    { header: "Candidate Nodes", value: "candidate_node_ids", width: 42, wrap: true },
    { header: "Claim Type", value: "claim_type", width: 28 },
    { header: "Claim Summary", value: "claim_summary", width: 90, wrap: true },
    { header: "Locator", value: "locator", width: 16 },
    { header: "Source Excerpt", value: "source_excerpt", width: 96, wrap: true },
    { header: "Claim Boundary", value: "claim_boundary", width: 86, wrap: true },
    { header: "Adjudication", value: "adjudication_status", width: 34, wrap: true },
    { header: "Support Status", value: "support_status", width: 36, wrap: true },
    { header: "Claim Warrant Granted", value: "claim_warrant_granted", width: 22 },
    { header: "Typed Edge Created", value: "typed_edge_created", width: 18 },
    { header: "Warrant Status", value: "warrant_status", width: 34, wrap: true },
  ],
});

addDataSheet(workbook, {
  name: "PHF-PBRO-EBCL Routes", tableName: "PHFPBROEBCLRoutesTable", rows: routes, freezeColumns: 4, bodyRowHeight: 54,
  columns: [
    { header: "Mapping ID", value: "mapping_id", width: 34 },
    { header: "Node", value: "node_id", width: 12 },
    { header: "Claim", value: "claim_id", width: 20 },
    { header: "Source", value: "source_id", width: 28 },
    { header: "Passage", value: "passage_id", width: 30 },
    { header: "Node Title", value: "claim_title", width: 54, wrap: true },
    { header: "Fit Class", value: "fit_class", width: 34, wrap: true },
    { header: "Mapping Role", value: "mapping_role", width: 34, wrap: true },
    { header: "Candidate Strength", value: "candidate_strength", width: 42, wrap: true },
    { header: "Passage Text", value: "passage_text", width: 100, wrap: true },
    { header: "Claim Boundary", value: "claim_boundary", width: 80, wrap: true },
    { header: "Node Status", value: "node_status", width: 24 },
    { header: "Review Status", value: "review_status", width: 44, wrap: true },
    { header: "Typed Edge Created", value: "typed_edge_created", width: 18 },
    { header: "Warrant Status", value: "warrant_status", width: 18 },
  ],
});

const newNodeStatus = nodeStatus.filter((row) => promotions.some((promotion) => promotion.canonical_node_id === row.node_id));
const promotionByNode = new Map(promotions.map((row) => [row.canonical_node_id, row]));
addDataSheet(workbook, {
  name: "PHF-PBRO-EBCL Nodes", tableName: "PHFPBROEBCLNodesTable", rows: newNodeStatus, freezeColumns: 2, bodyRowHeight: 44,
  columns: [
    { header: "Canonical Node", value: "node_id", width: 16 },
    { header: "Source Proposal", value: (row) => promotionByNode.get(row.node_id)?.source_node_id, width: 22 },
    { header: "Title", value: "node_title", width: 62, wrap: true },
    { header: "Promotion Status", value: (row) => promotionByNode.get(row.node_id)?.promotion_status, width: 24 },
    { header: "Claims", value: "claim_fragment_count", width: 10, numberFormat: "0" },
    { header: "Accepted Routes", value: "accepted_internal_route_count", width: 16, numberFormat: "0" },
    { header: "Evidence Stage", value: "evidence_stage_after", width: 54, wrap: true },
    { header: "Node Warrant", value: "node_warrant_granted", width: 16 },
    { header: "Status", value: "status", width: 54, wrap: true },
    { header: "Noncomposition Boundary", value: "noncomposition_boundary", width: 80, wrap: true },
    { header: "Remaining Gap", value: "remaining_gap", width: 86, wrap: true },
  ],
});

addDataSheet(workbook, {
  name: "PHF-PBRO-EBCL Reading", tableName: "PHFPBROEBCLReadingTable", rows: reading, freezeColumns: 2, bodyRowHeight: 36,
  columns: [
    { header: "External Source ID", value: "external_source_id", width: 32 },
    { header: "Priority", value: "priority", width: 10, numberFormat: "0" },
    { header: "Candidate Nodes", value: "candidate_node_ids", width: 40, wrap: true },
    { header: "Source Family", value: "source_family", width: 14 },
    { header: "Citation Candidate", value: "citation_candidate", width: 72, wrap: true },
    { header: "DOI Candidate", value: "doi_candidate", width: 28 },
    { header: "Fit Class", value: "fit_class", width: 34, wrap: true },
    { header: "Discovery Path", value: "discovery_path", width: 48, wrap: true },
    { header: "Identity Verification", value: "identity_verification", width: 32, wrap: true },
    { header: "Full-text Appraisal", value: "full_text_appraisal_status", width: 26 },
    { header: "Support Status", value: "support_status", width: 20 },
    { header: "Typed Edge", value: "typed_edge_created", width: 14 },
    { header: "Warrant Status", value: "warrant_status", width: 18 },
  ],
});

const boundaryRows = [
  ...boundaries,
  {
    item_id: "BOUNDARY-V07-AUTHORITY", item: "Authority ceiling",
    disposition: "PRESERVED",
    reason: "Internal provenance and routing do not create independent external support, scientific validation, runtime activation, fault closure, action authority, publication authority, commit, push, or merge.",
  },
  {
    item_id: "BOUNDARY-V07-BRITTLENESS", item: "Existing-node brittleness",
    disposition: "PRESERVED_175_ROWS_UNCHANGED",
    reason: "Accepted internal routes alone do not satisfy the external appraisal gate required for recalculation.",
  },
];
addDataSheet(workbook, {
  name: "PHF-PBRO-EBCL Boundaries", tableName: "PHFPBROEBCLBoundariesTable", rows: boundaryRows, bodyRowHeight: 54,
  columns: [
    { header: "Item ID", value: "item_id", width: 34 },
    { header: "Item", value: "item", width: 78, wrap: true },
    { header: "Disposition", value: "disposition", width: 48, wrap: true },
    { header: "Reason / Boundary", value: "reason", width: 100, wrap: true },
  ],
});

// Rebuild the canonical brittleness sheet so all 181 nodes are present and each score remains formula-derived.
const brittleSheet = workbook.worksheets.getItem("Node Brittleness");
for (const table of [...brittleSheet.tables.items]) table.delete();
brittleSheet.getRange("A1:AH190").clear({ applyTo: "contents" });
const brittleHeaders = [
  "Node ID", "Claim / Node", "Family", "Claim Type", "Evidence Stage", "Priority", "Review Stream",
  "Internal Passages", "Internal Sources", "Exact Phrase", "Strong Semantic", "Best Internal Strength",
  "Resolved Internal Refs", "Direct External", "Paper-level Inherited", "External Discovery", "Total External",
  "Candidate Roles", "Method Candidates", "Rival / Limitation", "Internal Gap", "Citation Gap", "Direct External Gap",
  "Method Gap", "Rival Gap", "Role Diversity Gap", "Candidate Volume Gap", "Inherited Provenance Gap",
  "Brittleness Score", "Band", "Appraisal Gate", "Warrant Status", "Recommended Next Action", "Interpretation Boundary",
];
brittleSheet.getRange("A1:AH1").values = [brittleHeaders];
const brittleValues = brittleness.map((row) => [
  row.node_id, row.title, row.family, row.claim_type, row.evidence_stage, row.priority_tier, row.review_stream,
  row.internal_candidate_passages, row.internal_candidate_sources, row.exact_phrase_passages, row.strong_semantic_passages,
  row.best_internal_strength, row.resolved_internal_reference_count, row.direct_external_candidates,
  row.paper_level_inherited_candidates, row.external_discovery_candidates, row.total_external_candidates,
  row.candidate_role_count, row.measurement_method_candidates, row.rival_limitation_candidates,
  row.internal_grounding_gap, row.citation_resolution_gap, row.direct_external_gap, row.method_gap, row.rival_gap,
  row.role_diversity_gap, row.candidate_volume_gap, row.inherited_provenance_gap,
]);
brittleSheet.getRange(`A2:AB${brittleness.length + 1}`).values = brittleValues;
brittleSheet.getRange(`AC2:AC${brittleness.length + 1}`).formulas = brittleness.map((_, index) => [`=SUM(U${index + 2}:AB${index + 2})`]);
brittleSheet.getRange(`AD2:AD${brittleness.length + 1}`).formulas = brittleness.map((_, index) => [`=IF(AC${index + 2}>=75,"Critical",IF(AC${index + 2}>=50,"High",IF(AC${index + 2}>=25,"Medium","Low")))`]);
brittleSheet.getRange(`AE2:AH${brittleness.length + 1}`).values = brittleness.map((row) => [row.appraisal_gate, row.warrant_status, row.recommended_next_action, row.interpretation_boundary]);
brittleSheet.tables.add(`A1:AH${brittleness.length + 1}`, true, "NodeBrittlenessV07Table").style = "TableStyleMedium2";
brittleSheet.getRange(`A1:AH${brittleness.length + 1}`).format = {
  font: { name: "Aptos", size: 9, color: COLORS.navy2 }, verticalAlignment: "top",
  borders: { preset: "all", style: "thin", color: COLORS.border },
};
brittleSheet.getRange("A1:AH1").format = { fill: COLORS.navy, font: { name: "Aptos Display", size: 10, bold: true, color: COLORS.white }, wrapText: true };
brittleSheet.getRange(`U2:AH${brittleness.length + 1}`).format.wrapText = true;
brittleSheet.getRange(`AC2:AD${brittleness.length + 1}`).format = { fill: COLORS.blueLight, font: { bold: true, color: COLORS.navy } };
brittleSheet.freezePanes.freezeRows(1);
brittleSheet.freezePanes.freezeColumns(2);

const criticalRows = rerank.filter((row) => row.brittleness_band === "Critical").map((row) => [
  row.critical_rank, row.eligible_rank, row.node_id, row.title, row.brittleness_score, row.brittleness_band,
  row.priority_tier, row.review_stream, row.review_state, row.prior_review_package, row.routing_disposition,
  row.integration_status, row.score_interpretation,
]);
replaceSimpleSheet(workbook.worksheets.getItem("Critical Rerank"), "CriticalRerankV07Table", [
  "Critical Rank", "Eligible Rank", "Node ID", "Title", "Score", "Band", "Priority Tier", "Review Stream",
  "Review State", "Prior Review Package", "Routing Disposition", "Integration Status", "Score Interpretation",
], criticalRows, "M");

const routingRows = routing.map((row) => [
  row.route_id, row.route_class, row.status, row.target, row.reason, row.provisional_node_cluster, row.score_effect, row.next_action,
]);
replaceSimpleSheet(workbook.worksheets.getItem("Routing State"), "RoutingStateV07Table", [
  "Route ID", "Route Class", "Status", "Target", "Reason", "Provisional Node Cluster", "Score Effect", "Next Action",
], routingRows, "H");

const dashboard = workbook.worksheets.getItem("Dashboard");
dashboard.getRange("A1").values = [["Epistemic Array Evidence Seed v0.7"]];
dashboard.getRange("A3").values = [["Frozen v0.6 seed → accepted PHF/PBRO/EBCL internal evidence → explicit six-node promotion → staged external appraisal gate"]];
dashboard.getRange("A6").values = [[181]];
dashboard.getRange("C6").values = [[69]];
dashboard.getRange("E6").values = [[67]];
dashboard.getRange("G6").values = [[1507]];
dashboard.getRange("E9").values = [["READING EDGES + STAGED"]];
dashboard.getRange("E10").values = [[1897]];
dashboard.getRange("J5:K8").values = [["Critical", 72], ["High", 51], ["Medium", 51], ["Low", 7]];
dashboard.getRange("A13").values = [["Claim boundary: v0.7 integrates 13 hash-verified internal PDFs, 81 passages, 33 claim fragments, 109 accepted routes, and six canonical node promotions. The 48 external entries remain unverified and unappraised; no typed external edge, claim warrant, node warrant, or validity claim is created."]];
dashboard.getRange("A18").values = [["Read all eight PHF-PBRO-EBCL sheets together. Internal acceptance establishes corpus provenance and routing, not independent support or scientific validation."]];
dashboard.getRange("J27").values = [["Current gate: resolve and deduplicate 48 external candidates, inspect full text, and adjudicate typed source edges. The 175 existing brittleness rows remain unchanged; six new nodes begin at 65 High. No Critical-band selection, fault change, monograph edit, commit, push, or merge has been executed."]];

const protocol = workbook.worksheets.getItem("Protocol");
protocol.getRange("A1").values = [["Epistemic Array Review Protocol v0.7"]];
protocol.getRange("A5").values = [["This workbook preserves v0.6 and integrates the accepted PHF/PBRO/EBCL internal evidence through explicit node-ID promotion and separate provenance, claim, route, reading, and boundary ledgers."]];
protocol.getRange("A23").values = [["Brittleness remains the sum of eight evidence-chain incompleteness components. Six new 65 High baselines are initial routing instruments. Existing scores are not recalculated from internal acceptance alone."]];
protocol.getRange("A29").values = [["Open boundary: 48 external candidates still require identity resolution, deduplication, full-text appraisal, and typed-edge adjudication. Candidates are not sources; sources are not edges; edges are not claim warrants; claim warrants do not compose automatically into node warrant."]];

const releaseRows = [
  ["Package", "epistemic-array-evidence-seed-v0.7"], ["Status", seedState.status], ["Base seed", seedState.base_seed_version],
  ["Nodes", seedState.nodes], ["Graph internal sources", seedState.graph_sources], ["Graph internal lineage edges", seedState.graph_internal_edges],
  ["Core internal sources", seedState.internal_sources], ["Core internal passages", seedState.internal_passages], ["Core claim-passage mappings", seedState.internal_mappings],
  ["PHF/PBRO/EBCL internal sources", seedState.phf_pbro_ebcl.sources], ["PHF/PBRO/EBCL passages", seedState.phf_pbro_ebcl.passages],
  ["PHF/PBRO/EBCL claims", seedState.phf_pbro_ebcl.claims], ["PHF/PBRO/EBCL routes", seedState.phf_pbro_ebcl.routes],
  ["Promoted nodes", seedState.phf_pbro_ebcl.nodes], ["Staged external candidates", seedState.phf_pbro_ebcl.external_candidates],
  ["Typed external edges", 0], ["Claim warrants", 0], ["Node warrants", 0],
  ["Brittleness bands", JSON.stringify(seedState.brittleness_bands)], ["Critical nodes", seedState.critical_nodes],
  ["Eligible Critical nodes", seedState.critical_nodes_eligible_for_new_review], ["Fault status", seedState.fault_status],
  ["Next gate", seedState.next_gate],
  ["Authority boundary", "No scientific result, runtime activation, external warrant, whole-node warrant, fault closure, monograph edit, action authority, publication authority, commit, push, or merge."],
];
for (const binding of seedState.parent_bindings) releaseRows.push([`Parent: ${binding.path}`, binding.sha256]);
const releaseSheet = workbook.worksheets.getItem("Release State");
replaceSimpleSheet(releaseSheet, "ReleaseStateV07Table", ["Field", "Value"], releaseRows, "B");
releaseSheet.getRange(`A1:B${releaseRows.length + 1}`).format = {
  font: { name: "Aptos", size: 9, color: COLORS.navy2 }, verticalAlignment: "top", wrapText: true,
  borders: { preset: "all", style: "thin", color: COLORS.border },
};
releaseSheet.getRange("A1:B1").format = { fill: COLORS.navy, font: { name: "Aptos Display", size: 10, bold: true, color: COLORS.white } };
releaseSheet.getRange(`A2:A${releaseRows.length + 1}`).format.font.bold = true;

await fs.mkdir(PREVIEW, { recursive: true });
await fs.mkdir(path.dirname(OUTPUT_FILE), { recursive: true });
const inspect = await workbook.inspect({ kind: "workbook,sheet,table", maxChars: 48000, tableMaxRows: 4, tableMaxCols: 10, tableMaxCellChars: 90 });
await fs.writeFile(path.join(OUT, "epistemic-array-evidence-seed-v0.7.xlsx.inspect.ndjson"), inspect.ndjson || String(inspect), "utf8");
await fs.writeFile(path.join(PREVIEW, "workbook-inspect.ndjson"), inspect.ndjson || String(inspect), "utf8");
for (const [sheetName, range] of [
  ["Dashboard", "A1:P30"], ["Node Brittleness", "A170:AH182"], ["Critical Rerank", "A1:M20"],
  ["Routing State", "A1:H6"], ["Release State", "A1:B42"],
  ["PHF-PBRO-EBCL Overview", "A1:B19"], ["PHF-PBRO-EBCL Sources", "A1:N14"],
  ["PHF-PBRO-EBCL Passages", "A1:J14"], ["PHF-PBRO-EBCL Claims", "A1:N14"],
  ["PHF-PBRO-EBCL Routes", "A1:O14"], ["PHF-PBRO-EBCL Nodes", "A1:K7"],
  ["PHF-PBRO-EBCL Reading", "A1:M14"], ["PHF-PBRO-EBCL Boundaries", "A1:D8"],
]) {
  const region = await workbook.inspect({ kind: "region", sheetId: sheetName, range, maxChars: 12000 });
  await fs.writeFile(path.join(PREVIEW, `${sheetName.replace(/[^A-Za-z0-9_-]+/g, "_")}.inspect.ndjson`), region.ndjson || String(region), "utf8");
}
const errors = await workbook.inspect({
  kind: "match", searchTerm: "#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A",
  options: { useRegex: true, maxResults: 500 }, summary: "final formula error scan",
});
await fs.writeFile(path.join(PREVIEW, "formula-error-scan.ndjson"), errors.ndjson || String(errors), "utf8");

for (const sheetName of workbook.worksheets.items.map((sheet) => sheet.name)) {
  const safe = sheetName.replace(/[^A-Za-z0-9_-]+/g, "_");
  const preview = await workbook.render({ sheetName, range: "A1:H12", scale: 0.55, format: "png", headers: true });
  await fs.writeFile(path.join(PREVIEW, `all_${safe}.png`), new Uint8Array(await preview.arrayBuffer()));
}
for (const [sheetName, range] of [
  ["Dashboard", "A1:P30"], ["Node Brittleness", "A170:AH182"], ["PHF-PBRO-EBCL Overview", "A1:B19"],
  ["PHF-PBRO-EBCL Sources", "A1:N14"], ["PHF-PBRO-EBCL Claims", "A1:N14"],
  ["PHF-PBRO-EBCL Routes", "A1:O14"], ["PHF-PBRO-EBCL Nodes", "A1:K7"],
  ["PHF-PBRO-EBCL Reading", "A1:M14"], ["PHF-PBRO-EBCL Boundaries", "A1:D8"],
]) {
  const preview = await workbook.render({ sheetName, range, scale: 0.7, format: "png", headers: true });
  await fs.writeFile(path.join(PREVIEW, `${sheetName.replace(/[^A-Za-z0-9_-]+/g, "_")}.png`), new Uint8Array(await preview.arrayBuffer()));
}

const output = await SpreadsheetFile.exportXlsx(workbook);
await output.save(OUTPUT_FILE);
console.log(JSON.stringify({
  output: OUTPUT_FILE, sheets: workbook.worksheets.items.length, nodes: brittleness.length,
  internalSources: sources.length, passages: passages.length, claims: claims.length, routes: routes.length,
  promotedNodes: promotions.length, stagedExternalCandidates: reading.length,
  criticalNodes: rerank.filter((row) => row.brittleness_band === "Critical").length,
  eligibleCriticalNodes: rerank.filter((row) => row.routing_disposition === "ELIGIBLE_FOR_NEXT_CRITICAL_BAND_REVIEW").length,
}, null, 2));

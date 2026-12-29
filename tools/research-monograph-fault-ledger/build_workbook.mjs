import fs from "node:fs/promises";
import path from "node:path";
import { SpreadsheetFile, Workbook } from "@oai/artifact-tool";

const repoRoot = path.resolve(process.env.FAULT_ROOT || process.cwd());
const outputDir = path.resolve(
  process.env.FAULT_OUTPUT_DIR || path.join(repoRoot, "outputs"),
);
const previewDir = path.resolve(
  process.env.FAULT_PREVIEW_DIR || path.join(repoRoot, "workbook-previews"),
);
const evidenceDir = path.join(
  repoRoot,
  "projects/structural-observability-theory/research-monograph/epistemic-array-evidence-seed-v0.2/artifacts",
);
const fogReviewDir = path.join(
  repoRoot,
  "projects/structural-observability-theory/research-monograph/critical-band-review-fog-2-fog-3-v0.1",
);
const repositoryOutput = path.join(
  repoRoot,
  "projects/structural-observability-theory/research-monograph/fault-ledger/research-monograph-fault-ledger.xlsx",
);

const faults = [
  ["F01","ID-236","Separate signal volume, task information, and recoverability","Information theory","Urgent","In Review","Accepted","M1 - Formal Core Stabilization","Define V_F, task-relevant I_F(K;Y), and resource-conditioned R_F(K,rho); rewrite Quantified Fog.","v3 uses the three quantities consistently and updates downstream claims.","Integrated in v3 core","-","https://linear.app/invariantdynamics/issue/ID-236/f01-separate-signal-volume-task-information-and-recoverability","Red-team review"],
  ["F02","ID-237","Replace deterministic projections with observation kernels","Observation theory","Urgent","In Review","Accepted","M1 - Formal Core Stabilization","Use Q_F(dy|x) as the general primitive; retain pi_F only as a deterministic Dirac case.","v3 propagates kernels into equivalence, blind sets, aperture, and quantum specialization.","Integrated in v3 core","F01","https://linear.app/invariantdynamics/issue/ID-237/f02-replace-deterministic-projections-with-observation-kernels","Red-team review"],
  ["F03","ID-238","Define admissible frame comparison and alignment","Frame mathematics","Urgent","In Review","Provisional closure","M1 - Formal Core Stabilization","Require typed correspondence contracts with domain, map/relation/kernel, purpose, divergence, tolerance, and warrant.","At least two heterogeneous frame pairs validate a mathematically legal comparison.","Correspondence family, validators, two heterogeneous fixtures, and a fail-closed negative control added; independent mathematical review remains open","F02","https://linear.app/invariantdynamics/issue/ID-238/f03-define-admissible-frame-comparison-and-alignment","Red-team review"],
  ["F04","ID-239","Canonicalize four typed reference-state classes","Reference geometry","Urgent","In Review","Formalized","M1 - Formal Core Stabilization","Separate Oracle, Realized Empirical, Counterfactual, and Desired/Admissible references; prohibit substitution.","REF-1 through REF-10 appear in graph, formal core, experiments, and software crosswalk.","Integrated in v3","F03","https://linear.app/invariantdynamics/issue/ID-239/f04-canonicalize-four-typed-reference-state-classes","Thread formalism"],
  ["F05","ID-240","Operationalize intelligibility without premature scalarization","Measurement theory","High","In Progress","Provisional","M1 - Formal Core Stabilization","Use a task- and resource-conditioned intelligibility profile; scalarize only for a declared purpose.","v3 exposes measurable components and no universal scalar.","Integrated as provisional profile","F01,F03,F04","https://linear.app/invariantdynamics/issue/ID-240/f05-operationalize-intelligibility-without-premature-scalarization","Red-team review"],
  ["F06","ID-241","Replace the untyped comprehensive field with a typed bundle","Field formalism","High","Backlog","Open","M1 - Formal Core Stabilization","Give each component an explicit fiber/type, base, transformation law, and availability condition.","The field object is type-safe and cross-component coupling is declared.","Gate retained; candidate typed-bundle node only","F01,F02","https://linear.app/invariantdynamics/issue/ID-241/f06-replace-the-untyped-comprehensive-field-with-a-typed-bundle","Red-team review"],
  ["F07","ID-242","Separate groupoid, sheaf, category, relation, and kernel roles","Local-to-global math","High","Backlog","Open","M1 - Formal Core Stabilization","Assign invertible, lossy, gluing, relational, and stochastic transformations to valid mathematical structures.","No loop-to-identity or gluing test is used outside its valid setting.","Gate retained","F03,F06","https://linear.app/invariantdynamics/issue/ID-242/f07-separate-groupoid-sheaf-category-relation-and-kernel-roles","Red-team review"],
  ["F08","ID-243","Make ontology expansion falsifiable and complexity-penalized","Model discovery","High","Backlog","Open","M1 - Formal Core Stabilization","Define out-of-model evidence, complexity penalties, thresholds, and false-expansion controls.","ExpandWorldFamily has a preregistered promotion gate that can fail.","Gate retained","F02,F05","https://linear.app/invariantdynamics/issue/ID-243/f08-make-ontology-expansion-falsifiable-and-complexity-penalized","Red-team review"],
  ["F09","ID-244","Add null models and causal attribution for gluing obstructions","Model fusion","High","Backlog","Open","M1 - Formal Core Stabilization","Compare observed obstruction with calibrated translation, timing, unit, software, and observer-error nulls.","Reports include null-adjusted magnitude, source hypotheses, controls, and abstention.","Gate retained","F03,F07","https://linear.app/invariantdynamics/issue/ID-244/f09-add-null-models-and-causal-attribution-for-gluing-obstructions","Red-team review"],
  ["F10","ID-245","Prove relational-field advantage beyond ordinary synergy","Collective intelligence","Urgent","Backlog","Kill test","M2 - Empirical Kill Tests","Match information, compute, communication, and tuning against optimal conventional aggregation baselines.","A preregistered experiment shows reproducible operational advantage or narrows/rejects the claim.","Kill gate retained; new papers strengthen coupling","F01,F05","https://linear.app/invariantdynamics/issue/ID-245/f10-prove-relational-field-advantage-beyond-ordinary-synergy","Red-team review; Neuralspace paper"],
  ["F11","ID-246","Eliminate computation confounds in Neural Flight formation tests","Experimental design","High","Backlog","Kill test","M2 - Empirical Kill Tests","Match message count, tokens, time, inference passes, memory, retries, access, and authority.","Formation topology is the isolated estimand with matched non-Flight baselines.","Kill gate retained","F10","https://linear.app/invariantdynamics/issue/ID-246/f11-eliminate-computation-confounds-in-neural-flight-formation-tests","Red-team review; Neuralspace paper"],
  ["F12","ID-247","Prevent basis hallucination in Structural Spectrography","Signal decomposition","High","Backlog","Open","M2 - Empirical Kill Tests","Require basis robustness, independent dynamics, intervention response, and destructive controls.","Mode promotion criteria are preregistered and false structural discovery is measured.","Gate retained","F02","https://linear.app/invariantdynamics/issue/ID-247/f12-prevent-basis-hallucination-in-structural-spectrography","Red-team review"],
  ["F13","ID-248","Require demonstrated regime collapse for structural similitude","Scale transfer","High","Backlog","Open","M2 - Empirical Kill Tests","Demonstrate held-out collapse of trajectories, regime boundaries, and intervention responses.","Similitude survives cross-scale baselines or remains only a retrieval prior.","Gate retained; Command compression depends on it","F03","https://linear.app/invariantdynamics/issue/ID-248/f13-require-demonstrated-regime-collapse-for-structural-similitude","Red-team review; Recursive Command paper"],
  ["F14","ID-249","Formalize residual diagnostics before adaptive recompilation","Calibration","High","Backlog","Open","M2 - Empirical Kill Tests","Use typed residual profiles and competing cause hypotheses; separate anomaly from diagnosis.","Escalation and recompilation use validated patterns, not magnitude alone.","Gate retained","F04,F05","https://linear.app/invariantdynamics/issue/ID-249/f14-formalize-residual-diagnostics-before-adaptive-recompilation","Red-team review"],
  ["F15","ID-250","Canonicalize the Perceptual Shadow construct hierarchy","Construct taxonomy","Urgent","Backlog","Open","M1 - Formal Core Stabilization","Fix the chain: distinguishability collapse -> representation distortion -> guidance/decision distortion.","One glossary gives each neighboring construct a non-overlapping estimand.","Hierarchy integrated; corpus audit remains","F02,F03,F04","https://linear.app/invariantdynamics/issue/ID-250/f15-canonicalize-the-perceptual-shadow-construct-hierarchy","Red-team review"],
  ["F16","ID-251","Add a construct-admission rule and prune proliferation","Theory governance","High","Backlog","Open","M4 - Monograph and Epistemic Array Architecture","Admit a construct only if it changes prediction, defines an estimand, or compresses existing constructs.","v3 registry marks canonical, candidate, descriptive, merged, or retired terms.","Admission rule integrated; pruning remains","-","https://linear.app/invariantdynamics/issue/ID-251/f16-add-a-construct-admission-rule-and-prune-proliferation","Red-team review"],
  ["F17","ID-252","Replace the linear evidence ladder with an evidence profile","Evidence governance","High","Backlog","Open","M1 - Formal Core Stabilization","Track formal, implementation, construct, synthetic, benchmark, external, causal, and safety validity separately.","Major claims report an evidence vector without promotion-order ambiguity.","Gate retained; v3 shows claim status conservatively","-","https://linear.app/invariantdynamics/issue/ID-252/f17-replace-the-linear-evidence-ladder-with-an-evidence-profile","Red-team review"],
  ["F18","ID-253","Separate warrant, jurisdiction, access, and action authority","Governance","High","Backlog","Open","M1 - Formal Core Stabilization","Define W, J, A_access, and A_action independently; truth and execution authority never imply one another.","Formalism and Array schemas preserve all four axes.","Separation integrated into Command crosswalk","F04","https://linear.app/invariantdynamics/issue/ID-253/f18-separate-warrant-jurisdiction-access-and-action-authority","Red-team review; both new papers"],
  ["F19","ID-254","Distinguish the cross-domain thesis from generic scientific method","Novelty","High","Backlog","Open","M3 - Novelty, Scope, and Disciplinary Review","Separate unifying perspective from specific formal, measurement, algorithmic, or empirical contributions.","The monograph answers what is new without relying on breadth alone.","Boundary retained","F28,F30","https://linear.app/invariantdynamics/issue/ID-254/f19-distinguish-the-cross-domain-thesis-from-generic-scientific-method","Red-team review"],
  ["F20","ID-255","Quarantine and independently review the physics claims","Physics","Urgent","Backlog","Quarantined","M3 - Novelty, Scope, and Disciplinary Review","Keep Observer Lemma links outside premises and obtain independent physics/mathematics review.","Claims have explicit external status; unsupported links stay quarantined or are removed.","Quarantine preserved","F28,F29","https://linear.app/invariantdynamics/issue/ID-255/f20-quarantine-and-independently-review-the-physics-claims","Red-team review"],
  ["F21","ID-256","Bound the human-experience bridge as an interpretive horizon","Phenomenology","Medium","Backlog","Programmatic","M3 - Novelty, Scope, and Disciplinary Review","Keep love, awe, spirituality, and meaning interpretive until operationalized and tested.","The section cannot be used as support for the formal core.","Boundary preserved","F19,F29","https://linear.app/invariantdynamics/issue/ID-256/f21-bound-the-human-experience-bridge-as-an-interpretive-horizon","Red-team review"],
  ["F22","ID-257","Recast the PSST burden-navigability derivative as an estimand","Causal inference","Medium","Backlog","Open","M3 - Novelty, Scope, and Disciplinary Review","Replace derivative shorthand with finite-difference or causal estimands under declared regimes.","PSST math exposes confounding, delays, burden vectors, and measurement assumptions.","Gate retained","F04,F05","https://linear.app/invariantdynamics/issue/ID-257/f22-recast-the-psst-burden-navigability-derivative-as-an-estimand","Red-team review"],
  ["F23","ID-258","Separate structural replication from knowledge replication","Replication","High","Backlog","Open","M1 - Formal Core Stabilization","Report lineage, structural fidelity, capability, and external warrant separately.","Replication fidelity cannot be read as truth, validity, or identity without extra evidence.","Boundary retained","F17,F18","https://linear.app/invariantdynamics/issue/ID-258/f23-separate-structural-replication-from-knowledge-replication","Red-team review"],
  ["F24","ID-259","Add independent adversarial governance to the Epistemic Array","Array governance","High","Backlog","Open","M4 - Monograph and Epistemic Array Architecture","Allow immutable external challenges, competing ontologies, and non-unilateral closure.","The Array supports genuine external epistemic adversaries and adjudication history.","Gate retained","F17,F18","https://linear.app/invariantdynamics/issue/ID-259/f24-add-independent-adversarial-governance-to-the-epistemic-array","Red-team review"],
  ["F25","ID-260","Keep published papers self-contained despite the Array","Publication","High","Backlog","Open","M4 - Monograph and Epistemic Array Architecture","Make every paper independently auditable; use the Array only as supplementary provenance infrastructure.","No central argument depends on inaccessible Array content.","Publication gate retained","F24","https://linear.app/invariantdynamics/issue/ID-260/f25-keep-published-papers-self-contained-despite-the-array","Red-team review"],
  ["F26","ID-261","Compress the 53-chapter monograph architecture","Monograph structure","High","Backlog","Open","M4 - Monograph and Epistemic Array Architecture","Reorganize around Observation -> Transformation -> Intervention in 12-16 chapters.","A readable architecture has a clear thesis, empirical center, and dependency order.","v3 graph uses compact spine; chapter rewrite open","F16,F27","https://linear.app/invariantdynamics/issue/ID-261/f26-compress-the-53-chapter-monograph-architecture","Red-team review"],
  ["F27","ID-262","Reduce the empirical program to a brutal kill hierarchy","Research program","Urgent","Backlog","Kill hierarchy","M2 - Empirical Kill Tests","Prioritize recoverability, Perceptual Shadow, and relational-advantage kill tests with pass/narrow/pivot/reject gates.","Major claims can be lost early rather than protected by branching.","Three-gate hierarchy integrated provisionally","F01,F10,F15","https://linear.app/invariantdynamics/issue/ID-262/f27-reduce-the-empirical-program-to-a-brutal-kill-hierarchy","Red-team review"],
  ["F28","ID-263","Complete a formal novelty audit against adjacent fields","Literature","Urgent","Backlog","Open","M3 - Novelty, Scope, and Disciplinary Review","Compare claim-by-claim with mature adjacent theories and classify reuse, synthesis, extension, implementation, or novelty.","No novelty claim relies on unfamiliarity with prior fields.","Required before novelty promotion","F19,F20,F30","https://linear.app/invariantdynamics/issue/ID-263/f28-complete-a-formal-novelty-audit-against-adjacent-fields","Red-team review"],
  ["F29","ID-264","Enforce a literal-versus-analogical vocabulary registry","Terminology","High","Backlog","Open","M1 - Formal Core Stabilization","Type every use of field, manifold, geometry, wave, resonance, quantum, and unified.","No promotion across physical, mathematical, graph, statistical, computational, or phenomenological classes occurs without evidence.","Vocabulary boundary applied in v3","F06,F20,F21","https://linear.app/invariantdynamics/issue/ID-264/f29-enforce-a-literal-versus-analogical-vocabulary-registry","Red-team review"],
  ["F30","ID-265","Demonstrate a distinct scientific contribution beyond meta-method","Program identity","Urgent","Backlog","Kill test","M2 - Empirical Kill Tests","Predeclare a nontrivial phenomenon, formal result, or capability uniquely captured by the framework.","The program states the new knowledge produced or narrows itself to synthesis/method.","Top-level gate retained","F19,F27,F28","https://linear.app/invariantdynamics/issue/ID-265/f30-demonstrate-a-distinct-scientific-contribution-beyond-meta-method","Red-team review"],
  ["F31","ID-334","Formalize recursive Command composition without self-membership ambiguity","Recursive architecture","High","Backlog","New","M1 - Formal Core Stabilization","Use typed recursive/container semantics; distinguish containment, delegation, observation, command, peer, and participation relations.","Schemas reject invalid identity, containment, resource, and authority cycles.","New Command node and gate integrated","F07,F18","https://linear.app/invariantdynamics/issue/ID-334/f31-formalize-recursive-command-composition-without-self-membership","Recursive Command paper"],
  ["F32","ID-335","Bound projection and uncertainty through recursive Command hierarchies","Hierarchical projection","Urgent","Backlog","New","M1 - Formal Core Stabilization","Attach comparison contracts to every edge; define composability, cumulative error bounds, and provenance/uncertainty preservation.","Multilevel projections cannot silently improve warrant; invalid composition returns Incomparable or InsufficientAperture.","New recursive projection gate integrated","F03,F04,F13,F31","https://linear.app/invariantdynamics/issue/ID-335/f32-bound-projection-and-uncertainty-through-recursive-command","Both new papers"],
  ["F33","ID-336","Prove delegated-authority containment under disconnection and compromise","Authority safety","Urgent","Backlog","New","M2 - Empirical Kill Tests","Type authority by issuer, jurisdiction, scope, expiry, revocation, constraints, and provenance; test partitions and Byzantine Commands.","Delegation cannot expand authority and disconnected autonomy fails closed outside its envelope.","New safety gate integrated","F18,F31","https://linear.app/invariantdynamics/issue/ID-336/f33-prove-delegated-authority-containment-under-disconnection-and","Recursive Command paper"]
];

const brittlenessRecords = (await fs.readFile(
  path.join(evidenceDir, "node-brittleness.jsonl"),
  "utf8",
))
  .split(/\r?\n/)
  .filter(Boolean)
  .map((line) => JSON.parse(line));

const readJsonl = async (filePath) =>
  (await fs.readFile(filePath, "utf8"))
    .split(/\r?\n/)
    .filter(Boolean)
    .map((line) => JSON.parse(line));

const fogNodeAppraisals = await readJsonl(
  path.join(fogReviewDir, "node-appraisals.jsonl"),
);
const fogInternalAdjudications = await readJsonl(
  path.join(fogReviewDir, "internal-passage-adjudications.jsonl"),
);
const fogExternalAppraisals = await readJsonl(
  path.join(fogReviewDir, "external-source-appraisals.jsonl"),
);
const fogWarrants = await readJsonl(
  path.join(fogReviewDir, "node-source-warrants.jsonl"),
);
const fogRepairVerifications = await readJsonl(
  path.join(fogReviewDir, "repair-verifications.jsonl"),
);
const fogAppraisalByNode = new Map(
  fogNodeAppraisals.map((record) => [record.node_id, record]),
);
const fogVerificationByNode = new Map(
  fogRepairVerifications.map((record) => [record.node_id, record]),
);

const firstAppraisalBatch = new Set([
  "FOG-2",
  "FOG-3",
  "FND-1",
  "FRM-3",
  "OBS-2",
  "QFG-2",
]);

const faultRouting = (reviewStream) => {
  if (reviewStream.startsWith("K1")) return "F01,F02,F05";
  if (reviewStream.startsWith("K2")) return "F03,F04,F15";
  if (reviewStream.startsWith("K3")) return "F10,F11,F30";
  return "Manual node-specific routing";
};

const criticalRecords = brittlenessRecords
  .filter((record) => record.brittleness_band === "Critical")
  .sort(
    (left, right) =>
      right.brittleness_score - left.brittleness_score ||
      left.node_id.localeCompare(right.node_id),
  );

const workbook = Workbook.create();
workbook.comments.setSelf({ displayName: "Zac Nickens" });
const dashboard = workbook.worksheets.add("Dashboard");
const ledger = workbook.worksheets.add("Fault Ledger");
const critical = workbook.worksheets.add("Critical Node Intake");
const fogAppraisal = workbook.worksheets.add("FOG Appraisal");
const fogVerification = workbook.worksheets.add("FOG Verification");
const internalAdjudication = workbook.worksheets.add("Internal Adjudication");
const sourceAppraisals = workbook.worksheets.add("Source Appraisals");
const claimSourceWarrants = workbook.worksheets.add("Claim-Source Warrants");
const refs = workbook.worksheets.add("Reference Integration");
const sources = workbook.worksheets.add("Sources");
const lists = workbook.worksheets.add("Lists");

const navy = "#12263A";
const blue = "#1F5A7A";
const teal = "#2A7F7F";
const pale = "#EAF2F5";
const light = "#F6F8FA";
const amber = "#F5C451";
const red = "#C94C4C";
const green = "#3E8E6B";
const gray = "#68737D";
const titleFont = "Aptos Display";
const bodyFont = "Aptos";

for (const s of [dashboard, ledger, critical, fogAppraisal, fogVerification, internalAdjudication, sourceAppraisals, claimSourceWarrants, refs, sources, lists]) {
  s.showGridLines = false;
}

dashboard.getRange("A1:H2").merge();
dashboard.getRange("A1").values = [["Research Monograph Fault Control"]];
dashboard.getRange("A1:H2").format = { fill: navy, font: { name: titleFont, size: 22, bold: true, color: "#FFFFFF" }, verticalAlignment: "center", horizontalAlignment: "left" };
dashboard.getRange("A3:H3").merge();
dashboard.getRange("A3").values = [["Canonical fault ledger, F03 provisional state, and bounded FOG-2/FOG-3 appraisal plus formal repair verification. Snapshot: 2026-08-21."]];
dashboard.getRange("A3:H3").format = { fill: "#DDEAF0", font: { name: bodyFont, size: 10, color: navy }, verticalAlignment: "center" };

const cards = [
  ["A5:B5","A6:B7","Canonical faults","=COUNTA('Fault Ledger'!$A$6:$A$205)",blue],
  ["C5:D5","C6:D7","Urgent","=COUNTIF('Fault Ledger'!$E$6:$E$205,\"Urgent\")",red],
  ["E5:F5","E6:F7","Active / review","=COUNTIF('Fault Ledger'!$F$6:$F$205,\"In Progress\")+COUNTIF('Fault Ledger'!$F$6:$F$205,\"In Review\")",amber],
  ["G5:H5","G6:H7","Formalized / accepted","=COUNTIF('Fault Ledger'!$G$6:$G$205,\"Accepted\")+COUNTIF('Fault Ledger'!$G$6:$G$205,\"Formalized\")",green]
];
for (const [labelRange,valueRange,label,formula,color] of cards) {
  dashboard.getRange(labelRange).merge();
  dashboard.getRange(labelRange.split(":")[0]).values = [[label]];
  dashboard.getRange(labelRange).format = { fill: color, font: { name: bodyFont, size: 10, bold: true, color: "#FFFFFF" }, horizontalAlignment: "center", verticalAlignment: "center" };
  dashboard.getRange(valueRange).merge();
  dashboard.getRange(valueRange.split(":")[0]).formulas = [[formula]];
  dashboard.getRange(valueRange).format = { fill: "#FFFFFF", font: { name: titleFont, size: 22, bold: true, color }, horizontalAlignment: "center", verticalAlignment: "center", borders: { preset: "outside", style: "thin", color: "#C8D2D9" } };
}

dashboard.getRange("A9:D9").values = [["Milestone","Total","Urgent","Active / review"]];
dashboard.getRange("A9:D9").format = { fill: navy, font: { name: bodyFont, bold: true, color: "#FFFFFF" } };
const milestones = ["M1 - Formal Core Stabilization","M2 - Empirical Kill Tests","M3 - Novelty, Scope, and Disciplinary Review","M4 - Monograph and Epistemic Array Architecture"];
dashboard.getRange("A10:A13").values = milestones.map(x=>[x]);
for (let r=10;r<=13;r++) {
  dashboard.getRange(`B${r}`).formulas = [[`=COUNTIF('Fault Ledger'!$H$6:$H$205,A${r})`]];
  dashboard.getRange(`C${r}`).formulas = [[`=COUNTIFS('Fault Ledger'!$H$6:$H$205,A${r},'Fault Ledger'!$E$6:$E$205,\"Urgent\")`]];
  dashboard.getRange(`D${r}`).formulas = [[`=COUNTIFS('Fault Ledger'!$H$6:$H$205,A${r},'Fault Ledger'!$F$6:$F$205,\"In Progress\")+COUNTIFS('Fault Ledger'!$H$6:$H$205,A${r},'Fault Ledger'!$F$6:$F$205,\"In Review\")`]];
}
dashboard.getRange("A10:D13").format = { font: { name: bodyFont, size: 10 }, fill: "#FFFFFF", borders: { insideHorizontal: { style: "thin", color: "#D9E0E5" }, bottom: { style: "thin", color: "#B8C4CC" } } };
dashboard.getRange("B10:D13").format.horizontalAlignment = "center";
dashboard.getRange("A15:H15").merge();
dashboard.getRange("A15").values = [["Control notes"]];
dashboard.getRange("A15:H15").format = { fill: blue, font: { name: bodyFont, bold: true, color: "#FFFFFF" } };
dashboard.getRange("A16:H20").merge();
dashboard.getRange("A16").values = [[`This workbook is a review snapshot, not a live Linear sync. ID-236 through ID-265 remain the original canonical F01-F30 set; ID-334 through ID-336 are the three new faults introduced by the two completed OFS Command papers. Sixty-six accidental retries were retained in Linear only as Duplicate records. F03 remains in provisional review pending independent mathematical review. The Critical Node Intake contains ${criticalRecords.length} raw Critical-band records. FOG-2 and FOG-3 now have validated formal repairs, but both raw v0.2 brittleness scores and scientific-warrant boundaries remain unchanged. Fault health, appraisal outcome, repair verification, and evidence-chain brittleness are separate controls.`]];
dashboard.getRange("A16:H20").format = { fill: light, font: { name: bodyFont, size: 10, color: navy }, wrapText: true, verticalAlignment: "top", borders: { preset: "outside", style: "thin", color: "#C8D2D9" } };
dashboard.freezePanes.freezeRows(3);
dashboard.getRange("A1:H20").format.font.name = bodyFont;
dashboard.getRange("A:A").format.columnWidth = 48;
dashboard.getRange("B:H").format.columnWidth = 15;
dashboard.getRange("A10:A13").format.wrapText = true;
dashboard.getRange("A10:A13").format.rowHeight = 28;
dashboard.getRange("A16:H20").format.rowHeight = 20;

dashboard.getRange("A22:H22").merge();
dashboard.getRange("A22").values = [["Critical-band appraisal state"]];
dashboard.getRange("A22:H22").format = { fill: teal, font: { name: bodyFont, bold: true, color: "#FFFFFF" } };
for (const [range, label] of [["A23:B23", "Appraised nodes"], ["C23:D23", "FOG-2"], ["E23:F23", "FOG-3"], ["G23:H23", "Raw scores changed"]]) {
  dashboard.getRange(range).merge();
  dashboard.getRange(range.split(":")[0]).values = [[label]];
  dashboard.getRange(range).format = { fill: pale, font: { name: bodyFont, size: 9, bold: true, color: navy }, horizontalAlignment: "center", verticalAlignment: "center", borders: { preset: "outside", style: "thin", color: "#C8D2D9" } };
}
for (const [range, value] of [["A24:B25", "=COUNTA('FOG Appraisal'!$A$6:$A$205)"], ["C24:D25", "Repair verified; no general warrant"], ["E24:F25", "Repair verified; no scientific warrant"], ["G24:H25", 0]]) {
  dashboard.getRange(range).merge();
  if (typeof value === "string" && value.startsWith("=")) {
    dashboard.getRange(range.split(":")[0]).formulas = [[value]];
  } else {
    dashboard.getRange(range.split(":")[0]).values = [[value]];
  }
  dashboard.getRange(range).format = { fill: "#FFFFFF", font: { name: bodyFont, size: 10, bold: true, color: navy }, horizontalAlignment: "center", verticalAlignment: "center", wrapText: true, borders: { preset: "outside", style: "thin", color: "#C8D2D9" } };
}

ledger.getRange("A1:S2").merge();
ledger.getRange("A1").values = [["Canonical Fault Ledger"]];
ledger.getRange("A1:S2").format = { fill: navy, font: { name: titleFont, size: 20, bold: true, color: "#FFFFFF" }, verticalAlignment: "center" };
ledger.getRange("A3:S3").merge();
ledger.getRange("A3").values = [["Editable control surface. Update Status, Disposition, Owner, Last Reviewed, and Notes as work advances; keep the Linear issue as the external system of record."]];
ledger.getRange("A3:S3").format = { fill: "#DDEAF0", font: { name: bodyFont, size: 10, color: navy } };
const headers = ["Fault","Linear ID","Title","Domain","Priority","Status","Disposition","Milestone","Health","Required correction","Done when","Graph v3 treatment","Depends on","Owner","Last Reviewed","Verification Artifact","Linear URL","Source","Notes"];
ledger.getRange("A5:S5").values = [headers];
ledger.getRange("A5:S5").format = { fill: blue, font: { name: bodyFont, size: 9, bold: true, color: "#FFFFFF" }, wrapText: true, verticalAlignment: "center" };
const lastReviewedByFault = { F01: new Date(2026, 7, 21), F03: new Date(2026, 7, 21) };
const verificationByFault = {
  F01: "projects/structural-observability-theory/fog-formalism/",
  F03: "projects/structural-observability-theory/frame-correspondence/",
};
const notesByFault = {
  F01: "Canonical measurement repair and seven deterministic FOG-2/FOG-3 tests pass. FOG-2 retains raw brittleness 95 and NO_GENERAL_WARRANT; the empirical kill gate remains open.",
  F03: "Local schema and executable fixture validation passed; independent mathematical review and decision acceptance remain required.",
};
const rows = faults.map((fault) => [
  ...fault.slice(0, 8),
  null,
  ...fault.slice(8, 12),
  "Zac Nickens",
  lastReviewedByFault[fault[0]] || null,
  verificationByFault[fault[0]] || "",
  fault[12],
  fault[13],
  notesByFault[fault[0]] || "",
]);
ledger.getRange(`A6:S${5+rows.length}`).values = rows;
for (let r=6;r<=5+rows.length;r++) {
  ledger.getRange(`I${r}`).formulas = [[`=IF(OR(F${r}=\"Done\",F${r}=\"Canceled\",F${r}=\"Duplicate\"),\"Closed\",IF(OR(E${r}=\"Urgent\",F${r}=\"Blocked\"),\"Critical\",IF(OR(F${r}=\"In Progress\",F${r}=\"In Review\"),\"Active\",\"Queued\")))`]];
}
ledger.getRange(`A6:S${5+rows.length}`).format = { font: { name: bodyFont, size: 9, color: "#26333D" }, verticalAlignment: "top" };
ledger.getRange(`J6:S${5+rows.length}`).format.wrapText = true;
ledger.getRange(`A6:I${5+rows.length}`).format.wrapText = true;
ledger.getRange(`A6:S${5+rows.length}`).format.borders = { insideHorizontal: { style: "thin", color: "#E1E6EA" } };
ledger.getRange(`O6:O${5+rows.length}`).format.numberFormat = "yyyy-mm-dd";
const table = ledger.tables.add(`A5:S${5+rows.length}`, true, "FaultLedgerTable");
table.style = "TableStyleMedium2";
table.showBandedColumns = false;
table.showFilterButton = true;
ledger.freezePanes.freezeRows(5);
ledger.freezePanes.freezeColumns(3);
ledger.getRange("E6:E205").dataValidation = { rule: { type: "list", formula1: "'Lists'!$A$2:$A$4" } };
ledger.getRange("F6:F205").dataValidation = { rule: { type: "list", formula1: "'Lists'!$B$2:$B$7" } };
ledger.getRange("G6:G205").dataValidation = { rule: { type: "list", formula1: "'Lists'!$C$2:$C$13" } };
ledger.getRange("N6:N205").dataValidation = { rule: { type: "list", formula1: "'Lists'!$D$2:$D$3" } };
ledger.getRange(`E6:E${5+rows.length}`).conditionalFormats.add("containsText", { text: "Urgent", format: { fill: "#FCE2E2", font: { bold: true, color: "#8E2020" } } });
ledger.getRange(`I6:I${5+rows.length}`).conditionalFormats.add("containsText", { text: "Critical", format: { fill: "#FCE2E2", font: { bold: true, color: "#8E2020" } } });
ledger.getRange(`I6:I${5+rows.length}`).conditionalFormats.add("containsText", { text: "Active", format: { fill: "#FFF2CC", font: { bold: true, color: "#7A5A00" } } });
ledger.getRange("A:A").format.columnWidth = 8;
ledger.getRange("B:B").format.columnWidth = 11;
ledger.getRange("C:C").format.columnWidth = 36;
ledger.getRange("D:D").format.columnWidth = 20;
ledger.getRange("E:I").format.columnWidth = 15;
ledger.getRange("J:L").format.columnWidth = 42;
ledger.getRange("M:M").format.columnWidth = 15;
ledger.getRange("N:N").format.columnWidth = 16;
ledger.getRange("O:O").format.columnWidth = 15;
ledger.getRange("P:P").format.columnWidth = 38;
ledger.getRange("Q:Q").format.columnWidth = 34;
ledger.getRange("R:R").format.columnWidth = 24;
ledger.getRange("S:S").format.columnWidth = 32;
ledger.getRange(`A6:S${5+rows.length}`).format.rowHeight = 70;
ledger.getRange("A5:S5").format.rowHeight = 36;

critical.getRange("A1:N2").merge();
critical.getRange("A1").values = [["Critical-Band Node Intake"]];
critical.getRange("A1:N2").format = { fill: navy, font: { name: titleFont, size: 20, bold: true, color: "#FFFFFF" }, verticalAlignment: "center" };
critical.getRange("A3:N3").merge();
critical.getRange("A3").values = [["Raw v0.2 brittleness is preserved. This sheet routes appraisal work after the formal fault gate; it does not change evidence, appraisal, or warrant state."]];
critical.getRange("A3:N3").format = { fill: "#DDEAF0", font: { name: bodyFont, size: 10, color: navy } };
const criticalHeaders = ["Node ID","Claim / node","Review stream","Priority tier","Brittleness","Band","Best internal strength","Resolved refs","Direct external","Appraisal gate","Warrant","Recommended next action","Fault-gate routing","Intake status"];
critical.getRange("A5:N5").values = [criticalHeaders];
critical.getRange("A5:N5").format = { fill: blue, font: { name: bodyFont, size: 9, bold: true, color: "#FFFFFF" }, wrapText: true, verticalAlignment: "center" };
const criticalRows = criticalRecords.map((record) => [
  record.node_id,
  record.title,
  record.review_stream,
  record.priority_tier,
  record.brittleness_score,
  record.brittleness_band,
  record.best_internal_strength,
  record.resolved_internal_reference_count,
  record.direct_external_candidates,
  record.appraisal_gate,
  record.warrant_status,
  record.recommended_next_action,
  faultRouting(record.review_stream),
  fogAppraisalByNode.has(record.node_id)
    ? fogVerificationByNode.has(record.node_id)
      ? record.node_id === "FOG-2"
        ? "Appraised + repair verified - no general warrant"
        : "Appraised + repair verified - formal warrant only"
      : record.node_id === "FOG-2"
        ? "Appraised - narrowed; raw score unchanged"
        : "Appraised - formal only; raw score unchanged"
    : firstAppraisalBatch.has(record.node_id)
      ? "First appraisal batch"
      : "Queued after fault gate",
]);
critical.getRange(`A6:N${5 + criticalRows.length}`).values = criticalRows;
critical.getRange(`A6:N${5 + criticalRows.length}`).format = { font: { name: bodyFont, size: 9, color: "#26333D" }, verticalAlignment: "top", wrapText: true, borders: { insideHorizontal: { style: "thin", color: "#E1E6EA" } } };
const criticalTable = critical.tables.add(`A5:N${5 + criticalRows.length}`, true, "CriticalNodeIntakeTable");
criticalTable.style = "TableStyleMedium2";
criticalTable.showBandedColumns = false;
criticalTable.showFilterButton = true;
critical.freezePanes.freezeRows(5);
critical.freezePanes.freezeColumns(2);
critical.getRange(`E6:E${5 + criticalRows.length}`).format.numberFormat = "0";
critical.getRange(`F6:F${5 + criticalRows.length}`).conditionalFormats.add("containsText", { text: "Critical", format: { fill: "#FCE2E2", font: { bold: true, color: "#8E2020" } } });
critical.getRange(`N6:N${5 + criticalRows.length}`).conditionalFormats.add("containsText", { text: "First appraisal batch", format: { fill: "#FFF2CC", font: { bold: true, color: "#7A5A00" } } });
critical.getRange(`N6:N${5 + criticalRows.length}`).conditionalFormats.add("containsText", { text: "Appraised", format: { fill: "#E2F0E8", font: { bold: true, color: "#226345" } } });
critical.getRange("A:A").format.columnWidth = 11;
critical.getRange("B:B").format.columnWidth = 38;
critical.getRange("C:D").format.columnWidth = 24;
critical.getRange("E:F").format.columnWidth = 12;
critical.getRange("G:G").format.columnWidth = 24;
critical.getRange("H:K").format.columnWidth = 18;
critical.getRange("L:L").format.columnWidth = 42;
critical.getRange("M:N").format.columnWidth = 24;
critical.getRange(`A6:N${5 + criticalRows.length}`).format.rowHeight = 64;
critical.getRange("A5:N5").format.rowHeight = 36;

fogAppraisal.getRange("A1:L2").merge();
fogAppraisal.getRange("A1").values = [["FOG-2 / FOG-3 Bounded Node Appraisal"]];
fogAppraisal.getRange("A1:L2").format = { fill: navy, font: { name: titleFont, size: 20, bold: true, color: "#FFFFFF" }, verticalAlignment: "center" };
fogAppraisal.getRange("A3:L3").merge();
fogAppraisal.getRange("A3").values = [["Review outcomes are separate from raw v0.2 brittleness. Bounded warrants apply only to the exact claims shown here."]];
fogAppraisal.getRange("A3:L3").format = { fill: "#DDEAF0", font: { name: bodyFont, size: 10, color: navy } };
const fogHeaders = ["Node","Raw score","Raw band","Outcome","General warrant","Bounded warrant","Bounded claim","Rival / null","Required repair","Next gate","Stage after review","Publication boundary"];
fogAppraisal.getRange("A5:L5").values = [fogHeaders];
fogAppraisal.getRange("A5:L5").format = { fill: blue, font: { name: bodyFont, size: 9, bold: true, color: "#FFFFFF" }, wrapText: true, verticalAlignment: "center" };
const fogRows = fogNodeAppraisals.map((record) => [record.node_id, record.raw_brittleness_score, record.raw_brittleness_band, record.appraisal_outcome, record.general_warrant, record.bounded_warrant, record.bounded_claim, record.rival_or_null, record.required_repair, record.next_gate, record.evidence_stage_after_review, record.publication_boundary]);
fogAppraisal.getRange(`A6:L${5 + fogRows.length}`).values = fogRows;
fogAppraisal.getRange(`A6:L${5 + fogRows.length}`).format = { font: { name: bodyFont, size: 9, color: "#26333D" }, verticalAlignment: "top", wrapText: true, borders: { insideHorizontal: { style: "thin", color: "#E1E6EA" } } };
const fogTable = fogAppraisal.tables.add(`A5:L${5 + fogRows.length}`, true, "FogAppraisalTable");
fogTable.style = "TableStyleMedium2";
fogTable.showBandedColumns = false;
fogTable.showFilterButton = true;
fogAppraisal.freezePanes.freezeRows(5);
fogAppraisal.freezePanes.freezeColumns(1);
fogAppraisal.getRange("A:A").format.columnWidth = 11;
fogAppraisal.getRange("B:C").format.columnWidth = 12;
fogAppraisal.getRange("D:F").format.columnWidth = 24;
fogAppraisal.getRange("G:J").format.columnWidth = 46;
fogAppraisal.getRange("K:L").format.columnWidth = 28;
fogAppraisal.getRange(`A6:L${5 + fogRows.length}`).format.rowHeight = 118;

fogVerification.getRange("A1:L2").merge();
fogVerification.getRange("A1").values = [["FOG-2 / FOG-3 Formal Repair Verification"]];
fogVerification.getRange("A1:L2").format = { fill: navy, font: { name: titleFont, size: 20, bold: true, color: "#FFFFFF" }, verticalAlignment: "center" };
fogVerification.getRange("A3:L3").merge();
fogVerification.getRange("A3").values = [["Executable validation is reported separately from appraisal and warrant. A passing formal fixture does not reduce raw brittleness or establish a scientific claim."]];
fogVerification.getRange("A3:L3").format = { fill: "#DDEAF0", font: { name: bodyFont, size: 10, color: navy } };
const verificationHeaders = ["Node","Repair status","Validation date","Raw score","Raw score changed","Warrant changed","Scientific warrant","Formal artifacts","Validation tests","Key result","Residual gate","Claim boundary"];
fogVerification.getRange("A5:L5").values = [verificationHeaders];
fogVerification.getRange("A5:L5").format = { fill: blue, font: { name: bodyFont, size: 9, bold: true, color: "#FFFFFF" }, wrapText: true, verticalAlignment: "center" };
const verificationRows = fogRepairVerifications.map((record) => [record.node_id, record.repair_status, new Date(`${record.validation_date}T00:00:00`), record.raw_brittleness_score, record.raw_score_modified, record.warrant_changed, record.scientific_warrant, record.formal_artifacts.join("; "), record.validation_tests.join("; "), record.key_result, record.residual_gate, record.claim_boundary]);
fogVerification.getRange(`A6:L${5 + verificationRows.length}`).values = verificationRows;
fogVerification.getRange(`A6:L${5 + verificationRows.length}`).format = { font: { name: bodyFont, size: 9, color: "#26333D" }, verticalAlignment: "top", wrapText: true, borders: { insideHorizontal: { style: "thin", color: "#E1E6EA" } } };
fogVerification.getRange(`C6:C${5 + verificationRows.length}`).format.numberFormat = "yyyy-mm-dd";
const verificationTable = fogVerification.tables.add(`A5:L${5 + verificationRows.length}`, true, "FogVerificationTable");
verificationTable.style = "TableStyleMedium2";
verificationTable.showBandedColumns = false;
verificationTable.showFilterButton = true;
fogVerification.freezePanes.freezeRows(5);
fogVerification.freezePanes.freezeColumns(1);
fogVerification.getRange("A:A").format.columnWidth = 11;
fogVerification.getRange("B:B").format.columnWidth = 27;
fogVerification.getRange("C:G").format.columnWidth = 18;
fogVerification.getRange("H:I").format.columnWidth = 46;
fogVerification.getRange("J:L").format.columnWidth = 48;
fogVerification.getRange(`A6:L${5 + verificationRows.length}`).format.rowHeight = 125;
fogVerification.getRange(`B6:B${5 + verificationRows.length}`).conditionalFormats.add("containsText", { text: "VALIDATED", format: { fill: "#E2F0E8", font: { bold: true, color: "#226345" } } });
fogVerification.getRange(`E6:F${5 + verificationRows.length}`).conditionalFormats.add("cellIs", { operator: "equal", formula: 0, format: { fill: "#E2F0E8", font: { bold: true, color: "#226345" } } });

internalAdjudication.getRange("A1:I2").merge();
internalAdjudication.getRange("A1").values = [["Internal Passage Adjudication"]];
internalAdjudication.getRange("A1:I2").format = { fill: navy, font: { name: titleFont, size: 20, bold: true, color: "#FFFFFF" }, verticalAlignment: "center" };
internalAdjudication.getRange("A3:I3").merge();
internalAdjudication.getRange("A3").values = [["Exact internal-paper fit is reviewed separately from inherited citations and external support."]];
internalAdjudication.getRange("A3:I3").format = { fill: "#DDEAF0", font: { name: bodyFont, size: 10, color: navy } };
const internalHeaders = ["Node","Adjudication","Source","Passage","Locator","Decision","Fit","Citations carried","Notes"];
internalAdjudication.getRange("A5:I5").values = [internalHeaders];
internalAdjudication.getRange("A5:I5").format = { fill: blue, font: { name: bodyFont, size: 9, bold: true, color: "#FFFFFF" }, wrapText: true };
const internalRows = fogInternalAdjudications.map((record) => [record.node_id, record.adjudication_id, record.source_id, record.passage_id, record.locator, record.decision, record.fit, record.citations_carried.join("; "), record.notes]);
internalAdjudication.getRange(`A6:I${5 + internalRows.length}`).values = internalRows;
internalAdjudication.getRange(`A6:I${5 + internalRows.length}`).format = { font: { name: bodyFont, size: 9, color: "#26333D" }, verticalAlignment: "top", wrapText: true, borders: { insideHorizontal: { style: "thin", color: "#E1E6EA" } } };
const internalTable = internalAdjudication.tables.add(`A5:I${5 + internalRows.length}`, true, "InternalAdjudicationTable");
internalTable.style = "TableStyleMedium2";
internalTable.showBandedColumns = false;
internalTable.showFilterButton = true;
internalAdjudication.freezePanes.freezeRows(5);
internalAdjudication.freezePanes.freezeColumns(2);
internalAdjudication.getRange("A:A").format.columnWidth = 11;
internalAdjudication.getRange("B:D").format.columnWidth = 28;
internalAdjudication.getRange("E:F").format.columnWidth = 27;
internalAdjudication.getRange("G:I").format.columnWidth = 42;
internalAdjudication.getRange(`A6:I${5 + internalRows.length}`).format.rowHeight = 76;

sourceAppraisals.getRange("A1:M2").merge();
sourceAppraisals.getRange("A1").values = [["Primary External Source Appraisals"]];
sourceAppraisals.getRange("A1:M2").format = { fill: navy, font: { name: titleFont, size: 20, bold: true, color: "#FFFFFF" }, verticalAlignment: "center" };
sourceAppraisals.getRange("A3:M3").merge();
sourceAppraisals.getRange("A3").values = [["Primary-content review records method, scope, limitations, polarity, and access depth; a DOI match alone is not support."]];
sourceAppraisals.getRange("A3:M3").format = { fill: "#DDEAF0", font: { name: bodyFont, size: 10, color: navy } };
const sourceHeaders = ["Nodes","Source ID","Citation","DOI","Primary URL","Access depth","Method","Result","Scope","Limitations","Polarity","Appraisal status","Recommended warrant"];
sourceAppraisals.getRange("A5:M5").values = [sourceHeaders];
sourceAppraisals.getRange("A5:M5").format = { fill: blue, font: { name: bodyFont, size: 9, bold: true, color: "#FFFFFF" }, wrapText: true };
const sourceRows = fogExternalAppraisals.map((record) => [record.nodes.join("; "), record.external_source_id, record.citation, record.doi, record.primary_url, record.access_depth, record.method, record.result, record.scope, record.limitations, record.polarity, record.appraisal_status, record.warrant_recommendation]);
sourceAppraisals.getRange(`A6:M${5 + sourceRows.length}`).values = sourceRows;
sourceAppraisals.getRange(`A6:M${5 + sourceRows.length}`).format = { font: { name: bodyFont, size: 9, color: "#26333D" }, verticalAlignment: "top", wrapText: true, borders: { insideHorizontal: { style: "thin", color: "#E1E6EA" } } };
const sourceTable = sourceAppraisals.tables.add(`A5:M${5 + sourceRows.length}`, true, "SourceAppraisalsTable");
sourceTable.style = "TableStyleMedium2";
sourceTable.showBandedColumns = false;
sourceTable.showFilterButton = true;
sourceAppraisals.freezePanes.freezeRows(5);
sourceAppraisals.freezePanes.freezeColumns(2);
sourceAppraisals.getRange("A:A").format.columnWidth = 11;
sourceAppraisals.getRange("B:B").format.columnWidth = 34;
sourceAppraisals.getRange("C:C").format.columnWidth = 46;
sourceAppraisals.getRange("D:E").format.columnWidth = 32;
sourceAppraisals.getRange("F:M").format.columnWidth = 38;
sourceAppraisals.getRange(`A6:M${5 + sourceRows.length}`).format.rowHeight = 120;

claimSourceWarrants.getRange("A1:I2").merge();
claimSourceWarrants.getRange("A1").values = [["Typed Claim-Source Warrants"]];
claimSourceWarrants.getRange("A1:I2").format = { fill: navy, font: { name: titleFont, size: 20, bold: true, color: "#FFFFFF" }, verticalAlignment: "center" };
claimSourceWarrants.getRange("A3:I3").merge();
claimSourceWarrants.getRange("A3").values = [["Each warrant is local to the stated claim. Unsupported generalizations remain explicit."]];
claimSourceWarrants.getRange("A3:I3").format = { fill: "#DDEAF0", font: { name: bodyFont, size: 10, color: navy } };
const warrantHeaders = ["Node","Edge","External source","Role","Polarity","Claim supported","Claim not supported","Typed warrant","Status"];
claimSourceWarrants.getRange("A5:I5").values = [warrantHeaders];
claimSourceWarrants.getRange("A5:I5").format = { fill: blue, font: { name: bodyFont, size: 9, bold: true, color: "#FFFFFF" }, wrapText: true };
const warrantRows = fogWarrants.map((record) => [record.node_id, record.edge_id, record.external_source_id, record.role, record.polarity, record.claim_supported, record.claim_not_supported, record.typed_warrant, record.warrant_status]);
claimSourceWarrants.getRange(`A6:I${5 + warrantRows.length}`).values = warrantRows;
claimSourceWarrants.getRange(`A6:I${5 + warrantRows.length}`).format = { font: { name: bodyFont, size: 9, color: "#26333D" }, verticalAlignment: "top", wrapText: true, borders: { insideHorizontal: { style: "thin", color: "#E1E6EA" } } };
const warrantTable = claimSourceWarrants.tables.add(`A5:I${5 + warrantRows.length}`, true, "ClaimSourceWarrantsTable");
warrantTable.style = "TableStyleMedium2";
warrantTable.showBandedColumns = false;
warrantTable.showFilterButton = true;
claimSourceWarrants.freezePanes.freezeRows(5);
claimSourceWarrants.freezePanes.freezeColumns(2);
claimSourceWarrants.getRange("A:A").format.columnWidth = 11;
claimSourceWarrants.getRange("B:C").format.columnWidth = 35;
claimSourceWarrants.getRange("D:E").format.columnWidth = 28;
claimSourceWarrants.getRange("F:G").format.columnWidth = 46;
claimSourceWarrants.getRange("H:I").format.columnWidth = 30;
claimSourceWarrants.getRange(`A6:I${5 + warrantRows.length}`).format.rowHeight = 92;

refs.getRange("A1:J2").merge();
refs.getRange("A1").values = [["Reference-State Taxonomy and Command Integration"]];
refs.getRange("A1:J2").format = { fill: navy, font: { name: titleFont, size: 20, bold: true, color: "#FFFFFF" }, verticalAlignment: "center" };
refs.getRange("A4:J4").values = [["Class","Code","Question","Object","Generator","Direct evaluation","Prohibited substitution","OFS role","Graph nodes","Fault"]];
refs.getRange("A4:J4").format = { fill: blue, font: { name: bodyFont, size: 9, bold: true, color: "#FFFFFF" }, wrapText: true };
const refRows = [
  ["Oracle","O","What is known by construction?","x_t^O or generated trajectory","Synthetic/controlled generator","Reconstruction and projection error","Not external-world truth","Synthetic harness / controlled world","REF-2, REF-6","F04"],
  ["Realized empirical","E","What later became observable?","Versioned Cartographer reconstruction","Evidence through t+h plus reconstruction frame","Forecast and realized-intervention residual","Not metaphysical truth","Cartographer read-back","REF-3, REF-6","F04,F14"],
  ["Counterfactual","CF","What would occur under intervention u?","Predicted state or trajectory gamma_u","TypedWorld / causal or simulation model","Counterfactual error only if u is executed","Not observation or desired state","TypedWorld scenario","REF-4, REF-6","F04"],
  ["Desired / admissible","D","Where should the system be?","Target state or admissible region Omega*","PRA, safety, requirements, viability, policy","Goal deviation and cost-to-go","Not actual or predicted state","PRA / intent contract","REF-5, REF-7, REF-8","F04,F18,F33"]
];
refs.getRange("A5:J8").values = refRows;
refs.getRange("A5:J8").format = { font: { name: bodyFont, size: 9 }, wrapText: true, verticalAlignment: "top", borders: { insideHorizontal: { style: "thin", color: "#D9E0E5" } } };
refs.getRange("A10:J10").merge();
refs.getRange("A10").values = [["Recursive Command coupling"]];
refs.getRange("A10:J10").format = { fill: teal, font: { name: bodyFont, bold: true, color: "#FFFFFF" } };
refs.getRange("A11:C16").values = [
  ["Command object","Typed role","Required contract"],
  ["Subordinate Command","Embedded observer over bounded jurisdiction","Observation kernel plus local evidence/warrant"],
  ["Projection edge","Controlled representation to parent/peer","REF-10 correspondence contract; provenance and uncertainty preservation"],
  ["Chief Command","Higher-order observer and coordinator","No oracle privilege; derives claims only from admissible composed evidence"],
  ["Intent","Desired/admissible-state and constraint declaration","REF-D target plus independent action authority"],
  ["Read-back","Realized empirical reference after action/time","Versioned Cartographer reconstruction with residual diagnostics"]
];
refs.getRange("A11:C11").format = { fill: pale, font: { name: bodyFont, bold: true, color: navy } };
refs.getRange("A12:C16").format = { font: { name: bodyFont, size: 9 }, wrapText: true, verticalAlignment: "top", borders: { insideHorizontal: { style: "thin", color: "#D9E0E5" } } };
refs.freezePanes.freezeRows(4);
refs.getRange("A:A").format.columnWidth = 20;
refs.getRange("B:B").format.columnWidth = 10;
refs.getRange("C:J").format.columnWidth = 26;
refs.getRange("A5:J8").format.rowHeight = 70;
refs.getRange("A12:C16").format.rowHeight = 48;

sources.getRange("A1:F2").merge();
sources.getRange("A1").values = [["Source and Provenance Register"]];
sources.getRange("A1:F2").format = { fill: navy, font: { name: titleFont, size: 20, bold: true, color: "#FFFFFF" }, verticalAlignment: "center" };
sources.getRange("A4:F4").values = [["Source","Type","Status","Role in v3","Location","Boundary"]];
sources.getRange("A4:F4").format = { fill: blue, font: { name: bodyFont, bold: true, color: "#FFFFFF" } };
sources.getRange("A5:F11").values = [
  ["Exploring Quantum Observability","Conversation reference","Bounded source context","v0.2 graph, red-team faults, REF-1 through REF-10","chatgpt-conversation://6a870806-b950-83ea-8584-ce30ce02ccf6","Conversation text is a source record, not independent evidence."],
  ["Research Monograph","Linear project","Active","Canonical issue system of record","https://linear.app/invariantdynamics/project/research-monograph-cde56fccc4f3","Workbook is a snapshot, not live synchronization."],
  ["Recursive Command Architecture for OFS","Completed internal architecture paper","Completed 2026-08-20","Adds typed recursive Command, jurisdiction, intent, projection, authority, and federation couplings","corpus://icloud/Recursive_Command_Architecture_for_OFS.pdf","Completion does not promote empirical or formal evidence stage."],
  ["OFS as an Organizational Intelligence and Neuralspace Command Architecture","Completed internal concept paper v0.1","Completed 2026-08-20","Adds Flight/Command organization, relative information, neuralspace control, SOC-Mesh, and Active Cartography couplings","corpus://icloud/OFS_Neuralspace_Command_Architecture_v0.1.pdf","Internal architecture claims remain hypotheses or design propositions unless validated."],
  ["Claim Graph v3.1","Generated synthesis","Working formal artifact","Integrates accepted corrections and preserves open gates","outputs/structural-observability-claim-graph-v3.md","Not a publication, adoption decision, or scientific validation."],
  ["Beyond Belief Propagation: Cluster-Corrected Tensor Network Contraction with Exponential Convergence","External primary paper","Reference intake only","Candidate local-to-global correction, correlation-decay, and fixed-point precedent","doi:10.1103/sdlx-d3tn","No FOG warrant; OFS correspondence remains analogical until a node-specific appraisal."],
  ["Cognitive Machine Learning for OT Security","External primary paper","Reference intake only","Candidate OT observer-instrument and SOC-Mesh comparison source","doi:10.1109/ACCESS.2026.3720760","No FOG warrant; detector architecture does not establish heterogeneous observer governance or an OFS theory."]
];
sources.getRange("A5:F11").format = { font: { name: bodyFont, size: 9 }, wrapText: true, verticalAlignment: "top", borders: { insideHorizontal: { style: "thin", color: "#D9E0E5" } } };
sources.getRange("A:A").format.columnWidth = 44;
sources.getRange("B:D").format.columnWidth = 26;
sources.getRange("E:E").format.columnWidth = 55;
sources.getRange("F:F").format.columnWidth = 42;
sources.getRange("A5:F11").format.rowHeight = 66;

lists.getRange("A1:D1").values = [["Priority","Status","Disposition","Owner"]];
lists.getRange("A2:A4").values = [["Urgent"],["High"],["Medium"]];
lists.getRange("B2:B7").values = [["Backlog"],["In Progress"],["In Review"],["Blocked"],["Done"],["Canceled"]];
lists.getRange("C2:C13").values = [["Open"],["Accepted"],["Formalized"],["Open formal problem"],["Provisional"],["Provisional closure"],["Kill test"],["Kill hierarchy"],["Quarantined"],["Programmatic"],["New"],["Closed"]];
lists.getRange("D2:D3").values = [["Zac Nickens"],["Unassigned"]];
lists.getRange("A1:D1").format = { fill: navy, font: { name: bodyFont, bold: true, color: "#FFFFFF" } };
lists.getRange("A:D").format.columnWidth = 24;

await fs.mkdir(outputDir, { recursive: true });
await fs.mkdir(previewDir, { recursive: true });

const keyInspect = await workbook.inspect({ kind: "table", range: "Dashboard!A1:H20", include: "values,formulas", tableMaxRows: 24, tableMaxCols: 10, maxChars: 12000 });
console.log("KEY_INSPECT\n" + keyInspect.ndjson);
const verificationInspect = await workbook.inspect({ kind: "table", range: `FOG Verification!A1:L${5 + verificationRows.length}`, include: "values,formulas", tableMaxRows: 10, tableMaxCols: 12, maxChars: 16000 });
console.log("VERIFICATION_INSPECT\n" + verificationInspect.ndjson);
const errorScan = await workbook.inspect({ kind: "match", searchTerm: "#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A", options: { useRegex: true, maxResults: 300 }, summary: "final formula error scan", maxChars: 5000 });
console.log("ERROR_SCAN\n" + errorScan.ndjson);

for (const [sheetName, range] of [["Dashboard","A1:H25"],["Fault Ledger",`A1:S${5+rows.length}`],["Critical Node Intake",`A1:N${5+criticalRows.length}`],["FOG Appraisal",`A1:L${5+fogRows.length}`],["FOG Verification",`A1:L${5+verificationRows.length}`],["Internal Adjudication",`A1:I${5+internalRows.length}`],["Source Appraisals",`A1:M${5+sourceRows.length}`],["Claim-Source Warrants",`A1:I${5+warrantRows.length}`],["Reference Integration","A1:J16"],["Sources","A1:F11"],["Lists","A1:D13"]]) {
  const preview = await workbook.render({ sheetName, range, scale: 1, format: "png" });
  await fs.writeFile(`${previewDir}/${sheetName.toLowerCase().replaceAll(" ","-")}.png`, new Uint8Array(await preview.arrayBuffer()));
}

const output = await SpreadsheetFile.exportXlsx(workbook);
const userOutput = path.join(outputDir, "research-monograph-fault-ledger.xlsx");
await output.save(userOutput);
await output.save(repositoryOutput);
await fs.rm(`${userOutput}.inspect.ndjson`, { force: true });
await fs.rm(`${repositoryOutput}.inspect.ndjson`, { force: true });
console.log(`OUTPUT ${userOutput}`);
console.log(`REPOSITORY_OUTPUT ${repositoryOutput}`);

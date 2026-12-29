#!/usr/bin/env python3
"""Build the hash-bound intake for the computational-holography research note."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[2]
PACKAGE = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "computational-holography-observer-conditioned-reality-intake-v0.1"
)
SEED = ROOT / (
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.4/artifacts"
)
SESSION_LOG = Path(
    "<local-codex>/sessions/2026/08/20/"
    "rollout-2026-08-20T18-42-45-01a0218e-3f3a-7431-9e68-9b3894c0240f.jsonl"
)

SOURCE_ID = "INT-CHOR-0.1"
SOURCE_ITEM_ID = "msg_01a03f65-234a-7e62-8a84-ab751e30001d"
SOURCE_TURN_ID = "01a03f61-b709-7b81-97ca-7bee9d883588"
SOURCE_EVENT_TIMESTAMP = "2026-08-26T18:46:27.914Z"
SOURCE_MESSAGE_SHA256 = "f101e6e4dc709431ed95e131b12c07c134c0ca716000e8beffe81413fe58b78c"
SOURCE_NOTE_SHA256 = "b208212e6ed05cb37171b6c70c97437f69adaad5c7a153af7e8a2a80841dc3a4"
SOURCE_PREAMBLE = "I just wrote up these notes:\n\n"
STATUS = "READY_FOR_INTERNAL_CLAIM_ADJUDICATION_EXTERNAL_FULL_TEXT_APPRAISAL_NOT_STARTED"
NEXT_GATE = "ADJUDICATE_TRN_1_FND_1_SHARED_CLAIM_BOUNDARY"
ROUTED_NODE_IDS = ("TRN-1", "FND-1", "ABS-1", "PS-1", "FRM-3", "REC-1")

PARENT_HASHES = {
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.4/artifacts/manifest-v0.4.json":
        "90140549a475405d32d5e006792ddaf863c4fb44ef955a0e4fd0fedd28d5cf81",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.4/artifacts/seed.lock.json":
        "3dfb27987429dd18cb21dd4a409b12237145a095ce5a6a70ee253d1074023f5b",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.4/artifacts/claim-graph-spine-data.json":
        "db8e62055a0a7802c37b525be3bc82e97536789fa6b316c61fa9b631e4aa3479",
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.4/artifacts/critical-band-routing-v0.4.jsonl":
        "3e2d79eda34256b15e7663e9092b281e89b98a02b9e78b07652b7f4121621bd1",
}

SECTION_HEADINGS = [
    ("ABSTRACT", "Abstract"),
    ("S01", "1. The Seed Graph"),
    ("S02", "2. The Core Synthesis"),
    ("S03", "3. Holography and Computational Irreducibility Solve Different Problems"),
    ("S04", "4. From a Static Boundary to a Self-Rewriting Boundary"),
    ("S05", "5. Reality as Invariant Structure Under Admissible Transformation"),
    ("S06", "6. Observer Frames as Bounded Projections of the Evolving Substrate"),
    ("S07", "7. Distinguishability as a Candidate Fundamental Invariant"),
    ("S08", "8. Quantum Error Correction as Multi-Observer Reconstruction"),
    ("S09", "9. Information-Induced Geometry"),
    ("S10", "10. Computational Irreducibility Produces a New Class of Blindness"),
    ("S11", "11. Computational Depth as a Dimension of Observer Geometry"),
    ("S12", "12. Reducibility Pockets Inside an Irreducible Substrate"),
    ("S13", "13. The Candidate Unified Architecture"),
    ("S14", "14. A Candidate Measure of Observer Closure"),
    ("S15", "15. The Historical Textual Graph as a Separate Testbed"),
    ("S16", "16. Candidate Invariant Family"),
    ("S17", "17. Research Hypotheses"),
    ("S18", "18. Immediate Formal Research Program"),
    ("S19", "19. Why This Matters for Artificial and Complex Systems"),
    ("S20", "20. Implication for Structural Similitude"),
    ("S21", "21. Implication for the Epistemic Array"),
    ("S22", "22. Boundaries of the Claim"),
    ("S23", "23. Source Anchors"),
    ("S24", "24. Working Thesis"),
]

PROPOSED_NODES = [
    {
        "node_id": "PROPOSED-COMPOBS-1",
        "title": "Computational Observability Is Budget-Indexed",
        "candidate_definition": "Recoverability or predictability is indexed by observer, target, state, horizon, and declared computational budget.",
        "proposal_status": "PROPOSED_NOT_IN_V0.4_GRAPH",
        "nearest_existing_nodes": ["REC-1", "FRM-3", "PS-1"],
    },
    {
        "node_id": "PROPOSED-DYNBLIND-1",
        "title": "Distinction Latency Captures Dynamical Blindness",
        "candidate_definition": "States that are presently equivalent for a frame may become distinguishable only after evolution; latency is the first separating horizon.",
        "proposal_status": "PROPOSED_NOT_IN_V0.4_GRAPH",
        "nearest_existing_nodes": ["PS-1", "OBS-2"],
    },
    {
        "node_id": "PROPOSED-OCLOSURE-1",
        "title": "Observer Closure Is Projection-Evolution Commutation",
        "candidate_definition": "An observer-level dynamics is closed when projected full evolution agrees, within a declared divergence, with evolution in the projected model.",
        "proposal_status": "PROPOSED_NOT_IN_V0.4_GRAPH",
        "nearest_existing_nodes": ["FRM-3", "REC-1", "CAL-2"],
    },
    {
        "node_id": "PROPOSED-HOLOBRIDGE-1",
        "title": "Holographic Reconstruction Is a Bounded-Recoverability Testbed",
        "candidate_definition": "Holographic and quantum-error-correction formalisms are candidate testbeds for bounded reconstruction, not evidence that Structural Observability is a theory of quantum gravity.",
        "proposal_status": "PROPOSED_NOT_IN_V0.4_GRAPH",
        "nearest_existing_nodes": ["REC-1", "GEO-1", "QSO-3"],
    },
    {
        "node_id": "PROPOSED-REWRITE-1",
        "title": "Rewrite-Substrate-Geometry-Observer Stack",
        "candidate_definition": "A research architecture connects admissible rewrites, evolving relational substrate, induced information geometry, reconstructed bulk, and observer-conditioned worlds.",
        "proposal_status": "PROPOSED_NOT_IN_V0.4_GRAPH",
        "nearest_existing_nodes": ["TRN-1", "FND-1", "REC-1"],
    },
    {
        "node_id": "PROPOSED-TXTHIST-1",
        "title": "Textual Transmission Is a Separate Observer-Transform Testbed",
        "candidate_definition": "Historical witnesses may test structural preservation under transmission while remaining evidentially separate from physical mechanism claims.",
        "proposal_status": "PROPOSED_NOT_IN_V0.4_GRAPH",
        "nearest_existing_nodes": ["TRN-1", "SIM-4"],
    },
]


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_jsonl(path: Path, rows: Iterable[dict[str, Any]]) -> None:
    path.write_text(
        "".join(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for row in rows),
        encoding="utf-8",
    )


def read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"expected object: {path}")
    return value


def verify_parent_hashes() -> None:
    for relative, expected in PARENT_HASHES.items():
        actual = sha256_file(ROOT / relative)
        if actual != expected:
            raise RuntimeError(f"parent hash mismatch: {relative}: {actual} != {expected}")


def extract_source_message() -> tuple[str, dict[str, Any]]:
    matches: list[tuple[str, dict[str, Any]]] = []
    with SESSION_LOG.open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            event = json.loads(line)
            if event.get("type") != "response_item":
                continue
            payload = event.get("payload", {})
            if payload.get("id") != SOURCE_ITEM_ID or payload.get("role") != "user":
                continue
            for item in payload.get("content", []):
                if isinstance(item, dict) and item.get("type") == "input_text":
                    matches.append(
                        (
                            str(item.get("text", "")),
                            {
                                "session_log": str(SESSION_LOG),
                                "event_line_at_extraction": line_number,
                                "event_type": event.get("type"),
                                "event_timestamp": event.get("timestamp"),
                                "response_item_id": payload.get("id"),
                                "turn_id": payload.get("internal_chat_message_metadata_passthrough", {}).get("turn_id"),
                                "role": payload.get("role"),
                                "content_type": item.get("type"),
                            },
                        )
                    )
    if len(matches) != 1:
        raise RuntimeError(f"expected one source event, found {len(matches)}")
    message, provenance = matches[0]
    if sha256_bytes(message.encode("utf-8")) != SOURCE_MESSAGE_SHA256:
        raise RuntimeError("source message hash mismatch")
    if not message.startswith(SOURCE_PREAMBLE):
        raise RuntimeError("source preamble mismatch")
    note = message[len(SOURCE_PREAMBLE):]
    if sha256_bytes(note.encode("utf-8")) != SOURCE_NOTE_SHA256:
        raise RuntimeError("source note hash mismatch")
    if provenance["event_timestamp"] != SOURCE_EVENT_TIMESTAMP:
        raise RuntimeError("source timestamp mismatch")
    if provenance["turn_id"] != SOURCE_TURN_ID:
        raise RuntimeError("source turn mismatch")
    return message, provenance


def parse_sections(note: str) -> tuple[list[dict[str, Any]], dict[str, dict[str, Any]]]:
    lines = note.splitlines()
    heading_positions: list[tuple[str, str, int]] = []
    for key, heading in SECTION_HEADINGS:
        matches = [index for index, line in enumerate(lines) if line == heading]
        if len(matches) != 1:
            raise RuntimeError(f"expected one section heading {heading!r}, found {len(matches)}")
        heading_positions.append((key, heading, matches[0]))
    if heading_positions != sorted(heading_positions, key=lambda item: item[2]):
        raise RuntimeError("section headings out of order")

    boundaries: list[tuple[str, str, int, int]] = [("FRONT", "Front matter", 0, heading_positions[0][2])]
    for index, (key, heading, start) in enumerate(heading_positions):
        end = heading_positions[index + 1][2] if index + 1 < len(heading_positions) else len(lines)
        boundaries.append((key, heading, start, end))

    line_offsets: list[int] = []
    cursor = 0
    for line in lines:
        line_offsets.append(cursor)
        cursor += len(line) + 1

    passages: list[dict[str, Any]] = []
    section_map: dict[str, dict[str, Any]] = {}
    for ordinal, (key, heading, start, end) in enumerate(boundaries, start=1):
        while end > start and lines[end - 1] == "":
            end -= 1
        text = "\n".join(lines[start:end])
        char_start = line_offsets[start] if start < len(line_offsets) else len(note)
        char_end = char_start + len(text)
        row = {
            "passage_id": f"PASS-{SOURCE_ID}-{ordinal:05d}",
            "source_id": SOURCE_ID,
            "section_key": key,
            "heading": heading,
            "source_file": "source-note.md",
            "line_start": start + 1,
            "line_end": end,
            "char_start": char_start,
            "char_end_exclusive": char_end,
            "text": text,
            "text_sha256": sha256_bytes(text.encode("utf-8")),
            "passage_status": "FROZEN_INTERNAL_PASSAGE_NOT_ADJUDICATED",
            "warrant_status": "NO_WARRANT",
        }
        passages.append(row)
        section_map[key] = row
    return passages, section_map


def _section_lines(section: dict[str, Any]) -> list[str]:
    return str(section["text"]).splitlines()


def paragraph_excerpt(section: dict[str, Any], anchor: str) -> tuple[str, int, int]:
    lines = _section_lines(section)
    matches = [index for index, line in enumerate(lines) if anchor in line]
    if len(matches) != 1:
        raise RuntimeError(f"paragraph anchor {anchor!r} found {len(matches)} times in {section['section_key']}")
    start = matches[0]
    while start > 0 and lines[start - 1] != "":
        start -= 1
    end = matches[0] + 1
    while end < len(lines) and lines[end] != "":
        end += 1
    excerpt = "\n".join(lines[start:end])
    absolute_start = int(section["line_start"]) + start
    absolute_end = int(section["line_start"]) + end - 1
    return excerpt, absolute_start, absolute_end


def range_excerpt(
    section: dict[str, Any],
    start_anchor: str,
    end_anchor: str | None = None,
) -> tuple[str, int, int]:
    lines = _section_lines(section)
    starts = [index for index, line in enumerate(lines) if start_anchor in line]
    if len(starts) != 1:
        raise RuntimeError(f"range start {start_anchor!r} found {len(starts)} times in {section['section_key']}")
    start = starts[0]
    if end_anchor is None:
        end = len(lines)
    else:
        ends = [index for index, line in enumerate(lines) if index > start and end_anchor in line]
        if len(ends) != 1:
            raise RuntimeError(f"range end {end_anchor!r} found {len(ends)} times in {section['section_key']}")
        end = ends[0]
    while end > start and lines[end - 1] == "":
        end -= 1
    excerpt = "\n".join(lines[start:end])
    absolute_start = int(section["line_start"]) + start
    absolute_end = int(section["line_start"]) + end - 1
    return excerpt, absolute_start, absolute_end


def line_excerpt(section: dict[str, Any], anchor: str) -> tuple[str, int, int]:
    lines = _section_lines(section)
    matches = [index for index, line in enumerate(lines) if anchor in line]
    if len(matches) != 1:
        raise RuntimeError(f"line anchor {anchor!r} found {len(matches)} times in {section['section_key']}")
    index = matches[0]
    line = lines[index]
    absolute = int(section["line_start"]) + index
    return line, absolute, absolute


def claim_definitions() -> list[dict[str, Any]]:
    claims: list[dict[str, Any]] = []

    def add(
        summary: str,
        claim_type: str,
        epistemic_role: str,
        section_key: str,
        mode: str,
        start_anchor: str,
        node_ids: list[str],
        end_anchor: str | None = None,
    ) -> None:
        claims.append(
            {
                "claim_summary": summary,
                "claim_type": claim_type,
                "epistemic_role": epistemic_role,
                "section_key": section_key,
                "excerpt_mode": mode,
                "start_anchor": start_anchor,
                "end_anchor": end_anchor,
                "candidate_node_ids": node_ids,
            }
        )

    # Externally anchored background statements. Identity verification is not support appraisal.
    add("Newton Project ALCH00017 identifies Keynes MS 28 as Newton's English translation, Latin transcription, and commentary on the Tabula Smaragdina.", "HISTORICAL_SOURCE_CLAIM", "BACKGROUND_CLAIM_PENDING_FULL_TEXT_APPRAISAL", "S01", "paragraph", "The Newton Project establishes", ["PROPOSED-TXTHIST-1"])
    add("Newton Project ALCH00049 identifies Keynes MS 60 as another Latin copy with a Theatrum Chemicum volume and page reference.", "HISTORICAL_SOURCE_CLAIM", "BACKGROUND_CLAIM_PENDING_FULL_TEXT_APPRAISAL", "S01", "paragraph", "The Newton Project establishes", ["PROPOSED-TXTHIST-1"])
    add("Van Bladel's reception history links Arabic Hermes traditions with Enoch and Idris.", "HISTORICAL_SOURCE_CLAIM", "BACKGROUND_CLAIM_PENDING_FULL_TEXT_APPRAISAL", "S01", "paragraph", "Kevin van Bladel’s work", ["PROPOSED-TXTHIST-1"])
    add("'t Hooft's 1993 work formulates dimensional reduction in quantum gravity.", "PHYSICS_BACKGROUND_CLAIM", "BACKGROUND_CLAIM_PENDING_FULL_TEXT_APPRAISAL", "S01", "paragraph", "‘t Hooft’s 1993 work", ["FND-1", "PROPOSED-HOLOBRIDGE-1"])
    add("Maldacena's 1997 preprint supplies the foundational AdS/CFT bulk-boundary conjecture.", "PHYSICS_BACKGROUND_CLAIM", "BACKGROUND_CLAIM_PENDING_FULL_TEXT_APPRAISAL", "S01", "paragraph", "‘t Hooft’s 1993 work", ["REC-1", "PROPOSED-HOLOBRIDGE-1"])
    add("Ryu and Takayanagi relate boundary entanglement entropy to bulk geometric area.", "PHYSICS_BACKGROUND_CLAIM", "BACKGROUND_CLAIM_PENDING_FULL_TEXT_APPRAISAL", "S01", "paragraph", "Ryu and Takayanagi then connect", ["GEO-1", "REC-1", "PROPOSED-HOLOBRIDGE-1"])
    add("Holographic quantum-error-correction models identify bulk and boundary degrees of freedom with logical and physical degrees of freedom.", "PHYSICS_BACKGROUND_CLAIM", "BACKGROUND_CLAIM_PENDING_FULL_TEXT_APPRAISAL", "S01", "paragraph", "Ryu and Takayanagi then connect", ["REC-1", "PROPOSED-HOLOBRIDGE-1"])
    add("Entanglement-wedge reconstruction specifies conditions under which a bounded boundary region reconstructs bulk operators.", "PHYSICS_BACKGROUND_CLAIM", "BACKGROUND_CLAIM_PENDING_FULL_TEXT_APPRAISAL", "S01", "paragraph", "Ryu and Takayanagi then connect", ["REC-1", "PROPOSED-HOLOBRIDGE-1"])
    add("Wolfram's computational-irreducibility claim denies a generally efficient shortcut from rules and initial conditions to complex future behavior.", "COMPUTATION_BACKGROUND_CLAIM", "BACKGROUND_CLAIM_PENDING_FULL_TEXT_APPRAISAL", "S01", "paragraph", "Wolfram’s formulation of computational irreducibility", ["ABS-1", "PROPOSED-COMPOBS-1"])
    add("'t Hooft's dimensional-reduction paper uses Boolean variables on a two-dimensional lattice and cellular automata as an example.", "CROSS_LITERATURE_BACKGROUND_CLAIM", "BACKGROUND_CLAIM_PENDING_FULL_TEXT_APPRAISAL", "S01", "paragraph", "A notable historical intersection", ["TRN-1", "FND-1", "PROPOSED-REWRITE-1"])
    add("Dong, Harlow, and Wall formalize entanglement-wedge reconstruction for bulk operators associated with a bounded boundary region.", "PHYSICS_BACKGROUND_CLAIM", "BACKGROUND_CLAIM_PENDING_FULL_TEXT_APPRAISAL", "S06", "paragraph", "A restricted boundary region", ["REC-1", "PROPOSED-HOLOBRIDGE-1"])
    add("JLMS connects boundary-region relative entropy with bulk relative entropy under holographic conditions.", "PHYSICS_BACKGROUND_CLAIM", "BACKGROUND_CLAIM_PENDING_FULL_TEXT_APPRAISAL", "S07", "paragraph", "The JLMS result connects", ["PS-1", "INF-1", "REC-1", "PROPOSED-HOLOBRIDGE-1"])
    add("Pastawski and colleagues construct toy models with multiply representable bulk logical operators on boundary regions.", "PHYSICS_BACKGROUND_CLAIM", "BACKGROUND_CLAIM_PENDING_FULL_TEXT_APPRAISAL", "S08", "paragraph", "Pastawski, Yoshida", ["REC-1", "FRM-3", "PROPOSED-HOLOBRIDGE-1"])
    add("Swingle organizes quantum information by scale and derives a higher-dimensional geometry from that organization.", "PHYSICS_BACKGROUND_CLAIM", "BACKGROUND_CLAIM_PENDING_FULL_TEXT_APPRAISAL", "S09", "paragraph", "Brian Swingle’s entanglement-renormalization", ["GEO-1", "ABS-1", "PROPOSED-HOLOBRIDGE-1"])
    add("The proposed physics lineage runs from black-hole entropy and area scaling through holography, entanglement geometry, error correction, and bounded reconstruction.", "LITERATURE_SYNTHESIS", "USER_AUTHORED_SYNTHESIS_PENDING_APPRAISAL", "S01", "range", "Its principal relation chain is approximately:", ["GEO-1", "REC-1", "PROPOSED-HOLOBRIDGE-1"], "‘t Hooft’s 1993 work")

    # Core synthesis and formal proposals.
    add("Replace a static holographic surface with a dynamic informational or relational boundary state.", "FORMAL_HYPOTHESIS", "USER_AUTHORED_HYPOTHESIS", "S02", "paragraph", "The simplest form of the proposal begins", ["TRN-1", "FND-1", "PROPOSED-REWRITE-1"])
    add("Treat bulk geometry as a reconstruction associated with an evolving informational substrate rather than as an independently updated second world.", "FORMAL_HYPOTHESIS", "USER_AUTHORED_HYPOTHESIS", "S02", "paragraph", "The bulk is therefore not necessarily", ["FND-1", "REC-1", "GEO-1", "PROPOSED-REWRITE-1"])
    add("Representational compression does not imply computational compression of causal evolution.", "SYNTHESIS_CLAIM", "USER_AUTHORED_SYNTHESIS_PENDING_APPRAISAL", "S03", "paragraph", "A system could be encoded by", ["ABS-1", "PROPOSED-COMPOBS-1"])
    add("Compact laws or encodings may generate high effective complexity because rule description length and computational depth differ.", "SYNTHESIS_CLAIM", "USER_AUTHORED_SYNTHESIS_PENDING_APPRAISAL", "S03", "paragraph", "This suggests a direct explanation", ["ABS-1", "PROPOSED-COMPOBS-1"])
    add("Distinguish fixed-rule dynamics, state-dependent rule selection, and rule-space evolution.", "FORMAL_TAXONOMY", "USER_AUTHORED_DEFINITION_CANDIDATE", "S04", "range", "Three possibilities should be distinguished.", ["TRN-1", "PROPOSED-REWRITE-1"], "The third case")
    add("The admissible-change problem should specify what can change and what constrains change, directing analysis toward invariants.", "METHOD_PROPOSAL", "USER_AUTHORED_RESEARCH_PROGRAM", "S04", "range", "The critical research question is therefore:", ["TRN-1", "INF-4", "PROPOSED-REWRITE-1"])
    add("Persistent physical identity should be assigned to relational structure preserved across admissible transformation rather than instantaneous state alone.", "ONTOLOGICAL_HYPOTHESIS", "USER_AUTHORED_HYPOTHESIS", "S05", "paragraph", "A persistent physical object or law", ["FND-1", "INF-4", "TRN-1"])
    add("Model states as objects and rewrites as morphisms, with groupoid-like structure when transformations are suitably invertible.", "FORMAL_HYPOTHESIS", "USER_AUTHORED_HYPOTHESIS", "S05", "range", "States become objects in a transformation category:", ["TRN-1", "FND-1", "INF-4"], "Persistent entities can then")
    add("An observer accesses a projection and therefore an observer-relative quotient of the underlying substrate.", "FORMAL_DEFINITION", "USER_AUTHORED_DEFINITION_CANDIDATE", "S06", "range", "Observers do not receive direct access", ["FRM-3", "PS-1", "OBS-2"], "This formalizes")
    add("Define observable and blind regions through frame-conditioned reconstructability.", "FORMAL_DEFINITION", "USER_AUTHORED_DEFINITION_CANDIDATE", "S06", "range", "The generalized Structural Observability analogue is:", ["PS-1", "OBS-2", "REC-1"], None)
    add("Characterize frames through the distinguishability geometry they preserve.", "FORMAL_HYPOTHESIS", "USER_AUTHORED_HYPOTHESIS", "S07", "range", "This motivates a generalized observer invariant:", ["PS-1", "FRM-3", "INF-1"], "Two frames could")
    add("Task-relative frame equivalence may depend on preserved relevant distinctions even when raw observations differ.", "FORMAL_HYPOTHESIS", "USER_AUTHORED_HYPOTHESIS", "S07", "paragraph", "This yields a stronger equivalence criterion", ["FRM-3", "PS-1"])
    add("Multi-observer Structural Observability should model invariants with redundant local realizations.", "ARCHITECTURE_PROPOSAL", "USER_AUTHORED_RESEARCH_PROGRAM", "S08", "range", "This suggests that multi-observer", ["REC-1", "FRM-3"], None)
    add("Relational information structure is a candidate source of emergent geometry.", "FORMAL_HYPOTHESIS", "USER_AUTHORED_HYPOTHESIS", "S09", "range", "This points toward a larger principle:", ["GEO-1", "MOF-1", "PROPOSED-HOLOBRIDGE-1"], "The geometry need not")
    add("Decompose blindness into epistemic, computational, and dynamical blind sets.", "FORMAL_TAXONOMY", "USER_AUTHORED_DEFINITION_CANDIDATE", "S10", "range", "This suggests at least three blind-set types.", ["PS-1", "OBS-2", "PROPOSED-COMPOBS-1", "PROPOSED-DYNBLIND-1"], None)
    add("A currently hidden substrate distinction may be causally important yet become observable only after evolution.", "DYNAMICAL_HYPOTHESIS", "USER_AUTHORED_HYPOTHESIS", "S10", "range", "Thus a distinction can be:", ["PS-1", "PROPOSED-DYNBLIND-1"], "This suggests at least")
    add("Observer geometry may combine observational access, computational effort, and distinction-exposure dynamics.", "FORMAL_HYPOTHESIS", "USER_AUTHORED_HYPOTHESIS", "S11", "range", "This suggests a composite geometry:", ["FRM-3", "MOF-1", "PROPOSED-COMPOBS-1", "PROPOSED-DYNBLIND-1"], None)
    add("Task-relevant invariants are candidate pockets of reducibility within otherwise irreducible dynamics.", "SYNTHESIS_CLAIM", "USER_AUTHORED_HYPOTHESIS", "S12", "range", "This provides a precise connection:", ["ABS-1", "INF-4", "SIM-1", "PROPOSED-COMPOBS-1"], None)
    add("Organize the synthesis into rewrite law, computational substrate, informational geometry, bulk reconstruction, and observer worlds.", "ARCHITECTURE_PROPOSAL", "USER_AUTHORED_RESEARCH_PROGRAM", "S13", "range", "The synthesis can be represented as five levels.", ["FND-1", "TRN-1", "REC-1", "PROPOSED-REWRITE-1"], "The research problem")
    add("Projection and evolution commute only when the observer admits a closed effective dynamics; noncommutation is candidate structural blindness.", "FORMAL_HYPOTHESIS", "USER_AUTHORED_HYPOTHESIS", "S13", "range", "The central mathematical question", ["FRM-3", "REC-1", "PROPOSED-OCLOSURE-1"], None)
    add("Define observer closure error as divergence between projected full evolution and effective projected-state evolution.", "MEASUREMENT_DEFINITION", "USER_AUTHORED_DEFINITION_CANDIDATE", "S14", "range", "Define closure error:", ["FRM-3", "CAL-2", "PROPOSED-OCLOSURE-1"], None)
    add("Keep Hermetic, Enoch, and Newton transmission history epistemically separate while using it as a second observer-transform testbed.", "METHOD_BOUNDARY", "USER_AUTHORED_BOUNDARY", "S15", "paragraph", "The Hermetic/Enoch/Newton material should remain", ["SIM-4", "PROPOSED-TXTHIST-1"])

    invariant_specs = [
        ("(I_1): Representation invariance", "(I_2):", "The same latent relation may admit multiple local representations.", ["REC-1", "FRM-3", "INF-4"]),
        ("(I_2): Observer-conditioned distinguishability", "(I_3):", "A frame is characterized by preserved distinctions.", ["PS-1", "INF-1", "FRM-3"]),
        ("(I_3): Partial reconstructability", "(I_4):", "A bounded frame may reconstruct a proper subset of latent structure.", ["REC-1", "OBS-2"]),
        ("(I_4): Distributed encoding", "(I_5):", "A latent relation may be redundantly represented across accessible regions.", ["REC-1"]),
        ("(I_5): Information-induced geometry", "(I_6):", "Geometry may arise from relational information patterns.", ["GEO-1", "PROPOSED-HOLOBRIDGE-1"]),
        ("(I_6): Cross-scale structural preservation", "(I_7):", "Coarse-graining may preserve task-relevant relation despite microscopic change.", ["ABS-1", "SIM-1"]),
        ("(I_7): Rewrite invariance", "(I_8):", "Persistent entities may be structures preserved across admissible transformations.", ["TRN-1", "INF-4"]),
        ("(I_8): Predictive reducibility of invariants", "(I_9):", "Invariant-level dynamics may remain reducible when complete dynamics does not.", ["ABS-1", "PROPOSED-COMPOBS-1"]),
        ("(I_9): Observer-dynamics closure", None, "An observer has a self-contained effective model when projection and evolution approximately commute.", ["FRM-3", "PROPOSED-OCLOSURE-1"]),
    ]
    for start, end, summary, nodes in invariant_specs:
        add(summary, "CANDIDATE_INVARIANT", "USER_AUTHORED_INVARIANT_CANDIDATE", "S16", "range", start, nodes, end)

    hypothesis_specs = [
        ("H1 —", "H2 —", "Distinguishability may be a better cross-domain invariant than representation.", ["PS-1", "FRM-3", "INF-1"]),
        ("H2 —", "H3 —", "Structural Observability may be formulated as reconstructability over an observer-conditioned code space.", ["REC-1", "FRM-3", "PROPOSED-HOLOBRIDGE-1"]),
        ("H3 —", "H4 —", "Perceptual shadows may have computational and dynamical as well as epistemic structure.", ["PS-1", "PROPOSED-COMPOBS-1", "PROPOSED-DYNBLIND-1"]),
        ("H4 —", "H5 —", "Structural similitude may identify reducibility pockets within computationally irreducible systems.", ["ABS-1", "SIM-1", "PROPOSED-COMPOBS-1"]),
        ("H5 —", "H6 —", "Observer-frame closure may be measured through projection-evolution commutation error.", ["FRM-3", "PROPOSED-OCLOSURE-1"]),
        ("H6 —", "H7 —", "Information geometry may unify observer, reconstruction, and computational distances.", ["MOF-1", "GEO-1", "PROPOSED-COMPOBS-1"]),
        ("H7 —", None, "Persistent objects may be modeled as equivalence classes over transformation histories.", ["FND-1", "TRN-1", "INF-4"]),
    ]
    for start, end, summary, nodes in hypothesis_specs:
        add(summary, "RESEARCH_HYPOTHESIS", "USER_AUTHORED_HYPOTHESIS", "S17", "range", start, nodes, end)

    add("Place rewrite graphs, holographic codes, entanglement-wedge reconstruction, and Structural Observability into parallel notation.", "METHOD_PROPOSAL", "USER_AUTHORED_RESEARCH_PROGRAM", "S18", "range", "18.1 Put four frameworks", ["FND-1", "TRN-1", "REC-1", "PROPOSED-HOLOBRIDGE-1", "PROPOSED-REWRITE-1"], "18.2 Build")
    add("Test commuting diagrams and retain noncommuting residuals as measurements.", "METHOD_PROPOSAL", "USER_AUTHORED_RESEARCH_PROGRAM", "S18", "range", "18.2 Build the commuting-diagram tests", ["TRN-1", "FRM-3", "CAL-2", "PROPOSED-OCLOSURE-1"], "18.3 Define")
    add("Define computational observability relative to observer, target, state, and computational budget.", "FORMAL_DEFINITION", "USER_AUTHORED_DEFINITION_CANDIDATE", "S18", "range", "18.3 Define computational observability", ["REC-1", "PROPOSED-COMPOBS-1"], "18.4 Define")
    add("Define dynamic distinction latency as the first future step at which presently equivalent states separate for a frame.", "FORMAL_DEFINITION", "USER_AUTHORED_DEFINITION_CANDIDATE", "S18", "range", "18.4 Define dynamic distinguishability", ["PS-1", "PROPOSED-DYNBLIND-1"], "18.5 Connect")
    add("Intervention sufficiency may require less information than full-state reconstruction.", "INTERVENTION_HYPOTHESIS", "USER_AUTHORED_HYPOTHESIS", "S18", "range", "18.5 Connect to intervention", ["REC-1", "ABS-1"], None)
    add("Treat observability as the geometry of recoverable distinctions under bounded computation rather than telemetry accumulation.", "WORKING_DEFINITION", "USER_AUTHORED_DEFINITION_CANDIDATE", "S19", "range", "This treats observability as:", ["PS-1", "FRM-3", "PROPOSED-COMPOBS-1"], None)
    add("A structural reduction is valid for an invariant family when it preserves those invariants.", "FORMAL_DEFINITION", "USER_AUTHORED_DEFINITION_CANDIDATE", "S20", "range", "A reduction is valid for invariant family", ["ABS-1", "SIM-1"], "A reduction is predictively")
    add("A structural reduction is predictively valid for a task when reduced and full evolutions agree within bounded error on that task.", "FORMAL_DEFINITION", "USER_AUTHORED_DEFINITION_CANDIDATE", "S20", "range", "A reduction is predictively valid", ["ABS-1", "SIM-1"], "This separates")
    add("The Epistemic Array should detect invariant or covariant structure across heterogeneous observer surfaces rather than require literal representational agreement.", "ARCHITECTURE_PROPOSAL", "USER_AUTHORED_RESEARCH_PROGRAM", "S21", "range", "The Epistemic Array can be viewed", ["ARR-1", "MOF-1", "INF-4"], None)

    boundary_specs = [
        ("1. AdS/CFT does not establish", "AdS/CFT does not establish that the observed cosmological universe is a literal two-dimensional projection.", ["SIM-4", "PROPOSED-HOLOBRIDGE-1"]),
        ("2. Wolfram-style rewriting is not", "Wolfram-style rewriting is not an established microscopic mechanism of holographic quantum gravity.", ["SIM-4", "PROPOSED-REWRITE-1", "PROPOSED-HOLOBRIDGE-1"]),
        ("3. The proposed self-rewriting", "The self-rewriting holographic boundary is a synthesis and research hypothesis.", ["SIM-4", "PROPOSED-REWRITE-1"]),
        ("4. The Hermetic and Enoch", "Hermetic and Enoch traditions are historical-textual data, not evidence of ancient quantum-gravity knowledge.", ["SIM-4", "PROPOSED-TXTHIST-1"]),
        ("5. Structural analogy is not", "Structural analogy is not mechanism identity.", ["SIM-4"]),
        ("6. The goal is to test", "Testing recurring abstract operators must not erase domain-specific meaning.", ["SIM-4"]),
    ]
    for anchor, summary, nodes in boundary_specs:
        add(summary, "EPISTEMIC_BOUNDARY", "USER_AUTHORED_BOUNDARY", "S22", "line", anchor, nodes)

    add("Working thesis: reality may be modeled as invariant structure under computationally evolving, observer-conditioned representation, as a testable research program rather than an established theory of fundamental physics.", "WORKING_THESIS", "USER_AUTHORED_SYNTHESIS_PENDING_APPRAISAL", "S24", "range", "The strongest concise formulation", ["TRN-1", "FND-1", "ABS-1", "PS-1", "FRM-3", "REC-1", "PROPOSED-REWRITE-1", "PROPOSED-OCLOSURE-1"], None)

    return claims


def build_claims(section_map: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for index, definition in enumerate(claim_definitions(), start=1):
        section = section_map[definition["section_key"]]
        mode = definition["excerpt_mode"]
        if mode == "paragraph":
            excerpt, line_start, line_end = paragraph_excerpt(section, definition["start_anchor"])
        elif mode == "range":
            excerpt, line_start, line_end = range_excerpt(
                section,
                definition["start_anchor"],
                definition.get("end_anchor"),
            )
        elif mode == "line":
            excerpt, line_start, line_end = line_excerpt(section, definition["start_anchor"])
        else:
            raise RuntimeError(f"unknown excerpt mode: {mode}")
        claim_id = f"CLM-{SOURCE_ID}-{index:05d}"
        rows.append(
            {
                "claim_id": claim_id,
                "source_id": SOURCE_ID,
                "passage_id": section["passage_id"],
                "section_key": definition["section_key"],
                "claim_summary": definition["claim_summary"],
                "claim_type": definition["claim_type"],
                "epistemic_role": definition["epistemic_role"],
                "source_excerpt": excerpt,
                "source_excerpt_sha256": sha256_bytes(excerpt.encode("utf-8")),
                "source_line_start": line_start,
                "source_line_end": line_end,
                "candidate_node_ids": definition["candidate_node_ids"],
                "adjudication_status": "CANDIDATE_NOT_ADJUDICATED",
                "support_status": "NOT_APPRAISED",
                "warrant_status": "NO_WARRANT",
                "score_effect": "NONE",
            }
        )
    return rows


def bibliography_records(claims: list[dict[str, Any]], section_map: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    by_summary = {row["claim_summary"]: row["claim_id"] for row in claims}

    def cid(prefix: str) -> str:
        matches = [claim_id for summary, claim_id in by_summary.items() if summary.startswith(prefix)]
        if len(matches) != 1:
            raise RuntimeError(f"claim prefix {prefix!r} found {len(matches)}")
        return matches[0]

    entries = [
        {
            "source_anchor": "* Jacob D. Bekenstein, “Black Holes and Entropy,” Physical Review D 7 (1973).",
            "canonical_citation": "Jacob D. Bekenstein. “Black Holes and Entropy.” Physical Review D 7, no. 8 (1973): 2333–2346.",
            "authors": ["Jacob D. Bekenstein"], "title": "Black Holes and Entropy", "year": 1973,
            "venue": "Physical Review D", "volume": "7", "issue": "8", "pages": "2333-2346",
            "doi": "10.1103/PhysRevD.7.2333", "primary_url": "https://journals.aps.org/prd/abstract/10.1103/PhysRevD.7.2333",
            "verification_authority": "American Physical Society article record", "related_claim_ids": [cid("The proposed physics lineage")],
        },
        {
            "source_anchor": "* Gerard ’t Hooft, “Dimensional Reduction in Quantum Gravity,” arXiv:gr-qc/9310026 (1993).",
            "canonical_citation": "Gerard ’t Hooft. “Dimensional Reduction in Quantum Gravity.” arXiv:gr-qc/9310026, 1993.",
            "authors": ["Gerard 't Hooft"], "title": "Dimensional Reduction in Quantum Gravity", "year": 1993,
            "arxiv": "gr-qc/9310026", "primary_url": "https://arxiv.org/abs/gr-qc/9310026",
            "verification_authority": "arXiv author-submitted record", "related_claim_ids": [cid("'t Hooft's 1993 work"), cid("'t Hooft's dimensional-reduction")],
        },
        {
            "source_anchor": "* Leonard Susskind, “The World as a Hologram,” Journal of Mathematical Physics 36 (1995).",
            "canonical_citation": "Leonard Susskind. “The World as a Hologram.” Journal of Mathematical Physics 36, no. 11 (1995): 6377–6396.",
            "authors": ["Leonard Susskind"], "title": "The World as a Hologram", "year": 1995,
            "venue": "Journal of Mathematical Physics", "volume": "36", "issue": "11", "pages": "6377-6396",
            "doi": "10.1063/1.531249", "arxiv": "hep-th/9409089", "primary_url": "https://arxiv.org/abs/hep-th/9409089",
            "verification_authority": "arXiv author-submitted record with journal reference and related DOI", "related_claim_ids": [cid("The proposed physics lineage")],
        },
        {
            "source_anchor": "* Juan M. Maldacena, “The Large N Limit of Superconformal Field Theories and Supergravity,” arXiv:hep-th/9711200 (1997); Advances in Theoretical and Mathematical Physics 2 (1998). (arXiv)",
            "canonical_citation": "Juan M. Maldacena. “The Large N Limit of Superconformal Field Theories and Supergravity.” Advances in Theoretical and Mathematical Physics 2, no. 2 (1998): 231–252.",
            "authors": ["Juan M. Maldacena"], "title": "The Large N Limit of Superconformal Field Theories and Supergravity", "year": 1998,
            "venue": "Advances in Theoretical and Mathematical Physics", "volume": "2", "issue": "2", "pages": "231-252",
            "doi": "10.4310/ATMP.1998.v2.n2.a1", "arxiv": "hep-th/9711200", "primary_url": "https://arxiv.org/abs/hep-th/9711200",
            "verification_authority": "arXiv author-submitted record; publication DOI separately resolved at identity level", "related_claim_ids": [cid("Maldacena's 1997")],
        },
        {
            "source_anchor": "* Shinsei Ryu and Tadashi Takayanagi, “Holographic Derivation of Entanglement Entropy from AdS/CFT,” arXiv:hep-th/0603001 (2006). (arXiv)",
            "canonical_citation": "Shinsei Ryu and Tadashi Takayanagi. “Holographic Derivation of Entanglement Entropy from AdS/CFT.” Physical Review Letters 96 (2006): 181602.",
            "authors": ["Shinsei Ryu", "Tadashi Takayanagi"], "title": "Holographic Derivation of Entanglement Entropy from AdS/CFT", "year": 2006,
            "venue": "Physical Review Letters", "volume": "96", "pages": "181602", "doi": "10.1103/PhysRevLett.96.181602",
            "arxiv": "hep-th/0603001", "primary_url": "https://arxiv.org/abs/hep-th/0603001",
            "verification_authority": "arXiv author-submitted record with journal reference and related DOI", "related_claim_ids": [cid("Ryu and Takayanagi")],
        },
        {
            "source_anchor": "* Brian Swingle, “Entanglement Renormalization and Holography,” arXiv:0905.1317 (2009). (arXiv)",
            "canonical_citation": "Brian Swingle. “Entanglement Renormalization and Holography.” Physical Review D 86 (2012): 065007.",
            "authors": ["Brian Swingle"], "title": "Entanglement Renormalization and Holography", "year": 2012,
            "venue": "Physical Review D", "volume": "86", "pages": "065007", "doi": "10.1103/PhysRevD.86.065007",
            "arxiv": "0905.1317", "primary_url": "https://arxiv.org/abs/0905.1317",
            "verification_authority": "arXiv author-submitted record with journal reference and related DOI", "related_claim_ids": [cid("Swingle organizes")],
        },
        {
            "source_anchor": "* Fernando Pastawski, Beni Yoshida, Daniel Harlow, and John Preskill, “Holographic Quantum Error-Correcting Codes: Toy Models for the Bulk/Boundary Correspondence,” JHEP 06 (2015) 149; arXiv:1503.06237. (John Preskill)",
            "canonical_citation": "Fernando Pastawski, Beni Yoshida, Daniel Harlow, and John Preskill. “Holographic Quantum Error-Correcting Codes: Toy Models for the Bulk/Boundary Correspondence.” Journal of High Energy Physics 2015, no. 6 (2015): 149.",
            "authors": ["Fernando Pastawski", "Beni Yoshida", "Daniel Harlow", "John Preskill"], "title": "Holographic Quantum Error-Correcting Codes: Toy Models for the Bulk/Boundary Correspondence", "year": 2015,
            "venue": "Journal of High Energy Physics", "volume": "2015", "issue": "6", "pages": "149", "doi": "10.1007/JHEP06(2015)149",
            "arxiv": "1503.06237", "primary_url": "https://arxiv.org/abs/1503.06237",
            "verification_authority": "arXiv author-submitted record with journal reference and related DOI", "related_claim_ids": [cid("Holographic quantum-error-correction"), cid("Pastawski and colleagues")],
        },
        {
            "source_anchor": "* Daniel L. Jafferis, Aitor Lewkowycz, Juan Maldacena, and S. Josephine Suh, “Relative Entropy Equals Bulk Relative Entropy,” arXiv:1512.06431.",
            "canonical_citation": "Daniel L. Jafferis, Aitor Lewkowycz, Juan Maldacena, and S. Josephine Suh. “Relative Entropy Equals Bulk Relative Entropy.” Journal of High Energy Physics 2016, no. 6 (2016): 004.",
            "authors": ["Daniel L. Jafferis", "Aitor Lewkowycz", "Juan Maldacena", "S. Josephine Suh"], "title": "Relative Entropy Equals Bulk Relative Entropy", "year": 2016,
            "venue": "Journal of High Energy Physics", "volume": "2016", "issue": "6", "pages": "004", "doi": "10.1007/JHEP06(2016)004",
            "arxiv": "1512.06431", "primary_url": "https://arxiv.org/abs/1512.06431",
            "verification_authority": "arXiv author-submitted record with related DOI", "related_claim_ids": [cid("JLMS connects")],
        },
        {
            "source_anchor": "* Xi Dong, Daniel Harlow, and Aron C. Wall, “Reconstruction of Bulk Operators within the Entanglement Wedge in Gauge-Gravity Duality,” arXiv:1601.05416 (2016). (arXiv)",
            "canonical_citation": "Xi Dong, Daniel Harlow, and Aron C. Wall. “Reconstruction of Bulk Operators within the Entanglement Wedge in Gauge-Gravity Duality.” Physical Review Letters 117 (2016): 021601.",
            "authors": ["Xi Dong", "Daniel Harlow", "Aron C. Wall"], "title": "Reconstruction of Bulk Operators within the Entanglement Wedge in Gauge-Gravity Duality", "year": 2016,
            "venue": "Physical Review Letters", "volume": "117", "pages": "021601", "doi": "10.1103/PhysRevLett.117.021601",
            "arxiv": "1601.05416", "primary_url": "https://arxiv.org/abs/1601.05416",
            "verification_authority": "arXiv author-submitted record with journal reference and related DOI", "related_claim_ids": [cid("Entanglement-wedge reconstruction"), cid("Dong, Harlow")],
        },
        {
            "source_anchor": "* Stephen Wolfram, A New Kind of Science (Wolfram Media, 2002). (Wolfram Library Archive)",
            "canonical_citation": "Stephen Wolfram. A New Kind of Science. Champaign, IL: Wolfram Media, 2002.",
            "authors": ["Stephen Wolfram"], "title": "A New Kind of Science", "year": 2002,
            "publisher": "Wolfram Media", "isbn": "1579550088", "primary_url": "https://www.wolfram.com/books/profile.cgi?id=4046",
            "verification_authority": "Wolfram official book record", "related_claim_ids": [cid("Wolfram's computational-irreducibility")],
        },
        {
            "source_anchor": "* Stephen Wolfram, subsequent work on computational irreducibility and computational equivalence. (Stephen Wolfram)",
            "canonical_citation": None, "authors": ["Stephen Wolfram"], "title": None, "year": None,
            "primary_url": None, "verification_authority": "No unique work specified in the note",
            "identity_status": "UNRESOLVED_BIBLIOGRAPHIC_PLACEHOLDER",
            "candidate_locators": [
                "https://www.wolframscience.com/nks/sect-12-6--computational-irreducibility--notes/",
                "https://writings.stephenwolfram.com/2023/02/computational-foundations-for-the-second-law-of-thermodynamics/",
            ],
            "related_claim_ids": [cid("Task-relevant invariants")],
        },
        {
            "source_anchor": "* Newton Project, catalogue entry ALCH00017: Isaac Newton, translation and transcription of the Tabula Smaragdina, Keynes MS 28. (Newton Project)",
            "canonical_citation": "Newton Project. “Translation and Transcription of the Tabula Smaragdina of ‘Hermes Trismegistus,’ with Notes (Early 1680s–1690s).” Catalogue entry ALCH00017, Keynes MS 28.",
            "authors": ["Isaac Newton"], "title": "Translation and transcription of the Tabula Smaragdina of 'Hermes Trismegistus', with notes", "year": None,
            "catalog_id": "ALCH00017", "manuscript": "Keynes MS 28", "primary_url": "https://newtonproject.ox.ac.uk/catalogue/record/ALCH00017",
            "verification_authority": "Newton Project official catalogue record", "related_claim_ids": [cid("Newton Project ALCH00017")],
        },
        {
            "source_anchor": "* Newton Project, catalogue entry ALCH00049: Tabula Smaragdina and Hieroglyphica Planetarum, Keynes MS 60. (Newton Project)",
            "canonical_citation": "Newton Project. “‘Tabula Smaragdina’ and ‘Hieroglyphica Planetarum.’” Catalogue entry ALCH00049, Keynes MS 60.",
            "authors": ["Isaac Newton"], "title": "'Tabula Smaragdina' and 'Hieroglyphica Planetarum'", "year": None,
            "catalog_id": "ALCH00049", "manuscript": "Keynes MS 60", "primary_url": "https://newtonproject.ox.ac.uk/catalogue/record/ALCH00049",
            "verification_authority": "Newton Project official catalogue record", "related_claim_ids": [cid("Newton Project ALCH00049")],
        },
        {
            "source_anchor": "* Kevin van Bladel, The Arabic Hermes: From Pagan Sage to Prophet of Science (Oxford University Press, 2009). (OUP Academic)",
            "canonical_citation": "Kevin van Bladel. The Arabic Hermes: From Pagan Sage to Prophet of Science. New York: Oxford University Press, 2009.",
            "authors": ["Kevin van Bladel"], "title": "The Arabic Hermes: From Pagan Sage to Prophet of Science", "year": 2009,
            "publisher": "Oxford University Press", "isbn": "9780195376135", "doi": "10.1093/acprof:oso/9780195376135.001.0001",
            "primary_url": "https://academic.oup.com/book/26886", "verification_authority": "Oxford University Press official book record", "related_claim_ids": [cid("Van Bladel's reception")],
        },
        {
            "source_anchor": "* E. J. Holmyard, early Arabic Emerald Tablet material published in Nature (1923).",
            "canonical_citation": "E. J. Holmyard. “The Emerald Table.” Nature 112 (1923): 525–526.",
            "authors": ["E. J. Holmyard"], "title": "The Emerald Table", "year": 1923,
            "venue": "Nature", "volume": "112", "pages": "525-526", "doi": "10.1038/112525a0",
            "primary_url": "https://www.nature.com/articles/112525a0", "verification_authority": "Nature official article record", "related_claim_ids": [cid("Keep Hermetic")],
        },
        {
            "source_anchor": "* Julius Ruska, Tabula Smaragdina: Ein Beitrag zur Geschichte der hermetischen Literatur (1926).",
            "canonical_citation": "Julius Ruska. Tabula Smaragdina: Ein Beitrag zur Geschichte der hermetischen Literatur. Heidelberg: Carl Winter, 1926.",
            "authors": ["Julius Ruska"], "title": "Tabula Smaragdina: Ein Beitrag zur Geschichte der hermetischen Literatur", "year": 1926,
            "publisher": "Carl Winter", "digital_edition_doi": "10.11588/diglit.51294", "primary_url": "https://digi.ub.uni-heidelberg.de/diglit/ruska1926",
            "verification_authority": "Heidelberg University Library digitized edition and catalogue record", "related_claim_ids": [cid("Keep Hermetic")],
        },
    ]

    section_lines = _section_lines(section_map["S23"])
    for index, entry in enumerate(entries, start=1):
        matches = [i for i, line in enumerate(section_lines) if line == entry["source_anchor"]]
        if len(matches) != 1:
            raise RuntimeError(f"bibliography source anchor found {len(matches)} times: {entry['source_anchor']}")
        unresolved = entry.get("identity_status") == "UNRESOLVED_BIBLIOGRAPHIC_PLACEHOLDER"
        entry.update(
            {
                "bibliography_id": f"BIB-{SOURCE_ID}-{index:03d}",
                "source_id": SOURCE_ID,
                "source_passage_id": section_map["S23"]["passage_id"],
                "source_line": int(section_map["S23"]["line_start"]) + matches[0],
                "identity_status": entry.get("identity_status", "VERIFIED_IDENTITY_AND_STABLE_LOCATOR"),
                "identity_verified": not unresolved,
                "stable_locator_verified": not unresolved,
                "verification_date": "2026-08-26",
                "full_text_appraisal_status": "NOT_APPRAISED",
                "claim_fit_status": "NOT_APPRAISED",
                "selection_status": "SOURCE_ANCHOR_NOT_SELECTED_AS_SUPPORT",
                "warrant_status": "NO_WARRANT",
                "score_effect": "NONE",
            }
        )
    return entries


def bibliography_bib() -> str:
    return r'''@article{bekenstein1973black,
  author = {Bekenstein, Jacob D.},
  title = {Black Holes and Entropy},
  journal = {Physical Review D},
  volume = {7},
  number = {8},
  pages = {2333--2346},
  year = {1973},
  doi = {10.1103/PhysRevD.7.2333}
}

@misc{thooft1993dimensional,
  author = {{'t Hooft}, Gerard},
  title = {Dimensional Reduction in Quantum Gravity},
  year = {1993},
  eprint = {gr-qc/9310026},
  archivePrefix = {arXiv},
  url = {https://arxiv.org/abs/gr-qc/9310026}
}

@article{susskind1995world,
  author = {Susskind, Leonard},
  title = {The World as a Hologram},
  journal = {Journal of Mathematical Physics},
  volume = {36},
  number = {11},
  pages = {6377--6396},
  year = {1995},
  doi = {10.1063/1.531249},
  eprint = {hep-th/9409089},
  archivePrefix = {arXiv}
}

@article{maldacena1998large,
  author = {Maldacena, Juan M.},
  title = {The Large N Limit of Superconformal Field Theories and Supergravity},
  journal = {Advances in Theoretical and Mathematical Physics},
  volume = {2},
  number = {2},
  pages = {231--252},
  year = {1998},
  doi = {10.4310/ATMP.1998.v2.n2.a1},
  eprint = {hep-th/9711200},
  archivePrefix = {arXiv}
}

@article{ryu2006holographic,
  author = {Ryu, Shinsei and Takayanagi, Tadashi},
  title = {Holographic Derivation of Entanglement Entropy from {AdS/CFT}},
  journal = {Physical Review Letters},
  volume = {96},
  pages = {181602},
  year = {2006},
  doi = {10.1103/PhysRevLett.96.181602},
  eprint = {hep-th/0603001},
  archivePrefix = {arXiv}
}

@article{swingle2012entanglement,
  author = {Swingle, Brian},
  title = {Entanglement Renormalization and Holography},
  journal = {Physical Review D},
  volume = {86},
  pages = {065007},
  year = {2012},
  doi = {10.1103/PhysRevD.86.065007},
  eprint = {0905.1317},
  archivePrefix = {arXiv}
}

@article{pastawski2015holographic,
  author = {Pastawski, Fernando and Yoshida, Beni and Harlow, Daniel and Preskill, John},
  title = {Holographic Quantum Error-Correcting Codes: Toy Models for the Bulk/Boundary Correspondence},
  journal = {Journal of High Energy Physics},
  volume = {2015},
  number = {6},
  pages = {149},
  year = {2015},
  doi = {10.1007/JHEP06(2015)149},
  eprint = {1503.06237},
  archivePrefix = {arXiv}
}

@article{jafferis2016relative,
  author = {Jafferis, Daniel L. and Lewkowycz, Aitor and Maldacena, Juan and Suh, S. Josephine},
  title = {Relative Entropy Equals Bulk Relative Entropy},
  journal = {Journal of High Energy Physics},
  volume = {2016},
  number = {6},
  pages = {004},
  year = {2016},
  doi = {10.1007/JHEP06(2016)004},
  eprint = {1512.06431},
  archivePrefix = {arXiv}
}

@article{dong2016reconstruction,
  author = {Dong, Xi and Harlow, Daniel and Wall, Aron C.},
  title = {Reconstruction of Bulk Operators within the Entanglement Wedge in Gauge-Gravity Duality},
  journal = {Physical Review Letters},
  volume = {117},
  pages = {021601},
  year = {2016},
  doi = {10.1103/PhysRevLett.117.021601},
  eprint = {1601.05416},
  archivePrefix = {arXiv}
}

@book{wolfram2002new,
  author = {Wolfram, Stephen},
  title = {A New Kind of Science},
  publisher = {Wolfram Media},
  address = {Champaign, IL},
  year = {2002},
  isbn = {1579550088}
}

@online{newtonprojectALCH00017,
  author = {{Newton Project}},
  title = {Translation and Transcription of the Tabula Smaragdina of 'Hermes Trismegistus', with Notes},
  note = {Catalogue entry ALCH00017; Keynes MS 28},
  url = {https://newtonproject.ox.ac.uk/catalogue/record/ALCH00017},
  urldate = {2026-08-26}
}

@online{newtonprojectALCH00049,
  author = {{Newton Project}},
  title = {'Tabula Smaragdina' and 'Hieroglyphica Planetarum'},
  note = {Catalogue entry ALCH00049; Keynes MS 60},
  url = {https://newtonproject.ox.ac.uk/catalogue/record/ALCH00049},
  urldate = {2026-08-26}
}

@book{vanbladel2009arabic,
  author = {van Bladel, Kevin},
  title = {The Arabic Hermes: From Pagan Sage to Prophet of Science},
  publisher = {Oxford University Press},
  address = {New York},
  year = {2009},
  isbn = {9780195376135},
  doi = {10.1093/acprof:oso/9780195376135.001.0001}
}

@article{holmyard1923emerald,
  author = {Holmyard, E. J.},
  title = {The Emerald Table},
  journal = {Nature},
  volume = {112},
  pages = {525--526},
  year = {1923},
  doi = {10.1038/112525a0}
}

@book{ruska1926tabula,
  author = {Ruska, Julius},
  title = {Tabula Smaragdina: Ein Beitrag zur Geschichte der hermetischen Literatur},
  publisher = {Carl Winter},
  address = {Heidelberg},
  year = {1926},
  url = {https://digi.ub.uni-heidelberg.de/diglit/ruska1926},
  note = {Digitized edition DOI: 10.11588/diglit.51294}
}
'''


def source_integrity_notes(note: str) -> list[dict[str, Any]]:
    lines = note.splitlines()
    specifications = [
        ("INTEGRITY-CHOR-001", "\\text{identity}", "exact", "Possible missing equality operator between identity and the following structural description."),
        ("INTEGRITY-CHOR-002", "\\mathcal O(F_i)", "exact", "Possible missing definition operator before the following reconstructible-set expression."),
        ("INTEGRITY-CHOR-003", "D_X(x,y)", "exact", "Possible missing equality or comparison operator before the observer-relative distinguishability expression."),
        ("INTEGRITY-CHOR-004", "d(F_i,F_j)", "exact", "Possible missing definition operator before the proposed observer-distance expression."),
        ("INTEGRITY-CHOR-005", "\\mathcal B_F^{\\mathrm{eff}}", "exact", "Possible missing definition operator before the union of blind-set classes."),
        ("INTEGRITY-CHOR-006", "d_{\\mathrm{eff}}", "exact", "Possible missing definition operator before the composite-geometry expression."),
        ("INTEGRITY-CHOR-007", "\\epsilon_i", "first_exact", "Possible missing definition operator before the closure-error divergence."),
        ("INTEGRITY-CHOR-008", "\\tau_F(G,G’)", "exact", "Possible missing definition operator before the minimum-latency expression."),
        ("INTEGRITY-CHOR-009", "I^*", "exact", "Possible missing equality or approximation operator before the intersection expression."),
        ("INTEGRITY-CHOR-010", "\\[4pt]", "all_contains", "The working-thesis aligned block contains literal bracket commands after line-continuation slashes and requires author review before typesetting."),
    ]
    rows = []
    for integrity_id, marker, mode, note_text in specifications:
        if mode in {"exact", "first_exact"}:
            matches = [index for index, line in enumerate(lines) if line == marker]
            if mode == "exact" and len(matches) != 1:
                raise RuntimeError(f"integrity marker {marker!r} found {len(matches)} exact times")
            if mode == "first_exact":
                if not matches:
                    raise RuntimeError(f"integrity marker {marker!r} not found exactly")
                matches = matches[:1]
        else:
            matches = [index for index, line in enumerate(lines) if marker in line]
            if not matches:
                raise RuntimeError(f"integrity marker {marker!r} not found")
        start = max(0, min(matches) - 1)
        end = min(len(lines), max(matches) + 4)
        rows.append(
            {
                "integrity_note_id": integrity_id,
                "source_id": SOURCE_ID,
                "line_start": start + 1,
                "line_end": end,
                "context": "\n".join(lines[start:end]),
                "observation": note_text,
                "status": "PRESERVED_UNCHANGED_REQUIRES_AUTHOR_REVIEW",
                "normalization_applied": False,
            }
        )
    return rows


def build() -> None:
    verify_parent_hashes()
    message, provenance = extract_source_message()
    note = message[len(SOURCE_PREAMBLE):]
    PACKAGE.mkdir(parents=True, exist_ok=True)
    (PACKAGE / "source-message.txt").write_bytes(message.encode("utf-8"))
    (PACKAGE / "source-note.md").write_bytes(note.encode("utf-8"))

    passages, section_map = parse_sections(note)
    claims = build_claims(section_map)
    bibliography = bibliography_records(claims, section_map)
    unresolved = [row for row in bibliography if not row["identity_verified"]]
    integrity = source_integrity_notes(note)

    spine = read_json(SEED / "claim-graph-spine-data.json")
    graph_nodes = {row["node_id"]: row for row in spine["nodes"]}
    proposal_map = {row["node_id"]: row for row in PROPOSED_NODES}
    all_mapped_ids = {node_id for claim in claims for node_id in claim["candidate_node_ids"]}
    unknown = all_mapped_ids - set(graph_nodes) - set(proposal_map)
    if unknown:
        raise RuntimeError(f"unknown mapped node ids: {sorted(unknown)}")

    mappings = []
    for claim in claims:
        for node_id in claim["candidate_node_ids"]:
            if node_id in ROUTED_NODE_IDS:
                mapping_class = "ROUTED_PROVISIONAL_EXISTING_NODE"
                node_title = graph_nodes[node_id]["title"]
            elif node_id.startswith("PROPOSED-"):
                mapping_class = "PROPOSED_NODE_NOT_IN_GRAPH"
                node_title = proposal_map[node_id]["title"]
            else:
                mapping_class = "SECONDARY_CANDIDATE_EXISTING_NODE"
                node_title = graph_nodes[node_id]["title"]
            mappings.append(
                {
                    "mapping_id": f"MAP-{SOURCE_ID}-{len(mappings) + 1:05d}",
                    "source_id": SOURCE_ID,
                    "claim_id": claim["claim_id"],
                    "node_id": node_id,
                    "node_title": node_title,
                    "mapping_class": mapping_class,
                    "mapping_basis": "Semantic candidate mapping from the frozen user-authored note; exact claim fit remains unadjudicated.",
                    "adjudication_status": "PENDING_NOT_ADJUDICATED",
                    "warrant_status": "NO_WARRANT",
                    "score_effect": "NONE",
                }
            )

    source_record = {
        "source_id": SOURCE_ID,
        "title": "Computational Holography and Observer-Conditioned Reality",
        "subtitle": "A Structural Synthesis of Holographic Encoding, Computational Irreducibility, Rewrite Dynamics, and Invariant Observability",
        "author": "Zac Nickens",
        "source_type": "USER_AUTHORED_INTERNAL_RESEARCH_NOTE",
        "document_status_as_authored": "Internal research note / theory-development document",
        "document_date_as_authored": "2026-08-26",
        "frozen_at": "2026-08-26",
        "source_message_file": "source-message.txt",
        "source_note_file": "source-note.md",
        "source_message_sha256": SOURCE_MESSAGE_SHA256,
        "source_note_sha256": SOURCE_NOTE_SHA256,
        "source_message_characters": len(message),
        "source_note_characters": len(note),
        "source_note_lines": len(note.splitlines()),
        "source_provenance": provenance,
        "normalization_applied": False,
        "integrity_note_count": len(integrity),
        "epistemic_status": "INTERNAL_SOURCE_NOT_YET_ADJUDICATED",
        "warrant_status": "NO_WARRANT",
    }

    authority_boundary = {
        "exact_source_frozen": True,
        "passage_ids_assigned": True,
        "candidate_claim_ids_assigned": True,
        "candidate_node_mapping_executed": True,
        "bibliographic_identity_locator_verification_executed": True,
        "source_formatting_normalized": False,
        "internal_claim_adjudication_executed": False,
        "external_full_text_appraisal_executed": False,
        "typed_source_edge_created": False,
        "edge_warrant_granted": False,
        "claim_warrant_changed": False,
        "node_warrant_changed": False,
        "brittleness_recalculated": False,
        "v0_4_score_changed": False,
        "fault_closed": False,
        "monograph_text_changed": False,
        "action_authority_granted": False,
        "publication_authorized": False,
    }
    parent_bindings = [
        {"path": path, "sha256": digest}
        for path, digest in sorted(PARENT_HASHES.items())
    ]
    counts = {
        "internal_sources": 1,
        "frozen_passages": len(passages),
        "candidate_claims": len(claims),
        "candidate_node_mappings": len(mappings),
        "routed_existing_nodes": len(ROUTED_NODE_IDS),
        "proposed_nodes": len(PROPOSED_NODES),
        "bibliography_anchor_items": len(bibliography),
        "verified_identity_locator_items": sum(row["identity_verified"] for row in bibliography),
        "unresolved_bibliography_items": len(unresolved),
        "source_integrity_notes": len(integrity),
        "internal_claim_adjudications": 0,
        "external_full_text_appraisals": 0,
        "typed_source_edges": 0,
        "edge_warrants": 0,
        "claim_warrants": 0,
        "node_warrants": 0,
        "score_changes": 0,
        "fault_closures": 0,
    }

    contract = {
        "artifact": "computational-holography-observer-conditioned-reality-intake-contract-v0.1",
        "version": "v0.1",
        "created_at": "2026-08-26",
        "status": STATUS,
        "scope": "Freeze, passage-index, claim-extract, candidate-map, and bibliography-verify the supplied internal research note without appraising support or changing the Epistemic Array.",
        "source_id": SOURCE_ID,
        "routed_node_ids": list(ROUTED_NODE_IDS),
        "parent_bindings": parent_bindings,
        "rules": [
            "Preserve the exact user message and exact note body as separate hash-bound files.",
            "Do not silently repair equation or typesetting anomalies in the frozen source.",
            "Treat extracted claims and node links as candidates until internal adjudication.",
            "Verify bibliography only at identity and stable-locator level in this slice.",
            "Do not treat locator verification as source support, claim fit, or warrant.",
            "Do not modify v0.4 scores, warrants, fault state, monograph prose, or publication state.",
        ],
        "authority_boundary": authority_boundary,
        "next_gate": NEXT_GATE,
    }
    state = {
        "artifact": "computational-holography-observer-conditioned-reality-intake-state-v0.1",
        "status": STATUS,
        "source_id": SOURCE_ID,
        "routed_node_ids": list(ROUTED_NODE_IDS),
        "counts": counts,
        "unresolved_items": [row["bibliography_id"] for row in unresolved],
        "authority_boundary": authority_boundary,
        "next_gate": NEXT_GATE,
    }

    readme = f"""# Computational Holography and Observer-Conditioned Reality — Intake v0.1

This package freezes Zac Nickens's 26 August 2026 internal theory-development note as `{SOURCE_ID}` and completes the bounded intake requested by the v0.4 Epistemic Array routing record.

## Completed in this slice

- exact user message and exact note body frozen separately, with no normalization;
- {len(passages)} passage records covering front matter, abstract, and sections 1–24;
- {len(claims)} candidate claims with exact source excerpts and line locators;
- {len(mappings)} unadjudicated candidate mappings to existing or proposed nodes;
- {len(PROPOSED_NODES)} proposed node records, none added to the v0.4 graph;
- {len(bibliography)} bibliography source-anchor records: {sum(row['identity_verified'] for row in bibliography)} identity/locator verified and {len(unresolved)} unresolved; and
- {len(integrity)} source-integrity notes preserving likely equation/typesetting defects for author review.

## Authority boundary

Bibliographic verification establishes identity and a stable locator only. It does not establish that a source supports a claim. No internal claim has been adjudicated; no external full text has been appraised; no typed source edge or warrant has been created; no v0.4 score or brittleness value has changed; no fault is closed; and no monograph or publication state is changed.

The unresolved item is the note's phrase “Stephen Wolfram, subsequent work on computational irreducibility and computational equivalence.” Candidate official locators are recorded, but the placeholder must be replaced by one or more exact works before citation or appraisal.

The next gate is `{NEXT_GATE}`.
"""

    write_json(PACKAGE / "source-record.json", source_record)
    write_jsonl(PACKAGE / "passages.jsonl", passages)
    write_jsonl(PACKAGE / "claim-candidates.jsonl", claims)
    write_jsonl(PACKAGE / "node-mappings.jsonl", mappings)
    write_jsonl(PACKAGE / "proposed-nodes.jsonl", PROPOSED_NODES)
    write_jsonl(PACKAGE / "bibliography-verification.jsonl", bibliography)
    (PACKAGE / "bibliography.bib").write_text(bibliography_bib(), encoding="utf-8")
    write_jsonl(PACKAGE / "unresolved-source-items.jsonl", unresolved)
    write_jsonl(PACKAGE / "source-integrity-notes.jsonl", integrity)
    write_json(PACKAGE / "intake-contract.json", contract)
    write_json(PACKAGE / "intake-state.json", state)
    (PACKAGE / "README.md").write_text(readme, encoding="utf-8")

    artifact_names = sorted(
        path.name
        for path in PACKAGE.iterdir()
        if path.is_file() and path.name not in {"manifest.json", "intake.lock.json"}
    )
    manifest = {
        "artifact": "computational-holography-observer-conditioned-reality-intake-manifest-v0.1",
        "generated_at": "2026-08-26",
        "status": STATUS,
        "scope": contract["scope"],
        "source_id": SOURCE_ID,
        "routed_node_ids": list(ROUTED_NODE_IDS),
        "parent_bindings": parent_bindings,
        "files": [{"file": name, "sha256": sha256_file(PACKAGE / name)} for name in artifact_names],
        "counts": counts,
        "authority_boundary": authority_boundary,
        "next_gate": NEXT_GATE,
    }
    write_json(PACKAGE / "manifest.json", manifest)
    lock = {
        "artifact": "computational-holography-observer-conditioned-reality-intake-lock-v0.1",
        "locked_date": "2026-08-26",
        "status": STATUS,
        "source_id": SOURCE_ID,
        "source_message_sha256": SOURCE_MESSAGE_SHA256,
        "source_note_sha256": SOURCE_NOTE_SHA256,
        "manifest_sha256": sha256_file(PACKAGE / "manifest.json"),
        "parent_bindings": parent_bindings,
        "artifact_hashes": {name: sha256_file(PACKAGE / name) for name in artifact_names},
        "counts": counts,
        "routed_node_ids": list(ROUTED_NODE_IDS),
        "authority_boundary": authority_boundary,
        "next_gate": NEXT_GATE,
    }
    write_json(PACKAGE / "intake.lock.json", lock)

    print(json.dumps({
        "package": str(PACKAGE.relative_to(ROOT)),
        "source_id": SOURCE_ID,
        "source_message_sha256": SOURCE_MESSAGE_SHA256,
        "source_note_sha256": SOURCE_NOTE_SHA256,
        "manifest_sha256": sha256_file(PACKAGE / "manifest.json"),
        "lock_sha256": sha256_file(PACKAGE / "intake.lock.json"),
        "counts": counts,
        "next_gate": NEXT_GATE,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    build()

"""Validate the reviewed PS-3 natural-frame capture v0.2 specification."""

from __future__ import annotations

from datetime import datetime
import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

CONTRACT_VERSION = "v4.5.3-ps3-natural-frame-capture-provenance"
CONTRACT_STATUS = (
    "SPECIFICATION_REVISED_AFTER_HUMAN_REVIEW_NO_OUTREACH_NO_DATA_ACCESS"
)
EXPECTED_CONTRACT_SHA256 = (
    "ab182bb3b3228d2e6689d1eeb19044fcc4ac637c76486a571e5419d4f2bf24ee"
)
EXPECTED_SCHEMA_SHA256 = (
    "58c0156ca6d40ab68cbcba81e4fbe397202fcc06686aa1e80cfc9b47c23912c3"
)
EXPECTED_LOCK_SHA256 = "979560ab9e2cf50812de031993f88dd34ffe441533d8bd5ead7134b7985d8273"
PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "ps3-natural-frame-capture-provenance-spec-v0.2"
)
PARENT_BINDINGS = {
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-dataset-metadata-assessment-v0.1/candidate-assessment.json": (
        "c3e087c0dc19a17518b12ad8933bfa26a5c13d94c5575628eab6b456243987bb"
    ),
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-dataset-metadata-assessment-v0.1/assessment.lock.json": (
        "df54019f0fa7a7786d020e9aca514d69422ccf9d580e1230f94f5c8672022bd0"
    ),
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-dataset-metadata-assessment-v0.1/manifest.json": (
        "748b2f3fac695d3e945e57ae96dd7830a6f828e0102552724201b1e0ae59d177"
    ),
}
SUCCESSOR_BINDINGS = {
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-capture-provenance-spec-v0.1/capture-contract.json": (
        "f6249a8095ca20682875ca18993b0cd72b3cca819c16b2d5d09fa4c2a9e97901"
    ),
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-capture-provenance-spec-v0.1/case-packet.schema.json": (
        "f0b6851390726c55e14d491c929339505f60ed2067bf89a6c1c22ad288087700"
    ),
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-capture-provenance-spec-v0.1/manifest.json": (
        "228e20cec0b6ffafa80270bb496d1cb85cda65b8bacf186952350ab591b04c0d"
    ),
    "projects/structural-observability-theory/research-monograph/ps3-natural-frame-monograph-review-decision-v0.1/decision-record.json": (
        "e5a6cd579ab5f3d0ed9d4c0b44c34b690aa4b024b9f6fe3e3fd6b9b04cdde122"
    ),
}
REQUIRED_PACKET_SECTIONS = {
    "packet_identity",
    "authority",
    "case_boundary",
    "observer",
    "natural_frame",
    "reference_observation",
    "correspondence",
    "independent_outcome",
    "decision_record",
    "sham_prerequisites",
    "split_tokens",
    "chain_of_custody",
    "privacy",
    "capture_disposition",
}
RESOURCE_DIMENSIONS = {
    "channel_count",
    "sample_count",
    "time_aperture_seconds",
    "collection_latency_ms",
    "aggregation_level",
    "missingness_burden",
    "entity_resolution",
    "topology_resolution",
    "preprocessing_steps",
    "access_cost_class",
}
REQUIRED_PACKAGE_FILES = {
    "README.md",
    "access-state.json",
    "admission-checklist.md",
    "capture-contract.json",
    "capture.lock.json",
    "case-packet.schema.json",
    "fault-findings.jsonl",
    "manifest.json",
    "resolution-events.jsonl",
}
EXPECTED_MANIFEST_PATHS = {
    "experiments/scripts/validate_ps3_natural_frame_capture_provenance_v02.py",
    "experiments/src/ps_suite/ps3_natural_frame_capture_provenance_v02.py",
    "experiments/tests/test_ps3_natural_frame_capture_provenance_v02.py",
    f"{PACKAGE_RELATIVE}/README.md",
    f"{PACKAGE_RELATIVE}/access-state.json",
    f"{PACKAGE_RELATIVE}/admission-checklist.md",
    f"{PACKAGE_RELATIVE}/capture-contract.json",
    f"{PACKAGE_RELATIVE}/capture.lock.json",
    f"{PACKAGE_RELATIVE}/case-packet.schema.json",
    f"{PACKAGE_RELATIVE}/fault-findings.jsonl",
    f"{PACKAGE_RELATIVE}/resolution-events.jsonl",
}
PROHIBITED_PACKAGE_PATHS = {
    "case-packet.json",
    "real-case-packet.json",
    "data",
    "dataset",
    "intake",
    "outreach",
    "request-draft.md",
    "result-summary.json",
    "results.json",
    "execution-receipt.json",
}
PROHIBITED_IMPLEMENTATION_PATHS = {
    "experiments/scripts/run_ps3_natural_frame_once.py",
    "experiments/src/ps_suite/ps3_natural_frame_execution.py",
}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _load_object(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"expected JSON object: {path}")
    return value


def _jsonl_objects(path: Path) -> list[dict[str, Any]]:
    values: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        value = json.loads(line)
        if not isinstance(value, dict):
            raise ValueError(f"expected JSON object per line: {path}")
        values.append(value)
    return values


def _error(errors: list[str], condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def _mapping(value: Any) -> Mapping[str, Any]:
    return value if isinstance(value, Mapping) else {}


def _sequence(value: Any) -> list[Any]:
    return list(value) if isinstance(value, list) else []


def _timestamp(value: Any) -> datetime | None:
    if not isinstance(value, str):
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    return parsed if parsed.tzinfo is not None else None


def _ids(items: Any, key: str) -> set[str]:
    return {
        str(_mapping(item).get(key))
        for item in _sequence(items)
        if isinstance(_mapping(item).get(key), str)
    }


def _declared_parent_bindings(contract: Mapping[str, Any]) -> dict[str, str]:
    parent = _mapping(contract.get("parent_assessment_binding"))
    return {
        str(parent.get("assessment_path")): str(parent.get("assessment_sha256")),
        str(parent.get("lock_path")): str(parent.get("lock_sha256")),
        str(parent.get("manifest_path")): str(parent.get("manifest_sha256")),
    }


def _declared_successor_bindings(contract: Mapping[str, Any]) -> dict[str, str]:
    parent = _mapping(contract.get("parent_specification_binding"))
    review = _mapping(contract.get("accepted_review_binding"))
    return {
        str(parent.get("contract_path")): str(parent.get("contract_sha256")),
        str(parent.get("schema_path")): str(parent.get("schema_sha256")),
        str(parent.get("manifest_path")): str(parent.get("manifest_sha256")),
        str(review.get("decision_path")): str(review.get("decision_sha256")),
    }


def _manifest_path(
    relative_path: str,
    package_dir: Path,
    repo_root: Path,
) -> Path:
    path = Path(relative_path)
    try:
        package_child = path.relative_to(PACKAGE_RELATIVE)
    except ValueError:
        return repo_root / path
    return package_dir / package_child


def assess_case_packet(packet: Mapping[str, Any]) -> dict[str, Any]:
    """Assess one already-authorized packet without granting any authority.

    This function does not read files, select a dataset, or emit a scientific
    result. Structural JSON Schema validation must be performed separately.
    """

    errors: list[str] = []
    missing_sections = sorted(REQUIRED_PACKET_SECTIONS - set(packet))
    if missing_sections:
        return _packet_result(
            "INVALID_PACKET",
            [f"missing_section:{name}" for name in missing_sections],
        )

    identity = _mapping(packet.get("packet_identity"))
    authority = _mapping(packet.get("authority"))
    case = _mapping(packet.get("case_boundary"))
    observer = _mapping(packet.get("observer"))
    natural = _mapping(packet.get("natural_frame"))
    reference = _mapping(packet.get("reference_observation"))
    correspondence = _mapping(packet.get("correspondence"))
    outcome = _mapping(packet.get("independent_outcome"))
    decision = _mapping(packet.get("decision_record"))
    sham = _mapping(packet.get("sham_prerequisites"))
    split = _mapping(packet.get("split_tokens"))
    custody = _mapping(packet.get("chain_of_custody"))
    privacy = _mapping(packet.get("privacy"))
    disposition = _mapping(packet.get("capture_disposition"))

    if identity.get("packet_version") != "ps3-natural-frame-case-packet.v0.2":
        return _packet_result("INVALID_PACKET", ["packet_version_mismatch"])

    authority_ok = bool(
        authority.get("research_use_authorized") is True
        and authority.get("privacy_review_status") == "APPROVED"
        and authority.get("authority_record_id")
        and authority.get("authority_record_sha256")
        and authority.get("purpose_limitation")
        and authority.get("retention_policy_id")
    )
    if not authority_ok:
        return _packet_result(
            "REJECT_AUTHORITY_UNCLEAR",
            ["research_use_or_privacy_authority_not_approved"],
        )

    privacy_ok = bool(
        privacy.get("direct_identifiers_present") is False
        and privacy.get("secret_scan_passed") is True
        and privacy.get("redaction_review_status") == "APPROVED"
        and privacy.get("git_storage_permitted") is False
    )
    if not privacy_ok:
        return _packet_result(
            "REJECT_PRIVACY_OR_SECRET_RISK",
            ["privacy_secret_or_git_storage_gate_failed"],
        )

    incident_start = _timestamp(case.get("incident_started_at"))
    decision_at = _timestamp(case.get("decision_at"))
    incident_end = _timestamp(case.get("incident_ended_at"))
    window_start = _timestamp(case.get("observation_window_started_at"))
    window_end = _timestamp(case.get("observation_window_ended_at"))
    if (
        None in (incident_start, decision_at, incident_end, window_start, window_end)
        or not incident_start <= decision_at <= incident_end  # type: ignore[operator]
        or not window_start <= decision_at <= window_end  # type: ignore[operator]
    ):
        return _packet_result("INVALID_PACKET", ["case_time_order_invalid"])

    policy_effective = _timestamp(natural.get("policy_effective_at"))
    witnesses = _sequence(natural.get("boundary_provenance_witnesses"))
    natural_evidence = _sequence(natural.get("evidence_inventory"))
    natural_provenance_ok = bool(
        policy_effective is not None
        and policy_effective <= decision_at  # type: ignore[operator]
        and witnesses
        and all(
            _mapping(item).get("existed_at_or_before_decision") is True
            and _timestamp(_mapping(item).get("source_recorded_at")) is not None
            and _timestamp(_mapping(item).get("source_recorded_at")) <= decision_at
            and _timestamp(_mapping(item).get("effective_at")) is not None
            and _timestamp(_mapping(item).get("effective_at")) <= decision_at
            and _timestamp(_mapping(item).get("captured_for_research_at")) is not None
            and _timestamp(_mapping(item).get("captured_for_research_at"))
            >= _timestamp(_mapping(item).get("source_recorded_at"))
            for item in witnesses
        )
        and natural_evidence
        and all(
            _timestamp(_mapping(item).get("available_at")) is not None
            and _timestamp(_mapping(item).get("available_at")) <= decision_at
            and _mapping(item).get("was_available_to_observer") is True
            and _mapping(item).get("availability_state") == "AVAILABLE"
            for item in natural_evidence
        )
    )
    if not natural_provenance_ok:
        return _packet_result(
            "REJECT_NO_NATURAL_FRAME_PROVENANCE",
            ["natural_boundary_not_proven_pre_outcome"],
        )

    reference_evidence = _sequence(reference.get("evidence_inventory"))
    reference_time_ok = bool(
        reference.get("reference_class") == "DECISION_TIME_COMPARISON_NOT_ORACLE"
        and reference.get("decision_at") == case.get("decision_at")
        and reference.get("observation_window_started_at")
        == case.get("observation_window_started_at")
        and reference.get("observation_window_ended_at")
        == case.get("observation_window_ended_at")
        and reference.get("includes_post_outcome_evidence") is False
        and reference_evidence
        and all(
            _timestamp(_mapping(item).get("available_at")) is not None
            and _timestamp(_mapping(item).get("available_at")) <= decision_at
            for item in reference_evidence
        )
    )
    if not reference_time_ok:
        return _packet_result(
            "REJECT_REFERENCE_NOT_TIME_ALIGNED",
            ["reference_is_not_same_decision_time_aperture_or_pre_outcome"],
        )

    correspondence_ok = bool(
        correspondence.get("status") == "ADMISSIBLE"
        and correspondence.get("semantic_alignment_passed") is True
        and correspondence.get("temporal_alignment_passed") is True
        and correspondence.get("aperture_alignment_passed") is True
        and correspondence.get("uncertainty_record_id")
        and correspondence.get("uncertainty_record_sha256")
    )
    if not correspondence_ok:
        return _packet_result(
            "REJECT_INCOMPARABLE_FRAMES",
            ["correspondence_gate_failed"],
        )

    natural_ids = _ids(natural_evidence, "evidence_id")
    decision_input_ids = {
        str(value) for value in _sequence(decision.get("input_evidence_ids"))
    }
    if not decision_input_ids or not decision_input_ids.issubset(natural_ids):
        return _packet_result(
            "REJECT_LEAKAGE",
            ["decision_inputs_not_subset_of_natural_frame"],
        )
    selected_at = _timestamp(decision.get("selected_at"))
    if selected_at is None or selected_at != decision_at:
        return _packet_result(
            "INVALID_PACKET",
            ["decision_record_not_aligned_to_decision_time"],
        )
    selected_action = decision.get("selected_action")
    if (
        selected_action not in _sequence(decision.get("options_considered"))
        or selected_action not in _sequence(observer.get("action_space_at_decision"))
    ):
        return _packet_result(
            "INVALID_PACKET",
            ["selected_action_not_in_declared_action_space_and_options"],
        )
    automation_involvement = observer.get("automation_involvement")
    automation_actor_ids = _sequence(decision.get("automation_actor_ids"))
    automation_authority = decision.get("automation_authority_record_id")
    automation_ok = bool(
        (
            automation_involvement == "NONE"
            and not automation_actor_ids
            and automation_authority is None
            and decision.get("automation_recommendation") is None
        )
        or (
            automation_involvement
            in {"ADVISORY", "PARTIAL_AUTOMATION", "FULL_AUTOMATION"}
            and automation_actor_ids
            and automation_authority
        )
    )
    if not automation_ok:
        return _packet_result(
            "INVALID_PACKET",
            ["automation_actor_or_authority_inconsistent"],
        )

    outcome_evidence = _sequence(outcome.get("outcome_evidence_inventory"))
    outcome_ids = _ids(outcome_evidence, "evidence_id")
    blinded = outcome.get("adjudicator_blinded_to_tested_frame_and_recommendation")
    exposure = outcome.get("unavoidable_exposure_record")
    outcome_independent = bool(
        outcome.get("reference_class") == "R2_REALIZED_EMPIRICAL"
        and outcome.get("oracle_claim_permitted") is False
        and outcome.get("input_evidence_overlap") is False
        and outcome_evidence
        and outcome_ids.isdisjoint(decision_input_ids)
        and outcome.get("semantic_overlap_assessment_id")
        and outcome.get("semantic_overlap_assessment_sha256")
        and outcome.get("semantic_overlap_status") == "NO_MATERIAL_OVERLAP"
        and outcome.get("independence_receipt_id")
        and outcome.get("independence_receipt_sha256")
        and (blinded is True or (blinded is False and bool(exposure)))
    )
    if not outcome_independent:
        return _packet_result(
            "REJECT_OUTCOME_NOT_INDEPENDENT",
            ["r2_evidence_blinding_or_overlap_gate_failed"],
        )
    adjudicator_ids = _sequence(outcome.get("adjudicator_ids"))
    adjudicator_count = outcome.get("adjudicator_count")
    agreement_status = outcome.get("agreement_status")
    adjudication_complete = bool(
        isinstance(adjudicator_count, int)
        and adjudicator_count == len(adjudicator_ids)
        and adjudicator_count >= 1
        and outcome.get("adjudication_rule_id")
        and (
            (
                adjudicator_count == 1
                and agreement_status == "NOT_APPLICABLE_SINGLE_ADJUDICATOR"
                and outcome.get("agreement_assessment_id") is None
            )
            or (
                adjudicator_count > 1
                and agreement_status == "PASS"
                and outcome.get("agreement_assessment_id")
            )
        )
        and (
            not outcome.get("disagreement_record")
            or outcome.get("tie_break_rule_id")
        )
    )
    if not adjudication_complete or outcome.get("confidence_status") != "SUFFICIENT":
        return _packet_result(
            "ABSTAIN_AMBIGUOUS_R2",
            [
                "r2_adjudication_or_confidence_incomplete:"
                f"{outcome.get('confidence_status', 'MISSING')}"
            ],
        )

    sham_ok = bool(
        sham.get("outcome_blind_construction_possible") is True
        and sham.get("resource_parity_measurable") is True
        and sham.get("task_preservation_testable") is True
        and set(_sequence(sham.get("resource_budget_dimensions")))
        == RESOURCE_DIMENSIONS
        and isinstance(sham.get("domain_specific_resource_dimensions"), list)
        and _sequence(sham.get("parity_tolerance_variables_available"))
        and sham.get("pre_evaluation_tolerance_binding_required") is True
        and _sequence(sham.get("matching_variables_available"))
        and "outcome_label" in _sequence(sham.get("prohibited_matching_inputs"))
    )
    if not sham_ok:
        return _packet_result(
            "REJECT_SHAM_PARITY_UNTESTABLE",
            ["sham_outcome_blinding_or_resource_parity_gate_failed"],
        )

    split_ok = bool(
        split.get("split_assignment") == "UNASSIGNED_AT_CAPTURE"
        and split.get("incident_chain_id") == case.get("incident_chain_id")
        and split.get("operator_cluster_id") == case.get("operator_cluster_id")
        and split.get("site_cluster_id") == case.get("site_cluster_id")
        and set(_sequence(split.get("entity_cluster_ids")))
        == set(_sequence(case.get("entity_cluster_ids")))
    )
    custody_ok = bool(
        custody.get("source_bundle_locator")
        and custody.get("source_bundle_version")
        and custody.get("source_bundle_sha256")
        and custody.get("transformation_ledger_id")
        and custody.get("transformation_ledger_sha256")
        and custody.get("capture_tool_version")
        and custody.get("captured_by")
        and custody.get("captured_at")
    )
    if not split_ok or not custody_ok:
        return _packet_result(
            "INVALID_PACKET",
            [
                "split_cluster_mismatch" if not split_ok else "chain_of_custody_missing"
            ],
        )

    authority_leak = any(
        disposition.get(name) is not False
        for name in (
            "scientific_result_created",
            "dataset_selected",
            "data_access_authority_created",
            "execution_authority_created",
        )
    )
    if authority_leak:
        return _packet_result(
            "INVALID_PACKET",
            ["capture_disposition_exceeds_authority"],
        )

    return _packet_result("ELIGIBLE_FOR_PREREGISTRATION_BINDING", errors)


def _packet_result(status: str, errors: list[str]) -> dict[str, Any]:
    return {
        "status": status,
        "eligible_for_preregistration_binding": (
            status == "ELIGIBLE_FOR_PREREGISTRATION_BINDING"
        ),
        "errors": errors,
        "scientific_result_created": False,
        "dataset_selected": False,
        "data_access_authority_created": False,
        "execution_authority_created": False,
        "claim_boundary": (
            "Packet assessment is capture eligibility only, not a PS-3 result, "
            "dataset selection, data-access grant, or execution grant."
        ),
    }


def validate_specification(package_dir: Path, repo_root: Path) -> dict[str, Any]:
    """Validate the frozen result-free specification package."""

    package_dir = package_dir.resolve()
    repo_root = repo_root.resolve()
    errors: list[str] = []
    missing = sorted(
        name for name in REQUIRED_PACKAGE_FILES if not (package_dir / name).is_file()
    )
    if missing:
        return {
            "valid": False,
            "errors": [f"missing_package_file:{name}" for name in missing],
            "status": "INVALID_NO_OUTREACH_NO_DATA_ACCESS",
            "real_case_packet_count": 0,
            "outreach_authorized": False,
            "data_accessed": False,
            "results_exist": False,
            "fault_status": "OPEN_BLOCKING",
        }

    contract_path = package_dir / "capture-contract.json"
    schema_path = package_dir / "case-packet.schema.json"
    lock_path = package_dir / "capture.lock.json"
    access_path = package_dir / "access-state.json"
    manifest_path = package_dir / "manifest.json"
    contract = _load_object(contract_path)
    schema = _load_object(schema_path)
    lock = _load_object(lock_path)
    access = _load_object(access_path)
    manifest = _load_object(manifest_path)
    contract_sha256 = sha256_file(contract_path)
    schema_sha256 = sha256_file(schema_path)
    lock_sha256 = sha256_file(lock_path)

    _error(
        errors,
        contract.get("version") == CONTRACT_VERSION,
        "contract_version_mismatch",
    )
    _error(
        errors,
        contract.get("status") == CONTRACT_STATUS,
        "contract_status_mismatch",
    )
    _error(
        errors,
        contract_sha256 == EXPECTED_CONTRACT_SHA256,
        "unexpected_capture_contract_hash",
    )
    _error(
        errors,
        schema_sha256 == EXPECTED_SCHEMA_SHA256,
        "unexpected_case_packet_schema_hash",
    )
    _error(errors, lock_sha256 == EXPECTED_LOCK_SHA256, "unexpected_lock_hash")
    _error(
        errors,
        lock.get("capture_contract_sha256") == contract_sha256
        and lock.get("case_packet_schema_sha256") == schema_sha256,
        "capture_lock_mismatch",
    )

    declared_parents = _declared_parent_bindings(contract)
    _error(
        errors,
        declared_parents == PARENT_BINDINGS,
        "parent_binding_set_mismatch",
    )
    for relative_path, expected_sha256 in PARENT_BINDINGS.items():
        path = repo_root / relative_path
        _error(errors, path.is_file(), f"missing_parent_binding:{relative_path}")
        if path.is_file():
            _error(
                errors,
                sha256_file(path) == expected_sha256,
                f"parent_binding_hash_mismatch:{relative_path}",
            )
    declared_successors = _declared_successor_bindings(contract)
    _error(
        errors,
        declared_successors == SUCCESSOR_BINDINGS,
        "successor_binding_set_mismatch",
    )
    review_binding = _mapping(contract.get("accepted_review_binding"))
    _error(
        errors,
        review_binding.get("overall_disposition")
        == "REVISE_PROPOSED_MONOGRAPH_INTEGRATION"
        and review_binding.get("accepted_revision_count") == 5,
        "accepted_review_disposition_mismatch",
    )
    for relative_path, expected_sha256 in SUCCESSOR_BINDINGS.items():
        path = repo_root / relative_path
        _error(errors, path.is_file(), f"missing_successor_binding:{relative_path}")
        if path.is_file():
            _error(
                errors,
                sha256_file(path) == expected_sha256,
                f"successor_binding_hash_mismatch:{relative_path}",
            )

    _error(
        errors,
        schema.get("$id")
        == "https://invariantdynamics.io/schemas/research/ps3-natural-frame-case-packet.v0.2.schema.json"
        and set(schema.get("required", [])) == REQUIRED_PACKET_SECTIONS
        and set(_mapping(schema.get("properties"))) == REQUIRED_PACKET_SECTIONS
        and schema.get("additionalProperties") is False,
        "schema_root_contract_mismatch",
    )
    required_sections = _mapping(contract.get("required_sections"))
    _error(
        errors,
        set(required_sections) == REQUIRED_PACKET_SECTIONS,
        "contract_required_section_set_mismatch",
    )
    for section_name in REQUIRED_PACKET_SECTIONS:
        section = _mapping(required_sections.get(section_name))
        schema_section = _mapping(_mapping(schema.get("properties")).get(section_name))
        _error(
            errors,
            set(section.get("required_fields", []))
            .issubset(set(schema_section.get("required", []))),
            f"schema_missing_contract_fields:{section_name}",
        )

    natural_text = " ".join(
        str(value).lower()
        for value in _mapping(required_sections.get("natural_frame")).values()
    )
    outcome_text = " ".join(
        str(value).lower()
        for value in _mapping(required_sections.get("independent_outcome")).values()
    )
    for phrase in (
        "no outcome-aware feature deletion",
        "no synthetic mask",
        "no evidence first available after",
        "no silent imputation",
    ):
        _error(errors, phrase in natural_text, f"natural_frame_boundary_missing:{phrase}")
    _error(
        errors,
        "must not have been supplied to the tested policy" in outcome_text
        and "semantic-overlap assessment" in outcome_text
        and "numeric agreement thresholds belong to later preregistration"
        in outcome_text
        and "abstain_ambiguous_r2" in outcome_text,
        "r2_independence_or_uncertainty_boundary_missing",
    )
    resource_dimensions = set(
        _mapping(required_sections.get("sham_prerequisites")).get(
            "resource_dimensions", []
        )
    )
    _error(
        errors,
        resource_dimensions == RESOURCE_DIMENSIONS,
        "sham_resource_dimension_set_mismatch",
    )
    sham_text = " ".join(
        str(value).lower()
        for value in _mapping(required_sections.get("sham_prerequisites")).values()
    )
    _error(
        errors,
        "mandatory minima" in sham_text
        and "domain-specific additions" in sham_text
        and "tolerances must be preregistered before evaluation" in sham_text,
        "sham_extension_or_tolerance_boundary_missing",
    )

    lock_false_fields = (
        "external_outreach_authorized",
        "data_request_authorized",
        "candidate_selected",
        "partner_selected",
        "dataset_access_authorized",
        "development_partition_accessed",
        "evaluation_partition_accessed",
        "implementation_included",
        "execution_authorized",
        "results_exist",
    )
    _error(
        errors,
        lock.get("status") == CONTRACT_STATUS
        and lock.get("real_case_packet_count") == 0
        and all(lock.get(name) is False for name in lock_false_fields)
        and lock.get("fault_status") == "OPEN_BLOCKING"
        and lock.get("human_review_completed") is True
        and lock.get("accepted_revision_count") == 5
        and lock.get("next_gate") == "SEPARATE_SOURCE_MATCHING_DESIGN_REVIEW",
        "lock_access_or_gate_mismatch",
    )

    false_access_fields = (
        "external_outreach_authorized",
        "external_outreach_started",
        "data_request_authorized",
        "data_request_sent",
        "candidate_selected",
        "partner_selected",
        "dataset_access_authorized",
        "dataset_archive_opened",
        "sample_or_schema_payload_viewed",
        "real_case_packet_created",
        "development_partition_defined",
        "development_partition_accessed",
        "evaluation_partition_defined",
        "evaluation_partition_accessed",
        "implementation_included",
        "execution_authorized",
        "execution_started",
        "results_exist",
    )
    expected_access = {
        "status": CONTRACT_STATUS,
        "capture_contract_sha256": contract_sha256,
        "case_packet_schema_sha256": schema_sha256,
        "capture_lock_sha256": lock_sha256,
        "specification_created": True,
        "schema_created": True,
        "invented_in_memory_conformance_only": True,
        "human_review_completed": True,
        "accepted_revision_count": 5,
        "real_case_packet_count": 0,
        "raw_artifact_locator": "UNBOUND",
    }
    _error(
        errors,
        all(access.get(name) is False for name in false_access_fields)
        and all(access.get(name) == value for name, value in expected_access.items()),
        "access_state_mismatch",
    )
    contract_access = _mapping(contract.get("access_boundary"))
    _error(
        errors,
        all(contract_access.get(name) is False for name in contract_access),
        "contract_access_boundary_mismatch",
    )

    non_claims = " ".join(
        str(value).lower()
        for value in _mapping(contract.get("claim_boundary")).get("non_claims", [])
    )
    for phrase in (
        "qualifying archive or partner currently exists",
        "public candidate now passes",
        "no dataset selection, outreach, data request",
        "structural observability is superior",
        "intervention",
        "no scientific ps-3 result",
    ):
        _error(errors, phrase in non_claims, f"missing_claim_boundary:{phrase}")
    next_gate = _mapping(contract.get("next_gate"))
    _error(
        errors,
        next_gate.get("name") == "SEPARATE_SOURCE_MATCHING_DESIGN_REVIEW"
        and next_gate.get("authority_created") is False
        and "before any candidate matching, outreach, data request" in str(
            next_gate.get("requires", "")
        ).lower(),
        "next_gate_mismatch",
    )
    fault = _mapping(contract.get("fault_state"))
    _error(
        errors,
        str(fault.get("PS3-FINDING-NATURAL-FRAME-07", "")).startswith(
            "OPEN_BLOCKING"
        ),
        "natural_frame_fault_not_open",
    )
    findings = _jsonl_objects(package_dir / "fault-findings.jsonl")
    events = _jsonl_objects(package_dir / "resolution-events.jsonl")
    _error(
        errors,
        len(findings) == 1
        and findings[0].get("finding_id") == "PS3-FINDING-NATURAL-FRAME-07"
        and findings[0].get("status") == "OPEN_BLOCKING",
        "fault_ledger_mismatch",
    )
    _error(
        errors,
        len(events) == 1
        and events[0].get("finding_id") == "PS3-FINDING-NATURAL-FRAME-07"
        and events[0].get("new_status") == "OPEN_BLOCKING",
        "resolution_event_mismatch",
    )

    for name in PROHIBITED_PACKAGE_PATHS:
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")
    for relative_path in PROHIBITED_IMPLEMENTATION_PATHS:
        _error(
            errors,
            not (repo_root / relative_path).exists(),
            f"execution_implementation_present:{relative_path}",
        )

    manifest_files = {
        str(item.get("path")): str(item.get("sha256"))
        for item in manifest.get("files", [])
        if isinstance(item, Mapping)
    }
    _error(
        errors,
        manifest.get("artifact")
        == "ps3-natural-frame-capture-provenance-manifest-v0.2"
        and manifest.get("status") == CONTRACT_STATUS,
        "manifest_identity_mismatch",
    )
    _error(
        errors,
        set(manifest_files) == EXPECTED_MANIFEST_PATHS,
        "manifest_file_set_mismatch",
    )
    for relative_path, expected_sha256 in manifest_files.items():
        path = _manifest_path(relative_path, package_dir, repo_root)
        _error(errors, path.is_file(), f"missing_manifest_file:{relative_path}")
        if path.is_file():
            _error(
                errors,
                sha256_file(path) == expected_sha256,
                f"manifest_hash_mismatch:{relative_path}",
            )

    valid = not errors
    return {
        "valid": valid,
        "errors": sorted(set(errors)),
        "status": CONTRACT_STATUS if valid else "INVALID_NO_OUTREACH_NO_DATA_ACCESS",
        "capture_contract_sha256": contract_sha256,
        "case_packet_schema_sha256": schema_sha256,
        "capture_lock_sha256": lock_sha256,
        "real_case_packet_count": int(access.get("real_case_packet_count", 0)),
        "outreach_authorized": bool(
            access.get("external_outreach_authorized", False)
        ),
        "data_accessed": bool(
            access.get("dataset_archive_opened", False)
            or access.get("sample_or_schema_payload_viewed", False)
            or access.get("real_case_packet_created", False)
            or access.get("development_partition_accessed", False)
            or access.get("evaluation_partition_accessed", False)
        ),
        "results_exist": bool(access.get("results_exist", False)),
        "fault_status": "OPEN_BLOCKING",
        "next_gate": (
            "separate_source_matching_design_review"
            if valid
            else "repair_reviewed_capture_specification"
        ),
        "claim_boundary": (
            "The specification and conformance logic create no source, dataset, "
            "data-access, scientific-result, operational, or execution authority."
        ),
    }

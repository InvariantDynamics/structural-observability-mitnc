from __future__ import annotations

import copy
import json
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

import pytest
from ps_suite.eca_reducibility_protocol import canonical_json_sha256
from ps_suite.neural_geometry_reducibility_preaccess_requirements_v0_1 import (
    REQUIREMENTS_CANONICAL_SHA256,
    SEMANTIC_ROSTER_CANONICAL_SHA256,
    build_semantic_roster,
    semantic_roster_summary,
    validate_preaccess_requirements_v0_1,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
PROTOCOL_ROOT = (
    REPO_ROOT
    / "projects/structural-observability-theory/computational-reducibility/protocols"
)
REQUIREMENTS_PATH = (
    PROTOCOL_ROOT / "neural-geometry-reducibility-preaccess-requirements.v0.1.json"
)
PARENT_PATH = (
    PROTOCOL_ROOT / "neural-geometry-reducibility-roster-support-conformance.v0.1.json"
)
BINDING_PATH = PROTOCOL_ROOT / "neural-geometry-reducibility-consumer-binding.v0.1.json"
BRIDGE_PATH = PROTOCOL_ROOT / "neural-geometry-reducibility-bridge.v0.1.json"


def _load(path: Path) -> dict[str, object]:
    payload = json.loads(path.read_text())
    assert isinstance(payload, dict)
    return payload


def _validate(requirements: dict[str, object]) -> dict[str, object]:
    return validate_preaccess_requirements_v0_1(
        requirements,
        _load(PARENT_PATH),
        _load(BINDING_PATH),
        _load(BRIDGE_PATH),
    )


def test_frozen_preaccess_requirements_validate() -> None:
    requirements = _load(REQUIREMENTS_PATH)

    validation = _validate(requirements)

    assert validation["valid"] is True
    assert validation["errors"] == []
    assert canonical_json_sha256(requirements) == REQUIREMENTS_CANONICAL_SHA256
    assert validation["semantic_roster_canonical_sha256"] == (
        SEMANTIC_ROSTER_CANONICAL_SHA256
    )
    assert validation["prompt_materialization_authorized"] is False
    assert validation["snapshot_byte_access_authorized"] is False
    assert validation["prior_prompt_inventory_access_authorized"] is False
    assert validation["attestations_bound"] is False


def test_semantic_roster_is_exact_balanced_and_payload_free() -> None:
    rows = build_semantic_roster()
    summary = semantic_roster_summary()

    assert len(rows) == 1600
    assert canonical_json_sha256(rows) == SEMANTIC_ROSTER_CANONICAL_SHA256
    assert summary["record_count"] == 1600
    assert summary["domain_counts"] == {
        "weekday_offset": 400,
        "month_offset": 400,
        "letter_offset": 400,
        "modular_integer": 400,
    }
    assert summary["prompt_text_present"] is False
    assert summary["token_ids_present"] is False
    assert all("prompt_text" not in row and "token_ids" not in row for row in rows)


def test_semantic_operations_are_valid_nonidentity_offsets() -> None:
    for row in build_semantic_roster():
        modulus = row["domain_modulus"]
        assert 0 <= row["source_ordinal"] < modulus
        assert 1 <= row["offset"] < modulus
        assert (
            row["answer_ordinal"] == (row["source_ordinal"] + row["offset"]) % modulus
        )
        assert row["answer_ordinal"] != row["source_ordinal"]


def test_surface_nonce_is_unique_and_hash_ranked() -> None:
    rows = build_semantic_roster()
    nonces = [row["surface_nonce_rank"] for row in rows]

    assert sorted(nonces) == list(range(1600))
    assert len(set(nonces)) == 1600


def test_semantic_ids_and_template_variants_are_bounded() -> None:
    rows = build_semantic_roster()

    assert rows[0]["semantic_record_id"] == "ngcr_v0_1_group_000_example_00"
    assert rows[-1]["semantic_record_id"] == "ngcr_v0_1_group_099_example_15"
    assert all(0 <= row["template_variant_index"] < 4 for row in rows)
    assert len({row["semantic_record_id"] for row in rows}) == 1600


def test_template_variants_are_exactly_balanced_within_every_group() -> None:
    variants: dict[str, Counter[int]] = defaultdict(Counter)
    for row in build_semantic_roster():
        variants[row["group_id"]][row["template_variant_index"]] += 1

    assert len(variants) == 100
    assert all(
        counts == Counter({0: 4, 1: 4, 2: 4, 3: 4}) for counts in variants.values()
    )


def test_role_hashes_are_separate_and_cover_all_records() -> None:
    summary = semantic_roster_summary()
    hashes = summary["role_canonical_sha256"]

    assert set(hashes) == {
        "METRIC_TRAINING",
        "CALIBRATION",
        "PRIMARY_EVALUATION",
        "REPLICATION",
    }
    assert len(set(hashes.values())) == 4
    assert all(len(value) == 64 for value in hashes.values())


@pytest.mark.parametrize(
    ("section", "field", "value", "expected_error"),
    [
        (
            "stage_scope",
            "prompt_materialization_authorized",
            True,
            "stage_scope",
        ),
        ("stage_scope", "snapshot_byte_access_authorized", True, "stage_scope"),
        (
            "stage_scope",
            "prior_prompt_inventory_access_authorized",
            True,
            "stage_scope",
        ),
        (
            "stage_scope",
            "model_weight_deserialization_authorized",
            True,
            "stage_scope",
        ),
        (
            "model_snapshot_attestation_requirements",
            "model_load_authorized",
            True,
            "snapshot_attestation",
        ),
        (
            "unresolved_dependencies",
            "scientific_claim_ready",
            True,
            "unresolved_dependencies",
        ),
    ],
)
def test_requirements_reject_access_or_claim_promotion(
    section: str,
    field: str,
    value: object,
    expected_error: str,
) -> None:
    requirements = copy.deepcopy(_load(REQUIREMENTS_PATH))
    requirements[section][field] = value  # type: ignore[index]

    validation = _validate(requirements)

    assert validation["valid"] is False
    assert any(expected_error in error for error in validation["errors"])
    assert validation["model_or_measurement_execution_authorized"] is False


def test_surface_materializer_cannot_consume_role_encoded_identifiers() -> None:
    requirements = _load(REQUIREMENTS_PATH)
    surface = requirements["surface_materialization_requirements"]

    assert surface["materializer_allowed_inputs"] == [
        "domain_family",
        "domain_modulus",
        "source_ordinal",
        "offset",
        "template_variant_index",
        "surface_nonce_rank",
    ]
    assert {
        "semantic_record_id",
        "group_id",
        "role",
        "training_subpartition",
        "template_id",
        "matched_condition_set_id",
    } <= set(surface["materializer_forbidden_inputs"])
    assert surface["template_id_is_lineage_only_not_surface_input"] is True


def test_requirements_reject_role_input_added_to_materializer() -> None:
    requirements = copy.deepcopy(_load(REQUIREMENTS_PATH))
    requirements["surface_materialization_requirements"][  # type: ignore[index]
        "materializer_allowed_inputs"
    ].append("role")

    validation = _validate(requirements)

    assert validation["valid"] is False
    assert (
        "surface_materialization_requirements_must_remain_unbound"
        in validation["errors"]
    )


@pytest.mark.parametrize(
    ("section", "field"),
    [
        ("surface_materialization_requirements", "template_catalog_canonical_sha256"),
        ("surface_materialization_requirements", "materializer_source_sha256"),
        ("surface_materialization_requirements", "attestation_canonical_sha256"),
        (
            "model_snapshot_attestation_requirements",
            "attestation_package_canonical_sha256",
        ),
        (
            "prior_role_disposition_requirements",
            "source_inventory_catalog_canonical_sha256",
        ),
        (
            "prior_role_disposition_requirements",
            "disposition_artifact_canonical_sha256",
        ),
    ],
)
def test_requirements_reject_fabricated_bound_digests(section: str, field: str) -> None:
    requirements = copy.deepcopy(_load(REQUIREMENTS_PATH))
    requirements[section][field] = "a" * 64  # type: ignore[index]

    validation = _validate(requirements)

    assert validation["valid"] is False


def test_prior_disposition_excludes_every_consumed_or_unknown_role() -> None:
    requirements = _load(REQUIREMENTS_PATH)
    prior = requirements["prior_role_disposition_requirements"]

    assert prior["prohibited_prior_roles"] == [
        "METRIC_TRAINING",
        "CALIBRATION",
        "PRIMARY_EVALUATION",
        "REPLICATION",
        "UNSCOPED_OR_UNKNOWN",
    ]
    assert prior["unknown_inventory_completeness_policy"] == "fail_closed"
    assert prior["self_attestation_sufficient"] is False
    assert prior["required_overlap_count"] == 0


def test_prior_disposition_rejects_self_attestation() -> None:
    requirements = copy.deepcopy(_load(REQUIREMENTS_PATH))
    requirements["prior_role_disposition_requirements"][  # type: ignore[index]
        "self_attestation_sufficient"
    ] = True

    validation = _validate(requirements)

    assert validation["valid"] is False
    assert (
        "prior_role_disposition_must_require_external_evidence" in validation["errors"]
    )


def test_snapshot_reference_is_pattern_only_and_byte_access_stays_false() -> None:
    requirements = _load(REQUIREMENTS_PATH)
    snapshot = requirements["model_snapshot_attestation_requirements"]

    assert snapshot["reference_implementation_role"] == (
        "byte_attestation_pattern_only_not_reusable_g4_evidence"
    )
    assert snapshot["exact_snapshot_file_roster"] is None
    assert snapshot["cached_snapshot_byte_reads_authorized"] is False
    assert snapshot["network_metadata_verification_authorized"] is False
    assert snapshot["model_load_authorized"] is False
    assert snapshot["weight_deserialization_authorized"] is False


def test_ordered_gate_policy_places_analysis_before_access() -> None:
    requirements = _load(REQUIREMENTS_PATH)
    gates = requirements["ordered_gate_policy"]["ordered_gates"]

    assert gates.index("freeze_precalibration_analysis_spec") < gates.index(
        "obtain_separate_snapshot_and_inventory_access_authorization"
    )
    assert gates.index("bind_and_validate_model_snapshot_attestation") < gates.index(
        "materialize_once_outside_git"
    )


def test_requirements_reject_gate_reordering() -> None:
    requirements = copy.deepcopy(_load(REQUIREMENTS_PATH))
    gates = requirements["ordered_gate_policy"]["ordered_gates"]  # type: ignore[index]
    gates[2], gates[3] = gates[3], gates[2]

    validation = _validate(requirements)

    assert validation["valid"] is False
    assert "ordered_gate_policy_must_be_exact" in validation["errors"]


def test_requirements_reject_prohibited_prompt_payload() -> None:
    requirements = copy.deepcopy(_load(REQUIREMENTS_PATH))
    requirements["prompt_text"] = "forbidden"

    validation = _validate(requirements)

    assert validation["valid"] is False
    assert (
        "requirements_contains_prohibited_payload_or_attestation_values"
        in validation["errors"]
    )


def test_invalid_parent_conformance_fails_closed() -> None:
    parent = copy.deepcopy(_load(PARENT_PATH))
    parent["scientific_claim_ready"] = True

    validation = validate_preaccess_requirements_v0_1(
        _load(REQUIREMENTS_PATH),
        parent,
        _load(BINDING_PATH),
        _load(BRIDGE_PATH),
    )

    assert validation["valid"] is False
    assert "parent_conformance_must_validate" in validation["errors"]


def test_cli_validates_without_payload_or_attestation_access() -> None:
    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "ps_suite.neural_geometry_reducibility_preaccess_requirements_v0_1",
            "--requirements",
            str(REQUIREMENTS_PATH),
            "--parent-conformance",
            str(PARENT_PATH),
            "--binding",
            str(BINDING_PATH),
            "--bridge",
            str(BRIDGE_PATH),
        ],
        cwd=REPO_ROOT,
        env={"PYTHONPATH": str(REPO_ROOT / "experiments/src")},
        check=False,
        capture_output=True,
        text=True,
    )

    assert completed.returncode == 0, completed.stderr
    output = json.loads(completed.stdout)
    assert output["valid"] is True
    assert output["prompt_materialization_authorized"] is False
    assert output["snapshot_byte_access_authorized"] is False
    assert output["prior_prompt_inventory_access_authorized"] is False
    assert output["attestations_bound"] is False

"""Fail-closed pre-access requirements for Neural Geometry reducibility v0.1."""

from __future__ import annotations

import argparse
import json
from collections.abc import Iterable, Mapping
from pathlib import Path
from typing import Any

from ps_suite.eca_reducibility_protocol import canonical_json_sha256, load_json_object
from ps_suite.neural_geometry_reducibility_consumer_binding_v0_1 import (
    build_metadata_roster,
)
from ps_suite.neural_geometry_reducibility_roster_support_conformance_v0_1 import (
    CONFORMANCE_CANONICAL_SHA256 as PARENT_CONFORMANCE_SHA256,
)
from ps_suite.neural_geometry_reducibility_roster_support_conformance_v0_1 import (
    CONFORMANCE_ID as PARENT_CONFORMANCE_ID,
)
from ps_suite.neural_geometry_reducibility_roster_support_conformance_v0_1 import (
    validate_roster_support_conformance_v0_1,
)

SCHEMA_VERSION = "so.neural_geometry_reducibility_preaccess_requirements.v0.1"
REQUIREMENTS_ID = "ngcr_pythia410m_preaccess_requirements_v0_1"
REQUIREMENTS_CANONICAL_SHA256 = (
    "12546cd1120fea0d9dc469f54b5a30115530c31c9872d3f76a1ce9fd5ccc4871"
)
PARENT_CONFORMANCE_COMMIT = "d8c23e5b697f6b455f39738c86d41d943517f74b"
NEURAL_GEOMETRY_COMMIT = "603b236552482479463f246892e0b538be06afd1"
MODEL_REVISION = "c4fc8d586d62df497f1f9b69d66d3ca419992d3e"
MODEL_REGISTRY_CANONICAL_SHA256 = (
    "d9bd80ebc2b38b23bdcab6f6e69eeb4b1f9b58a9ecfd7094b37729cb12d00595"
)
SEMANTIC_ROSTER_CANONICAL_SHA256 = (
    "dde7faa2451ee7a022d075f4676c5c0b3c49605d30f0507d25d5eaf31e7ee663"
)
DOMAIN_MODULI = {
    "weekday_offset": 7,
    "month_offset": 12,
    "letter_offset": 26,
    "modular_integer": 17,
}
EXPECTED_TOP_LEVEL_FIELDS = {
    "schema_version",
    "requirements_id",
    "requirements_status",
    "evidence_class",
    "claim_classification",
    "scientific_claim_ready",
    "parent_conformance_binding",
    "stage_scope",
    "producer_reference_binding",
    "semantic_generator_contract",
    "surface_materialization_requirements",
    "model_snapshot_attestation_requirements",
    "prior_role_disposition_requirements",
    "ordered_gate_policy",
    "unresolved_dependencies",
    "artifact_policy",
}


def _seeded_integer(namespace: str, seed: int, example_index: int) -> int:
    digest = canonical_json_sha256(
        {
            "namespace": namespace,
            "seed": seed,
            "example_index": example_index,
        }
    )
    return int(digest[:16], 16)


def build_semantic_roster() -> list[dict[str, Any]]:
    """Build semantic records without rendering text or invoking a tokenizer."""

    groups = build_metadata_roster()
    record_ids = [
        f"{group['group_id']}_example_{example_index:02d}"
        for group in groups
        for example_index in range(group["examples_per_group"])
    ]
    nonce_rank = {
        record_id: rank
        for rank, record_id in enumerate(
            sorted(
                record_ids,
                key=lambda value: canonical_json_sha256(
                    {
                        "namespace": "ngcr_v0_1_role_blind_surface_nonce",
                        "record_id": value,
                    }
                ),
            )
        )
    }
    rows: list[dict[str, Any]] = []
    for group in groups:
        domain = group["domain_family"]
        modulus = DOMAIN_MODULI[domain]
        for example_index in range(group["examples_per_group"]):
            record_id = f"{group['group_id']}_example_{example_index:02d}"
            source_ordinal = (
                _seeded_integer(
                    "ngcr_v0_1_semantic_source",
                    group["semantic_seed"],
                    example_index,
                )
                % modulus
            )
            offset = 1 + (
                _seeded_integer(
                    "ngcr_v0_1_semantic_offset",
                    group["semantic_seed"],
                    example_index,
                )
                % (modulus - 1)
            )
            rows.append(
                {
                    "semantic_record_id": record_id,
                    "group_id": group["group_id"],
                    "role": group["role"],
                    "training_subpartition": group["training_subpartition"],
                    "domain_family": domain,
                    "domain_modulus": modulus,
                    "source_ordinal": source_ordinal,
                    "offset": offset,
                    "answer_ordinal": (source_ordinal + offset) % modulus,
                    "template_id": group["template_id"],
                    "template_variant_index": (
                        example_index
                        + _seeded_integer(
                            "ngcr_v0_1_template_variant_rotation",
                            group["template_seed"],
                            0,
                        )
                    )
                    % 4,
                    "surface_nonce_rank": nonce_rank[record_id],
                    "matched_condition_set_id": group["matched_condition_set_id"],
                    "control_seed": group["control_seed"],
                    "example_index": example_index,
                }
            )
    return rows


def semantic_roster_summary() -> dict[str, Any]:
    rows = build_semantic_roster()
    roles = ("METRIC_TRAINING", "CALIBRATION", "PRIMARY_EVALUATION", "REPLICATION")
    return {
        "record_count": len(rows),
        "semantic_roster_canonical_sha256": canonical_json_sha256(rows),
        "role_canonical_sha256": {
            role: canonical_json_sha256([row for row in rows if row["role"] == role])
            for role in roles
        },
        "domain_counts": {
            domain: sum(row["domain_family"] == domain for row in rows)
            for domain in DOMAIN_MODULI
        },
        "surface_nonce_count": len({row["surface_nonce_rank"] for row in rows}),
        "prompt_text_present": False,
        "token_ids_present": False,
    }


def validate_preaccess_requirements_v0_1(
    requirements: Mapping[str, Any],
    parent_conformance: Mapping[str, Any],
    binding: Mapping[str, Any],
    bridge: Mapping[str, Any],
) -> dict[str, Any]:
    """Validate requirements while keeping all access and evidence unbound."""

    errors: list[str] = []
    parent_validation = validate_roster_support_conformance_v0_1(
        parent_conformance,
        binding,
        bridge,
    )
    if not parent_validation["valid"]:
        errors.append("parent_conformance_must_validate")
    try:
        _validate_structure(requirements, errors)
        summary = semantic_roster_summary()
        generator = requirements.get("semantic_generator_contract")
        if (
            not isinstance(generator, Mapping)
            or generator.get("semantic_roster_summary") != summary
            or summary["semantic_roster_canonical_sha256"]
            != SEMANTIC_ROSTER_CANONICAL_SHA256
        ):
            errors.append("semantic_roster_must_reconstruct_exactly")
    except (AttributeError, IndexError, KeyError, TypeError, ValueError):
        errors.append("requirements_structure_must_fail_closed")
        summary = {}
    _reject_payload_or_attestation_values(requirements, errors)
    actual_sha256 = canonical_json_sha256(requirements)
    if actual_sha256 != REQUIREMENTS_CANONICAL_SHA256:
        errors.append("requirements_canonical_sha256_mismatch")
    return {
        "schema_version": (
            "so.neural_geometry_reducibility_preaccess_requirements_validation.v0.1"
        ),
        "requirements_id": requirements.get("requirements_id"),
        "evidence_class": "PREACCESS_REQUIREMENTS_VALIDATION",
        "claim_classification": "requirements_validation_not_attestation_or_measurement",
        "valid": not errors,
        "errors": errors,
        "requirements_canonical_sha256": actual_sha256,
        "expected_requirements_canonical_sha256": REQUIREMENTS_CANONICAL_SHA256,
        "semantic_roster_canonical_sha256": summary.get(
            "semantic_roster_canonical_sha256"
        ),
        "prompt_materialization_authorized": False,
        "snapshot_byte_access_authorized": False,
        "prior_prompt_inventory_access_authorized": False,
        "model_or_measurement_execution_authorized": False,
        "attestations_bound": False,
        "scientific_claim_ready": False,
    }


def _validate_structure(requirements: Mapping[str, Any], errors: list[str]) -> None:
    if set(requirements) != EXPECTED_TOP_LEVEL_FIELDS:
        errors.append("requirements_top_level_fields_must_be_exact")
    if requirements.get("schema_version") != SCHEMA_VERSION:
        errors.append("invalid_schema_version")
    if requirements.get("requirements_id") != REQUIREMENTS_ID:
        errors.append("invalid_requirements_id")
    if (
        requirements.get("requirements_status")
        != "frozen_requirements_evidence_unbound"
    ):
        errors.append("requirements_status_must_keep_evidence_unbound")
    if requirements.get("evidence_class") != "PREACCESS_REQUIREMENTS_CONTRACT":
        errors.append("invalid_evidence_class")
    if (
        requirements.get("claim_classification")
        != "semantic_roster_and_attestation_requirements_not_prompt_snapshot_or_measurement_evidence"
        or requirements.get("scientific_claim_ready") is not False
    ):
        errors.append("claim_boundary_must_be_explicit")
    _validate_parent(requirements.get("parent_conformance_binding"), errors)
    _validate_stage(requirements.get("stage_scope"), errors)
    _validate_producer(requirements.get("producer_reference_binding"), errors)
    _validate_generator(requirements.get("semantic_generator_contract"), errors)
    _validate_surface(requirements.get("surface_materialization_requirements"), errors)
    _validate_snapshot(
        requirements.get("model_snapshot_attestation_requirements"), errors
    )
    _validate_prior_role(
        requirements.get("prior_role_disposition_requirements"), errors
    )
    _validate_gates(requirements.get("ordered_gate_policy"), errors)
    _validate_dependencies(requirements.get("unresolved_dependencies"), errors)
    _validate_artifacts(requirements.get("artifact_policy"), errors)


def _validate_parent(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, Mapping)
        or value.get("conformance_id") != PARENT_CONFORMANCE_ID
        or value.get("conformance_canonical_sha256") != PARENT_CONFORMANCE_SHA256
        or value.get("reviewed_conformance_commit") != PARENT_CONFORMANCE_COMMIT
    ):
        errors.append("parent_conformance_lineage_must_be_exact")


def _validate_stage(value: object, errors: list[str]) -> None:
    false_fields = (
        "prompt_materialization_authorized",
        "tokenizer_instantiation_authorized",
        "snapshot_byte_access_authorized",
        "network_metadata_verification_authorized",
        "prior_prompt_inventory_access_authorized",
        "model_load_authorized",
        "model_weight_deserialization_authorized",
        "activation_access_authorized",
        "shortcut_training_authorized",
        "calibration_access_authorized",
        "primary_evaluation_authorized",
        "replication_authorized",
        "atlas_admission_authorized",
    )
    if (
        not isinstance(value, Mapping)
        or value.get("slice_id")
        != "prompt_generator_snapshot_and_prior_role_attestation_requirements"
        or value.get("contract_only") is not True
        or value.get("semantic_roster_reconstruction_authorized") is not True
        or any(value.get(field) is not False for field in false_fields)
        or value.get("next_artifact") != "precalibration_analysis_spec"
    ):
        errors.append("stage_scope_must_remain_preaccess_only")


def _validate_producer(value: object, errors: list[str]) -> None:
    expected_paths = {
        "prompt_sets_source_path": "src/neural_geometry/prompt_sets.py",
        "prompt_behavior_source_path": "src/neural_geometry/prompt_set_behavior.py",
        "model_registry_source_path": "src/neural_geometry/model_registry.py",
        "snapshot_attestor_source_path": (
            "src/neural_geometry/system_resonance_model_snapshot_attestation.py"
        ),
        "lineage_disposition_source_path": (
            "src/neural_geometry/lineage_disposition.py"
        ),
    }
    expected_hashes = {
        "prompt_sets_source_sha256": (
            "afa9deb89c78290ca4a53d41a08a1dfd2c57922bc1909afed760c96b13c6d7d7"
        ),
        "prompt_behavior_source_sha256": (
            "e92db5f068e106725ef5262aee62bc036f426488c9bf71c0df53a2967aa97de9"
        ),
        "model_registry_source_sha256": (
            "9affcbd3558f3d6df3d38e9e90246f59da4de62775c3cff4ce8311c5ab4a6cb1"
        ),
        "snapshot_attestor_source_sha256": (
            "76b66ee09f29a841f81df6423aaea383ec67ddfd80ed842e9919caf7406d8fc2"
        ),
        "lineage_disposition_source_sha256": (
            "663e97ac292a0eaec37f7c8dafd817f9aef562d64e24108ed326994a46d246bd"
        ),
    }
    if (
        not isinstance(value, Mapping)
        or value.get("repository") != "InvariantDynamics/neural-geometry"
        or value.get("reviewed_commit") != NEURAL_GEOMETRY_COMMIT
        or value.get("model_registry_canonical_sha256")
        != MODEL_REGISTRY_CANONICAL_SHA256
        or any(value.get(key) != path for key, path in expected_paths.items())
        or any(value.get(key) != digest for key, digest in expected_hashes.items())
        or value.get("alignment_role")
        != "static_interface_patterns_only_no_runtime_dependency_or_evidence_reuse"
        or value.get("runtime_dependency_created") is not False
    ):
        errors.append("producer_reference_binding_must_be_exact_and_static")


def _validate_generator(value: object, errors: list[str]) -> None:
    expected_fields = (
        "semantic_record_id",
        "group_id",
        "role",
        "training_subpartition",
        "domain_family",
        "domain_modulus",
        "source_ordinal",
        "offset",
        "answer_ordinal",
        "template_id",
        "template_variant_index",
        "surface_nonce_rank",
        "matched_condition_set_id",
        "control_seed",
        "example_index",
    )
    summary = (
        value.get("semantic_roster_summary") if isinstance(value, Mapping) else None
    )
    if (
        not isinstance(value, Mapping)
        or value.get("generator_id") != "ngcr_semantic_roster_generator_v0_1"
        or value.get("input") != "validated_metadata_roster_only"
        or tuple(value.get("record_fields", ())) != expected_fields
        or value.get("domain_moduli") != DOMAIN_MODULI
        or value.get("source_rule")
        != "sha256_namespace_seed_example_mod_domain_modulus"
        or value.get("offset_rule")
        != "one_plus_sha256_namespace_seed_example_mod_modulus_minus_one"
        or value.get("answer_rule") != "source_plus_offset_mod_domain_modulus"
        or value.get("template_variant_rule")
        != "example_index_plus_sha256_template_seed_rotation_mod_4"
        or value.get("template_variant_balance")
        != "exactly_four_examples_per_variant_within_every_group"
        or value.get("surface_nonce_rule")
        != "zero_based_rank_of_sha256_record_id_over_full_roster"
        or value.get("role_or_subpartition_used_in_semantic_generation") is not False
        or value.get("answer_available_to_materializer_model_or_observer") is not False
        or value.get("prompt_text_generated") is not False
        or value.get("token_ids_generated") is not False
        or not isinstance(summary, Mapping)
        or summary.get("record_count") != 1600
        or summary.get("semantic_roster_canonical_sha256")
        != SEMANTIC_ROSTER_CANONICAL_SHA256
        or summary.get("domain_counts") != {domain: 400 for domain in DOMAIN_MODULI}
        or summary.get("surface_nonce_count") != 1600
        or summary.get("prompt_text_present") is not False
        or summary.get("token_ids_present") is not False
    ):
        errors.append("semantic_generator_must_be_exact_role_blind_and_payload_free")


def _validate_surface(value: object, errors: list[str]) -> None:
    required_fields = (
        "artifact_id",
        "parent_requirements_canonical_sha256",
        "semantic_roster_canonical_sha256",
        "template_catalog_canonical_sha256",
        "materializer_source_sha256",
        "ordered_prompt_digest_roster_sha256",
        "ordered_token_digest_roster_sha256",
        "role_prompt_digest_sha256",
        "role_token_digest_sha256",
        "cross_role_prompt_overlap_count",
        "cross_role_token_sequence_overlap_count",
        "semantic_roundtrip_failure_count",
        "role_template_style_balance_status",
        "maximum_token_length",
        "raw_payloads_in_git",
    )
    allowed_inputs = (
        "domain_family",
        "domain_modulus",
        "source_ordinal",
        "offset",
        "template_variant_index",
        "surface_nonce_rank",
    )
    forbidden_inputs = (
        "semantic_record_id",
        "group_id",
        "role",
        "training_subpartition",
        "answer_ordinal",
        "template_id",
        "matched_condition_set_id",
        "control_seed",
        "example_index",
    )
    if (
        not isinstance(value, Mapping)
        or value.get("template_catalog_id") != "ngcr_surface_template_catalog_v0_1"
        or value.get("template_catalog_canonical_sha256") is not None
        or value.get("materializer_id") != "ngcr_prompt_materializer_v0_1"
        or value.get("materializer_source_sha256") is not None
        or value.get("materialization_status") != "required_unbound_access_blocker"
        or tuple(value.get("materializer_allowed_inputs", ())) != allowed_inputs
        or tuple(value.get("materializer_forbidden_inputs", ())) != forbidden_inputs
        or value.get("template_id_is_lineage_only_not_surface_input") is not True
        or value.get("surface_uniqueness_requirement")
        != "zero_prompt_and_token_sequence_overlap_across_roles"
        or value.get("style_balance_requirement")
        != "same_grammar_and_lexical_feature_distribution_across_roles_within_domain"
        or value.get("tokenizer_id") != "EleutherAI/pythia-410m-deduped"
        or value.get("tokenizer_revision") != MODEL_REVISION
        or value.get("text_encoding") != "utf-8"
        or value.get("unicode_normalization") != "NFC"
        or value.get("line_ending") != "LF"
        or value.get("trailing_newline") != "forbidden"
        or value.get("whitespace_policy")
        != "exact_template_output_no_posthoc_normalization"
        or value.get("prompt_digest_rule") != "sha256_over_exact_normalized_utf8_bytes"
        or value.get("token_sequence_digest_rule")
        != "canonical_json_sha256_over_ordered_integer_array"
        or value.get("add_special_tokens") is not False
        or value.get("maximum_sequence_length") != 64
        or tuple(value.get("required_attestation_fields", ())) != required_fields
        or value.get("attestation_artifact_id") is not None
        or value.get("attestation_canonical_sha256") is not None
    ):
        errors.append("surface_materialization_requirements_must_remain_unbound")


def _validate_snapshot(value: object, errors: list[str]) -> None:
    required_checks = (
        "exact_model_identity_and_revision",
        "official_hub_exact_revision_verification",
        "exact_snapshot_file_roster",
        "complete_streaming_sha256_for_every_file",
        "cache_symlink_containment",
        "stable_file_identity_while_hashed",
        "lfs_content_address_match_when_applicable",
        "no_model_or_weight_deserialization",
        "no_tokenizer_instantiation_or_inference",
        "outside_git_atomic_complete_package",
        "independent_validation_replay",
    )
    if (
        not isinstance(value, Mapping)
        or value.get("attestation_id")
        != "pythia410m_snapshot_byte_attestation_for_ngcr_v0_1"
        or value.get("provider") != "huggingface_hub"
        or value.get("repo_id") != "EleutherAI/pythia-410m-deduped"
        or value.get("revision") != MODEL_REVISION
        or value.get("reference_implementation_role")
        != "byte_attestation_pattern_only_not_reusable_g4_evidence"
        or tuple(value.get("required_checks", ())) != required_checks
        or value.get("exact_snapshot_file_roster") is not None
        or value.get("attestation_package_canonical_sha256") is not None
        or value.get("status") != "required_unbound_explicit_authorization_blocker"
        or value.get("cached_snapshot_byte_reads_authorized") is not False
        or value.get("network_metadata_verification_authorized") is not False
        or value.get("model_load_authorized") is not False
        or value.get("weight_deserialization_authorized") is not False
        or value.get("tokenizer_instantiation_authorized") is not False
        or value.get("inference_authorized") is not False
    ):
        errors.append("snapshot_attestation_requirements_must_remain_unbound")


def _validate_prior_role(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, Mapping)
        or value.get("artifact_id") != "ngcr_v0_1_prior_consumed_role_disposition"
        or value.get("source_inventory_catalog_id") is not None
        or value.get("source_inventory_catalog_canonical_sha256") is not None
        or value.get("disposition_artifact_canonical_sha256") is not None
        or value.get("status") != "required_unbound_inventory_completeness_blocker"
        or value.get("reference_implementation_role")
        != "lineage_disposition_pattern_only_not_prompt_inventory_evidence"
        or value.get("self_attestation_sufficient") is not False
        or value.get("unknown_inventory_completeness_policy") != "fail_closed"
        or value.get("required_comparison_units")
        != ["utf8_prompt_sha256", "token_id_sequence_sha256"]
        or value.get("prohibited_prior_roles")
        != [
            "METRIC_TRAINING",
            "CALIBRATION",
            "PRIMARY_EVALUATION",
            "REPLICATION",
            "UNSCOPED_OR_UNKNOWN",
        ]
        or value.get("required_overlap_count") != 0
        or value.get("raw_prior_prompts_or_tokens_in_git") is not False
        or value.get("prior_prompt_inventory_access_authorized") is not False
        or value.get("scientific_claim_authorized") is not False
    ):
        errors.append("prior_role_disposition_must_require_external_evidence")


def _validate_gates(value: object, errors: list[str]) -> None:
    expected = (
        "validate_parent_conformance",
        "validate_preaccess_requirements",
        "freeze_precalibration_analysis_spec",
        "obtain_separate_snapshot_and_inventory_access_authorization",
        "bind_and_validate_model_snapshot_attestation",
        "bind_and_validate_prior_role_inventory_disposition",
        "bind_template_catalog_and_materializer_source",
        "materialize_once_outside_git",
        "bind_and_validate_prompt_materialization_attestation",
        "implement_and_hash_bind_consumer_model_runner",
    )
    if (
        not isinstance(value, Mapping)
        or tuple(value.get("ordered_gates", ())) != expected
        or value.get("skip_or_reorder") != "forbidden_new_successor_contract_required"
        or value.get("failed_gate_action") != "preserve_failure_and_stop"
        or value.get("current_last_satisfied_gate") != "validate_preaccess_requirements"
    ):
        errors.append("ordered_gate_policy_must_be_exact")


def _validate_dependencies(value: object, errors: list[str]) -> None:
    expected = (
        "precalibration_analysis_spec_absent",
        "template_catalog_unbound",
        "prompt_materializer_implementation_unbound",
        "prompt_materialization_attestation_unbound",
        "model_snapshot_byte_attestation_unbound",
        "prior_consumed_role_inventory_and_disposition_unbound",
        "actual_topology_attestation_unbound",
        "consumer_model_runner_implementation_unbound",
        "formal_v1_guidance_fields_unbound",
    )
    if (
        not isinstance(value, Mapping)
        or tuple(value.get("blockers", ())) != expected
        or value.get("all_require_hash_bound_successors") is not True
        or value.get("attestations_bound") is not False
        or value.get("model_or_measurement_execution_authorized") is not False
        or value.get("scientific_claim_ready") is not False
    ):
        errors.append("unresolved_dependencies_must_remain_explicit")


def _validate_artifacts(value: object, errors: list[str]) -> None:
    if (
        not isinstance(value, Mapping)
        or value.get("git_tracked_outputs")
        != "requirements_validator_tests_and_documentation_only"
        or value.get("generated_semantic_roster_written") is not False
        or value.get("prompt_or_token_payload_written") is not False
        or value.get("snapshot_or_prior_inventory_read") is not False
        or value.get("future_sensitive_artifact_destination")
        != "outside_git_absent_or_empty_directory"
        or value.get("runtime_dependency_on_neural_geometry") is not False
    ):
        errors.append("artifact_policy_must_remain_preaccess_only")


def _reject_payload_or_attestation_values(
    requirements: Mapping[str, Any], errors: list[str]
) -> None:
    prohibited = {
        "prompt_text",
        "prompt_texts",
        "token_ids",
        "activation_values",
        "hidden_states",
        "logits",
        "model_outputs",
        "snapshot_file_sha256",
        "snapshot_roster_sha256",
        "prior_prompt_digest",
        "prior_token_digest",
        "calibration_measurements",
        "primary_measurements",
        "replication_measurements",
    }
    if prohibited.intersection(
        name.lower() for name in _iter_field_names(requirements)
    ):
        errors.append("requirements_contains_prohibited_payload_or_attestation_values")


def _iter_field_names(value: object) -> Iterable[str]:
    if isinstance(value, Mapping):
        for key, nested in value.items():
            yield str(key)
            yield from _iter_field_names(nested)
    elif isinstance(value, list):
        for nested in value:
            yield from _iter_field_names(nested)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        description="Validate payload-free NG reducibility pre-access requirements.",
    )
    parser.add_argument("--requirements", type=Path, required=True)
    parser.add_argument("--parent-conformance", type=Path, required=True)
    parser.add_argument("--binding", type=Path, required=True)
    parser.add_argument("--bridge", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        requirements = load_json_object(args.requirements)
        parent = load_json_object(args.parent_conformance)
        binding = load_json_object(args.binding)
        bridge = load_json_object(args.bridge)
        validation = validate_preaccess_requirements_v0_1(
            requirements,
            parent,
            binding,
            bridge,
        )
    except (
        AttributeError,
        IndexError,
        KeyError,
        OSError,
        TypeError,
        ValueError,
        json.JSONDecodeError,
    ) as error:
        validation = {
            "schema_version": (
                "so.neural_geometry_reducibility_preaccess_requirements_validation.v0.1"
            ),
            "requirements_id": None,
            "evidence_class": "PREACCESS_REQUIREMENTS_VALIDATION",
            "claim_classification": (
                "requirements_validation_not_attestation_or_measurement"
            ),
            "valid": False,
            "errors": [f"load_or_validation_error:{error}"],
            "prompt_materialization_authorized": False,
            "snapshot_byte_access_authorized": False,
            "prior_prompt_inventory_access_authorized": False,
            "model_or_measurement_execution_authorized": False,
            "attestations_bound": False,
            "scientific_claim_ready": False,
        }
    print(json.dumps(validation, indent=2, sort_keys=True))
    if not validation["valid"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

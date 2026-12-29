"""Validate the accepted COMPOBS-1 v0.5 canonical integration overlay."""

from __future__ import annotations

from collections import Counter
import hashlib
import json
from pathlib import Path
from typing import Any, Mapping

from jsonschema import Draft202012Validator, FormatChecker

from ps_suite.computational_observability_canonical_graph_integration_review_decision import (
    validate_computational_observability_canonical_graph_integration_review_decision,
)


PACKAGE_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-canonical-graph-integration-v0.1"
)
DECISION_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-canonical-graph-integration-review-decision-v0.1"
)
REVIEW_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-canonical-graph-integration-review-v0.1"
)
ADJUDICATION_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-node-adjudication-v0.1"
)
RECOVERY_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-reducibility-equivalence-internal-source-recovery-v0.1"
)
APPRAISAL_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-external-appraisal-v0.1"
)
TYPED_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-integration-v0.1"
)
EDGE_WARRANT_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-typed-source-edge-warrant-integration-v0.1"
)
CLAIM_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "computational-observability-node-warrant-brittleness-integration-v0.1"
)
ARRAY_RELATIVE = Path(
    "projects/structural-observability-theory/research-monograph/"
    "epistemic-array-evidence-seed-v0.4/artifacts"
)
STATUS = "COMPOBS_1_V0_5_CANONICAL_INTEGRATION_OVERLAY_BUILT_SEED_NOT_REBUILT"
NEXT_GATE = "BUILD_EPISTEMIC_ARRAY_EVIDENCE_SEED_V0_5"
EXPECTED_MANIFEST_SHA256 = "0f8b9b40d813945adcb3b9764cd184a0f892a27f4dc170e239eba9d6839201ab"
EXPECTED_LOCK_SHA256 = "ee8e0eb5646628532ab5c798189a17363b6a755e1dde27b32b35475d6d0c10aa"
EXPECTED_PARENT_HASHES = {
    f"{DECISION_RELATIVE}/manifest.json": "2f5efbeacfe04eb5d561619fb9735dca5fc6f66a5f58ccbf1fb70368ee867862",
    f"{DECISION_RELATIVE}/decision.lock.json": "393f56c0e837c156d76d7a6c424ee63963eb0039c1b12608dc04311c1597ed09",
    f"{DECISION_RELATIVE}/decision-record.json": "bf4f10dd87cb516fd7dd38a7d59b21c1ec9d56f00e746e75502d1252a5eeceb3",
    f"{REVIEW_RELATIVE}/proposed-node.json": "db363f73f3d0aa8d3fa26056c367f2124f228aa5aa7e2be55e0c0e791e0cb635",
    f"{REVIEW_RELATIVE}/proposed-brittleness-baseline.json": "aa9f5c83c7ee9266dca9ca75a30fbba685ae85fdc6c58fa8eea1a898e044ad3d",
    f"{REVIEW_RELATIVE}/overlay-import-plan.json": "b5d64b18ccb1e147beb2cf756000cd96907eb91ad83c43f03d27c5b0d0eed07e",
    f"{REVIEW_RELATIVE}/boundary-preservation-readback.jsonl": "1a9474118177ed418270ed36abd48966417221dcb1f10525b5ebb437592ea2bd",
    f"{REVIEW_RELATIVE}/fault-routing-readback.json": "6b0653bb3352f2181b405b10d0728929c7e18314ed5e90dd3af2395de8189791",
    f"{ADJUDICATION_RELATIVE}/exact-anchor-selection.jsonl": "b53424018d8ed531e6e39b53eaacbdf8b7caee4d3cb22de000860a31dfaaa991",
    f"{RECOVERY_RELATIVE}/source-bindings.jsonl": "a72a99358c70a4b5f9c3b94d877771adb6f89759e50377dda6d80d49ecd103af",
    f"{APPRAISAL_RELATIVE}/source-registry.jsonl": "00fe5699139667b4371debe9d29d629561c16732bb02c5d8d6ed9fc48d54b5c2",
    f"{APPRAISAL_RELATIVE}/full-text-source-appraisals.jsonl": "874c936b524c25dbc58a53be366deced59150204975decdaf3f050bbb25beb40",
    f"{APPRAISAL_RELATIVE}/inherited-candidate-appraisals.jsonl": "0629ec55b5272c45c457b08d350ce05b0ce69a6cd21b79bc8d9ab38f8a2ab5d0",
    f"{APPRAISAL_RELATIVE}/role-coverage.jsonl": "e91d07972a48c53b1cc6f0ea716d5aa92f596faa19280a4190118be8bb6dce3b",
    f"{APPRAISAL_RELATIVE}/source-excerpts.jsonl": "2044b08619b0ceb58ad715750461c08a288422641933627f1c0bd43c053d24fb",
    f"{TYPED_RELATIVE}/typed-source-edges.jsonl": "ce08e3a564a3584c7db2c9fda07660b3a7ef40159418bd95efbbe027d2db62dc",
    f"{EDGE_WARRANT_RELATIVE}/edge-warrants.jsonl": "3c8ead9e2e6cf7ecc8e7f6f2c34075e372b372a846e8a7fac66f25918bcee114",
    f"{CLAIM_RELATIVE}/claim-warrant-status.jsonl": "8046045e8838cd381f37db21187be964b46e9c7c94bbe2dd4b476fdc7cf7e690",
    f"{CLAIM_RELATIVE}/node-warrant-status.jsonl": "5667dde8ecad883ae41874d4e98f5dca297c74937fe2db270cb31720e6b0d230",
    f"{ARRAY_RELATIVE}/manifest-v0.4.json": "90140549a475405d32d5e006792ddaf863c4fb44ef955a0e4fd0fedd28d5cf81",
    f"{ARRAY_RELATIVE}/seed.lock.json": "3dfb27987429dd18cb21dd4a409b12237145a095ce5a6a70ee253d1074023f5b",
    f"{ARRAY_RELATIVE}/claim-graph-spine-data.json": "db8e62055a0a7802c37b525be3bc82e97536789fa6b316c61fa9b631e4aa3479",
    f"{ARRAY_RELATIVE}/node-brittleness.jsonl": "3808cb358589588bf163c311ccebbeca8f6a47186b84a88174dd59495d4b33f1",
    f"{ARRAY_RELATIVE}/node-external-coverage.jsonl": "c3015ce7756fda2147bf19db90404d9d923d123c6f9eefe192a8e1f8d8e889a3",
    f"{ARRAY_RELATIVE}/epistemic-array-import-v0.4.jsonl": "7789796619283240947a3d1ce356b335c69784be870224d9b7e5a9036f9b7e87",
}
EXPECTED_CONTENT_HASHES = {
    "README.md": "aa6783c5d22bdb22d34e62a74418eab76bc5d1bafb91045eceb72af105f88f14",
    "integration-contract.json": "955b9c683fdb684d2bf919fb6c3851f95786e9522c17cf245f43261dd0bcce46",
    "canonical-node.json": "f75ed2a65f3bd72545bbb0e82323775faa897f77d42d6e0c6a154156d85d2291",
    "internal-source-bindings.jsonl": "71eab2a2f66da27fcf16ac2d30c716ace47a6109f59d80a8f08e335e5bc45cdc",
    "internal-decision-anchors.jsonl": "27d3479fb7ef9eb3024ed131f99fa7b3161acde26b60543918acb9a7583b3043",
    "external-source-registry.jsonl": "4cb128f4db6256310ccb060f16711f82bd24a17779e1258c91c1cd5aa5de3e49",
    "external-source-appraisals.jsonl": "2275a11c7bd75e42d92a67346dc246881dd793ac0c6270be4c14232e60417e71",
    "inherited-citation-provenance.jsonl": "2db044827d4c04c5d7338f67ceaa74b986eae1c6b63a10b125d0b49d7f501613",
    "appraisal-role-coverage.jsonl": "cc66af84f160d0bbcf2f64d8f63b95252adf47f257c8875f12fbb2a345842047",
    "source-excerpts.jsonl": "401ab329b0e25328b8d0ff4965afc09991abae2511e67e971faf5b0219d54f41",
    "typed-source-edges.jsonl": "4ae5e03d3b986cbd9fa64866ecf4e7edbae49db5fdd05e072269a4e967715aed",
    "edge-warrants.jsonl": "ebc4f49aaf817e2226b5ea400cb99fc82679c62d8e4dd33e425697542fa3b47d",
    "claim-warrant-status.jsonl": "d88acf50d5e915fb353fda5e5870f982977bf839ab45ae192cc9db507e0ccb9a",
    "node-warrant-status.jsonl": "8f41c703881872befa68f674a45e1babe15b797b7106020696eb8830837364c0",
    "node-brittleness-overlay.schema.json": "28f2302eabf41d30ba8b525c63a130d6de2b10c30eab84af1ec49a636765e933",
    "node-brittleness-overlay.jsonl": "69b3652da3c98a1936acd64c80e26a61ec073afa32eca0db6ab74ac89c1aa52e",
    "semantic-boundaries.jsonl": "4f870b66be5aaa58b95bd71e3195303845fb20f67f6b49870d98bbc57b2344db",
    "fault-routing-readback.json": "d0220e970d112499d289f47fa75822254725dda93b97e9904043066e28125654",
    "array-overlay-state.json": "266fa9cfd9674fbf685d26b3da76345a5a82b3ea8c0f941d0e7fa8c3296c4d9b",
    "epistemic-array-overlay-import-v0.5.jsonl": "f9c4a7d3ab0543bdb8b2c2315fc502fbfb0ebb0fd9161214d42890b883956798",
    "resolution-events.jsonl": "eb5a8c8b717d2ebfaa8c306496c69bf246d1be51cc25ddc64e5704087d47d22b",
}
EXPECTED_COUNTS = {
    "accepted_review_item_count": 8,
    "canonical_node_row_count": 1,
    "internal_source_binding_count": 8,
    "internal_decision_anchor_count": 16,
    "external_source_count": 25,
    "external_source_appraisal_count": 25,
    "inherited_citation_provenance_count": 20,
    "appraisal_role_count": 8,
    "source_excerpt_count": 15,
    "typed_edge_count": 13,
    "edge_warrant_count": 13,
    "positive_edge_warrant_count": 7,
    "non_positive_boundary_warrant_count": 6,
    "claim_warrant_status_count": 13,
    "bounded_claim_warrant_grant_count": 4,
    "claim_warrant_withholding_count": 9,
    "node_warrant_status_count": 1,
    "node_warrant_grant_count": 0,
    "initial_brittleness_baseline_count": 1,
    "semantic_boundary_count": 9,
    "fault_binding_count": 0,
    "base_v0_4_node_count": 174,
    "base_v0_4_edge_count": 496,
    "base_v0_4_mutation_count": 0,
    "claim_graph_mutation_count": 0,
    "score_change_count": 0,
    "fault_status_change_count": 0,
    "fault_closure_count": 0,
}
EXPECTED_AUTHORITY = {
    "human_review_completed_by_parent": True,
    "canonical_integration_overlay_built": True,
    "eligible_for_v0_5_seed_rebuild": True,
    "overlay_integration_executed": True,
    "canonical_node_row_materialized": True,
    "internal_lineage_imported": True,
    "external_appraisals_imported": True,
    "typed_edges_imported": True,
    "edge_warrants_imported": True,
    "claim_warrant_overlay_imported": True,
    "node_warrant_withheld": True,
    "initial_brittleness_baseline_materialized": True,
    "canonical_node_admitted_in_released_seed": False,
    "v0_5_seed_built": False,
    "node_warrant_changed": False,
    "score_changed": False,
    "claim_graph_modified": False,
    "base_v0_4_seed_modified": False,
    "fault_mapping_created": False,
    "fault_statuses_changed": False,
    "faults_closed": False,
    "monograph_edited": False,
    "scientific_result_created": False,
    "action_authority_granted": False,
    "publication_authorized": False,
    "commit_created": False,
    "pushed": False,
}
EXPECTED_IMPORT_COUNTS = Counter(
    {
        "combops_canonical_node": 1,
        "combops_internal_source": 8,
        "combops_internal_anchor": 16,
        "combops_external_source": 25,
        "combops_external_source_appraisal": 25,
        "combops_inherited_citation_provenance": 20,
        "combops_appraisal_role": 8,
        "combops_source_excerpt": 15,
        "combops_typed_external_edge": 13,
        "combops_external_edge_warrant": 13,
        "combops_claim_warrant_status": 13,
        "combops_node_warrant_status": 1,
        "combops_initial_brittleness_baseline": 1,
        "combops_semantic_boundary": 9,
        "protocol": 1,
    }
)
PROHIBITED_PATHS = {
    "claim-graph-spine-data.json",
    "node-brittleness.jsonl",
    "node-external-coverage.jsonl",
    "manifest-v0.5.json",
    "seed.lock.json",
    "epistemic-array-evidence-seed-v0.5.xlsx",
    "epistemic-array-evidence-seed-v0.5.zip",
    "fault-status-changes.jsonl",
    "fault-closures.jsonl",
    "monograph-patch.md",
    "publication-package.json",
    "commit-receipt.json",
    "push-receipt.json",
}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _object(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"expected object: {path}")
    return value


def _jsonl(path: Path) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            value = json.loads(line)
            if not isinstance(value, dict):
                raise ValueError(f"expected object line: {path}")
            rows.append(value)
    return rows


def _mapping(value: Any) -> Mapping[str, Any]:
    return value if isinstance(value, Mapping) else {}


def _error(errors: list[str], condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def validate_computational_observability_canonical_graph_integration(
    package_dir: Path,
    repo_root: Path,
) -> dict[str, Any]:
    """Validate the import-ready overlay and prove v0.4 and v0.5 remain untouched."""

    errors: list[str] = []
    required = set(EXPECTED_CONTENT_HASHES) | {"manifest.json", "integration.lock.json"}
    for name in sorted(required):
        _error(errors, (package_dir / name).is_file(), f"missing_file:{name}")
    if errors:
        return {"valid": False, "status": "INVALID_COMPOBS_1_CANONICAL_GRAPH_INTEGRATION", "errors": errors}

    parent = validate_computational_observability_canonical_graph_integration_review_decision(
        repo_root / DECISION_RELATIVE,
        repo_root,
    )
    _error(
        errors,
        parent.get("valid") is True
        and parent.get("accepted_item_count") == 8
        and parent.get("node_warrant_granted") is False
        and parent.get("canonical_node_admitted") is False,
        "parent_decision_invalid",
    )

    manifest = _object(package_dir / "manifest.json")
    lock = _object(package_dir / "integration.lock.json")
    contract = _object(package_dir / "integration-contract.json")
    state = _object(package_dir / "array-overlay-state.json")
    node = _object(package_dir / "canonical-node.json")
    schema = _object(package_dir / "node-brittleness-overlay.schema.json")
    internal_sources = _jsonl(package_dir / "internal-source-bindings.jsonl")
    anchors = _jsonl(package_dir / "internal-decision-anchors.jsonl")
    sources = _jsonl(package_dir / "external-source-registry.jsonl")
    appraisals = _jsonl(package_dir / "external-source-appraisals.jsonl")
    inherited = _jsonl(package_dir / "inherited-citation-provenance.jsonl")
    roles = _jsonl(package_dir / "appraisal-role-coverage.jsonl")
    excerpts = _jsonl(package_dir / "source-excerpts.jsonl")
    edges = _jsonl(package_dir / "typed-source-edges.jsonl")
    warrants = _jsonl(package_dir / "edge-warrants.jsonl")
    claims = _jsonl(package_dir / "claim-warrant-status.jsonl")
    node_statuses = _jsonl(package_dir / "node-warrant-status.jsonl")
    brittleness_rows = _jsonl(package_dir / "node-brittleness-overlay.jsonl")
    boundaries = _jsonl(package_dir / "semantic-boundaries.jsonl")
    fault = _object(package_dir / "fault-routing-readback.json")
    imports = _jsonl(package_dir / "epistemic-array-overlay-import-v0.5.jsonl")
    events = _jsonl(package_dir / "resolution-events.jsonl")

    _error(errors, sha256_file(package_dir / "manifest.json") == EXPECTED_MANIFEST_SHA256, "unexpected_manifest_hash")
    _error(errors, sha256_file(package_dir / "integration.lock.json") == EXPECTED_LOCK_SHA256, "unexpected_integration_lock_hash")
    for name, expected in EXPECTED_CONTENT_HASHES.items():
        _error(errors, sha256_file(package_dir / name) == expected, f"locked_integration_hash_mismatch:{name}")
    _error(errors, dict(_mapping(manifest.get("files"))) == EXPECTED_CONTENT_HASHES, "manifest_file_roster_mismatch")
    _error(errors, dict(_mapping(lock.get("integration_files_sha256"))) == EXPECTED_CONTENT_HASHES, "lock_file_roster_mismatch")
    _error(errors, lock.get("manifest_sha256") == EXPECTED_MANIFEST_SHA256, "lock_manifest_hash_mismatch")
    _error(errors, lock.get("locked") is True, "integration_not_locked")

    expected_manifest_counts = {**EXPECTED_COUNTS, "overlay_import_record_count": 169}
    for name, obj in (("manifest", manifest), ("lock", lock)):
        _error(errors, obj.get("status") == STATUS, f"status_mismatch:{name}")
        _error(errors, obj.get("next_gate") == NEXT_GATE, f"next_gate_mismatch:{name}")
        _error(errors, dict(_mapping(obj.get("counts"))) == expected_manifest_counts, f"counts_mismatch:{name}")
        _error(errors, dict(_mapping(obj.get("authority"))) == EXPECTED_AUTHORITY, f"authority_mismatch:{name}")
        _error(errors, dict(_mapping(obj.get("parent_hashes"))) == EXPECTED_PARENT_HASHES, f"parent_roster_mismatch:{name}")
    for name, obj in (("contract", contract), ("state", state)):
        _error(errors, obj.get("status") == STATUS, f"status_mismatch:{name}")
        _error(errors, obj.get("next_gate") == NEXT_GATE, f"next_gate_mismatch:{name}")
        _error(errors, dict(_mapping(obj.get("counts"))) == EXPECTED_COUNTS, f"counts_mismatch:{name}")
    _error(errors, dict(_mapping(contract.get("authority_boundary"))) == EXPECTED_AUTHORITY, "authority_mismatch:contract")
    _error(errors, dict(_mapping(state.get("authority"))) == EXPECTED_AUTHORITY, "authority_mismatch:state")
    _error(errors, dict(_mapping(contract.get("parent_hashes"))) == EXPECTED_PARENT_HASHES, "parent_roster_mismatch:contract")
    for relative, expected in EXPECTED_PARENT_HASHES.items():
        path = repo_root / relative
        _error(errors, path.is_file(), f"missing_parent:{relative}")
        if path.is_file():
            _error(errors, sha256_file(path) == expected, f"parent_hash_mismatch:{relative}")

    source_node = _object(repo_root / REVIEW_RELATIVE / "proposed-node.json")
    node_row = _mapping(node.get("node_row"))
    source_row = _mapping(source_node.get("canonical_node_row"))
    semantic_keys = set(source_row) - {"disposition", "review_status", "array_status"}
    _error(
        errors,
        node.get("source_node_id") == "PROPOSED-COMPOBS-1"
        and node.get("canonical_node_id") == node_row.get("node_id") == "COMPOBS-1"
        and all(node_row.get(key) == source_row.get(key) for key in semantic_keys)
        and node_row.get("priority_tier") == "T1 - kill-gate support"
        and node_row.get("review_stream") == "K1 - recoverability"
        and node.get("exact_claim") == source_node.get("exact_claim")
        and node.get("formal_signature") == source_node.get("formal_signature")
        and node.get("negative_rule") == source_node.get("negative_rule")
        and node.get("node_warrant_status") == "NO_NODE_WARRANT"
        and node.get("present_in_frozen_v0_4") is False
        and node.get("present_in_released_v0_5") is False
        and node.get("claim_graph_modified") is False,
        "canonical_node_boundary_mismatch",
    )

    anchor_ids = {str(row.get("anchor_id")) for row in anchors}
    anchor_source_ids = {str(row.get("source_id")) for row in anchors}
    _error(errors, len(anchors) == 16 and len(anchor_ids) == 16, "internal_anchor_roster_mismatch")
    _error(errors, len(internal_sources) == 8 and {str(row.get("source_id")) for row in internal_sources} == anchor_source_ids, "internal_source_roster_mismatch")
    _error(
        errors,
        all(
            row.get("node_id") == "COMPOBS-1"
            and row.get("source_node_id") == "PROPOSED-COMPOBS-1"
            and row.get("selection_status") == "SELECTED_AS_INTERNAL_DECISION_BASIS_NOT_EXTERNAL_SUPPORT"
            and row.get("warrant_status") == "NO_WARRANT"
            and row.get("canonical_integration_status") == "IMPORTED_AS_INTERNAL_LINEAGE_NOT_EXTERNAL_SUPPORT"
            for row in anchors
        ),
        "internal_anchor_boundary_mismatch",
    )

    source_ids = {str(row.get("source_id")) for row in sources}
    appraisal_ids = {str(row.get("source_id")) for row in appraisals}
    _error(errors, len(sources) == len(appraisals) == 25 and source_ids == appraisal_ids, "external_source_appraisal_roster_mismatch")
    _error(errors, all(row.get("node_id") == "COMPOBS-1" for row in [*sources, *appraisals, *roles, *excerpts]), "external_node_identity_mismatch")
    _error(errors, len(inherited) == 20 and all(row.get("identity_status") == "PRIMARY_IDENTITY_VERIFIED" and row.get("canonical_node_id") == "COMPOBS-1" for row in inherited), "inherited_provenance_mismatch")
    _error(errors, len(roles) == 8 and len({row.get("review_role_id") for row in roles}) == 8, "appraisal_role_roster_mismatch")
    _error(errors, len(excerpts) == 15 and all(row.get("use") == "LOCATOR_ANCHOR_ONLY_NOT_SUPPORT" for row in excerpts), "source_excerpt_boundary_mismatch")

    edges_by_id = {str(row.get("edge_id")): row for row in edges}
    warrants_by_id = {str(row.get("warrant_id")): row for row in warrants}
    _error(errors, len(edges_by_id) == len(warrants_by_id) == 13, "typed_edge_warrant_roster_mismatch")
    _error(
        errors,
        all(
            row.get("node_id") == "COMPOBS-1"
            and row.get("source_node_id") == "PROPOSED-COMPOBS-1"
            and _mapping(row.get("authority_boundary")).get("claim_graph_modified") is False
            for row in [*edges, *warrants]
        ),
        "typed_edge_warrant_authority_mismatch",
    )
    _error(errors, {row.get("edge_id") for row in warrants} == set(edges_by_id), "edge_warrant_binding_roster_mismatch")
    _error(errors, sum(row.get("positive_support_counting") is True for row in warrants) == 7, "positive_edge_warrant_count_mismatch")
    _error(errors, sum(row.get("positive_support_counting") is False for row in warrants) == 6, "non_positive_edge_warrant_count_mismatch")
    _error(errors, Counter(row.get("warrant_class") for row in warrants).get("BOUNDED_METHOD_WARRANT") == 2, "bounded_method_warrant_count_mismatch")

    claim_ids = {str(row.get("claim_id")) for row in claims}
    _error(errors, len(claims) == 13 and claim_ids == {f"COMPOBS-FRAGMENT-{index:02d}" for index in range(1, 14)}, "claim_status_roster_mismatch")
    _error(errors, sum(row.get("claim_warrant_granted") is True for row in claims) == 4, "claim_warrant_grant_count_mismatch")
    _error(errors, sum(row.get("claim_warrant_granted") is False for row in claims) == 9, "claim_warrant_withholding_count_mismatch")
    _error(
        errors,
        all(
            row.get("node_id") == "COMPOBS-1"
            and row.get("source_node_id") == "PROPOSED-COMPOBS-1"
            and all(str(warrant_id) in warrants_by_id for warrant_id in row.get("edge_warrant_ids", []))
            for row in claims
        ),
        "claim_status_binding_mismatch",
    )
    _error(
        errors,
        len(node_statuses) == 1
        and node_statuses[0].get("node_id") == "COMPOBS-1"
        and node_statuses[0].get("node_warrant_granted") is False
        and node_statuses[0].get("bounded_standalone_claim_warrant_count") == 4
        and node_statuses[0].get("standalone_claim_warrant_withheld_count") == 9
        and node_statuses[0].get("canonical_overlay_materialized") is True
        and node_statuses[0].get("present_in_released_v0_5_seed") is False,
        "node_warrant_status_mismatch",
    )

    try:
        Draft202012Validator.check_schema(schema)
    except Exception:
        errors.append("invalid_brittleness_schema")
    brittleness_validator = Draft202012Validator(schema, format_checker=FormatChecker())
    _error(errors, len(brittleness_rows) == 1, "brittleness_overlay_roster_mismatch")
    brittleness = brittleness_rows[0] if brittleness_rows else {}
    _error(errors, not list(brittleness_validator.iter_errors(brittleness)), "brittleness_overlay_schema_invalid")
    components = _mapping(brittleness.get("initial_components"))
    _error(
        errors,
        brittleness.get("node_id") == "COMPOBS-1"
        and brittleness.get("initial_score") == sum(components.values()) == 0
        and brittleness.get("initial_band") == "Low"
        and brittleness.get("prior_score") is None
        and brittleness.get("score_change") is None
        and brittleness.get("node_warrant_granted") is False
        and brittleness.get("baseline_materialized_in_overlay") is True
        and brittleness.get("present_in_released_v0_5_seed") is False
        and "does not mean" in str(brittleness.get("interpretation_boundary")),
        "brittleness_interpretation_mismatch",
    )

    parent_boundaries = {row["boundary_id"]: row for row in _jsonl(repo_root / REVIEW_RELATIVE / "boundary-preservation-readback.jsonl")}
    _error(errors, len(boundaries) == 9 and {row.get("boundary_id") for row in boundaries} == set(parent_boundaries), "semantic_boundary_roster_mismatch")
    for row in boundaries:
        parent_boundary = parent_boundaries[str(row.get("boundary_id"))]
        _error(
            errors,
            row.get("formulation") == parent_boundary.get("formulation")
            and row.get("decision") == parent_boundary.get("decision")
            and row.get("node_id") == "COMPOBS-1"
            and row.get("source_node_id") == "PROPOSED-COMPOBS-1"
            and row.get("integration_status") == "IMPORTED_EXACTLY_INTO_V0_5_OVERLAY"
            and row.get("present_in_released_v0_5_seed") is False,
            f"semantic_boundary_binding_mismatch:{row.get('boundary_id')}",
        )
    _error(
        errors,
        fault.get("review_status") == "ACCEPTED_AS_PROPOSED"
        and fault.get("fault_mapping_status") == "NO_DIRECT_FAULT_BINDING_IDENTIFIED"
        and fault.get("mapped_fault_ids") == []
        and fault.get("mapped_fault_count") == 0
        and fault.get("fault_status_change_count") == 0
        and fault.get("fault_closure_count") == 0,
        "fault_boundary_mismatch",
    )

    import_counts = Counter(row.get("record_type") for row in imports)
    _error(errors, len(imports) == 169 and import_counts == EXPECTED_IMPORT_COUNTS, "overlay_import_roster_mismatch")
    protocols = [row for row in imports if row.get("record_type") == "protocol"]
    _error(
        errors,
        len(protocols) == 1
        and protocols[0].get("record_id") == "COMPOBS-V05-INTEGRATION-PROTOCOL"
        and _mapping(protocols[0].get("payload")).get("next_gate") == NEXT_GATE
        and "NO_NODE_WARRANT" in str(_mapping(protocols[0].get("payload")).get("claim_boundary")),
        "overlay_import_protocol_mismatch",
    )
    _error(
        errors,
        len(events) == 1
        and events[0].get("canonical_node_id") == "COMPOBS-1"
        and events[0].get("import_record_count") == 169
        and events[0].get("node_warrant_granted") is False
        and events[0].get("initial_brittleness_score") == 0
        and events[0].get("v0_5_seed_built") is False
        and events[0].get("claim_graph_modified") is False
        and events[0].get("base_v0_4_seed_modified") is False,
        "resolution_event_mismatch",
    )

    base_graph = _object(repo_root / ARRAY_RELATIVE / "claim-graph-spine-data.json")
    _error(
        errors,
        len(base_graph.get("nodes", [])) == 174
        and len(base_graph.get("edges", [])) == 496
        and all(row.get("node_id") != "COMPOBS-1" for row in base_graph.get("nodes", [])),
        "frozen_v0_4_graph_boundary_mismatch",
    )
    for name in sorted(PROHIBITED_PATHS):
        _error(errors, not (package_dir / name).exists(), f"prohibited_path_present:{name}")

    return {
        "valid": not errors,
        "status": STATUS if not errors else "INVALID_COMPOBS_1_CANONICAL_GRAPH_INTEGRATION",
        "errors": sorted(set(errors)),
        "next_gate": NEXT_GATE,
        "canonical_node_id": node.get("canonical_node_id"),
        "canonical_node_row_count": 1,
        "internal_decision_anchor_count": len(anchors),
        "external_source_appraisal_count": len(appraisals),
        "typed_edge_count": len(edges),
        "edge_warrant_count": len(warrants),
        "bounded_claim_warrant_grant_count": sum(row.get("claim_warrant_granted") is True for row in claims),
        "claim_warrant_withholding_count": sum(row.get("claim_warrant_granted") is False for row in claims),
        "node_warrant_granted": False,
        "initial_brittleness_score": brittleness.get("initial_score"),
        "initial_brittleness_band": brittleness.get("initial_band"),
        "overlay_import_record_count": len(imports),
        "v0_5_seed_built": False,
        "claim_graph_modified": False,
        "base_v0_4_seed_modified": False,
        "mapped_fault_count": 0,
    }

from __future__ import annotations

import copy
import json
import math
import subprocess
import sys
from pathlib import Path

import pytest
from ps_suite.eca_reducibility_protocol import canonical_json_sha256
from ps_suite.neural_geometry_reducibility_roster_support_conformance_v0_1 import (
    CONFORMANCE_CANONICAL_SHA256,
    _ensure_external_empty_destination,
    aggregate_topology_role,
    build_example_rows,
    build_pair_rows,
    build_support_manifest,
    build_synthetic_topology_conformance,
    evaluate_topology_adapter,
    linear_type7_quantile,
    validate_roster_support_conformance_v0_1,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
PROTOCOL_ROOT = (
    REPO_ROOT
    / "projects/structural-observability-theory/computational-reducibility/protocols"
)
CONTRACT_PATH = (
    PROTOCOL_ROOT / "neural-geometry-reducibility-roster-support-conformance.v0.1.json"
)
BINDING_PATH = PROTOCOL_ROOT / "neural-geometry-reducibility-consumer-binding.v0.1.json"
BRIDGE_PATH = PROTOCOL_ROOT / "neural-geometry-reducibility-bridge.v0.1.json"


def _load(path: Path) -> dict[str, object]:
    payload = json.loads(path.read_text())
    assert isinstance(payload, dict)
    return payload


def _validate(contract: dict[str, object]) -> dict[str, object]:
    return validate_roster_support_conformance_v0_1(
        contract,
        _load(BINDING_PATH),
        _load(BRIDGE_PATH),
    )


def _distance_matrix(points: list[tuple[float, float]]) -> list[list[float]]:
    return [[math.hypot(a[0] - b[0], a[1] - b[1]) for b in points] for a in points]


def test_frozen_conformance_contract_validates() -> None:
    contract = _load(CONTRACT_PATH)

    validation = _validate(contract)

    assert validation["valid"] is True
    assert validation["errors"] == []
    assert canonical_json_sha256(contract) == CONFORMANCE_CANONICAL_SHA256
    assert validation["model_or_measurement_execution_authorized"] is False
    assert validation["actual_topology_result_bound"] is False
    assert validation["scientific_claim_ready"] is False


def test_example_roster_is_exact_and_payload_free() -> None:
    rows = build_example_rows()

    assert len(rows) == 1600
    assert rows[0]["example_id"] == "ngcr_v0_1_group_000_example_00"
    assert rows[-1]["example_id"] == "ngcr_v0_1_group_099_example_15"
    assert all("prompt_text" not in row and "token_ids" not in row for row in rows)
    assert len({row["example_id"] for row in rows}) == 1600


def test_pair_roster_contains_only_unordered_within_group_pairs() -> None:
    pairs = build_pair_rows()

    assert len(pairs) == 12000
    assert pairs[0]["pair_id"] == "ngcr_v0_1_group_000_pair_00_01"
    assert pairs[119]["pair_id"] == "ngcr_v0_1_group_000_pair_14_15"
    assert pairs[-1]["pair_id"] == "ngcr_v0_1_group_099_pair_14_15"
    assert all(
        pair["left_example_id"].rsplit("_example_", 1)[0]
        == pair["right_example_id"].rsplit("_example_", 1)[0]
        == pair["group_id"]
        for pair in pairs
    )


def test_support_manifest_freezes_counts_hashes_and_disjoint_roles() -> None:
    manifest = build_support_manifest()
    evaluations = manifest["evaluation_supports"]

    assert canonical_json_sha256(manifest) == (
        "6d499cc96521c15279c470cadfaf982da4171ef92c4e4b7a045264b565601673"
    )
    assert manifest["group_count"] == 100
    assert manifest["example_count"] == 1600
    assert manifest["pair_count"] == 12000
    assert evaluations["CALIBRATION"]["pair_count"] == 1800
    assert evaluations["PRIMARY_EVALUATION"]["pair_count"] == 1800
    assert evaluations["REPLICATION"]["pair_count"] == 1200


def test_metric_scale_support_is_training_only() -> None:
    pairs = build_pair_rows()
    scale_pairs = [
        pair for pair in pairs if pair["training_subpartition"] == "METRIC_SCALE_FIT"
    ]

    assert len(scale_pairs) == 1200
    assert {pair["role"] for pair in scale_pairs} == {"METRIC_TRAINING"}
    assert not any(
        pair["role"] in {"CALIBRATION", "PRIMARY_EVALUATION", "REPLICATION"}
        for pair in scale_pairs
    )


def test_bootstrap_frames_are_deterministic_and_frame_fit_only() -> None:
    first = build_support_manifest()["stability_frames"]["bootstrap_group_manifests"]
    second = build_support_manifest()["stability_frames"]["bootstrap_group_manifests"]

    assert first == second
    for bootstrap in first.values():
        assert bootstrap["draw_count"] == 30
        assert len(bootstrap["ordered_group_ids"]) == 30
        assert all(
            group_id <= "ngcr_v0_1_group_029"
            for group_id in bootstrap["ordered_group_ids"]
        )


def test_identity_topology_fixture_passes() -> None:
    points = [(float(index), float(index % 3)) for index in range(16)]
    distances = _distance_matrix(points)

    report = evaluate_topology_adapter(distances, distances)

    assert report["passed"] is True
    assert report["mean_per_node_neighbor_jaccard"] == 1.0
    assert report["intrinsic_component_count"] == report["frame_component_count"]


def test_synthetic_destructive_control_fails() -> None:
    conformance = build_synthetic_topology_conformance()
    cases = {case["case_id"]: case for case in conformance["cases"]}

    assert conformance["passed"] is True
    assert cases["identity_preserving"]["observed_pass"] is True
    assert cases["node_relabeling_destructive"]["observed_pass"] is False
    assert conformance["actual_topology_result_bound"] is False
    assert conformance["scientific_claim_ready"] is False


def test_topology_role_aggregation_requires_exact_role_support() -> None:
    group_ids = [f"ngcr_v0_1_group_{index:03d}" for index in range(60, 75)]
    outputs = [
        {
            "group_id": group_id,
            "adapter_id": "knn10_component_and_edge_preservation_v0_1",
            "node_count": 16,
            "neighbor_count": 10,
            "intrinsic_component_count": 1,
            "frame_component_count": 1,
            "mean_per_node_neighbor_jaccard": 0.9,
        }
        for group_id in group_ids
    ]

    report = aggregate_topology_role("CALIBRATION", outputs)

    assert report["passed"] is True
    assert report["group_count"] == 15
    assert report["node_count"] == 240
    assert report["mean_per_node_neighbor_jaccard"] == pytest.approx(0.9)
    assert report["actual_topology_result_bound"] is False


def test_topology_role_aggregation_rejects_missing_group() -> None:
    with pytest.raises(ValueError, match="exact ordered role support"):
        aggregate_topology_role("REPLICATION", [])


def test_topology_neighbor_ties_break_by_example_index() -> None:
    matrix = [
        [0.0 if left == right else 1.0 for right in range(16)] for left in range(16)
    ]

    report = evaluate_topology_adapter(matrix, matrix)

    assert report["passed"] is True
    assert report["mean_per_node_neighbor_jaccard"] == 1.0


@pytest.mark.parametrize(
    "mutation,match",
    [
        (lambda matrix: matrix.pop(), "16 by 16"),
        (lambda matrix: matrix[0].__setitem__(0, 1.0), "diagonal"),
        (lambda matrix: matrix[0].__setitem__(1, -1.0), "nonnegative"),
        (lambda matrix: matrix[0].__setitem__(1, float("nan")), "finite"),
        (lambda matrix: matrix[0].__setitem__(1, 2.0), "symmetric"),
    ],
)
def test_topology_adapter_fails_closed_on_invalid_matrices(
    mutation, match: str
) -> None:  # type: ignore[no-untyped-def]
    matrix = [
        [0.0 if left == right else 1.0 for right in range(16)] for left in range(16)
    ]
    mutation(matrix)

    with pytest.raises(ValueError, match=match):
        evaluate_topology_adapter(matrix, matrix)


def test_type7_quantile_is_frozen() -> None:
    assert linear_type7_quantile([1.0, 2.0, 3.0, 4.0], 0.10) == pytest.approx(1.3)
    assert linear_type7_quantile([4.0, 1.0, 3.0, 2.0], 0.50) == pytest.approx(2.5)


@pytest.mark.parametrize(
    "values,probability,match",
    [
        ([], 0.1, "at least one"),
        ([1.0, float("inf")], 0.1, "finite"),
        ([1.0], -0.1, r"\[0, 1\]"),
        ([1.0], 1.1, r"\[0, 1\]"),
    ],
)
def test_type7_quantile_rejects_invalid_input(
    values, probability: float, match: str
) -> None:  # type: ignore[no-untyped-def]
    with pytest.raises(ValueError, match=match):
        linear_type7_quantile(values, probability)


@pytest.mark.parametrize(
    "field,value,expected_error",
    [
        ("stage_scope.model_load_authorized", True, "stage_scope"),
        ("stage_scope.prompt_materialization_authorized", True, "stage_scope"),
        (
            "topology_adapter_contract.actual_topology_result_id",
            "fabricated",
            "topology_adapter",
        ),
        (
            "formal_metric_input_binding.formal_metric_values_computed",
            True,
            "formal_metric_input",
        ),
        (
            "remaining_execution_blockers.scientific_claim_ready",
            True,
            "execution_blockers",
        ),
    ],
)
def test_contract_rejects_authority_or_result_promotion(
    field: str,
    value: object,
    expected_error: str,
) -> None:
    contract = copy.deepcopy(_load(CONTRACT_PATH))
    parent_name, child_name = field.split(".")
    contract[parent_name][child_name] = value  # type: ignore[index]

    validation = _validate(contract)

    assert validation["valid"] is False
    assert any(expected_error in error for error in validation["errors"])
    assert validation["model_or_measurement_execution_authorized"] is False


def test_contract_rejects_support_digest_drift() -> None:
    contract = copy.deepcopy(_load(CONTRACT_PATH))
    contract["roster_runner_contract"]["support_manifest_canonical_sha256"] = "0" * 64  # type: ignore[index]

    validation = _validate(contract)

    assert validation["valid"] is False
    assert "support_manifest_digest_must_match_reconstruction" in validation["errors"]


def test_contract_rejects_unbound_guidance_promotion() -> None:
    contract = copy.deepcopy(_load(CONTRACT_PATH))
    contract["formal_metric_input_binding"]["unbound_formal_v1_fields"] = []  # type: ignore[index]

    validation = _validate(contract)

    assert validation["valid"] is False
    assert (
        "formal_metric_input_binding_must_match_producer_contract"
        in validation["errors"]
    )


def test_contract_rejects_prohibited_payload_field() -> None:
    contract = copy.deepcopy(_load(CONTRACT_PATH))
    contract["prompt_text"] = "forbidden"

    validation = _validate(contract)

    assert validation["valid"] is False
    assert (
        "conformance_contains_prohibited_payload_or_measurement_fields"
        in validation["errors"]
    )


def test_external_output_guard_rejects_repo_destination() -> None:
    with pytest.raises(ValueError, match="outside git"):
        _ensure_external_empty_destination(REPO_ROOT / "forbidden-output")


def test_cli_validates_without_emitting_payloads() -> None:
    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "ps_suite.neural_geometry_reducibility_roster_support_conformance_v0_1",
            "--contract",
            str(CONTRACT_PATH),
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
    assert output["model_or_measurement_execution_authorized"] is False


def test_cli_emits_only_metadata_and_synthetic_conformance(tmp_path: Path) -> None:
    output_dir = tmp_path / "support"
    completed = subprocess.run(
        [
            sys.executable,
            "-m",
            "ps_suite.neural_geometry_reducibility_roster_support_conformance_v0_1",
            "--contract",
            str(CONTRACT_PATH),
            "--binding",
            str(BINDING_PATH),
            "--bridge",
            str(BRIDGE_PATH),
            "--output-dir",
            str(output_dir),
        ],
        cwd=REPO_ROOT,
        env={"PYTHONPATH": str(REPO_ROOT / "experiments/src")},
        check=False,
        capture_output=True,
        text=True,
    )

    assert completed.returncode == 0, completed.stderr
    assert sorted(path.name for path in output_dir.iterdir()) == [
        "support-manifest.json",
        "synthetic-topology-conformance.json",
    ]
    support = json.loads((output_dir / "support-manifest.json").read_text())
    topology = json.loads(
        (output_dir / "synthetic-topology-conformance.json").read_text()
    )
    assert support["prompt_text_present"] is False
    assert support["token_ids_present"] is False
    assert support["model_payload_present"] is False
    assert topology["actual_topology_result_bound"] is False

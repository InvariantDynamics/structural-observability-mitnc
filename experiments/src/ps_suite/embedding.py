from __future__ import annotations

import numpy as np

from ._types import EmbeddingConfig
from .operators import row_stochastic


CHART_COMPARISON_METHOD = "local_log_distance_strain_v0.1"
CHART_DEGENERACY_RTOL = 1e-8
CHART_SCORE_TIE_DECIMALS = 12
SPECTRAL_EMBEDDINGS = frozenset({"laplacian", "diffusion"})


def _deterministic_start(size: int) -> np.ndarray:
    """Return a non-constant deterministic eigensolver start vector."""

    vector = np.linspace(1.0, 2.0, int(size), dtype=float)
    return vector / np.linalg.norm(vector)


def _canonicalize_axis_signs(coordinates: np.ndarray) -> np.ndarray:
    """Fix simple eigenvector/PCA sign ambiguity for diagnostic rendering.

    This does not make raw coordinates claim-bearing: a degenerate eigenspace
    may still rotate. Claim-bearing chart comparison uses pairwise distances
    and is therefore independent of axis sign and orthogonal basis choice.
    """

    output = np.asarray(coordinates, dtype=float).copy()
    if output.ndim != 2:
        raise ValueError("chart coordinates must be a two-dimensional array")
    for column in range(output.shape[1]):
        axis = output[:, column]
        if axis.size == 0:
            continue
        anchor = int(np.argmax(np.abs(axis)))
        if axis[anchor] < 0.0:
            output[:, column] *= -1.0
    return output


def _symmetric_normalized_laplacian(S):
    """Build a valid symmetric normalized Laplacian for charting."""

    import scipy.sparse as sp

    symmetric = ((S + S.T) * 0.5).tocsr()
    degree = np.asarray(symmetric.sum(axis=1)).ravel()
    degree[degree == 0] = 1.0
    inverse_root = sp.diags(1.0 / np.sqrt(degree))
    return sp.eye(S.shape[0]) - inverse_root @ symmetric @ inverse_root


def laplacian_eigenmap(S, n_components: int, n_eigs: int = 12) -> np.ndarray:
    import scipy.sparse.linalg as spla

    N = S.shape[0]
    L = _symmetric_normalized_laplacian(S)
    k = min(max(n_components + 1, 3), N - 1, n_eigs)
    vals, vecs = spla.eigsh(
        L,
        k=k,
        which="SM",
        v0=_deterministic_start(N),
    )
    order = np.argsort(vals)
    vecs = vecs[:, order]
    return _canonicalize_axis_signs(
        np.asarray(vecs[:, 1 : 1 + n_components])
    )


def diffusion_maps(S, n_components: int, t: int, n_eigs: int = 12) -> np.ndarray:
    import scipy.sparse.linalg as spla

    P = row_stochastic(S)
    N = P.shape[0]
    k = min(max(n_components + 1, 3), N - 1, n_eigs)
    vals, vecs = spla.eigs(
        P.T,
        k=k,
        which="LR",
        v0=_deterministic_start(N),
    )
    vals = np.real(vals)
    vecs = np.real(vecs)
    order = np.argsort(-vals)
    vals = vals[order]
    vecs = vecs[:, order]
    lamb = vals[1 : 1 + n_components]
    psi = vecs[:, 1 : 1 + n_components]
    return _canonicalize_axis_signs(np.asarray(psi * (lamb**t)))


def embed_features(feats: np.ndarray, S, ecfg: EmbeddingConfig):
    if ecfg.method == "none":
        return None
    if ecfg.method == "pca":
        from sklearn.decomposition import PCA

        coordinates = PCA(
            n_components=ecfg.n_components,
            random_state=0,
        ).fit_transform(feats)
        return _canonicalize_axis_signs(coordinates)
    if ecfg.method == "laplacian":
        return laplacian_eigenmap(S, n_components=ecfg.n_components, n_eigs=ecfg.n_eigs)
    if ecfg.method == "diffusion":
        return diffusion_maps(S, n_components=ecfg.n_components, t=ecfg.diffusion_t, n_eigs=ecfg.n_eigs)
    raise ValueError(ecfg.method)


def _relative_boundary_gap(
    spectrum: np.ndarray,
    selected_count: int,
) -> float | None:
    values = np.asarray(spectrum, dtype=float).ravel()
    boundary = int(selected_count)
    if boundary <= 0 or boundary >= values.size:
        return None
    selected = float(values[boundary - 1])
    excluded = float(values[boundary])
    scale = max(abs(selected), abs(excluded), np.finfo(float).eps)
    return float(abs(selected - excluded) / scale)


def embedding_diagnostics(
    feats: np.ndarray,
    S,
    ecfg: EmbeddingConfig,
) -> dict[str, object]:
    """Describe rank and boundary degeneracy without asserting chart warrant."""

    requested = int(ecfg.n_components)
    method = str(ecfg.method)
    spectrum: np.ndarray
    effective_rank: int | None = None
    operator: str

    if method == "none":
        return {
            "method": method,
            "requested_dimension": 0,
            "effective_rank": 0,
            "selected_spectrum": [],
            "boundary_gap_relative": None,
            "boundary_degenerate": None,
            "rank_deficient": None,
            "degeneracy_rtol": CHART_DEGENERACY_RTOL,
            "operator": "none",
        }
    if method == "pca":
        array = np.asarray(feats, dtype=float)
        centered = array - np.mean(array, axis=0, keepdims=True)
        singular_values = np.linalg.svd(centered, compute_uv=False)
        denominator = max(array.shape[0] - 1, 1)
        spectrum = (singular_values**2) / float(denominator)
        tolerance = (
            max(centered.shape)
            * np.finfo(float).eps
            * (float(singular_values[0]) if singular_values.size else 0.0)
        )
        effective_rank = int(np.sum(singular_values > tolerance))
        operator = "centered_feature_covariance"
    elif method == "laplacian":
        dense = _symmetric_normalized_laplacian(S).toarray()
        values = np.linalg.eigvalsh(dense)
        spectrum = np.asarray(np.sort(values)[1:], dtype=float)
        operator = "symmetrized_normalized_laplacian"
    elif method == "diffusion":
        dense = row_stochastic(S).T.toarray()
        values = np.real(np.linalg.eigvals(dense))
        spectrum = np.asarray(np.sort(values)[::-1][1:], dtype=float)
        operator = "transpose_row_stochastic_diffusion"
    else:
        raise ValueError(method)

    gap = _relative_boundary_gap(spectrum, requested)
    selected = spectrum[:requested]
    rank_deficient = (
        bool(effective_rank < requested)
        if effective_rank is not None
        else None
    )
    return {
        "method": method,
        "requested_dimension": requested,
        "effective_rank": effective_rank,
        "selected_spectrum": [float(value) for value in selected],
        "boundary_gap_relative": gap,
        "boundary_degenerate": (
            bool(gap <= CHART_DEGENERACY_RTOL)
            if gap is not None
            else None
        ),
        "rank_deficient": rank_deficient,
        "degeneracy_rtol": CHART_DEGENERACY_RTOL,
        "operator": operator,
    }


def chart_divergence_score(
    coords_ref,
    coords_cur,
    S,
    epsilon: float = 1e-9,
) -> np.ndarray:
    """Return invariant local log-distance strain on affinity neighborhoods.

    Positive values indicate local contraction and negative values indicate
    local expansion. The score is invariant to independent translation,
    reflection, and orthogonal rotation of either chart.
    """

    if coords_ref is None or coords_cur is None:
        return np.zeros(S.shape[0], dtype=float)
    reference = np.asarray(coords_ref, dtype=float)
    current = np.asarray(coords_cur, dtype=float)
    if reference.shape != current.shape:
        raise ValueError("reference and current chart shapes must match")
    if reference.ndim != 2 or reference.shape[0] != S.shape[0]:
        raise ValueError("chart rows must match the affinity dimension")
    if epsilon <= 0.0:
        raise ValueError("epsilon must be positive")

    N = S.shape[0]
    score = np.zeros(N, dtype=float)
    S_csr = S.tocsr()

    for i in range(N):
        start, end = S_csr.indptr[i], S_csr.indptr[i + 1]
        js = S_csr.indices[start:end]
        ws = S_csr.data[start:end]
        if len(js) == 0:
            continue
        weight_total = float(ws.sum())
        if weight_total <= 0.0:
            continue
        weights = ws / weight_total
        reference_distances = np.linalg.norm(
            reference[js] - reference[i][None, :],
            axis=1,
        )
        current_distances = np.linalg.norm(
            current[js] - current[i][None, :],
            axis=1,
        )
        log_strain = np.log(
            (current_distances + epsilon)
            / (reference_distances + epsilon)
        )
        score[i] = -float(np.sum(weights * log_strain))

    return score

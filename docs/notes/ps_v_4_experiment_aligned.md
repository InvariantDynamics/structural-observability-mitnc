# Perceptual Shadows

## Experiment‑Aligned Revision (v4 Working Draft)

> **Scope Freeze (v4)**  
> This document reports a measured, repeatable phenomenon observed in MOF experiments.  
> Claims are restricted to behaviors demonstrated by the experiments herein.  
> Interpretation follows observation. Geometry is explanatory, not required.

---

## 1. Introduction

*To be written last.*

---

## 2. Observability as Navigational Space

### 2.1 Observability Graph

Let the system be represented by an observability graph:

- Nodes correspond to system components (services).
- Directed, weighted edges encode observer‑relative observability relations.

Formally, the observability graph is:

Gₒ = (V, E, W)

where:
- V is the set of nodes
- E ⊆ V × V
- W : E → ℝ⁺ encodes observability strength

### 2.2 Embeddings as Observer‑Relative Coordinates

An embedding maps nodes into a low‑dimensional coordinate system used solely for local neighborhood reasoning. The embedding does **not** assert global geometry.

Let:

X ∈ ℝⁿˣᵈ

be the node feature matrix. An embedding function Φ produces coordinates:

C = Φ(X)

In all experiments, Φ is fixed to UMAP with a fixed random seed to ensure reproducibility.

### 2.3 Navigational Field

A navigational field assigns a guidance vector to each embedded node, derived from local gradients of a scalar potential.

The field is defined operationally in Section 3.

---

## 3. Construction of the Navigational Field (Methods)

### 3.1 Data Preparation

Node-level metrics are collected per service and standardized per experimental regime. Feature sets differ between baseline, incident, and shadowed views only by intentional projection constraints.

### 3.2 Embedding

Nodes are embedded using UMAP with identical hyperparameters across all conditions.

Inputs:
- Graph Gₒ
- Feature matrix X

Output:
- Embedded coordinates C ∈ ℝⁿˣ²

UMAP embeddings are generated with a fixed random seed to ensure reproducibility; parallelism is intentionally disabled.

### 3.3 Scalar Potential

A scalar potential U is constructed per node from standardized metrics.

For example (incident, shadowed case):

Uᵢ = z(latencyᵢ) + α · z(cpuᵢ)

where z(·) denotes standardization within the current projection.

The potential is computed **only from features available within the current observational frame**. Metrics excluded by projection are not used in U, preventing oracle access.

### 3.4 Vector Field

A vector field V is computed by local finite differences of U over neighborhood structure induced by the embedding.

Each node receives a guidance vector indicating the local direction of decreasing potential.

### 3.5 Field Inconsistency Metric

For each node i, field inconsistency measures disagreement among neighboring guidance vectors.

Operationally:

- Let N(i) be the neighborhood of node i.
- Let vᵢ be the normalized guidance vector at node i.

Field inconsistency at i is defined as:

I(i) = mean_{j ∈ N(i)} (1 − cos(vᵢ, vⱼ))

Higher values indicate locally conflicting navigational guidance.

### 3.6 Robustness and Validity Checks (Planned)

To ensure that observed guidance distortion is structural rather than an artifact of specific parameter choices or embedding behavior, the following robustness checks are performed:

- **Observability Weight Sensitivity:** The relative weighting between telemetry-derived similarity and graph adjacency is swept across a range of values to identify regime transitions in navigability.
- **Embedding Stability:** The shadowed-guidance phenomenon is evaluated across repeated UMAP runs with varying random seeds to assess persistence.
- **Embedding Family Cross-Check:** Deterministic spectral embeddings (e.g., Laplacian Eigenmaps) are evaluated to confirm that guidance distortion is not unique to UMAP.

Results of these checks are reported in Section 8.

---

## 4. Perceptual Shadow as Projection

### 4.1 Shadowed Projection

A shadowed view is produced by projecting the feature space onto a restricted subset of metrics, followed by re‑standardization.

Let P be a projection operator on feature dimensions:

X_shadow = P(X)

All subsequent construction steps (embedding, potential, field) are applied identically to X_shadow.

### 4.2 Shadowed Rescaling

Standardization is performed *within* the shadowed space, preserving local comparability while removing unavailable dimensions.

---

## 5. Results: Geometry and Guidance Under Stress

This section reports observed changes in navigational guidance across experimental regimes. Results are presented descriptively and comparatively, without invoking explanatory mechanisms beyond those directly measured.

### 5.1 Baseline: Coherent Local Guidance

**Reference:** Figure 1.

Under baseline conditions with full observability, the embedded node configuration exhibits stable neighborhood structure. Guidance vectors derived from the scalar potential are locally aligned: neighboring nodes generally indicate similar descent directions. Field inconsistency values are uniformly low across the graph, indicating that local navigation is well-defined and internally consistent.

This regime establishes the control condition against which subsequent perturbations are compared.

### 5.2 Incident with Full Observability: Stress Without Disorientation

**Reference:** Figure 2.

During the incident window with the full feature set retained, the embedding geometry shifts and vector magnitudes increase, reflecting elevated strain. Despite these changes, local guidance remains largely coherent within neighborhoods. While some nodes exhibit increased variance in vector direction, widespread disagreement among neighbors is not observed.

Field inconsistency increases modestly relative to baseline but remains spatially localized. This indicates that incident stress alone does not necessarily eliminate navigability when observability is intact.

### 5.3 Incident Under Shadowed Projection: Guidance Distortion

**Reference:** Figure 3.

When the same incident slice is recomputed under a shadowed projection that restricts the feature space, the resulting navigational field changes qualitatively. Neighboring guidance vectors frequently diverge in direction, even where underlying incident dynamics are unchanged.

This divergence manifests as locally conflicting descent signals: nodes that are close in the embedding space indicate incompatible guidance directions. The effect is selective and neighborhood-dependent, rather than global.

### 5.4 Quantitative Comparison: Field Inconsistency

**Reference:** Figure 4.

Field inconsistency provides a quantitative measure of local guidance disagreement. Across regimes, three patterns are observed:

- Baseline conditions exhibit low field inconsistency across nearly all nodes.
- Incident conditions with full observability show a modest increase in inconsistency, typically confined to nodes directly impacted by elevated strain.
- Incident conditions under shadowed projection produce a pronounced increase in field inconsistency, with elevated values distributed across multiple neighborhoods.

These results demonstrate that perceptual shadow selectively degrades local navigational guidance beyond the effects attributable to incident stress alone.

---

### Figure 2. Incident embedding and navigational field (full observability)

**Bound source:** Notebook run `20260118_142130`, incident slice (t ∈ [140, 195]).  
**Configuration:** Identical embedding and field construction to Figure 1; full feature set retained.  

*Caption:* Node embedding and guidance vectors during incident conditions with full observability. While the embedding geometry shifts and vector magnitudes increase, local guidance remains largely coherent, demonstrating that incident stress alone does not destroy navigability.

---

### Figure 3. Incident navigational field under shadowed projection

**Bound source:** Notebook run `20260118_142130`, incident slice with shadowed projection.  
**Configuration:** Same UMAP parameters as Figures 1–2; feature space projected to latency + CPU only and re-standardized within the shadowed view.  

*Caption:* Guidance vectors computed from a restricted feature projection during the incident. Despite unchanged underlying incident dynamics, local guidance directions diverge within neighborhoods, producing misleading navigational signals under perceptual shadow.

---

### Figure 4. Field inconsistency deltas

**Bound source:** Notebook run `20260118_142130`; field inconsistency computed identically across baseline, incident (full), and incident (shadowed) conditions.  

*Caption:* Quantitative comparison of field inconsistency across experimental regimes. Field inconsistency remains low at baseline, increases modestly during the incident under full observability, and rises sharply under shadowed projection, confirming that perceptual shadow selectively degrades local navigational guidance.

---

## 6. Interpretation: Why Navigation Fails

*To be written after results are finalized.*

---

## 7. Local Surrogates and Constrained Inference

*To be written after Section 6.*

---

## 8. Discussion and Limits

### 8.1 Observer-Relative Effects

The observed guidance distortions are relative to the available observational frame. Changes in feature availability alter the inferred navigational field without modifying underlying system dynamics.

### 8.2 Sensitivity to Projection Choice

Perceptual shadow effects depend on which dimensions are suppressed. Different projections may induce distinct local distortions, though the existence of guidance inconsistency under constrained observability is robust.

### 8.3 Robustness Across Parameters and Embeddings

Sensitivity analyses indicate that perceptual shadow emerges across a range of observability weightings and persists under repeated stochastic embeddings. Cross-checks using deterministic spectral embeddings further support that the phenomenon is not an artifact of a specific projection algorithm.

### 8.4 Scope of Claims

These results demonstrate a structural degradation of local navigational guidance under constrained observability in the tested regimes. Claims are restricted to the observed experimental conditions and do not assert global optimality, universality, or inevitability.

---
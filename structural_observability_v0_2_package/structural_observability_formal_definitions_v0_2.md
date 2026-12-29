---
title: "Structural Observability, Mutual Observability Fields, and the Structural Observability Algorithm"
subtitle: "Formal Definitions and Algorithmic Specification"
author: "Draft prepared for Zachary C. Nickens"
date: "2026-06-06"
version: "v0.2"
status: "working formal definition draft for integration into the Structural Observability corpus"
---

# Structural Observability, Mutual Observability Fields, and the Structural Observability Algorithm

**Version:** v0.2  
**Date:** 2026-06-06  
**Status:** working formal definition draft for integration into the Structural Observability corpus.

## Document purpose

This document gives formal definitions for the Structural Observability ontology and for the algorithmic construction called the **Structural Observability Algorithm**. It separates the mathematical object, the computational procedure, and the diagnostic operators used inside that procedure.

The central naming convention is:

1. **Structural Observability** is the theory of what can be inferred, navigated, diagnosed, or governed under constrained observation.
2. **The Mutual Observability Field** is the frame-conditioned relational field constructed over an observability mesh.
3. **The Structural Observability Algorithm** is the procedure that constructs the field, applies structural diagnostic operators, ranks candidate causes, and calibrates recoverable signal against null and telemetry references.
4. **Structural operators** are scoring mechanisms inside the algorithm, such as backward diffusion, lead-lag flow, chart divergence, local vector-field proxies, or ensembles of these operators.
5. **Neural Tomology** and **Neural Tomography** are neural-system specializations: tomology studies identifiability and blind spots of neural scan families; tomography reconstructs latent neural structure from partial neural observations.

This document is a formal specification. It is not itself an empirical result. Empirical claims must remain bound to experiment reports, control gates, and source-specific run metadata.

## v0.2 revision scope

This version resolves the v0.1 alignment issues in the following way.

- The operator namespace is frozen: $\mathcal{D}_{\mathcal{F}}$ denotes the operator family; $D_{\mathcal{F}}(t)$ denotes evaluated operator outputs. The previous visual collision with $O^{\mathcal{F}}_{i\to j}$ is removed.
- Frame admissibility now permits empty neighborhoods. Each diagnostic operator must declare an explicit fallback.
- Control-suite names are unified into one canonical tuple.
- The Structural Observability Algorithm returns four implementation records: `MOFRecord`, `RankingRecord`, `CalibrationRecord`, and `ShadowRecord`.
- Harmonic symmetrization and telemetry-calibrated recovery now include explicit guard cases.
- Frame restriction now requires the information-reducing map $Q$ to be measurable.
- Affinity normalization is required before blending so that $\alpha$ has an interpretable topology-versus-telemetry meaning.
- Section 15 gives shape annotations and JSON Schema stubs for `FrameRecord` and `MOFRecord`.
- Section 16 adds a minimal three-node worked example.

## 1. Notation table

| Symbol | Type / domain | First-use definition |
|---|---:|---|
| $t$ | $t\in\mathbb{T}$ | Time or discrete observation index. |
| $\mathcal{M}$ | measurable state space | Latent system state space. |
| $\mathcal{U}$ | set or measurable space | Action or control space. |
| $\Xi$ | set or measurable space | Exogenous disturbance space. |
| $f_{\mathrm{dyn}}$ | $\mathcal{M}\times\mathcal{U}\times\Xi\to\mathcal{M}$ | Dynamics map; replaces overloaded $\mathcal{F}_{\mathrm{dyn}}$. |
| $r$ | index | Observability regime. |
| $\mathcal{N}_r$ | finite-capacity representational space | Representation available under regime $r$. |
| $\pi_r$ | $\mathcal{M}\to\mathcal{N}_r$ | Observation or projection map for regime $r$. |
| $\mathcal{B}_r(y)$ | subset of $\mathcal{M}$ | Blind set, or fiber, over observed representation $y$. |
| $D\pi_r(x)$ | linear map on tangent spaces | Differential of $\pi_r$ when differentiable. |
| $\ker D\pi_r(x)$ | vector subspace | Infinitesimal locally blind subspace. |
| $V$ | finite set | Components, services, agents, neural sites, or sensing loci. |
| $E(t)$ | subset of $V\times V$ | Directed dependency, causal, or observational couplings. |
| $W(t)$ | edge-weight map | Coupling fidelity, latency, bandwidth, reliability, trust, or influence. |
| $X(t)$ | tensor or node-indexed collection | Node-level telemetry, state proxies, activations, gradients, logs, outputs, or other measurements. |
| $G_o(t)$ | tuple | Observability mesh $(V,E(t),W(t),X(t))$. |
| $G(t)$ | tuple | Structural graph $(V,E(t),W(t))$. |
| $\mathcal{F}$ | tuple | Observer frame. |
| $P_{\mathcal{F}}$ | projection / transformation | Frame-specific observable-state map. |
| $Q$ | measurable map | Information-reducing map used in frame restriction. |
| $S_{\mathrm{topo}}(t)$ | $|V|\times|V|$ nonnegative matrix | Topological affinity. |
| $S_{\mathrm{tel},\mathcal{F}}(t)$ | $|V|\times|V|$ nonnegative matrix | Telemetry affinity under frame $\mathcal{F}$. |
| $S_{\mathcal{F}}(t;\alpha)$ | $|V|\times|V|$ nonnegative matrix | Blended frame-conditioned observability affinity. |
| $\alpha$ | $[0,1]$ | Topology weight in the blended affinity. |
| $\Phi_{\mathcal{F}}(t)$ | $V\to\mathbb{R}^d$ | Chart or embedding; implementation shape $|V|\times d$. |
| $N_{\mathcal{F}}(v,t)$ | subset of $V$ | Neighborhood assigned to node $v$ under frame $\mathcal{F}$. |
| $U_{\mathcal{F}}(t)$ | $V\to\mathbb{R}$ | Diagnostic potential, anomaly, strain, risk, surprise, or loss field. |
| $\mathcal{D}_{\mathcal{F}}$ | set of maps | Structural diagnostic operator family. |
| $D_{\mathcal{F}}(t)$ | dictionary or tuple of fields | Evaluated diagnostic fields, one entry per operator in $\mathcal{D}_{\mathcal{F}}$. |
| $\Lambda_{\mathcal{F}}$ | parameter tuple | Frame hyperparameters, including potential, normalization, neighborhood, fallback, and random-seed specifications. |
| $O^{\mathcal{F}}_{i\to j}$ | $[0,1]$ | Directional observability from locus $i$ to locus $j$. |
| $M^{\mathcal{F}}_{ij}$ | $[0,1]$ | Symmetric mutual observability. |
| $d^{\mathcal{F}}_{ij}$ | $\mathbb{R}_{\ge0}$ | Observability distance. |
| $\epsilon$ | positive scalar | Numerical stabilizer; the same symbol is used for all stabilizing denominators. |
| $M$ | scalar metric | Evaluation metric, usually MRR in root-localization experiments. |
| $\Gamma$ | record | Gate outcomes, configuration hash, seed list, and control metadata. |
| $\Theta$ | parameter tuple | Algorithmic parameters for SOA. |

## 2. Latent systems and observation as projection

### Definition 1. Latent system

A latent system is a tuple

$$
\mathcal{S}=(\mathcal{M},\mathcal{U},\Xi,f_{\mathrm{dyn}}),
$$

where $\mathcal{M}$ is the latent state space, $\mathcal{U}$ is an action or control space, $\Xi$ is an exogenous disturbance space, and

$$
x_{t+1}=f_{\mathrm{dyn}}(x_t,u_t,\xi_t)
$$

defines the system dynamics. No linearity, stationarity, Markov sufficiency, smoothness, or full observability is assumed unless explicitly added by a later model class.

### Definition 2. Observability regime

An observability regime $r$ is a measurable map

$$
\pi_r:\mathcal{M}\to \mathcal{N}_r,
$$

where $\mathcal{N}_r$ is a finite-capacity representational space. The observed or represented state is

$$
y_t=\pi_r(x_t).
$$

The map $\pi_r$ is generally non-injective. Hence distinct latent states may collapse to the same representation.

### Definition 3. Blind set and infinitesimal blind subspace

The blind set of regime $r$ at observed representation $y$ is

$$
\mathcal{B}_r(y)=\{x\in\mathcal{M}:\pi_r(x)=y\}.
$$

Equivalently, the blind set around a latent state $x$ is

$$
\mathcal{B}_r(x)=\{x'\in\mathcal{M}:\pi_r(x')=\pi_r(x)\}.
$$

When $\pi_r$ is differentiable at $x$, the infinitesimal blind subspace is

$$
\ker D\pi_r(x).
$$

Directions in $\ker D\pi_r(x)$ are locally invisible under regime $r$.

### Proposition 1. Projection loss

If $\pi_r$ is non-injective, then there exist $x_1,x_2\in\mathcal{M}$ such that $x_1\neq x_2$ and $\pi_r(x_1)=\pi_r(x_2)$. No observer restricted to $\pi_r$ can distinguish $x_1$ from $x_2$ using that representation alone.

**Proof sketch.** This follows directly from the definition of non-injectivity. The indistinguishable pair lies in the same fiber of $\pi_r$.

## 3. Observability meshes

### Definition 4. Observability mesh

An observability mesh is a time-indexed directed weighted graph with node-level observations:

$$
G_o(t)=(V,E(t),W(t),X(t)).
$$

The components are:

- $V$: system components, services, agents, processes, neural sites, or sensing loci.
- $E(t)$: directed edges representing dependency, causality, message flow, control flow, or observational coupling.
- $W(t)$: edge weights representing fidelity, latency, bandwidth, reliability, trust, influence, or coupling strength.
- $X(t)$: telemetry, state proxies, observables, features, activations, gradients, logs, outputs, or other measured quantities.

The mesh is the discrete substrate. It is not automatically a geometric manifold. Geometric language enters only after a frame, affinity, chart, and neighborhood rule have been specified.

### Definition 5. Observability graph

An observability graph is the structural subobject

$$
G(t)=(V,E(t),W(t)).
$$

Edges in $G(t)$ need not be purely causal. They may represent any relation by which the state of one locus helps constrain, predict, sense, or diagnose the state of another.

## 4. Observer frames

### Definition 6. Minimal observer frame

A minimal observer frame is a tuple

$$
\mathcal{F}=(P_{\mathcal{F}},S_{\mathcal{F}},\Phi_{\mathcal{F}},N_{\mathcal{F}},\mathcal{D}_{\mathcal{F}}),
$$

where:

- $P_{\mathcal{F}}$ is a projection selecting or transforming observable dimensions.
- $S_{\mathcal{F}}$ is an affinity operator that converts topology, telemetry, and frame choices into pairwise observability weights.
- $\Phi_{\mathcal{F}}$ is a chart or embedding used to make the field navigable.
- $N_{\mathcal{F}}$ is a neighborhood rule, such as $k$-nearest neighbors or an affinity threshold.
- $\mathcal{D}_{\mathcal{F}}$ is a family of structural diagnostic operators acting on the field.

### Definition 7. Extended observer frame

For algorithmic work, the extended frame is

$$
\mathcal{F}=(P_{\mathcal{F}},S_{\mathcal{F}},\Phi_{\mathcal{F}},N_{\mathcal{F}},U_{\mathcal{F}},\mathcal{D}_{\mathcal{F}},\Lambda_{\mathcal{F}}),
$$

where $U_{\mathcal{F}}$ is a diagnostic potential or anomaly functional and $\Lambda_{\mathcal{F}}$ is the frame parameter tuple.

At minimum,

$$
\Lambda_{\mathcal{F}}=(\lambda_{\mathrm{window}},\lambda_{\mathrm{decay}},\lambda_{\mathrm{aggregation}},\lambda_{\mathrm{normalization}},\lambda_{\mathrm{fallback}},\lambda_{\mathrm{seeds}},\lambda_{\mathrm{controls}}),
$$

where the entries specify the incident or estimation window, time decay, potential aggregation rule, affinity normalization convention, neighborhood fallback rule, random seeds, and control-suite configuration.

The projected telemetry is

$$
X_{\mathcal{F}}(t)=P_{\mathcal{F}}X(t).
$$

### Definition 8. Frame admissibility

A frame $\mathcal{F}$ is admissible for mesh $G_o(t)$ when:

1. $P_{\mathcal{F}}X(t)$ is defined for all nodes under study.
2. $S_{\mathcal{F}}(t)$ is finite and nonnegative on $V\times V$.
3. $\Phi_{\mathcal{F}}(t)$ is defined on every node required for inference.
4. $N_{\mathcal{F}}(v,t)$ is defined for every node $v\in V$ but may be empty.
5. Every $D\in\mathcal{D}_{\mathcal{F}}$ declares an empty-neighborhood fallback, such as self-loop, zero vector, global mean, skipped evaluation, or undefined-with-reporting.
6. $\mathcal{D}_{\mathcal{F}}$ can be evaluated on the constructed field under the declared fallback conventions.

The admissibility condition intentionally does not require every threshold neighborhood to be nonempty. Empty neighborhoods are a legitimate consequence of projection, thresholding, isolation, or missing telemetry.

### Definition 9. Frame refinement and frame restriction

A frame $\mathcal{F}'$ is a restriction of frame $\mathcal{F}$, written

$$
\mathcal{F}'\preceq \mathcal{F},
$$

when its projection factors through $\mathcal{F}$ by a measurable information-reducing map $Q$:

$$
P_{\mathcal{F}'}=Q\circ P_{\mathcal{F}}.
$$

When $\mathcal{F}'\preceq\mathcal{F}$, the restricted frame cannot distinguish at least some state distinctions available to the richer frame unless $Q$ is injective on the relevant image.

## 5. Affinity, charts, neighborhoods, and potentials

### Definition 10. Topological affinity

A topological affinity is a map

$$
S_{\mathrm{topo}}(t):V\times V\to\mathbb{R}_{\ge 0}
$$

constructed from $E(t)$ and $W(t)$. It may encode adjacency, graph distance, weighted reachability, diffusion proximity, path reliability, or dependency strength.

### Definition 11. Telemetry affinity

A telemetry affinity under frame $\mathcal{F}$ is a map

$$
S_{\mathrm{tel},\mathcal{F}}(t):V\times V\to\mathbb{R}_{\ge 0}
$$

constructed from $X_{\mathcal{F}}(t)$. It may encode correlation, lagged correlation, covariance, mutual information, predictive transfer, distance-kernel similarity, or learned similarity.

### Definition 12. Normalized blended observability affinity

Before blending, the topological and telemetry affinities must be normalized by a declared convention

$$
\bar{S}_{\mathrm{topo}}(t)=\operatorname{Norm}_{\Lambda}\big(S_{\mathrm{topo}}(t)\big),
$$

$$
\bar{S}_{\mathrm{tel},\mathcal{F}}(t)=\operatorname{Norm}_{\Lambda}\big(S_{\mathrm{tel},\mathcal{F}}(t)\big).
$$

The normalization may be row normalization, max scaling to $[0,1]$, symmetric degree normalization, or another explicitly declared rule. The same normalization family should be used across controls unless a control requires a different convention and reports it.

For $\alpha\in[0,1]$, the blended observability affinity is

$$
S_{\mathcal{F}}(t;\alpha)=\alpha \bar{S}_{\mathrm{topo}}(t)+(1-\alpha)\bar{S}_{\mathrm{tel},\mathcal{F}}(t).
$$

The convention above treats $\alpha$ as topological weight and $1-\alpha$ as telemetry weight. Without normalization, $\alpha$ is not interpretable.

### Definition 13. Chart

A chart is a map

$$
\Phi_{\mathcal{F}}(t):V\to\mathbb{R}^d
$$

constructed from $S_{\mathcal{F}}(t)$, $G(t)$, $X_{\mathcal{F}}(t)$, or a combination of them. Examples include identity/no-chart coordinates, PCA, Laplacian eigenmaps, diffusion maps, UMAP, or a learned embedding. The chart does not claim that the underlying system is literally a smooth manifold. It supplies a coordinate representation for local navigation and diagnostics.

Implementation shape:

$$
\Phi_{\mathcal{F}}(t)\in\mathbb{R}^{|V|\times d}.
$$

### Definition 14. Neighborhood rule

A neighborhood rule assigns each node $v$ a local comparison set:

$$
N_{\mathcal{F}}(v,t)\subseteq V.
$$

Common choices are:

$$
N_{\mathcal{F}}(v,t)=\operatorname{kNN}(\Phi_{\mathcal{F}}(v,t);k)
$$

or

$$
N_{\mathcal{F}}(v,t)=\{u\in V:S_{\mathcal{F}}(v,u,t)\ge \tau\}.
$$

A threshold rule may legitimately return $\varnothing$. A $k$-nearest-neighbor rule should state whether self-neighbors are excluded and how ties, isolated nodes, and missing chart coordinates are handled.

### Definition 15. Diagnostic potential

A diagnostic potential is a scalar field

$$
U_{\mathcal{F}}(t):V\to\mathbb{R}
$$

that assigns each node a frame-conditioned anomaly, strain, risk, surprise, error, loss, or pressure value. It may be derived from standardized telemetry, residuals, forecasts, probe outputs, incident labels, or learned scores. Its computation must cite the relevant elements of $\Lambda_{\mathcal{F}}$, including window, decay, aggregation, and normalization.

## 6. Mutual Observability Fields

### Definition 16. Mutual Observability Field, discrete form

Given an admissible observer frame $\mathcal{F}$ and mesh $G_o(t)$, define the pre-operator field core

$$
\operatorname{MOF}^{0}_{\mathcal{F}}(t)=\left(V,S_{\mathcal{F}}(t),\Phi_{\mathcal{F}}(t),N_{\mathcal{F}}(t),U_{\mathcal{F}}(t)\right).
$$

The evaluated diagnostic field dictionary is

$$
D_{\mathcal{F}}(t)=\{d_D(t):D\in\mathcal{D}_{\mathcal{F}},\ d_D(t)=D(\operatorname{MOF}^{0}_{\mathcal{F}}(t))\}.
$$

The discrete frame-conditioned Mutual Observability Field is

$$
\operatorname{MOF}_{\mathcal{F}}(t)=\left(V,S_{\mathcal{F}}(t),\Phi_{\mathcal{F}}(t),N_{\mathcal{F}}(t),U_{\mathcal{F}}(t),D_{\mathcal{F}}(t)\right).
$$

Here $\mathcal{D}_{\mathcal{F}}$ is the family of structural diagnostic operators and $D_{\mathcal{F}}(t)$ is the evaluated set of diagnostic fields. This distinction is part of the formal namespace.

The MOF is an operational object: the system as it becomes navigable to an observer under a specified sensing surface and representational geometry.

### Definition 17. Mutual Observability Field, relational limit form

Let $G=(V,E,W)$ be an observability graph. A Mutual Observability Field may also be described as the relational object induced by

$$
\Phi:G\mapsto \mathcal{M}_O,
$$

where $\mathcal{M}_O$ is an informational relational space whose geometry encodes adjacency, coupling strength, and projection structure.

No smoothness assumption is required. Differentiable or Riemannian language is a limit case, not a default empirical claim.

### Definition 18. Directional observability affinity

When inferability is measured directly, the directional observability from node $i$ to node $j$ under frame $\mathcal{F}$ is

$$
O^{\mathcal{F}}_{i\to j}(t) \in [0,1],
$$

where larger values mean that observations at $i$ reduce uncertainty about the state at $j$.

An information-theoretic version is

$$
O^{\mathcal{F}}_{i\to j}(t)=\frac{I(Z_j;Y_i\mid C=t,\mathcal{F})}{H(Z_j\mid C=t,\mathcal{F})+\epsilon},
$$

where $Y_i$ is the observation at $i$, $Z_j$ is the target state at $j$, $C$ is context, $I$ is mutual information, and $H$ is entropy.

An empirical decoder-gain version is

$$
\widehat{O}^{\mathcal{F}}_{i\to j}=\operatorname{clip}_{[0,1]}\left(1-\frac{\mathcal{L}\left(q_{i\to j}(Y_i),Z_j\right)}{\mathcal{L}\left(q_{0\to j}(C),Z_j\right)+\epsilon}\right),
$$

where $q_{i\to j}$ predicts $Z_j$ from $Y_i$ and $q_{0\to j}$ is a context-only baseline. The unclipped loss gain may also be reported for diagnostics, but the bounded observability affinity uses the clipped score.

### Definition 19. Symmetric mutual observability

Directional observability is generally asymmetric. Define symmetric mutual observability by harmonic symmetrization:

$$
M^{\mathcal{F}}_{ij}(t)=
\begin{cases}
0, & O^{\mathcal{F}}_{i\to j}(t)=0\ \text{or}\ O^{\mathcal{F}}_{j\to i}(t)=0,\\[6pt]
\dfrac{2O^{\mathcal{F}}_{i\to j}(t)O^{\mathcal{F}}_{j\to i}(t)}{O^{\mathcal{F}}_{i\to j}(t)+O^{\mathcal{F}}_{j\to i}(t)+\epsilon}, & \text{otherwise.}
\end{cases}
$$

This penalizes one-way inferability. Two loci are mutually observable only when each substantially constrains the other.

### Definition 20. Observability distance

For any $M^{\mathcal{F}}_{ij}(t)\in[0,1]$, define an observability distance

$$
d^{\mathcal{F}}_{ij}(t)=-\log\left(M^{\mathcal{F}}_{ij}(t)+\epsilon\right).
$$

High mutual observability implies short distance. Low mutual observability implies long distance. If $M^{\mathcal{F}}_{ij}(t)=0$, the distance is finite only because of the stabilizer $\epsilon$ and should be interpreted as effectively disconnected at the numerical resolution being used.

## 7. Perceptual shadows and projection distortion

### Definition 21. Perceptual shadow

A perceptual shadow is a frame-restriction transformation

$$
\mathsf{Shadow}_{\mathcal{F}\to\mathcal{F}'}:\operatorname{MOF}_{\mathcal{F}}(t)\to \operatorname{MOF}_{\mathcal{F}'}(t),\quad \mathcal{F}'\preceq\mathcal{F}.
$$

The shadow is not merely less information. It is the distortion of local navigational guidance caused by projection, compression, deletion, delay, aggregation, or restricted cross-correlation.

### Definition 22. Distinguishability collapse

The distinguishability-collapse functional maps a frame pair to a set of erased latent distinctions:

$$
\mathsf{Collapse}(\mathcal{F},\mathcal{F}')=\mathcal{C}_{\mathcal{F}\to\mathcal{F}'}\subseteq \mathcal{M}^2,
$$

where

$$
\mathcal{C}_{\mathcal{F}\to\mathcal{F}'}=\{(x,x')\in\mathcal{M}^2:P_{\mathcal{F}}x\neq P_{\mathcal{F}}x'\ \mathrm{and}\ P_{\mathcal{F}'}x=P_{\mathcal{F}'}x'\}.
$$

This set contains latent distinctions available to the richer frame but erased by the constrained frame.

### Definition 23. Field distortion functional

The field distortion functional is a map

$$
\delta_{\mathrm{MOF}}:\operatorname{MOF}_{\mathcal{F}}(t)\times\operatorname{MOF}_{\mathcal{F}'}(t)\times\mathcal{A}\to\mathbb{R}_{\ge 0},
$$

where $\mathcal{A}$ is the space of admissible alignment maps. Let $A_{\mathcal{F}\to\mathcal{F}'}$ be an alignment map that places quantities from the two frames into a common comparison space. Then

$$
\delta_{\mathrm{MOF}}(t;\mathcal{F},\mathcal{F}')=d_{\mathrm{field}}\left(A_{\mathcal{F}\to\mathcal{F}'}\operatorname{MOF}_{\mathcal{F}}(t),\operatorname{MOF}_{\mathcal{F}'}(t)\right),
$$

where $d_{\mathrm{field}}$ may combine affinity distortion, neighborhood distortion, chart distortion, potential distortion, and diagnostic-field distortion.

Typical components are:

$$
\delta_S=\frac{\|A S_{\mathcal{F}}-S_{\mathcal{F}'}\|_F}{\|A S_{\mathcal{F}}\|_F+\epsilon},
$$

$$
\delta_N=1-\frac{1}{|V|}\sum_{v\in V}\frac{|A N_{\mathcal{F}}(v)\cap N_{\mathcal{F}'}(v)|}{|A N_{\mathcal{F}}(v)\cup N_{\mathcal{F}'}(v)|+\epsilon},
$$

and

$$
\delta_D=1-\frac{1}{|V|}\sum_{v\in V}\cos\left(A D_{\mathcal{F}}(v),D_{\mathcal{F}'}(v)\right).
$$

### Definition 24. Local guidance inconsistency

Local guidance inconsistency is a partial map

$$
I_{\mathcal{F}}:\operatorname{MOF}_{\mathcal{F}}(t)\to\mathbb{R}_{\ge0}^{|V|}\cup\{\bot\}^{|V|}.
$$

If $D_{\mathcal{F}}(v,t)$ is a vector-valued guidance field and $N_{\mathcal{F}}(v,t)\neq\varnothing$, then

$$
I_{\mathcal{F}}(v,t)=\frac{1}{|N_{\mathcal{F}}(v,t)|}\sum_{u\in N_{\mathcal{F}}(v,t)}\left(1-\cos\angle(D_{\mathcal{F}}(v,t),D_{\mathcal{F}}(u,t))\right).
$$

If $N_{\mathcal{F}}(v,t)=\varnothing$, then $I_{\mathcal{F}}(v,t)$ is computed using the operator fallback specified in $\Lambda_{\mathcal{F}}$, or reported as $\bot$ if no fallback is scientifically valid.

High finite $I_{\mathcal{F}}$ indicates local disagreement among neighboring guidance directions. Operationally, this corresponds to turbulence, unstable investigative trajectories, or local narrative divergence.

## 8. Structural diagnostic operators

### Definition 25. Structural diagnostic operator

A structural diagnostic operator is a map

$$
D:\operatorname{MOF}^{0}_{\mathcal{F}}(t)\to \mathbb{R}^{|V|}\ \text{or}\ \mathbb{R}^{|V|\times d_D}.
$$

The family of available operators is $\mathcal{D}_{\mathcal{F}}$. The evaluated dictionary is $D_{\mathcal{F}}(t)$, as defined in Definition 16.

Structural operators do not define the MOF. They act on the pre-operator MOF core and produce diagnostic fields, scores, flows, divergences, basin assignments, or root-likelihood scores over nodes.

### Example 1. Backward diffusion score

Let $P_{\mathcal{F}}$ be a row-normalized transition matrix derived from $S_{\mathcal{F}}$ under a declared edge orientation. Given potential $U_{\mathcal{F}}$, a backward diffusion root score may be computed by

$$
r_{\mathrm{bd}}=(I-\beta P_{\mathcal{F}}^\top)^{-1}U_{\mathcal{F}},\quad 0<\beta<1,
$$

or iteratively by

$$
r^{(k+1)}=U_{\mathcal{F}}+\beta P_{\mathcal{F}}^\top r^{(k)}.
$$

The orientation convention for $P_{\mathcal{F}}$ must be reported. If edges are stored as source-to-target dependencies, the implementation must state whether $P_{\mathcal{F}}^\top$ propagates diagnostic mass upstream, downstream, or along an explicitly reversed graph.

### Example 2. Lead-lag flow score

Given lag $\tau>0$, a lead-lag score may be expressed as

$$
r_{\mathrm{ll}}(v,t)=\sum_{u\in V}S_{\mathcal{F}}(u,v,t)\left[U_{\mathcal{F}}(u,t-\tau)-U_{\mathcal{F}}(v,t)\right].
$$

This score assigns weight to upstream or earlier potential shifts that plausibly precede current strain.

### Example 3. Chart divergence score

If $D_{\mathcal{F}}$ is a vector field in chart coordinates, a local graph divergence proxy is

$$
\operatorname{div}_{\mathcal{F}}D(v,t)=\sum_{u\in N_{\mathcal{F}}(v,t)}S_{\mathcal{F}}(v,u,t)\left\langle D_{\mathcal{F}}(u,t)-D_{\mathcal{F}}(v,t),\frac{\Phi_{\mathcal{F}}(u,t)-\Phi_{\mathcal{F}}(v,t)}{\|\Phi_{\mathcal{F}}(u,t)-\Phi_{\mathcal{F}}(v,t)\|+\epsilon}\right\rangle.
$$

This is a discrete proxy, not a claim of continuous Riemannian curvature.

### Definition 26. Structural score and ranking

Let $\mathcal{R}$ be a scoring functional combining one or more operator outputs. The structural score for node $v$ is

$$
\sigma_{\mathcal{F}}(v,t)=\mathcal{R}\left(D_{\mathcal{F}}(v,t),U_{\mathcal{F}}(v,t),S_{\mathcal{F}}(t),N_{\mathcal{F}}(v,t),\Lambda_{\mathcal{F}}\right).
$$

The induced root ranking is

$$
\widehat{r}_{\mathcal{F}}(t)=\operatorname{argsort}_{v\in V}\left(-\sigma_{\mathcal{F}}(v,t)\right).
$$

Nodes with higher score are ranked as more likely structural causes, roots, or explanatory candidates.

## 9. The Structural Observability Algorithm

### Definition 27. Structural Observability Algorithm

The **Structural Observability Algorithm** is the frame-indexed procedure

$$
\mathsf{SOA}_{\mathcal{F},\Theta}:G_o(t)\mapsto\left(\texttt{MOFRecord},\texttt{RankingRecord},\texttt{CalibrationRecord},\texttt{ShadowRecord}\right),
$$

where:

- `MOFRecord` contains $\widehat{\operatorname{MOF}}_{\mathcal{F}}(t)$ and its frame metadata.
- `RankingRecord` contains candidate scores, root ranking, top-$k$ lists, and known-root evaluation fields when labels are available.
- `CalibrationRecord` contains $M_{\mathrm{SO}}$, canonical controls, $R_{\mathrm{obs}}$, $\Delta_{\mathrm{obs}}$, $\Delta_{\mathrm{abs}}$, and gate outcomes.
- `ShadowRecord` contains frame-pair distortion measures, blind-set summaries, guidance inconsistency, and the alignment map $A_{\mathcal{F}\to\mathcal{F}'}$ when a restricted-frame comparison is performed.

The former symbolic objects $\widehat{B}_{\mathcal{F}}(t)$ and $\widehat{C}_{\mathcal{F}}$ are implementation fields inside `ShadowRecord` and `CalibrationRecord`, respectively.

$\Theta$ denotes algorithmic parameters such as $\alpha$, neighborhood size, chart type, diffusion weight, lag window, control suite, calibration metric, random seeds, and configuration hash.

### Algorithm 1. Structural Observability Algorithm

**Input:** observability mesh $G_o(t)=(V,E(t),W(t),X(t))$, observer frame $\mathcal{F}$, affinity weight $\alpha$, diagnostic operator family $\mathcal{D}_{\mathcal{F}}$, control suite $\mathcal{C}$, calibration metric $M$, and algorithm parameters $\Theta$.

**Output:** `MOFRecord`, `RankingRecord`, `CalibrationRecord`, and `ShadowRecord`.

1. Project observable state:

   $$
   X_{\mathcal{F}}(t)=P_{\mathcal{F}}X(t).
   $$

2. Construct topological affinity:

   $$
   S_{\mathrm{topo}}(t)=\operatorname{TopoAffinity}(E(t),W(t)).
   $$

3. Construct telemetry affinity:

   $$
   S_{\mathrm{tel},\mathcal{F}}(t)=\operatorname{TelAffinity}(X_{\mathcal{F}}(t)).
   $$

4. Normalize affinities using the declared rule in $\Lambda_{\mathcal{F}}$:

   $$
   \bar{S}_{\mathrm{topo}}(t)=\operatorname{Norm}_{\Lambda}(S_{\mathrm{topo}}(t)),\quad
   \bar{S}_{\mathrm{tel},\mathcal{F}}(t)=\operatorname{Norm}_{\Lambda}(S_{\mathrm{tel},\mathcal{F}}(t)).
   $$

5. Blend affinities:

   $$
   S_{\mathcal{F}}(t;\alpha)=\alpha \bar{S}_{\mathrm{topo}}(t)+(1-\alpha)\bar{S}_{\mathrm{tel},\mathcal{F}}(t).
   $$

6. Construct the chart:

   $$
   \Phi_{\mathcal{F}}(t)=\operatorname{Chart}(S_{\mathcal{F}}(t),X_{\mathcal{F}}(t),G(t)).
   $$

7. Construct neighborhoods:

   $$
   N_{\mathcal{F}}(v,t)=\operatorname{Neighborhood}(v;S_{\mathcal{F}}(t),\Phi_{\mathcal{F}}(t),\Lambda_{\mathcal{F}}).
   $$

8. Estimate diagnostic potential:

   $$
   U_{\mathcal{F}}(v,t)=\operatorname{Potential}(X_{\mathcal{F}}(v,t),\Lambda_{\mathcal{F}}).
   $$

9. Construct the pre-operator MOF core:

   $$
   \operatorname{MOF}^{0}_{\mathcal{F}}(t)=\left(V,S_{\mathcal{F}}(t),\Phi_{\mathcal{F}}(t),N_{\mathcal{F}}(t),U_{\mathcal{F}}(t)\right).
   $$

10. Apply each structural diagnostic operator:

    $$
    D_{\mathcal{F}}(t)=\{d_D(t):D\in\mathcal{D}_{\mathcal{F}},\ d_D(t)=D(\operatorname{MOF}^{0}_{\mathcal{F}}(t))\}.
    $$

11. Construct the Mutual Observability Field:

    $$
    \widehat{\operatorname{MOF}}_{\mathcal{F}}(t)=\left(V,S_{\mathcal{F}}(t),\Phi_{\mathcal{F}}(t),N_{\mathcal{F}}(t),U_{\mathcal{F}}(t),D_{\mathcal{F}}(t)\right).
    $$

12. Rank candidate roots:

    $$
    \widehat{r}_{\mathcal{F}}(t)=\operatorname{argsort}_{v\in V}(-\sigma_{\mathcal{F}}(v,t)).
    $$

13. Evaluate the canonical controls. Compute

    $$
    M_{\mathrm{SO}},M_{\mathrm{rand}},M_{\mathrm{degree}},M_{\mathrm{shufA}},M_{\mathrm{shufT}},M_{\mathrm{time}},M_{\mathrm{tel}},M_{\mathrm{best1}}
    $$

    where applicable. If a topology-only baseline is configured, report $M_{\mathrm{topo}}$ as an optional extension, not as part of the canonical tuple.

14. Compute telemetry-calibrated recovery when the denominator is valid:

    $$
    R_{\mathrm{obs}}=\frac{M_{\mathrm{SO}}-M_{\mathrm{rand}}}{M_{\mathrm{tel}}-M_{\mathrm{rand}}},\quad \Delta_{\mathrm{obs}}=1-R_{\mathrm{obs}},
    $$

    only when $M_{\mathrm{tel}}>M_{\mathrm{rand}}$. Otherwise set $R_{\mathrm{obs}}=\bot$, set $\Delta_{\mathrm{obs}}=\bot$, and report absolute lift

    $$
    \Delta_{\mathrm{abs}}=M_{\mathrm{SO}}-M_{\mathrm{rand}}.
    $$

15. If a richer or constrained comparison frame is available, compute the shadow diagnostics using $A_{\mathcal{F}\to\mathcal{F}'}$.

16. Return `MOFRecord`, `RankingRecord`, `CalibrationRecord`, and `ShadowRecord`.

## 10. Calibration and evidence gates

### Definition 28. Mean reciprocal rank

For $Q$ root-localization trials with true root $r_q$ and predicted rank $\operatorname{rank}_q(r_q)$, mean reciprocal rank is

$$
\operatorname{MRR}=\frac{1}{Q}\sum_{q=1}^Q\frac{1}{\operatorname{rank}_q(r_q)}.
$$

### Definition 29. Telemetry-calibrated observability recovery

Let $M_{\mathrm{SO}}$ be the structural-operator score, $M_{\mathrm{tel}}$ the telemetry-only reference score, and $M_{\mathrm{rand}}$ the random-rank null score.

When $M_{\mathrm{tel}}>M_{\mathrm{rand}}$, define

$$
R_{\mathrm{obs}}=\frac{M_{\mathrm{SO}}-M_{\mathrm{rand}}}{M_{\mathrm{tel}}-M_{\mathrm{rand}}}
$$

and

$$
\Delta_{\mathrm{obs}}=1-R_{\mathrm{obs}}.
$$

When $M_{\mathrm{tel}}\le M_{\mathrm{rand}}$, the normalized recovery is undefined:

$$
R_{\mathrm{obs}}=\bot,\quad \Delta_{\mathrm{obs}}=\bot.
$$

In that case, report absolute lift over random:

$$
\Delta_{\mathrm{abs}}=M_{\mathrm{SO}}-M_{\mathrm{rand}}.
$$

Interpretation when $M_{\mathrm{tel}}>M_{\mathrm{rand}}$:

- $R_{\mathrm{obs}}=0$: no structural signal recovered above random rank.
- $0<R_{\mathrm{obs}}<1$: non-null structural signal recovered, but below telemetry reference.
- $R_{\mathrm{obs}}=1$: structural operator matches telemetry-only reference.
- $R_{\mathrm{obs}}>1$: structural operator exceeds the telemetry-only reference for that slice.
- $\Delta_{\mathrm{obs}}$ is a residual gap to the telemetry reference, not a falsification criterion.

### Definition 30. Canonical control report

A canonical control report is a tuple

$$
\widehat{C}_{\mathcal{F}}=(M_{\mathrm{SO}},M_{\mathrm{rand}},M_{\mathrm{degree}},M_{\mathrm{shufA}},M_{\mathrm{shufT}},M_{\mathrm{time}},M_{\mathrm{tel}},M_{\mathrm{best1}},\Gamma),
$$

where:

- $M_{\mathrm{SO}}$ is the structural-operator metric.
- $M_{\mathrm{rand}}$ is the random-rank null.
- $M_{\mathrm{degree}}$ is the degree-rank control.
- $M_{\mathrm{shufA}}$ is the shuffled-anomaly control.
- $M_{\mathrm{shufT}}$ is the shuffled-telemetry control.
- $M_{\mathrm{time}}$ is the time-permuted telemetry control.
- $M_{\mathrm{tel}}$ is the telemetry-only reference.
- $M_{\mathrm{best1}}$ is the best single-channel baseline.
- $\Gamma$ records pass/fail gates, configuration metadata, seed list, control-suite hash, and optional extensions such as $M_{\mathrm{topo}}$.

A strict gate may be defined by

$$
\Gamma_{\mathrm{strict}}=\mathbf{1}\left[M_{\mathrm{SO}}>\max\{M_{\mathrm{rand}},M_{\mathrm{degree}},M_{\mathrm{shufA}},M_{\mathrm{shufT}},M_{\mathrm{time}},M_{\mathrm{best1}}\}\ \land\ \operatorname{rank}(r^*)\le k\right].
$$

The strict gate is intentionally stronger than projected-shadow detectability. It should not be conflated with the existence of a non-null signal.

## 11. Structural Observability: formal role

### Definition 31. Structural observability

A system is structurally observable under frame $\mathcal{F}$ for task $\mathcal{T}$, metric $M$, and control suite $\mathcal{C}$ when the field constructed by $\mathsf{SOA}_{\mathcal{F}}$ preserves task-relevant structure above a specified control threshold.

Formally, let $M_{\mathrm{SO}}(\mathcal{T},\mathcal{F})$ be the task score of the SOA-derived structural operator. For threshold $\eta$, structural observability holds when

$$
M_{\mathrm{SO}}(\mathcal{T},\mathcal{F})-M_c(\mathcal{T},\mathcal{F})>\eta
$$

for the relevant controls $c\in\mathcal{C}$.

A weaker detectability criterion is

$$
R_{\mathrm{obs}}(\mathcal{T},\mathcal{F})>0
$$

when $R_{\mathrm{obs}}$ is defined; otherwise use $\Delta_{\mathrm{abs}}>0$ as an unnormalized detectability indicator.

A stronger operational-superiority criterion requires structural performance to exceed the chosen telemetry or best-channel references. These are distinct claims and must be reported separately.

### Definition 32. Bounded navigability

Let $\widehat{x}_t$ be the inferred state under frame $\mathcal{F}$ and let

$$
D_t=d_{\mathcal{M}}(x_t,\widehat{x}_t)
$$

be inference drift. Let $C(\mathcal{F})$ be observability cost:

$$
C(\mathcal{F})=C_{\mathrm{energy}}+C_{\mathrm{compute}}+C_{\mathrm{coordination}}.
$$

The system is boundedly navigable under $\mathcal{F}$ when $D_t$ remains bounded under bounded $C(\mathcal{F})$ and bounded distortion of the constructed field.

## 12. Neural-system specialization

This section states a neural specialization. It is a formal extension, not an empirical claim about the current service-mesh experiment.

### Definition 33. Neural observability substrate

A neural system is represented as

$$
\mathcal{N}_{\theta}=(\mathcal{X},\mathcal{Y},\mathcal{S},\mathcal{U},z,F_{\theta}),
$$

where:

- $\mathcal{X}$ is the input space.
- $\mathcal{Y}$ is the output space.
- $\mathcal{S}=\{s_1,\ldots,s_m\}$ is a set of internal sites, such as layers, heads, features, neurons, token positions, residual stream locations, probes, or circuits.
- $\mathcal{U}$ is an intervention space.
- $z_i(x,u,c)=h_{s_i}(x,u,c)$ is the hidden state at site $s_i$ under input $x$, intervention $u$, and context $c$.
- $F_{\theta}$ is the model mapping inputs and interventions to outputs.

### Definition 34. Neural observer

A neural observer is a measurement channel

$$
o_k:\mathcal{Z}\times\mathcal{C}\to\mathcal{M}_k,
$$

with measurement

$$
y_k=o_k(z,c)+\eta_k.
$$

Examples include activation reads, gradient reads, logits, probe outputs, causal patching effects, logit-lens projections, attention patterns, sparse autoencoder features, or intervention responses.

### Definition 35. Neural Mutual Observability Field

For neural sites $s_i,s_j\in\mathcal{S}$, define directional observability by

$$
O_{i\to j}(c)=\frac{I(Z_j;Y_i\mid C=c)}{H(Z_j\mid C=c)+\epsilon}
$$

or empirically by

$$
\widehat{O}_{i\to j}=\operatorname{clip}_{[0,1]}\left(1-\frac{\mathcal{L}(q_{i\to j}(Y_i),Z_j)}{\mathcal{L}(q_{0\to j}(C),Z_j)+\epsilon}\right).
$$

Define mutual observability by

$$
\mathcal{M}_{ij}(c)=
\begin{cases}
0, & O_{i\to j}(c)=0\ \text{or}\ O_{j\to i}(c)=0,\\[6pt]
\dfrac{2O_{i\to j}(c)O_{j\to i}(c)}{O_{i\to j}(c)+O_{j\to i}(c)+\epsilon}, & \text{otherwise.}
\end{cases}
$$

The neural Mutual Observability Field is

$$
\operatorname{NMOF}_{\mathcal{F}}(c)=(\mathcal{S},\mathcal{M}_{\mathcal{F}}(c),\Phi_{\mathcal{F}}(c),N_{\mathcal{F}}(c),U_{\mathcal{F}}(c),D_{\mathcal{F}}(c)).
$$

### Definition 36. Causal neural observability

A causal directional observability score from site $i$ to site $j$ is

$$
C_{i\to j}=\mathbb{E}_{x,x'}\left[\left\|o_j(F_{\theta}(x;z_i\leftarrow z_i'))-o_j(F_{\theta}(x))\right\|^2\right].
$$

A causal mutual observability score is

$$
M^{\mathrm{causal}}_{ij}=
\begin{cases}
0, & C_{i\to j}=0\ \text{or}\ C_{j\to i}=0,\\[6pt]
\dfrac{2C_{i\to j}C_{j\to i}}{C_{i\to j}+C_{j\to i}+\epsilon}, & \text{otherwise.}
\end{cases}
$$

The statistical MOF asks whether one site makes another inferable. The causal MOF asks whether intervening on one site changes another.

## 13. Neural Tomology and Neural Tomography

### Definition 37. Neural scan family

Let $\rho$ denote a latent neural object, such as a representational manifold, feature graph, causal influence field, metric tensor, circuit structure, activation density, or concept-flow field. A scan family is

$$
\mathcal{T}=\{\mathcal{T}_a\}_{a\in A},
$$

where each scan produces a partial observation

$$
y_a=\mathcal{T}_a[\rho]+\eta_a.
$$

Scans may include activation probes, layer slices, token slices, feature projections, intervention responses, gradient reads, patching effects, attention patterns, or output constraints.

### Definition 38. Neural Tomology

**Neural Tomology** is the theory of identifiability, gauge equivalence, blind spaces, and admissible reconstruction under neural scan families.

Two latent neural objects are tomologically equivalent under scan family $A$ when

$$
\rho\sim_A\rho'\quad \Longleftrightarrow \quad \mathcal{T}_a[\rho]=\mathcal{T}_a[\rho']\ \ \forall a\in A.
$$

The tomological blind space at $\rho$ is

$$
\mathcal{N}_A(\rho)=\bigcap_{a\in A}\ker D\mathcal{T}_a(\rho).
$$

Neural tomology determines what can be known from a scan family before attempting reconstruction.

### Definition 39. Neural Tomography

**Neural Tomography** is the algorithmic inverse problem of reconstructing a latent neural object from partial neural scans:

$$
\widehat{\rho}=\arg\min_{\rho}\sum_{a\in A}\left\|\mathcal{T}_a[\rho]-y_a\right\|^2_{\Sigma_a^{-1}}+\lambda R(\rho),
$$

where $R(\rho)$ is a regularizer encoding smoothness, sparsity, graph consistency, causal consistency, metric consistency, or gauge-fixing constraints.

### Definition 40. Active neural tomography

Given posterior covariance $\Sigma_{\rho}$ and candidate scan $a$ with local information matrix

$$
G_a=J_a^\top \Sigma_a^{-1}J_a,
$$

an active scan policy selects

$$
a^*=\arg\max_{a\in\mathcal{A}}\left[\log\det(\Sigma_{\rho}^{-1}+G_a)-\operatorname{cost}(a)\right].
$$

This chooses the next scan by expected uncertainty reduction per cost.

## 14. Relationship among the terms

The terms should be used as follows:

**Structural Observability.** The theory and criterion: what structure remains inferable, navigable, or diagnosable under an observer frame.

**Mutual Observability Field.** The constructed field object:

$$
\operatorname{MOF}_{\mathcal{F}}(t)=\left(V,S_{\mathcal{F}},\Phi_{\mathcal{F}},N_{\mathcal{F}},U_{\mathcal{F}},D_{\mathcal{F}}\right).
$$

**Structural Observability Algorithm.** The construction and evaluation procedure:

$$
G_o(t)\xrightarrow{\mathsf{SOA}_{\mathcal{F},\Theta}}(\texttt{MOFRecord},\texttt{RankingRecord},\texttt{CalibrationRecord},\texttt{ShadowRecord}).
$$

**Structural operator.** A component scoring rule $D\in\mathcal{D}_{\mathcal{F}}$ inside SOA. It is not identical to SOA and not identical to the MOF.

**Perceptual shadow.** The frame-induced distortion:

$$
\operatorname{MOF}_{\mathcal{F}}(t)\to \operatorname{MOF}_{\mathcal{F}'}(t),\quad \mathcal{F}'\preceq\mathcal{F}.
$$

**Neural Tomology.** The theory of what neural scan families can identify.

**Neural Tomography.** The inverse algorithm that reconstructs latent neural objects from scans.

## 15. Implementation contract

A minimal implementation of SOA should produce the following artifacts.

### Input artifacts

```text
MeshRecord:
    time_index: scalar or timestamp
    nodes: array[str] with shape |V|
    directed_edges: array[tuple[source,target]]
    edge_weights: array[float] with shape |E|
    telemetry_matrix: array[float] with shape T x |V| x d_tel
    metadata: object

FrameRecord:
    projection_spec: object
    topology_affinity_spec: object
    telemetry_affinity_spec: object
    normalization_spec: object
    alpha: float in [0,1]
    chart_spec: object
    neighborhood_spec: object
    potential_spec: object containing window, decay, aggregation, and normalization
    operator_family: array[object]
    controls: array[string]
    fallback_policy: object
    epsilon: positive float
    seeds: array[int]
    config_hash: string
```

### Output artifacts

```text
MOFRecord:
    nodes: array[str] with shape |V|
    S_frame: array[float] with shape |V| x |V|
    chart_coordinates: array[float] with shape |V| x d
    neighborhoods: dict[node_id -> array[node_id]]
    diagnostic_potential: array[float] with shape |V|
    diagnostic_fields: dict[operator_name -> array]
    frame_metadata: object

RankingRecord:
    candidate_scores: dict[node_id -> float]
    candidate_ranks: dict[node_id -> int]
    top_k: array[node_id]
    true_root_if_known: node_id or null
    reciprocal_rank_if_known: float or null

CalibrationRecord:
    M_SO: float
    M_rand: float
    M_degree: float
    M_shufA: float
    M_shufT: float
    M_time: float
    M_tel: float
    M_best1: float
    M_topo: optional float
    R_obs: float or null
    Delta_obs: float or null
    Delta_abs: float
    denominator_valid: boolean
    gate_results: object
    control_config_hash: string
    seeds: array[int]

ShadowRecord:
    source_frame: string or object
    restricted_frame: string or object
    alignment_map: object
    affinity_distortion: float or null
    neighborhood_distortion: float or null
    diagnostic_field_distortion: float or null
    guidance_inconsistency: dict[node_id -> float or null]
    blind_set_summary: object
```

### JSON Schema stub: FrameRecord

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://structural-observability.local/schema/frame-record.v0.2.json",
  "title": "FrameRecord",
  "type": "object",
  "required": [
    "projection_spec",
    "topology_affinity_spec",
    "telemetry_affinity_spec",
    "normalization_spec",
    "alpha",
    "chart_spec",
    "neighborhood_spec",
    "potential_spec",
    "operator_family",
    "controls",
    "fallback_policy",
    "epsilon",
    "seeds",
    "config_hash"
  ],
  "properties": {
    "projection_spec": {"type": "object"},
    "topology_affinity_spec": {"type": "object"},
    "telemetry_affinity_spec": {"type": "object"},
    "normalization_spec": {
      "type": "object",
      "required": ["method"],
      "properties": {
        "method": {
          "type": "string",
          "enum": ["row_normalized", "max_scaled", "symmetric_degree", "custom"]
        },
        "range": {"type": "array", "items": {"type": "number"}, "minItems": 2, "maxItems": 2},
        "custom_description": {"type": "string"}
      },
      "additionalProperties": true
    },
    "alpha": {"type": "number", "minimum": 0, "maximum": 1},
    "chart_spec": {
      "type": "object",
      "required": ["method"],
      "properties": {
        "method": {"type": "string"},
        "dimension": {"type": "integer", "minimum": 0},
        "random_state": {"type": ["integer", "null"]}
      },
      "additionalProperties": true
    },
    "neighborhood_spec": {
      "type": "object",
      "required": ["method"],
      "properties": {
        "method": {"type": "string", "enum": ["knn", "threshold", "graph", "custom"]},
        "k": {"type": ["integer", "null"], "minimum": 0},
        "threshold": {"type": ["number", "null"]},
        "include_self": {"type": "boolean"},
        "tie_policy": {"type": "string"}
      },
      "additionalProperties": true
    },
    "potential_spec": {
      "type": "object",
      "required": ["window", "decay", "aggregation"],
      "properties": {
        "window": {"type": ["string", "object", "array"]},
        "decay": {"type": ["string", "number", "object"]},
        "aggregation": {"type": "string"},
        "normalization": {"type": ["string", "object"]}
      },
      "additionalProperties": true
    },
    "operator_family": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["name", "kind"],
        "properties": {
          "name": {"type": "string"},
          "kind": {"type": "string"},
          "parameters": {"type": "object"}
        },
        "additionalProperties": true
      }
    },
    "controls": {"type": "array", "items": {"type": "string"}},
    "fallback_policy": {
      "type": "object",
      "properties": {
        "empty_neighborhood": {
          "type": "string",
          "enum": ["self_loop", "zero_vector", "global_mean", "skip", "undefined"]
        },
        "zero_row_affinity": {
          "type": "string",
          "enum": ["self_loop", "uniform", "zero", "drop"]
        }
      },
      "additionalProperties": true
    },
    "epsilon": {"type": "number", "exclusiveMinimum": 0},
    "seeds": {"type": "array", "items": {"type": "integer"}},
    "config_hash": {"type": "string"}
  },
  "additionalProperties": true
}
```

### JSON Schema stub: MOFRecord

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://structural-observability.local/schema/mof-record.v0.2.json",
  "title": "MOFRecord",
  "type": "object",
  "required": [
    "nodes",
    "S_frame",
    "chart_coordinates",
    "neighborhoods",
    "diagnostic_potential",
    "diagnostic_fields",
    "frame_metadata"
  ],
  "properties": {
    "nodes": {"type": "array", "items": {"type": "string"}, "minItems": 1},
    "S_frame": {
      "description": "Frame-conditioned affinity matrix with shape |V| x |V|.",
      "type": "array",
      "items": {"type": "array", "items": {"type": "number"}}
    },
    "chart_coordinates": {
      "description": "Chart coordinates with shape |V| x d. Use [] or null rows only if chart_spec explicitly permits missing coordinates.",
      "type": "array",
      "items": {"type": "array", "items": {"type": "number"}}
    },
    "neighborhoods": {
      "description": "Dictionary keyed by node id; each value is an array of node ids. Empty arrays are allowed.",
      "type": "object",
      "additionalProperties": {"type": "array", "items": {"type": "string"}}
    },
    "diagnostic_potential": {
      "description": "Scalar potential with shape |V|.",
      "type": "array",
      "items": {"type": "number"}
    },
    "diagnostic_fields": {
      "description": "Dictionary keyed by operator name. Each value stores the evaluated field, score vector, or vector field for that operator.",
      "type": "object",
      "additionalProperties": {
        "type": ["array", "object", "number", "null"]
      }
    },
    "frame_metadata": {
      "type": "object",
      "required": ["frame_id", "alpha", "normalization_spec", "neighborhood_spec", "operator_family", "epsilon", "config_hash"],
      "properties": {
        "frame_id": {"type": "string"},
        "alpha": {"type": "number", "minimum": 0, "maximum": 1},
        "normalization_spec": {"type": "object"},
        "chart_spec": {"type": "object"},
        "neighborhood_spec": {"type": "object"},
        "potential_spec": {"type": "object"},
        "operator_family": {"type": "array"},
        "fallback_policy": {"type": "object"},
        "epsilon": {"type": "number", "exclusiveMinimum": 0},
        "seeds": {"type": "array", "items": {"type": "integer"}},
        "config_hash": {"type": "string"}
      },
      "additionalProperties": true
    }
  },
  "additionalProperties": true
}
```

### Validation requirements

A result should not be reported without:

1. Full frame metadata.
2. Full affinity convention, including the meaning of $\alpha$.
3. Affinity normalization convention and zero-row fallback.
4. Chart specification and chart-control condition if chart geometry is discussed.
5. Neighborhood rule, empty-neighborhood fallback, and self-neighbor convention.
6. Potential specification, including window, decay, aggregation, and normalization.
7. Null and shuffled controls appropriate to the claim.
8. Telemetry-calibrated recovery when telemetry-only reference is available and the denominator is valid.
9. Absolute lift $\Delta_{\mathrm{abs}}$ when the telemetry-calibrated denominator is invalid.
10. Random seeds and seed-sweep coverage where stochastic charts, generators, or controls are used.
11. Control configuration hash.
12. Alignment map $A_{\mathcal{F}\to\mathcal{F}'}$ for frame-to-frame shadow comparisons.
13. Explicit distinction between projected-shadow detectability and operational superiority.
14. Separate reporting for easy structural slices and harder partial-observability slices.

## 16. Minimal worked example

This example is intentionally small. It is not an empirical result. Its purpose is to expose orientation, empty-neighborhood, and calibration edge cases.

Let

$$
V=\{v_1,v_2,v_3\}
$$

with directed chain

$$
v_1\to v_2\to v_3.
$$

Assume $\alpha=0.5$, $\epsilon=10^{-9}$, and a one-dimensional projected telemetry channel. Let row-normalized topological affinity, using a self-loop fallback for the sink row, be

$$
\bar{S}_{\mathrm{topo}}=
\begin{bmatrix}
0 & 1 & 0\\
0 & 0 & 1\\
0 & 0 & 1
\end{bmatrix}.
$$

Let the row-normalized telemetry affinity be

$$
\bar{S}_{\mathrm{tel}}=
\begin{bmatrix}
0 & 0.7 & 0.3\\
0.4 & 0 & 0.6\\
0.2 & 0.8 & 0
\end{bmatrix}.
$$

The blended affinity is

$$
S_{\mathcal{F}}(0.5)=0.5\bar{S}_{\mathrm{topo}}+0.5\bar{S}_{\mathrm{tel}}
=
\begin{bmatrix}
0 & 0.85 & 0.15\\
0.20 & 0 & 0.80\\
0.10 & 0.40 & 0.50
\end{bmatrix}.
$$

With $k=1$ over chart coordinates, each node receives one nearest neighbor if chart coordinates are valid and self-neighbors are excluded. Under a threshold rule such as $S_{\mathcal{F}}(v,u)\ge 0.6$, however,

$$
N_{\mathcal{F}}(v_3)=\varnothing
$$

because the largest outgoing non-self affinity from $v_3$ is $0.40$. This is a legitimate outcome, not an inadmissible frame. If the declared fallback is `self_loop`, then the implementation evaluates threshold-neighborhood operators with

$$
N_{\mathcal{F}}^{\mathrm{eval}}(v_3)=\{v_3\}.
$$

If the diagnostic potential is

$$
U_{\mathcal{F}}=(0.1,0.4,1.0)^\top,
$$

then a backward diffusion operator with $\beta=0.5$ computes

$$
r_{\mathrm{bd}}=(I-0.5P_{\mathcal{F}}^\top)^{-1}U_{\mathcal{F}},
$$

where $P_{\mathcal{F}}$ is the row-normalized transition matrix with the declared orientation. If $P_{\mathcal{F}}$ is interpreted as propagation from candidate source to affected target, then $P_{\mathcal{F}}^\top$ reverses the diagnostic flow. If the implementation stores edges in the opposite orientation, the transpose convention must be inverted or the reversed graph must be constructed explicitly. This example therefore requires the `operator_family` entry for backward diffusion to record orientation.

For calibration, suppose one run yields

$$
M_{\mathrm{SO}}=0.50,\quad M_{\mathrm{rand}}=0.33,\quad M_{\mathrm{tel}}=0.60.
$$

Then

$$
R_{\mathrm{obs}}=\frac{0.50-0.33}{0.60-0.33}\approx0.63,
$$

and

$$
\Delta_{\mathrm{obs}}\approx0.37.
$$

If another run yields

$$
M_{\mathrm{SO}}=0.40,\quad M_{\mathrm{rand}}=0.33,\quad M_{\mathrm{tel}}=0.30,
$$

then $M_{\mathrm{tel}}\le M_{\mathrm{rand}}$, so the normalized recovery is undefined:

$$
R_{\mathrm{obs}}=\bot,\quad \Delta_{\mathrm{obs}}=\bot.
$$

The report must instead include

$$
\Delta_{\mathrm{abs}}=M_{\mathrm{SO}}-M_{\mathrm{rand}}=0.07.
$$

This prevents a weak or invalid telemetry reference from producing a misleading normalized recovery score.

## 17. Claim boundary

The formal definitions above support the following claims when corresponding evidence is present:

1. A constrained observer frame can collapse latent distinctions.
2. The induced field can distort local navigational guidance.
3. Some projected fields can preserve non-null structural signal.
4. SOA can measure how much structural signal is recovered relative to random and telemetry references.
5. Neural tomology and neural tomography can be formulated as special cases of the same projection, scan, identifiability, and reconstruction logic.

The definitions do not, by themselves, establish:

1. That every system exposes a literal smooth manifold.
2. That every field inconsistency metric is Riemannian curvature.
3. That structural methods outperform complete telemetry in fully observed regimes.
4. That synthetic service-mesh results establish external validity on real incidents.
5. That neural tomographic reconstruction is empirically validated without neural-specific scan experiments.

## 18. Source concordance

This document consolidates and extends two source artifacts:

- **Perceptual Shadows: Distortion of Local Navigational Guidance Under Limited Observability**, public preprint draft, 2026-05-29. This source defines the observability mesh, observer frame, discrete frame-conditioned MOF, perceptual shadow, telemetry-calibrated recovery, and current empirical claim boundary.
- **Structural Observability: Mathematical Foundations**, 2026. This source defines the latent state space, observation as projection, non-injective observability regimes, observability graphs, field induction, projection-induced curvature, observability cost, drift, and bounded navigability.

The current document adds the explicit name and formal mapping for the **Structural Observability Algorithm**, aligns the implementation contract with named records, and gives a neural specialization for **Neural Tomology** and **Neural Tomography**.

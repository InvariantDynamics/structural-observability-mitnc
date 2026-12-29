---
title: "Structural Observability, Mutual Observability Fields, and the Structural Observability Algorithm"
subtitle: "Formal Definitions and Algorithmic Specification"
author: "Draft prepared for Zachary C. Nickens"
date: "2026-06-05"
version: "v0.1"
---

**Formal Definitions and Algorithmic Specification**  
**Version:** v0.1  
**Date:** 2026-06-05  
**Status:** working formal definition draft for integration into the Structural Observability corpus.

## Document purpose

This document gives formal definitions for the Structural Observability ontology and for the algorithmic construction that should be called the **Structural Observability Algorithm**. It separates the mathematical object, the computational procedure, and the diagnostic operators used inside that procedure.

The central naming convention is:

1. **Structural Observability** is the theory of what can be inferred, navigated, diagnosed, or governed under constrained observation.
2. **The Mutual Observability Field** is the frame-conditioned relational field constructed over an observability mesh.
3. **The Structural Observability Algorithm** is the procedure that constructs the field, applies structural diagnostic operators, ranks candidate causes, and calibrates recoverable signal against null and telemetry references.
4. **Structural operators** are scoring mechanisms inside the algorithm, such as backward diffusion, lead-lag flow, chart divergence, local vector-field proxies, or ensembles of these operators.
5. **Neural Tomology** and **Neural Tomography** are neural-system specializations: tomology studies identifiability and blind spots of neural scan families; tomography reconstructs latent neural structure from partial neural observations.

This document is written as a formal specification. It is not itself an empirical result. Empirical claims must remain bound to experiment reports and control gates.

## 1. Notation

Let:

- $t \in \mathbb{T}$ denote time or a discrete observation index.
- $\mathcal{M}$ denote a latent system state space.
- $\mathcal{N}_r$ denote the representational space available under observability regime $r$.
- $V$ denote a finite set of system components, agents, services, neural sites, or sensing loci.
- $E(t) \subseteq V \times V$ denote directed dependency, causal, or observational couplings.
- $W(t)$ denote edge weights encoding coupling fidelity, latency, bandwidth, reliability, trust, or influence.
- $X(t)=\{x_v(t)\}_{v\in V}$ denote node-level telemetry, state proxies, or internal observations.
- $\mathcal{F}$ denote an observer frame.
- $\epsilon>0$ denote a small numerical stabilizer.

When a quantity is indexed by $\mathcal{F}$, it is observer-relative. The same underlying system may yield different observer-relative fields under different frames.

## 2. Latent systems and observation as projection

### Definition 1. Latent system

A latent system is a tuple

$$
\mathcal{S}=(\mathcal{M},\mathcal{U},\Xi,\mathcal{F}_{\mathrm{dyn}}),
$$

where $\mathcal{M}$ is the latent state space, $\mathcal{U}$ is an action or control space, $\Xi$ is an exogenous disturbance space, and

$$
x_{t+1}=\mathcal{F}_{\mathrm{dyn}}(x_t,u_t,\xi_t)
$$

defines the system dynamics. No linearity, stationarity, Markov sufficiency, smoothness, or full observability is assumed unless explicitly added by a later model class.

### Definition 2. Observability regime

An observability regime $r$ is a map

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

- $P_{\mathcal{F}}$ is a projection selecting or transforming the observable dimensions.
- $S_{\mathcal{F}}$ is an affinity operator that converts topology, telemetry, and frame choices into pairwise observability weights.
- $\Phi_{\mathcal{F}}$ is a chart or embedding used to make the field navigable.
- $N_{\mathcal{F}}$ is a neighborhood rule, such as $k$-nearest neighbors or an affinity threshold.
- $\mathcal{D}_{\mathcal{F}}$ is a family of diagnostic operators acting on the field.

### Definition 7. Extended observer frame

For algorithmic work, the extended frame is

$$
\mathcal{F}=(P_{\mathcal{F}},S_{\mathcal{F}},\Phi_{\mathcal{F}},N_{\mathcal{F}},U_{\mathcal{F}},\mathcal{D}_{\mathcal{F}},\Lambda_{\mathcal{F}}),
$$

where $U_{\mathcal{F}}$ is a diagnostic potential or anomaly functional and $\Lambda_{\mathcal{F}}$ is the set of frame hyperparameters.

The projected telemetry is

$$
X_{\mathcal{F}}(t)=P_{\mathcal{F}}X(t).
$$

### Definition 8. Frame admissibility

A frame $\mathcal{F}$ is admissible for mesh $G_o(t)$ when:

1. $P_{\mathcal{F}}X(t)$ is defined for all nodes under study.
2. $S_{\mathcal{F}}(t)$ is finite and nonnegative on $V\times V$.
3. $\Phi_{\mathcal{F}}(t)$ is defined on every node required for inference.
4. $N_{\mathcal{F}}(v,t)$ is nonempty for every non-isolated node $v$.
5. $\mathcal{D}_{\mathcal{F}}$ can be evaluated on the constructed field.

### Definition 9. Frame refinement and frame restriction

A frame $\mathcal{F}'$ is a restriction of frame $\mathcal{F}$, written

$$
\mathcal{F}'\preceq \mathcal{F},
$$

when its projection factors through $\mathcal{F}$ by an information-reducing map $Q$:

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

### Definition 12. Blended observability affinity

For $\alpha\in[0,1]$, the blended observability affinity is

$$
S_{\mathcal{F}}(t;\alpha)=\alpha S_{\mathrm{topo}}(t)+(1-\alpha)S_{\mathrm{tel},\mathcal{F}}(t).
$$

The convention above treats $\alpha$ as topological weight and $1-\alpha$ as telemetry weight.

### Definition 13. Chart

A chart is a map

$$
\Phi_{\mathcal{F}}(t):V\to\mathbb{R}^d
$$

constructed from $S_{\mathcal{F}}(t)$, $G(t)$, $X_{\mathcal{F}}(t)$, or a combination of them. Examples include identity/no-chart coordinates, PCA, Laplacian eigenmaps, diffusion maps, UMAP, or a learned embedding. The chart does not claim that the underlying system is literally a smooth manifold. It supplies a coordinate representation for local navigation and diagnostics.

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

### Definition 15. Diagnostic potential

A diagnostic potential is a scalar field

$$
U_{\mathcal{F}}(t):V\to\mathbb{R}
$$

that assigns each node a frame-conditioned anomaly, strain, risk, surprise, error, loss, or pressure value. It may be derived from standardized telemetry, residuals, forecasts, probe outputs, incident labels, or learned scores.

## 6. Mutual Observability Fields

### Definition 16. Mutual Observability Field, discrete form

Given an admissible observer frame $\mathcal{F}$ and mesh $G_o(t)$, the discrete frame-conditioned Mutual Observability Field is

$$
\operatorname{MOF}_{\mathcal{F}}(t)=\left(V,S_{\mathcal{F}}(t),\Phi_{\mathcal{F}}(t),N_{\mathcal{F}}(t),U_{\mathcal{F}}(t),D_{\mathcal{F}}(t)\right),
$$

where:

- $S_{\mathcal{F}}(t)$ is the frame-conditioned observability affinity.
- $\Phi_{\mathcal{F}}(t)$ is the observer-relative chart.
- $N_{\mathcal{F}}(t)$ is the induced local neighborhood system.
- $U_{\mathcal{F}}(t)$ is the diagnostic potential.
- $D_{\mathcal{F}}(t)$ is the operator-derived diagnostic field.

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

An empirical decoder version is

$$
\widehat{O}^{\mathcal{F}}_{i\to j}=1-\frac{\mathcal{L}\left(q_{i\to j}(Y_i),Z_j\right)}{\mathcal{L}\left(q_{0\to j}(C),Z_j\right)+\epsilon},
$$

where $q_{i\to j}$ predicts $Z_j$ from $Y_i$ and $q_{0\to j}$ is a context-only baseline.

### Definition 19. Symmetric mutual observability

Directional observability is generally asymmetric. Define symmetric mutual observability by harmonic symmetrization:

$$
M^{\mathcal{F}}_{ij}(t)=\frac{2O^{\mathcal{F}}_{i\to j}(t)O^{\mathcal{F}}_{j\to i}(t)}{O^{\mathcal{F}}_{i\to j}(t)+O^{\mathcal{F}}_{j\to i}(t)+\epsilon}.
$$

This penalizes one-way inferability. Two loci are mutually observable only when each substantially constrains the other.

### Definition 20. Observability distance

When $M^{\mathcal{F}}_{ij}(t)>0$, define an observability distance

$$
d^{\mathcal{F}}_{ij}(t)=-\log\left(M^{\mathcal{F}}_{ij}(t)+\epsilon\right).
$$

High mutual observability implies short distance. Low mutual observability implies long distance. This distance is observer-relative and should not be treated as an intrinsic metric unless additional invariance assumptions are established.

## 7. Perceptual shadows and projection distortion

### Definition 21. Perceptual shadow

Let $\mathcal{F}'\preceq\mathcal{F}$ be a constrained frame derived from a richer frame. The perceptual shadow induced by restriction from $\mathcal{F}$ to $\mathcal{F}'$ is the transformation

$$
\operatorname{MOF}_{\mathcal{F}}(t)\longrightarrow \operatorname{MOF}_{\mathcal{F}'}(t).
$$

The shadow is not merely less information. It is the distortion of local navigational guidance caused by projection, compression, deletion, delay, aggregation, or restricted cross-correlation.

### Definition 22. Distinguishability collapse

The distinguishability collapse from $\mathcal{F}$ to $\mathcal{F}'$ is

$$
\mathcal{C}_{\mathcal{F}\to\mathcal{F}'}=\{(x,x')\in\mathcal{M}^2:P_{\mathcal{F}}x\neq P_{\mathcal{F}}x'\ \mathrm{and}\ P_{\mathcal{F}'}x=P_{\mathcal{F}'}x'\}.
$$

This set contains latent distinctions available to the richer frame but erased by the constrained frame.

### Definition 23. Field distortion functional

Let $A_{\mathcal{F}\to\mathcal{F}'}$ be an alignment map that places quantities from the two frames into a common comparison space. A generic field distortion functional is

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

If $D_{\mathcal{F}}(v,t)$ is a vector-valued guidance field, local guidance inconsistency is

$$
I_{\mathcal{F}}(v,t)=\frac{1}{|N_{\mathcal{F}}(v,t)|}\sum_{u\in N_{\mathcal{F}}(v,t)}\left(1-\cos\angle(D_{\mathcal{F}}(v,t),D_{\mathcal{F}}(u,t))\right).
$$

High $I_{\mathcal{F}}$ indicates local disagreement among neighboring guidance directions. Operationally, this corresponds to turbulence, unstable investigative trajectories, or local narrative divergence.

## 8. Structural diagnostic operators

### Definition 25. Structural diagnostic operator

A structural diagnostic operator is a map

$$
\mathcal{O}_{\mathcal{F}}:\operatorname{MOF}_{\mathcal{F}}(t)\to \mathbb{R}^{|V|}\ \mathrm{or}\ \mathbb{R}^{|V|\times d},
$$

which produces a scalar score, vector field, flow, divergence, basin assignment, or root-likelihood score over nodes.

Structural operators do not define the MOF. They act on the MOF.

### Example 1. Backward diffusion score

Let $P_{\mathcal{F}}$ be a row-normalized transition matrix derived from $S_{\mathcal{F}}$. Given potential $U_{\mathcal{F}}$, a backward diffusion root score may be computed by

$$
r_{\mathrm{bd}}=(I-\beta P_{\mathcal{F}}^\top)^{-1}U_{\mathcal{F}},\quad 0<\beta<1,
$$

or iteratively by

$$
r^{(k+1)}=U_{\mathcal{F}}+\beta P_{\mathcal{F}}^\top r^{(k)}.
$$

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
\mathsf{SOA}_{\mathcal{F},\Theta}:G_o(t)\mapsto\left(\widehat{\operatorname{MOF}}_{\mathcal{F}}(t),\widehat{r}_{\mathcal{F}}(t),\widehat{R}_{\mathrm{obs}},\widehat{\Delta}_{\mathrm{obs}},\widehat{B}_{\mathcal{F}}(t),\widehat{C}_{\mathcal{F}}\right),
$$

where:

- $\widehat{\operatorname{MOF}}_{\mathcal{F}}(t)$ is the estimated Mutual Observability Field.
- $\widehat{r}_{\mathcal{F}}(t)$ is the induced structural ranking.
- $\widehat{R}_{\mathrm{obs}}$ is telemetry-calibrated observability recovery.
- $\widehat{\Delta}_{\mathrm{obs}}$ is the inverse-observability gap.
- $\widehat{B}_{\mathcal{F}}(t)$ is a blind-spot or shadow-distortion diagnostic.
- $\widehat{C}_{\mathcal{F}}$ is a control report over null, shuffled, time-permuted, topology-only, telemetry-only, degree, and single-channel baselines.

$\Theta$ denotes algorithmic parameters such as $\alpha$, neighborhood size, chart type, diffusion weight, lag window, control suite, and calibration metric.

### Algorithm 1. Structural Observability Algorithm

**Input:** observability mesh $G_o(t)=(V,E(t),W(t),X(t))$, observer frame $\mathcal{F}$, affinity weight $\alpha$, diagnostic operator family $\mathcal{D}_{\mathcal{F}}$, control suite $\mathcal{C}$, calibration metric $M$.

**Output:** $\widehat{\operatorname{MOF}}_{\mathcal{F}}(t)$, root ranking $\widehat{r}_{\mathcal{F}}(t)$, recovery $\widehat{R}_{\mathrm{obs}}$, gap $\widehat{\Delta}_{\mathrm{obs}}$, and shadow diagnostics.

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

4. Blend affinities:

   $$
   S_{\mathcal{F}}(t;\alpha)=\alpha S_{\mathrm{topo}}(t)+(1-\alpha)S_{\mathrm{tel},\mathcal{F}}(t).
   $$

5. Construct the chart:

   $$
   \Phi_{\mathcal{F}}(t)=\operatorname{Chart}(S_{\mathcal{F}}(t),X_{\mathcal{F}}(t),G(t)).
   $$

6. Construct neighborhoods:

   $$
   N_{\mathcal{F}}(v,t)=\operatorname{Neighborhood}(v;S_{\mathcal{F}}(t),\Phi_{\mathcal{F}}(t)).
   $$

7. Estimate diagnostic potential:

   $$
   U_{\mathcal{F}}(v,t)=\operatorname{Potential}(X_{\mathcal{F}}(v,t),\mathrm{incident\ window},\Lambda_{\mathcal{F}}).
   $$

8. Apply structural diagnostic operators:

   $$
   D_{\mathcal{F}}(t)=\mathcal{D}_{\mathcal{F}}(S_{\mathcal{F}}(t),\Phi_{\mathcal{F}}(t),N_{\mathcal{F}}(t),U_{\mathcal{F}}(t)).
   $$

9. Construct the Mutual Observability Field:

   $$
   \widehat{\operatorname{MOF}}_{\mathcal{F}}(t)=\left(V,S_{\mathcal{F}}(t),\Phi_{\mathcal{F}}(t),N_{\mathcal{F}}(t),U_{\mathcal{F}}(t),D_{\mathcal{F}}(t)\right).
   $$

10. Rank candidate roots:

    $$
    \widehat{r}_{\mathcal{F}}(t)=\operatorname{argsort}_{v\in V}(-\sigma_{\mathcal{F}}(v,t)).
    $$

11. Evaluate controls. Compute $M_{\mathrm{SO}}$, $M_{\mathrm{rand}}$, $M_{\mathrm{degree}}$, $M_{\mathrm{shufA}}$, $M_{\mathrm{shufT}}$, $M_{\mathrm{time}}$, $M_{\mathrm{tel}}$, and $M_{\mathrm{best1}}$ where applicable.

12. Compute telemetry-calibrated recovery and inverse-observability gap:

    $$
    R_{\mathrm{obs}}=\frac{M_{\mathrm{SO}}-M_{\mathrm{rand}}}{M_{\mathrm{tel}}-M_{\mathrm{rand}}},\quad \Delta_{\mathrm{obs}}=1-R_{\mathrm{obs}},
    $$

    when $M_{\mathrm{tel}}>M_{\mathrm{rand}}$.

13. Return the field, ranking, calibration, gap, shadow diagnostics, and control report.

## 10. Calibration and evidence gates

### Definition 28. Mean reciprocal rank

For $Q$ root-localization trials with true root $r_q$ and predicted rank $\operatorname{rank}_q(r_q)$, mean reciprocal rank is

$$
\operatorname{MRR}=\frac{1}{Q}\sum_{q=1}^Q\frac{1}{\operatorname{rank}_q(r_q)}.
$$

### Definition 29. Telemetry-calibrated observability recovery

Let $M_{\mathrm{SO}}$ be the structural-operator score, $M_{\mathrm{tel}}$ the telemetry-only reference score, and $M_{\mathrm{rand}}$ the random-rank null score. When $M_{\mathrm{tel}}>M_{\mathrm{rand}}$, define

$$
R_{\mathrm{obs}}=\frac{M_{\mathrm{SO}}-M_{\mathrm{rand}}}{M_{\mathrm{tel}}-M_{\mathrm{rand}}}
$$

and

$$
\Delta_{\mathrm{obs}}=1-R_{\mathrm{obs}}.
$$

Interpretation:

- $R_{\mathrm{obs}}=0$: no structural signal recovered above random rank.
- $0<R_{\mathrm{obs}}<1$: non-null structural signal recovered, but below telemetry reference.
- $R_{\mathrm{obs}}=1$: structural operator matches telemetry-only reference.
- $R_{\mathrm{obs}}>1$: structural operator exceeds the telemetry-only reference for that slice.
- $\Delta_{\mathrm{obs}}$ is a residual gap to the telemetry reference, not a falsification criterion.

### Definition 30. Control report

A control report is a tuple

$$
\widehat{C}_{\mathcal{F}}=(M_{\mathrm{rand}},M_{\mathrm{degree}},M_{\mathrm{shufA}},M_{\mathrm{shufT}},M_{\mathrm{time}},M_{\mathrm{topo}},M_{\mathrm{tel}},M_{\mathrm{best1}},\Gamma),
$$

where $\Gamma$ records pass/fail gates and configuration metadata. A strict gate may be defined by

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
R_{\mathrm{obs}}(\mathcal{T},\mathcal{F})>0.
$$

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
y_k=o_k(z,c)+\varepsilon_k.
$$

Examples include activation reads, gradient reads, logits, probe outputs, causal patching effects, logit-lens projections, attention patterns, sparse autoencoder features, or intervention responses.

### Definition 35. Neural Mutual Observability Field

For neural sites $s_i,s_j\in\mathcal{S}$, define directional observability by

$$
O_{i\to j}(c)=\frac{I(Z_j;Y_i\mid C=c)}{H(Z_j\mid C=c)+\epsilon}
$$

or empirically by

$$
\widehat{O}_{i\to j}=1-\frac{\mathcal{L}(q_{i\to j}(Y_i),Z_j)}{\mathcal{L}(q_{0\to j}(C),Z_j)+\epsilon}.
$$

Define mutual observability by

$$
\mathcal{M}_{ij}(c)=\frac{2O_{i\to j}(c)O_{j\to i}(c)}{O_{i\to j}(c)+O_{j\to i}(c)+\epsilon}.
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
M^{\mathrm{causal}}_{ij}=\frac{2C_{i\to j}C_{j\to i}}{C_{i\to j}+C_{j\to i}+\epsilon}.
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
y_a=\mathcal{T}_a[\rho]+\varepsilon_a.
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
G_o(t)\xrightarrow{\mathsf{SOA}_{\mathcal{F}}}\widehat{\operatorname{MOF}}_{\mathcal{F}}(t)\xrightarrow{\mathcal{D}_{\mathcal{F}}}\widehat{r}_{\mathcal{F}},\widehat{R}_{\mathrm{obs}},\widehat{\Delta}_{\mathrm{obs}},\widehat{B}_{\mathcal{F}}.
$$

**Structural operator.** A component scoring rule inside SOA. It is not identical to SOA and not identical to the MOF.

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
    time_index
    nodes
    directed_edges
    edge_weights
    telemetry_matrix
    metadata

FrameRecord:
    projection_spec
    topology_affinity_spec
    telemetry_affinity_spec
    alpha
    chart_spec
    neighborhood_spec
    potential_spec
    operator_family
    controls
```

### Output artifacts

```text
MOFRecord:
    nodes
    S_frame
    chart_coordinates
    neighborhoods
    diagnostic_potential
    diagnostic_fields
    frame_metadata

RankingRecord:
    candidate_scores
    candidate_ranks
    top_k
    true_root_if_known
    reciprocal_rank_if_known

CalibrationRecord:
    M_SO
    M_random
    M_degree
    M_shuffled_anomaly
    M_shuffled_telemetry
    M_time_permuted
    M_telemetry
    M_best_single_channel
    R_obs
    Delta_obs
    gate_results

ShadowRecord:
    source_frame
    restricted_frame
    affinity_distortion
    neighborhood_distortion
    diagnostic_field_distortion
    guidance_inconsistency
    blind_set_summary
```

### Validation requirements

A result should not be reported without:

1. Full frame metadata.
2. Full affinity convention, including the meaning of $\alpha$.
3. Chart specification and chart-control condition if chart geometry is discussed.
4. Null and shuffled controls appropriate to the claim.
5. Telemetry-calibrated recovery when telemetry-only reference is available.
6. Explicit distinction between projected-shadow detectability and operational superiority.
7. Separate reporting for easy structural slices and harder partial-observability slices.

## 16. Claim boundary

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

## 17. Source concordance

This document consolidates and extends two source artifacts:

- **Perceptual Shadows: Distortion of Local Navigational Guidance Under Limited Observability**, public preprint draft, 2026-05-29. This source defines the observability mesh, observer frame, discrete frame-conditioned MOF, perceptual shadow, telemetry-calibrated recovery, and current empirical claim boundary.
- **Structural Observability: Mathematical Foundations**, 2026. This source defines the latent state space, observation as projection, non-injective observability regimes, observability graphs, field induction, projection-induced curvature, observability cost, drift, and bounded navigability.

The current document adds the explicit name and formal mapping for the **Structural Observability Algorithm** and gives a neural specialization for **Neural Tomology** and **Neural Tomography**.


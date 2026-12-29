# %% [markdown]
# # Perceptual Shadows / MOF – Robustness Iteration (v4)
# 
# This experiment implements the "robust" configuration of the Structural Observability framework.
# 
# **Key Improvements:**
# 1.  **Regime Switching Noise**: Replaces simple Gaussian noise with a Markov switching process (Stable -> Jitter -> Degradation).
# 2.  **Scale-Free Topology**: Uses Barabási-Albert style graphs to model realistic microservice dependencies (hubs & spokes).
# 3.  **Learnable Potential (KAN-lite)**: Uses Splines + Ridge Regression to learn the "stress" function from data instead of hardcoded weights.
# 4.  **Discrete Divergence**: Calculates the net flux (divergence) of the vector field to mathematically identify sinks (root causes).
# 5.  **Stability Metric**: Quantifies robustness by re-running embeddings across random seeds.

# %%
import sys
import numpy as np
import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
from pathlib import Path

# Machine Learning Imports
from sklearn.preprocessing import StandardScaler, SplineTransformer
from sklearn.linear_model import Ridge
from sklearn.metrics import pairwise_distances

# UMAP for Embedding
try:
    import umap
except ImportError:
    print("Warning: umap-learn not installed. Please install via: pip install umap-learn")
    # Mock for CI/CD environments if needed, but usually we raise
    sys.exit(1)

# %%
# --- Configuration & Parameters ---
PARAMS = {
    'notebook': 'ps_v4_robustness_iteration',
    'version': 'v4.0',
    'topology': 'scale_free', 
    'noise_model': 'markov_switching',
    'surrogate': 'spline_ridge_gam',
    'embedding': {
        'n_neighbors': 12,
        'min_dist': 0.10,
        'metric': 'euclidean',
        'random_state': 42, 
    }
}

# Set global seed
np.random.seed(42)

# %% [markdown]
# ## 1. System Generation (Topology & Telemetry)
# 
# We generate a scale-free graph to simulate a realistic microservice architecture with "hubs".
# We then simulate telemetry using a Markov Regime Switching process.

# %%
def generate_regime_switching_noise(t_steps, n_services):
    """
    Generates noise profiles based on hidden states:
    State 0: Stable (Low variance)
    State 1: Jitter (High variance, fat tails)
    State 2: Degradation (Mean shift + drift)
    """
    # Transition matrix (Prob of moving from state i to j)
    # Prefer staying in state (diagonals), rare transitions to degradation
    transition_matrix = np.array([
        [0.96, 0.03, 0.01],
        [0.10, 0.85, 0.05],
        [0.05, 0.15, 0.80]
    ])
    
    current_state = np.zeros(n_services, dtype=int)
    noise_profiles = []
    
    for t in range(t_steps):
        # Evolve state per service
        new_states = []
        for s in current_state:
            new_states.append(np.random.choice([0, 1, 2], p=transition_matrix[s]))
        current_state = np.array(new_states)
            
        # Generate metric noise (6 metrics per service)
        # Shape: (n_services, 6)
        noise_t = np.zeros((n_services, 6))
        
        # State 0: Normal Gaussian
        mask0 = (current_state == 0)
        if np.any(mask0):
            noise_t[mask0] = np.random.normal(0, 0.3, size=(np.sum(mask0), 6))
            
        # State 1: Jitter (High variance)
        mask1 = (current_state == 1)
        if np.any(mask1):
            noise_t[mask1] = np.random.normal(0, 1.5, size=(np.sum(mask1), 6))
            
        # State 2: Drift (bias)
        mask2 = (current_state == 2)
        if np.any(mask2):
            noise_t[mask2] = np.random.normal(1.0, 0.8, size=(np.sum(mask2), 6))
        
        noise_profiles.append(noise_t)
        
    return np.array(noise_profiles)

def make_robust_system(n_services=20, t_steps=300, incident_start=200, incident_len=50):
    services = [f"svc_{i:02d}" for i in range(n_services)]

    # 1. Scale-Free Topology (Power Law)
    # alpha, beta, gamma sum to 1. alpha=high -> more hubs.
    # We use a directed scale-free graph generator
    G_raw = nx.scale_free_graph(n_services, alpha=0.4, beta=0.55, gamma=0.05)
    G = nx.DiGraph(G_raw) # Convert MultiDiGraph to simple DiGraph
    G.remove_edges_from(nx.selfloop_edges(G)) # Remove self-loops
    
    # Ensure connectivity (add random edges if isolated)
    for i in range(n_services):
        if G.degree(i) == 0:
            target = np.random.choice([x for x in range(n_services) if x != i])
            G.add_edge(i, target)
            
    # Relabel to strings
    mapping = {i: f"svc_{i:02d}" for i in range(n_services)}
    G = nx.relabel_nodes(G, mapping)
    
    # Add weights
    for u, v in G.edges():
        G[u][v]['weight'] = np.random.uniform(0.5, 1.0)

    # 2. Telemetry with Regime Switching
    metrics = ["rps", "lat_ms", "err", "cpu", "mem", "restarts"]
    X = np.zeros((t_steps, n_services, len(metrics)), dtype=float)
    
    base_rps = np.random.uniform(50, 500, size=n_services) # Higher variance in base load
    base_lat = np.random.uniform(10, 100, size=n_services)
    
    # Generate Markov noise
    noise = generate_regime_switching_noise(t_steps, n_services)
    
    for t in range(t_steps):
        # Apply base dynamics + Markov noise
        # [0] RPS, [1] Lat, [2] Err, [3] CPU, [4] Mem, [5] Restarts
        n_t = noise[t]
        X[t, :, 0] = np.maximum(0, base_rps + 10 * n_t[:, 0])
        X[t, :, 1] = np.maximum(0, base_lat + 5 * n_t[:, 1])
        X[t, :, 2] = np.clip(0.001 + 0.005 * np.abs(n_t[:, 2]), 0, 1.0) # Error rate
        X[t, :, 3] = np.clip(0.40 + 0.1 * n_t[:, 3], 0.0, 1.0) # CPU
        X[t, :, 4] = np.clip(0.50 + 0.05 * n_t[:, 4], 0.0, 1.0) # Mem
        X[t, :, 5] = np.where(n_t[:, 5] > 2.5, 1, 0) # Restart if noise spikes high

    # 3. Incident Propagation (Hub failure test)
    # Pick a high-degree node if possible to test robustness
    degrees = dict(G.degree())
    sorted_nodes = sorted(degrees, key=degrees.get, reverse=True)
    root = sorted_nodes[0] # Pick the biggest hub
    
    incident_mask = np.zeros(t_steps, dtype=bool)
    incident_mask[incident_start:incident_start+incident_len] = True
    
    # Propagate to downstream
    try:
        downstream = list(nx.descendants(G, root))
    except Exception:
        downstream = []
        
    impacted = [root] + downstream[:5] # Limit blast radius for realism
    
    print(f"System Generated: {n_services} services")
    print(f"Incident Root: {root} (Degree: {degrees[root]})")
    print(f"Impacted Downstream: {len(impacted)-1} services")

    for t in range(incident_start, incident_start + incident_len):
        for svc in impacted:
            i = services.index(svc)
            # Incident signature: Massive latency, high errors, CPU saturation
            X[t, i, 1] *= np.random.uniform(2.0, 4.0) 
            X[t, i, 2] = np.clip(X[t, i, 2] + 0.15, 0, 1)
            X[t, i, 3] = np.clip(X[t, i, 3] + 0.3, 0, 1)

    return G, services, metrics, X, incident_mask, root, impacted

# Generate the data
G, services, metrics, X, incident_mask, root, impacted = make_robust_system()

# %% [markdown]
# ## 2. Embedding & Learnable Potential
# 
# We define the embedding function (Graph + Telemetry mix) and the learnable potential model.
# The potential model uses Splines to approximate a KAN (Kolmogorov-Arnold Network), learning the non-linear "stress" shape.

# %%
def build_affinity(G, Z, services, alpha=0.65, metric='euclidean'):
    """
    Constructs an affinity matrix blending Telemetry distance (Z) and Graph structure (G).
    """
    # 1. Telemetry Similarity (Gaussian Kernel)
    D = pairwise_distances(Z, metric=metric)
    sigma = np.median(D)
    S_tel = np.exp(-(D**2) / (2*sigma**2 + 1e-9))
    
    # 2. Graph Adjacency Similarity
    # We use the adjacency matrix, symmetrized
    A = nx.to_numpy_array(G, nodelist=services, weight='weight')
    A = (A + A.T) / 2.0
    if A.max() > 0: 
        A = A / A.max()
        
    # 3. Blend
    S = float(alpha) * S_tel + (1.0 - float(alpha)) * A
    return S

def embed_nodes_umap(G, Z, services, random_state=42):
    """
    Embeds nodes into 2D space using UMAP on the blended affinity matrix.
    """
    S = build_affinity(G, Z, services)
    
    # UMAP expects distance matrix or raw data. 
    # Since we have a similarity matrix S, we can convert to distance 
    # or pass precomputed if we adjust UMAP. 
    # For simplicity in this script, we treat S rows as features for the embedding.
    
    reducer = umap.UMAP(
        n_components=2, 
        n_neighbors=PARAMS['embedding']['n_neighbors'], 
        min_dist=PARAMS['embedding']['min_dist'], 
        random_state=random_state
    )
    embedding = reducer.fit_transform(S)
    return embedding

def learn_potential_model(X_full):
    """
    Fits a Spline + Ridge regression model to the entire dataset to learn 
    what 'stress' looks like generally, rather than hardcoding weights.
    
    Target y is constructed as a naive proxy (mean of Latency + Error + CPU),
    but the MODEL learns the non-linear mapping (splines).
    """
    # Flatten time/service dims for training
    X_flat = X_full.reshape(-1, X_full.shape[-1])
    
    # Proxy target: We assume Latency(1) and Errors(2) are bad
    # Normalize simply for the target generation
    # [0] RPS, [1] Lat, [2] Err, [3] CPU
    lat = X_flat[:, 1]
    err = X_flat[:, 2]
    cpu = X_flat[:, 3]
    
    y_proxy = (lat / (lat.max() + 1e-9)) + (err * 2.0) + (cpu * 0.5)
    
    # Spline Transformer creates learnable basis functions (KAN-style)
    # degree=2, n_knots=5 allows for non-linear 'activation' shapes
    spline = SplineTransformer(n_knots=5, degree=2, include_bias=False)
    model = Ridge(alpha=0.1)
    
    # Pipeline
    X_spline = spline.fit_transform(X_flat)
    model.fit(X_spline, y_proxy)
    
    return spline, model

# Train the "physics" of the system once
print("Training learnable potential model (GAM/Spline)...")
spline_transformer, potential_model = learn_potential_model(X)

def compute_potential(X_t):
    """Computes the scalar potential field U for a specific timestep."""
    # X_t shape: (n_services, n_metrics)
    X_spl = spline_transformer.transform(X_t)
    U = potential_model.predict(X_spl)
    return U

# %% [markdown]
# ## 3. Vector Field & Divergence Physics
# 
# We calculate the vector field $V$ driven by the potential gradient $\nabla U$.
# Then, we calculate the Discrete Divergence $\nabla \cdot V$. Negative divergence indicates a "sink" (root cause).

# %%
def knn_indices(coords, k=5):
    """Returns indices of k-nearest neighbors for each node in embedding space."""
    D = pairwise_distances(coords)
    # argsort returns indices of closest neighbors (skip self at 0)
    return np.argsort(D, axis=1)[:, 1:k+1]

def vector_field(coords, U, k=5):
    """
    Computes flow vectors V based on Potential U gradients relative to KNN.
    """
    idx = knn_indices(coords, k=k)
    V = np.zeros_like(coords)
    
    for i in range(coords.shape[0]):
        vec = np.zeros(2)
        # Sum of forces from neighbors
        for nbr in idx[i]:
            # Direction from i to neighbor
            direction = coords[nbr] - coords[i]
            dist = np.linalg.norm(direction) + 1e-9
            direction /= dist
            
            # Force: proportional to potential difference
            # If U[i] > U[nbr], flow goes to nbr (downhill)
            force = (U[i] - U[nbr]) 
            vec += force * direction
            
        V[i] = vec
        
    return V

def calculate_divergence(coords, V, k=5):
    """
    Discrete divergence: Net flux entering or leaving a node.
    Negative Divergence = Sink (Attractor) = Root Cause Candidate.
    """
    idx = knn_indices(coords, k=k)
    div = np.zeros(coords.shape[0])
    
    for i in range(coords.shape[0]):
        flux_out = 0.0
        for nbr in idx[i]:
            # Edge vector between i and nbr
            edge_vec = coords[nbr] - coords[i]
            edge_len = np.linalg.norm(edge_vec) + 1e-9
            edge_unit = edge_vec / edge_len
            
            # Project flow onto the edge
            # How much of V[i] is pointing at nbr?
            proj = np.dot(V[i], edge_unit)
            flux_out += proj
            
        div[i] = flux_out
        
    return div

# %% [markdown]
# ## 4. Execution & Robustness Test
# 
# We visualize one incident slice and then run a Monte Carlo stability test.

# %%
# --- 1. Visualize Incident Slice ---
incident_t = np.where(incident_mask)[0][10] # 10 steps into incident
print(f"Analyzing incident at t={incident_t}")

scaler = StandardScaler().fit(X[0]) # Fit on t=0 (baseline)
Z_incident = scaler.transform(X[incident_t])

# Embed
coords = embed_nodes_umap(G, Z_incident, services)

# Compute Physics
U_incident = compute_potential(X[incident_t])
V_incident = vector_field(coords, U_incident)
D_incident = calculate_divergence(coords, V_incident)

# Predict Root Cause (Node with Min Divergence)
pred_idx = np.argmin(D_incident)
pred_root = services[pred_idx]

print(f"True Root: {root}")
print(f"Predicted: {pred_root}")
print(f"Divergence at predicted: {D_incident[pred_idx]:.4f}")

# Plot
plt.figure(figsize=(12, 10))
plt.scatter(coords[:,0], coords[:,1], c=D_incident, cmap='coolwarm_r', s=100, edgecolor='k')
plt.colorbar(label='Divergence (Blue=Sink/Cause)')
plt.quiver(coords[:,0], coords[:,1], V_incident[:,0], V_incident[:,1], alpha=0.6, width=0.003)

# Annotate nodes
for i, txt in enumerate(services):
    plt.annotate(txt, (coords[i,0]+0.1, coords[i,1]+0.1), fontsize=8, alpha=0.7)

# Highlight Root
root_c = coords[services.index(root)]
plt.scatter(root_c[0], root_c[1], s=300, facecolors='none', edgecolors='red', linewidth=3, label='True Root')
plt.title(f"MOF Flow & Divergence (Scale-Free Topology)\nPredicted: {pred_root}")
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()

# %% [markdown]
# ## 5. Stability Test
# 
# Running the embedding multiple times with different random seeds to check if the topological feature (the sink) is stable.

# %%
print("\nRunning Stability Test (20 runs)...")
hits = 0
n_runs = 20

# Reuse the same data slice (Z_incident), varying only the stochastic embedding process
for r in range(n_runs):
    # Re-embed with different random seed
    c_robust = embed_nodes_umap(G, Z_incident, services, random_state=r)
    
    # Recalculate physics on new coordinates
    v_robust = vector_field(c_robust, U_incident)
    d_robust = calculate_divergence(c_robust, v_robust)
    
    # Check prediction
    if services[np.argmin(d_robust)] == root:
        hits += 1

stability_score = (hits / n_runs) * 100
print(f"Stability Score: {hits}/{n_runs} ({stability_score:.1f}%)")

if stability_score > 70:
    print("Result: ROBUST. The root cause creates a stable attractor in the manifold.")
else:
    print("Result: UNSTABLE. The topology is sensitive to initialization.")
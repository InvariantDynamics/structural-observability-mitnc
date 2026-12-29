# **Technical Design & Architecture Document**

## **Project: Distributed Knowledge Mesh (DKM)**

Version: 1.0.0  
Status: Design Phase  
Architect: System

## **1\. Executive Summary**

The Distributed Knowledge Mesh (DKM) is a decentralized system architecture designed to model real-time system states not through scalar telemetry, but through **topological curvature**.

By deploying **Knowledge-Aware Nodes (KANs)** to the edge, the system trains localized **Kolmogorov-Arnold Network** surrogates against real-time sensor data. These nodes publish the mathematical properties (curvature/stress) of their local environment into a **NATS JetStream** backbone. A distributed Key-Value (KV) layer serves as the "stitching surface," allowing consumers to reconstruct a global, living 3D map of system complexity and stability.

## **2\. System Architecture**

The system is composed of three distinct strata:

### **2.1 The Edge (Sensory & Inference)**

* **Component:** DKM-Edge-Agent  
* **Role:** Function Approximation.  
* **Behavior:** Instead of reporting raw data ($T=100^\circ$), the agent reports the non-linearity of the relationship between variables ($T$ vs. $P$ is curving sharply).
* **Tech:** Python, PyTorch, PyKan.

### **2.2 The Backbone (Time & Transport)**

* **Component:** NATS JetStream  
* **Role:** Durable Event Log.  
* **Behavior:** Persists the stream of "Geometry Updates" to allow historical replay of how the system deformed over time.  
* **Stream Name:** MESH\_EVOLUTION

### **2.3 The Fabric (Space & State)**

* **Component:** NATS Key-Value (KV)  
* **Role:** Convergence Layer.  
* **Behavior:**  
  * **KV\_TOPOLOGY:** Stores the live "Stress Score" ($K\_{stress}$) and spatial coordinates.  
  * **KV\_MODELS:** Stores the actual B-spline coefficients for model replication.

## **3\. The Mathematical Core**

The fundamental unit of information in this system is **Curvature**.

### **3.1 The Surrogate Model**

We use **Kolmogorov-Arnold Networks (KANs)** because they place learnable activation functions on edges (B-splines), making them more interpretable and parameter-efficient than MLPs for physical function approximation.

### **3.2 The Metric: $K\_{stress}$**

To visualize the "health" or "stability" of the mesh, we calculate the Frobenius Norm of the Hessian Matrix of the surrogate model.

$$K\_{stress} \= \\| H(\\Phi) \\|\_F \= \\sqrt{\\sum\_{i,j} \\left| \\frac{\\partial^2 \\Phi}{\\partial x\_i \\partial x\_j} \\right|^2}$$

* **Low** $K$**:** The local system is linear/predictable.  
* **High** $K$**:** The local system is highly non-linear, indicating stress, phase transition, or anomaly.

## **4\. Software Implementation Plan (The "Build List")**

To realize this architecture, the following distinct software artifacts must be built.

### **4.1 Artifact A: dkm-edge-agent (The Node)**

* **Language:** Python 3.10+  
* **Rationale:** pykan and torch are native to Python. Porting KAN training to Rust/Go is premature for the MVP.  
* **Responsibilities:**  
  * Ingest raw sensor buffers.  
  * Run the KAN training loop (Continuous Learning).  
  * Compute the Hessian/Jacobian.  
  * NATS Client handling (Reconnection, Buffering).

### **4.2 Artifact B: dkm-protocol (The Contract)**

* **Language:** Protocol Buffers (Protobuf) or JSON Schema.  
* **Rationale:** Strict typing is required to ensure the "stitching" of the mesh works across different node versions.  
* **Responsibilities:** Defines the structure for TopologyUpdate and ModelSnapshot.

### **4.3 Artifact C: dkm-cartographer (The Visualizer)**

* **Language:** Go (Backend) \+ Three.js/React (Frontend).  
* **Rationale:** Go provides high-concurrency NATS consumption to build the mesh in memory.  
* **Responsibilities:**  
  * Watch KV\_TOPOLOGY.  
  * Perform Delaunay Triangulation on active nodes.  
  * Serve a WebSocket stream of the mesh geometry to the frontend.

## **5\. Explicit Design Gaps (Next Pieces to Design)**

The following areas are currently abstract and require detailed technical specifications before coding begins.

### **5.1 The "Stitching" Algorithm**

* **Problem:** We have points in space with curvature values. How do we connect them?  
* **Decision Needed:**  
  * **Approach A:** Voronoi Tessellation (Best for discrete zones of influence).  
  * **Approach B:** Delaunay Triangulation (Best for a continuous surface mesh).  
  * **Recommendation:** Delaunay, as it allows for gradient interpolation between nodes.

### **5.2 Model Serialization Format**

* **Problem:** We cannot pickle PyTorch models (security risk \+ huge size).  
* **Design Task:** Create a lightweight JSON specification for KAN B-splines.  
* **Requirement:** We need to transmit *only* the control points and grid range, not the full PyTorch object overhead.

### **5.3 Neighborhood Discovery**

* **Problem:** How does a node know its physical coordinates (x, y) to report to the map?  
* **Design Task:** Define a configuration or auto-discovery protocol (e.g., GPS, static config, or inferred logical topology based on network hops).

### **5.4 Drift & Calibration**

* **Problem:** A KAN training on noise will hallucinate curvature.  
* **Design Task:** Define a "Warm-up" period where a node stays silent until its validation loss drops below threshold $\\epsilon$.

## **6\. Language & Stack Selection**

| Component | Language | Library Stack | Justification |
| :---- | :---- | :---- | :---- |
| **Edge Agent** | **Python** | pykan, torch, nats-py | Essential for KAN math and auto-differentiation (Autograd). |
| **Backbone** | **Go** | nats-server | Standard NATS implementation. |
| **Cartographer** | **Go** | nats.go | High-speed concurrent processing of the mesh state. |
| **Frontend** | **TypeScript** | three.js, react | 3D rendering of the curvature manifold. |

## **7\. Appendix: Technical Specifications**

### **7.1 NATS Subject Hierarchy**

mesh.\<region\>.\<layer\>.\<node\_id\>  
├── .update    (Stream: High frequency curvature metrics)  
└── .snapshot  (KV: Full model parameters)

### **7.2 The TopologyUpdate Schema (JSON)**

{  
  "id": "uuid-v4",  
  "source": "node-001",  
  "timestamp": 1698430000,  
  "coordinates": {  
    "x": 12.5,  
    "y": 40.2,  
    "z": 5.0  
  },  
  "metrics": {  
    "k\_stress": 8.42,       // Frobenius Norm  
    "training\_loss": 0.002, // MSE  
    "complexity\_rank": 2    // Number of active spline grids  
  }  
}

### **7.3 Stream Configuration**

{  
  "name": "MESH\_EVOLUTION",  
  "subjects": \["mesh.\>"\],  
  "retention": "limits",  
  "max\_age": 604800000000000,  
  "storage": "file",  
  "replicas": 3,  
  "allow\_rollup\_hdrs": true  
}

### **7.4 Reference Implementation: Edge Node Logic**

The following pseudo-code illustrates the run\_loop for the Edge Agent, integrating pykan inference with NATS JetStream publication.

import asyncio  
import json  
import torch  
import numpy as np  
from kan import KAN  
from nats.js.api import KeyValueConfig  
import nats

class KnowledgeNode:  
    def \_\_init\_\_(self, node\_id, region, sensor\_inputs=2):  
        self.node\_id \= node\_id  
        self.subject\_base \= f"mesh.{region}.thermal.{node\_id}"  
          
        \# 1\. Initialize the Surrogate (Kolmogorov-Arnold Network)  
        \# width=\[2, 5, 1\]: 2 inputs (e.g. Temp, Pressure) \-\> 5 neurons \-\> 1 output (Risk)  
        \# grid=5: B-spline resolution  
        self.model \= KAN(width=\[sensor\_inputs, 5, 1\], grid=5, k=3)  
          
        \# Buffer for sliding window training  
        self.history\_x \= \[\]  
        self.history\_y \= \[\]  
        self.window\_size \= 100

    async def connect(self):  
        self.nc \= await nats.connect("nats://localhost:4222")  
        self.js \= self.nc.jetstream()  
          
        \# Initialize KV Bucket for Topology  
        self.kv \= await self.js.create\_key\_value(bucket="KV\_TOPOLOGY")

    def compute\_curvature(self, current\_inputs):  
        """  
        Calculates the Frobenius Norm of the Hessian to quantify 'Stress'.  
        """  
        inputs \= torch.tensor(current\_inputs, requires\_grad=True)  
          
        \# Define a lambda for the forward pass to compute derivatives against  
        def forward\_pass(x):  
            return self.model(x)

        \# Compute Hessian (Matrix of 2nd derivatives) via Torch Autograd  
        \# This measures how 'curved' the learned function is at this point.  
        hessian \= torch.autograd.functional.hessian(forward\_pass, inputs)  
          
        \# Frobenius Norm: The aggregate magnitude of non-linearity  
        curvature\_metric \= torch.norm(hessian).item()  
          
        return curvature\_metric

    async def run\_loop(self):  
        print(f"Node {self.node\_id} online. Sensing & Solving...")  
          
        while True:  
            \# A. SENSE: Get raw data (simulated here)  
            raw\_data \= self.get\_sensor\_reading() \# Returns \[temp, pressure\]  
            outcome \= self.get\_system\_status()   \# Returns scalar status  
              
            \# Update sliding window  
            self.update\_buffer(raw\_data, outcome)  
              
            \# B. FIT: Retrain KAN on new window (Lightweight fine-tuning)  
            \# We only run a few steps to adapt the splines to recent reality  
            if len(self.history\_x) \>= self.window\_size:  
                dataset \= {'train\_input': self.history\_x, 'train\_label': self.history\_y}  
                self.model.train(dataset, steps=5) 

                \# C. COMPUTE: Calculate the topology (Curvature)  
                k\_stress \= self.compute\_curvature(raw\_data)  
                  
                \# D. PUBLISH: Share the 'Shape' of the world  
                payload \= {  
                    "source": self.node\_id,  
                    "timestamp": np.datetime64('now').astype(str),  
                    "neighborhood": {"centroid": raw\_data, "radius": 0.5},  
                    "topology": {  
                        "curvature\_norm": k\_stress,  \# \<--- The key metric  
                        "status": "nominal" if k\_stress \< 10.0 else "volatile"  
                    }  
                }  
                  
                \# 1\. Persist to JetStream (Time/History)  
                await self.js.publish(self.subject\_base, json.dumps(payload).encode())  
                  
                \# 2\. Update KV Map (Space/Current State)  
                \# Key: region.node\_id  
                await self.kv.put(f"us-east.{self.node\_id}", json.dumps(payload).encode())  
                  
            await asyncio.sleep(1) \# Sampling rate

\# Entry point  
if \_\_name\_\_ \== "\_\_main\_\_":  
    node \= KnowledgeNode("node-01", "us-east")  
    asyncio.run(node.connect())  
    asyncio.run(node.run\_loop())  

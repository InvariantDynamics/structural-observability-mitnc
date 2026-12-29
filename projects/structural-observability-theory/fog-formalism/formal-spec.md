# FOG-2 and FOG-3 Formal Repair v0.1

**Status:** canonical measurement and type correction; scientific status remains E0

**Source nodes:** FOG-2 and FOG-3 from the preserved v0.2 claim graph

**Claim boundary:** the definitions and executable examples below are locally
validated. They do not establish a universal fog law, an empirical fidelity
field, or a physical ontology.

## 1. FOG-2 - bounded fog event

FOG-2 originally used a positive change in `I_F` as both additional signal and
additional information. That conflated three distinct quantities. Define:

$$
V_F(Y)=\text{observation volume or measurement complexity},
$$

$$
I_F(K;Y)=\text{task-relevant information about target }K,
$$

$$
R_F(K;Y,\rho)=\text{realized recoverability under profile }\rho.
$$

The resource and access profile is explicit:

$$
\rho=(m,\widehat a,C,A,K,\ell),
$$

where $m$ is the design-sample budget, $\widehat a$ is the estimator, $C$ is
compute, $A$ is access, $K$ is the task or target, and $\ell$ is loss.

A bounded volume-conditioned fog event is:

$$
\boxed{
\Delta V_F>0,\qquad
\Delta R_F(K;Y,\rho)<0
\;\mid\;
\rho\text{ and access matched}
}
$$

The event may record $\Delta I_F$ when it is measured independently. It may not
infer $\Delta I_F>0$ from feature count, sample count, channel count, alphabet
size, byte volume, or measurement density.

The stronger information-conditioned event is admissible only when:

$$
\Delta I_F(K;Y)>0
$$

is independently estimated and its uncertainty is reported. This remains an
E0 empirical hypothesis until it survives matched Bayes-oracle, estimator,
regularization, feature-selection, compute, access, loss, null, and replication
controls.

### Decision-theoretic boundary

Hughes (1968) supplies a bounded finite-design-sample precedent for declining
mean recognition accuracy as measurement complexity grows under a specified
plug-in classifier. It does not show that mutual information increased.
Blackwell's comparison of experiments supplies the rival boundary: under a
fixed decision problem and optimal use, a genuinely more informative
experiment cannot worsen the attainable risk.

The deterministic split-channel fixture preserves class-observation mutual
information and oracle Bayes accuracy while increasing the observation
alphabet. Its unsmoothed finite-sample cell estimator declines. This is a
resource/estimator failure example, not a general information pathology.

## 2. FOG-3 - path-conditioned fidelity change

Let $\mathcal O$ be a declared differentiable observer space, let
$I_F:\mathcal O\rightarrow\mathbb R$ be a scalar fidelity field, and let
$\gamma:J\rightarrow\mathcal O$ be a differentiable path with a fixed
parameter $s$. The type-correct change along the path is:

$$
\boxed{
D_{\dot\gamma(s)}I_F
=dI_F|_{\gamma(s)}(\dot\gamma(s))
=\frac{d}{ds}(I_F\circ\gamma)(s)
}
$$

This is a directional or path derivative. It does not define the global field,
and it is not an unqualified gradient. A gradient vector field
$\operatorname{grad}_g I_F$ requires a declared metric $g$ satisfying:

$$
g(\operatorname{grad}_g I_F,v)=dI_F(v).
$$

Reparameterization rescales the derivative. If $s=s(t)$, then:

$$
\frac{d}{dt}(I_F\circ\gamma\circ s)(t)
=\frac{ds}{dt}
\frac{d}{ds}(I_F\circ\gamma)(s(t)).
$$

Comparisons therefore require a fixed parameter, a declared normalization, or
arc length under a declared metric.

### Discrete observer graph

If observer space is a graph rather than a differentiable manifold, a path
$\gamma=(o_0,\ldots,o_k)$ uses edge differences:

$$
\boxed{
\Delta_\gamma I_F(j)=I_F(o_{j+1})-I_F(o_j)
}
$$

and, only with a declared positive edge length $\lambda_j$:

$$
\delta_\gamma I_F(j)
=\frac{I_F(o_{j+1})-I_F(o_j)}{\lambda_j}.
$$

The raw differences telescope along the path. Neither representation licenses
a claim that the organizational ladder is the whole observer geometry.

## 3. Executable validation

The validation package contains:

- a Hughes-style finite-sample split-channel fixture with constant task
  information and oracle accuracy;
- a smooth covector-tangent example that exposes parameter scaling;
- a metric gate that rejects `grad I_F` without a declared inverse metric; and
- a discrete path example with raw and normalized edge differences.

Run from the repository root:

```bash
PYTHONPATH=experiments/src python3 -m unittest \
  experiments.tests.test_fog_formalism -v
```

Passing tests grant formal/executable validation only. The FOG-2 raw
brittleness score remains 95 with `NO_GENERAL_WARRANT`. FOG-3 remains E0 with
`NO_SCIENTIFIC_WARRANT` and only a conditional
`FORMAL_DEFINITION_WARRANT`.

## 4. Promotion and falsification gates

FOG-2 requires a preregistered experiment that measures $I_F$ and $R_F$
separately under matched resources, access, task, and loss, with a known-
distribution or high-resource Bayes control and independent replication.

FOG-3 requires a declared empirical carrier for $\mathcal O$, an operational
scalar $I_F$, a validation protocol, coordinate/parameterization checks, and a
demonstration that the construct changes prediction or measurement beyond
ordinary directional differences.

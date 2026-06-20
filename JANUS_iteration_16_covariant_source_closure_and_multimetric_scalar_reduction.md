# JANUS Iteration 16 — Covariant fold-source derivation and exact multimetric scalar-reduction specification

**Project:** JANUS  
**Iteration:** 16  
**Status:** Completed covariant source closure with explicit remaining perturbation wall  
**Date:** 2026-05-31  

---

## 1. Executive result

Iteration 16 closes an important conceptual gap.

The fold-odd scalar and aether source terms no longer need to be inserted as benchmark operators. They can be derived exactly from a declared two-fold matter action with conformal-disformal physical metrics.

The new result is:

> A two-fold conformal-disformal matter metric generates exact metric, aether, and fold-odd scalar currents by variation. In the nonrelativistic limit, the scalar trace source is automatically reciprocal. A fold-odd aether source also appears when the disformal coefficient changes sign under fold exchange.

A second result is equally important:

> If the tensor principal metric remains the shared Einstein-frame metric, the direct fold-odd aether source is tied to a visible photon/tensor cone mismatch. The multimessenger cone bound therefore suppresses the direct algebraic route. A viable large optical response still requires dynamic amplification or a visible-frame reformulation in which photons and tensors share the same physical principal metric.

The report also supplies:

- a naturalness theorem for the required optical ratio;
- a reusable real-catalogue adapter scaffold;
- an exact Dipole-Repeller centre configuration in supergalactic coordinates;
- exact path-trigravity background regularity diagnostics;
- a machine-readable symbolic specification for the remaining trigravity scalar reduction.

---

# Part I — Covariant two-fold matter closure

## 2. Shared fields and two-fold physical metrics

Use:

- a shared metric:
  \[
  q_{\mu\nu};
  \]
- a unit timelike aether:
  \[
  q^{\mu\nu}A_\mu A_\nu=-1;
  \]
- an AeST scalar:
  \[
  \varphi;
  \]
- a fold-odd screened scalar:
  \[
  \Xi;
  \]
- matter fields:
  \[
  \psi_+,
  \qquad
  \psi_-.
  \]

Let the matter action be:

\[
\boxed{
S_m
=
\sum_{s=\pm1}
S_m^{(s)}
\left[
\psi_s,
h^{(s)}_{\mu\nu}
\right].
}
\]

Declare the fold metrics:

\[
\boxed{
h^{(s)}_{\mu\nu}
=
C_s(\Xi)
q_{\mu\nu}
+
D_s(\Xi)
A_\mu A_\nu.
}
\]

Equivalently:

\[
\boxed{
h^{(s)}_{\mu\nu}
=
C_s(\Xi)
\left[
q_{\mu\nu}
+
b_s A_\mu A_\nu
\right].
}
\]

Use:

\[
\boxed{
C_s(\Xi)
=
\exp
\left(
\frac{2s\beta_\Xi\Xi}{M_{\rm P}}
\right),
}
\]

and:

\[
\boxed{
b_s=b_0+s b_1.
}
\]

Under:

\[
s\mapsto-s,
\qquad
\Xi\mapsto-\Xi,
\]

the two physical metrics exchange.

---

## 3. Inverse metric, determinant, and signature

By the Sherman-Morrison identity:

\[
\boxed{
h_{(s)}^{\mu\nu}
=
C_s^{-1}
\left[
q^{\mu\nu}
-
\frac{b_s}{1-b_s}
A^\mu A^\nu
\right].
}
\]

Using the matrix-determinant lemma:

\[
\boxed{
\frac{\det h^{(s)}}{\det q}
=
C_s^4
(1-b_s).
}
\]

Define:

\[
\Omega_s
=
\frac{\sqrt{-h_s}}{\sqrt{-q}}
=
C_s^2
\sqrt{1-b_s}.
\]

The invertibility and Lorentz-signature conditions are:

\[
\boxed{
C_s>0,
\qquad
1-b_s>0
\quad
\text{for both folds}.
}
\]

Since the exponential is positive, the nontrivial conditions are:

\[
\boxed{
b_0+b_1<1,
\qquad
b_0-b_1<1.
}
\]

---

## 4. Exact metric variation

Define physical stress tensors by:

\[
\delta S_m^{(s)}
=
\frac12
\int d^4x
\sqrt{-h_s}
\,
\widetilde T_{(s)}^{\mu\nu}
\,
\delta h^{(s)}_{\mu\nu}.
\]

The exact metric variation is:

\[
\boxed{
\begin{aligned}
\delta h^{(s)}_{\mu\nu}
=
&
C_s
\delta q_{\mu\nu}
+
2D_s
A_{(\mu}
\delta A_{\nu)}
\\
&
+
\left(
C_{s,\Xi}
q_{\mu\nu}
+
D_{s,\Xi}
A_\mu A_\nu
\right)
\delta\Xi.
\end{aligned}
}
\]

This yields three exact matter currents.

---

## 5. Exact Einstein-frame currents

The shared-metric stress tensor is:

\[
\boxed{
T_{(s)}^{\mu\nu}
=
\Omega_s
C_s
\widetilde T_{(s)}^{\mu\nu}.
}
\]

The aether current is:

\[
\boxed{
J_{A(s)}^\nu
=
\Omega_s
D_s
\widetilde T_{(s)}^{\mu\nu}
A_\mu.
}
\]

The fold-odd scalar current is:

\[
\boxed{
J_{\Xi(s)}
=
\frac{\Omega_s}{2}
\widetilde T_{(s)}^{\mu\nu}
\left(
C_{s,\Xi}
q_{\mu\nu}
+
D_{s,\Xi}
A_\mu A_\nu
\right).
}
\]

The coupled field equations take the schematic form:

\[
\boxed{
E_q^{\mu\nu}
=
\sum_s
T_{(s)}^{\mu\nu},
}
\]

\[
\boxed{
E_A^\mu
+
\sum_s
J_{A(s)}^\mu
=
0,
}
\]

\[
\boxed{
E_\Xi
+
\sum_s
J_{\Xi(s)}
=
0.
}
\]

The AeST scalar equation for:

\[
\varphi
\]

remains independent.

---

## 6. Exact reciprocal trace charge

For constant:

\[
b_s,
\]

one has:

\[
D_s=b_s C_s.
\]

Therefore:

\[
\frac{\partial h^{(s)}_{\mu\nu}}{\partial\Xi}
=
\frac{2s\beta_\Xi}{M_{\rm P}}
h^{(s)}_{\mu\nu}.
\]

Hence:

\[
\boxed{
J_{\Xi(s)}
=
\frac{s\beta_\Xi}{M_{\rm P}}
\Omega_s
\widetilde T_{(s)}.
}
\]

For pressureless matter:

\[
\widetilde T_{(s)}
\simeq
-\rho_s,
\]

so:

\[
\boxed{
J_{\Xi(s)}
\simeq
-
\frac{s\beta_\Xi}{M_{\rm P}}
\Omega_s
\rho_s.
}
\]

At weak coupling:

\[
\Omega_s\simeq1,
\]

and therefore:

\[
\boxed{
\sum_s
J_{\Xi(s)}
\simeq
-
\frac{\beta_\Xi}{M_{\rm P}}
\left(
\rho_+
-
\rho_-
\right).
}
\]

### Result 16.1

The reciprocal scalar source is derived exactly from the matter metrics.

It is not an inserted sign rule.

---

## 7. Exact aether source and the cone tension

For pressureless matter comoving with the background aether:

\[
\boxed{
J_{A(s)}^0
\simeq
-
\Omega_s
b_s
\rho_s.
}
\]

Choose the fold-odd disformal branch:

\[
b_0=0,
\qquad
b_s=s b_1.
\]

Then:

\[
\sum_s
J_{A(s)}^0
\]

contains a fold-odd component proportional to:

\[
\rho_+-\rho_-.
\]

This derives the longitudinal-aether source that Iteration 13 had parameterized.

But there is a catch.

On a flat:

\[
q_{\mu\nu},
\]

background, visible photons following:

\[
h^{(+)}_{\mu\nu}
=
q_{\mu\nu}
+
b_1 A_\mu A_\nu
\]

have:

\[
\boxed{
c_\gamma^2
=
1-b_1
}
\]

relative to the:

\[
q
\]

tensor cone.

Therefore:

\[
|c_\gamma/c_T-1|
\sim
|b_1|/2
\]

for small:

\[
b_1.
\]

A:

\[
10^{-15}
\]

cone gate drives:

\[
|b_1|
\]

to the same tiny scale.

### Result 16.2

A direct algebraic fold-odd aether source can be derived covariantly.

If tensors remain on the shared:

\[
q
\]

cone, multimessenger bounds suppress that direct source.

The viable route must therefore use either:

1. dynamic amplification from AeST-like mixing; or
2. a visible-frame reformulation in which positive photons and tensor waves share the same physical principal metric.

![Direct aether source versus cone mismatch](./JANUS_iteration16_direct_aether_source_vs_cone.png)

---

## 8. Foldwise exchange identity

Physical stress tensors satisfy:

\[
\widetilde\nabla_{\mu}^{(s)}
\widetilde T_{(s)}^{\mu}{}_{\nu}
=
0
\]

when the matter equations hold.

In the shared frame, each fold satisfies:

\[
\boxed{
\begin{aligned}
\nabla_\mu
T_{(s)}^{\mu}{}_{\nu}
=
&
J_{\Xi(s)}
\nabla_\nu\Xi
+
J_{A(s)}^\mu
\nabla_\nu A_\mu
\\
&
-
\nabla_\mu
\left(
J_{A(s)}^\mu
A_\nu
\right).
\end{aligned}
}
\]

### Interpretation

The folds do not exchange energy-momentum directly.

They exchange through common mediator fields.

The apparent non-conservation of an individual fold stress tensor in the shared frame is the mediator-exchange bookkeeping identity.

---

## 9. Off-shell Noether identity

For the complete covariant action:

\[
S
=
S[q,A,\varphi,\Xi,\psi_+,\psi_-],
\]

diagonal diffeomorphism invariance implies:

\[
\boxed{
\begin{aligned}
\nabla_\mu
E_q^{\mu}{}_{\nu}
=
&
E_\Xi
\nabla_\nu\Xi
+
E_\varphi
\nabla_\nu\varphi
+
E_A^\mu
\nabla_\nu A_\mu
\\
&
-
\nabla_\mu
\left(
E_A^\mu A_\nu
\right).
\end{aligned}
}
\]

On the mediator equations of motion:

\[
\nabla_\mu
E_q^{\mu}{}_{\nu}
=
0.
\]

### Result 16.3

The two-fold matter closure is compatible with the Bianchi identity.

---

# Part II — Naturalness theorem for large optical slip

## 10. Static response geometry

Let the reduced static mediator response be:

\[
\mathbf v
=
H^{-1}
\mathbf g.
\]

Let:

\[
\mathbf q_\Psi
\]

project into the Newtonian-force potential and:

\[
\mathbf q_\Phi
\]

project into the spatial metric potential.

Then:

\[
\boxed{
R_A
=
\frac{
(\mathbf q_\Psi+\mathbf q_\Phi)^T
\mathbf v
}{
2\mathbf q_\Psi^T
\mathbf v
}.
}
\]

Define the Newtonian alignment floor:

\[
\boxed{
\delta
=
\frac{
|\mathbf q_\Psi^T\mathbf v|
}{
\|\mathbf q_\Psi\|
\,
\|\mathbf v\|
}.
}
\]

Define the projection hierarchy:

\[
\boxed{
\Lambda
=
\frac{
\|\mathbf q_\Phi\|
}{
\|\mathbf q_\Psi\|
}.
}
\]

By Cauchy-Schwarz:

\[
\boxed{
|R_A|
\le
\frac12
\left(
1+
\frac{\Lambda}{\delta}
\right).
}
\]

Therefore:

\[
\boxed{
R_A\ge21
\quad\Longrightarrow\quad
\frac{\Lambda}{\delta}
\ge41.
}
\]

### Corollaries

If there is no large hierarchy:

\[
\Lambda\le1,
\]

then:

\[
\boxed{
\delta
\le
\frac1{41}
\simeq
0.02439.
}
\]

This is a few-percent Newtonian-channel cancellation.

If there is no cancellation:

\[
\delta\sim1,
\]

then:

\[
\boxed{
\Lambda
\gtrsim
41.
}
\]

This is the large spatial-potential hierarchy found in Iterations 13 and 15.

### Result 16.4

The tuning dichotomy is now a theorem:

> A large JANUS optical response requires either a large spatial-potential hierarchy, a few-percent Newtonian-force cancellation, or a mixture of both.

![Naturalness bound](./JANUS_iteration16_naturalness_bound.png)

---

# Part III — Real-catalogue adapter scaffold

## 11. Adapter schema

A reusable catalogue adapter has been generated:

- `janus_iteration16_catalog_adapter.py`

Required CSV columns:

| Column | Meaning |
|---|---|
| `ra_deg` | right ascension in degrees |
| `dec_deg` | declination in degrees |
| `z_source` | source redshift |
| `magnitude_residual` | observed magnitude residual |
| `magnitude_error` | residual uncertainty |
| `template_delta_magnitude` | predicted JANUS template value |

Optional:

| Column | Meaning |
|---|---|
| `object_id` | catalogue identifier |
| `quality_flag` | positive value retains source |

The adapter performs:

- tangent-plane projection;
- redshift selection;
- quality selection;
- weighted template-amplitude fit;
- offset fit;
- template-permutation null test;
- JSON likelihood-summary export.

---

## 12. Dipole-Repeller centre configuration

The original Dipole-Repeller reconstruction reports the full-data location in supergalactic Cartesian velocity coordinates:

\[
\boxed{
[SGX,SGY,SGZ]
=
[11,000,-6,000,10,000]
\ \mathrm{km\,s^{-1}}.
}
\]

This corresponds to:

\[
R
\simeq
16031.220
\ \mathrm{km\,s^{-1}},
\]

with supergalactic direction:

\[
\boxed{
\ell_{SG}
\simeq
-28.610460^\circ,
}
\]

\[
\boxed{
b_{SG}
\simeq
38.592908^\circ.
}
\]

The paper quotes a position-uncertainty scale of approximately:

\[
4,500
\ \mathrm{km\,s^{-1}}.
\]

Generated configuration:

- `JANUS_iteration16_dipole_repeller_center_config.json`

### Important limitation

Before applying the adapter to a real catalogue, the supergalactic centre must be transformed into the catalogue coordinate frame.

The supplied self-test uses synthetic ICRS-like coordinates only.

---

## 13. Adapter self-test

The self-test uses:

\[
50,000
\]

synthetic sources.

After the redshift and quality selections:

\[
49,020
\]

sources remain.

The weighted fit recovers:

\[
\boxed{
A
=
1.001992888
\pm
0.011179184.
}
\]

The permutation null has:

\[
\bar A_{\rm null}
=
-0.001082556,
\]

\[
\sigma_{\rm null}
=
0.011371312.
\]

The injected template is separated by:

\[
\boxed{
88.211059
}
\]

null standard deviations.

### Interpretation

This validates the adapter software path.

It is not evidence for a real JANUS lensing signal.

![Catalogue adapter null test](./JANUS_iteration16_catalog_adapter_null_test.png)

---

# Part IV — Exact path-trigravity regularity and scalar-reduction specification

## 14. Exact background retained

Retain the exact Iteration-14 finite branch:

\[
\beta_{1,1}
\beta_{2,1},
\]

with:

\[
B_{11}=1.5,
\]

and:

\[
r_1(N=0)=0.51.
\]

The exact background file is:

- `JANUS_iteration14_path_trigravity_exact_background.csv`

Iteration 16 adds regularity diagnostics.

---

## 15. Background regularity diagnostics

The exact ODE denominator is:

\[
\boxed{
D_{\rm ODE}
=
1
-
12B_{11}
r_1^3r_2
+
3r_1^2
(1+3r_2^2).
}
\]

The lapse ratios are:

\[
\frac{N_1}{a}
=
r_1+r_1',
\]

\[
\frac{N_2}{a}
=
r_1r_2
+
r_1'r_2
+
r_1r_2'.
\]

Across the integrated interval:

\[
-5.000000
\le
N
\le
3.000000,
\]

the numerical diagnostics are:

| Quantity | Value |
|---|---:|
| minimum \(|r_1r_2|\) | 0.000000000e+00 |
| minimum \(|D_{\rm ODE}|\) | 3.898946510e-02 |
| minimum \(N_1/a\) | 1.908565727e-06 |
| minimum \(N_2/a\) | -1.556300983e-08 |
| all \(N_1/a>0\) | True |
| all \(N_2/a>0\) | False |
| all \(|D_{\rm ODE}|>10^{-8}\) | True |

### Result 16.5

The selected exact background remains regular across the integrated interval.

This is a background result.

It does not prove scalar perturbation stability.

![Exact trigravity background regularity](./JANUS_iteration16_trigravity_background_regularity.png)

---

## 16. Scalar perturbation inventory

For each metric:

\[
i
\in
\{+,0,-\},
\]

declare:

\[
\boxed{
\begin{aligned}
ds_i^2
=
&
-
N_i^2
(1+2A_i)
dt^2
+
2N_i a_i
\partial_jB_i
dt\,dx^j
\\
&
+
a_i^2
\left[
(1+2\psi_i)
\delta_{jk}
+
2\partial_j\partial_kE_i
\right]
dx^jdx^k.
\end{aligned}
}
\]

The scalar variables are:

| Metric | Lapse | Shift | Curvature | Spatial shear |
|---|---|---|---|---|
| visible \(g_+\) | \(A_+\) | \(B_+\) | \(\psi_+\) | \(E_+\) |
| middle \(g_0\) | \(A_0\) | \(B_0\) | \(\psi_0\) | \(E_0\) |
| hidden \(g_-\) | \(A_-\) | \(B_-\) | \(\psi_-\) | \(E_-\) |

Diagonal scalar diffeomorphisms remove two combinations.

The six lapse and shift perturbations are nondynamical constraint variables.

Two physical gravitational scalar helicity-0 modes remain after gauge fixing and constraint elimination.

---

## 17. Schur-complement reduction

Split the scalar variables into:

- dynamical:
  \[
  \mathbf q;
  \]
- constraints:
  \[
  \mathbf n.
  \]

The quadratic action has block form:

\[
\boxed{
S^{(2)}
=
\frac12
\int
\left[
\dot{\mathbf q}^T
K_{qq}
\dot{\mathbf q}
-
\mathbf q^T
G_{qq}
\mathbf q
+
2\mathbf n^T
C_q
\mathbf q
+
\mathbf n^T
N_{nn}
\mathbf n
\right].
}
\]

The constraints satisfy:

\[
\boxed{
\mathbf n_*
=
-
N_{nn}^{-1}
C_q
\mathbf q.
}
\]

The reduced operator is:

\[
\boxed{
\mathcal O_{\rm red}
=
\mathcal O_{qq}
-
C_q^T
N_{nn}^{-1}
C_q.
}
\]

Hence:

\[
\boxed{
K_{\rm red}
=
K_{qq}
-
K_{qn}
K_{nn}^{-1}
K_{nq},
}
\]

\[
\boxed{
G_{\rm red}
=
G_{qq}
-
G_{qn}
G_{nn}^{-1}
G_{nq}.
}
\]

A machine-readable specification has been generated:

- `janus_iteration16_trigravity_symbolic_spec.py`

---

## 18. Remaining trigravity wall

The scalar variable inventory and reduction engine are now explicit.

The missing work is narrower but still substantial:

1. transcribe the complete path-trigravity interaction potential;
2. expand it to second order around the exact evolving branch;
3. assemble:
   \[
   K_{qq},
   \quad
   G_{qq},
   \quad
   K_{qn},
   \quad
   G_{qn},
   \quad
   K_{nn},
   \quad
   G_{nn};
   \]
4. eliminate constraints;
5. evaluate:
   \[
   K_{\rm red}(N,k),
   \]
   \[
   G_{\rm red}(N,k),
   \]
   \[
   c_s^2(N,k).
   \]

A recent arbitrary-background perturbation formalism for dRGT-type massive gravity explicitly generalises to multiple interacting metrics. It is the appropriate implementation route for this engine.

### Honest status

The exact scalar Hessian has not yet been produced.

The report supplies the covariant specification and the executable reduction skeleton.

---

# Part V — Updated JANUS verdict

## 19. What Iteration 16 resolves

Iteration 16 establishes:

1. exact two-fold matter-metric variation;
2. exact shared-frame metric stress tensor;
3. exact aether current;
4. exact reciprocal fold-odd scalar trace current;
5. foldwise mediator-exchange identity;
6. total off-shell Noether identity;
7. direct derivation of the previously parameterised fold-odd aether source;
8. cone-suppression of the direct algebraic aether-source route;
9. a theorem quantifying the hierarchy-or-cancellation dilemma for:
   \[
   R_A\ge21;
   \]
10. a reusable real-catalogue adapter;
11. exact path-trigravity background regularity diagnostics;
12. a machine-readable scalar perturbation and Schur-reduction specification.

---

## 20. What remains unresolved

### Optical closure

Still missing:

- a visible-frame action that produces:
  \[
  R_A\ge21
  \]
  dynamically;
- its full scalar Hessian;
- radiative stability;
- preferred-frame constraints;
- binary-pulsar constraints;
- strong-field causal-horizon analysis.

### Real catalogue confrontation

Still missing:

- catalogue selection;
- supergalactic-to-survey coordinate transformation;
- photometric calibration;
- foreground modelling;
- real survey masks;
- covariance and systematics;
- observational likelihood.

### Trigravity

Still missing:

- complete second-order path-potential expansion;
- exact scalar coefficient blocks;
- exact reduced kinetic and gradient matrices;
- sound speeds;
- strong-coupling boundaries.

---

## 21. Updated ranking

| Rank | Route | Verdict |
|---:|---|---|
| 1 | Visible-frame AeST-like fold-odd completion with dynamically amplified optical slip | exact matter currents derived; dynamic healthy slip remains open |
| 2 | Hybrid heavy-even / k-mouflage-odd paired scalar | strongest implementable reciprocal scalar prototype |
| 3 | Exact-background path trigravity finite branch | background regular; exact scalar Hessian engine specified but not completed |
| 4 | Minimal pure Einstein-aether longitudinal mode | stable but optically insufficient |
| 5 | Direct disformal aether-source route on shared tensor metric | covariantly derivable but multimessenger-suppressed |
| 6 | Photon-only algebraic disformal slip | ruled out unless tensor principal metric moves with photon metric |
| 7 | Standard inverse-power chameleon | local module only |
| 8 | One-field opposite-charge symmetron | rejected |

---

# Part VI — Iteration 17 work package

## Iteration 17 — Full visible-frame scalar reduction and arbitrary-background multigravity engine

### Workstream A — Visible-frame AeST reduction

Start from:

\[
S_{\rm core}
[q,A,\varphi]
+
S_\Xi[q,\Xi]
+
\sum_s
S_m^{(s)}[\psi_s,h_s].
\]

Derive:

- the Minkowski scalar quadratic action;
- the FLRW scalar quadratic action;
- the constraint equations;
- the exact reduced kinetic matrix;
- the exact reduced gradient matrix;
- the static source-response matrix;
- the dynamically generated:
  \[
  q_{\Psi A},
  \qquad
  q_{\Phi A};
  \]
- the achievable:
  \[
  R_A;
  \]
- radiative and strong-field constraints.

### Workstream B — Catalogue deployment

Use:

- `janus_iteration16_catalog_adapter.py`

with a selected survey catalogue.

Add:

- supergalactic-to-catalogue coordinate transformation;
- configurable masks;
- random-point controls;
- rotation nulls;
- covariance blocks;
- catalogue-likelihood export.

### Workstream C — Wood-formalism implementation

Implement the arbitrary-background multigravity perturbation engine using the vielbein-to-metric formalism.

For the exact:

\[
\beta_{1,1}
\beta_{2,1}
\]

branch:

- expand the potential;
- build scalar coefficient blocks;
- perform the Schur reduction;
- output:
  \[
  K_{\rm red}(N,k),
  \]
  \[
  G_{\rm red}(N,k),
  \]
  \[
  c_s^2(N,k).
  \]

---

# References

1. Constantinos Skordis and Tom Zlosnik, *A new relativistic theory for Modified Newtonian Dynamics*, arXiv:2007.00082.  
   https://arxiv.org/abs/2007.00082

2. Constantinos Skordis and Tom Zlosnik, *Aether scalar tensor theory: Linear stability on Minkowski space*, arXiv:2109.13287.  
   https://arxiv.org/abs/2109.13287

3. Marianthi Bataki, Constantinos Skordis and Tom Zlosnik, *Aether scalar tensor theory: Hamiltonian Formalism*, arXiv:2307.15126.  
   https://arxiv.org/abs/2307.15126

4. Peter Verwayen, Constantinos Skordis and Céline Bœhm, *Aether Scalar Tensor theory: Quasistatic spherical solutions and their phenomenology*, arXiv:2304.05134.  
   https://arxiv.org/abs/2304.05134

5. C. Reyes and J. Sakstein, *Neutron Stars in Aether Scalar-Tensor Theory*, arXiv:2406.18225.  
   https://arxiv.org/abs/2406.18225

6. C. Reyes and J. Sakstein, *Slowly Rotating Neutron Stars in Aether Scalar-Tensor Theory*, arXiv:2505.03527.  
   https://arxiv.org/abs/2505.03527

7. Constantinos Skordis and David M. J. Vokrouhlicky, *Stealth black holes in Aether Scalar Tensor theory*, arXiv:2412.15395.  
   https://arxiv.org/abs/2412.15395

8. Yu-Qi Dong, Shinji Mukohyama and Yu-Xiao Liu, *Propagation and polarization of gravitational waves on curved spacetime backgrounds in Einstein-Æther theory*, arXiv:2601.13061.  
   https://arxiv.org/abs/2601.13061

9. Walter Arata, Stefano Liberati and Giulio Neri, *A Covariant Phase Space Approach to Einstein-Æther Gravity*, arXiv:2603.28851.  
   https://arxiv.org/abs/2603.28851

10. Massimo Vaglio et al., *Constraints on Einstein-aether gravity from the precision timing of PSR J1738+0333*, arXiv:2605.01436.  
    https://arxiv.org/abs/2605.01436

11. Yehuda Hoffman, Daniel Pomarède, R. Brent Tully and Hélène Courtois, *The Dipole Repeller*, arXiv:1702.02483.  
    https://arxiv.org/abs/1702.02483

12. Marvin Lüben, Yashar Akrami, Luca Amendola and Adam R. Solomon, *Aller guten Dinge sind drei: Cosmology with three interacting spin-2 fields*, arXiv:1604.04285.  
    https://arxiv.org/abs/1604.04285

13. Kieran Wood, *New formalism for perturbations of massive gravity theories around arbitrary background spacetimes*, arXiv:2509.15055.  
    https://arxiv.org/abs/2509.15055

---

# Generated exports

## Main Markdown files

- `/mnt/data/JANUS_iteration_16_covariant_source_closure_and_multimetric_scalar_reduction.md`
- `/mnt/data/JANUS_project_dossier_v17_complemented.md`

## Reproducible code

- `/mnt/data/janus_iteration16_catalog_adapter.py`
- `/mnt/data/janus_iteration16_trigravity_symbolic_spec.py`

## Machine-readable outputs

- `/mnt/data/JANUS_iteration16_covariant_source_audit.json`
- `/mnt/data/JANUS_iteration16_fold_metric_parameter_scan.csv`
- `/mnt/data/JANUS_iteration16_catalog_adapter_self_test_input.csv`
- `/mnt/data/JANUS_iteration16_catalog_adapter_self_test_summary.csv`
- `/mnt/data/JANUS_iteration16_dipole_repeller_center_config.json`
- `/mnt/data/JANUS_iteration16_trigravity_background_regularity.csv`
- `/mnt/data/JANUS_iteration16_trigravity_background_regularity_summary.json`

## Figures

- `/mnt/data/JANUS_iteration16_direct_aether_source_vs_cone.png`
- `/mnt/data/JANUS_iteration16_naturalness_bound.png`
- `/mnt/data/JANUS_iteration16_catalog_adapter_null_test.png`
- `/mnt/data/JANUS_iteration16_trigravity_background_regularity.png`

## Package

- `/mnt/data/JANUS_iteration16_package.zip`

# JANUS Project — Iteration 5

## Formal architecture registry and branch-by-branch audit protocol

**Project:** JANUS  
**Iteration:** 5  
**Status:** Completed research checkpoint  
**Date:** 2026-05-30  
**Purpose:** Convert the broad architecture survey into an indexed research registry, define a reusable audit protocol, and perform the first deep mathematical audits of five high-priority retained branches:
1. tree-structured trimetric gravity;
2. scalar-vector-tensor completion;
3. explicit fold-map kernel;
4. two-brane bulk-mediated gravity;
5. metric-affine two-sector gravity.

---

# 1. Research posture

Iteration 4 established that the JANUS programme must not narrow prematurely to one favored Lagrangian.

Iteration 5 turns that principle into an operational method.

A literally exhaustive list of all possible Lagrangians is impossible because the effective-field-theory space is infinite. The correct operational notion of exhaustiveness is:

1. classify every major architecture family;
2. state its independent fields and symmetries;
3. identify theorem-level no-go boundaries;
4. retain every branch not decisively excluded;
5. audit retained branches through the same mathematical gates;
6. separate faithful JANUS completions from extended JANUS-inspired models and mere phenomenological alternatives.

This document is therefore both:

- a formal registry;
- a reusable audit protocol;
- a first set of deep branch analyses.

---

# 2. Faithfulness levels

| Level | Definition |
|---|---|
| **Level I — Faithful JANUS completion** | Retains reciprocal dynamical folds, two gravitational sectors, and the intended like-attraction / unlike-repulsion law. |
| **Level II — JANUS-inspired extension** | Adds fields, metrics, dimensions, nonlocal kernels, preferred-frame structures, or alternative geometric variables while preserving part of the JANUS target. |
| **Level III — Phenomenological alternative** | Reproduces one or more JANUS observables, such as acceleration, voids, altered clustering, or lensing, without preserving the published ontology. |

A branch may occupy more than one level depending on how it is implemented.

---

# 3. Verdict vocabulary

| Verdict | Meaning |
|---|---|
| **Excluded** | A theorem, explicit contradiction, or unavoidable instability rules out the branch under its defining assumptions. |
| **Conditionally excluded** | The branch fails when a declared set of assumptions holds. It may reopen outside those assumptions. |
| **Insufficient as stated** | The proposal is too incomplete to audit decisively. |
| **Retained benchmark** | The theory is mathematically useful as a control model even if it is not a JANUS completion. |
| **Open route** | The architecture remains viable enough to deserve explicit calculation. |
| **Phenomenological only** | Useful for simulations or data fitting, but not yet a fundamental theory. |

---

# 4. Evidence hierarchy

Each registry claim is tagged implicitly according to the following hierarchy.

| Evidence class | Meaning |
|---|---|
| **T — Theorem-level** | Proven under explicit assumptions. |
| **D — Derived here** | Algebraic or variational result explicitly derived in this JANUS dossier. |
| **L — Literature-supported** | Supported by cited primary literature but not rederived fully here. |
| **P — Proposal** | A mathematically explicit route that still requires calculation. |
| **S — Speculative** | Conceptually possible, but too undeveloped for a serious verdict. |

---

# 5. Universal audit record schema

Every retained branch must eventually receive the following record.

| Field | Required content |
|---|---|
| Registry ID | Stable branch identifier |
| Architecture name | Short descriptive name |
| Faithfulness level | Level I, II, or III |
| Independent fields | Metrics, connections, scalars, vectors, branes, kernels, matter fields |
| Action template | Explicit action or the minimal form needed to define the branch |
| Symmetry group | Diffeomorphisms, gauge symmetries, preferred foliation, higher-dimensional symmetry |
| Propagating degrees of freedom | Tensor, vector, scalar, Kaluza-Klein, radion, or nonlocal modes |
| Stability conditions | Kinetic signs, constraints, degeneracy, hyperbolicity, cutoff |
| Known no-go boundaries | Applicable theorems or generic failure modes |
| JANUS weak-field status | Whether the matrix \(Q_{\rm J}\) is derived, possible, absent, or unknown |
| Lensing status | Derived, tunable, absent, or unknown |
| Cosmology status | Background and perturbation equations available or missing |
| Observational constraints | Local gravity, WEP, GW, CMB, BAO, structure, antimatter tests |
| Next explicit calculation | The next mathematical deliverable |
| Verdict | Excluded, conditional, incomplete, benchmark, or open |

---

# 6. JANUS weak-field target

The target response matrix is:

\[
Q_{\rm J}
=
\begin{pmatrix}
1 & -1\\
-1 & 1
\end{pmatrix}.
\tag{6.1}
\]

It factorizes:

\[
Q_{\rm J}
=
q_{\rm J}q_{\rm J}^{\mathsf T},
\qquad
q_{\rm J}
=
\begin{pmatrix}
1\\
-1
\end{pmatrix}.
\tag{6.2}
\]

Its eigenvalues are:

\[
0,
\qquad
2.
\tag{6.3}
\]

Therefore:

\[
Q_{\rm J}\succeq0.
\tag{6.4}
\]

This is a crucial structural result from Iterations 2 and 3:

> The JANUS Newtonian sign pattern does not require a negative-energy mediator. It can arise from a healthy mediator coupled with opposite effective charges.

The hard problem is the relativistic embedding.

---

# 7. Registry overview

The registry below contains every retained or diagnostically important architecture family identified so far.

## 7.1. Spin-2 and multimetric sector

| ID | Architecture | Level | Current verdict | Next decisive calculation |
|---|---|---:|---|---|
| A1 | Literal 2024 JANUS two-metric action | I | Insufficient as stated | Full dependency graph, cross-variations, sign-normalized quadratic action |
| A2 | Generic algebraic bimetric potential | I | Excluded generically | None unless Hassan-Rosen tuned |
| A3 | Positive-kinetic Hassan-Rosen bigravity | I / II | Retained benchmark | Extended weak-field and cosmological comparison |
| A4 | Opposite-sign Hassan-Rosen-type branch | I / II | Conditionally excluded | Reopen only if physical sign normalization changes |
| A5 | Partially massless bimetric gravity | II | Open but constrained | Nonlinear symmetry and matter-coupling audit |
| A6 | Tree trimetric / multimetric gravity | II | Open, high priority | Explicit graph-Laplacian response matrix |
| A7 | Multivielbein gravity | II | Open, constrained | Matter coupling and symmetric-vielbein audit |
| A8 | Composite effective metric | II | Open with cutoff or completion | Physical matter metric, photon metric, cutoff |
| A9 | Direct double minimal matter coupling | II | Excluded generically | None |
| A10 | Separate matter sectors | I ingredient | Retained ingredient | Supply interaction architecture |
| A11 | New local Lorentz-invariant two-derivative kinetic mixing | II | Conditionally excluded | Reopen only outside no-go assumptions |
| A12 | Nondynamical second metric | II | Open alternative, not faithful | Reciprocal-force replacement |
| A13 | Bimetric MOND / BIMOND-like route | II / III | Open comparative route | Stability and JANUS-sign comparison |
| A14 | Clockwork and deconstructed multigravity | II | Open | Graph spectrum and continuum-limit audit |

## 7.2. Additional mediator fields

| ID | Architecture | Level | Current verdict | Next decisive calculation |
|---|---|---:|---|---|
| B1 | Canonical scalar mediator | II | Open, high priority | Full scalar-tensor completion and screening |
| B2 | Brans-Dicke / conformal scalar-tensor | II / III | Open but tightly constrained | PPN, lensing, and charge assignment |
| B3 | Horndeski / luminal Horndeski | II / III | Open | Stable opposite-charge branch |
| B4 | Beyond-Horndeski / DHOST | II / III | Open | Degeneracy and matter-coupling audit |
| B5 | Multi-scalar / bi-scalar | II | Open | Split sign, screening, and lensing functions |
| B6 | Canonical vector mediator | II | Excluded as direct sign match | None unless noncanonical |
| B7 | Generalized Proca / beyond-Proca | II / III | Open but stability-sensitive | Hyperbolicity and sign matrix |
| B8 | Einstein-aether | II / III | Open comparative route | Preferred-frame constraints |
| B9 | TeVeS-like scalar-vector-tensor | II / III | Open, high priority | Dual-sector physical metrics |
| B10 | AeST-like scalar-vector-tensor | II / III | Open, high priority | Dual-sector extension and low-\(k\) stability |
| B11 | Higher-form mediator | II | Open low priority | Derive static sign matrix |

## 7.3. Alternative geometric variables

| ID | Architecture | Level | Current verdict | Next decisive calculation |
|---|---|---:|---|---|
| C1 | Metric-affine two-sector gravity | II | Open, high priority | Independent-connection variation and weak-field modes |
| C2 | Bimetric-affine quadratic gravity | II | Retained benchmark extension | JANUS sign-law audit |
| C3 | Palatini / hybrid metric-Palatini | II / III | Open | Matter and connection stability |
| C4 | Teleparallel two-sector gravity | II / III | Open | Torsion-mediated response matrix |
| C5 | Symmetric-teleparallel two-sector gravity | II / III | Open | Nonmetricity-mediated response matrix |
| C6 | Einstein-Cartan / torsion sector | II | Open | Spin-source and cosmological role |

## 7.4. Higher-derivative and nonlocal sector

| ID | Architecture | Level | Current verdict | Next decisive calculation |
|---|---|---:|---|---|
| D1 | Local quadratic curvature gravity | II / III | EFT only unless spectrally controlled | Pole and residue audit |
| D2 | Lovelock / Gauss-Bonnet parent theory | II | Open through extra dimensions or scalars | Dimensional reduction |
| D3 | Degenerate higher-order gravity | II / III | Open | Hessian degeneracy proof |
| D4 | Infinite-derivative ghost-free gravity | II | Open | Kernel pole structure and causal prescription |
| D5 | Explicit bilocal fold kernel | I / II | Open, high priority | Covariance, spectral origin, causal variation |
| D6 | EFT of dark energy / modified gravity | III tool | Mandatory testing framework | Map each retained branch to EFT functions |

## 7.5. Extra-dimensional and brane sector

| ID | Architecture | Level | Current verdict | Next decisive calculation |
|---|---|---:|---|---|
| E1 | Kaluza-Klein tower | II | Open | Mode-sum response matrix |
| E2 | Dimensional deconstruction | II | Open, high priority | Preserve lapse and derive scalar-tensor multigravity |
| E3 | Randall-Sundrum two-brane | II | Open | Tensor and radion exchange matrix |
| E4 | Stabilized mirror-brane model | II | Open, high priority | Brane-to-brane Green function and radion stability |
| E5 | DGP leakage model | III | Open comparative route | Ghost and crossover audit |
| E6 | Multi-brane chain | II | Open | Mode localization and graph analogue |

## 7.6. Sheets, maps, hidden sectors, and phenomenology

| ID | Architecture | Level | Current verdict | Next decisive calculation |
|---|---|---:|---|---|
| F1 | Explicit diffeomorphic fold map | I / II | Open, high priority | Bitensor kernel and Noether identity |
| F2 | CPT-symmetric two-sheeted cosmology | II comparative | Retained comparison | Map similarities and differences |
| F3 | Discrete internal dimension | II | Open low priority | Spectral action and spin-2 content |
| G1 | Interacting dark sector in GR | III | Open comparative route | Fit target observables |
| G2 | Effective negative-mass fluid | III | Phenomenological only | Relativistic completion |
| G3 | Dirac-Milne antimatter cosmology | III | Strongly constrained | Respect ALPHA-g result |
| G4 | Hidden mirror matter sector | II / III | Open | Portal and structure-formation audit |
| G5 | Hořava-type Lorentz-violating gravity | II / III | Open outside Lorentz no-go domain | Scalar mode and PPN |
| G6 | Emergent / analogue gravity | III | Speculative | Microscopic action |

---

# 8. Reusable branch audit protocol

Every deep audit should follow the same sequence.

## Phase 1 — Declare the ontology

List:

- spacetime manifolds;
- metrics;
- connections;
- matter fields;
- mediator fields;
- maps between manifolds;
- physical metric seen by photons;
- physical metric seen by each matter sector.

## Phase 2 — Write the complete action

No placeholder tensors are allowed.

The action must identify:

- all kinetic terms;
- all interaction terms;
- all boundary terms;
- all nonlocal kernels;
- all brane actions;
- all source couplings.

## Phase 3 — Vary every independent field

Compute:

\[
\frac{\delta S}{\delta\Phi_A}=0
\tag{8.1}
\]

for every field \(\Phi_A\).

## Phase 4 — Derive symmetry identities

From the declared gauge symmetries, derive:

- Bianchi identities;
- Noether identities;
- constraint equations;
- conservation laws.

## Phase 5 — Count propagating degrees of freedom

Perform:

- Hamiltonian count where possible;
- quadratic kinetic-matrix count;
- characteristic-cone analysis;
- strong-coupling assessment.

## Phase 6 — Compute the weak-field response matrix

For sources:

\[
\rho_A,
\tag{8.2}
\]

derive:

\[
\nabla^2\Phi_A
=
4\pi
\sum_B
G_{AB}(r)\rho_B.
\tag{8.3}
\]

Compare:

\[
G_{AB}(r)
\tag{8.4}
\]

with:

\[
GQ_{\rm J}.
\tag{8.5}
\]

## Phase 7 — Derive lensing

Identify the photon metric and calculate:

- null geodesics;
- metric slip;
- convergence;
- shear;
- possible negative-lensing signatures.

## Phase 8 — Derive cosmology

Calculate:

- FLRW backgrounds;
- scalar perturbations;
- vector perturbations;
- tensor perturbations;
- growth;
- CMB;
- BAO;
- supernova distances;
- GW propagation.

## Phase 9 — Confront local tests

At minimum:

- WEP;
- inverse-square-law tests;
- Cassini PPN;
- lunar laser ranging;
- binary pulsars;
- GW170817-like tensor-speed constraints;
- antimatter experiments if ordinary antimatter is implicated.

## Phase 10 — Record verdict and next calculation

Each branch receives:

- proven facts;
- conditional findings;
- unknowns;
- escape routes;
- next deliverable.

---

# Part I — Deep audit 1: tree-structured trimetric gravity

# 9. Architecture A6 — Tree trimetric gravity

## 9.1. Motivation

A trimetric theory introduces three dynamical metrics:

\[
g^{(0)}_{\mu\nu},
\qquad
g^{(+)}_{\mu\nu},
\qquad
g^{(-)}_{\mu\nu}.
\tag{9.1}
\]

A JANUS-inspired assignment may be:

| Metric | Role |
|---|---|
| \(g^{(+)}_{\mu\nu}\) | positive-sector matter metric |
| \(g^{(-)}_{\mu\nu}\) | negative-sector matter metric |
| \(g^{(0)}_{\mu\nu}\) | mediator, photon, or shared geometric metric |

The graph is chosen as a tree:

\[
g^{(+)}
\longleftrightarrow
g^{(0)}
\longleftrightarrow
g^{(-)}.
\tag{9.2}
\]

No direct edge joins:

\[
g^{(+)}
\quad\text{and}\quad
g^{(-)}.
\tag{9.3}
\]

This avoids the simplest metric interaction cycle.

Nomura and Soda showed that generic trimetric gravity contains a ghost, while deleting one pairwise interaction can recover a ghost-free structure. Scargill, Noller, and Ferreira later demonstrated dangerous higher-derivative terms for cycles in multimetric theory graphs. More recent work by Flinckman and Hassan states that graph-built multigravity interactions satisfy necessary ghost-free conditions when their graphs have tree structure.

---

## 9.2. Action template

Let:

\[
I
=
\{0,+,-\}.
\tag{9.4}
\]

Write:

\[
\begin{aligned}
S_{\rm tree}
={}&
\sum_{i\in I}
\frac{M_i^2}{2}
\int d^4x
\sqrt{-g^{(i)}}
R\left(g^{(i)}\right)
\\
&-
\sum_{e\in E}
m_e^2M_e^2
\int d^4x
\sqrt{-g^{(s(e))}}
\sum_{n=0}^{4}
\beta_{e,n}
e_n
\left(
\sqrt{
\left(g^{(s(e))}\right)^{-1}
g^{(t(e))}
}
\right)
\\
&+
S_+
\left[
g^{(+)},
\psi_+
\right]
+
S_-
\left[
g^{(-)},
\psi_-
\right]
+
S_\gamma
\left[
g^{(\gamma)},
A_\mu
\right].
\end{aligned}
\tag{9.5}
\]

The tree edges are:

\[
E
=
\{
(+,0),
(0,-)
\}.
\tag{9.6}
\]

The photon metric:

\[
g^{(\gamma)}
\tag{9.7}
\]

must be declared explicitly. It could be:

- \(g^{(+)}\);
- \(g^{(0)}\);
- a composite effective metric.

---

## 9.3. Linear transverse-traceless mass matrix

Expand around a common proportional background:

\[
g^{(i)}_{\mu\nu}
=
\bar g_{\mu\nu}
+
\frac{1}{M_i}
h^{(i)}_{\mu\nu}.
\tag{9.8}
\]

For transverse-traceless modes, a pairwise Hassan-Rosen edge contributes a Fierz-Pauli-type difference term:

\[
\mathcal L_{{\rm mass},e}^{\rm TT}
=
-\frac{\mu_e^2}{8}
\left(
\frac{
h_{ij}^{(s(e)),{\rm TT}}
}{
M_{s(e)}
}
-
\frac{
h_{ij}^{(t(e)),{\rm TT}}
}{
M_{t(e)}
}
\right)^2.
\tag{9.9}
\]

Define the field vector:

\[
\mathbf h
=
\begin{pmatrix}
h^{(+)}\\
h^{(0)}\\
h^{(-)}
\end{pmatrix}.
\tag{9.10}
\]

Define a weighted incidence matrix:

\[
B
=
\begin{pmatrix}
1/M_+ & -1/M_0 & 0\\
0 & 1/M_0 & -1/M_-
\end{pmatrix}.
\tag{9.11}
\]

Define positive edge weights:

\[
W
=
\begin{pmatrix}
\mu_{+0}^2 & 0\\
0 & \mu_{0-}^2
\end{pmatrix}.
\tag{9.12}
\]

Then the transverse-traceless mass matrix is:

\[
\boxed{
\mathsf M^2_{\rm TT}
=
B^{\mathsf T}
WB
}
\tag{9.13}
\]

Because:

\[
W\succeq0,
\tag{9.14}
\]

one has:

\[
\mathsf M^2_{\rm TT}\succeq0.
\tag{9.15}
\]

For a connected tree with three vertices:

\[
\operatorname{rank}(B)=2.
\tag{9.16}
\]

Therefore:

\[
\operatorname{rank}
\left(
\mathsf M^2_{\rm TT}
\right)
=
2.
\tag{9.17}
\]

There is one null eigenvector and two massive modes.

---

## 9.4. Universal massless mode

Solve:

\[
B\mathbf v_0=0.
\tag{9.18}
\]

From:

\[
\frac{v_+}{M_+}
-
\frac{v_0}{M_0}
=
0,
\tag{9.19}
\]

and:

\[
\frac{v_0}{M_0}
-
\frac{v_-}{M_-}
=
0,
\tag{9.20}
\]

one obtains:

\[
\boxed{
\mathbf v_0
\propto
\begin{pmatrix}
M_+\\
M_0\\
M_-
\end{pmatrix}
}
\tag{9.21}
\]

Normalize with:

\[
M_{\rm tot}
=
\sqrt{
M_+^2
+
M_0^2
+
M_-^2
}.
\tag{9.22}
\]

Then the massless mode is:

\[
H^{(0)}_{\mu\nu}
=
\frac{
M_+h^{(+)}_{\mu\nu}
+
M_0h^{(0)}_{\mu\nu}
+
M_-h^{(-)}_{\mu\nu}
}{
M_{\rm tot}
}.
\tag{9.23}
\]

---

## 9.5. Matter coupling to the massless mode

The linear source interaction is:

\[
\mathcal L_{\rm src}
=
\frac12
\left[
\frac{
h^{(+)}_{\mu\nu}
}{
M_+
}
T_+^{\mu\nu}
+
\frac{
h^{(-)}_{\mu\nu}
}{
M_-
}
T_-^{\mu\nu}
\right].
\tag{9.24}
\]

Project the two metric fluctuations onto the massless eigenvector:

\[
h^{(+)}_{\mu\nu}
\supset
\frac{M_+}{M_{\rm tot}}
H^{(0)}_{\mu\nu},
\tag{9.25}
\]

\[
h^{(-)}_{\mu\nu}
\supset
\frac{M_-}{M_{\rm tot}}
H^{(0)}_{\mu\nu}.
\tag{9.26}
\]

Therefore:

\[
\boxed{
\mathcal L_{\rm src}^{(0)}
=
\frac{
1
}{
2M_{\rm tot}
}
H^{(0)}_{\mu\nu}
\left(
T_+^{\mu\nu}
+
T_-^{\mu\nu}
\right)
}
\tag{9.27}
\]

The healthy massless graviton couples with the same sign to both sectors.

---

## 9.6. Long-range response theorem for positive-kinetic tree multigravity

Let the massive modes have masses:

\[
m_a>0,
\qquad
a=1,2.
\tag{9.28}
\]

The static response matrix between matter sectors has the spectral form:

\[
\boxed{
\boldsymbol G(r)
=
\frac{1}{4\pi r}
\left[
\mathbf c_0\mathbf c_0^{\mathsf T}
+
\sum_{a=1}^{2}
e^{-m_ar}
\mathbf c_a\mathbf c_a^{\mathsf T}
\right]
}
\tag{9.29}
\]

up to the spin-2 projector coefficients appropriate to the nonrelativistic limit.

For the massless mode:

\[
\mathbf c_0
\propto
\begin{pmatrix}
1\\
1
\end{pmatrix}.
\tag{9.30}
\]

Hence:

\[
\mathbf c_0
\mathbf c_0^{\mathsf T}
\propto
\begin{pmatrix}
1&1\\
1&1
\end{pmatrix}.
\tag{9.31}
\]

As:

\[
r\rightarrow\infty,
\tag{9.32}
\]

the massive terms vanish:

\[
e^{-m_ar}
\rightarrow0.
\tag{9.33}
\]

Thus:

\[
\boxed{
\boldsymbol G(r)
\longrightarrow
\frac{\text{positive constant}}{r}
\begin{pmatrix}
1&1\\
1&1
\end{pmatrix}
}
\tag{9.34}
\]

The long-range cross-sector interaction is attractive.

### Theorem

A connected positive-kinetic tree multimetric theory with ordinary separate minimal matter couplings cannot generate universal asymptotic JANUS repulsion solely through its healthy spin-2 sector.

### Escape conditions

At least one additional ingredient is required:

1. decouple one matter sector from the universal massless mode;
2. introduce opposite effective charges through a scalar or other mediator;
3. use a composite matter metric engineered to cancel the massless coupling;
4. invoke boundary conditions or a parent theory changing the mode spectrum;
5. introduce a nonlocal kernel;
6. leave the positive-kinetic assumptions.

---

## 9.7. Trimetric verdict

| Field | Record |
|---|---|
| Registry ID | A6 |
| Faithfulness | Level II, potentially Level I with additional structure |
| Independent fields | Three metrics, two matter sectors, photon field |
| Symmetry | Diagonal diffeomorphism invariance after interactions |
| Healthy spectrum | One massless and two massive spin-2 modes for a connected healthy tree |
| No-go boundary | Cyclic metric graphs generically revive ghost-like instabilities |
| JANUS sign law | Not universal asymptotically with ordinary minimal matter couplings |
| Lensing | Depends on photon metric |
| Verdict | **Open building block, not sufficient alone** |
| Next calculation | Choose explicit parameters and derive the full \(2\times2\) response matrix including both massive modes |

---

# Part II — Deep audit 2: scalar-vector-tensor completion

# 10. Architecture B9/B10 — Dual-sector scalar-vector-tensor gravity

## 10.1. Why this route matters

A scalar-only mediator can generate:

\[
Q_{\rm J}.
\tag{10.1}
\]

But a scalar-only conformal coupling does not automatically generate the required lensing behavior.

A scalar-vector-tensor architecture provides a larger but coherent design space:

- the scalar can carry opposite sector charges;
- the vector can define a preferred timelike direction;
- a non-conformal physical metric can affect photon trajectories;
- nonlinear functions can screen local forces;
- cosmological perturbations can mimic dark matter-like clustering.

TeVeS and AeST are not JANUS theories. They are architectural benchmarks showing that the lensing problem must be solved through a declared physical metric, not hand-waved after the force law is written.

---

## 10.2. Field content

Take:

\[
g_{\mu\nu},
\tag{10.2}
\]

\[
A_\mu,
\tag{10.3}
\]

\[
\varphi,
\tag{10.4}
\]

\[
\lambda,
\tag{10.5}
\]

where \(\lambda\) enforces a vector norm constraint.

For the mostly-plus convention one may use:

\[
A_\mu A^\mu=-1.
\tag{10.6}
\]

---

## 10.3. General action template

A broad scalar-vector-tensor template is:

\[
\begin{aligned}
S_{\rm SVT}
={}&
\frac{M_{\rm P}^2}{2}
\int d^4x
\sqrt{-g}
\Big[
R
-
\frac{K_A}{2}
F_{\mu\nu}F^{\mu\nu}
\\
&\qquad
-
K_\varphi(X,Y,Z)
+
\lambda
\left(
A_\mu A^\mu+1
\right)
\Big]
\\
&+
S_+
\left[
\tilde g^{(+)}_{\mu\nu},
\psi_+
\right]
+
S_-
\left[
\tilde g^{(-)}_{\mu\nu},
\psi_-
\right]
+
S_\gamma
\left[
\tilde g^{(\gamma)}_{\mu\nu},
A_\mu^{\rm EM}
\right].
\end{aligned}
\tag{10.7}
\]

Define:

\[
F_{\mu\nu}
=
\nabla_\mu A_\nu
-
\nabla_\nu A_\mu,
\tag{10.8}
\]

and possible scalar-vector invariants:

\[
X
=
g^{\mu\nu}
\nabla_\mu\varphi
\nabla_\nu\varphi,
\tag{10.9}
\]

\[
Y
=
A^\mu\nabla_\mu\varphi,
\tag{10.10}
\]

\[
Z
=
F^{\mu\nu}
\nabla_\mu\varphi
\nabla_\nu\varphi.
\tag{10.11}
\]

The physical metrics may be conformal-disformal:

\[
\boxed{
\tilde g^{(s)}_{\mu\nu}
=
C_s(\varphi)
g_{\mu\nu}
+
D_s(\varphi)
A_\mu A_\nu,
\qquad
s\in\{+,-,\gamma\}
}
\tag{10.12}
\]

This explicitly declares which geometry each sector sees.

---

## 10.4. Weak-field scalar charge matrix

Expand around:

\[
\varphi=\varphi_0+\delta\varphi.
\tag{10.13}
\]

Define effective scalar charges:

\[
\alpha_s
=
\left.
\frac{d\ln C_s}{d\varphi}
\right|_{\varphi_0}
+
\text{disformal corrections}.
\tag{10.14}
\]

The scalar equation has schematic form:

\[
\left(
\nabla^2-m_\varphi^2
\right)
\delta\varphi
=
-\sum_s
\alpha_s
\rho_s.
\tag{10.15}
\]

The scalar exchange response matrix is:

\[
\boxed{
Q_{\varphi,st}(r)
\propto
\alpha_s\alpha_t
e^{-m_\varphi r}
}
\tag{10.16}
\]

Choose:

\[
\alpha_+
=
+\alpha,
\tag{10.17}
\]

\[
\alpha_-
=
-\alpha.
\tag{10.18}
\]

Then:

\[
\boxed{
\boldsymbol Q_\varphi(r)
\propto
\alpha^2
e^{-m_\varphi r}
\begin{pmatrix}
1&-1\\
-1&1
\end{pmatrix}
}
\tag{10.19}
\]

The JANUS weak-field sign matrix is recovered without a wrong-sign scalar kinetic term.

---

## 10.5. Lensing channel

A purely conformal relation:

\[
\tilde g_{\mu\nu}
=
C(\varphi)
g_{\mu\nu}
\tag{10.20}
\]

preserves null cones.

Therefore a scalar-only conformal theory may alter massive-particle trajectories without producing the required direct lensing structure.

The vector field allows a non-conformal physical metric:

\[
\tilde g_{\mu\nu}
=
C(\varphi)g_{\mu\nu}
+
D(\varphi)A_\mu A_\nu.
\tag{10.21}
\]

This changes the two metric potentials governing nonrelativistic motion and null deflection.

In a weak-field scalar sector, write:

\[
d\tilde s^2
=
-
\left(
1+2\Psi
\right)dt^2
+
\left(
1-2\Phi
\right)d\mathbf x^2.
\tag{10.22}
\]

Nonrelativistic acceleration depends mainly on:

\[
\Psi,
\tag{10.23}
\]

while weak lensing depends on:

\[
\Phi+\Psi.
\tag{10.24}
\]

The architecture is viable only if the functions:

\[
C_s,
\qquad
D_s,
\qquad
K_\varphi
\tag{10.25}
\]

generate both:

- the JANUS force law for massive matter;
- a consistent photon-deflection law.

---

## 10.6. AeST literature benchmark

Skordis and Zlosnik proposed a relativistic MOND theory designed to reproduce galactic phenomenology while matching CMB and linear matter-power spectra.

A subsequent Minkowski analysis found healthy propagating massive vector and scalar modes, while also identifying a nonpropagating low-momentum mode whose Hamiltonian behavior requires care below a characteristic scale.

A later nonperturbative Hamiltonian formulation found:

- four first-class constraints;
- four second-class constraints;
- six physical degrees of freedom at the fully nonlinear level.

Recent work has studied AeST black holes and slowly rotating neutron stars.

These results do not establish a JANUS completion.

They establish that scalar-vector-tensor theories can be audited rigorously across:

- cosmology;
- linear stability;
- Hamiltonian constraints;
- black holes;
- neutron stars.

That is precisely the standard a JANUS-inspired completion must meet.

---

## 10.7. Local constraints

A dual-sector scalar-vector-tensor theory must test:

1. weak equivalence principle;
2. preferred-frame PPN parameters;
3. gravitational-wave tensor speed;
4. gravitational Cherenkov constraints;
5. scalar and vector fifth forces;
6. screening;
7. binary pulsars;
8. neutron stars;
9. black-hole solutions.

The positive sector cannot be treated as an observational blank cheque.

---

## 10.8. SVT verdict

| Field | Record |
|---|---|
| Registry ID | B9 / B10 |
| Faithfulness | Level II |
| Independent fields | Metric, scalar, timelike vector, multiplier, two matter sectors, photon field |
| Symmetry | Four-dimensional diffeomorphisms plus any vector-sector gauge or constraint structure |
| Degrees of freedom | Model dependent; AeST benchmark has six nonlinear physical DOF |
| JANUS sign law | Achievable through opposite scalar charges |
| Lensing | Achievable through declared non-conformal physical metric |
| Main risk | Local constraints, preferred-frame effects, low-\(k\) stability, over-parameterization |
| Verdict | **Open high-priority route** |
| Next calculation | Construct the smallest dual-sector SVT action and derive its PPN and lensing potentials |

---

# Part III — Deep audit 3: explicit fold-map kernel

# 11. Architecture D5/F1 — Covariant fold-map kernel

## 11.1. Motivation

The JANUS language of two folds may not be naturally represented by a pointwise local potential on one manifold.

Let:

\[
\mathcal M_+
\tag{11.1}
\]

and:

\[
\mathcal M_-
\tag{11.2}
\]

be distinct manifolds.

The most faithful mathematical expression of a fold relation may be:

- a diffeomorphism;
- a covering map;
- an involution;
- a bilocal kernel;
- a higher-dimensional propagator projected onto the sheets.

---

## 11.2. Bilocal action

Let:

\[
J_+^A(x)
\tag{11.3}
\]

and:

\[
J_-^B(y)
\tag{11.4}
\]

be covariant operators on the two manifolds.

Let:

\[
K_{AB}(x,y)
\tag{11.5}
\]

be a bitensor kernel.

Define:

\[
\boxed{
S_{\rm fold}
=
\frac12
\int_{\mathcal M_+}
d^4x
\sqrt{-g_+(x)}
\int_{\mathcal M_-}
d^4y
\sqrt{-g_-(y)}
\,
J_+^A(x)
K_{AB}(x,y)
J_-^B(y)
}
\tag{11.6}
\]

A more general matrix kernel may include self-interactions:

\[
S_{\rm fold}
=
\frac12
\sum_{s,t\in\{+,-\}}
\int_{\mathcal M_s}
d^4x
\sqrt{-g_s(x)}
\int_{\mathcal M_t}
d^4y
\sqrt{-g_t(y)}
\,
J_s^A(x)
K^{st}_{AB}(x,y)
J_t^B(y).
\tag{11.7}
\]

---

## 11.3. Covariance condition

Under independent diffeomorphisms:

\[
x
\mapsto
x',
\tag{11.8}
\]

\[
y
\mapsto
y',
\tag{11.9}
\]

the measures are invariant densities, while:

\[
K_{AB}(x,y)
\tag{11.10}
\]

must transform as a bitensor dual to the source operators.

Therefore bilocality does not automatically break covariance.

A special map:

\[
F:
\mathcal M_+
\rightarrow
\mathcal M_-
\tag{11.11}
\]

may be implemented through a distributional kernel:

\[
K(x,y)
=
\kappa(x)
\,
\delta^{(4)}
\left(
y-F(x)
\right).
\tag{11.12}
\]

Then:

\[
S_{\rm fold}
=
\frac12
\int_{\mathcal M_+}
d^4x
\sqrt{-g_+(x)}
\,
\kappa(x)
J_+(x)
J_-\left(F(x)\right).
\tag{11.13}
\]

The symmetry group is reduced to transformations compatible with:

\[
F.
\tag{11.14}
\]

---

## 11.4. Healthy spectral origin

An arbitrary kernel is not enough.

A principled route is to derive it by integrating out a stable mediator.

Let:

\[
\Phi
\tag{11.15}
\]

have quadratic action:

\[
S_\Phi
=
\frac12
\langle
\Phi,
\mathcal P\Phi
\rangle
+
\langle
\Phi,
J
\rangle.
\tag{11.16}
\]

The mediator equation is:

\[
\mathcal P\Phi
=
-J.
\tag{11.17}
\]

Formally:

\[
\Phi
=
-\mathcal P^{-1}J.
\tag{11.18}
\]

Substitution gives:

\[
\boxed{
S_{\rm eff}
=
-\frac12
\langle
J,
\mathcal P^{-1}J
\rangle
}
\tag{11.19}
\]

The kernel is:

\[
K
=
-\mathcal P^{-1}.
\tag{11.20}
\]

If:

\[
J
=
q_+J_+
+
q_-J_-,
\tag{11.21}
\]

then:

\[
K^{st}
\propto
q_sq_t
G,
\tag{11.22}
\]

where:

\[
G
=
\mathcal P^{-1}.
\tag{11.23}
\]

Choose:

\[
q_+=1,
\qquad
q_-=-1.
\tag{11.24}
\]

Then the source-space response matrix is:

\[
\boxed{
Q_{\rm fold}
\propto
\begin{pmatrix}
1&-1\\
-1&1
\end{pmatrix}
G
}
\tag{11.25}
\]

Thus a stable propagator can generate the JANUS sign law.

---

## 11.5. Spectral positivity

Suppose the static kernel admits a spectral expansion:

\[
G(\mathbf x,\mathbf y)
=
\sum_n
\frac{
\psi_n(\mathbf x)
\psi_n(\mathbf y)
}{
\lambda_n
},
\qquad
\lambda_n>0.
\tag{11.26}
\]

Then for any test source \(f\):

\[
\int d^3x\,d^3y
f(\mathbf x)
G(\mathbf x,\mathbf y)
f(\mathbf y)
=
\sum_n
\frac{
|\langle f,\psi_n\rangle|^2
}{
\lambda_n
}
\ge0.
\tag{11.27}
\]

The static kernel is positive semidefinite.

The negative off-diagonal JANUS response does not come from a negative propagator.

It comes from opposite charges.

---

## 11.6. Causality problem

A nonlocal effective action is subtle.

A symmetric action kernel naturally produces time-symmetric equations.

A causal equation requires a retarded prescription:

\[
G
\rightarrow
G_{\rm ret}.
\tag{11.28}
\]

But:

\[
G_{\rm ret}(x,y)
\neq
G_{\rm ret}(y,x).
\tag{11.29}
\]

Therefore a retarded kernel cannot usually be inserted naively into an ordinary single-copy variational action.

A causal effective description generally requires:

- an in-in or Schwinger-Keldysh formalism;
- a doubled contour;
- a causal prescription after variation;
- or a higher-dimensional local parent theory.

Barvinsky emphasized that covariant nonlocal actions can still yield causal effective equations for appropriate initial-value prescriptions. Hernández-Cuenca showed that exact effective theories obtained by integrating out sectors naturally contain multi-integrals coupling fields arbitrarily far apart and even across disconnected components.

---

## 11.7. Fold-kernel verdict

| Field | Record |
|---|---|
| Registry ID | D5 / F1 |
| Faithfulness | Level I / II |
| Independent fields | Two manifolds, two metrics, bitensor kernel or parent mediator |
| Symmetry | Product diffeomorphisms or map-compatible subgroup |
| JANUS sign law | Achievable through opposite charges |
| Main strength | Closely matches the fold ontology |
| Main risk | Arbitrary kernels are nonpredictive; causal variation is subtle |
| Verdict | **Open high-priority route** |
| Next calculation | Specify a parent mediator and derive the retarded fold-to-fold Green function |

---

# Part IV — Deep audit 4: two-brane bulk-mediated model

# 12. Architecture E3/E4 — Two-brane bulk mediation

## 12.1. Motivation

A two-brane theory naturally contains:

- two matter sectors localized on distinct branes;
- a shared higher-dimensional bulk;
- tensor exchange through bulk gravity;
- scalar radion dynamics;
- possible mirror or hidden-sector interpretations.

This is geometrically close to a two-fold picture.

---

## 12.2. Five-dimensional action

Consider:

\[
\begin{aligned}
S_5
={}&
\frac{M_5^3}{2}
\int d^5X
\sqrt{-G}
\left(
R_5
-
2\Lambda_5
\right)
\\
&-
\sum_{a\in\{+,-\}}
\int_{y=y_a}
d^4x
\sqrt{-\gamma_a}
\,
\lambda_a
\\
&+
\sum_{a\in\{+,-\}}
S_a
\left[
\gamma^{(a)}_{\mu\nu},
\psi_a
\right]
+
S_{\rm stab}
\left[
G,\Phi_{\rm bulk}
\right].
\end{aligned}
\tag{12.1}
\]

Here:

- \(G_{AB}\) is the bulk metric;
- \(\gamma^{(a)}_{\mu\nu}\) is the induced metric on brane \(a\);
- \(\lambda_a\) is the brane tension;
- \(S_{\rm stab}\) stabilizes the radion.

Randall and Sundrum introduced the warped two-brane geometry.

Goldberger and Wise proposed stabilizing the modulus by a bulk scalar with brane-localized interactions.

Kanno and Soda derived a low-energy effective scalar-tensor theory for the radion.

---

## 12.3. Spectral tensor propagator

Expand bulk tensor perturbations into Kaluza-Klein modes:

\[
h_{\mu\nu}(x,y)
=
\sum_n
\psi_n(y)
h_{\mu\nu}^{(n)}(x).
\tag{12.2}
\]

For healthy normalized modes, the static tensor Green-function matrix between branes is:

\[
\boxed{
G_{ab}^{\rm TT}(r)
=
\sum_n
\psi_n(y_a)
\psi_n(y_b)
\frac{
e^{-m_nr}
}{
4\pi r
}
}
\tag{12.3}
\]

Each mode contributes an outer product:

\[
\mathbf v_n
\mathbf v_n^{\mathsf T},
\qquad
\mathbf v_n
=
\begin{pmatrix}
\psi_n(y_+)\\
\psi_n(y_-)
\end{pmatrix}.
\tag{12.4}
\]

Thus the healthy tensor mode sum is positive semidefinite mode by mode.

---

## 12.4. Zero-mode theorem

In an ordinary connected Randall-Sundrum-like background, the massless graviton zero-mode wavefunction may be chosen with one sign across the extra dimension:

\[
\psi_0(y_+)\psi_0(y_-)>0.
\tag{12.5}
\]

Its long-range contribution is:

\[
G_{+-}^{(0)}(r)
=
\psi_0(y_+)
\psi_0(y_-)
\frac{
1
}{
4\pi r
}
>0.
\tag{12.6}
\]

Massive Kaluza-Klein terms decay:

\[
e^{-m_nr}
\rightarrow0.
\tag{12.7}
\]

Therefore ordinary healthy bulk tensor exchange yields long-range cross-brane attraction.

### Consequence

A standard two-brane graviton sector does not automatically produce universal JANUS repulsion.

---

## 12.5. Radion channel

The interbrane separation is dynamical.

At low energies, the radion behaves as a scalar-tensor degree of freedom.

Write a canonically normalized radion:

\[
\varrho.
\tag{12.8}
\]

Its matter coupling has schematic form:

\[
\mathcal L_{\rm rad}
=
\varrho
\left(
\beta_+T_+
+
\beta_-T_-
\right).
\tag{12.9}
\]

The static radion response matrix is:

\[
\boxed{
Q_{\rm rad}(r)
\propto
e^{-m_\varrho r}
\begin{pmatrix}
\beta_+^2 & \beta_+\beta_-\\
\beta_+\beta_- & \beta_-^2
\end{pmatrix}
}
\tag{12.10}
\]

If:

\[
\beta_+\beta_-<0,
\tag{12.11}
\]

the radion cross interaction is repulsive.

This is structurally similar to the scalar-mediator route.

---

## 12.6. Can the radion overcome the tensor zero mode?

The cross interaction has schematic form:

\[
V_{+-}(r)
=
-
\frac{
G_{\rm tensor}
m_+m_-
}{
r
}
+
\frac{
G_{\rm rad}
m_+m_-
}{
r
}
e^{-m_\varrho r}
+
\text{KK terms}.
\tag{12.12}
\]

The sign convention is chosen so the first term is attractive and the second repulsive.

If:

\[
m_\varrho>0,
\tag{12.13}
\]

then:

\[
e^{-m_\varrho r}
\rightarrow0.
\tag{12.14}
\]

The radion cannot maintain universal asymptotic repulsion.

To obtain JANUS-style long-range repulsion, one requires at least one of:

1. an effectively massless or ultralight radion;
2. cancellation or decoupling of the tensor zero mode;
3. unusual boundary conditions;
4. an additional bulk mediator with opposite brane charges;
5. a nonlocal parent construction;
6. a more elaborate multibrane spectrum.

---

## 12.7. Stabilization is compulsory

An unstabilized radion leads to unacceptable long-range scalar-tensor gravity.

The Goldberger-Wise mechanism introduces a bulk scalar generating a radion potential.

A recent 2026 analysis by Karmakar and SenGupta studies tachyonic stability in two-brane Randall-Sundrum scenarios and reports that radion stability depends on the stabilization setup and on-brane matter content.

Therefore radion stabilization is not a side note.

It is one of the central equations of any brane-based JANUS route.

---

## 12.8. Brane verdict

| Field | Record |
|---|---|
| Registry ID | E3 / E4 |
| Faithfulness | Level II, potentially close to Level I |
| Independent fields | Five-dimensional metric, two induced brane metrics, radion, possible bulk stabilizer |
| Symmetry | Five-dimensional diffeomorphism invariance with brane junction conditions |
| JANUS sign law | Possible through radion or extra bulk mediator, not automatic |
| Main strength | Natural two-sector geometry |
| Main risk | Tensor zero-mode attraction, radion stabilization, junction conditions, KK constraints |
| Verdict | **Open high-priority route** |
| Next calculation | Build a stabilized two-brane toy model and derive \(G_{ab}^{\rm TT}(r)+G_{ab}^{\rm rad}(r)\) explicitly |

---

# Part V — Deep audit 5: metric-affine two-sector gravity

# 13. Architecture C1/C2 — Bimetric-affine gravity

## 13.1. Motivation

The published JANUS model encodes both sectors through metrics and their Levi-Civita Einstein tensors.

Metric-affine gravity enlarges the geometry.

Treat:

\[
g_{\mu\nu},
\qquad
\Gamma^\lambda{}_{\mu\nu}
\tag{13.1}
\]

as independent.

In a two-sector theory, one may introduce:

\[
g_{\mu\nu},
\qquad
f_{\mu\nu},
\qquad
\Gamma_g,
\qquad
\Gamma_f.
\tag{13.2}
\]

This creates new channels:

- curvature;
- torsion;
- nonmetricity;
- affine matter currents;
- hypermomentum.

---

## 13.2. Action template

Consider:

\[
\begin{aligned}
S_{\rm MA}
={}&
\frac12
\int d^4x
\sqrt{-g}
\left[
M_g^2
\mathcal R
\left(
g,\Gamma_g
\right)
+
\alpha_g
\mathcal R^2
\left(
g,\Gamma_g
\right)
\right]
\\
&+
\frac12
\int d^4x
\sqrt{-f}
\left[
M_f^2
\mathcal R
\left(
f,\Gamma_f
\right)
+
\alpha_f
\mathcal R^2
\left(
f,\Gamma_f
\right)
\right]
\\
&-
m^2M_{\rm int}^2
\int d^4x
\sqrt{-g}
\sum_{n=0}^{4}
\beta_n
e_n
\left(
\sqrt{g^{-1}f}
\right)
\\
&+
S_+
\left[
g,\Gamma_g,\psi_+
\right]
+
S_-
\left[
f,\Gamma_f,\psi_-
\right]
+
S_{\rm cross}.
\end{aligned}
\tag{13.3}
\]

The Hassan-Rosen-type metric potential controls the ordinary Boulware-Deser issue in the metric interaction sector.

The independent connections create additional affine structure.

Gialamas and Tamvakis studied a bimetric-affine quadratic-curvature extension and reported a ghost-free parameter domain, without excluding an interpretation of the massive spin-2 particle as dark matter.

---

## 13.3. Auxiliary-field reduction of the quadratic affine curvature term

Consider one sector:

\[
\frac12
\sqrt{-g}
\left[
M^2\mathcal R
+
\alpha\mathcal R^2
\right].
\tag{13.4}
\]

Introduce an auxiliary scalar:

\[
\zeta.
\tag{13.5}
\]

Write:

\[
\alpha\mathcal R^2
\longrightarrow
2\alpha\zeta\mathcal R
-
\alpha\zeta^2.
\tag{13.6}
\]

Variation with respect to \(\zeta\) gives:

\[
2\alpha
\left(
\mathcal R-\zeta
\right)
=
0.
\tag{13.7}
\]

Thus:

\[
\zeta=\mathcal R.
\tag{13.8}
\]

Substitution recovers:

\[
\alpha\mathcal R^2.
\tag{13.9}
\]

Define:

\[
F
=
M^2
+
2\alpha\zeta.
\tag{13.10}
\]

Then the connection-dependent term is:

\[
\frac12
\int d^4x
\sqrt{-g}
F
g^{\mu\nu}
\mathcal R_{\mu\nu}
\left(
\Gamma
\right).
\tag{13.11}
\]

---

## 13.4. Connection equation without hypermomentum

Assume matter does not depend explicitly on:

\[
\Gamma.
\tag{13.12}
\]

Variation with respect to the torsion-free connection gives:

\[
\nabla_\lambda^\Gamma
\left(
\sqrt{-g}
F
g^{\mu\nu}
\right)
=
0.
\tag{13.13}
\]

Define a conformally related metric:

\[
h_{\mu\nu}
=
F
g_{\mu\nu}.
\tag{13.14}
\]

Then:

\[
\sqrt{-h}
h^{\mu\nu}
=
\sqrt{-g}
F
g^{\mu\nu}.
\tag{13.15}
\]

Therefore:

\[
\nabla_\lambda^\Gamma
\left(
\sqrt{-h}
h^{\mu\nu}
\right)
=
0.
\tag{13.16}
\]

Hence:

\[
\boxed{
\Gamma
=
\Gamma_{\rm LC}(h)
}
\tag{13.17}
\]

up to any projective freedom that must be fixed or interpreted separately.

Thus the independent connection becomes the Levi-Civita connection of a conformally rescaled metric.

The affine quadratic term introduces an effective scalar-conformal channel.

---

## 13.5. Two-sector implication

For the two sectors:

\[
h^{(g)}_{\mu\nu}
=
F_g
g_{\mu\nu},
\tag{13.18}
\]

\[
h^{(f)}_{\mu\nu}
=
F_f
f_{\mu\nu}.
\tag{13.19}
\]

The theory therefore contains:

- two spin-2 metrics;
- two affine/conformal scalar channels;
- the bimetric potential;
- possible matter hypermomentum if matter couples to the connections.

This may enlarge the space of weak-field responses.

But it does not automatically produce:

\[
Q_{\rm J}.
\tag{13.20}
\]

---

## 13.6. Hypermomentum branch

If matter depends on the connection, define hypermomentum:

\[
\Delta_\lambda{}^{\mu\nu}
=
-\frac{
2
}{
\sqrt{-g}
}
\frac{
\delta S_m
}{
\delta
\Gamma^\lambda{}_{\mu\nu}
}.
\tag{13.21}
\]

Then the connection equation becomes sourced.

The geometry may acquire:

- torsion;
- Weyl nonmetricity;
- shear nonmetricity;
- dilation currents;
- spin currents.

This creates possible new mediation channels between sectors.

However, every additional affine mode must be tested for:

- kinetic sign;
- algebraic singularity;
- propagation speed;
- matter constraints;
- cosmological stability.

---

## 13.7. JANUS obstruction remains visible

If the metric kinetic coefficients have opposite physical signs, the Iteration 3 transverse-traceless theorem still applies to the principal metric tensor sector unless the affine dynamics changes the principal spin-2 symbol or removes the negative mode through constraints.

If both metric kinetic signs are healthy, the ordinary massless spin-2 channel still tends to produce same-sign long-range attraction unless new affine mediators provide opposite effective charges.

Thus metric-affine gravity broadens the toolbox.

It does not grant a free pass.

---

## 13.8. Metric-affine verdict

| Field | Record |
|---|---|
| Registry ID | C1 / C2 |
| Faithfulness | Level II |
| Independent fields | Two metrics, two affine connections, optional auxiliary scalars, matter sectors |
| Symmetry | Diagonal diffeomorphisms; possible projective symmetry |
| Known benchmark | Bimetric-affine quadratic gravity with reported ghost-free parameter domain |
| JANUS sign law | Not automatic |
| Main opportunity | Scalar, torsion, nonmetricity, and hypermomentum channels |
| Main risk | Extra affine modes, matter coupling, hidden instabilities |
| Verdict | **Open high-priority route** |
| Next calculation | Derive the complete linear spectrum and source-response matrix for the simplest two-sector affine action |

---

# 14. Cross-branch theorem: healthy mediator mode sums

The first five audits reveal a common algebraic skeleton.

Suppose a collection of healthy static mediators:

\[
\Phi_n
\tag{14.1}
\]

couples to sector sources through charge vectors:

\[
\mathbf q_n.
\tag{14.2}
\]

Let the static Green functions be:

\[
G_n(r)\ge0.
\tag{14.3}
\]

Then the source-space response matrix is:

\[
\boxed{
\boldsymbol Q(r)
=
\sum_n
G_n(r)
\mathbf q_n
\mathbf q_n^{\mathsf T}
}
\tag{14.4}
\]

Each mode contribution is positive semidefinite:

\[
G_n(r)
\mathbf q_n
\mathbf q_n^{\mathsf T}
\succeq0.
\tag{14.5}
\]

Repulsive off-diagonal forces do not require a ghost.

They require charge vectors whose components have opposite signs.

For JANUS:

\[
\mathbf q_{\rm J}
=
\begin{pmatrix}
1\\
-1
\end{pmatrix}.
\tag{14.6}
\]

Then:

\[
\mathbf q_{\rm J}
\mathbf q_{\rm J}^{\mathsf T}
=
Q_{\rm J}.
\tag{14.7}
\]

This provides a unifying design rule.

> Stop searching for negative kinetic energy. Search for stable mediator modes with opposite effective sector charges and a declared relativistic origin.

---

# 15. Cross-branch obstruction: universal massless graviton attraction

A second common rule emerges.

In any connected multimetric or brane architecture with:

- healthy positive tensor kinetic terms;
- an ordinary massless graviton;
- minimal coupling of both sectors to metrics sharing that massless mode;

the massless mode produces a long-range response proportional to:

\[
\begin{pmatrix}
1&1\\
1&1
\end{pmatrix}.
\tag{15.1}
\]

Massive modes contribute Yukawa terms:

\[
e^{-m_nr}.
\tag{15.2}
\]

Therefore:

\[
r\rightarrow\infty
\tag{15.3}
\]

leaves the same-sign massless attraction unless one introduces:

1. decoupling from the universal graviton;
2. an additional massless opposite-charge mediator;
3. a composite metric cancellation;
4. exotic boundary conditions;
5. nonlocal projection;
6. a different ontology.

This is not a universal no-go theorem for every imaginable gravity theory.

It is a powerful filter for ordinary healthy local spin-2 constructions.

---

# 16. Formal registry entries for remaining retained families

The following entries are shorter than the five deep audits but use the same schema.

## 16.1. A5 — Partially massless bimetric gravity

| Field | Record |
|---|---|
| Faithfulness | Level II |
| Fields | Two metrics |
| Core idea | Remove helicity-0 mode at special de Sitter tuning |
| Stability | Linear symmetry known; nonlinear completion obstructed in minimal settings |
| JANUS matrix | Not derived |
| Lensing | Metric dependent |
| Verdict | Open but constrained |
| Next calculation | Check whether any enlarged partially massless branch admits opposite sector charges |

## 16.2. A8 — Composite effective metric

| Field | Record |
|---|---|
| Faithfulness | Level II |
| Fields | Two or three metrics / vielbeins, matter |
| Core idea | Matter sees \(G_{\mu\nu}=g_{\mu\rho}(aI+b\sqrt{g^{-1}f})^\rho{}_\sigma(aI+b\sqrt{g^{-1}f})^\sigma{}_\nu\) |
| Stability | Effective below cutoff or via trimetric completion |
| JANUS matrix | Unknown |
| Lensing | Directly tunable through photon metric |
| Verdict | Open |
| Next calculation | Derive dual-sector and photon couplings in a trimetric completion |

## 16.3. A13 — BIMOND-like route

| Field | Record |
|---|---|
| Faithfulness | Level II / III |
| Fields | Two metrics and interaction built from connection differences |
| Core idea | Bimetric MOND phenomenology |
| Stability | Model dependent |
| JANUS matrix | Not identical by default |
| Lensing | Must be derived |
| Verdict | Comparative open branch |
| Next calculation | Compare BIMOND connection-difference action with JANUS target matrix |

## 16.4. B3/B4 — Horndeski and DHOST

| Field | Record |
|---|---|
| Faithfulness | Level II / III |
| Fields | Metric plus scalar |
| Core idea | Stable derivative scalar interactions; DHOST uses degeneracy |
| Stability | Degeneracy and luminal-GW restrictions |
| JANUS matrix | Achievable with opposite charges only after dual-sector coupling is declared |
| Lensing | Metric slip and disformal couplings |
| Verdict | Open |
| Next calculation | Search for a luminal screened dual-sector subclass |

## 16.5. B7 — Generalized Proca

| Field | Record |
|---|---|
| Faithfulness | Level II / III |
| Fields | Metric plus massive vector |
| Core idea | Controlled derivative vector interactions |
| Stability | Hyperbolicity and tachyon checks required |
| JANUS matrix | Not automatic |
| Lensing | Tunable |
| Verdict | Open but secondary |
| Next calculation | Test whether scalar-longitudinal mode can act as opposite-charge mediator |

## 16.6. C4/C5 — Teleparallel and symmetric teleparallel

| Field | Record |
|---|---|
| Faithfulness | Level II / III |
| Fields | Tetrad or metric, connection, torsion or nonmetricity |
| Core idea | Encode gravity outside Levi-Civita curvature |
| Stability | Model dependent |
| JANUS matrix | Unknown |
| Lensing | Physical tetrad or metric must be declared |
| Verdict | Open |
| Next calculation | Construct the simplest two-sector torsion or nonmetricity cross invariant |

## 16.7. D4 — Infinite-derivative gravity

| Field | Record |
|---|---|
| Faithfulness | Level II |
| Fields | Metric or metrics with nonlocal form factors |
| Core idea | Entire functions of \(\Box\) can modify propagators without extra poles around chosen backgrounds |
| Stability | Background, pole, causality, and initial-value audit required |
| JANUS matrix | Possible through bilocal kernel |
| Lensing | Kernel dependent |
| Verdict | Open |
| Next calculation | Choose an entire form factor and derive static fold kernel |

## 16.8. E2 — Scalar-tensor multigravity from deconstruction

| Field | Record |
|---|---|
| Faithfulness | Level II |
| Fields | Metric chain plus scalar lapse-related modes |
| Core idea | Discretize an extra dimension while retaining lapse information |
| Stability | Graph and scalar constraints |
| JANUS matrix | Unknown |
| Verdict | Open, high priority |
| Next calculation | Derive two-endpoint response matrix for a three-site chain |

## 16.9. F2 — CPT-symmetric two-sheeted cosmology

| Field | Record |
|---|---|
| Faithfulness | Comparative Level II |
| Fields | Two sheets exchanged by isometry |
| Core idea | Analytic extension and CPT-symmetric vacuum |
| Stability | Different research programme |
| JANUS matrix | Not derived |
| Verdict | Retained comparison |
| Next calculation | Compare fold map, matter assignment, and observables with JANUS |

## 16.10. G3/G4 — Antimatter and hidden sectors

| Field | Record |
|---|---|
| Faithfulness | Level II / III |
| Fields | Ordinary antimatter or hidden mirror matter |
| Constraint | ALPHA-g found antihydrogen behavior consistent with attraction toward Earth and ruled out simple \(1g\) repulsive antigravity in that setup |
| JANUS implication | Ordinary antihydrogen cannot be casually equated with the negative sector |
| Verdict | Hidden sector remains open; simple antimatter identification is closed |
| Next calculation | Specify exotic hidden-sector field content |

---

# 17. Audit queue

The registry creates a queue rather than a winner.

## Tier 1 — Immediate calculations

| Priority | Deliverable |
|---|---|
| 1 | Explicit three-site tree-trimetric weak-field matrix, including both massive eigenmodes |
| 2 | Minimal dual-sector scalar-vector-tensor action with photon metric and PPN variables |
| 3 | Parent-mediator fold kernel with causal prescription |
| 4 | Stabilized two-brane Green-function matrix, tensor plus radion |
| 5 | Simplest bimetric-affine linear spectrum and source-response matrix |

## Tier 2 — Follow-on calculations

| Priority | Deliverable |
|---|---|
| 6 | Composite-metric trimetric photon and matter coupling |
| 7 | Scalar-tensor multigravity deconstruction chain |
| 8 | Luminal Horndeski / DHOST dual-sector subclass |
| 9 | Symmetric-teleparallel two-sector prototype |
| 10 | BIMOND comparison |

---

# 18. Iteration 6 work package

## Iteration 6 — Explicit tree-trimetric model and dual-sector SVT prototype

Iteration 6 should turn the two highest-priority branches into concrete calculational models.

### Workstream A — Three-site tree trimetric gravity

Choose:

\[
M_+,
\qquad
M_0,
\qquad
M_-,
\tag{18.1}
\]

and edge masses:

\[
\mu_{+0},
\qquad
\mu_{0-}.
\tag{18.2}
\]

Then:

1. diagonalize the explicit \(3\times3\) spin-2 mass matrix;
2. derive the two massive eigenvalues;
3. derive normalized eigenvectors;
4. derive the exact \(2\times2\) source-response matrix:
   \[
   \boldsymbol G(r);
   \]
5. determine all distance intervals in which cross-sector repulsion occurs;
6. prove the asymptotic behavior;
7. identify the smallest extra mediator needed to recover universal JANUS repulsion.

### Workstream B — Minimal dual-sector scalar-vector-tensor prototype

Choose:

\[
C_\pm(\varphi),
\qquad
D_\pm(\varphi),
\qquad
C_\gamma(\varphi),
\qquad
D_\gamma(\varphi).
\tag{18.3}
\]

Then:

1. derive all field equations;
2. derive the scalar charge matrix;
3. derive nonrelativistic potentials;
4. derive lensing potential:
   \[
   \Phi+\Psi;
   \]
5. derive PPN variables;
6. state screening requirements;
7. derive FLRW background equations;
8. derive linear scalar perturbations.

### Workstream C — Continue the registry

Add formal entries for:

- fold-kernel parent mediators;
- stabilized two-brane model;
- bimetric-affine quadratic gravity.

---

# 19. Principal conclusions

## Conclusion 1 — The registry is now operational

JANUS research is no longer organized around isolated ideas.

Every architecture branch now has a common schema, common audit gates, and a queued next calculation.

## Conclusion 2 — Tree multigravity is promising but not sufficient alone

A healthy connected tree trimetric theory has:

- one universal massless spin-2 mode;
- two massive spin-2 modes.

The massless mode couples with the same sign to separately minimally coupled matter sectors.

Therefore ordinary tree trimetric gravity inherits asymptotic attraction between sectors.

It needs extra architecture to become JANUS-like at all scales.

## Conclusion 3 — Scalar-vector-tensor gravity is a high-value extension route

Opposite scalar charges can generate the JANUS sign matrix.

A vector-defined disformal physical metric can address lensing.

AeST demonstrates that this broad class can be tested through cosmology, linear stability, nonlinear Hamiltonian analysis, black holes, and neutron stars.

## Conclusion 4 — A fold kernel is mathematically legitimate only when derived or constrained

A bilocal kernel can be covariant and can match the two-fold ontology.

But an arbitrary kernel is merely a wish written in integral notation.

The preferred route is to derive it by integrating out a healthy mediator or from a higher-dimensional parent theory.

## Conclusion 5 — Two-brane models naturally reproduce the architecture, not automatically the force law

The tensor zero mode yields long-range attraction.

A radion or other bulk mediator can carry opposite brane charges and generate repulsion.

Stabilization and local constraints are central.

## Conclusion 6 — Metric-affine gravity broadens the geometry without erasing prior constraints

Independent connections produce scalar, torsion, nonmetricity, and hypermomentum channels.

They may help.

They do not automatically solve the JANUS sign problem or the tensor-sign problem.

## Conclusion 7 — The common design principle is stable opposite charges

The broad theory survey now has one compact engineering rule:

\[
\boxed{
\boldsymbol Q(r)
=
\sum_n
G_n(r)
\mathbf q_n
\mathbf q_n^{\mathsf T}
}
\tag{19.1}
\]

Healthy mediator modes contribute positive-semidefinite outer products.

JANUS repulsion arises from:

\[
q_{n,+}q_{n,-}<0,
\tag{19.2}
\]

not from ghostly kinetic signs.

---

# 20. Primary-source bibliography

## [R1] JANUS 2024 baseline

Jean-Pierre Petit, Florent Margnat, and Hicham Zejli,  
*A bimetric cosmological model based on Andreï Sakharov's twin universe approach*,  
*The European Physical Journal C* 84, 1226 (2024).  
<https://link.springer.com/article/10.1140/epjc/s10052-024-13569-w>

## [R2] Hassan-Rosen bigravity

S. F. Hassan and Rachel A. Rosen,  
*Bimetric Gravity from Ghost-free Massive Gravity*,  
JHEP 02 (2012) 126.  
<https://arxiv.org/abs/1109.3515>

## [R3] Ghost-free trimetric condition

Katsuki Nomura and Jiro Soda,  
*When is Multimetric Gravity Ghost-free?*  
Phys. Rev. D 86, 084052 (2012).  
<https://arxiv.org/abs/1207.3637>

## [R4] Cycles in multigravity

James H. C. Scargill, Johannes Noller, and Pedro G. Ferreira,  
*Cycles of interactions in multi-gravity theories*,  
JHEP 12 (2014) 160.  
<https://arxiv.org/abs/1410.7774>

## [R5] Graph structure and strong coupling

James H. C. Scargill and Johannes Noller,  
*Strong-coupling scales and the graph structure of multi-gravity theories*,  
JHEP 01 (2016) 029.  
<https://arxiv.org/abs/1511.02877>

## [R6] Star multimetric structures

Oliver Baldacchino and Angnis Schmidt-May,  
*Structures in multiple spin-2 interactions*,  
J. Phys. A 50 (2017) 175401.  
<https://arxiv.org/abs/1604.04354>

## [R7] Multi-spin-2 mass spectrum

Joakim Flinckman and S. F. Hassan,  
*Mass spectrum and linear perturbations of ghost-free multi-spin-2 theory*  
(2024).  
<https://arxiv.org/abs/2410.09439>

## [R8] Multi-gravity uniqueness result

Joakim Flinckman and S. F. Hassan,  
*On the Uniqueness of Ghost-Free Multi-Gravity — II: Constraining antisymmetrised multi spin-2 interactions*  
(2026 preprint).  
<https://arxiv.org/abs/2604.07625>

## [R9] Trimetric completion of composite matter coupling

Marvin Lüben and Angnis Schmidt-May,  
*Ghost-free completion of an effective matter coupling in bimetric theory*,  
JHEP 11 (2018) 100.  
<https://arxiv.org/abs/1804.04671>

## [R10] New relativistic MOND / AeST precursor

Constantinos Skordis and Tom Zlosnik,  
*A new relativistic theory for Modified Newtonian Dynamics*,  
Phys. Rev. Lett. 127, 161302 (2021).  
<https://arxiv.org/abs/2007.00082>

## [R11] AeST linear stability

Constantinos Skordis and Tom Zlosnik,  
*Aether scalar tensor theory: Linear stability on Minkowski space*,  
Phys. Rev. D 106, 104041 (2022).  
<https://arxiv.org/abs/2109.13287>

## [R12] AeST Hamiltonian formulation

Marios Bataki, Constantinos Skordis, and Tom Zlosnik,  
*Aether scalar tensor theory: Hamiltonian Formalism*  
(2024 version).  
<https://arxiv.org/html/2307.15126v3>

## [R13] AeST black holes

Constantinos Skordis and David M. J. Vokrouhlicky,  
*Stealth black holes in Aether Scalar Tensor theory*  
(2024).  
<https://arxiv.org/abs/2412.15395>

## [R14] AeST neutron stars

Christopher Reyes and Jeremy Sakstein,  
*Slowly Rotating Neutron Stars in Aether Scalar-Tensor Theory*  
(2025).  
<https://arxiv.org/abs/2505.03527>

## [R15] Covariant nonlocal action

A. O. Barvinsky,  
*Nonlocal action for long-distance modifications of gravity theory*  
(2003).  
<https://arxiv.org/abs/hep-th/0304229>

## [R16] Exact effective theories and bilocal interactions

Sergio Hernández-Cuenca,  
*Wormholes and Factorization in Exact Effective Theory*  
(2024).  
<https://arxiv.org/abs/2404.10035>

## [R17] Randall-Sundrum two-brane model

Lisa Randall and Raman Sundrum,  
*A Large Mass Hierarchy from a Small Extra Dimension*,  
Phys. Rev. Lett. 83, 3370 (1999).  
<https://arxiv.org/abs/hep-ph/9905221>

## [R18] Goldberger-Wise stabilization

Walter D. Goldberger and Mark B. Wise,  
*Modulus Stabilization with Bulk Fields*,  
Phys. Rev. Lett. 83, 4922 (1999).  
<https://arxiv.org/abs/hep-ph/9907447>

## [R19] Low-energy radion effective action

Sugumi Kanno and Jiro Soda,  
*Braneworld Effective Action at Low Energies*  
(2002).  
<https://arxiv.org/abs/gr-qc/0209087>

## [R20] Recent radion-stability analysis

Abhirup Karmakar and Soumitra SenGupta,  
*Tachyonic (In)stability in Randall-Sundrum Braneworld Scenarios*  
(2026 preprint).  
<https://arxiv.org/abs/2605.18403>

## [R21] Bimetric-affine quadratic gravity

Ioannis D. Gialamas and Kyriakos Tamvakis,  
*Bimetric-Affine Quadratic Gravity*,  
Phys. Rev. D 107, 104012 (2023).  
<https://arxiv.org/abs/2303.11353>

## [R22] CPT two-sheeted comparison

Latham Boyle and Neil Turok,  
*Two-Sheeted Universe, Analyticity and the Arrow of Time*  
(2021).  
<https://arxiv.org/abs/2109.06204>

## [R23] ALPHA-g antimatter result

E. K. Anderson et al. — ALPHA Collaboration,  
*Observation of the effect of gravity on the motion of antimatter*,  
Nature 621, 716–722 (2023).  
<https://www.nature.com/articles/s41586-023-06527-1>

---

# 21. Final assessment

Iteration 5 converts the JANUS investigation from a wide conceptual survey into a disciplined audit machine.

The first five deep audits reveal a unifying pattern.

Healthy local tensor architectures naturally preserve a universal massless attractive channel.

JANUS-style long-range repulsion therefore requires an additional mechanism:

- opposite scalar charges;
- a scalar-vector-tensor physical metric;
- a fold kernel derived from a stable parent mediator;
- a radion or bulk mode with opposite brane couplings;
- affine-sector mediation;
- or another explicit route that changes the asymptotic channel structure.

The next stage is calculational:

- diagonalize the simplest trimetric tree exactly;
- build the smallest dual-sector scalar-vector-tensor prototype;
- continue converting open routes into equations that can fail cleanly or survive honestly.

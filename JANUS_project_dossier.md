# JANUS Project Dossier

**Project:** JANUS  
**Status:** Open research project  
**Export date:** 2026-05-30  
**Primary subject:** Objective mathematical analysis of the Janus Cosmological Model  
**Current phase:** Resolution of outstanding mathematical issues  

---

## 1. Project purpose

The JANUS project was created to gather the available information concerning the cosmological model known as the **Janus Cosmological Model**, organise its successive formulations, and perform an objective mathematical audit.

The project is not intended to promote or dismiss the model in advance. Its purpose is to separate:

1. the model's explicit equations;
2. the claims made by its authors;
3. the parts that are mathematically coherent within a restricted ansatz;
4. the points that remain underdetermined or unstable;
5. the work required to decide whether a complete and viable theory can be built.

The current working conclusion is:

> The Janus programme contains an interesting reduced cosmological mechanism, but its 2024 formulation is not yet a closed relativistic field theory. The most important unresolved issue is the specification of a complete covariant interaction action and the derivation of the associated interaction tensors, conservation laws, and stability conditions.

---

# Part I — Initial technical assessment

## 2. Executive assessment

The Janus Cosmological Model is not a single immutable theory. It is a research programme developed over several decades by Jean-Pierre Petit and collaborators. Its mathematical architecture has been revised repeatedly, especially after criticism by Thibault Damour.

The most relevant peer-reviewed baseline currently stored in this project is the 2024 paper published in *The European Physical Journal C*. More recent self-hosted documents published during 2025 and 2026 extend the programme toward variable physical constants, an alternative to inflation, galactic dynamics, interpretations of DESI results, and alternatives to black holes.

The model contains a mathematically coherent reduced cosmological mechanism:

- in a homogeneous two-sector dust approximation;
- with a positive-mass sector and a negative-mass sector;
- with two metrics;
- with a dominant negative-energy contribution;

the positive sector can undergo an accelerating expansion without introducing a cosmological constant.

However, the present formulation is not yet a mathematically complete relativistic field theory because:

- the general interaction action is not fully specified;
- the interaction tensors are not uniquely derived;
- the Bianchi identities constrain but do not construct the missing tensors;
- the opposite sign in the second Einstein-Hilbert term raises an unresolved ghost or instability question;
- the strong-field claims require coordinate-invariant analysis;
- the model has not yet been tested through a complete joint cosmological perturbation pipeline.

A fair classification is:

> A phenomenological research programme with a viable reduced cosmological toy model, but not yet a demonstrated alternative to ΛCDM or a completed extension of general relativity.

---

## 3. What the model proposes

The Janus model postulates two interacting sectors.

| Positive sector | Negative sector |
|---|---|
| Positive masses and positive-energy photons | Negative masses and negative-energy photons |
| Metric `g_{μν}` | Metric `ḡ_{μν}` |
| Geodesics calculated from `g_{μν}` | Geodesics calculated from `ḡ_{μν}` |
| Ordinary visible matter | Invisible sector intended to replace dark matter and dark energy effects |

The desired Newtonian interaction pattern is:

| Source and test body | Interaction |
|---|---|
| positive / positive | attraction |
| negative / negative | attraction |
| positive / negative | mutual repulsion |

This differs from the naive insertion of negative mass into ordinary general relativity, which produces the Bondi runaway pathology. Janus attempts to avoid that behaviour by assigning the two sectors distinct metrics and distinct geodesics.

The programme is used by its authors to address:

- cosmic acceleration without a cosmological constant;
- apparent dark-matter effects through a repulsive negative-mass environment;
- large cosmic voids and repeller structures;
- rapid formation of early galaxies;
- negative gravitational lensing;
- an early-universe regime with jointly varying physical constants;
- alternatives to black-hole interiors.

These are claims or research directions of the Janus programme. They are not treated in this dossier as established conclusions.

---

## 4. Publication lineage and versioning

The stored research distinguishes the successive versions rather than blending them into a single polished narrative.

| Date | Document or phase | Role |
|---|---|---|
| 1994–1995 | Early missing-mass and twin-universe papers | Initial physical intuition |
| 2014 | Coupled bimetric equations with positive and negative masses | First modern Janus formulation |
| 2015 | Lagrangian derivation of coupled equations | Attempt to derive the model from an action |
| 2015 | Schwarzschild-singularity paper | Strong-field extension |
| 2018 | Type-Ia supernova analysis | Background cosmology fit |
| 2018 | CMB and symplectic papers | Early-universe and symmetry claims |
| January 2019 | Damour critique | Demonstrates a contradiction in the older equations |
| 2019 | Petit, D'Agostini and Debergh response | Repair attempt |
| November 2024 | EPJ C article | Current peer-reviewed baseline |
| 2025–2026 | Self-hosted extensions | DESI interpretation, variable constants, inflation alternative, galactic dynamics, compact objects |

The project treats the 2024 EPJ C paper as the current reference point for the field-equation audit.

---

## 5. The 2024 action and field equations

The 2024 paper proposes a two-layer action of the form:

```math
\begin{aligned}
A ={}&
\int_{\mathscr E}
\left(
\frac{1}{2\chi}R + S + \mathcal S
\right)
\sqrt{|g|}\,d^4x
\\
&+
\int_{\mathscr E}
\left(
\frac{\kappa}{2\bar\chi}\bar R
+\bar S+\bar{\mathcal S}
\right)
\sqrt{|\bar g|}\,d^4x .
\end{aligned}
```

Here:

- `R` and `R̄` are the Ricci scalars of the two metrics;
- `S` and `S̄` represent the ordinary source sectors;
- `𝒮` and `𝒮̄` are intended to generate the cross-sector interaction tensors;
- `χ` and `χ̄` are gravitational coupling constants;
- the paper selects `κ = -1` to obtain the desired Newtonian interaction signs.

Define:

```math
f = \sqrt{\frac{|\bar g|}{|g|}},
\qquad
f^{-1} = \sqrt{\frac{|g|}{|\bar g|}}.
```

The field equations are written as:

```math
G_{\mu\nu}(g)
=
\chi
\left[
T_{\mu\nu}
+
f\mathcal T_{\mu\nu}
\right],
```

```math
\bar G_{\mu\nu}(\bar g)
=
\kappa\bar\chi
\left[
\bar T_{\mu\nu}
+
f^{-1}\bar{\mathcal T}_{\mu\nu}
\right].
```

For the Janus sign choice:

```math
\kappa=-1.
```

The central mathematical issue is that the general interaction functionals and tensors are not fully specified.

---

## 6. What works mathematically within the reduced cosmological model

### 6.1 Homogeneous FLRW reduction

For two FLRW metrics with scale factors `a` and `ā`, the paper obtains:

```math
\rho c^2a^3+\bar\rho\,\bar c^2\bar a^3=E,
```

where `E` is constant, followed by:

```math
a^2\ddot a=-\frac{4\pi G}{c^2}E,
```

```math
\bar a^2\ddot{\bar a}=+\frac{4\pi G}{\bar c^2}E.
```

The spatial curvature indices are selected as:

```math
k=\bar k=-1.
```

For the positive sector, define:

```math
C=-\frac{4\pi G}{c^2}E.
```

When:

```math
E<0,
```

then:

```math
C>0,
```

and therefore:

```math
\ddot a=\frac{C}{a^2}>0.
```

The positive sector accelerates.

Multiplying by `ȧ`:

```math
\dot a\ddot a=\frac{C\dot a}{a^2}.
```

Using:

```math
\frac{d}{dt}\left(\frac{1}{a}\right)
=
-\frac{\dot a}{a^2},
```

one obtains:

```math
\frac{1}{2}\frac{d}{dt}\left(\dot a^2\right)
=
-C\frac{d}{dt}\left(\frac{1}{a}\right).
```

After integration:

```math
\dot a^2
=
C_0-\frac{2C}{a}.
```

At large `a`:

```math
\ddot a\rightarrow 0^+,
\qquad
\dot a\rightarrow \sqrt{C_0}.
```

The expansion remains accelerated while asymptotically approaching a linear law rather than a de-Sitter exponential expansion.

A parametric form used in the Janus literature is:

```math
a(u)=A\cosh^2u,
```

```math
t(u)=A\left(\sinh u\cosh u+u\right).
```

Then:

```math
\dot a=\tanh u,
```

```math
\ddot a=\frac{1}{2A\cosh^4u},
```

```math
q
=
-\frac{a\ddot a}{\dot a^2}
=
-\frac{1}{2\sinh^2u}.
```

Thus:

```math
q<0,
```

and:

```math
q\rightarrow 0^-
\quad
\text{as}
\quad
u\rightarrow\infty.
```

### Conclusion

Within the homogeneous FLRW dust ansatz, the model produces a mathematically coherent declining positive acceleration.

---

### 6.2 Newtonian force law as a phenomenological model

A simple Newtonian representation is:

```math
\nabla^2\Phi_+
=
4\pi G(\rho_+-\rho_-),
```

```math
\Phi_-=-\Phi_+.
```

The corresponding accelerations are:

```math
\mathbf a_+
=
-\nabla\Phi_+,
```

```math
\mathbf a_-
=
-\nabla\Phi_-
=
\nabla\Phi_+.
```

This reproduces:

- attraction between two positive-sector bodies;
- attraction between two negative-sector bodies;
- repulsion between opposite-sector bodies.

The Newtonian rule set is internally usable as a phenomenological model. The unresolved question is whether it arises from a complete, generally covariant, stable relativistic action.

---

## 7. Initial identification of the closure problem

The Einstein tensors satisfy:

```math
\nabla^\mu G_{\mu\nu}(g)=0,
```

```math
\bar\nabla^\mu \bar G_{\mu\nu}(\bar g)=0.
```

Therefore:

```math
\nabla^\mu
\left[
T_{\mu\nu}
+
f\mathcal T_{\mu\nu}
\right]
=0,
```

```math
\bar\nabla^\mu
\left[
\bar T_{\mu\nu}
+
f^{-1}\bar{\mathcal T}_{\mu\nu}
\right]
=0.
```

The paper also imposes separate conservation conditions. However, those stronger conditions require additional assumptions. The Bianchi identities alone imply conservation of each combined source, not automatic separate conservation of every component.

A second issue is that zero divergence does not uniquely determine a rank-two tensor.

A symmetric tensor in four spacetime dimensions has ten independent components. Four divergence equations provide at most four constraints. Under static diagonal spherical symmetry, the tensor contains three radial functions but only one independent conservation ordinary differential equation.

This underdetermination is developed rigorously in **Iteration 1** below.

---

## 8. Damour criticism and the versioning issue

Thibault Damour analysed an earlier Janus formulation and identified a concrete contradiction.

In the older equations, ordinary matter was constrained by two covariant-conservation laws associated with two different metrics. A dust distribution could be forced to follow two distinct geodesic structures simultaneously.

For a static spherical body, the hydrostatic-equilibrium equations led to incompatible pressure-gradient relations of schematic form:

```math
\partial_i p
=
+\rho\,\partial_i U,
```

and:

```math
\partial_i p
=
-\rho\,\partial_i U.
```

The pressure would have to increase and decrease outward at the same time.

The correct version-sensitive conclusion is:

- the pre-2019 equations failed an explicit consistency test;
- later versions must be assessed as revised models;
- the 2024 revision is not automatically invalidated by the older contradiction;
- the 2024 revision nevertheless retains a distinct closure problem because its general interaction tensors are not explicitly derived.

---

## 9. Stability question

The 2024 action uses:

```math
\kappa=-1.
```

With positive `χ̄`, the second Einstein-Hilbert term carries the opposite sign:

```math
+\frac{1}{2\chi}
R\sqrt{|g|}
\qquad
\text{versus}
\qquad
-\frac{1}{2\bar\chi}
\bar R\sqrt{|\bar g|}.
```

This raises a serious question. After linearisation, one spin-2 sector may acquire a wrong-sign kinetic term. In field-theory language, this indicates a possible ghost or an energy functional unbounded from below.

This issue is distinct from the Boulware-Deser ghost known from generic nonlinear bimetric gravity. Hassan-Rosen bimetric gravity is relevant as a benchmark because it uses a carefully tuned nonlinear interaction potential and a corresponding constraint structure to remove the generic Boulware-Deser mode.

The Janus programme has not yet supplied a complete Hamiltonian or perturbative analysis demonstrating:

- the complete propagating spectrum;
- the number of physical degrees of freedom;
- the absence of a Boulware-Deser mode;
- the absence of wrong-sign kinetic modes;
- the absence of tachyonic instabilities;
- the absence of gradient instabilities;
- a bounded Hamiltonian or an alternative explicit stability mechanism.

### Current classification

> Stability has not been demonstrated. The sign structure makes it a priority issue.

---

## 10. Strong-field and Schwarzschild-singularity analysis

A Janus-related strong-field paper proposes a coordinate transformation:

```math
r
=
R_s\left(1+\log\cosh\rho\right).
```

However:

```math
\log\cosh\rho\geq 0.
```

Therefore:

```math
r\geq R_s.
```

The transformation covers the exterior region and creates a double exterior geometry joined at a throat:

```math
r=R_s.
```

It does not cover:

```math
0<r<R_s,
```

and it never reaches:

```math
r=0.
```

For the Schwarzschild vacuum metric, the Kretschmann scalar is:

```math
K
=
R_{\alpha\beta\gamma\delta}
R^{\alpha\beta\gamma\delta}
=
\frac{48G^2M^2}{c^4r^6}.
```

As:

```math
r\rightarrow 0,
```

one obtains:

```math
K\rightarrow\infty.
```

A coordinate transformation cannot remove a scalar-invariant divergence.

A nonsingular alternative geometry may still be proposed, but it must be described as a new geometric construction or modified field-theory solution rather than merely as a coordinate removal of the Schwarzschild singularity.

---

## 11. Observational status

### 11.1 What has been fitted

A 2018 Janus paper derived a magnitude-redshift relation from the background solution and compared a one-parameter version with 740 type-Ia supernovae. The paper reported a good fit.

This demonstrates that the reduced background expansion history is not immediately excluded by a supernova Hubble diagram.

It does not establish full cosmological viability.

### 11.2 What remains to be demonstrated

A competitive cosmological model must calculate and jointly fit:

| Domain | Required output |
|---|---|
| Type-Ia supernovae | luminosity-distance curve |
| BAO | standard-ruler distances and expansion history |
| CMB | acoustic peak locations, heights and damping tail |
| BBN | light-element abundances |
| Structure growth | `fσ₈`, matter power spectrum and redshift evolution |
| Weak lensing | shear correlations and convergence maps |
| Galaxy dynamics | rotation curves and cluster-scale behaviour |
| Gravitational waves | propagation speed, damping and possible extra modes |
| Local gravity | Solar-System and binary-pulsar constraints |
| Strong fields | compact-object metrics and perturbative stability |

Recent DESI results are relevant because they have sharpened the discussion around evolving dark energy. Some Janus documents argue that a declining acceleration is qualitatively compatible with this direction of travel.

However:

> A qualitative resemblance is not a likelihood analysis and does not select Janus over other dynamical-dark-energy models.

---

## 12. Initial audit scorecard

| Question | Assessment |
|---|---|
| Is the motivating physical idea intelligible? | **Yes** |
| Can the Newtonian force law avoid the naive runaway problem phenomenologically? | **Yes, in principle** |
| Does the reduced FLRW model generate cosmic acceleration? | **Yes** |
| Does the acceleration naturally decline over time? | **Yes** |
| Did the early equations contain a real mathematical contradiction? | **Yes** |
| Has the 2024 revision completely resolved the Bianchi problem? | **Not demonstrated** |
| Are the interaction tensors explicitly defined in general? | **No** |
| Does zero divergence uniquely determine them? | **No** |
| Has general covariance been demonstrated for every interaction term? | **Not yet** |
| Has the propagating spectrum been derived? | **No** |
| Has ghost freedom been demonstrated? | **No** |
| Has nonlinear well-posedness been demonstrated? | **No** |
| Has full cosmological perturbation theory been published? | **Not in the public corpus reviewed for the initial assessment** |
| Has a joint CMB + BAO + SN + growth likelihood analysis been published? | **Not in the public corpus reviewed for the initial assessment** |
| Has the black-hole singularity been removed by a coordinate change? | **No** |
| Is Janus presently a validated replacement for ΛCDM? | **No** |
| Is it mathematically interesting enough to study seriously? | **Yes** |

---

## 13. Minimum validation programme

A decisive evaluation requires five concrete deliverables.

### 13.1 Complete covariant interaction action

The missing functional must be written explicitly:

```math
\mathcal S
=
\mathcal S
\left(
g_{\mu\nu},
\bar g_{\mu\nu},
\Psi_+,
\Psi_-,
\nabla\Psi_+,
\bar\nabla\Psi_-,
\ldots
\right).
```

It must be clear which fields are independent and how each transforms.

### 13.2 Complete variational derivation

The derivation must establish:

```math
\frac{\delta A}{\delta g^{\mu\nu}}
=
0,
```

```math
\frac{\delta A}{\delta \bar g^{\mu\nu}}
=
0,
```

```math
\frac{\delta A}{\delta \Psi_+}
=
0,
```

```math
\frac{\delta A}{\delta \Psi_-}
=
0.
```

It must show exactly which conservation laws follow from Noether identities and matter equations of motion.

### 13.3 Hamiltonian and perturbative stability analysis

Linearise around Minkowski space and around the cosmological background:

```math
g_{\mu\nu}
=
\eta_{\mu\nu}
+
h_{\mu\nu},
```

```math
\bar g_{\mu\nu}
=
\eta_{\mu\nu}
+
\bar h_{\mu\nu}.
```

Diagonalise the quadratic action. Determine:

- the kinetic matrix;
- the eigenmodes;
- the masses;
- the propagation speeds;
- the signs of kinetic energies;
- the nonlinear constraint count.

### 13.4 Cosmological perturbation pipeline

Derive scalar, vector and tensor perturbation equations. Implement them in a numerical Boltzmann solver. Compare Janus against ΛCDM and dynamical-dark-energy alternatives using identical datasets and explicit priors.

The required output is not a single curve. It is a joint posterior distribution and a model-comparison measure such as Bayesian evidence, AIC, or BIC.

### 13.5 Coordinate-invariant strong-field analysis

For each proposed compact-object geometry, compute:

```math
R,
```

```math
R_{\mu\nu}R^{\mu\nu},
```

```math
R_{\alpha\beta\gamma\delta}
R^{\alpha\beta\gamma\delta},
```

together with:

- geodesic completeness;
- junction conditions;
- causal structure;
- perturbative stability.

---

# Part II — Active resolution phase

## 14. Ordered research roadmap

The project entered an active resolution phase with the following workstreams.

### Workstream 1 — Explicit covariant interaction action

Specify and audit a complete interaction action, including:

- the dependency structure of the interaction functionals;
- the definition of the induced interaction tensors;
- both metric variations;
- both matter variations;
- the diffeomorphism symmetry group.

### Workstream 2 — Bianchi identities and conservation laws

Verify the conservation structure without assuming determinant ratios are constant. Determine which identities follow:

- directly from geometry;
- from matter equations of motion;
- from diagonal diffeomorphism invariance;
- only under restricted ansätze.

### Workstream 3 — Linearised perturbations and stability

Linearise the two-metric action around:

- Minkowski space;
- homogeneous cosmological backgrounds.

Derive the kinetic matrix and test for:

- wrong-sign kinetic modes;
- Boulware-Deser ghosts;
- tachyons;
- gradient instabilities;
- constraint failures.

### Workstream 4 — Cosmological perturbations and observations

Derive cosmological perturbation equations and define a numerical observational-validation pipeline for:

- CMB;
- BAO;
- supernovae;
- structure growth;
- weak lensing;
- gravitational-wave propagation;
- local constraints.

### Workstream 5 — Strong-field invariant checks

Perform coordinate-invariant checks for compact-object geometries, including:

- curvature invariants;
- global chart coverage;
- geodesic completeness;
- throat or junction conditions;
- perturbative stability.

---

## 15. Daily reporting arrangement

Daily JANUS progress reports were scheduled for:

```text
09:00 Dublin time
```

The reporting brief is to continue the next unresolved mathematical issue, prioritising:

1. explicit covariant interaction action and closure;
2. Bianchi identities and conservation laws;
3. linearised perturbations and stability;
4. cosmological perturbations and observational tests;
5. invariant strong-field analysis.

Each report is intended to distinguish:

- completed derivations;
- evidence found;
- unresolved questions;
- the next concrete step.

---

# Part III — Iteration 1

# Iteration 1 — Interaction-tensor closure and Bianchi audit (revised)

## 16. Scope

The purpose of this iteration is not to prove that the Janus model is impossible.

It tests a specific claim in the 2024 formulation:

> the cross-sector interaction tensors need not be explicitly supplied because their form is imposed by the Bianchi identities.

The audit shows that the Bianchi identities impose constraints, but do not uniquely construct the missing tensors.

---

## 17. Field equations under examination

Use:

```math
G_{\mu\nu}(g)
=
\chi
\left[
T_{\mu\nu}
+
f\mathcal T_{\mu\nu}
\right],
```

```math
\bar G_{\mu\nu}(\bar g)
=
\kappa\bar\chi
\left[
\bar T_{\mu\nu}
+
f^{-1}\bar{\mathcal T}_{\mu\nu}
\right],
```

with:

```math
f
=
\sqrt{\frac{|\bar g|}{|g|}},
```

and:

```math
\kappa=-1
```

in the 2024 paper.

---

## 18. Exact consequence of the Bianchi identities

For the first metric:

```math
\nabla^\mu G_{\mu\nu}(g)
=
0.
```

For the second metric:

```math
\bar\nabla^\mu \bar G_{\mu\nu}(\bar g)
=
0.
```

Therefore:

```math
\boxed{
\nabla^\mu
\left[
T_{\mu\nu}
+
f\mathcal T_{\mu\nu}
\right]
=
0
}
```

and:

```math
\boxed{
\bar\nabla^\mu
\left[
\bar T_{\mu\nu}
+
f^{-1}\bar{\mathcal T}_{\mu\nu}
\right]
=
0
}
```

These are the exact logical consequences.

The stronger separate relations:

```math
\nabla^\mu T_{\mu\nu}
=
0,
```

```math
\nabla^\mu
\left(
f\mathcal T_{\mu\nu}
\right)
=
0,
```

do not follow from the Bianchi identity alone.

Likewise, the barred-sector relations:

```math
\bar\nabla^\mu \bar T_{\mu\nu}
=
0,
```

```math
\bar\nabla^\mu
\left(
f^{-1}\bar{\mathcal T}_{\mu\nu}
\right)
=
0
```

require additional assumptions.

They may follow from:

- the matter equations of motion;
- a specified interaction action;
- a stated symmetry;
- a restricted ansatz.

They cannot simply be inferred by splitting the divergence of a sum.

### Finding 1

The Bianchi identities guarantee conservation of each combined source appearing in the Einstein equations. They do not automatically guarantee separate conservation of each summand.

---

## 19. Action-dependency audit

A complete bimetric theory should be written as:

```math
\begin{aligned}
S_{\text{tot}}
={}&
\frac{1}{2\chi}
\int
\sqrt{|g|}
R(g)\,d^4x
\\
&+
\frac{\kappa}{2\bar\chi}
\int
\sqrt{|\bar g|}
\bar R(\bar g)\,d^4x
\\
&+
S_+[g,\psi_+]
+
S_-[\bar g,\psi_-]
\\
&+
S_{\text{int}}
[g,\bar g,\psi_+,\psi_-].
\end{aligned}
```

Define:

```math
V^{(g)}_{\mu\nu}
=
-\frac{2}{\sqrt{|g|}}
\frac{\delta S_{\text{int}}}
{\delta g^{\mu\nu}},
```

```math
V^{(\bar g)}_{\mu\nu}
=
-\frac{2}{\sqrt{|\bar g|}}
\frac{\delta S_{\text{int}}}
{\delta \bar g^{\mu\nu}}.
```

The complete variation of the interaction action is:

```math
\delta S_{\text{int}}
=
\int d^4x
\left[
\frac{\delta S_{\text{int}}}
{\delta g^{\mu\nu}}
\delta g^{\mu\nu}
+
\frac{\delta S_{\text{int}}}
{\delta \bar g^{\mu\nu}}
\delta \bar g^{\mu\nu}
+
\frac{\delta S_{\text{int}}}
{\delta \psi_+}
\delta\psi_+
+
\frac{\delta S_{\text{int}}}
{\delta \psi_-}
\delta\psi_-
\right].
```

The 2024 paper introduces interaction functionals `𝒮` and `𝒮̄`, but does not state their full dependency structure.

This creates a fork:

| Case | Consequence |
|---|---|
| Interaction functionals depend on both metrics | Both cross-variation terms must be included |
| Interaction functional depends only on one metric | The cross-sector mechanism must be specified explicitly |
| Interaction tensor is introduced directly by ansatz | The result is a constitutive model, not a complete action derivation |

### Finding 2

The interaction sector is not closed until the arguments of the interaction functionals are declared and every resulting variation is retained.

This is a closure gap, not yet a no-go theorem.

---

## 20. Proper covariant Noether identity

Assume:

```math
S_{\text{int}}
=
S_{\text{int}}
[g,\bar g,\psi_+,\psi_-]
```

and assume diagonal diffeomorphism invariance.

Under an infinitesimal transformation generated by `ξ^μ`:

```math
\delta_\xi g_{\mu\nu}
=
\nabla_\mu\xi_\nu
+
\nabla_\nu\xi_\mu,
```

```math
\delta_\xi \bar g_{\mu\nu}
=
\bar\nabla_\mu\xi_\nu
+
\bar\nabla_\nu\xi_\mu.
```

After integrating by parts, diffeomorphism invariance yields a linked identity of schematic form:

```math
\sqrt{|g|}
\nabla^\mu
V^{(g)}_{\mu\nu}
+
\sqrt{|\bar g|}
\bar\nabla^\mu
V^{(\bar g)}_{\mu\nu}
+
\mathcal E_+
\cdot
\mathcal D_\nu\psi_+
+
\mathcal E_-
\cdot
\mathcal D_\nu\psi_-
=
0,
```

where:

```math
\mathcal E_+
=
\frac{\delta S_{\text{tot}}}{\delta\psi_+},
```

```math
\mathcal E_-
=
\frac{\delta S_{\text{tot}}}{\delta\psi_-}.
```

On the matter equations of motion:

```math
\mathcal E_+=0,
\qquad
\mathcal E_-=0,
```

so:

```math
\boxed{
\sqrt{|g|}
\nabla^\mu
V^{(g)}_{\mu\nu}
+
\sqrt{|\bar g|}
\bar\nabla^\mu
V^{(\bar g)}_{\mu\nu}
=
0
}
```

The interaction divergences are linked. They do not generically vanish independently.

### Finding 3

A complete Janus action must derive the conservation structure from Noether identities. Separate zero divergences cannot be inserted without proof.

---

## 21. Static spherical metrics

Use:

```math
ds^2
=
e^{\nu(r)}dt^2
-
e^{\lambda(r)}dr^2
-
r^2d\theta^2
-
r^2\sin^2\theta\,d\varphi^2,
```

```math
d\bar s^2
=
e^{\bar\nu(r)}dt^2
-
e^{\bar\lambda(r)}dr^2
-
r^2d\theta^2
-
r^2\sin^2\theta\,d\varphi^2.
```

The determinants are:

```math
g
=
-
e^{\nu+\lambda}
r^4
\sin^2\theta,
```

```math
\bar g
=
-
e^{\bar\nu+\bar\lambda}
r^4
\sin^2\theta.
```

Therefore:

```math
\boxed{
f(r)
=
\sqrt{
\frac{
|\bar g|
}{
|g|
}
}
=
\exp
\left[
\frac{
\bar\nu+\bar\lambda-\nu-\lambda
}{2}
\right]
}
```

and:

```math
\boxed{
\frac{f'}{f}
=
\frac{1}{2}
\left(
\bar\nu'
+
\bar\lambda'
-
\nu'
-
\lambda'
\right)
}
```

Stationarity implies:

```math
\partial_t f
=
0.
```

It does not imply:

```math
f'
=
0.
```

The ratio is constant only if:

```math
\bar\nu'
+
\bar\lambda'
=
\nu'
+
\lambda'.
```

A sufficient restricted case is:

```math
\nu+\lambda=0,
```

```math
\bar\nu+\bar\lambda=0.
```

Then:

```math
f=1.
```

This occurs in a restricted Schwarzschild-gauge subclass, not generically.

### Finding 4

The determinant ratio is generally radial. It is not automatically constant merely because the geometry is stationary.

---

## 22. Exact radial divergence under spherical symmetry

Let:

```math
X^\mu{}_{\nu}
=
\operatorname{diag}
\left(
A(r),
B(r),
C(r),
C(r)
\right).
```

The relevant Christoffel symbols are:

```math
\Gamma^t{}_{tr}
=
\frac{\nu'}{2},
```

```math
\Gamma^r{}_{rr}
=
\frac{\lambda'}{2},
```

```math
\Gamma^\theta{}_{\theta r}
=
\Gamma^\varphi{}_{\varphi r}
=
\frac{1}{r}.
```

For a mixed tensor:

```math
\nabla_\mu X^\mu{}_{\nu}
=
\partial_\mu X^\mu{}_{\nu}
+
\Gamma^\mu{}_{\mu\alpha}
X^\alpha{}_{\nu}
-
\Gamma^\alpha{}_{\mu\nu}
X^\mu{}_{\alpha}.
```

For the radial component:

```math
\begin{aligned}
\nabla_\mu X^\mu{}_r
={}&
B'
+
\left(
\Gamma^t{}_{tr}
+
\Gamma^r{}_{rr}
+
\Gamma^\theta{}_{\theta r}
+
\Gamma^\varphi{}_{\varphi r}
\right)
B
\\
&-
\Gamma^t{}_{tr}A
-
\Gamma^r{}_{rr}B
-
\Gamma^\theta{}_{\theta r}C
-
\Gamma^\varphi{}_{\varphi r}C.
\end{aligned}
```

The `λ'` terms cancel.

Therefore:

```math
\boxed{
\nabla_\mu X^\mu{}_r
=
B'
+
\frac{\nu'}{2}(B-A)
+
\frac{2}{r}(B-C)
}
```

The unweighted conservation condition is:

```math
\boxed{
B'
+
\frac{\nu'}{2}(B-A)
+
\frac{2}{r}(B-C)
=
0
}
```

---

## 23. Weighted radial divergence

The Janus condition contains the determinant ratio:

```math
\nabla_\mu
\left(
fX^\mu{}_r
\right)
=
0.
```

Define:

```math
Y^\mu{}_{\nu}
=
fX^\mu{}_{\nu}.
```

Then:

```math
Y^\mu{}_{\nu}
=
\operatorname{diag}
\left(
fA,
fB,
fC,
fC
\right).
```

Applying the previous calculation:

```math
(fB)'
+
\frac{\nu'}{2}
(fB-fA)
+
\frac{2}{r}
(fB-fC)
=
0.
```

Divide by `f ≠ 0`:

```math
\boxed{
B'
+
\frac{f'}{f}B
+
\frac{\nu'}{2}(B-A)
+
\frac{2}{r}(B-C)
=
0
}
```

The additional term:

```math
\frac{f'}{f}B
```

disappears only when:

```math
f'=0,
```

or when:

```math
B=0.
```

### Finding 5

The weighted Bianchi condition cannot generally be replaced by an ordinary zero-divergence condition merely because the metrics are stationary.

---

## 24. Explicit parametrisation and underdetermination

Starting from:

```math
B'
+
\frac{f'}{f}B
+
\frac{\nu'}{2}(B-A)
+
\frac{2}{r}(B-C)
=
0,
```

solve for `C`:

```math
\boxed{
C
=
B
+
\frac{r}{2}
\left[
B'
+
\frac{f'}{f}B
+
\frac{\nu'}{2}(B-A)
\right]
}
```

Choose any sufficiently regular functions:

```math
A(r),
\qquad
B(r).
```

Then the conservation law determines:

```math
C(r).
```

Therefore the tensor belongs to a family:

```math
X^\mu{}_{\nu}[A,B]
=
\operatorname{diag}
\left(
A,
B,
C[A,B],
C[A,B]
\right).
```

### Finding 6

The conservation equation does not uniquely determine the tensor. It leaves two arbitrary radial functions.

---

## 25. Anisotropic-fluid form

Write:

```math
X^\mu{}_{\nu}
=
\operatorname{diag}
\left(
\varepsilon,
-p_r,
-p_t,
-p_t
\right).
```

Thus:

```math
A=\varepsilon,
```

```math
B=-p_r,
```

```math
C=-p_t.
```

The weighted conservation equation becomes:

```math
-p_r'
-
\frac{f'}{f}p_r
-
\frac{\nu'}{2}
(\varepsilon+p_r)
-
\frac{2}{r}
(p_r-p_t)
=
0.
```

Therefore:

```math
\boxed{
p_r'
=
-
\frac{\nu'}{2}
(\varepsilon+p_r)
-
\frac{2}{r}
(p_r-p_t)
-
\frac{f'}{f}p_r
}
```

For an isotropic fluid:

```math
p_r=p_t=p,
```

one obtains:

```math
\boxed{
p'
=
-
\frac{\nu'}{2}
(\varepsilon+p)
-
\frac{f'}{f}p
}
```

If:

```math
f=1,
```

this reduces to:

```math
\boxed{
p'
=
-
\frac{\nu'}{2}
(\varepsilon+p)
}
```

This is the familiar local hydrostatic-conservation identity used when deriving the Tolman-Oppenheimer-Volkoff equation.

### Interpretation

The conservation law supplies an equilibrium equation.

It does not supply:

- an equation of state;
- a density profile;
- an anisotropy law;
- a cross-sector coupling law;
- a complete source tensor.

### Finding 7

A zero-divergence condition is an equilibrium constraint, not a constitutive law.

---

## 26. Degree-of-freedom count

A symmetric rank-two tensor in four spacetime dimensions has:

```math
\frac{4(4+1)}{2}
=
10
```

independent components.

A divergence-free condition supplies at most four differential equations:

```math
\nabla^\mu X_{\mu\nu}
=
0,
\qquad
\nu=0,1,2,3.
```

A local count leaves:

```math
10-4=6
```

undetermined component functions before further structure is imposed.

Under static diagonal spherical symmetry:

```math
X^\mu{}_{\nu}
=
\operatorname{diag}(A,B,C,C),
```

there are three radial functions:

```math
A(r),
\qquad
B(r),
\qquad
C(r).
```

Only one independent radial conservation equation remains.

Therefore:

```math
3-1=2.
```

Two arbitrary radial functions remain until constitutive relations, boundary conditions, or an explicit interaction action are supplied.

Boundary conditions may restrict a solution family. They do not manufacture the missing coupling law.

### Finding 8

Even under severe symmetry reduction, the Bianchi identities leave a two-function family of admissible interaction tensors.

---

## 27. Weak-field nuance

The determinant-ratio issue does not automatically invalidate a leading-order Newtonian approximation.

Assume:

```math
\nu,
\lambda,
\bar\nu,
\bar\lambda
=
O(\epsilon),
```

with:

```math
\epsilon\ll1.
```

Then:

```math
f
=
\exp
\left[
\frac{
\bar\nu+\bar\lambda-\nu-\lambda
}{2}
\right]
=
1+O(\epsilon).
```

Therefore:

```math
\frac{f'}{f}
=
O\left(
\frac{\epsilon}{L}
\right),
```

where `L` is a characteristic radial scale.

For nonrelativistic matter:

```math
\frac{p}{\rho c^2}
=
O(\epsilon).
```

Hence:

```math
\frac{f'}{f}p
=
O
\left(
\frac{\epsilon^2\rho c^2}{L}
\right).
```

The leading hydrostatic term behaves as:

```math
\frac{\nu'}{2}
(\rho c^2+p)
=
O
\left(
\frac{\epsilon\rho c^2}{L}
\right).
```

Therefore the correction term is suppressed by an additional order:

```math
\frac{
(f'/f)p
}{
(\nu'/2)(\rho c^2+p)
}
=
O(\epsilon).
```

### Finding 9

Treating:

```math
f\simeq1
```

may be acceptable at leading Newtonian order under controlled assumptions.

It is not an exact consequence of stationarity and cannot support a generic strong-field argument.

---

## 28. Relation to Damour's criticism

Damour's criticism of earlier Janus versions concerned contradiction.

The 2024 audit concerns underdetermination.

These are different failure modes.

| Version | Principal issue identified |
|---|---|
| Janus 2014 | incompatible conservation structure |
| Janus 2019 | attempted repair still yields contradictory motion and pressure equations |
| Janus 2024 | interaction action and interaction tensors remain incompletely specified |

The newer formulation should not be rejected merely by repeating an objection aimed at an older version. It must be tested on its own equations.

However, its own equations still require closure.

---

## 29. Corrected conclusion of Iteration 1

Iteration 1 demonstrates:

```math
f(r)
=
\sqrt{
\frac{
|\bar g|
}{
|g|
}
}
=
\exp
\left[
\frac{
\bar\nu+\bar\lambda-\nu-\lambda
}{2}
\right]
```

is generally a radial function.

Stationarity does not imply:

```math
f'(r)=0.
```

The correct weighted conservation equation is:

```math
B'
+
\frac{f'}{f}B
+
\frac{\nu'}{2}(B-A)
+
\frac{2}{r}(B-C)
=
0.
```

This is one equation for three radial functions.

Therefore:

> The Bianchi identities constrain the interaction tensor but do not uniquely construct it.

Iteration 1 does **not** prove that no consistent Janus interaction action can exist.

A suitable covariant action may still be possible.

But it must be written explicitly, varied completely, and tested.

---

## 30. Next work package: Iteration 2

The next iteration is to classify explicit candidate interaction actions.

Each candidate must pass five gates.

| Gate | Question |
|---|---|
| Covariance | Is the complete action invariant under a clearly defined diffeomorphism group? |
| Closure | Are all metric and matter equations derived from the same explicit action? |
| Newtonian signs | Does the weak-field limit produce attraction for like sectors and repulsion for opposite sectors? |
| Noether consistency | Do the conservation laws arise from the action rather than being inserted manually? |
| Stability | Does the quadratic action contain wrong-sign kinetic modes, tachyons, gradient instabilities, or a Boulware-Deser ghost? |

A useful benchmark is Hassan-Rosen bimetric gravity because it supplies the level of mathematical completeness required to address the generic Boulware-Deser instability.

The aim is not to force Janus into the Hassan-Rosen framework.

The aim is to determine whether a Janus-compatible covariant interaction action can exist while preserving:

- the desired Newtonian sign pattern;
- the correct Noether structure;
- a stable propagating spectrum.

---

# Part IV — Source index retained from the research notes

## 31. Principal sources

The following URLs were retained from the initial research notes. They are included here as a working source index for future verification and bibliography work.

1. Official Janus publication map:  
   <https://januscosmologicalmodel.com/map>

2. 2024 EPJ C paper:  
   <https://link.springer.com/article/10.1140/epjc/s10052-024-13569-w>

3. Damour 2019 critique:  
   <https://www.ihes.fr/~damour/publications/JanusJanvier2019-1.pdf>

4. Damour 2022 note:  
   <https://www.ihes.fr/~damour/publications/JanusDecembre2022c.pdf>

5. Hassan-Rosen ghost-free bimetric-gravity benchmark:  
   <https://arxiv.org/abs/1109.3515>

6. Janus-related strong-field paper:  
   <https://arxiv.org/abs/2103.12845>

7. DESI DR2 cosmological-constraints paper cited in the initial notes:  
   <https://arxiv.org/abs/2503.14738>

---

## 32. Current project status

### Completed

- Initial objective assessment.
- Separation of the principal Janus versions.
- Identification of the interaction-tensor closure gap.
- Exact static-spherical determinant-ratio calculation.
- Exact weighted radial divergence equation.
- Explicit proof of underdetermination under spherical symmetry.
- Degree-of-freedom count.
- Weak-field qualification.
- Covariant next-step template.
- Research roadmap.

### In progress

- Classification of explicit covariant candidate interaction actions.

### Pending

- Full variation of each candidate action.
- Noether-identity derivation for each candidate.
- Newtonian sign audit.
- Minkowski linearisation.
- Kinetic-matrix calculation.
- Ghost, tachyon, and gradient-instability checks.
- Nonlinear constraint count.
- Cosmological perturbation equations.
- Numerical comparison pipeline.
- Strong-field invariant analysis of candidate compact-object geometries.

---

## 33. Working conclusion

The Janus programme has a clear mathematical nucleus and a clear bottleneck.

The nucleus is the reduced two-sector cosmological mechanism, which can generate a declining positive acceleration.

The bottleneck is the missing general interaction action.

Until that interaction sector is specified and its stability demonstrated, Janus remains an incomplete framework rather than a closed theory.

The next decisive move is not another qualitative cosmological curve.

It is the construction, variation, and linearised audit of explicit candidate covariant interaction actions.

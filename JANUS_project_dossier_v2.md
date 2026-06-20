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


---

# Part V — Iteration 2

# JANUS Project — Iteration 2

## Candidate covariant interaction actions: classification, integrability audit, and kinetic-sign test

**Project:** JANUS  
**Iteration:** 2  
**Status:** Completed research checkpoint  
**Date:** 2026-05-30  
**Purpose:** Classify explicit covariant interaction-action families capable of closing the 2024 Janus equations, identify which mathematical requirements each family satisfies, and prove the first stability obstruction for the branch closest to the published Janus sign choice.

---

# 1. Scope

Iteration 1 established that the Bianchi identities do not uniquely construct the missing Janus interaction tensors. A complete relativistic model therefore requires an explicit interaction action.

Iteration 2 asks:

> What classes of local covariant interaction actions could close the model, and which of them survive the first mathematical consistency tests?

The analysis is deliberately modular. It distinguishes:

1. **closure**: whether every interaction tensor is produced by a declared action;
2. **covariance**: whether the action has a defined diffeomorphism symmetry;
3. **integrability**: whether both metric-source tensors can arise as variations of one common action;
4. **Newtonian sign matching**: whether like sectors attract and unlike sectors repel;
5. **kinetic stability**: whether any propagating spin-2 mode has a wrong-sign kinetic term;
6. **Boulware–Deser stability**: whether nonlinear constraints remove the extra scalar ghost familiar from generic bimetric theories.

The last two issues are different. A theory can eliminate the Boulware–Deser ghost and still contain a wrong-sign helicity-2 kinetic mode.

---

# 2. Starting point: the 2024 Janus action

The 2024 EPJ C paper writes the two-layer action:

\[
\begin{aligned}
A={}&
\int_{\mathscr E}
\left(
\frac{1}{2\chi}R
+
S
+
\mathcal S
\right)
\sqrt{|g|}\,d^4x
\\[3pt]
&+
\int_{\mathscr E}
\left(
\frac{\kappa}{2\bar\chi}\bar R
+
\bar S
+
\bar{\mathcal S}
\right)
\sqrt{|\bar g|}\,d^4x.
\end{aligned}
\tag{2.1}
\]

The paper states that:

- \(S\) and \(\bar S\) generate the ordinary source tensors;
- \(\mathcal S\) and \(\bar{\mathcal S}\) generate interaction tensors;
- the sign choice required for the desired Newtonian interaction laws is:

\[
\kappa=-1.
\tag{2.2}
\]

The resulting field equations are written:

\[
G_{\mu\nu}(g)
=
\chi
\left[
T_{\mu\nu}
+
\sqrt{\frac{|\bar g|}{|g|}}
\mathcal T_{\mu\nu}
\right],
\tag{2.3}
\]

\[
\bar G_{\mu\nu}(\bar g)
=
\kappa\bar\chi
\left[
\bar T_{\mu\nu}
+
\sqrt{\frac{|g|}{|\bar g|}}
\bar{\mathcal T}_{\mu\nu}
\right].
\tag{2.4}
\]

The paper later says that the exact interaction tensor need not be supplied because its form would be imposed by the Bianchi identities. Iteration 1 showed that this is insufficient: a divergence constraint is not a unique constructor.

Iteration 2 now tests action-level completions.

---

# 3. The first action-level issue: missing cross-variations

Define the interaction part of the published two-layer action as:

\[
S_{\mathrm{int}}^{\mathrm{J}}
=
\int d^4x\,\sqrt{|g|}\,\mathcal S
+
\int d^4x\,\sqrt{|\bar g|}\,\bar{\mathcal S}.
\tag{3.1}
\]

If \(\mathcal S\) and \(\bar{\mathcal S}\) genuinely encode cross-sector interactions, one expects them to depend on fields from both layers:

\[
\mathcal S
=
\mathcal S[g,\bar g,\psi_+,\psi_-],
\qquad
\bar{\mathcal S}
=
\bar{\mathcal S}[g,\bar g,\psi_+,\psi_-].
\tag{3.2}
\]

The complete variation with respect to \(g^{\mu\nu}\) is then:

\[
\frac{\delta S_{\mathrm{int}}^{\mathrm{J}}}{\delta g^{\mu\nu}}
=
\frac{\delta(\sqrt{|g|}\mathcal S)}{\delta g^{\mu\nu}}
+
\frac{\delta(\sqrt{|\bar g|}\bar{\mathcal S})}{\delta g^{\mu\nu}}.
\tag{3.3}
\]

Likewise:

\[
\frac{\delta S_{\mathrm{int}}^{\mathrm{J}}}{\delta \bar g^{\mu\nu}}
=
\frac{\delta(\sqrt{|g|}\mathcal S)}{\delta \bar g^{\mu\nu}}
+
\frac{\delta(\sqrt{|\bar g|}\bar{\mathcal S})}{\delta \bar g^{\mu\nu}}.
\tag{3.4}
\]

The variation displayed in the 2024 paper retains only:

\[
\frac{\delta(\sqrt{|g|}\mathcal S)}{\delta g^{\mu\nu}}
\tag{3.5}
\]

in the \(g\)-equation, and only:

\[
\frac{\delta(\sqrt{|\bar g|}\bar{\mathcal S})}{\delta \bar g^{\mu\nu}}
\tag{3.6}
\]

in the \(\bar g\)-equation.

This creates a strict fork.

## Case A: the cross-variations are nonzero

If:

\[
\frac{\delta(\sqrt{|\bar g|}\bar{\mathcal S})}{\delta g^{\mu\nu}}
\neq 0,
\qquad
\frac{\delta(\sqrt{|g|}\mathcal S)}{\delta \bar g^{\mu\nu}}
\neq 0,
\tag{3.7}
\]

they must appear in the field equations.

## Case B: the cross-variations vanish

If:

\[
\frac{\delta(\sqrt{|\bar g|}\bar{\mathcal S})}{\delta g^{\mu\nu}}
=
0,
\qquad
\frac{\delta(\sqrt{|g|}\mathcal S)}{\delta \bar g^{\mu\nu}}
=
0,
\tag{3.8}
\]

then the mechanism by which each interaction functional carries information about the opposite sector must be stated explicitly. It cannot be left implicit.

## Result 1

The published action is not closed until the complete dependency structure of \(\mathcal S\) and \(\bar{\mathcal S}\) is declared and every nonzero cross-variation is retained.

This is a closure gap. It is not yet a proof that no completion exists.

---

# 4. Integrability condition for any common interaction action

A more economical completion is to introduce one common interaction action:

\[
S_{\mathrm{int}}
=
S_{\mathrm{int}}
[g,\bar g,\psi_+,\psi_-].
\tag{4.1}
\]

Define its two metric variations:

\[
V^{(g)}_{\mu\nu}(x)
=
-\frac{2}{\sqrt{|g(x)|}}
\frac{\delta S_{\mathrm{int}}}
{\delta g^{\mu\nu}(x)},
\tag{4.2}
\]

\[
V^{(\bar g)}_{\rho\sigma}(y)
=
-\frac{2}{\sqrt{|\bar g(y)|}}
\frac{\delta S_{\mathrm{int}}}
{\delta \bar g^{\rho\sigma}(y)}.
\tag{4.3}
\]

Because mixed second functional derivatives commute for a sufficiently regular action:

\[
\frac{\delta^2 S_{\mathrm{int}}}
{\delta \bar g^{\rho\sigma}(y)\delta g^{\mu\nu}(x)}
=
\frac{\delta^2 S_{\mathrm{int}}}
{\delta g^{\mu\nu}(x)\delta \bar g^{\rho\sigma}(y)},
\tag{4.4}
\]

the two induced tensors cannot be chosen independently. They must satisfy:

\[
\boxed{
\frac{\delta}
{\delta \bar g^{\rho\sigma}(y)}
\left[
\sqrt{|g(x)|}
V^{(g)}_{\mu\nu}(x)
\right]
=
\frac{\delta}
{\delta g^{\mu\nu}(x)}
\left[
\sqrt{|\bar g(y)|}
V^{(\bar g)}_{\rho\sigma}(y)
\right]
}
\tag{4.5}
\]

up to the common sign convention used in definitions (4.2) and (4.3).

This is the functional analogue of equality of mixed partial derivatives.

## Result 2

Any proposed pair of Janus interaction tensors must pass a functional integrability test. Arbitrary tensors that separately satisfy divergence equations need not arise from any common action.

---

# 5. Noether identity for a common interaction action

Assume:

\[
S_{\mathrm{int}}
=
S_{\mathrm{int}}[g,\bar g,\psi_+,\psi_-]
\tag{5.1}
\]

is invariant under a **diagonal diffeomorphism**, meaning that the same vector field \(\xi^\mu\) acts on both metrics.

Under an infinitesimal coordinate transformation:

\[
\delta_\xi g^{\mu\nu}
=
-2\nabla^{(\mu}\xi^{\nu)},
\tag{5.2}
\]

\[
\delta_\xi \bar g^{\mu\nu}
=
-2\bar\nabla^{(\mu}\xi^{\nu)}.
\tag{5.3}
\]

Using (4.2) and (4.3), the metric contribution to the variation is:

\[
\begin{aligned}
\delta_\xi S_{\mathrm{int}}
={}&
-\frac12
\int d^4x\,
\sqrt{|g|}
V^{(g)}_{\mu\nu}
\delta_\xi g^{\mu\nu}
\\
&-
\frac12
\int d^4x\,
\sqrt{|\bar g|}
V^{(\bar g)}_{\mu\nu}
\delta_\xi \bar g^{\mu\nu}
+\text{matter terms}.
\end{aligned}
\tag{5.4}
\]

Substitute (5.2) and (5.3), use symmetry of the tensors, and integrate by parts:

\[
\begin{aligned}
\delta_\xi S_{\mathrm{int}}
={}&
-
\int d^4x\,
\xi^\nu
\left[
\sqrt{|g|}
\nabla^\mu V^{(g)}_{\mu\nu}
+
\sqrt{|\bar g|}
\bar\nabla^\mu V^{(\bar g)}_{\mu\nu}
\right]
\\
&+\text{matter Euler--Lagrange terms}.
\end{aligned}
\tag{5.5}
\]

On the matter equations of motion, invariance for arbitrary \(\xi^\nu\) implies:

\[
\boxed{
\sqrt{|g|}
\nabla^\mu V^{(g)}_{\mu\nu}
+
\sqrt{|\bar g|}
\bar\nabla^\mu V^{(\bar g)}_{\mu\nu}
=
0
}
\tag{5.6}
\]

## Result 3

The natural Noether identity is **linked and density weighted**. It does not generically imply that the two interaction divergences vanish independently.

---

# 6. No-go boundary: two interacting massless spin-2 fields

Suppose one tries to retain:

- two independent massless spin-2 fields;
- local interactions;
- a smooth perturbative deformation from the free theory;
- at most two derivatives;
- ordinary positive-energy kinetic terms.

Boulanger, Damour, Gualtieri and Henneaux proved that under those assumptions there is no consistent ghost-free coupling that mixes the different massless gravitons. The only allowed deformation is a sum of independent Einstein-Hilbert actions, possibly with cosmological constants.

Therefore a nontrivial local interaction between two dynamical metrics cannot simply preserve two fully independent massless graviton sectors.

A local completion must relax at least one assumption. Typical options are:

1. break the two diffeomorphism groups to a diagonal subgroup, producing one massless and one massive spin-2 mode;
2. introduce additional mediator fields;
3. use higher derivatives;
4. use nonlocality;
5. make one metric auxiliary or nondynamical;
6. accept an instability.

## Result 4

The natural local bimetric completion is not a theory of two interacting massless gravitons. It is a theory containing one massless and one massive spin-2 combination.

---

# 7. Candidate family 0: two uncoupled Einstein-Hilbert sectors

Consider:

\[
\begin{aligned}
S_0
={}&
\frac{M_g^2}{2}
\int d^4x\sqrt{|g|}R(g)
+
\frac{M_f^2}{2}
\int d^4x\sqrt{|f|}R(f)
\\
&+
S_+[g,\psi_+]
+
S_-[f,\psi_-].
\end{aligned}
\tag{7.1}
\]

This action is closed and covariant under:

\[
\mathrm{Diff}_g
\times
\mathrm{Diff}_f.
\tag{7.2}
\]

However, the two sectors do not exchange any force.

The field equations are:

\[
M_g^2G_{\mu\nu}(g)
=
T^{(+)}_{\mu\nu},
\tag{7.3}
\]

\[
M_f^2G_{\mu\nu}(f)
=
T^{(-)}_{\mu\nu}.
\tag{7.4}
\]

There are no cross-source terms.

## Verdict

| Test | Result |
|---|---|
| Closure | Pass |
| Covariance | Pass |
| Kinetic stability | Pass, with positive coefficients |
| Cross-sector repulsion | Fail |
| Janus completion | Fail |

---

# 8. Candidate family 1: generic local algebraic bimetric potential

A natural covariant interaction is:

\[
S_V
=
-\mu^4
\int d^4x\,
\sqrt{|g|}
\,
U(S),
\tag{8.1}
\]

where:

\[
S
=
\sqrt{g^{-1}f}.
\tag{8.2}
\]

The matrix \(S^\mu{}_\nu\) is defined by:

\[
S^\mu{}_\rho S^\rho{}_\nu
=
g^{\mu\rho}f_{\rho\nu}.
\tag{8.3}
\]

This construction is invariant under the diagonal diffeomorphism group because \(g^{-1}f\) is a mixed tensor at a common spacetime point.

The total action is:

\[
\begin{aligned}
S
={}&
\frac{M_g^2}{2}
\int d^4x\sqrt{|g|}R(g)
+
\frac{\sigma M_f^2}{2}
\int d^4x\sqrt{|f|}R(f)
\\
&-
\mu^4
\int d^4x\sqrt{|g|}U(S)
+
S_+[g,\psi_+]
+
S_-[f,\psi_-].
\end{aligned}
\tag{8.4}
\]

Here:

\[
\sigma
=
\pm1
\tag{8.5}
\]

tracks the relative sign of the two kinetic terms after an overall convention is fixed.

The interaction tensors are explicit:

\[
V^{(g)}_{\mu\nu}
=
-\frac{2}{\sqrt{|g|}}
\frac{\delta S_V}{\delta g^{\mu\nu}},
\tag{8.6}
\]

\[
V^{(f)}_{\mu\nu}
=
-\frac{2}{\sqrt{|f|}}
\frac{\delta S_V}{\delta f^{\mu\nu}}.
\tag{8.7}
\]

Thus this family solves the closure problem formally.

However, a generic potential \(U(S)\) propagates the nonlinear Boulware-Deser ghost.

## Verdict

| Test | Result |
|---|---|
| Closure | Pass |
| Covariance | Pass under diagonal diffeomorphisms |
| Generic Boulware-Deser stability | Fail |
| Janus completion | Not acceptable without further tuning |

---

# 9. Candidate family 2: Hassan-Rosen tuned bimetric potential

The known local algebraic potential that removes the generic Boulware-Deser mode is the Hassan-Rosen family:

\[
U_{\mathrm{HR}}(S)
=
\sum_{n=0}^{4}
\beta_n e_n(S),
\tag{9.1}
\]

where \(e_n(S)\) are the elementary symmetric polynomials of the eigenvalues of \(S\).

In four dimensions:

\[
e_0(S)=1,
\tag{9.2}
\]

\[
e_1(S)=[S],
\tag{9.3}
\]

\[
e_2(S)
=
\frac12
\left(
[S]^2-[S^2]
\right),
\tag{9.4}
\]

\[
e_3(S)
=
\frac16
\left(
[S]^3
-
3[S][S^2]
+
2[S^3]
\right),
\tag{9.5}
\]

\[
e_4(S)
=
\det S.
\tag{9.6}
\]

Define:

\[
Y_{(0)}(S)=I,
\tag{9.7}
\]

\[
Y_{(1)}(S)=S-[S]I,
\tag{9.8}
\]

\[
Y_{(2)}(S)
=
S^2
-
[S]S
+
\frac12
\left(
[S]^2-[S^2]
\right)I,
\tag{9.9}
\]

\[
\begin{aligned}
Y_{(3)}(S)
={}&
S^3
-
[S]S^2
+
\frac12
\left(
[S]^2-[S^2]
\right)S
\\
&-
\frac16
\left(
[S]^3
-
3[S][S^2]
+
2[S^3]
\right)I.
\end{aligned}
\tag{9.10}
\]

Up to the normalization and sign convention chosen for the total action, the interaction tensors take the explicit form:

\[
V^{(g)}_{\mu\nu}
\propto
\sum_{n=0}^{3}
(-1)^n
\beta_n
g_{\mu\lambda}
Y_{(n)}{}^\lambda{}_\nu(S),
\tag{9.11}
\]

\[
V^{(f)}_{\mu\nu}
\propto
\sum_{n=0}^{3}
(-1)^n
\beta_{4-n}
f_{\mu\lambda}
Y_{(n)}{}^\lambda{}_\nu(S^{-1}).
\tag{9.12}
\]

The tensors are no longer placeholders. They are determined by the metrics and the parameters \(\beta_n\).

Hassan and Rosen showed that the specially tuned potential retains the Hamiltonian constraint and associated secondary constraint required to eliminate the generic Boulware-Deser mode. The spectrum contains:

- one massless spin-2 field;
- one massive spin-2 field.

## Result 5

The Hassan-Rosen potential is a concrete mathematical answer to the Iteration 1 closure problem.

It is a benchmark completion, not automatically a Janus completion.

---

# 10. Why the positive-kinetic Hassan-Rosen branch does not automatically reproduce Janus

Take:

\[
\sigma=+1.
\tag{10.1}
\]

Linearise around a common proportional background and use canonically normalized perturbations:

\[
u_{\mu\nu},
\qquad
v_{\mu\nu}.
\tag{10.2}
\]

A schematic quadratic action has the structure:

\[
\begin{aligned}
S^{(2)}
={}&
\frac12
u\mathcal Eu
+
\frac12
v\mathcal Ev
\\
&-
\frac{m_{\mathrm{FP}}^2}{8}
\left[
\left(
\frac{u_{\mu\nu}}{M_g}
-
\frac{v_{\mu\nu}}{M_f}
\right)^2
-
\left(
\frac{u}{M_g}
-
\frac{v}{M_f}
\right)^2
\right]
\\
&+
\frac12
\left(
\frac{u_{\mu\nu}}{M_g}
T_+^{\mu\nu}
+
\frac{v_{\mu\nu}}{M_f}
T_-^{\mu\nu}
\right).
\end{aligned}
\tag{10.3}
\]

Here \(\mathcal E\) is the linearized Einstein kinetic operator.

Define:

\[
M
=
\sqrt{M_g^2+M_f^2},
\tag{10.4}
\]

\[
H_{\mu\nu}
=
\frac{
M_g u_{\mu\nu}
+
M_f v_{\mu\nu}
}{M},
\tag{10.5}
\]

\[
M_{\mu\nu}^{\mathrm{spin2}}
=
\frac{
M_f u_{\mu\nu}
-
M_g v_{\mu\nu}
}{M}.
\tag{10.6}
\]

These definitions are orthogonal. Their inverse is:

\[
u_{\mu\nu}
=
\frac{
M_g H_{\mu\nu}
+
M_f M_{\mu\nu}^{\mathrm{spin2}}
}{M},
\tag{10.7}
\]

\[
v_{\mu\nu}
=
\frac{
M_f H_{\mu\nu}
-
M_g M_{\mu\nu}^{\mathrm{spin2}}
}{M}.
\tag{10.8}
\]

The source term becomes:

\[
\boxed{
\mathcal L_{\mathrm{src}}
=
\frac{1}{2M}
H_{\mu\nu}
\left(
T_+^{\mu\nu}
+
T_-^{\mu\nu}
\right)
+
\frac{1}{2M}
M_{\mu\nu}^{\mathrm{spin2}}
\left(
\frac{M_f}{M_g}T_+^{\mu\nu}
-
\frac{M_g}{M_f}T_-^{\mu\nu}
\right)
}
\tag{10.9}
\]

This formula reveals the sign structure:

- the **massless mode** couples with the same sign to both sectors;
- the **massive mode** couples with opposite signs.

Therefore the cross-sector exchange kernel is schematically:

\[
\boxed{
\mathcal A_{+-}
\propto
D_0\mathcal P_0
-
D_m\mathcal P_m
}
\tag{10.10}
\]

where:

- \(D_0\) is a massless propagator;
- \(D_m\) is a massive Yukawa propagator;
- \(\mathcal P_0\) and \(\mathcal P_m\) are the appropriate spin projectors.

At large distance:

\[
D_m(r)
\sim
\frac{e^{-m_{\mathrm{FP}}r}}{r}
\longrightarrow
0,
\tag{10.11}
\]

while:

\[
D_0(r)
\sim
\frac{1}{r}.
\tag{10.12}
\]

Thus the long-range cross interaction retains the massless contribution.

The massive mode can partly cancel or locally reverse the sign, depending on:

- the graviton mass;
- the background;
- the source type;
- the spin projectors;
- nonlinear screening.

But the interaction is not automatically a universal, scale-independent Janus repulsion.

## Result 6

The positive-kinetic Hassan-Rosen theory closes the interaction tensors and controls the generic Boulware-Deser mode, but its weak-field cross interaction is a scale-dependent superposition of massless and massive exchange. It is not a drop-in derivation of the Janus force law.

---

# 11. Candidate family 3: the relative negative kinetic-sign branch

The Janus 2024 action uses:

\[
\kappa=-1.
\tag{11.1}
\]

The physical relative kinetic sign is determined after fixing an overall convention. Define:

\[
\sigma
=
\operatorname{sgn}
\left[
\frac{\kappa/\bar\chi}{1/\chi}
\right]
=
\operatorname{sgn}
\left(
\frac{\kappa\chi}{\bar\chi}
\right).
\tag{11.2}
\]

If \(\chi\) and \(\bar\chi\) have the same physical sign and \(\kappa=-1\), then:

\[
\sigma=-1.
\tag{11.3}
\]

The kinetic part of a local two-metric completion is then:

\[
S_{\mathrm{kin}}
=
\frac{M_g^2}{2}
\int d^4x\sqrt{|g|}R(g)
-
\frac{M_f^2}{2}
\int d^4x\sqrt{|f|}R(f).
\tag{11.4}
\]

Linearise around a common smooth background:

\[
g_{\mu\nu}
=
\gamma_{\mu\nu}
+
h_{\mu\nu},
\tag{11.5}
\]

\[
f_{\mu\nu}
=
\gamma_{\mu\nu}
+
\ell_{\mu\nu}.
\tag{11.6}
\]

Restrict to physical transverse-traceless helicity-2 components. Up to a conventional positive common factor:

\[
\mathcal L_{\mathrm{TT}}
=
\frac{M_g^2}{8}
\left[
(\dot h_{ij}^{\mathrm{TT}})^2
-
(\nabla h_{ij}^{\mathrm{TT}})^2
\right]
-
\frac{M_f^2}{8}
\left[
(\dot\ell_{ij}^{\mathrm{TT}})^2
-
(\nabla \ell_{ij}^{\mathrm{TT}})^2
\right]
-
V_{\mathrm{TT}}.
\tag{11.7}
\]

The kinetic Hessian is:

\[
K
=
\begin{pmatrix}
M_g^2 & 0\\
0 & -M_f^2
\end{pmatrix}.
\tag{11.8}
\]

It has one positive and one negative eigenvalue.

Let:

\[
\begin{pmatrix}
h\\
\ell
\end{pmatrix}
=
R
\begin{pmatrix}
q_1\\
q_2
\end{pmatrix}
\tag{11.9}
\]

be any invertible real linear redefinition. Then:

\[
K'
=
R^{\mathsf T}KR.
\tag{11.10}
\]

By Sylvester's law of inertia, \(K'\) has the same number of positive and negative eigenvalues as \(K\).

An algebraic interaction potential contains no time derivatives. It cannot change the signature of the highest-derivative kinetic matrix.

Therefore:

\[
\boxed{
\sigma=-1
\quad\Longrightarrow\quad
\text{at least one propagating helicity-2 combination has negative kinetic energy}
}
\tag{11.11}
\]

This is a wrong-sign spin-2 ghost.

It is independent of the Boulware-Deser issue.

## Escape conditions

The conclusion changes only if an additional mechanism is supplied, for example:

1. one metric is nondynamical;
2. a degeneracy or new gauge symmetry removes the entire negative-energy mode;
3. the action is not a standard local real two-derivative theory;
4. the sign normalization differs because \(\chi\) and \(\bar\chi\) themselves have opposite physical signs.

The 2024 paper must fix its conventions unambiguously and perform the transverse-traceless quadratic expansion.

## Result 7

Under the standard same-sign normalization for the two Einstein constants, the Janus choice \(\kappa=-1\) produces a wrong-sign helicity-2 kinetic mode in any ordinary local two-dynamical-metric completion.

This is a conditional but strong obstruction.

---

# 12. The desired Newtonian force matrix does not require a ghost

The Janus Newtonian force pattern may be written:

\[
\nabla^2\Phi_+
=
4\pi G
\left(
\rho_+
-
\rho_-
\right),
\tag{12.1}
\]

\[
\nabla^2\Phi_-
=
4\pi G
\left(
-\rho_+
+
\rho_-
\right).
\tag{12.2}
\]

With vanishing boundary values at infinity:

\[
\Phi_-=-\Phi_+.
\tag{12.3}
\]

Write:

\[
\begin{pmatrix}
\nabla^2\Phi_+\\
\nabla^2\Phi_-
\end{pmatrix}
=
4\pi G
\underbrace{
\begin{pmatrix}
1 & -1\\
-1 & 1
\end{pmatrix}
}_{Q}
\begin{pmatrix}
\rho_+\\
\rho_-
\end{pmatrix}.
\tag{12.4}
\]

The matrix is:

\[
Q
=
\begin{pmatrix}
1\\
-1
\end{pmatrix}
\begin{pmatrix}
1 & -1
\end{pmatrix}.
\tag{12.5}
\]

Its eigenvalues are:

\[
0,
\qquad
2.
\tag{12.6}
\]

Thus:

\[
Q
\]

is positive semidefinite and rank one.

This is exactly the response matrix of one stable mediator coupled to opposite charges:

\[
q_+=+1,
\qquad
q_-=-1.
\tag{12.7}
\]

A simple Newtonian action is:

\[
S_\Phi
=
\int dt\,d^3x
\left[
-\frac{1}{8\pi G}
(\nabla\Phi)^2
-
\Phi
(\rho_+-\rho_-)
\right].
\tag{12.8}
\]

Variation gives:

\[
\nabla^2\Phi
=
4\pi G
(\rho_+-\rho_-).
\tag{12.9}
\]

Assign:

\[
\Phi_+=\Phi,
\qquad
\Phi_-=-\Phi.
\tag{12.10}
\]

Then:

- two positive-sector bodies attract;
- two negative-sector bodies attract;
- opposite-sector bodies repel.

## Result 8

The desired Newtonian sign pattern is not intrinsically ghostly. It can arise from a stable mediator with opposite sector charges.

The unresolved issue is the relativistic embedding.

---

# 13. Candidate family 4: an explicit mediator-field extension

A covariant scalar-mediator template is:

\[
\begin{aligned}
S_\varphi
={}&
-\frac12
\int d^4x
\sqrt{|q|}
\left(
q^{\mu\nu}
\partial_\mu\varphi
\partial_\nu\varphi
+
m_\varphi^2\varphi^2
\right)
\\
&-
\int d^4x
\sqrt{|q|}
\,
\varphi
\left(
J_+
-
J_-
\right).
\end{aligned}
\tag{13.1}
\]

Here:

- \(q_{\mu\nu}\) is a declared mediator metric;
- \(J_+\) and \(J_-\) are scalar source densities associated with the two sectors;
- the kinetic term has the ordinary sign.

In the static weak-field limit:

\[
\left(
\nabla^2
-
m_\varphi^2
\right)
\varphi
=
-\left(
J_+
-
J_-
\right).
\tag{13.2}
\]

For point sources with scalar charges:

\[
q_i
=
s_i g_\varphi m_i,
\qquad
s_i\in\{+1,-1\},
\tag{13.3}
\]

the exchange potential is:

\[
V_{ij}(r)
=
-
\frac{
q_iq_j
}{
4\pi r
}
e^{-m_\varphi r}.
\tag{13.4}
\]

Therefore:

\[
s_is_j=+1
\quad\Longrightarrow\quad
V_{ij}<0,
\tag{13.5}
\]

which is attractive, while:

\[
s_is_j=-1
\quad\Longrightarrow\quad
V_{ij}>0,
\tag{13.6}
\]

which is repulsive.

This gives the Janus sign pattern without a negative kinetic term.

However, it opens new questions:

1. Which metric is \(q_{\mu\nu}\)?
2. Is \(q=g\), \(q=f\), a composite metric, or a third metric?
3. Does the mediator violate equivalence-principle tests?
4. Is it genuinely gravitational or an additional fifth force?
5. How does it affect cosmology and lensing?
6. Can it be embedded consistently in the topology of the two folds?

## Verdict

| Test | Result |
|---|---|
| Newtonian sign pattern | Pass |
| Stable canonical kinetic term | Pass |
| Pure two-metric Janus interpretation | Fail without extension |
| Relativistic closure | Possible, but not yet specified |
| Research value | High |

---

# 14. Candidate family 5: matter coupled to both metrics

## 14.1 Direct double minimal coupling

A naive direct coupling is:

\[
S_m
=
\int d^4x\sqrt{|g|}
\mathcal L(g,\psi)
+
\int d^4x\sqrt{|f|}
\mathcal L(f,\psi).
\tag{14.1}
\]

The same matter species sees both metrics.

Primary-source analyses of massive and bimetric gravity show that this generally reintroduces a classical ghost and destabilizes the tuned interaction structure through quantum loops.

## Verdict

| Test | Result |
|---|---|
| Simple implementation | Pass |
| Generic ghost control | Fail |
| Suitable Janus completion | Fail |

---

## 14.2 Separate matter species, each minimally coupled to one metric

A safer assignment is:

\[
S_m
=
\int d^4x\sqrt{|g|}
\mathcal L_+(g,\psi_+)
+
\int d^4x\sqrt{|f|}
\mathcal L_-(f,\psi_-).
\tag{14.2}
\]

This is the standard matter assignment used in ghost-free bimetric benchmarks.

The cross interaction is then carried by the metric potential rather than by direct double coupling.

## Verdict

| Test | Result |
|---|---|
| Matter-sector separation | Pass |
| Compatibility with Hassan-Rosen benchmark | Pass |
| Automatic Janus repulsion | Fail |
| Research value | High as a benchmark |

---

## 14.3 Composite effective metric

A special effective metric has been studied:

\[
G_{\mu\nu}
=
a^2g_{\mu\nu}
+
2ab
g_{\mu\rho}
S^\rho{}_\nu
+
b^2f_{\mu\nu},
\tag{14.3}
\]

where:

\[
S=\sqrt{g^{-1}f}.
\tag{14.4}
\]

Equivalently:

\[
G
=
g(aI+bS)^2.
\tag{14.5}
\]

The literature is technically nuanced:

- one analysis proposed this coupling as an effective interaction protected in representative limits and below a cutoff;
- another nonlinear Hamiltonian analysis argued that the required constraint survives;
- later work showed that a fully ghost-free completion can be obtained by embedding an effective coupling into a higher-order trimetric construction.

The safe conclusion is not that the composite metric is a magic wand. The safe conclusion is:

> Its status depends on the exact formulation, variables, cutoff interpretation, and possible higher-order completion.

For Janus, invoking a composite metric would require a complete declaration of:

- which matter fields couple to it;
- whether it is fundamental or effective;
- the applicable energy range;
- whether a trimetric completion is intended;
- how the Janus Newtonian sign rule emerges.

## Verdict

| Test | Result |
|---|---|
| Covariant candidate | Pass |
| Universal all-scale ghost-free interpretation | Requires formulation-specific proof |
| Automatic Janus force law | Fail |
| Possible extension route | Yes |

---

# 15. Candidate family 6: nonlocal or fold-mapping interaction

A more radical completion may introduce a covariant nonlocal kernel:

\[
\begin{aligned}
S_{\mathrm{nonlocal}}
=
\int d^4x\,d^4y\,
&
\sqrt{|g(x)|}
\sqrt{|f(y)|}
\\
&\times
K(x,y)
\,
\mathcal O_+[g,\psi_+](x)
\,
\mathcal O_-[f,\psi_-](y).
\end{aligned}
\tag{15.1}
\]

This could be relevant if the two folds are related through an explicit geometric map rather than pointwise identification.

However, such a proposal must specify:

- the map between folds;
- the tensorial nature of \(K(x,y)\);
- the causal prescription;
- boundary conditions;
- whether the theory is local in any higher-dimensional parent space;
- the initial-value problem;
- stability.

## Verdict

| Test | Result |
|---|---|
| Possible in principle | Yes |
| Covered by standard local bimetric theory | No |
| Assessable without an explicit kernel | No |

---

# 16. Candidate family 7: constitutive interaction tensors without an action

One may directly prescribe:

\[
\mathcal T_{\mu\nu}
=
\mathcal F_{\mu\nu}
[T_-,g,f],
\tag{16.1}
\]

\[
\bar{\mathcal T}_{\mu\nu}
=
\bar{\mathcal F}_{\mu\nu}
[T_+,g,f].
\tag{16.2}
\]

This can be useful phenomenologically.

However, such tensors must satisfy:

1. the linked Noether identity;
2. the functional integrability condition;
3. the correct weak-field sign matrix;
4. causality;
5. an initial-value formulation;
6. stability.

A divergence equation alone supplies only one portion of this specification.

## Verdict

| Test | Result |
|---|---|
| Phenomenological usefulness | Possible |
| Action-level closure | Fail unless integrability is proved |
| Fundamental relativistic theory | Not yet |

---

# 17. Classification table

| Candidate family | Closes tensors? | Covariant? | Controls BD ghost? | Avoids wrong-sign kinetic ghost? | Produces Janus sign rule automatically? | Status |
|---|---:|---:|---:|---:|---:|---|
| Two uncoupled Einstein-Hilbert sectors | Yes | Yes | Yes | Yes | No | Rejected as Janus completion |
| Generic algebraic potential \(U(\sqrt{g^{-1}f})\) | Yes | Yes, diagonal Diff | No, generically | Depends on kinetic signs | No | Rejected unless tuned |
| Hassan-Rosen potential, positive kinetic signs | Yes | Yes, diagonal Diff | Yes, benchmark result | Yes | No | Best pure-bimetric benchmark |
| Hassan-Rosen-type potential, relative negative kinetic sign | Yes | Yes, diagonal Diff | May control BD ghost | No, TT ghost under standard assumptions | Not sufficient | Strongly obstructed |
| Same species minimally coupled to both metrics | Yes | Yes | No, generically | Not enough | Not reliably | Rejected |
| Separate species coupled separately to \(g\) and \(f\) | Yes | Yes | Compatible with benchmark | Yes with positive kinetic signs | No | Useful benchmark |
| Composite effective metric matter coupling | Yes | Yes | Formulation dependent | Potentially | No | Possible extension, needs explicit proof |
| Canonical scalar mediator with opposite sector charges | Yes if fully specified | Yes if mediator metric declared | Separate question | Yes | Yes in Newtonian limit | High-value extension candidate |
| Nonlocal fold-mapping kernel | Yes if explicit | Potentially | Unknown | Unknown | Potentially | Unassessable until specified |
| Constitutive tensor ansatz only | No | Possibly | Unknown | Unknown | Can be imposed | Phenomenological only |

---

# 18. Principal conclusions

## Conclusion 1 — Iteration 1 is confirmed

The Bianchi identities do not close the 2024 Janus model. An explicit interaction action or an explicit constitutive theory is required.

## Conclusion 2 — The action variation requires an audit before any strong-field claim

If the published interaction functionals depend on both metrics, omitted cross-variations must be restored. If they do not depend on both metrics, the cross-sector mechanism must be stated.

## Conclusion 3 — Interaction tensors derived from one action obey an integrability condition

The two interaction tensors cannot be invented independently. They must be compatible as first variations of one common functional.

## Conclusion 4 — A local pure-bimetric theory naturally contains one massive spin-2 mode

The no-go theorem for interacting massless gravitons blocks the naive picture of two interacting independent massless gravities under standard locality and derivative assumptions.

## Conclusion 5 — Hassan-Rosen bimetric gravity supplies a closure benchmark

The Hassan-Rosen potential gives explicit tensors and a known nonlinear mechanism for eliminating the generic Boulware-Deser mode.

It does not automatically give the Janus Newtonian rule.

## Conclusion 6 — The Janus relative sign requires immediate scrutiny

If the Janus coefficients imply opposite Einstein-Hilbert kinetic signs after normalization, a transverse-traceless helicity-2 ghost follows by Sylvester's law of inertia.

An algebraic potential cannot repair the sign of the highest-derivative kinetic matrix.

## Conclusion 7 — The desired Newtonian law is not itself pathological

The Janus force matrix is rank one and positive semidefinite. A stable canonical mediator carrying opposite sector charges reproduces it.

Thus the problem is not the Newtonian sign pattern. The problem is its present relativistic implementation.

---

# 19. Iteration 3 work package

Iteration 3 should perform a full quadratic perturbation audit.

## Branch A — Literal Janus sign conventions

Starting from the exact 2024 coefficients:

\[
\frac{1}{2\chi},
\qquad
\frac{\kappa}{2\bar\chi},
\qquad
\kappa=-1,
\tag{19.1}
\]

the next report must:

1. fix metric signature and Einstein-constant conventions;
2. expand both Einstein-Hilbert terms to quadratic order;
3. isolate transverse-traceless modes;
4. compute the kinetic Hessian;
5. state whether the relative ghost is present unambiguously.

## Branch B — Positive-kinetic Hassan-Rosen benchmark

The next report should derive:

1. the linearized mass eigenstates;
2. the exact source-coupling matrix;
3. the static Green functions;
4. the cross-sector potential;
5. the distance ranges over which the cross force is attractive, suppressed, or repulsive;
6. the role of the massless spin-2 mode;
7. the limits of the linear approximation.

## Branch C — Opposite-charge scalar mediator

The next report should test whether a scalar mediator can be added without contradicting:

1. local-gravity constraints;
2. equivalence-principle requirements;
3. cosmological-background evolution;
4. lensing predictions;
5. the Janus claim that the interaction is purely gravitational.

---

# 20. Source notes

The following primary sources were used as the research spine for this iteration.

## [1] 2024 Janus EPJ C paper

Jean-Pierre Petit, Gilles Margnat, and Hatim Zejli,  
*A bimetric cosmological model based on Andreï Sakharov's twin universe approach*,  
*The European Physical Journal C* 84 (2024).  

<https://link.springer.com/article/10.1140/epjc/s10052-024-13569-w>

Relevant points:

- action and interaction functionals: equations (80)–(89);
- coupled field equations: equations (90)–(91);
- choice \(\kappa=-1\);
- claim that the interaction tensor can be imposed by Bianchi identities.

## [2] Hassan-Rosen bimetric benchmark

S. F. Hassan and Rachel A. Rosen,  
*Bimetric Gravity from Ghost-free Massive Gravity*,  
JHEP 02 (2012) 126.  

<https://arxiv.org/abs/1109.3515>

Relevant points:

- special bimetric interaction potential;
- one massless and one massive spin-2 mode;
- Hamiltonian and secondary constraints removing the generic Boulware-Deser mode;
- restricted matter couplings.

## [3] No-go theorem for interacting massless gravitons

Nicolas Boulanger, Thibault Damour, Leonardo Gualtieri, and Marc Henneaux,  
*Inconsistency of interacting, multi-graviton theories*,  
Nucl. Phys. B597 (2001) 127–171.  

<https://arxiv.org/abs/hep-th/0007220>

Relevant point:

- under locality, smooth deformation, and at-most-two-derivative assumptions, independent massless spin-2 fields cannot acquire nontrivial ghost-free cross-couplings.

## [4] Matter-coupling analysis

Claudia de Rham, Lavinia Heisenberg, and Raquel H. Ribeiro,  
*On couplings to matter in massive (bi-)gravity*,  
Class. Quantum Grav. 32 (2015) 035022.  

<https://arxiv.org/abs/1408.1678>

Relevant points:

- same species directly coupled to both metrics generates a classical ghost;
- loops detune the special interaction structure;
- composite effective metric proposed as a protected effective coupling in representative limits.

## [5] Composite-metric Hamiltonian analysis

S. F. Hassan, Mikica Kocic, and Angnis Schmidt-May,  
*Absence of ghost in a new bimetric-matter coupling*,  
arXiv:1409.1909.  

<https://arxiv.org/abs/1409.1909>

Relevant point:

- nonlinear Hamiltonian analysis arguing that a composite-metric matter coupling preserves the required constraints.

## [6] Ghosts and cutoff nuance

Claudia de Rham, Lavinia Heisenberg, and Raquel H. Ribeiro,  
*Ghosts & Matter Couplings in Massive (bi-&multi-)Gravity*,  
Phys. Rev. D 90, 124042 (2014).  

<https://arxiv.org/abs/1409.3834>

Relevant point:

- composite couplings can have a useful effective regime below a cutoff even when a ghost reappears on generic backgrounds above the protected scale.

## [7] Trimetric completion

Marvin Lüben and Angnis Schmidt-May,  
*Ghost-free completion of an effective matter coupling in bimetric theory*,  
JHEP 11 (2018) 100.  

<https://arxiv.org/abs/1804.04671>

Relevant point:

- an effective bimetric matter coupling can be embedded in a higher-order ghost-free trimetric construction with corrections.

---

# 21. Final assessment of Iteration 2

Iteration 2 does not prove that every possible Janus-inspired theory is impossible.

It proves something more precise:

> The closest ordinary local two-dynamical-metric completion of the 2024 Janus action faces a kinetic-sign obstruction if the published \(\kappa=-1\) choice produces opposite Einstein-Hilbert signs after normalization.

At the same time:

> The desired Newtonian attraction-repulsion matrix is not intrinsically inconsistent. It can be generated by a stable opposite-charge mediator.

The project should now split the problem cleanly:

1. audit the literal Janus kinetic signs;
2. calculate the positive-kinetic Hassan-Rosen weak-field force matrix;
3. evaluate mediator-based extensions as a separate class rather than hiding them inside unspecified interaction tensors.

# JANUS Project — Iteration 9

## Reciprocal screening beyond the standard chameleon

**Project:** JANUS  
**Iteration:** 9  
**Status:** Completed research checkpoint with one explicitly open calculation  
**Date:** 2026-05-30  

**Purpose**

Iteration 8 showed that the standard one-field inverse-power chameleon can screen visible positive-density environments, but it does not provide a reciprocal environmental minimum in a purely negative-sector environment.

Iteration 9 audits four broader nonlinear screening architectures:

1. a one-field **two-sided convex scalar potential**;
2. **k-mouflage** kinetic screening;
3. a **symmetron-like** branch;
4. a **paired two-scalar reciprocal model**.

The iteration also advances:

- scalar perturbations and Vainshtein screening in proportional path trigravity;
- a nonlinear screened fold-odd parent mediator with a causal retarded response.

---

# 1. Executive conclusions

## 1.1. One-field inverse-power chameleon remains demoted to a visible-sector module

The Iteration 8 defect remains decisive:

\[
V_{{\rm eff},\phi}
=
-\frac{n\Lambda^{4+n}}{\phi^{n+1}}
-
\frac{\beta\rho_-}{M_{\rm P}}e^{-\beta\phi/M_{\rm P}}
<0
\]

in a purely negative-sector environment for \(\phi>0\).

The standard one-sided inverse-power model therefore does not screen both folds reciprocally.

## 1.2. A one-field two-sided convex potential repairs the missing environmental minimum

Choose

\[
\boxed{
V_{\rm 2s}(\phi)
=
\Lambda^4
+
\frac{m_0^2}{2}\phi^2
+
\frac{\lambda}{4}\phi^4,
\qquad
m_0^2>0,
\quad
\lambda>0.
}
\tag{1.1}
\]

With opposite conformal sector charges, the effective potential is strictly convex for all nonnegative sector densities.

It therefore has one and only one stable environmental minimum.

This branch repairs the reciprocal-minimum defect, although it still requires a full local and cosmological fit.

## 1.3. K-mouflage is naturally reciprocal

For a kinetic function

\[
\boxed{
K(X)
=
-1+X+X^3,
}
\tag{1.2}
\]

one has

\[
K_X=1+3X^2>0,
\tag{1.3}
\]

\[
K_X+2XK_{XX}
=
1+15X^2>0.
\tag{1.4}
\]

The screening factor depends on the magnitude of the scalar gradient, not its sign.

Reversing the fold charge reverses \(\phi'\) but leaves \(X\), \(K_X\), and the suppression factor unchanged.

Thus k-mouflage provides reciprocal local screening without requiring two separate scalar potentials.

Its main liability is different: the cosmological background is not screened in the same way, so time drift and large-scale evolution remain tightly constrained.

## 1.4. A one-field opposite-charge symmetron is not reciprocal

A standard symmetron screens because high density restores a \(Z_2\) symmetry and drives \(\phi\to0\), where the matter coupling vanishes.

But with opposite fold charges, the density correction to the scalar mass has opposite signs in the two folds.

A positive-density visible environment restores symmetry and screens.

A purely negative-sector environment pushes the scalar further into the broken phase.

Therefore a one-field sign-opposite symmetron screens one fold and anti-screens the other.

## 1.5. Paired two-scalar model: strongest reciprocal potential prototype

Introduce two canonical fields

\[
\phi_+,
\qquad
\phi_-,
\]

with stable convex self-potentials and a positive even-mode mixing term

\[
\frac{\mu^2}{2}
(\phi_++\phi_-)^2.
\]

Each matter sector couples conventionally to its own scalar.

The odd mode

\[
\chi
=
\frac{\phi_+-\phi_-}{\sqrt2}
\]

couples to

\[
\rho_+-\rho_-.
\]

The even mode

\[
\sigma
=
\frac{\phi_++\phi_-}{\sqrt2}
\]

couples to

\[
\rho_++\rho_-.
\]

The even mode is heavier:

\[
m_\sigma^2
=
m_\chi^2+2\mu^2.
\]

The scalar response matrix is

\[
\boxed{
\boldsymbol{\mathcal G}_{2\phi}(r)
=
\frac{\beta^2}{2M_{\rm P}^2}
\left[
G_\sigma(r)
\begin{pmatrix}
1&1\\
1&1
\end{pmatrix}
+
G_\chi(r)
\begin{pmatrix}
1&-1\\
-1&1
\end{pmatrix}
\right].
}
\tag{1.5}
\]

Since

\[
G_\chi(r)>G_\sigma(r)
\quad
\text{when}
\quad
m_\chi<m_\sigma,
\]

the cross coefficient is negative:

\[
\boxed{
\mathcal G_{+-}(r)
=
\frac{\beta^2}{2M_{\rm P}^2}
\left[
G_\sigma(r)-G_\chi(r)
\right]
<0.
}
\tag{1.6}
\]

This gives like-attraction and unlike-repulsion with healthy kinetic terms.

## 1.6. Trigravity scalar-sector progress is substantial but not complete

The scalar perturbation variables, constraint structure, reduced Schur-complement action, high-\(k\) stability workflow, pairwise generalized-Higuchi benchmark, and visible-sector Vainshtein scaling are now explicit.

The complete closed-form scalar kinetic Hessian for a general proportional path-trigravity background is **not** claimed as finished.

It remains an algebra-heavy symbolic calculation for Iteration 10.

## 1.7. Screened fold-odd parent: cleanest synthesis

Promote the fold-odd parent scalar to a k-mouflage field.

The local sign matrix remains exactly

\[
\begin{pmatrix}
1&-1\\
-1&1
\end{pmatrix},
\]

while nonlinear gradient screening suppresses the visible local fifth force.

Around a nonlinear background, the causal response is governed by a background-dependent retarded Green function.

This is currently the cleanest faithful or near-faithful synthesis of:

- reciprocal sign law;
- stable local screening;
- causal propagation.

---

# Part I — Reciprocal screening comparison

# 2. Common dual-sector setup

Let the mediator metric be

\[
q_{\mu\nu}.
\tag{2.1}
\]

The two matter sectors see conformally related metrics

\[
\boxed{
\tilde q_{\mu\nu}^{(+)}
=
e^{+2\beta\phi/M_{\rm P}}
q_{\mu\nu},
}
\tag{2.2}
\]

\[
\boxed{
\tilde q_{\mu\nu}^{(-)}
=
e^{-2\beta\phi/M_{\rm P}}
q_{\mu\nu}.
}
\tag{2.3}
\]

For nonrelativistic Einstein-frame densities \(\rho_+,\rho_-\), the scalar source is approximately

\[
\frac{\beta}{M_{\rm P}}
(\rho_+-\rho_-).
\tag{2.4}
\]

The desired weak-field matrix is

\[
Q_{\rm J}
=
\begin{pmatrix}
1&-1\\
-1&1
\end{pmatrix}.
\tag{2.5}
\]

---

# 3. Branch A — One-field two-sided convex screening potential

## 3.1. Motivation

The standard inverse-power chameleon uses a runaway potential on the half-line \(\phi>0\).

That structure creates the reciprocal defect found in Iteration 8.

The simplest repair is to use a potential defined on the entire real line with a positive second derivative.

Choose

\[
\boxed{
V_{\rm 2s}(\phi)
=
\Lambda^4
+
\frac{m_0^2}{2}\phi^2
+
\frac{\lambda}{4}\phi^4,
}
\tag{3.1}
\]

where

\[
m_0^2>0,
\qquad
\lambda>0.
\tag{3.2}
\]

The effective potential is

\[
\boxed{
V_{\rm eff}(\phi)
=
V_{\rm 2s}(\phi)
+
\rho_+
e^{+\beta\phi/M_{\rm P}}
+
\rho_-
e^{-\beta\phi/M_{\rm P}}.
}
\tag{3.3}
\]

## 3.2. Environmental extremum

Differentiate:

\[
\boxed{
V_{{\rm eff},\phi}
=
m_0^2\phi
+
\lambda\phi^3
+
\frac{\beta}{M_{\rm P}}
\left[
\rho_+
e^{+\beta\phi/M_{\rm P}}
-
\rho_-
e^{-\beta\phi/M_{\rm P}}
\right].
}
\tag{3.4}
\]

The second derivative is

\[
\boxed{
V_{{\rm eff},\phi\phi}
=
m_0^2
+
3\lambda\phi^2
+
\frac{\beta^2}{M_{\rm P}^2}
\left[
\rho_+
e^{+\beta\phi/M_{\rm P}}
+
\rho_-
e^{-\beta\phi/M_{\rm P}}
\right].
}
\tag{3.5}
\]

All terms are nonnegative and the first term is strictly positive.

Therefore

\[
\boxed{
V_{{\rm eff},\phi\phi}>0
\quad
\text{for all real}
\quad
\phi.
}
\tag{3.6}
\]

The effective potential is strictly convex.

Hence it has exactly one global minimum.

\[
\boxed{
\exists!\,
\phi_{\min}(\rho_+,\rho_-).
}
\tag{3.7}
\]

## 3.3. Fold symmetry

Under

\[
\rho_+
\leftrightarrow
\rho_-,
\tag{3.8}
\]

\[
\phi
\mapsto
-\phi,
\tag{3.9}
\]

the effective potential is invariant.

Therefore

\[
\boxed{
\phi_{\min}(\rho_-,\rho_+)
=
-\phi_{\min}(\rho_+,\rho_-).
}
\tag{3.10}
\]

This is reciprocal environmental stabilization.

## 3.4. High-density contrast limit

Assume

\[
\left|
\frac{\beta\phi}{M_{\rm P}}
\right|
\ll1
\tag{3.11}
\]

and quartic dominance.

Define

\[
\Delta\rho
=
\rho_+-\rho_-.
\tag{3.12}
\]

Then

\[
\lambda\phi_{\min}^3
+
\frac{\beta\Delta\rho}{M_{\rm P}}
\simeq0.
\tag{3.13}
\]

Hence

\[
\boxed{
\phi_{\min}
\simeq
-
\operatorname{sgn}(\Delta\rho)
\left(
\frac{
\beta|\Delta\rho|
}{
\lambda M_{\rm P}
}
\right)^{1/3}.
}
\tag{3.14}
\]

The effective environmental mass is

\[
m_{\rm eff}^2
=
V_{{\rm eff},\phi\phi}(\phi_{\min}).
\tag{3.15}
\]

In the quartic-dominant limit,

\[
\boxed{
m_{\rm eff}^2
\simeq
m_0^2
+
3\lambda^{1/3}
\left(
\frac{
\beta|\Delta\rho|
}{
M_{\rm P}
}
\right)^{2/3}.
}
\tag{3.16}
\]

Thus a large density contrast shortens the force range in either fold.

## 3.5. Linear response

Perturb around the environmental minimum:

\[
\phi
=
\phi_{\min}
+
\delta\phi.
\tag{3.17}
\]

Then

\[
\boxed{
\left(
\nabla^2-m_{\rm eff}^2
\right)
\delta\phi
\simeq
\frac{\beta}{M_{\rm P}}
\left(
\delta\rho_+
-
\delta\rho_-
\right).
}
\tag{3.18}
\]

The static response matrix is

\[
\boxed{
\boldsymbol{\mathcal G}_{\rm 2s}(r)
\propto
\frac{
e^{-m_{\rm eff}r}
}{
4\pi r
}
\begin{pmatrix}
1&-1\\
-1&1
\end{pmatrix}.
}
\tag{3.19}
\]

## 3.6. Strengths and weaknesses

### Strengths

- one scalar;
- healthy canonical kinetic term;
- exactly one stable minimum for all nonnegative densities;
- reciprocal fold symmetry;
- density-dependent range suppression.

### Weaknesses

- not a standard literature benchmark;
- field excursions may modify conformal factors significantly;
- a complete spherical-body solution and thin-shell analysis remain required;
- cosmological evolution may be tightly constrained;
- screening depends on density contrast rather than total density.

## Verdict

**Open proposed reciprocal prototype.**

---

# 4. Branch B — K-mouflage kinetic screening

## 4.1. Action

Choose a canonical Einstein-frame mediator metric \(q_{\mu\nu}\).

Define

\[
X
=
-\frac{
q^{\mu\nu}
\nabla_\mu\phi
\nabla_\nu\phi
}{
2\mathcal M^4
}.
\tag{4.1}
\]

Take

\[
\boxed{
S_{\rm K}
=
\int d^4x
\sqrt{-q}
\left[
\mathcal M^4K(X)
-
U(\phi)
\right]
+
S_+\!\left[
e^{+2\beta\phi/M_{\rm P}}q,
\psi_+
\right]
+
S_-\!\left[
e^{-2\beta\phi/M_{\rm P}}q,
\psi_-
\right].
}
\tag{4.2}
\]

For the simplest explicit healthy polynomial benchmark, choose

\[
\boxed{
K(X)
=
-1+X+X^3.
}
\tag{4.3}
\]

## 4.2. Field equation

Ignoring \(U_{,\phi}\) in a locally gradient-dominated region,

\[
\boxed{
\nabla_\mu
\left[
K_X
\nabla^\mu\phi
\right]
=
\frac{\beta}{M_{\rm P}}
\left(
T_+-T_-
\right).
}
\tag{4.4}
\]

For nonrelativistic matter,

\[
T_s\simeq-\rho_s.
\tag{4.5}
\]

The source is again proportional to the fold-odd density combination.

## 4.3. Static spherical equation

For a spherical source with effective fold charge

\[
Q_c
=
M_{c,+}-M_{c,-},
\tag{4.6}
\]

the exterior equation is

\[
\boxed{
K_X(X)
\phi'(r)
=
\frac{
\beta Q_c
}{
4\pi M_{\rm P}r^2
}.
}
\tag{4.7}
\]

For a static profile,

\[
X
=
-\frac{
\phi'^2
}{
2\mathcal M^4
}
<0.
\tag{4.8}
\]

## 4.4. Stability conditions

For the cubic benchmark,

\[
K_X
=
1+3X^2>0,
\tag{4.9}
\]

\[
K_{XX}
=
6X.
\tag{4.10}
\]

Hence

\[
\boxed{
K_X+2XK_{XX}
=
1+15X^2>0.
}
\tag{4.11}
\]

These conditions are the standard static hyperbolicity and stability conditions for this benchmark.

## 4.5. Screening factor

The unscreened exterior gradient is

\[
\phi'_{\rm lin}
=
\frac{
\beta Q_c
}{
4\pi M_{\rm P}r^2
}.
\tag{4.12}
\]

The scalar-force ratio is approximately

\[
\boxed{
\frac{
F_\phi
}{
F_N
}
\simeq
\frac{
2\beta^2
}{
K_X
}.
}
\tag{4.13}
\]

When

\[
|X|\gg1,
\tag{4.14}
\]

one has

\[
K_X\gg1.
\tag{4.15}
\]

The local fifth force is suppressed.

## 4.6. Screening radius

Define the kinetic screening radius by

\[
|\phi'_{\rm lin}(r_K)|
=
\sqrt2\,\mathcal M^2.
\tag{4.16}
\]

Then

\[
\boxed{
r_K
=
\left(
\frac{
\beta|Q_c|
}{
4\pi\sqrt2\,
M_{\rm P}\mathcal M^2
}
\right)^{1/2}.
}
\tag{4.17}
\]

Inside

\[
r\ll r_K,
\tag{4.18}
\]

the nonlinear kinetic term suppresses the force.

## 4.7. Reciprocal property

Under fold exchange,

\[
Q_c\mapsto -Q_c.
\tag{4.19}
\]

Equation (4.7) gives

\[
\phi'\mapsto-\phi'.
\tag{4.20}
\]

But

\[
X
=
-\frac{\phi'^2}{2\mathcal M^4}
\tag{4.21}
\]

is unchanged.

Therefore

\[
K_X
\tag{4.22}
\]

and the screening factor

\[
\frac{1}{K_X}
\tag{4.23}
\]

are unchanged.

\[
\boxed{
\text{k-mouflage screens both folds reciprocally.}
}
\tag{4.24}
\]

## 4.8. Cosmological qualification

K-mouflage does not screen the cosmological background in the same way that it suppresses local spatial gradients.

The scalar-field value and its time evolution remain tied to the cosmological background.

Therefore:

- time variation of effective couplings;
- background expansion;
- structure growth;
- early-universe evolution;

remain constrained.

## Verdict

**Open high-priority reciprocal screening route.**

---

# 5. Branch C — Symmetron-like screening

## 5.1. Standard symmetron

The standard symmetron uses

\[
\boxed{
V(\phi)
=
-\frac{\mu^2}{2}\phi^2
+
\frac{\lambda}{4}\phi^4,
}
\tag{5.1}
\]

and a universal matter coupling

\[
\boxed{
A(\phi)
=
1+
\frac{
\phi^2
}{
2M^2
}
+
\cdots.
}
\tag{5.2}
\]

For total density \(\rho\),

\[
\boxed{
V_{\rm eff}(\phi)
=
\frac12
\left(
\frac{\rho}{M^2}
-
\mu^2
\right)
\phi^2
+
\frac{\lambda}{4}\phi^4.
}
\tag{5.3}
\]

In high density,

\[
\frac{\rho}{M^2}>\mu^2,
\tag{5.4}
\]

the minimum is

\[
\phi_{\min}=0.
\tag{5.5}
\]

The matter coupling vanishes at the symmetric point.

This is screening by local symmetry restoration.

## 5.2. Opposite-charge JANUS deformation

To generate opposite fold charges using one symmetron field, try

\[
\boxed{
A_\pm(\phi)
=
\exp
\left(
\pm
\frac{
\phi^2
}{
2M^2
}
\right).
}
\tag{5.6}
\]

At leading order,

\[
A_\pm(\phi)
\simeq
1
\pm
\frac{
\phi^2
}{
2M^2
}.
\tag{5.7}
\]

The effective potential is

\[
\boxed{
V_{\rm eff}
\simeq
\frac12
\left[
-\mu^2
+
\frac{
\rho_+-\rho_-
}{
M^2
}
\right]
\phi^2
+
\frac{\lambda}{4}\phi^4.
}
\tag{5.8}
\]

The effective mass at the symmetric point is

\[
\boxed{
m_{\rm eff}^2(0)
=
-\mu^2
+
\frac{
\rho_+-\rho_-
}{
M^2
}.
}
\tag{5.9}
\]

## 5.3. Visible-sector screening

For

\[
\rho_+\gg\rho_-,
\tag{5.10}
\]

and sufficiently large \(\rho_+\),

\[
m_{\rm eff}^2(0)>0.
\tag{5.11}
\]

Then

\[
\phi_{\min}=0.
\tag{5.12}
\]

The visible sector is screened.

## 5.4. Negative-sector anti-screening

For a purely negative-sector environment,

\[
\rho_+\simeq0,
\qquad
\rho_->0,
\tag{5.13}
\]

one has

\[
m_{\rm eff}^2(0)
=
-\mu^2
-
\frac{\rho_-}{M^2}
<0.
\tag{5.14}
\]

The field is pushed deeper into the symmetry-broken phase.

The coupling does not vanish.

It grows.

\[
\boxed{
\text{The one-field opposite-charge symmetron anti-screens the negative fold.}
}
\tag{5.15}
\]

## 5.5. Alternative same-sign coupling

If both sectors use the same sign in \(A(\phi)\), high total density screens both folds.

But then the scalar charges have the same sign.

That does not generate the JANUS matrix.

## Verdict

**One-field symmetron: rejected as a reciprocal JANUS screening mechanism.**

**Multi-symmetron variants remain open.**

---

# 6. Branch D — Paired two-scalar reciprocal model

## 6.1. Motivation

A reciprocal theory should not force one field to treat positive and negative densities as the same environmental input with opposite stability effects.

Introduce one scalar for each fold and mix them through a healthy potential.

## 6.2. Action

Take two canonical fields:

\[
\phi_+,
\qquad
\phi_-.
\tag{6.1}
\]

Choose a convex self-potential

\[
\boxed{
V_0(\phi)
=
\Lambda^4
+
\frac{
m_0^2
}{
2
}
\phi^2
+
\frac{
\lambda
}{
4
}
\phi^4,
}
\tag{6.2}
\]

with

\[
m_0^2>0,
\qquad
\lambda>0.
\tag{6.3}
\]

Choose a positive even-mode mixing term

\[
\boxed{
V_{\rm mix}
=
\frac{
\mu^2
}{
2
}
(\phi_++\phi_-)^2,
\qquad
\mu^2>0.
}
\tag{6.4}
\]

Let each sector couple conventionally to its own field:

\[
\boxed{
S_+
=
S_+
\left[
e^{2\beta\phi_+/M_{\rm P}}q_{\mu\nu},
\psi_+
\right],
}
\tag{6.5}
\]

\[
\boxed{
S_-
=
S_-
\left[
e^{2\beta\phi_-/M_{\rm P}}q_{\mu\nu},
\psi_-
\right].
}
\tag{6.6}
\]

The scalar action is

\[
\boxed{
\begin{aligned}
S_{2\phi}
=
\int d^4x\sqrt{-q}
\Bigg[
&
-\frac12(\nabla\phi_+)^2
-\frac12(\nabla\phi_-)^2
\\
&
-
V_0(\phi_+)
-
V_0(\phi_-)
-
\frac{\mu^2}{2}
(\phi_++\phi_-)^2
\Bigg]
+
S_+
+
S_-.
\end{aligned}
}
\tag{6.7}
\]

## 6.3. Environmental effective potential

For nonrelativistic densities,

\[
\boxed{
\begin{aligned}
V_{\rm eff}
={}&
V_0(\phi_+)
+
V_0(\phi_-)
+
\frac{\mu^2}{2}
(\phi_++\phi_-)^2
\\
&+
\rho_+
e^{\beta\phi_+/M_{\rm P}}
+
\rho_-
e^{\beta\phi_-/M_{\rm P}}.
\end{aligned}
}
\tag{6.8}
\]

The extrema satisfy

\[
\boxed{
V_0'(\phi_+)
+
\mu^2(\phi_++\phi_-)
+
\frac{\beta\rho_+}{M_{\rm P}}
e^{\beta\phi_+/M_{\rm P}}
=
0,
}
\tag{6.9}
\]

\[
\boxed{
V_0'(\phi_-)
+
\mu^2(\phi_++\phi_-)
+
\frac{\beta\rho_-}{M_{\rm P}}
e^{\beta\phi_-/M_{\rm P}}
=
0.
}
\tag{6.10}
\]

## 6.4. Hessian and stability

The environmental Hessian is

\[
\boxed{
\mathsf H
=
\begin{pmatrix}
V_0''(\phi_+)
+
\mu^2
+
\frac{\beta^2\rho_+}{M_{\rm P}^2}
e^{\beta\phi_+/M_{\rm P}}
&
\mu^2
\\[6pt]
\mu^2
&
V_0''(\phi_-)
+
\mu^2
+
\frac{\beta^2\rho_-}{M_{\rm P}^2}
e^{\beta\phi_-/M_{\rm P}}
\end{pmatrix}.
}
\tag{6.11}
\]

Now

\[
V_0''(\phi)
=
m_0^2+3\lambda\phi^2>0.
\tag{6.12}
\]

Therefore each diagonal entry is larger than \(\mu^2\).

The determinant obeys

\[
\det\mathsf H
>
\mu^4-\mu^4
=
0.
\tag{6.13}
\]

Hence

\[
\boxed{
\mathsf H\succ0.
}
\tag{6.14}
\]

The environmental minimum is stable.

Because the full effective potential is strictly convex, the minimum is unique.

## 6.5. Even and odd modes

Around a symmetric background

\[
\bar\phi_+=\bar\phi_-=\bar\phi,
\qquad
\bar\rho_+=\bar\rho_-=\bar\rho,
\tag{6.15}
\]

define

\[
\boxed{
\sigma
=
\frac{
\delta\phi_+
+
\delta\phi_-
}{
\sqrt2
},
}
\tag{6.16}
\]

\[
\boxed{
\chi
=
\frac{
\delta\phi_+
-
\delta\phi_-
}{
\sqrt2
}.
}
\tag{6.17}
\]

Define

\[
m_{\rm env}^2
=
V_0''(\bar\phi)
+
\frac{
\beta^2\bar\rho
}{
M_{\rm P}^2
}
e^{\beta\bar\phi/M_{\rm P}}.
\tag{6.18}
\]

Then

\[
\boxed{
m_\chi^2
=
m_{\rm env}^2,
}
\tag{6.19}
\]

\[
\boxed{
m_\sigma^2
=
m_{\rm env}^2
+
2\mu^2.
}
\tag{6.20}
\]

The odd mode is lighter.

## 6.6. Source couplings

The linearized source interaction is

\[
\frac{\beta}{M_{\rm P}}
\left(
\delta\phi_+\delta\rho_+
+
\delta\phi_-\delta\rho_-
\right).
\tag{6.21}
\]

Therefore

\[
\boxed{
\mathcal L_{\rm src}^{(1)}
=
\frac{
\beta
}{
\sqrt2M_{\rm P}
}
\left[
\sigma
(\delta\rho_++\delta\rho_-)
+
\chi
(\delta\rho_+-\delta\rho_-)
\right].
}
\tag{6.22}
\]

The even mode carries same-sign charges.

The odd mode carries opposite charges.

## 6.7. Response matrix

Let

\[
G_m(r)
=
\frac{
e^{-mr}
}{
4\pi r
}.
\tag{6.23}
\]

Then

\[
\boxed{
\boldsymbol{\mathcal G}_{2\phi}(r)
=
\frac{
\beta^2
}{
2M_{\rm P}^2
}
\left[
G_{m_\sigma}(r)
\begin{pmatrix}
1&1\\
1&1
\end{pmatrix}
+
G_{m_\chi}(r)
\begin{pmatrix}
1&-1\\
-1&1
\end{pmatrix}
\right].
}
\tag{6.24}
\]

The same-sector coefficient is

\[
\boxed{
\mathcal G_{++}
=
\mathcal G_{--}
=
\frac{
\beta^2
}{
2M_{\rm P}^2
}
\left[
G_{m_\sigma}
+
G_{m_\chi}
\right]
>0.
}
\tag{6.25}
\]

The cross coefficient is

\[
\boxed{
\mathcal G_{+-}
=
\frac{
\beta^2
}{
2M_{\rm P}^2
}
\left[
G_{m_\sigma}
-
G_{m_\chi}
\right].
}
\tag{6.26}
\]

Since

\[
m_\sigma>m_\chi,
\tag{6.27}
\]

one has

\[
G_{m_\chi}(r)>G_{m_\sigma}(r)
\quad
\text{for}
\quad
r>0.
\tag{6.28}
\]

Therefore

\[
\boxed{
\mathcal G_{+-}(r)<0
\quad
\text{for}
\quad
r>0.
}
\tag{6.29}
\]

Like sectors attract.

Unlike sectors repel.

No negative kinetic term is required.

## 6.8. Long-range JANUS limit

If

\[
m_\chi\to0,
\tag{6.30}
\]

while

\[
m_\sigma>0,
\tag{6.31}
\]

then

\[
G_{m_\sigma}(r)\to0
\quad
\text{as}
\quad
r\to\infty,
\tag{6.32}
\]

while

\[
G_{m_\chi}(r)\to\frac{1}{4\pi r}.
\tag{6.33}
\]

Hence

\[
\boxed{
\boldsymbol{\mathcal G}_{2\phi}(r)
\longrightarrow
\frac{
\beta^2
}{
8\pi M_{\rm P}^2r
}
\begin{pmatrix}
1&-1\\
-1&1
\end{pmatrix}.
}
\tag{6.34}
\]

The asymptotic response is exactly JANUS-like.

## 6.9. Screening logic

At high environmental density, the diagonal Hessian terms grow.

The local masses increase.

The scalar ranges decrease.

Unlike the naive one-field inverse-power model, the environmental Hessian remains positive for either fold.

## 6.10. Remaining liabilities

This is an explicit proposed model, not a validated theory.

It still requires:

- spherical-body solutions;
- local fifth-force suppression;
- Cassini and WEP tests;
- cosmological background evolution;
- perturbation growth;
- lensing metric;
- radiative stability;
- naturalness of a light odd mode and heavier even mode.

## Verdict

**Open high-priority reciprocal two-scalar prototype.**

---

# 7. Comparative screening matrix

| Branch | Reciprocal extrema | Reciprocal local screening | Long-range JANUS channel possible | Main liability | Verdict |
|---|---:|---:|---:|---|---|
| Standard inverse-power chameleon | No | No | Not under broad chameleon limits | No negative-fold minimum | Visible-sector module only |
| Two-sided convex one-field potential | Yes | Potentially | Yes if light in low-density environments | New untested prototype | Open |
| K-mouflage | Not potential-based | Yes | Potentially | Cosmological background not screened | Open, high priority |
| One-field opposite-charge symmetron | No | No | Potentially in low density | Negative fold anti-screens | Rejected as reciprocal one-field route |
| Paired two-scalar model | Yes | Potentially | Yes through light odd mode | Parameter scan and local tests | Open, high priority |

---

# Part II — Path-trigravity scalar perturbations and Vainshtein scale

# 8. Honest status statement

The complete scalar perturbation Hessian for general proportional path trigravity is algebraically large.

This iteration does **not** claim to have reduced every coefficient to a compact closed-form expression.

It does complete four necessary pieces:

1. the scalar-variable count;
2. the constraint-elimination formula;
3. the high-\(k\) stability workflow and edgewise benchmark;
4. the visible-sector Vainshtein scaling.

A complete symbolic reduction for a selected parameter branch is queued for Iteration 10.

---

# 9. Scalar perturbation variables

For each metric \(g^{(i)}_{\mu\nu}\), write

\[
ds_i^2
=
-N_i^2
(1+2A_i)dt^2
+
2N_ia_i
\partial_jB_i
\,dt\,dx^j
+
a_i^2
\left[
(1+2\psi_i)\delta_{jk}
+
2\partial_j\partial_kE_i
\right]
dx^jdx^k.
\tag{9.1}
\]

For

\[
i\in\{+,0,-\},
\tag{9.2}
\]

there are initially twelve scalar metric perturbations:

\[
A_i,
\quad
B_i,
\quad
\psi_i,
\quad
E_i.
\tag{9.3}
\]

The diagonal diffeomorphism symmetry removes two scalar gauge functions.

The lapse perturbations

\[
A_i
\tag{9.4}
\]

and shifts

\[
B_i
\tag{9.5}
\]

are nondynamical constraints.

For a ghost-free path interaction, the gravitational scalar sector contains two physical helicity-0 modes, one for each massive spin-2 multiplet.

---

# 10. Quadratic action and Schur complement

After Fourier transform, divide the scalar variables into:

- dynamical variables \(q\);
- nondynamical constraints \(n\).

A convenient schematic choice is

\[
q
=
\begin{pmatrix}
\pi_L\\
\pi_R
\end{pmatrix},
\tag{10.1}
\]

where \(\pi_L,\pi_R\) are the two relative helicity-0 edge modes.

Let

\[
n
=
\begin{pmatrix}
A_+\\
A_0\\
A_-\\
B_+\\
B_0\\
B_-
\end{pmatrix}.
\tag{10.2}
\]

The quadratic action has the form

\[
\boxed{
\begin{aligned}
S_{\rm scal}^{(2)}
=
\frac12
\int dt\,d^3k\,a^3
\Big[
&
\dot q^{\mathsf T}
K_{qq}
\dot q
+
2\dot q^{\mathsf T}
K_{qn}
n
+
n^{\mathsf T}
K_{nn}
n
\\
&
-
\frac{k^2}{a^2}
q^{\mathsf T}
G_{qq}
q
-
q^{\mathsf T}
M_{qq}
q
+
\cdots
\Big].
\end{aligned}
}
\tag{10.3}
\]

The constraint equation is

\[
K_{nn}n
+
K_{nq}\dot q
+
\cdots
=
0.
\tag{10.4}
\]

When \(K_{nn}\) is invertible on the chosen branch,

\[
n
=
-
K_{nn}^{-1}
K_{nq}
\dot q
+
\cdots.
\tag{10.5}
\]

Substitution gives the reduced kinetic matrix

\[
\boxed{
K_{\rm red}
=
K_{qq}
-
K_{qn}
K_{nn}^{-1}
K_{nq}.
}
\tag{10.6}
\]

The reduced gradient matrix is obtained analogously.

The physical scalar sound speeds are the eigenvalues of

\[
\boxed{
K_{\rm red}^{-1}
G_{\rm red}.
}
\tag{10.7}
\]

The exact scalar stability audit requires

\[
\boxed{
K_{\rm red}\succ0,
}
\tag{10.8}
\]

and

\[
\boxed{
\operatorname{eig}
\left(
K_{\rm red}^{-1}
G_{\rm red}
\right)
>0.
}
\tag{10.9}
\]

---

# 11. Edgewise generalized-Higuchi benchmark

For one oriented bimetric edge \(s\leftrightarrow t\), the Fasiello-Tolley bigravity benchmark can be written schematically as

\[
\boxed{
\begin{aligned}
\mathcal H_{st}
\equiv
&
\frac12
\left[
\hat\beta_1
\frac{H_t^2}{m_e^2}
+
2\hat\beta_2
\frac{H_sH_t}{m_e^2}
+
\hat\beta_3
\frac{H_s^2}{m_e^2}
\right]
\\
&
\times
\left[
\frac{H_s^2}{m_e^2}
+
\frac{M_s^2}{M_t^2}
\frac{H_t^2}{m_e^2}
\right]
-
2
\frac{
H_t^3H_s^3
}{
m_e^6
}.
\end{aligned}
}
\tag{11.1}
\]

The pairwise benchmark condition is

\[
\boxed{
\mathcal H_{st}\ge0.
}
\tag{11.2}
\]

For path trigravity, apply this diagnostic edgewise:

\[
\boxed{
\mathcal H_{+0}\ge0,
\qquad
\mathcal H_{0-}\ge0.
}
\tag{11.3}
\]

## Qualification

Equation (11.3) is a necessary and useful pairwise screen.

It is **not** presented as a complete proof of the full trigravity scalar stability region.

The central metric couples the two edges.

The full result requires the \(2\times2\) reduced matrix (10.6).

---

# 12. Decoupling-limit interpretation

A healthy path graph has two broken relative diffeomorphisms.

Restore them with Stueckelberg maps:

\[
Y_L^\mu
=
x^\mu
+
\frac{
\partial^\mu\pi_L
}{
\Lambda_{3,L}^3
},
\tag{12.1}
\]

\[
Y_R^\mu
=
x^\mu
+
\frac{
\partial^\mu\pi_R
}{
\Lambda_{3,R}^3
}.
\tag{12.2}
\]

The helicity-0 interactions become a multi-Galileon system in the decoupling limit.

The absence of an interaction cycle is important: it avoids the extra cycle-induced pathologies found in generic cyclic multigravity graphs.

---

# 13. Visible-sector Vainshtein radius

For a visible point source of Schwarzschild radius

\[
r_S
=
2G_NM_c,
\tag{13.1}
\]

each massive spin-2 eigenmode \(a\) has:

- mass \(m_a\);
- visible-sector coupling \(c_{a+}\);
- nonlinear Galileon coefficient of order \(\mathcal C_a\).

The associated Vainshtein radius scales as

\[
\boxed{
r_{V,a}
\sim
\left(
\frac{
\mathcal C_a
|c_{a+}|
r_S
}{
m_a^2
}
\right)^{1/3}.
}
\tag{13.2}
\]

The visible-sector Vainshtein radius is

\[
\boxed{
r_V^{(+)}
\sim
\max_a r_{V,a}.
}
\tag{13.3}
\]

For the symmetric Iteration 6 tree:

\[
m_1=m,
\qquad
m_2=\sqrt3\,m,
\tag{13.4}
\]

\[
|c_{1+}|
\propto
\frac{1}{\sqrt2},
\qquad
|c_{2+}|
\propto
\frac{1}{\sqrt6}.
\tag{13.5}
\]

The lighter odd mode normally dominates:

\[
\boxed{
r_V^{(+)}
\sim
\left(
\frac{
r_S
}{
m^2
}
\right)^{1/3}
}
\tag{13.6}
\]

up to order-one coefficients.

---

# 14. Consequence for the linear repulsive window

Iteration 6 found the symmetric-tree linear cross-repulsion interval

\[
0<r<
\frac{
0.4094522809
}{
m
}.
\tag{14.1}
\]

But the linear solution is trustworthy only outside the relevant Vainshtein region:

\[
r\gtrsim r_V^{(+)}.
\tag{14.2}
\]

Therefore an astrophysical application requires an overlap:

\[
\boxed{
r_V^{(+)}
<
\frac{
0.4094522809
}{
m
}.
}
\tag{14.3}
\]

Using (13.6),

\[
\left(
\frac{
r_S
}{
m^2
}
\right)^{1/3}
<
\frac{
0.4094522809
}{
m
}.
\tag{14.4}
\]

Cubing gives

\[
\boxed{
r_Sm
<
0.4094522809^3
\simeq
0.06865.
}
\tag{14.5}
\]

This is easily satisfied for many weak sources when \(m\) is cosmologically small, but the Vainshtein radius may still be enormous in ordinary distance units.

The nonlinear branch must be solved before using the linear repulsive potential around galaxies, clusters, or compact sources.

---

# 15. Workstream B verdict

| Item | Status |
|---|---|
| Scalar variables | Declared |
| Constraint variables | Declared |
| Schur-complement reduction | Derived |
| Pairwise generalized-Higuchi screen | Declared |
| Full trigravity scalar Hessian | **Not yet reduced to closed form** |
| Gradient-eigenvalue algorithm | Declared |
| Decoupling-limit structure | Multi-Galileon |
| Visible Vainshtein scaling | Derived |
| Next step | Complete symbolic reduction for one explicit proportional path branch |

---

# Part III — Nonlinear screened fold-odd parent

# 16. Fold geometry

Let

\[
\mathfrak M
=
\mathcal M_+
\sqcup
\mathcal M_-,
\tag{16.1}
\]

with fold-exchange involution

\[
\iota:
\mathcal M_+
\leftrightarrow
\mathcal M_-.
\tag{16.2}
\]

Define the fold-odd source

\[
\boxed{
\mathcal J
=
J_+
-
\iota^\ast J_-.
}
\tag{16.3}
\]

---

# 17. K-mouflage fold parent action

Introduce a fold-odd scalar \(\Xi\).

Let

\[
X_\Xi
=
-\frac{
q^{\mu\nu}
\nabla_\mu\Xi
\nabla_\nu\Xi
}{
2\mathcal M_\Xi^4
}.
\tag{17.1}
\]

Choose

\[
\boxed{
K_\Xi(X_\Xi)
=
-1+X_\Xi+X_\Xi^3.
}
\tag{17.2}
\]

The parent action is

\[
\boxed{
\begin{aligned}
S_\Xi
=
\int d^4x\sqrt{-q}
\Big[
&
\mathcal M_\Xi^4
K_\Xi(X_\Xi)
-
U(\Xi)
\Big]
+
\frac{
\beta_\Xi
}{
M_{\rm P}
}
\int d^4x\sqrt{-q}
\,
\Xi\mathcal J.
\end{aligned}
}
\tag{17.3}
\]

The field equation is

\[
\boxed{
\nabla_\mu
\left[
K_{\Xi,X}
\nabla^\mu\Xi
\right]
-
U_{,\Xi}
=
-\frac{
\beta_\Xi
}{
M_{\rm P}
}
\left(
J_+
-
\iota^\ast J_-
\right).
}
\tag{17.4}
\]

---

# 18. Local screened spherical solution

For a static spherical source of fold charge

\[
Q_\Xi
=
M_+-M_-,
\tag{18.1}
\]

and negligible \(U_{,\Xi}\) locally,

\[
\boxed{
K_{\Xi,X}
\Xi'(r)
=
\frac{
\beta_\Xi Q_\Xi
}{
4\pi M_{\rm P}r^2
}.
}
\tag{18.2}
\]

The screening radius is

\[
\boxed{
r_{K,\Xi}
=
\left(
\frac{
\beta_\Xi|Q_\Xi|
}{
4\pi\sqrt2
M_{\rm P}
\mathcal M_\Xi^2
}
\right)^{1/2}.
}
\tag{18.3}
\]

The local fifth-force ratio is

\[
\boxed{
\frac{
F_\Xi
}{
F_N
}
\simeq
\frac{
2\beta_\Xi^2
}{
K_{\Xi,X}
}.
}
\tag{18.4}
\]

Inside the nonlinear region,

\[
K_{\Xi,X}\gg1,
\tag{18.5}
\]

so the visible local force is suppressed.

Because \(K_{\Xi,X}\) depends on \(\Xi'^2\), the suppression is reciprocal under fold exchange.

---

# 19. Linearized causal operator around a screened background

Let

\[
\Xi
=
\bar\Xi
+
\delta\Xi.
\tag{19.1}
\]

Define

\[
\boxed{
Z^{\mu\nu}_{\bar\Xi}
=
K_{\Xi,X}(\bar X_\Xi)
q^{\mu\nu}
-
\frac{
K_{\Xi,XX}(\bar X_\Xi)
}{
\mathcal M_\Xi^4
}
\nabla^\mu\bar\Xi
\nabla^\nu\bar\Xi.
}
\tag{19.2}
\]

The linearized perturbation operator is

\[
\boxed{
\mathcal P_{\bar\Xi}
=
-
\nabla_\mu
\left[
Z^{\mu\nu}_{\bar\Xi}
\nabla_\nu
\right]
+
U_{,\Xi\Xi}(\bar\Xi).
}
\tag{19.3}
\]

The retarded Green function satisfies

\[
\boxed{
\mathcal P_{\bar\Xi,x}
G_{\rm ret}^{(\bar\Xi)}(x,y)
=
\frac{
\delta^{(4)}(x-y)
}{
\sqrt{-q}
}.
}
\tag{19.4}
\]

The causal perturbation is

\[
\boxed{
\delta\Xi(x)
=
-\frac{
\beta_\Xi
}{
M_{\rm P}
}
\int d^4y
\sqrt{-q(y)}
\,
G_{\rm ret}^{(\bar\Xi)}(x,y)
\left[
\delta J_+(y)
-
\iota^\ast\delta J_-(y)
\right].
}
\tag{19.5}
\]

Therefore the screened causal response matrix is

\[
\boxed{
\boldsymbol{\mathcal G}_{\rm fold}^{\rm screened}(x,y)
=
\frac{
\beta_\Xi^2
}{
M_{\rm P}^2
}
G_{\rm ret}^{(\bar\Xi)}(x,y)
\begin{pmatrix}
1&-1\\
-1&1
\end{pmatrix}.
}
\tag{19.6}
\]

The JANUS sign matrix survives the nonlinear screening background.

---

# 20. In-in influence action

Introduce closed-time-path fields

\[
\Xi_1,
\qquad
\Xi_2,
\tag{20.1}
\]

and sources

\[
\mathcal J_1,
\qquad
\mathcal J_2.
\tag{20.2}
\]

The influence action has the schematic form

\[
\boxed{
S_{\rm IF}
=
-\frac{
\beta_\Xi^2
}{
2M_{\rm P}^2
}
\int d^4x\,d^4y\,
\mathcal J_a(x)
G_{\rm CTP}^{ab}(x,y;\bar\Xi)
\mathcal J_b(y).
}
\tag{20.3}
\]

The physical limit is taken after variation:

\[
\mathcal J_1=\mathcal J_2=\mathcal J.
\tag{20.4}
\]

This yields the retarded equation (19.5).

---

# 21. Cosmological background

For a homogeneous background

\[
\Xi=\bar\Xi(t),
\tag{21.1}
\]

one has

\[
X_\Xi
=
\frac{
\dot{\bar\Xi}^2
}{
2\mathcal M_\Xi^4
}.
\tag{21.2}
\]

The cosmological equation is

\[
\boxed{
\frac{1}{a^3}
\frac{d}{dt}
\left[
a^3
K_{\Xi,X}
\dot{\bar\Xi}
\right]
+
U_{,\Xi}
=
-\frac{
\beta_\Xi
}{
M_{\rm P}
}
\left(
\bar J_+
-
\bar J_-
\right).
}
\tag{21.3}
\]

As in ordinary k-mouflage, local spatial-gradient screening does not automatically suppress cosmological time evolution.

Therefore the model must still pass:

- variation of effective couplings;
- background-expansion constraints;
- CMB;
- growth-rate constraints;
- large-scale structure.

---

# 22. Photon metric and lensing

A pure conformal scalar mediator does not directly alter null cones.

Introduce a declared photon metric, for example

\[
\boxed{
q_{\mu\nu}^{(\gamma)}
=
q_{\mu\nu}
+
B_\gamma A_\mu A_\nu,
}
\tag{22.1}
\]

where \(A_\mu\) is a dynamical or background timelike vector.

Then the scalar controls the matter sign law, while the vector-disformal sector controls additional lensing.

The GW170817 cone-alignment condition from Iterations 7 and 8 remains mandatory:

\[
\boxed{
(1-c_{13})(1-B_\gamma)
=
1+O(10^{-15}).
}
\tag{22.2}
\]

---

# 23. Workstream C verdict

| Item | Result |
|---|---|
| Fold sign matrix | Exact |
| Screening mechanism | Reciprocal k-mouflage |
| Local screened equation | Derived |
| Screening radius | Derived |
| Linearized screened operator | Derived |
| Causal retarded kernel | Derived |
| Cosmological background equation | Derived |
| Photon metric | Declared as required extension |
| Remaining liabilities | Background drift, full SVT completion, lensing fit, quantum control |
| Verdict | Strongest faithful or near-faithful route so far |

---

# 24. Cross-branch ranking after Iteration 9

| Rank | Route | Main strength | Main unresolved issue |
|---:|---|---|---|
| 1 | Screened fold-odd k-mouflage parent | Exact JANUS matrix, reciprocal screening, causal parent | Cosmology and photon metric |
| 2 | Paired two-scalar reciprocal model | Stable minima, healthy odd long-range mode | Parameter scan, local tests, lensing |
| 3 | One-field k-mouflage SVT | Reciprocal gradient screening | Cosmological background drift |
| 4 | Two-sided convex one-field potential | Unique reciprocal minimum | Local thin-shell behavior and cosmology |
| 5 | Pure trimetric tree | Healthy finite-range spin-2 benchmark | Asymptotic attraction and Vainshtein overlap |
| 6 | Standard inverse-power chameleon SVT | Established visible screening | Not reciprocal, Mpc-scale boundary |
| 7 | One-field opposite-charge symmetron | Elegant density switch | Anti-screens negative fold |

This ranking is provisional.

It is based on mathematical closure and known constraints, not on a completed data fit.

---

# 25. Registry updates

## B1 — Two-sided one-field scalar

| Field | Record |
|---|---|
| Architecture | Convex two-sided scalar |
| Status | New open reciprocal prototype |
| Key proof | Strict convexity gives one stable environmental minimum |
| Weak-field matrix | JANUS matrix |
| Main gap | Solar-System and cosmological fit |

## B3 — K-mouflage reciprocal scalar

| Field | Record |
|---|---|
| Architecture | Fold-odd kinetic screening |
| Status | Open high priority |
| Key proof | Screening invariant under charge reversal |
| Stability conditions | \(K_X>0\), \(K_X+2XK_{XX}>0\) |
| Main gap | Cosmological background drift |

## B5 — Paired two-scalar reciprocal model

| Field | Record |
|---|---|
| Architecture | Two canonical fields with heavy even mode and light odd mode |
| Status | Open high priority |
| Key proof | Positive environmental Hessian and negative cross response |
| Long-range limit | JANUS matrix if odd mode is light |
| Main gap | Parameter scan and lensing completion |

## B9 — One-field symmetron-like branch

| Field | Record |
|---|---|
| Architecture | Opposite-charge symmetron |
| Status | Rejected as reciprocal one-field route |
| Failure | Positive fold screens, negative fold anti-screens |
| Escape | Two symmetrons or broader multi-field design |

## A6 — Path trigravity scalar sector

| Field | Record |
|---|---|
| Status | Constraint framework and Vainshtein scaling derived |
| Open calculation | Full reduced scalar Hessian for selected branch |
| Main lesson | Linear repulsive window must overlap region outside Vainshtein radius |

## D5/F1 — Screened causal fold kernel

| Field | Record |
|---|---|
| Status | Nonlinear reciprocal screening and causal response derived |
| Sign matrix | Exact JANUS matrix on screened background |
| Main gap | Cosmology and photon metric fit |

---

# 26. Iteration 10 work package

## Iteration 10 — Quantitative reciprocal prototypes and explicit trigravity scalar Hessian

### Workstream A — Numerical parameter scan for reciprocal scalars

For the two strongest branches:

1. k-mouflage fold-odd parent;
2. paired two-scalar reciprocal model;

derive and scan:

- Solar-System suppression;
- dwarf and void activation;
- cosmological background drift;
- linear growth kernels;
- lensing metric;
- WEP limits;
- radiative stability.

### Workstream B — Explicit path-trigravity scalar Hessian

Choose one concrete proportional path branch, preferably the symmetric tree with equal kinetic scales and equal edges.

Then:

1. expand the full scalar perturbation action;
2. fix a scalar gauge;
3. integrate out the six lapse and shift perturbations;
4. obtain the exact \(2\times2\) reduced kinetic matrix;
5. obtain the exact gradient matrix;
6. calculate the two scalar sound speeds;
7. compare with the pairwise generalized-Higuchi screen;
8. calculate the visible Vainshtein radius with explicit coefficients.

### Workstream C — Fold-parent cosmology and lensing

Embed the screened fold-odd parent in the minimal aether-disformal photon framework.

Then derive:

1. photon metric;
2. lensing potential;
3. tensor/photon cone matching;
4. FLRW equations;
5. scalar perturbations;
6. in-in retarded response on FLRW;
7. observational constraint table.

---

# 27. Primary-source bibliography

## K-mouflage

Philippe Brax and Patrick Valageas,  
*Small-scale Nonlinear Dynamics of K-mouflage Theories*.  
<https://arxiv.org/abs/1408.0969>

Philippe Brax and Patrick Valageas,  
*K-mouflage Cosmology: the Background Evolution*.  
<https://arxiv.org/abs/1403.5420>

Philippe Brax and Patrick Valageas,  
*K-mouflage Cosmology: Formation of Large-Scale Structures*.  
<https://arxiv.org/abs/1403.5424>

Philippe Brax and Patrick Valageas,  
*Non-screening of the Cosmological Background in K-mouflage modified gravity*.  
<https://arxiv.org/abs/1806.09414>

## Symmetron

Kurt Hinterbichler and Justin Khoury,  
*Symmetron Fields: Screening Long-Range Forces Through Local Symmetry Restoration*.  
<https://arxiv.org/abs/1001.4525>

Kurt Hinterbichler, Justin Khoury, Aaron Levy, and Andrew Matas,  
*Symmetron Cosmology*.  
<https://arxiv.org/abs/1107.2112>

## Dynamically screened scalar dark-sector forces

Steven S. Gubser and P. J. E. Peebles,  
*Cosmology with a dynamically screened scalar interaction in the dark sector*.  
<https://arxiv.org/abs/hep-th/0407097>

A. Nusser, S. S. Gubser, and P. J. E. Peebles,  
*Structure formation with a long-range scalar dark matter interaction*.  
<https://arxiv.org/abs/astro-ph/0412586>

## Trigravity and multigravity

Marvin Lüben, Yashar Akrami, Luca Amendola, and Adam R. Solomon,  
*Aller guten Dinge sind drei: Cosmology with three interacting spin-2 fields*.  
<https://arxiv.org/abs/1604.04285>

Johannes Noller and James H. C. Scargill,  
*The decoupling limit of Multi-Gravity: Multi-Galileons, Dualities and More*.  
<https://arxiv.org/abs/1503.02700>

James H. C. Scargill, Johannes Noller, and Pedro G. Ferreira,  
*Cycles of interactions in multi-gravity theories*.  
<https://arxiv.org/abs/1410.7774>

## Higuchi and scalar-sector benchmark

Matteo Fasiello and Andrew J. Tolley,  
*Cosmological Stability Bound in Massive Gravity and Bigravity*.  
<https://arxiv.org/abs/1308.1647>

Frank Könnig,  
*On Higuchi Ghosts and Gradient Instabilities in Bimetric Gravity*.  
<https://arxiv.org/abs/1503.07436>

## Vainshtein benchmark

Eugeny Babichev and Marco Crisostomi,  
*Restoring General Relativity in massive bi-gravity theory*.  
<https://arxiv.org/abs/1307.3640>

Eugeny Babichev and Cédric Deffayet,  
*An introduction to the Vainshtein mechanism*.  
<https://arxiv.org/abs/1304.7240>

## Causal nonlocal response

Andrei O. Barvinsky,  
*Serendipitous discoveries in nonlocal gravity theory*.  
<https://arxiv.org/abs/1112.4340>

---

# 28. Final assessment

Iteration 9 narrows the screening problem without prematurely narrowing the theory space.

The main result is not that one model has won.

It is that the reciprocal-screening landscape is now structured.

Three branches remain especially strong:

1. **screened fold-odd k-mouflage parent**
   - clean sign matrix;
   - reciprocal nonlinear suppression;
   - causal parent formulation;

2. **paired two-scalar reciprocal model**
   - stable environmental extrema;
   - heavier even mode;
   - lighter JANUS-like odd mode;
   - healthy like-attraction and unlike-repulsion;

3. **one-field k-mouflage SVT**
   - simple reciprocal screening;
   - larger cosmological-background burden.

The one-field opposite-charge symmetron fails for a precise reason: it anti-screens the negative fold.

The path-trigravity branch remains an important finite-range benchmark, but its nonlinear scalar sector must now be calculated explicitly before the linear repulsive window is used phenomenologically.

The next iteration must make the leading reciprocal branches numerically falsifiable and complete one concrete trigravity scalar Hessian.

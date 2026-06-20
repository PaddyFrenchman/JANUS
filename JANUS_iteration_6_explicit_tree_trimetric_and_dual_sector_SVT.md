# JANUS Project — Iteration 6

## Explicit tree-trimetric model and dual-sector scalar-vector-tensor prototype

**Project:** JANUS  
**Iteration:** 6  
**Status:** Completed research checkpoint  
**Date:** 2026-05-30  

**Scope of this iteration**

Iteration 5 built the formal registry and the branch-by-branch audit protocol.  
Iteration 6 executes the first two highest-priority workstreams:

1. an explicit three-site **tree trimetric** model, fully diagonalized at the linear transverse-traceless level, with its exact \(2\times2\) source-response matrix and the interval of cross-sector repulsion;
2. a **minimal dual-sector scalar-vector-tensor (SVT)** prototype, with explicit field equations, scalar charge matrix, nonrelativistic potentials, lensing potential, PPN structure, screening requirements, FLRW equations, and linear scalar-perturbation skeleton.

A shorter third workstream adds concrete registry entries for:

- a parent-mediator fold-kernel model;
- a stabilized two-brane model;
- a bimetric-affine quadratic-gravity benchmark.

---

# 1. Executive result

This iteration sharpens two central conclusions.

## Conclusion 1 — Healthy tree trimetric gravity can generate finite-range JANUS-like repulsion, but not universal long-range repulsion by itself

For an explicit symmetric three-site tree, the exact cross-sector coefficient changes sign.  
The cross-force is repulsive for a finite interval:

\[
0<r<r_c,
\qquad
r_c \simeq \frac{0.4094522809}{m},
\]

where \(m\) is the lighter massive spin-2 scale of the model.

As \(r\to\infty\), the universal massless graviton mode dominates and restores same-sign attraction between sectors.

## Conclusion 2 — The smallest clean extension that restores universal JANUS repulsion is one additional **massless canonical scalar** with opposite effective sector charges

A single healthy scalar mediator with charge vector:

\[
q_\chi=
\begin{pmatrix}
1\\
-1
\end{pmatrix}
\]

is sufficient to turn the asymptotic cross interaction negative, provided its coupling exceeds the residual same-sign massless spin-2 contribution.

## Conclusion 3 — A minimal dual-sector SVT model can implement this scalar mechanism and simultaneously create a distinct photon metric through a vector-disformal term

This gives a concrete path to solving both:

- the matter-force sign law;
- the lensing problem.

---

# Part I — Workstream A
# Explicit three-site tree trimetric model

# 2. Model choice

We choose the simplest nontrivial healthy tree:

\[
g^{(+)}_{\mu\nu}
\longleftrightarrow
g^{(0)}_{\mu\nu}
\longleftrightarrow
g^{(-)}_{\mu\nu}.
\]

To obtain explicit analytic formulas, adopt the symmetric choice:

\[
M_+=M_0=M_-=M,
\tag{2.1}
\]

and equal edge mass parameters:

\[
\mu_{+0}=\mu_{0-}\equiv \mu.
\tag{2.2}
\]

Define the convenient mass scale

\[
m^2 \equiv \frac{\mu^2}{M^2}.
\tag{2.3}
\]

We assume the positive and negative matter sectors couple minimally and separately to \(g^{(+)}\) and \(g^{(-)}\), respectively, while \(g^{(0)}\) is an internal mediator metric.

---

# 3. Linear transverse-traceless sector

Expand around a common flat or proportional background:

\[
g^{(i)}_{\mu\nu}
=
\bar g_{\mu\nu}
+
\frac{1}{M} h^{(i)}_{\mu\nu},
\qquad
i\in\{+,0,-\}.
\tag{3.1}
\]

At the TT level, the mass matrix is the graph Laplacian of the three-site path graph:

\[
\mathsf M^2_{\rm TT}
=
m^2
\begin{pmatrix}
1 & -1 & 0 \\
-1 & 2 & -1 \\
0 & -1 & 1
\end{pmatrix}.
\tag{3.2}
\]

This matrix is positive semidefinite and has rank two, as expected for a connected healthy tree.

---

# 4. Exact diagonalization

The eigenvalues are:

\[
\lambda_0 = 0,
\qquad
\lambda_1 = m^2,
\qquad
\lambda_2 = 3m^2.
\tag{4.1}
\]

A convenient orthonormal eigenbasis is:

\[
v_0
=
\frac{1}{\sqrt3}
\begin{pmatrix}
1\\1\\1
\end{pmatrix},
\qquad
v_1
=
\frac{1}{\sqrt2}
\begin{pmatrix}
1\\0\\-1
\end{pmatrix},
\qquad
v_2
=
\frac{1}{\sqrt6}
\begin{pmatrix}
1\\-2\\1
\end{pmatrix}.
\tag{4.2}
\]

Define the normal modes \(H_0,H_1,H_2\) by:

\[
\begin{pmatrix}
h^{(+)}\\
h^{(0)}\\
h^{(-)}
\end{pmatrix}
=
v_0 H_0 + v_1 H_1 + v_2 H_2.
\tag{4.3}
\]

Hence:

\[
h^{(+)}
=
\frac{1}{\sqrt3}H_0
+
\frac{1}{\sqrt2}H_1
+
\frac{1}{\sqrt6}H_2,
\tag{4.4}
\]

\[
h^{(0)}
=
\frac{1}{\sqrt3}H_0
-
\frac{2}{\sqrt6}H_2,
\tag{4.5}
\]

\[
h^{(-)}
=
\frac{1}{\sqrt3}H_0
-
\frac{1}{\sqrt2}H_1
+
\frac{1}{\sqrt6}H_2.
\tag{4.6}
\]

Interpretation:

- \(H_0\): massless universal graviton;
- \(H_1\): lighter massive odd mode;
- \(H_2\): heavier massive even mode.

The masses are:

\[
m_0=0,
\qquad
m_1=m,
\qquad
m_2=\sqrt3\,m.
\tag{4.7}
\]

---

# 5. Source couplings

The two matter sectors couple linearly through:

\[
\mathcal L_{\rm src}
=
\frac{1}{2M}
\left(
h^{(+)}_{\mu\nu}T_+^{\mu\nu}
+
h^{(-)}_{\mu\nu}T_-^{\mu\nu}
\right).
\tag{5.1}
\]

Substituting the mode expansion gives:

\[
\mathcal L_{\rm src}
=
\frac{1}{2M}
\Bigg[
H_0\frac{T_+ + T_-}{\sqrt3}
+
H_1\frac{T_+ - T_-}{\sqrt2}
+
H_2\frac{T_+ + T_-}{\sqrt6}
\Bigg].
\tag{5.2}
\]

Thus the source-space charge vectors are:

\[
q_0
=
\frac{1}{\sqrt3}
\begin{pmatrix}
1\\
1
\end{pmatrix},
\qquad
q_1
=
\frac{1}{\sqrt2}
\begin{pmatrix}
1\\
-1
\end{pmatrix},
\qquad
q_2
=
\frac{1}{\sqrt6}
\begin{pmatrix}
1\\
1
\end{pmatrix}.
\tag{5.3}
\]

This is already highly instructive:

- the massless mode \(H_0\) couples with the same sign to both sectors;
- the lighter massive mode \(H_1\) couples with opposite signs;
- the heavier massive mode \(H_2\) again couples with the same sign.

The odd mode \(H_1\) is the only purely JANUS-like spin-2 channel in the symmetric tree.

---

# 6. Exact static \(2\times2\) response matrix

## 6.1. General form

Let the static nonrelativistic response matrix be written as

\[
\boldsymbol{\mathcal G}(r)
=
\frac{G_\ast}{r}
\sum_{a=0}^2
\kappa_a
e^{-m_a r}
q_a q_a^{\mathsf T},
\tag{6.1}
\]

where:

- \(G_\ast>0\) absorbs the common normalization;
- \(m_0=0\), \(m_1=m\), \(m_2=\sqrt3\,m\);
- \(\kappa_0\) is the massless spin-2 weight;
- \(\kappa_1,\kappa_2\) are the massive spin-2 weights.

For a flat-space Fierz-Pauli normalization one may take:

\[
\kappa_0=1,
\qquad
\kappa_1=\kappa_2=\frac43.
\tag{6.2}
\]

This iteration uses that standard choice to obtain a concrete result.

## 6.2. Matrix decomposition

Define the same-sign and opposite-sign rank-one matrices:

\[
S \equiv
\begin{pmatrix}
1&1\\
1&1
\end{pmatrix},
\qquad
D \equiv
\begin{pmatrix}
1&-1\\
-1&1
\end{pmatrix}.
\tag{6.3}
\]

Then:

\[
q_0 q_0^{\mathsf T}=\frac13 S,
\qquad
q_1 q_1^{\mathsf T}=\frac12 D,
\qquad
q_2 q_2^{\mathsf T}=\frac16 S.
\tag{6.4}
\]

Hence:

\[
\boxed{
\boldsymbol{\mathcal G}(r)
=
\frac{G_\ast}{r}
\left[
\left(
\frac13+\frac29 e^{-\sqrt3\,mr}
\right)S
+
\frac23 e^{-mr}D
\right]
}
\tag{6.5}
\]

because \(\frac43\times\frac16=\frac29\) and \(\frac43\times\frac12=\frac23\).

This is the exact source-response matrix for the symmetric tree at the linear static level.

---

# 7. Same-sector and cross-sector coefficients

From (6.5),

\[
\mathcal G_{++}(r)=\mathcal G_{--}(r)
=
\frac{G_\ast}{r}
\left(
\frac13+\frac23 e^{-mr}+\frac29 e^{-\sqrt3\,mr}
\right),
\tag{7.1}
\]

and

\[
\boxed{
\mathcal G_{+-}(r)
=
\frac{G_\ast}{r}
\left(
\frac13-\frac23 e^{-mr}+\frac29 e^{-\sqrt3\,mr}
\right)
}
\tag{7.2}
\]

with \(\mathcal G_{-+}(r)=\mathcal G_{+-}(r)\).

The sign of \(\mathcal G_{+-}\) controls whether the cross-sector force is attractive or repulsive in the same convention used in the earlier JANUS iterations: a **negative** cross coefficient corresponds to **repulsion**.

---

# 8. Cross-sector repulsion interval

Set

\[
x\equiv mr.
\tag{8.1}
\]

The zero of the cross coefficient is determined by

\[
\frac13-\frac23 e^{-x}+\frac29 e^{-\sqrt3 x}=0.
\tag{8.2}
\]

Multiplying by \(9\) gives:

\[
3-6e^{-x}+2e^{-\sqrt3 x}=0.
\tag{8.3}
\]

This equation has a unique positive root:

\[
x_c \simeq 0.4094522809.
\tag{8.4}
\]

Therefore

\[
\boxed{
r_c \simeq \frac{0.4094522809}{m}
}
\tag{8.5}
\]

and:

\[
\boxed{
\mathcal G_{+-}(r)<0
\quad\Longleftrightarrow\quad
0<r<r_c.
}
\tag{8.6}
\]

So the symmetric tree model produces a finite repulsive window:

\[
0<r<0.4094522809\,m^{-1}.
\tag{8.7}
\]

---

# 9. Asymptotics

As \(r\to\infty\),

\[
e^{-mr}\to0,
\qquad
e^{-\sqrt3 mr}\to0,
\tag{9.1}
\]

so:

\[
\boldsymbol{\mathcal G}(r)
\longrightarrow
\frac{G_\ast}{3r}
S.
\tag{9.2}
\]

Hence

\[
\mathcal G_{+-}(r)
\longrightarrow
\frac{G_\ast}{3r}>0.
\tag{9.3}
\]

The long-range cross interaction is therefore attractive.

As \(r\to0\) within the linear static approximation,

\[
\mathcal G_{+-}(r)
\sim
\frac{G_\ast}{r}
\left(
\frac13-\frac23+\frac29
\right)
=
-\frac{G_\ast}{9r}
<0.
\tag{9.4}
\]

The short-distance cross interaction is repulsive.

This establishes explicitly what Iteration 5 predicted structurally:

> The healthy tree trimetric spin-2 sector can generate repulsion over finite scales, but the universal massless graviton restores attraction asymptotically.

---

# 10. Smallest extra mediator needed for universal JANUS repulsion

The simplest clean extension is one **massless canonical scalar** \(\chi\) with opposite charges.

Take:

\[
S_\chi
=
-\frac12
\int d^4x\sqrt{-g}\,
(\nabla\chi)^2
+
\frac{\alpha}{M}
\int d^4x\sqrt{-g}\,
\chi\,
(T_+-T_-).
\tag{10.1}
\]

The static scalar contribution is

\[
\boldsymbol{\mathcal G}_\chi(r)
=
\frac{\Lambda_\chi}{r}
D,
\qquad
\Lambda_\chi>0.
\tag{10.2}
\]

Therefore the asymptotic total response becomes:

\[
\boldsymbol{\mathcal G}_{\infty}(r)
=
\frac{1}{r}
\left[
\frac{G_\ast}{3}S+\Lambda_\chi D
\right].
\tag{10.3}
\]

The cross coefficient is:

\[
\mathcal G_{+-}^{(\infty)}
=
\frac{1}{r}
\left(
\frac{G_\ast}{3}-\Lambda_\chi
\right).
\tag{10.4}
\]

Thus universal asymptotic cross-sector repulsion occurs iff

\[
\boxed{
\Lambda_\chi>\frac{G_\ast}{3}.
}
\tag{10.5}
\]

At the same time, the same-sector coefficients remain attractive:

\[
\mathcal G_{++}^{(\infty)}
=
\frac{1}{r}
\left(
\frac{G_\ast}{3}+\Lambda_\chi
\right)
>0.
\tag{10.6}
\]

So a single healthy massless scalar with opposite charges is mathematically sufficient.

This is the smallest additional mediator that repairs the asymptotic sign law without introducing a ghost.

---

# 11. Workstream A verdict

| Item | Result |
|---|---|
| Model | Symmetric three-site trimetric tree |
| TT eigenvalues | \(0,m^2,3m^2\) |
| TT eigenvectors | \((1,1,1)\), \((1,0,-1)\), \((1,-2,1)\) |
| Exact response matrix | Eq. (6.5) |
| Cross-sector repulsion interval | \(0<r<0.4094522809/m\) |
| Asymptotics | Long-range attraction restored by massless graviton |
| Smallest extension for universal JANUS repulsion | One massless canonical scalar with opposite charges |
| Verdict | Excellent building block, insufficient alone |

---

# Part II — Workstream B
# Minimal dual-sector scalar-vector-tensor prototype

# 12. Design goals

The SVT prototype should meet four requirements simultaneously:

1. reproduce a JANUS-like opposite-charge scalar interaction;
2. keep the mediator sector healthy;
3. provide a distinct photon metric so lensing is not left undefined;
4. be simple enough for explicit field equations and cosmological auditing.

The minimal workable ansatz is:

- one Einstein-frame metric \(g_{\mu\nu}\);
- one canonical scalar \(\phi\);
- one timelike vector \(A_\mu\);
- separate matter metrics for the \(+\) and \(-\) sectors;
- a photon metric built from the same fields.

---

# 13. Minimal action

Take:

\[
\boxed{
\begin{aligned}
S_{\rm SVT}
={}&
\int d^4x\sqrt{-g}
\Bigg[
\frac{M_{\rm P}^2}{2}R
-\frac12 (\nabla\phi)^2
-V(\phi)
-\frac{K_A}{4}F_{\mu\nu}F^{\mu\nu}
+\lambda\,(A_\mu A^\mu+1)
\Bigg]
\\
&+
S_+\!\left[\tilde g^{(+)}_{\mu\nu},\psi_+\right]
+
S_-\!\left[\tilde g^{(-)}_{\mu\nu},\psi_-\right]
+
S_\gamma\!\left[\tilde g^{(\gamma)}_{\mu\nu},\mathcal A_\mu\right].
\end{aligned}
}
\tag{13.1}
\]

with

\[
F_{\mu\nu}=\nabla_\mu A_\nu-\nabla_\nu A_\mu,
\tag{13.2}
\]

and the physical metrics

\[
\boxed{
\tilde g^{(\pm)}_{\mu\nu}
=
e^{\pm 2\beta \phi/M_{\rm P}}
g_{\mu\nu}
+
2\sigma_m A_\mu A_\nu,
}
\tag{13.3}
\]

\[
\boxed{
\tilde g^{(\gamma)}_{\mu\nu}
=
g_{\mu\nu}
+
2\sigma_\gamma A_\mu A_\nu.
}
\tag{13.4}
\]

The constants:

- \(\beta\): scalar charge strength;
- \(\sigma_m\): disformal matter coupling;
- \(\sigma_\gamma\): disformal photon coupling.

This is deliberately minimal:

- opposite scalar charges come from the opposite conformal exponents;
- the vector enters only through a Maxwell-like kinetic term and a unit-timelike constraint;
- the photon sector has its own physical metric and is therefore no longer ambiguous.

---

# 14. Field equations

## 14.1. Einstein equation

Varying with respect to \(g_{\mu\nu}\) gives

\[
M_{\rm P}^2 G_{\mu\nu}
=
T^{(\phi)}_{\mu\nu}
+
T^{(A)}_{\mu\nu}
+
\Theta^{(+)}_{\mu\nu}
+
\Theta^{(-)}_{\mu\nu}
+
\Theta^{(\gamma)}_{\mu\nu},
\tag{14.1}
\]

where

\[
T^{(\phi)}_{\mu\nu}
=
\nabla_\mu\phi\nabla_\nu\phi
-
\frac12 g_{\mu\nu}(\nabla\phi)^2
-
g_{\mu\nu}V(\phi),
\tag{14.2}
\]

\[
T^{(A)}_{\mu\nu}
=
K_A
\left(
F_{\mu\alpha}F_\nu{}^\alpha
-\frac14 g_{\mu\nu}F^2
\right)
-2\lambda A_\mu A_\nu
+g_{\mu\nu}\lambda(A^2+1),
\tag{14.3}
\]

and \(\Theta^{(s)}_{\mu\nu}\) are the Einstein-frame effective stress tensors obtained from the sectoral matter actions.

## 14.2. Scalar equation

Because the matter metrics depend on \(\phi\) only through the opposite conformal factors, the scalar equation is

\[
\boxed{
\square\phi - V_{,\phi}
=
-\frac{\beta}{M_{\rm P}}
\left(
\tilde T_+ - \tilde T_-
\right),
}
\tag{14.4}
\]

where \(\tilde T_\pm\equiv \tilde g^{(\pm)\mu\nu}\tilde T^{(\pm)}_{\mu\nu}\).

For nonrelativistic matter, \(\tilde T_\pm\simeq -\rho_\pm\), so the scalar is sourced by the density contrast \(\rho_+ - \rho_-\).

## 14.3. Vector equation

Varying with respect to \(A_\mu\) gives

\[
\boxed{
K_A\nabla_\nu F^{\nu\mu}
+2\lambda A^\mu
=
2\sigma_m
\left(
\tilde T_+^{\mu\nu}
+
\tilde T_-^{\mu\nu}
\right)A_\nu
+
2\sigma_\gamma
\tilde T_\gamma^{\mu\nu}A_\nu.
}
\tag{14.5}
\]

The vector is thus sourced by the matter and photon sectors through the disformal couplings.

## 14.4. Constraint equation

Varying with respect to \(\lambda\) enforces

\[
\boxed{
A_\mu A^\mu=-1.
}
\tag{14.6}
\]

---

# 15. Scalar charge matrix

Linearize about a background \(\phi=\phi_0+\delta\phi\) with \(A_\mu\) close to a unit timelike vector.

The effective sector charges are:

\[
\alpha_+=+\beta,
\qquad
\alpha_-=-\beta.
\tag{15.1}
\]

Therefore the scalar exchange response matrix is

\[
\boxed{
\boldsymbol Q_\phi(r)
=
\mathcal N_\phi
\,e^{-m_\phi r}
\begin{pmatrix}
\beta^2 & -\beta^2 \\
-\beta^2 & \beta^2
\end{pmatrix}
=
\mathcal N_\phi \beta^2 e^{-m_\phi r} D,
}
\tag{15.2}
\]

where \(m_\phi^2=V_{,\phi\phi}(\phi_0)\) and \(\mathcal N_\phi>0\) depends on normalization.

This is exactly the JANUS sign matrix.

---

# 16. Nonrelativistic weak-field potentials

## 16.1. Einstein-frame metric

Use Newtonian gauge:

\[
ds^2
=
-(1+2\Psi_E)dt^2
+
a^2(t)(1-2\Phi_E)\delta_{ij}dx^i dx^j.
\tag{16.1}
\]

Take the vector background approximately timelike:

\[
A_\mu \simeq (-1-\mathcal A_0,\, \partial_i\chi_A).
\tag{16.2}
\]

For static subhorizon nonrelativistic sources, the leading Einstein-frame Poisson equation is

\[
\nabla^2 \Psi_E
=
4\pi G_N (\rho_+ + \rho_-)
+\text{scalar/vector corrections}.
\tag{16.3}
\]

To isolate the sign structure, define the standard Newtonian piece \(U\) by

\[
\nabla^2 U = 4\pi G_N (\rho_+ + \rho_-).
\tag{16.4}
\]

## 16.2. Scalar perturbation

The scalar perturbation obeys

\[
\boxed{
(\nabla^2 - m_\phi^2)\,\delta\phi
=
\frac{\beta}{M_{\rm P}}(\rho_+ - \rho_-).
}
\tag{16.5}
\]

So \(\delta\phi\) mediates an opposite-charge Yukawa force.

## 16.3. Physical matter potentials

Expanding the sectoral metrics to first order gives

\[
\tilde g^{(+)}_{00}
\simeq
-1-2\left(
\Psi_E + \frac{\beta}{M_{\rm P}}\delta\phi + \delta\Psi_A
\right),
\tag{16.6}
\]

\[
\tilde g^{(+)}_{ij}
\simeq
a^2
\left[
1-2\left(
\Phi_E - \frac{\beta}{M_{\rm P}}\delta\phi
\right)
\right]\delta_{ij},
\tag{16.7}
\]

\[
\tilde g^{(-)}_{00}
\simeq
-1-2\left(
\Psi_E - \frac{\beta}{M_{\rm P}}\delta\phi + \delta\Psi_A
\right),
\tag{16.8}
\]

\[
\tilde g^{(-)}_{ij}
\simeq
a^2
\left[
1-2\left(
\Phi_E + \frac{\beta}{M_{\rm P}}\delta\phi
\right)
\right]\delta_{ij},
\tag{16.9}
\]

where \(\delta\Psi_A\) denotes the leading vector-induced contribution coming from \(2\sigma_m A_\mu A_\nu\).

Hence the nonrelativistic potentials felt by the two sectors are

\[
\boxed{
\Psi_+
=
\Psi_E + \frac{\beta}{M_{\rm P}}\delta\phi + \delta\Psi_A,
\qquad
\Psi_-
=
\Psi_E - \frac{\beta}{M_{\rm P}}\delta\phi + \delta\Psi_A.
}
\tag{16.10}
\]

Thus the scalar produces exactly opposite shifts in the two sectoral force laws.

---

# 17. Lensing potential

The photon metric is

\[
\tilde g^{(\gamma)}_{\mu\nu}
=
g_{\mu\nu}
+
2\sigma_\gamma A_\mu A_\nu.
\tag{17.1}
\]

To first order, the photon-sector potentials are:

\[
\Psi_\gamma \simeq \Psi_E + \delta\Psi_A^{(\gamma)},
\qquad
\Phi_\gamma \simeq \Phi_E.
\tag{17.2}
\]

The corresponding lensing potential is

\[
\boxed{
\Phi_\gamma + \Psi_\gamma
=
\Phi_E + \Psi_E + \delta\Psi_A^{(\gamma)}.
}
\tag{17.3}
\]

This exhibits the essential architectural point:

- the conformal scalar contributions cancel out of \(\Phi+\Psi\);
- the vector-disformal channel can modify lensing.

Therefore the SVT route can separate:

- matter-force sign control (scalar);
- photon deflection control (vector-disformal).

That is exactly why a scalar-only completion is often too narrow.

---

# 18. PPN structure

For the positive sector, the post-Newtonian parameter \(\gamma\) is approximately

\[
\gamma_{\rm PPN}^{(+)}
=
\frac{\Phi_+}{\Psi_+}
=
\frac{\Phi_E - \frac{\beta}{M_{\rm P}}\delta\phi}
{\Psi_E + \frac{\beta}{M_{\rm P}}\delta\phi + \delta\Psi_A}.
\tag{18.1}
\]

For the negative sector,

\[
\gamma_{\rm PPN}^{(-)}
=
\frac{\Phi_-}{\Psi_-}
=
\frac{\Phi_E + \frac{\beta}{M_{\rm P}}\delta\phi}
{\Psi_E - \frac{\beta}{M_{\rm P}}\delta\phi + \delta\Psi_A}.
\tag{18.2}
\]

If \(\beta\) and \(\sigma_m\) are unscreened locally, these parameters deviate from unity.  
Therefore Solar-System compatibility requires one or more of:

1. a small effective local \(\beta_{\rm eff}\);
2. a large effective local scalar mass \(m_{\rm eff}\);
3. a suppressed local vector response \(\delta\Psi_A\);
4. a genuine screening mechanism.

This prototype is viable only as a **screened** theory in the positive sector.

---

# 19. Screening requirements

A dual-sector SVT theory must recover ordinary local gravity in the observed sector.

The prototype therefore requires a screening mechanism, for example:

- **chameleon screening**: density-dependent scalar mass \(m_{\rm eff}\);
- **k-mouflage / kinetic screening**: nonlinear scalar kinetic function;
- **Vainshtein-type screening** if higher-derivative scalar interactions are added;
- vector-sector suppression through a large local effective mass or small local disformal coupling.

Operationally, the positive-sector local limit must satisfy

\[
\left|
\frac{\beta}{M_{\rm P}}\delta\phi
\right|
\ll
|\Psi_E|,
\qquad
|\delta\Psi_A|
\ll
|\Psi_E|.
\tag{19.1}
\]

The negative sector could in principle remain less screened in its own environments, but that must then be studied consistently and not assumed ad hoc.

---

# 20. FLRW background equations

Take a flat FLRW background with

\[
ds^2 = -dt^2 + a^2(t)\delta_{ij}dx^i dx^j,
\tag{20.1}
\]

\[
\phi=\bar\phi(t),
\qquad
A_\mu = (-1,0,0,0).
\tag{20.2}
\]

Then

\[
\rho_\phi = \frac12 \dot{\bar\phi}^2 + V(\bar\phi),
\qquad
p_\phi = \frac12 \dot{\bar\phi}^2 - V(\bar\phi).
\tag{20.3}
\]

The vector background contribution is model dependent; denote it by \(\rho_A,p_A\).

The Friedmann equations are

\[
\boxed{
3M_{\rm P}^2 H^2
=
\rho_\phi + \rho_A + \rho_+^{(E)} + \rho_-^{(E)} + \rho_\gamma^{(E)},
}
\tag{20.4}
\]

\[
\boxed{
-2M_{\rm P}^2 \dot H
=
(\rho_\phi+p_\phi)
+
(\rho_A+p_A)
+
(\rho_+^{(E)}+p_+^{(E)})
+
(\rho_-^{(E)}+p_-^{(E)})
+
(\rho_\gamma^{(E)}+p_\gamma^{(E)}).
}
\tag{20.5}
\]

The scalar background equation is

\[
\boxed{
\ddot{\bar\phi}
+
3H\dot{\bar\phi}
+
V_{,\phi}
=
\frac{\beta}{M_{\rm P}}
\left[
(\rho_+^{(E)}-3p_+^{(E)})
-
(\rho_-^{(E)}-3p_-^{(E)})
\right].
}
\tag{20.6}
\]

Thus the scalar is driven by the difference between the trace contents of the two matter sectors.

The Einstein-frame sectoral continuity equations become

\[
\dot\rho_+^{(E)}
+
3H(\rho_+^{(E)}+p_+^{(E)})
=
-\frac{\beta}{M_{\rm P}}
\dot{\bar\phi}\,
(\rho_+^{(E)}-3p_+^{(E)})
+
Q_A^{(+)},
\tag{20.7}
\]

\[
\dot\rho_-^{(E)}
+
3H(\rho_-^{(E)}+p_-^{(E)})
=
+\frac{\beta}{M_{\rm P}}
\dot{\bar\phi}\,
(\rho_-^{(E)}-3p_-^{(E)})
+
Q_A^{(-)},
\tag{20.8}
\]

where \(Q_A^{(\pm)}\) denote vector-induced exchange terms.

The opposite signs are the cosmological reflection of the opposite scalar charges.

---

# 21. Linear scalar perturbations

A full perturbation calculation will be the subject of a later iteration, but the minimal skeleton can already be written.

Work in Newtonian gauge with Fourier wavenumber \(k\).  
Define perturbations:

\[
\Phi,\Psi,\delta\phi,\delta A_0,\delta A_L,\delta\rho_\pm,\theta_\pm.
\tag{21.1}
\]

## 21.1. Quasi-static scalar equation

On subhorizon scales, the dominant scalar perturbation equation is

\[
\boxed{
\left(
\frac{k^2}{a^2}+m_{\rm eff}^2
\right)\delta\phi
=
\frac{\beta}{M_{\rm P}}
(\delta\rho_+ - \delta\rho_-)
+
S_A,
}
\tag{21.2}
\]

where \(S_A\) contains vector-sector couplings.

## 21.2. Poisson equation

The generalized Poisson equation has the schematic form

\[
\boxed{
\frac{k^2}{a^2}\Phi
=
4\pi G_N
\left(
\delta\rho_+ + \delta\rho_- + \delta\rho_\phi + \delta\rho_A
\right).
}
\tag{21.3}
\]

## 21.3. Sectoral effective force potentials

The matter sectors respond to

\[
\Psi_+ = \Psi + \frac{\beta}{M_{\rm P}}\delta\phi + \delta\Psi_A,
\qquad
\Psi_- = \Psi - \frac{\beta}{M_{\rm P}}\delta\phi + \delta\Psi_A.
\tag{21.4}
\]

Therefore their linear density perturbations obey

\[
\ddot\delta_+ + 2H\dot\delta_+
-
\frac{k^2}{a^2}\Psi_+
=0,
\tag{21.5}
\]

\[
\ddot\delta_- + 2H\dot\delta_-
-
\frac{k^2}{a^2}\Psi_-
=0.
\tag{21.6}
\]

Eliminating \(\delta\phi\) from (21.2) generates a \(2\times2\) effective growth kernel:

\[
\mu_{st}(k,a)
=
\mu_{\rm grav}(k,a)\,\mathbf 1_{st}
+
\mu_\phi(k,a)\,D_{st}
+
\mu_A(k,a)\,\mathbf 1_{st},
\tag{21.7}
\]

with \(D_{st}\) the JANUS matrix.  
Thus the same decomposition already seen in the trimetric analysis reappears in cosmological perturbations.

---

# 22. Workstream B verdict

| Item | Result |
|---|---|
| Theory type | Minimal Einstein-frame SVT |
| Key matter metrics | \(e^{\pm 2\beta\phi/M_P}g_{\mu\nu}+2\sigma_m A_\mu A_\nu\) |
| Photon metric | \(g_{\mu\nu}+2\sigma_\gamma A_\mu A_\nu\) |
| Scalar charge matrix | Exactly JANUS-like |
| Matter potentials | Opposite scalar shifts in \(\Psi_+\) and \(\Psi_-\) |
| Lensing | Controlled by vector-disformal photon metric |
| PPN viability | Requires screening |
| Cosmology | Background equations explicit; perturbation skeleton explicit |
| Verdict | Concrete high-priority prototype |

---

# Part III — Workstream C
# Additional formal registry entries

# 23. Parent-mediator fold-kernel model

## 23.1. Minimal local parent theory

To avoid arbitrary bilocal kernels, choose a local parent mediator \(\Xi\) on a common embedding or product space.  
A minimal scalar parent action is

\[
S_\Xi
=
-\frac12
\int d\mu\, \Xi\,\mathcal P\,\Xi
+
\int d\mu\,\Xi\,(q_+J_+ + q_-J_-),
\tag{23.1}
\]

with \(q_+=1\), \(q_-=-1\).  
Integrating out \(\Xi\) yields

\[
S_{\rm eff}
=
-\frac12
\langle J,\mathcal P^{-1}J\rangle,
\tag{23.2}
\]

and therefore a kernel proportional to \(\mathcal P^{-1}\) with exactly the JANUS sign matrix in source space.

## 23.2. Formal registry entry

| Field | Record |
|---|---|
| Registry ID | D5 / F1 |
| Architecture | Parent-mediator fold kernel |
| Faithfulness | Level I / II |
| Independent fields | Two sector currents, local parent mediator, optional fold map |
| Action template | Eq. (23.1) |
| Symmetry | Diffeomorphisms of the parent geometry, plus fold-map compatibility |
| Degrees of freedom | Those of the parent mediator |
| Stability condition | Positive kinetic operator \(\mathcal P\) |
| Known no-go boundary | Arbitrary kernels without parent origin are nonpredictive |
| JANUS weak-field status | Achieved with \(q_+=-q_-\) |
| Lensing status | Must be derived once the photon coupling is declared |
| Cosmology status | Open |
| Observational constraints | Model dependent |
| Next calculation | Derive a causal retarded effective kernel using an in-in prescription |
| Verdict | Open high-priority route |

---

# 24. Stabilized two-brane model

## 24.1. Minimal action template

Take a five-dimensional bulk metric \(G_{AB}\), two branes at \(y=y_\pm\), and a Goldberger-Wise stabilizer \(\Phi_{\rm GW}\):

\[
\begin{aligned}
S_{\rm brane}
={}&
\frac{M_5^3}{2}
\int d^5X\sqrt{-G}(R_5-2\Lambda_5)
-
\sum_{a=\pm}
\int_{y=y_a} d^4x\sqrt{-\gamma_a}\,\lambda_a
\\
&+
\sum_{a=\pm}
S_a[\gamma^{(a)}_{\mu\nu},\psi_a]
+
S_{\rm GW}[G,\Phi_{\rm GW}].
\end{aligned}
\tag{24.1}
\]

## 24.2. Formal registry entry

| Field | Record |
|---|---|
| Registry ID | E4 |
| Architecture | Stabilized mirror/two-brane model |
| Faithfulness | Level II, possibly close to Level I |
| Independent fields | 5D metric, two induced brane metrics, radion, bulk stabilizer |
| Action template | Eq. (24.1) |
| Symmetry | 5D diffeomorphisms with brane junction conditions |
| Degrees of freedom | Massless graviton, KK tower, radion, stabilizer modes |
| Stability condition | Radion stabilization, no tachyonic or ghost KK modes |
| Known no-go boundary | Tensor zero mode gives same-sign asymptotic attraction |
| JANUS weak-field status | Possible only with additional opposite-charge channel (radion or extra mediator) |
| Lensing status | Depends on photon localization |
| Cosmology status | Open |
| Observational constraints | Radion, KK, cosmological expansion, brane gravity tests |
| Next calculation | Compute the explicit \(G^{TT}_{ab}(r)+G^{\rm rad}_{ab}(r)\) matrix |
| Verdict | Open high-priority route |

---

# 25. Bimetric-affine quadratic-gravity benchmark

## 25.1. Minimal template

Use two metrics \(g,f\), two independent affine connections \(\Gamma_g,\Gamma_f\), quadratic affine-curvature terms, and a bimetric potential:

\[
\begin{aligned}
S_{\rm BAQG}
={}&
\frac12\int d^4x\sqrt{-g}\left[
M_g^2 \mathcal R(g,\Gamma_g)
+\alpha_g \mathcal R(g,\Gamma_g)^2
\right]
\\
&+
\frac12\int d^4x\sqrt{-f}\left[
M_f^2 \mathcal R(f,\Gamma_f)
+\alpha_f \mathcal R(f,\Gamma_f)^2
\right]
\\
&-
m^2 M_{\rm int}^2
\int d^4x\sqrt{-g}\sum_{n=0}^4\beta_n e_n(\sqrt{g^{-1}f})
+
S_+[g,\Gamma_g,\psi_+]
+
S_-[f,\Gamma_f,\psi_-].
\end{aligned}
\tag{25.1}
\]

## 25.2. Formal registry entry

| Field | Record |
|---|---|
| Registry ID | C2 |
| Architecture | Bimetric-affine quadratic gravity |
| Faithfulness | Level II |
| Independent fields | \(g,f,\Gamma_g,\Gamma_f\), matter sectors |
| Action template | Eq. (25.1) |
| Symmetry | Diffeomorphisms; possible projective structure |
| Degrees of freedom | Two spin-2 sectors plus affine/conformal scalar channels |
| Stability condition | Must remain in the ghost-free affine parameter domain |
| Known no-go boundary | Does not automatically cure the Iteration 3 TT sign problem |
| JANUS weak-field status | Unknown a priori |
| Lensing status | Open |
| Cosmology status | Open |
| Observational constraints | Local gravity, cosmology, massive-spin-2 phenomenology |
| Next calculation | Derive the full linear spectrum and the \(2\times2\) source-response matrix |
| Verdict | Retained benchmark extension |

---

# 26. Principal lessons of Iteration 6

## Lesson 1 — The tree trimetric route is now explicit

It is no longer merely a conceptual possibility.

For the symmetric tree, the spectrum, couplings, and response matrix are known analytically.

The finite repulsive window is real:

\[
0<r<0.4094522809/m.
\]

## Lesson 2 — The asymptotic obstruction is now explicit, not just structural

The universal massless graviton produces the residual matrix:

\[
\frac{G_\ast}{3r}
\begin{pmatrix}
1&1\\
1&1
\end{pmatrix}.
\]

That is why the pure tree trimetric model fails to sustain universal long-range JANUS repulsion.

## Lesson 3 — A single massless scalar is sufficient to repair the asymptotics

The minimal extra mediator is neither a ghost nor an elaborate multibrane tower.

It is simply one healthy scalar with opposite charges.

## Lesson 4 — The SVT route is now concretely motivated

The scalar naturally provides the opposite-charge channel.

The vector naturally provides a separate photon geometry and therefore a lensing handle.

This is the simplest known way to join the sign law and the optics problem in one declared relativistic framework.

## Lesson 5 — The next stage should split into two calculational fronts

1. **Trimetric front**: generalize the symmetric result to unequal Planck masses and unequal edge masses.
2. **SVT front**: compute the full PPN parameters and linear cosmological kernels for the minimal prototype.

---

# 27. Next task — Iteration 7

## Iteration 7 — Generalized trimetric tree and quantitative SVT constraints

### Workstream A — General trimetric tree

Drop the symmetry assumptions:

\[
M_+\neq M_0\neq M_-,
\qquad
\mu_{+0}\neq \mu_{0-}.
\]

Then:

1. diagonalize the full weighted \(3\times3\) TT mass matrix;
2. derive the exact mass eigenvalues and eigenvectors;
3. derive the full response matrix \(\mathcal G_{st}(r)\);
4. determine when the repulsive interval exists and how wide it is;
5. test whether the odd mode can ever dominate over a parametrically broad range.

### Workstream B — Quantitative SVT constraints

For the minimal SVT prototype:

1. derive the full PPN parameters \(\gamma,\beta,\alpha_1,\alpha_2,\dots\);
2. determine the conditions for local screening;
3. derive the effective gravitational couplings for structure growth;
4. compute the linear lensing kernel \(\Phi_\gamma+\Psi_\gamma\);
5. identify the smallest parameter region that is simultaneously:
   - locally screened,
   - cosmologically active,
   - JANUS-sign compatible.

### Workstream C — Fold-kernel and brane continuation

1. build a causal parent-mediator fold model;
2. compute the stabilized two-brane tensor-plus-radion response matrix;
3. compare both with the minimal scalar repair of the trimetric branch.

---

# 28. Final verdict of Iteration 6

Iteration 6 is a turning point because it converts two leading JANUS branches from abstract architecture families into explicit calculational models.

The tree trimetric branch now has an exact solvable prototype.  
The SVT branch now has an explicit minimal action.

The overall picture is becoming clearer:

- pure healthy spin-2 constructions naturally retain a same-sign long-range graviton channel;
- opposite-charge scalar mediation is the cleanest mechanism for reproducing the JANUS sign law;
- vector-disformal structure is the cleanest minimal mechanism for addressing lensing in the same framework.

The path forward is no longer a broad search in the dark.  
It is now a controlled comparison between explicit branches.


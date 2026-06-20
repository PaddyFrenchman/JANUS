# JANUS Project — Iteration 8

## Screened opposite-charge mediator and cosmological viability

**Project:** JANUS  
**Iteration:** 8  
**Status:** Completed research checkpoint  
**Date:** 2026-05-30  

**Purpose**

Iteration 7 established two sharp facts:

1. a healthy three-site trimetric tree produces exactly one finite linear cross-repulsion interval, but its universal massless graviton restores cross-sector attraction asymptotically;
2. a massless or cosmologically long-range canonical scalar with opposite sector charges is the smallest clean asymptotic repair, but an unscreened scalar strong enough to reverse the graviton channel fails Solar-System tests.

Iteration 8 turns the word **screening** into equations.

The iteration contains three workstreams:

1. **Screened scalar-vector-tensor branch**
   - choose an explicit inverse-power chameleon model;
   - derive its environmental minimum and mass;
   - derive the thin-shell Solar-System solution;
   - derive a Cassini-safe parameter region;
   - derive galaxy and void unscreening conditions;
   - derive the two-sector force matrix;
   - derive the lensing kernel and tensor/photon cone-alignment condition;
   - identify a new reciprocal-screening defect.

2. **Trimetric cosmology**
   - derive the exact minisuperspace action for a healthy path trigravity model;
   - derive its Friedmann equations and Bianchi branches;
   - define proportional FLRW branches;
   - derive the tensor perturbation action;
   - state tensor ghost, tachyon, gradient, and Higuchi-like stability conditions;
   - compare the massive-mode repulsive window with cosmological scales.

3. **Causal fold kernel**
   - formulate an explicit two-fold parent geometry;
   - use an odd parent mediator to derive the JANUS source matrix;
   - formulate the causal in-in / Schwinger-Keldysh response;
   - compare the fold-kernel, screened SVT, trimetric, and brane routes.

---

# 1. Executive conclusions

## 1.1. Standard chameleon screening is useful, but it is not a complete reciprocal JANUS solution

For a positive-density environment, the standard inverse-power chameleon develops an environmental minimum:

\[
\boxed{
\phi_{\min}(\rho)
\simeq
\left(
\frac{
n\Lambda^{4+n}M_{\rm P}
}{
\beta\rho
}
\right)^{1/(n+1)}.
}
\tag{1.1}
\]

Its effective mass grows with density:

\[
\boxed{
m_{\rm eff}^2(\rho)
\simeq
\frac{
(n+1)\beta\rho
}{
M_{\rm P}\phi_{\min}(\rho)
}.
}
\tag{1.2}
\]

Large visible-sector bodies therefore acquire a thin shell and a suppressed scalar charge.

However, with opposite conformal charges for the two JANUS sectors, the same one-sided inverse-power potential does **not** generically possess a stabilizing minimum in a purely negative-sector environment.

This is a new defect of the simplest reciprocal chameleon implementation.

## 1.2. Cassini-safe visible-sector region

For a screened spherical body, define

\[
\epsilon_c
\equiv
\min\!\left(
1,
3\frac{\Delta R_c}{R_c}
\right),
\tag{1.3}
\]

with

\[
\boxed{
\frac{\Delta R_c}{R_c}
=
\frac{
\phi_\infty-\phi_c
}{
6\beta M_{\rm P}\Phi_c
}.
}
\tag{1.4}
\]

The exterior effective coupling is

\[
\beta_{{\rm eff},c}
=
\beta\epsilon_c.
\tag{1.5}
\]

A Cassini-safe Sun requires, parametrically,

\[
\boxed{
\beta\,\beta_{{\rm eff},\odot}
\lesssim
10^{-5}.
}
\tag{1.6}
\]

Equivalently, for a thin-shelled Sun,

\[
\boxed{
\frac{
\beta
\left|
\phi_{\rm MW}-\phi_\odot
\right|
}{
2M_{\rm P}\Phi_\odot
}
\lesssim
10^{-5}.
}
\tag{1.7}
\]

## 1.3. Environmental unscreening condition

Define

\[
\chi_{\rm env}
\equiv
\frac{
\phi_{\rm env}-\phi_c
}{
2\beta M_{\rm P}
}.
\tag{1.8}
\]

A body is approximately unscreened when

\[
\boxed{
\chi_{\rm env}
\gtrsim
\Phi_c.
}
\tag{1.9}
\]

Lower-density environments increase \(\phi_{\rm env}\), enlarge the scalar range, and can unscreen dwarf galaxies or matter in voids.

## 1.4. Standard generalized chameleons cannot supply universal cosmic-range JANUS repulsion

Under broad assumptions, generalized chameleon, symmetron, and dilaton models have a present-day cosmological Compton wavelength no larger than approximately Mpc scale and do not generate genuine self-acceleration through the conformal factor.

Therefore the standard inverse-power chameleon is best treated as:

- a **local screening module**;
- not the final universal cosmological JANUS mediator.

## 1.5. Trimetric proportional FLRW branches are explicit

For a path trigravity model

\[
g^{(+)}
\longleftrightarrow
g^{(0)}
\longleftrightarrow
g^{(-)},
\tag{1.10}
\]

the minisuperspace potential is linear in the three lapses.  
The Friedmann equations and Bianchi branches can be derived exactly.

On a proportional branch, tensor perturbations reduce to the same weighted graph-Laplacian structure found in Iteration 7, with background-renormalized kinetic scales and edge weights.

## 1.6. Tensor stability conditions

A sufficient tensor-sector stability checklist on a proportional FLRW branch is:

\[
\boxed{
\mathcal M_i^2>0
}
\tag{1.11}
\]

for tensor no-ghost conditions,

\[
\boxed{
\omega_L\ge0,
\qquad
\omega_R\ge0
}
\tag{1.12}
\]

for absence of tensor tachyons in the weighted tree Laplacian, and

\[
\boxed{
c_{T,i}^2>0
}
\tag{1.13}
\]

for tensor gradient stability.

On an exact de Sitter limit, each massive helicity-2 multiplet must also satisfy the Higuchi benchmark

\[
\boxed{
m_a^2\ge2H^2.
}
\tag{1.14}
\]

This is necessary in the de Sitter benchmark, but not sufficient for full FLRW scalar-sector stability.

## 1.7. Explicit causal fold parent

A two-fold geometry can be represented by

\[
\mathfrak M
=
\mathcal M_+
\sqcup
\mathcal M_-,
\tag{1.15}
\]

with an involution exchanging the folds.

A parent scalar odd under fold exchange couples to

\[
J_+-\iota^\ast J_-.
\tag{1.16}
\]

Integrating it out yields the exact JANUS matrix:

\[
\boxed{
Q_{\rm J}
=
\begin{pmatrix}
1&-1\\
-1&1
\end{pmatrix}.
}
\tag{1.17}
\]

A causal effective equation requires a retarded kernel derived through a local parent initial-value problem or an in-in / Schwinger-Keldysh construction.

---

# Part I — Workstream A
# Inverse-power chameleon screening in a dual-sector SVT model

# 2. Model definition

Use the Einstein-scalar-aether prototype introduced in Iteration 7.

The Einstein-frame metric is

\[
g_{\mu\nu}.
\tag{2.1}
\]

The unit timelike aether field is

\[
A^\mu,
\qquad
A_\mu A^\mu=-1.
\tag{2.2}
\]

Photons see the aether-disformal metric

\[
\boxed{
\hat g_{\mu\nu}
=
g_{\mu\nu}
+
B A_\mu A_\nu.
}
\tag{2.3}
\]

The two matter sectors see

\[
\boxed{
\tilde g_{\mu\nu}^{(+)}
=
e^{+2\beta\phi/M_{\rm P}}
\hat g_{\mu\nu},
}
\tag{2.4}
\]

\[
\boxed{
\tilde g_{\mu\nu}^{(-)}
=
e^{-2\beta\phi/M_{\rm P}}
\hat g_{\mu\nu}.
}
\tag{2.5}
\]

Choose the standard inverse-power chameleon potential

\[
\boxed{
V(\phi)
=
\Lambda^4
+
\frac{
\Lambda^{4+n}
}{
\phi^n
},
\qquad
n>0,
\qquad
\phi>0.
}
\tag{2.6}
\]

The scalar-aether-gravity action is

\[
\begin{aligned}
S
={}&
\int d^4x\sqrt{-g}
\Bigg[
\frac{M_{\rm P}^2}{2}R
-
\frac12(\nabla\phi)^2
-
V(\phi)
+
\mathcal L_A
\Bigg]
\\
&+
S_+
\left[
e^{+2\beta\phi/M_{\rm P}}
\hat g_{\mu\nu},
\psi_+
\right]
+
S_-
\left[
e^{-2\beta\phi/M_{\rm P}}
\hat g_{\mu\nu},
\psi_-
\right]
+
S_{\rm EM}
\left[
\hat g_{\mu\nu},
\mathcal A_\mu
\right].
\end{aligned}
\tag{2.7}
\]

The aether Lagrangian \(\mathcal L_A\) is retained from Iteration 7.  
The screening derivation below focuses on the scalar subsector in a weakly curved, slowly varying environment.

---

# 3. Effective potential

For nonrelativistic Einstein-frame densities \(\rho_+\) and \(\rho_-\), the scalar equation takes the form

\[
\boxed{
\square\phi
=
V_{,\phi}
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
\tag{3.1}
\]

This follows from the effective potential

\[
\boxed{
V_{\rm eff}(\phi)
=
V(\phi)
+
\rho_+
e^{+\beta\phi/M_{\rm P}}
+
\rho_-
e^{-\beta\phi/M_{\rm P}}.
}
\tag{3.2}
\]

Its derivative is

\[
\boxed{
V_{{\rm eff},\phi}
=
-\frac{
n\Lambda^{4+n}
}{
\phi^{n+1}
}
+
\frac{\beta}{M_{\rm P}}
\rho_+
e^{+\beta\phi/M_{\rm P}}
-
\frac{\beta}{M_{\rm P}}
\rho_-
e^{-\beta\phi/M_{\rm P}}.
}
\tag{3.3}
\]

---

# 4. Positive-density environmental minimum

In an ordinary visible-sector environment, assume

\[
\rho_+\equiv\rho,
\qquad
\rho_-\simeq0,
\tag{4.1}
\]

and

\[
\left|
\frac{\beta\phi}{M_{\rm P}}
\right|
\ll1.
\tag{4.2}
\]

Then

\[
V_{{\rm eff},\phi}
\simeq
-\frac{
n\Lambda^{4+n}
}{
\phi^{n+1}
}
+
\frac{\beta\rho}{M_{\rm P}}.
\tag{4.3}
\]

The minimum satisfies

\[
V_{{\rm eff},\phi}(\phi_{\min})=0.
\tag{4.4}
\]

Therefore

\[
\boxed{
\phi_{\min}(\rho)
\simeq
\left(
\frac{
n\Lambda^{4+n}M_{\rm P}
}{
\beta\rho
}
\right)^{1/(n+1)}.
}
\tag{4.5}
\]

The environmental mass is

\[
m_{\rm eff}^2
=
V_{{\rm eff},\phi\phi}(\phi_{\min}).
\tag{4.6}
\]

Now

\[
V_{,\phi\phi}
=
\frac{
n(n+1)\Lambda^{4+n}
}{
\phi^{n+2}
}.
\tag{4.7}
\]

Using the minimum condition,

\[
\frac{
n\Lambda^{4+n}
}{
\phi_{\min}^{n+1}
}
=
\frac{
\beta\rho
}{
M_{\rm P}
},
\tag{4.8}
\]

gives

\[
\boxed{
m_{\rm eff}^2(\rho)
\simeq
\frac{
(n+1)\beta\rho
}{
M_{\rm P}\phi_{\min}(\rho)
}
+
\frac{
\beta^2\rho
}{
M_{\rm P}^2
}.
}
\tag{4.9}
\]

The second term is usually subleading in the standard chameleon regime.

Therefore

\[
\boxed{
m_{\rm eff}(\rho)
\propto
\rho^{
\frac{n+2}{2(n+1)}
}.
}
\tag{4.10}
\]

As density increases:

- \(\phi_{\min}\) decreases;
- \(m_{\rm eff}\) increases;
- the force range decreases.

This is the standard chameleon mechanism.

---

# 5. New reciprocal-screening defect

The opposite conformal charges create a nontrivial asymmetry.

Consider a purely negative-sector environment:

\[
\rho_+\simeq0,
\qquad
\rho_->0.
\tag{5.1}
\]

For \(\phi>0\),

\[
V_{{\rm eff},\phi}
=
-\frac{
n\Lambda^{4+n}
}{
\phi^{n+1}
}
-
\frac{
\beta\rho_-
}{
M_{\rm P}
}
e^{-\beta\phi/M_{\rm P}}.
\tag{5.2}
\]

Both terms are negative.

Hence

\[
\boxed{
V_{{\rm eff},\phi}<0
\quad
\text{for all}
\quad
\phi>0.
}
\tag{5.3}
\]

Therefore there is no stationary minimum:

\[
\boxed{
V_{{\rm eff},\phi}=0
\quad
\text{has no solution in a purely negative-sector environment.}
}
\tag{5.4}
\]

## Result

The standard one-sided inverse-power chameleon screens positive-sector environments, but it is not a reciprocal two-sector screening theory.

## Escape routes

A reciprocal JANUS screening architecture requires at least one modification:

1. a two-sided potential whose derivative can balance sources of either sign;
2. two scalar mediators;
3. kinetic screening such as k-mouflage;
4. a symmetron-like branch;
5. a sector-dependent parent geometry;
6. a nonlocal environmental projection.

This result does **not** invalidate visible-sector chameleon screening as a component.  
It rules out the naive claim that the standard inverse-power model solves both folds symmetrically without further work.

---

# 6. Static spherical thin-shell solution

Consider a spherical visible-sector body of radius \(R_c\), mass \(M_c\), density \(\rho_c\), and surface Newtonian potential

\[
\Phi_c
=
\frac{
G_NM_c
}{
R_c
}.
\tag{6.1}
\]

Let

\[
\phi_c
=
\phi_{\min}(\rho_c)
\tag{6.2}
\]

be the interior field value, and

\[
\phi_\infty
=
\phi_{\min}(\rho_\infty)
\tag{6.3}
\]

the ambient value.

The static radial equation is

\[
\frac{1}{r^2}
\frac{d}{dr}
\left(
r^2\frac{d\phi}{dr}
\right)
=
V_{{\rm eff},\phi}.
\tag{6.4}
\]

For a thin-shelled body, the field remains close to \(\phi_c\) throughout most of the interior and varies substantially only inside a shell of thickness \(\Delta R_c\).

The thin-shell parameter is

\[
\boxed{
\frac{
\Delta R_c
}{
R_c
}
=
\frac{
\phi_\infty-\phi_c
}{
6\beta M_{\rm P}\Phi_c
}.
}
\tag{6.5}
\]

Define

\[
\boxed{
\epsilon_c
=
\min\!\left(
1,
3\frac{
\Delta R_c
}{
R_c
}
\right).
}
\tag{6.6}
\]

Then the effective scalar coupling is

\[
\boxed{
\beta_{{\rm eff},c}
=
\beta\epsilon_c.
}
\tag{6.7}
\]

Outside the body,

\[
\boxed{
\phi(r)
\simeq
\phi_\infty
-
\frac{
\beta\epsilon_cM_c
}{
4\pi M_{\rm P}
}
\frac{
e^{-m_\infty(r-R_c)}
}{
r
},
\qquad
r\ge R_c,
}
\tag{6.8}
\]

where

\[
m_\infty
=
m_{\rm eff}(\rho_\infty).
\tag{6.9}
\]

A screened body has

\[
\epsilon_c\ll1.
\tag{6.10}
\]

An unscreened body has

\[
\epsilon_c\simeq1.
\tag{6.11}
\]

---

# 7. Two-sector screened force matrix

Let sector signs be

\[
s_+=+1,
\qquad
s_-=-1.
\tag{7.1}
\]

Let bodies \(a\) and \(b\) have screening factors

\[
\epsilon_a,
\qquad
\epsilon_b.
\tag{7.2}
\]

Their scalar potential energy is

\[
\boxed{
V_{\phi,ab}(r)
=
-
2G_N
\beta^2
s_as_b
\epsilon_a\epsilon_b
\frac{
M_aM_b
}{
r
}
e^{-m_\infty r}.
}
\tag{7.3}
\]

The scalar force contains the Yukawa derivative factor:

\[
\boxed{
F_{\phi,ab}(r)
=
-
2G_N
\beta^2
s_as_b
\epsilon_a\epsilon_b
\frac{
M_aM_b
}{
r^2
}
\left(
1+m_\infty r
\right)
e^{-m_\infty r}.
}
\tag{7.4}
\]

The full force kernel is therefore

\[
\boxed{
\boldsymbol G_{\rm force}(r)
=
G_T
\begin{pmatrix}
1&1\\
1&1
\end{pmatrix}
+
2G_N\beta^2
\left(
1+m_\infty r
\right)
e^{-m_\infty r}
\begin{pmatrix}
\epsilon_+^2
&
-\epsilon_+\epsilon_-
\\
-\epsilon_+\epsilon_-
&
\epsilon_-^2
\end{pmatrix}.
}
\tag{7.5}
\]

## Interpretation

- dense screened visible bodies have a small scalar charge;
- diffuse unscreened bodies feel the full opposite-charge force;
- a massive chameleon produces finite-range repulsion;
- universal asymptotic repulsion still requires a non-decaying opposite-charge channel.

---

# 8. Cassini-safe visible-sector region

For a screened Sun,

\[
\beta_{{\rm eff},\odot}
=
3\beta
\frac{
\Delta R_\odot
}{
R_\odot
}.
\tag{8.1}
\]

The Cassini bound on the post-Newtonian parameter \(\gamma\) requires, parametrically,

\[
\boxed{
\beta\,
\beta_{{\rm eff},\odot}
\lesssim
10^{-5}.
}
\tag{8.2}
\]

Using (6.5),

\[
\beta\,
\beta_{{\rm eff},\odot}
=
\frac{
\beta
\left(
\phi_{\rm MW}-\phi_\odot
\right)
}{
2M_{\rm P}\Phi_\odot
}.
\tag{8.3}
\]

Therefore the Cassini-safe region is

\[
\boxed{
\frac{
\beta
\left|
\phi_{\rm MW}-\phi_\odot
\right|
}{
2M_{\rm P}\Phi_\odot
}
\lesssim
10^{-5}.
}
\tag{8.4}
\]

Define

\[
\chi_{\rm env}
\equiv
\frac{
\phi_{\rm env}-\phi_c
}{
2\beta M_{\rm P}
}.
\tag{8.5}
\]

Then

\[
\epsilon_c
\simeq
\min\!\left(
1,
\frac{
\chi_{\rm env}
}{
\Phi_c
}
\right).
\tag{8.6}
\]

The solar Cassini condition becomes

\[
\boxed{
\beta^2
\frac{
\chi_{\rm MW}
}{
\Phi_\odot
}
\lesssim
10^{-5}.
}
\tag{8.7}
\]

This is the required local-screening inequality.

---

# 9. Galaxy and void unscreening

For the inverse-power model,

\[
\phi_{\min}(\rho)
\propto
\rho^{-1/(n+1)}.
\tag{9.1}
\]

Hence

\[
\boxed{
\frac{
\chi_{\rm void}
}{
\chi_{\rm MW}
}
\simeq
\left(
\frac{
\rho_{\rm MW}
}{
\rho_{\rm void}
}
\right)^{1/(n+1)}.
}
\tag{9.2}
\]

A body becomes unscreened when

\[
\boxed{
\chi_{\rm env}
\gtrsim
\Phi_{\rm body}.
}
\tag{9.3}
\]

The scalar must also be sufficiently long-ranged across the relevant structure:

\[
\boxed{
m_{\rm eff}^{-1}(\rho_{\rm env})
\gtrsim
L_{\rm structure}.
}
\tag{9.4}
\]

Therefore a Cassini-safe but void-active region requires simultaneously

\[
\boxed{
\beta^2
\frac{
\chi_{\rm MW}
}{
\Phi_\odot
}
\lesssim
10^{-5},
}
\tag{9.5}
\]

and

\[
\boxed{
\chi_{\rm void}
\gtrsim
\Phi_{\rm dwarf}
\quad
\text{or}
\quad
\Phi_{\rm void\ tracer},
}
\tag{9.6}
\]

plus

\[
\boxed{
m_{\rm eff}^{-1}(\rho_{\rm void})
\gtrsim
L_{\rm void}.
}
\tag{9.7}
\]

Using (9.2), one obtains the coexistence condition

\[
\boxed{
\left(
\frac{
\rho_{\rm MW}
}{
\rho_{\rm void}
}
\right)^{1/(n+1)}
\gtrsim
\frac{
\beta^2\Phi_{\rm dwarf}
}{
10^{-5}\Phi_\odot
}.
}
\tag{9.8}
\]

Equation (9.8) is not a completed phenomenological fit.  
It is a clean parameter-space gate.

---

# 10. Generalized-chameleon cosmological no-go boundary

The standard chameleon branch encounters an important theorem-level limit.

Under broad assumptions applying to generalized chameleon, symmetron, and dilaton theories:

1. the scalar Compton wavelength at the present cosmic mean density is at most approximately Mpc scale;
2. the conformal factor relating Jordan- and Einstein-frame scale factors remains essentially constant over the last Hubble time;
3. the mechanism cannot generate genuine self-acceleration through modified gravity alone;
4. linear-scale growth modifications are negligible.

## Consequence for JANUS

A standard inverse-power chameleon can be an effective **local screening module**.

It cannot, under those assumptions, act as the universal cosmological-range opposite-charge mediator required to sustain JANUS repulsion on arbitrarily large scales.

## Escape routes

The JANUS programme must therefore test at least one broader screening architecture:

- k-mouflage;
- Vainshtein-like derivative screening;
- a two-sided scalar potential;
- multi-scalar mediation;
- a fold-projected nonlocal mediator;
- a higher-dimensional parent mode;
- an aether-assisted scale-dependent channel.

---

# 11. Lensing kernel

The visible matter metric is

\[
\tilde g^{(+)}_{\mu\nu}
=
e^{2\beta\phi/M_{\rm P}}
\hat g_{\mu\nu}.
\tag{11.1}
\]

Write the weak-field aether-disformal metric as

\[
d\hat s^2
=
-
\left(
1+2\Psi_E+2\delta\Psi_A
\right)dt^2
+
a^2
\left(
1-2\Phi_E
\right)
d\mathbf x^2.
\tag{11.2}
\]

To first order, the visible-sector potentials are

\[
\Psi_+
=
\Psi_E
+
\delta\Psi_A
+
\frac{
\beta\delta\phi
}{
M_{\rm P}
},
\tag{11.3}
\]

\[
\Phi_+
=
\Phi_E
-
\frac{
\beta\delta\phi
}{
M_{\rm P}
}.
\tag{11.4}
\]

Therefore

\[
\boxed{
\Phi_+
+
\Psi_+
=
\Phi_E+\Psi_E+\delta\Psi_A.
}
\tag{11.5}
\]

The conformal scalar cancels out of the lensing combination.

Photons see

\[
\hat g_{\mu\nu},
\tag{11.6}
\]

so their lensing kernel is

\[
\boxed{
\Phi_\gamma+\Psi_\gamma
=
\Phi_E+\Psi_E+\delta\Psi_A^{(\gamma)}.
}
\tag{11.7}
\]

## Result

The scalar controls massive-body force signs.

The aether-disformal sector must control any additional lensing effect.

---

# 12. Tensor/photon cone alignment

For the aether benchmark,

\[
c_T^2
=
\frac{
1
}{
1-c_{13}
}.
\tag{12.1}
\]

On a flat background with

\[
A_\mu=(-1,0,0,0),
\tag{12.2}
\]

the photon metric gives

\[
c_\gamma^2=1-B.
\tag{12.3}
\]

GW170817 and GRB 170817A imply

\[
\left|
\frac{
c_T-c_\gamma
}{
c_\gamma
}
\right|
\lesssim
10^{-15}.
\tag{12.4}
\]

Hence

\[
\boxed{
(1-c_{13})(1-B)
=
1
+
O(10^{-15}).
}
\tag{12.5}
\]

For small coefficients,

\[
\boxed{
B
=
-c_{13}
+
O(c_{13}^2,10^{-15}).
}
\tag{12.6}
\]

The aether-disformal sector may still affect quasistatic lensing potentials.

It cannot introduce an unconstrained present-day shift in the photon propagation cone.

---

# 13. Workstream A verdict

| Item | Result |
|---|---|
| Screening model | Inverse-power chameleon |
| Visible-sector minimum | Exists |
| Visible-sector mass growth with density | Derived |
| Solar thin shell | Derived |
| Cassini-safe region | Eq. (8.4) or (8.7) |
| Void unscreening gate | Eqs. (9.3)–(9.8) |
| Reciprocal negative-sector minimum | **Absent** in the naive one-field inverse-power model |
| Lensing | Scalar conformal piece cancels; vector-disformal channel required |
| Cosmic-range role | Standard generalized chameleon limited to nonlinear / Mpc-scale impact under broad assumptions |
| Verdict | Useful local screening module, not a finished JANUS completion |

---

# Part II — Workstream B
# Proportional FLRW branches and tensor perturbations in path trigravity

# 14. Path-trigravity action

Consider three metrics:

\[
g^{(+)}_{\mu\nu},
\qquad
g^{(0)}_{\mu\nu},
\qquad
g^{(-)}_{\mu\nu}.
\tag{14.1}
\]

The healthy interaction graph is the path

\[
g^{(+)}
\longleftrightarrow
g^{(0)}
\longleftrightarrow
g^{(-)}.
\tag{14.2}
\]

The action is

\[
\begin{aligned}
S_{\rm tri}
={}&
\sum_{i\in\{+,0,-\}}
\frac{
M_i^2
}{
2
}
\int d^4x
\sqrt{-g_i}
R(g_i)
\\
&-
m_L^2\mathcal M_L^2
\int d^4x
\sqrt{-g_+}
\sum_{n=0}^4
\beta_{L,n}
e_n
\left(
\sqrt{
g_+^{-1}g_0
}
\right)
\\
&-
m_R^2\mathcal M_R^2
\int d^4x
\sqrt{-g_0}
\sum_{n=0}^4
\beta_{R,n}
e_n
\left(
\sqrt{
g_0^{-1}g_-
}
\right)
\\
&+
S_+[g_+,\psi_+]
+
S_0[g_0,\psi_0]
+
S_-[g_-,\psi_-].
\end{aligned}
\tag{14.3}
\]

The central matter sector may be absent:

\[
S_0=0.
\tag{14.4}
\]

It is retained in the equations to keep the derivation general.

---

# 15. FLRW ansatz

Use flat FLRW metrics:

\[
ds_i^2
=
-N_i^2(t)\,dt^2
+
a_i^2(t)\,d\mathbf x^2.
\tag{15.1}
\]

Define

\[
H_i
=
\frac{
\dot a_i
}{
N_i a_i
}.
\tag{15.2}
\]

Define the edge ratios

\[
r_L
=
\frac{
a_0
}{
a_+
},
\tag{15.3}
\]

\[
r_R
=
\frac{
a_-
}{
a_0
}.
\tag{15.4}
\]

For each edge \(e\in\{L,R\}\), define

\[
\boxed{
U_e(r)
=
\beta_{e,0}
+
3\beta_{e,1}r
+
3\beta_{e,2}r^2
+
\beta_{e,3}r^3,
}
\tag{15.5}
\]

and

\[
\boxed{
V_e(r)
=
\beta_{e,1}
+
3\beta_{e,2}r
+
3\beta_{e,3}r^2
+
\beta_{e,4}r^3.
}
\tag{15.6}
\]

---

# 16. Exact minisuperspace potential

For one edge oriented from \(s\) to \(t\),

\[
\sqrt{
g_s^{-1}g_t
}
=
\operatorname{diag}
\left(
\frac{
N_t
}{
N_s
},
r,r,r
\right).
\tag{16.1}
\]

The elementary symmetric polynomials imply

\[
\boxed{
N_s a_s^3
\sum_{n=0}^4
\beta_n
e_n
\left(
\sqrt{
g_s^{-1}g_t
}
\right)
=
a_s^3
\left[
N_sU(r)
+
N_tV(r)
\right].
}
\tag{16.2}
\]

Thus the path-trigravity minisuperspace action is linear in the lapses:

\[
\begin{aligned}
S_{\rm mini}
=
\int dt
\Bigg[
&
-\sum_i
\frac{
3M_i^2a_i\dot a_i^2
}{
N_i
}
\\
&
-
m_L^2\mathcal M_L^2
a_+^3
\left[
N_+U_L(r_L)
+
N_0V_L(r_L)
\right]
\\
&
-
m_R^2\mathcal M_R^2
a_0^3
\left[
N_0U_R(r_R)
+
N_-V_R(r_R)
\right]
+
S_{\rm matter,mini}
\Bigg].
\end{aligned}
\tag{16.3}
\]

The lapse linearity is the minisuperspace shadow of the ghost-free pairwise interaction structure.

---

# 17. Friedmann equations

Variation with respect to \(N_+\), \(N_0\), and \(N_-\) gives

\[
\boxed{
3M_+^2H_+^2
=
\rho_+
+
m_L^2\mathcal M_L^2
U_L(r_L),
}
\tag{17.1}
\]

\[
\boxed{
3M_0^2H_0^2
=
\rho_0
+
m_L^2\mathcal M_L^2
r_L^{-3}
V_L(r_L)
+
m_R^2\mathcal M_R^2
U_R(r_R),
}
\tag{17.2}
\]

\[
\boxed{
3M_-^2H_-^2
=
\rho_-
+
m_R^2\mathcal M_R^2
r_R^{-3}
V_R(r_R).
}
\tag{17.3}
\]

These equations are exact for the homogeneous flat ansatz.

---

# 18. Bianchi branches

The interaction-sector Bianchi constraints factorize edge by edge.

For the left edge:

\[
\boxed{
\left(
\beta_{L,1}
+
2\beta_{L,2}r_L
+
\beta_{L,3}r_L^2
\right)
\left(
N_0\dot a_+
-
N_+\dot a_0
\right)
=
0.
}
\tag{18.1}
\]

For the right edge:

\[
\boxed{
\left(
\beta_{R,1}
+
2\beta_{R,2}r_R
+
\beta_{R,3}r_R^2
\right)
\left(
N_-\dot a_0
-
N_0\dot a_-
\right)
=
0.
}
\tag{18.2}
\]

Each edge therefore has two branches.

## Algebraic branch

\[
\beta_{e,1}
+
2\beta_{e,2}r_e
+
\beta_{e,3}r_e^2
=
0.
\tag{18.3}
\]

## Dynamical branch

\[
N_t\dot a_s
-
N_s\dot a_t
=
0.
\tag{18.4}
\]

The proportional FLRW branch lies inside the dynamical branch.

---

# 19. Proportional FLRW branch

Set

\[
a_0
=
c_La_+,
\tag{19.1}
\]

\[
a_-
=
c_Ra_0
=
c_Lc_Ra_+,
\tag{19.2}
\]

and

\[
N_0
=
c_LN_+,
\tag{19.3}
\]

\[
N_-
=
c_RN_0
=
c_Lc_RN_+.
\tag{19.4}
\]

Then

\[
r_L=c_L,
\qquad
r_R=c_R.
\tag{19.5}
\]

This solves the dynamical Bianchi constraints.

Define

\[
\Lambda_+
=
m_L^2\mathcal M_L^2
U_L(c_L),
\tag{19.6}
\]

\[
\Lambda_0
=
m_L^2\mathcal M_L^2
c_L^{-3}
V_L(c_L)
+
m_R^2\mathcal M_R^2
U_R(c_R),
\tag{19.7}
\]

\[
\Lambda_-
=
m_R^2\mathcal M_R^2
c_R^{-3}
V_R(c_R).
\tag{19.8}
\]

The three Friedmann equations are compatible when

\[
\boxed{
\frac{
\rho_+
+
\Lambda_+
}{
M_+^2
}
=
c_L^2
\frac{
\rho_0+\Lambda_0
}{
M_0^2
}
=
(c_Lc_R)^2
\frac{
\rho_-+\Lambda_-
}{
M_-^2
}.
}
\tag{19.9}
\]

## Important qualification

An exact proportional branch with constant \(c_L,c_R\) is automatic in vacuum or when the matter densities satisfy the matching relation (19.9).

For generic independently evolving matter sectors, the ratios \(r_L,r_R\) evolve and the complete dynamical system must be solved.

---

# 20. Tensor perturbation action

Write

\[
g^{(i)}_{ab}
=
a_i^2(t)
\left[
\delta_{ab}
+
h^{(i)}_{ab}
\right],
\tag{20.1}
\]

where

\[
\partial_ah^{(i)}_{ab}=0,
\qquad
h^{(i)}_{aa}=0.
\tag{20.2}
\]

On a proportional background, define

\[
c_+=1,
\qquad
c_0=c_L,
\qquad
c_-=c_Lc_R.
\tag{20.3}
\]

The effective tensor kinetic scales are

\[
\boxed{
\mathcal M_i^2
=
M_i^2c_i^2.
}
\tag{20.4}
\]

The quadratic tensor action has the form

\[
\boxed{
\begin{aligned}
S_T^{(2)}
=
\frac18
\int dt\,d^3x\,a_+^3
\Bigg[
&
\sum_i
\mathcal M_i^2
\left(
\dot h_i^2
-
\frac{
(\nabla h_i)^2
}{
a_+^2
}
\right)
\\
&
-
\omega_L
(h_+-h_0)^2
-
\omega_R
(h_0-h_-)^2
\Bigg].
\end{aligned}
}
\tag{20.5}
\]

The background-dependent edge weights \(\omega_L,\omega_R\) are the coefficients obtained by the second variation of the two Hassan-Rosen edge potentials.

For each edge, they are proportional to the familiar combination

\[
\boxed{
r_e
\left(
\beta_{e,1}
+
2\beta_{e,2}r_e
+
\beta_{e,3}r_e^2
\right),
}
\tag{20.6}
\]

times positive normalization factors.

---

# 21. Tensor stability conditions

## 21.1. Tensor no-ghost condition

The kinetic matrix is diagonal:

\[
\mathsf K_T
=
\operatorname{diag}
\left(
\mathcal M_+^2,
\mathcal M_0^2,
\mathcal M_-^2
\right).
\tag{21.1}
\]

A sufficient no-ghost condition is

\[
\boxed{
\mathcal M_+^2>0,
\qquad
\mathcal M_0^2>0,
\qquad
\mathcal M_-^2>0.
}
\tag{21.2}
\]

## 21.2. Tensor gradient stability

The Einstein-Hilbert gradient terms have the same sign as the kinetic terms.

On a common proportional cone,

\[
\boxed{
c_{T,i}^2=1
}
\tag{21.3}
\]

for the pure tensor modes before any nonminimal photon-metric effects are introduced.

Thus tensor gradient stability follows from (21.2).

## 21.3. Tensor tachyon condition

Canonicalize the tensor fields with the effective scales \(\mathcal M_i\).

The mass matrix is again a weighted graph Laplacian.

A sufficient condition for nonnegative tensor mass-squared eigenvalues is

\[
\boxed{
\omega_L\ge0,
\qquad
\omega_R\ge0.
}
\tag{21.4}
\]

One eigenvalue is zero and two are nonnegative.

## 21.4. Higuchi benchmark

On exact de Sitter space, a free massive spin-2 multiplet develops a helicity-0 negative-norm state when

\[
0<m^2<2H^2.
\tag{21.5}
\]

Therefore each massive tensor eigenvalue should satisfy the de Sitter benchmark

\[
\boxed{
m_a^2\ge2H^2.
}
\tag{21.6}
\]

## Qualification

The full path-trigravity FLRW problem includes scalar and vector perturbations.

The de Sitter Higuchi bound is a necessary benchmark, not a complete proof of stability on an evolving FLRW background.

A full scalar kinetic Hessian and gradient matrix remain mandatory.

---

# 22. Repulsive-window scale versus cosmology

Iteration 7 proved that the lighter massive mode controls the cross-sector transition scale:

\[
\frac{
\ln\zeta
}{
m_-
}
<
r_c
<
\frac{1}{m_-}
\ln\!\left(
\zeta
\frac{
\lambda_+
}{
\Delta
}
\right).
\tag{22.1}
\]

On a quasi-de Sitter proportional branch, impose the benchmark

\[
m_-^2\gtrsim2H^2.
\tag{22.2}
\]

Then

\[
\boxed{
m_-^{-1}
\lesssim
\frac{
H^{-1}
}{
\sqrt2
}.
}
\tag{22.3}
\]

Therefore the massive-spin-2 repulsive interval is naturally sub-Hubble unless a near-degenerate spectrum produces a logarithmic enhancement through

\[
\frac{
\lambda_+
}{
\Delta
}.
\tag{22.4}
\]

## Interpretation

- a cosmological-scale repulsive interval requires \(m_-\) near the Hubble scale;
- a locally short-range interval requires larger \(m_-\);
- the visible-sector Yukawa corrections and Vainshtein region must be checked;
- near degeneracy may broaden the interval but can introduce strong-coupling concerns.

The trimetric branch remains a finite-range architecture.

It does not remove the asymptotic attraction theorem.

---

# 23. Workstream B verdict

| Item | Result |
|---|---|
| Healthy graph | Path, not cycle |
| Exact FLRW minisuperspace action | Derived |
| Friedmann equations | Derived |
| Bianchi branches | Derived |
| Proportional branch | Defined with algebraic matching condition |
| Tensor action | Derived in graph-Laplacian form |
| Tensor ghost-free condition | Positive effective kinetic scales |
| Tensor tachyon-free condition | Nonnegative edge weights |
| Gradient condition | Positive EH kinetic scales on common cone |
| Higuchi benchmark | \(m_a^2\ge2H^2\) on de Sitter |
| Remaining gap | Full scalar and vector perturbation Hessians |
| Verdict | Viable benchmark branch requiring perturbative completion |

---

# Part III — Workstream C
# Explicit two-fold parent geometry and causal in-in kernel

# 24. Two-fold geometry

Let the total space be the disjoint union

\[
\boxed{
\mathfrak M
=
\mathcal M_+
\sqcup
\mathcal M_-.
}
\tag{24.1}
\]

Introduce an involution

\[
\boxed{
\iota:
\mathcal M_+
\leftrightarrow
\mathcal M_-,
\qquad
\iota^2=\operatorname{id}.
}
\tag{24.2}
\]

Choose \(\mathcal M_+\) as a reference sheet.  
Pull negative-sector sources back through \(\iota\):

\[
\iota^\ast J_-.
\tag{24.3}
\]

Define the fold-odd current

\[
\boxed{
\mathcal J
=
J_+
-
\iota^\ast J_-.
}
\tag{24.4}
\]

---

# 25. Fold-odd parent mediator

Introduce a parent scalar \(\Xi\) odd under fold exchange.

On the reference sheet, take

\[
\boxed{
S_\Xi
=
-\frac12
\int_{\mathcal M_+}
d^4x\sqrt{-q}
\left[
q^{\mu\nu}
\nabla_\mu\Xi
\nabla_\nu\Xi
+
m_\Xi^2\Xi^2
\right]
+
g_\Xi
\int_{\mathcal M_+}
d^4x\sqrt{-q}
\,
\Xi\mathcal J.
}
\tag{25.1}
\]

The parent metric

\[
q_{\mu\nu}
\tag{25.2}
\]

must be declared.

It may be:

- the visible metric;
- a separate mediator metric;
- a bulk-induced metric;
- a composite metric.

The field equation is

\[
\boxed{
\left(
\square_q-m_\Xi^2
\right)\Xi
=
-g_\Xi
\left(
J_+
-
\iota^\ast J_-
\right).
}
\tag{25.3}
\]

---

# 26. Static fold kernel

The static Green function is

\[
G_\Xi(r)
=
\frac{
e^{-m_\Xi r}
}{
4\pi r
}.
\tag{26.1}
\]

Integrating out \(\Xi\) gives

\[
\boxed{
S_{\rm eff}
=
-\frac{
g_\Xi^2
}{
2
}
\left\langle
J_+-\iota^\ast J_-,
\left(
-\square_q+m_\Xi^2
\right)^{-1}
\left(
J_+-\iota^\ast J_-
\right)
\right\rangle.
}
\tag{26.2}
\]

The source-space matrix is

\[
\boxed{
Q_{\rm fold}
=
\begin{pmatrix}
1&-1\\
-1&1
\end{pmatrix}.
}
\tag{26.3}
\]

The static response is

\[
\boxed{
\boldsymbol{\mathcal G}_{\rm fold}(r)
=
g_\Xi^2
G_\Xi(r)
Q_{\rm fold}.
}
\tag{26.4}
\]

For

\[
m_\Xi=0,
\tag{26.5}
\]

the interaction is long-ranged.

---

# 27. Why a naive retarded action fails

Suppose one tries to insert a retarded Green function directly into an ordinary nonlocal action.

Variation symmetrizes the kernel:

\[
G_{\rm ret}(x,y)
\longrightarrow
G_{\rm ret}(x,y)
+
G_{\rm ret}(y,x).
\tag{27.1}
\]

The second term includes advanced support.

Therefore an ordinary single-copy action with a naively inserted retarded kernel does not directly generate causal equations.

This is not a cosmetic issue.

It is the central causal gate for a fundamental fold kernel.

---

# 28. In-in / Schwinger-Keldysh formulation

Introduce a closed-time-path doubling:

\[
\Xi_1,
\qquad
\Xi_2,
\tag{28.1}
\]

and source histories

\[
\mathcal J_1,
\qquad
\mathcal J_2.
\tag{28.2}
\]

After integrating out the parent field, the influence action has the schematic form

\[
\boxed{
S_{\rm IF}
=
-\frac{
g_\Xi^2
}{
2
}
\int d^4x\,d^4y\,
\mathcal J_a(x)
G_{\rm CTP}^{ab}(x,y)
\mathcal J_b(y).
}
\tag{28.3}
\]

Taking the physical limit

\[
\mathcal J_1=\mathcal J_2=\mathcal J
\tag{28.4}
\]

after variation yields the retarded mean-field response

\[
\boxed{
\Xi_{\rm cl}(x)
=
-g_\Xi
\int d^4y\sqrt{-q(y)}
\,
G_{\rm ret}(x,y)
\left[
J_+(y)
-
\iota^\ast J_-(y)
\right].
}
\tag{28.5}
\]

The causal fold response is therefore

\[
\boxed{
\boldsymbol{\mathcal G}_{\rm fold}^{\rm causal}(x,y)
=
g_\Xi^2
G_{\rm ret}(x,y)
Q_{\rm fold}.
}
\tag{28.6}
\]

## Result

A causal JANUS fold kernel can be derived from a local parent theory.

The retarded prescription belongs to the initial-value problem or the in-in effective theory, not to a casually hand-written symmetric action.

---

# 29. Fold-kernel screening problem

The fold-odd parent mediator solves the sign-law problem elegantly.

It does not automatically solve the local-gravity problem.

If \(\Xi\) is massless and couples with gravitational strength to visible matter, it acts as a long-range fifth force.

Therefore the parent theory still requires at least one of:

1. chameleon-like screening;
2. kinetic screening;
3. environmental projection;
4. weak visible coupling plus stronger hidden coupling;
5. composite-metric routing;
6. bulk localization;
7. nonlocal suppression in dense regions.

The fold-kernel branch and the SVT branch are not rivals at this point.

They can be combined:

> A fold-odd parent mediator may itself possess a nonlinear screening sector.

---

# 30. Comparison of the leading routes

| Route | Sign law | Long range | Local screening | Lensing | Main obstruction |
|---|---|---|---|---|---|
| Pure trimetric tree | Finite-range cross repulsion | No, asymptotic attraction returns | Vainshtein analysis required | Photon metric dependent | Universal massless graviton |
| Standard inverse-power chameleon SVT | Opposite-charge force | Finite or environment dependent | Yes in positive-density environments | Vector-disformal channel required | Reciprocal-screening defect and Mpc-scale no-go boundary |
| Fold-odd parent scalar | Exact JANUS matrix | Yes if massless | Must be added | Must be declared | Fifth-force constraints and causal implementation |
| Two-brane radion route | Opposite-charge radion possible | Only if radion is massless or ultralight | Must be added | Brane localization dependent | Tensor zero mode and local scalar constraints |
| Metric-affine extension | Additional mediator channels possible | Unknown | Unknown | Metric choice dependent | Full spectrum not yet derived |

---

# 31. Registry updates

## B1/B9/B10 — Screened scalar-vector-tensor branch

| Field | Updated record |
|---|---|
| Screening prototype | Inverse-power chameleon |
| Visible-sector thin shell | Derived |
| Cassini-safe region | Derived |
| Void unscreening gate | Derived |
| New defect | No pure negative-sector minimum for the naive one-field inverse-power potential |
| Generalized-chameleon limit | Present cosmic range no larger than approximately Mpc under broad assumptions |
| Verdict | Retained as local screening module, not a final reciprocal mediator |

## A6 — Path trigravity cosmology

| Field | Updated record |
|---|---|
| FLRW minisuperspace action | Derived |
| Friedmann equations | Derived |
| Bianchi branches | Derived |
| Proportional branch | Derived |
| Tensor perturbation structure | Derived |
| Stability checklist | Tensor ghost, tachyon, gradient, and de Sitter Higuchi benchmark stated |
| Remaining work | Full scalar/vector perturbations and Vainshtein analysis |

## D5/F1 — Causal fold kernel

| Field | Updated record |
|---|---|
| Parent geometry | Two folds with involution |
| Parent mediator | Fold-odd scalar |
| Static matrix | Exact JANUS matrix |
| Causal formalism | In-in / Schwinger-Keldysh response |
| Remaining work | Nonlinear screening, photon metric, cosmology |

---

# 32. Iteration 9 work package

## Iteration 9 — Reciprocal screening beyond the standard chameleon

The standard one-field inverse-power chameleon is now classified as a visible-sector screening module rather than a complete reciprocal JANUS mediator.

Iteration 9 should compare broader screening mechanisms.

### Workstream A — Two-sided and kinetic screening

Construct and compare:

1. a two-sided scalar potential capable of stabilizing both source signs;
2. k-mouflage kinetic screening;
3. a symmetron-like branch;
4. a two-scalar reciprocal model.

For each branch:

- derive environmental extrema;
- derive stability;
- derive thin-shell or kinetic-suppression factors;
- derive local constraints;
- derive the two-sector force matrix;
- determine whether a cosmological-range channel survives.

### Workstream B — Trimetric scalar perturbations

For proportional path trigravity:

1. derive scalar perturbation variables;
2. integrate out lapse and shift perturbations;
3. compute the scalar kinetic Hessian;
4. state Higuchi-like conditions beyond the de Sitter benchmark;
5. compute scalar gradient eigenvalues;
6. derive the Vainshtein radius of the visible-sector branch.

### Workstream C — Screened fold-odd parent

Promote the fold-odd parent scalar to a nonlinear screened mediator.

Derive:

1. local screened equation;
2. causal in-in kernel around the screened background;
3. Solar-System suppression;
4. cosmological response;
5. photon metric and lensing.

---

# 33. Primary-source bibliography

## Chameleon mechanism

Justin Khoury and Amanda Weltman,  
*Chameleon Cosmology*,  
Phys. Rev. D 69, 044026 (2004).  
<https://arxiv.org/abs/astro-ph/0309411>

## Generalized chameleon no-go theorems

Junpu Wang, Lam Hui, and Justin Khoury,  
*No-Go Theorems for Generalized Chameleon Field Theories*,  
Phys. Rev. Lett. 109, 241301 (2012).  
<https://arxiv.org/abs/1208.4612>

## Screened modified-gravity lectures

Philippe Brax,  
*Lectures on Screened Modified Gravity*.  
<https://arxiv.org/abs/1211.5237>

## Trigravity cosmology

Marvin Lüben, Yashar Akrami, Luca Amendola, and Adam R. Solomon,  
*Aller guten Dinge sind drei: Cosmology with three interacting spin-2 fields*.  
<https://arxiv.org/abs/1604.04285>

## Cycles in multigravity

James H. C. Scargill, Johannes Noller, and Pedro G. Ferreira,  
*Cycles of interactions in multi-gravity theories*.  
<https://arxiv.org/abs/1410.7774>

## Bimetric cosmological stability benchmark

Frank Könnig, Aashay Patil, and Luca Amendola,  
*Viable cosmological solutions in massive bimetric gravity*.  
<https://arxiv.org/abs/1312.3208>

## Higuchi bound

Atsushi Higuchi,  
*Forbidden Mass Range for Spin-2 Field Theory in de Sitter Space-time*,  
Nucl. Phys. B 282, 397–436 (1987).  
<https://ui.adsabs.harvard.edu/abs/1987NuPhB.282..397H>

## GW170817 / GRB 170817A

B. P. Abbott et al.,  
*Gravitational Waves and Gamma-rays from a Binary Neutron Star Merger: GW170817 and GRB 170817A*.  
<https://arxiv.org/abs/1710.05834>

## MICROSCOPE final WEP result

Pierre Touboul et al.,  
*MICROSCOPE Mission: Final Results of the Test of the Equivalence Principle*.  
<https://arxiv.org/abs/2209.15487>

## Cassini PPN result

Bruno Bertotti, Luciano Iess, and Paolo Tortora,  
*A test of general relativity using radio links with the Cassini spacecraft*,  
Nature 425, 374–376 (2003).  
<https://ui.adsabs.harvard.edu/abs/2003Natur.425..374B>

## Causal nonlocal effective equations

Andrei O. Barvinsky,  
*Serendipitous discoveries in nonlocal gravity theory*.  
<https://arxiv.org/abs/1112.4340>

---

# 34. Final assessment

Iteration 8 closes the first screening loop.

The standard inverse-power chameleon successfully demonstrates how a strong scalar coupling can hide inside the Solar System through the thin-shell mechanism.

But it does not solve JANUS by itself.

Three reasons are now explicit:

1. its simplest opposite-charge implementation is not reciprocally stabilized in a purely negative-sector environment;
2. its scalar force is environment-dependent and generally finite-ranged;
3. broad no-go theorems restrict standard generalized chameleon effects to nonlinear and approximately Mpc scales at the present cosmic density.

The trimetric route is also clearer:

- its FLRW background equations are explicit;
- its healthy path graph is mandatory;
- its tensor-sector stability conditions are explicit;
- its massive modes can support finite-range repulsion;
- its massless mode preserves asymptotic attraction.

The fold-kernel route remains especially clean conceptually:

- an odd parent mediator produces the exact JANUS matrix;
- a local parent theory gives a causal retarded response through the in-in formalism;
- screening and lensing still need explicit implementation.

The next step is not to abandon screening.

It is to move beyond the one-sided inverse-power chameleon and audit reciprocal nonlinear mechanisms.

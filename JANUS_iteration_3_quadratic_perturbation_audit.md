# JANUS Project — Iteration 3

## Quadratic perturbation audit: literal Janus kinetic signs, healthy bimetric control model, and scalar-mediated escape route

**Project:** JANUS  
**Iteration:** 3  
**Status:** Completed research checkpoint  
**Date:** 2026-05-30  
**Purpose:** Audit the quadratic spin-2 sector of the literal 2024 Janus action, derive the static weak-field cross-sector potential of a healthy Hassan-Rosen benchmark, and test whether an opposite-charge scalar mediator can reproduce the Janus Newtonian sign law without introducing a kinetic ghost.

---

# 1. Scope

Iteration 1 proved that the Bianchi identities do not uniquely construct the missing Janus interaction tensors.

Iteration 2 classified candidate covariant action families and identified a conditional kinetic-sign obstruction when the two Einstein-Hilbert terms have opposite physical signs.

Iteration 3 now turns that conditional statement into an explicit perturbative audit.

Three branches are treated separately.

| Branch | Question |
|---|---|
| **A — Literal 2024 Janus kinetic sector** | Does the sign choice \(\kappa=-1\) force a transverse-traceless ghost? |
| **B — Healthy Hassan-Rosen benchmark** | What static cross-sector force arises when both spin-2 kinetic terms have the healthy sign? |
| **C — Canonical scalar mediator** | Can the desired Janus Newtonian attraction-repulsion matrix be reproduced without a ghost, and what new liabilities appear? |

The analysis separates:

- theorem-level results;
- conditional results;
- unresolved specification defects;
- model-dependent observational requirements.

---

# 2. Source-level starting point: the 2024 Janus action

The 2024 EPJ C paper uses the Minkowski signature:

\[
\eta_{\mu\nu}
=
\operatorname{diag}(1,-1,-1,-1).
\tag{2.1}
\]

Its two-layer action is:

\[
\begin{aligned}
A
={}&
\int_{\mathscr E}
\left(
\frac{1}{2\chi}R
+
S
+
\mathcal S
\right)
\sqrt{|g|}\,d^4x
\\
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
\tag{2.2}
\]

The paper states that:

\[
\kappa=-1
\tag{2.3}
\]

must be chosen to obtain the desired interaction laws in the Newtonian approximation.

The same paper also displays:

\[
\chi
=
-\frac{8\pi G}{c^2}
=
1.856\times10^{-27}\ {\rm cm\,g^{-1}}.
\tag{2.4}
\]

Equation (2.4) contains an explicit sign ambiguity if \(G>0\): the expression on the left is negative while the displayed numerical value on the right is positive.

The paper describes \(\chi\) and \(\bar\chi\) as the Einstein gravitational constants for the two entities, but it does not assign a numerical value or an unambiguous physical sign to \(\bar\chi\) in the action section.

This matters because a propagating ghost is determined by the signs of the kinetic coefficients, not by the symbol \(\kappa\) in isolation.

---

# 3. Branch A — Literal Janus transverse-traceless kinetic audit

## 3.1. Assumptions

The audit begins with the weakest assumptions sufficient to test the tensor kinetic sector.

Assume:

1. both metrics are dynamical;
2. both metrics use the same curvature-sign convention;
3. the background is sufficiently smooth that a local high-frequency expansion exists;
4. the two metrics are expanded around a common local inertial background;
5. the interaction action contains no higher-time-derivative term capable of altering the principal kinetic symbol;
6. any algebraic interaction potential contributes mass or mixing terms but no new principal time derivatives.

The local expansions are:

\[
g_{\mu\nu}
=
\eta_{\mu\nu}
+
h_{\mu\nu},
\tag{3.1}
\]

\[
\bar g_{\mu\nu}
=
\eta_{\mu\nu}
+
\ell_{\mu\nu}.
\tag{3.2}
\]

Restrict to transverse-traceless spatial modes:

\[
\partial_i h_{ij}^{\rm TT}=0,
\qquad
h_{ii}^{\rm TT}=0,
\tag{3.3}
\]

\[
\partial_i \ell_{ij}^{\rm TT}=0,
\qquad
\ell_{ii}^{\rm TT}=0.
\tag{3.4}
\]

These modes are physical helicity-2 excitations. They are not gauge artifacts.

---

## 3.2. Universal quadratic Einstein-Hilbert structure

For either metric, the Einstein-Hilbert term expanded to quadratic order around a common background has the same transverse-traceless functional form, up to its overall coefficient.

Write:

\[
\mathcal Q_{\rm TT}[q]
=
C_{\rm TT}
\int d^4x
\left[
(\partial_t q_{ij}^{\rm TT})^2
-
(\nabla q_{ij}^{\rm TT})^2
\right],
\tag{3.5}
\]

where:

\[
C_{\rm TT}>0
\tag{3.6}
\]

after the overall convention has been oriented so that the first sector is healthy.

The Janus kinetic action therefore takes the form:

\[
S_{\rm kin,TT}^{(2)}
=
\frac{1}{\chi}
\mathcal Q_{\rm TT}[h]
+
\frac{\kappa}{\bar\chi}
\mathcal Q_{\rm TT}[\ell].
\tag{3.7}
\]

Equivalently:

\[
\begin{aligned}
S_{\rm kin,TT}^{(2)}
=
C_{\rm TT}
\int d^4x
\Bigg[
&
\frac{1}{\chi}
\left(
(\dot h_{ij}^{\rm TT})^2
-
(\nabla h_{ij}^{\rm TT})^2
\right)
\\
+
&
\frac{\kappa}{\bar\chi}
\left(
(\dot\ell_{ij}^{\rm TT})^2
-
(\nabla\ell_{ij}^{\rm TT})^2
\right)
\Bigg].
\end{aligned}
\tag{3.8}
\]

Only the relative sign is physically relevant for the present test.

Define:

\[
a_g
=
\frac{1}{\chi},
\tag{3.9}
\]

\[
a_{\bar g}
=
\frac{\kappa}{\bar\chi}.
\tag{3.10}
\]

The time-derivative Hessian is proportional to:

\[
K_{\rm TT}
=
\begin{pmatrix}
a_g & 0\\
0 & a_{\bar g}
\end{pmatrix}.
\tag{3.11}
\]

The relative sign is:

\[
\sigma_{\rm rel}
=
\operatorname{sgn}
\left(
\frac{a_{\bar g}}{a_g}
\right)
=
\operatorname{sgn}
\left(
\frac{\kappa\chi}{\bar\chi}
\right).
\tag{3.12}
\]

---

## 3.3. Conditional tensor-ghost theorem

### Theorem

If:

\[
\frac{\kappa\chi}{\bar\chi}<0,
\tag{3.13}
\]

then the two-metric transverse-traceless kinetic Hessian has one positive and one negative eigenvalue.

### Proof

Under condition (3.13), the diagonal elements of:

\[
K_{\rm TT}
=
\begin{pmatrix}
1/\chi & 0\\
0 & \kappa/\bar\chi
\end{pmatrix}
\tag{3.14}
\]

have opposite signs.

Therefore \(K_{\rm TT}\) has inertia:

\[
(1_+,1_-).
\tag{3.15}
\]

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
\end{pmatrix},
\tag{3.16}
\]

where \(R\) is any invertible real linear field redefinition.

Then the transformed Hessian is:

\[
K_{\rm TT}'
=
R^{\mathsf T}
K_{\rm TT}
R.
\tag{3.17}
\]

By Sylvester's law of inertia, a real congruence transformation preserves the number of positive and negative eigenvalues.

Thus:

\[
K_{\rm TT}'
\quad
\text{also has inertia}
\quad
(1_+,1_-).
\tag{3.18}
\]

An algebraic interaction potential contributes terms without principal time derivatives. It can alter the mass matrix but cannot alter the inertia of the highest-derivative kinetic Hessian.

Therefore at least one propagating transverse-traceless spin-2 mode has negative kinetic energy.

\[
\boxed{
\frac{\kappa\chi}{\bar\chi}<0
\quad\Longrightarrow\quad
\text{one helicity-2 ghost under assumptions 1--6}
}
\tag{3.19}
\]

QED.

---

## 3.4. High-frequency version of the argument

The same result can be stated using the principal symbol.

For Fourier modes:

\[
h_{ij}^{\rm TT}
\sim
e^{-i\omega t+i\mathbf k\cdot\mathbf x},
\tag{3.20}
\]

\[
\ell_{ij}^{\rm TT}
\sim
e^{-i\omega t+i\mathbf k\cdot\mathbf x},
\tag{3.21}
\]

the principal quadratic form is:

\[
\mathcal P_{\rm TT}
\propto
(\omega^2-|\mathbf k|^2)
\begin{pmatrix}
1/\chi & 0\\
0 & \kappa/\bar\chi
\end{pmatrix}.
\tag{3.22}
\]

Any algebraic mass or mixing matrix is subleading at sufficiently large \(|\mathbf k|\).

Thus a negative kinetic direction cannot be hidden by potential terms. At high frequency, the ghost reappears naked, like an exposed wire behind decorative plaster.

---

## 3.5. What \(\kappa=-1\) does and does not prove

The paper fixes:

\[
\kappa=-1.
\tag{3.23}
\]

However, the relative kinetic signature is:

\[
\sigma_{\rm rel}
=
\operatorname{sgn}
\left(
-\frac{\chi}{\bar\chi}
\right).
\tag{3.24}
\]

There are two cases.

### Case A — Same physical sign for \(\chi\) and \(\bar\chi\)

If:

\[
\operatorname{sgn}(\chi)
=
\operatorname{sgn}(\bar\chi),
\tag{3.25}
\]

then:

\[
\sigma_{\rm rel}=-1.
\tag{3.26}
\]

The tensor-ghost theorem applies.

### Case B — Opposite physical signs for \(\chi\) and \(\bar\chi\)

If:

\[
\operatorname{sgn}(\chi)
=
-
\operatorname{sgn}(\bar\chi),
\tag{3.27}
\]

then:

\[
\sigma_{\rm rel}=+1.
\tag{3.28}
\]

The two Einstein-Hilbert tensor kinetic terms have the same sign after normalization.

This avoids the specific transverse-traceless sign ghost.

However, it does not automatically preserve the intended Newtonian source signs, because the barred field equation contains:

\[
\kappa\bar\chi.
\tag{3.29}
\]

If:

\[
\kappa=-1,
\qquad
\bar\chi=-\chi,
\tag{3.30}
\]

then:

\[
\kappa\bar\chi
=
+\chi.
\tag{3.31}
\]

The sign pattern in the field equations changes and must be rederived rather than assumed.

---

## 3.6. Literal verdict on the 2024 paper

The 2024 paper does not provide enough sign data to yield an unconditional tensor-ghost verdict.

The reason is twofold:

1. its displayed value of \(\chi\) is sign-ambiguous;
2. the sign of \(\bar\chi\) is not fixed explicitly in the action section.

The correct conclusion is:

> The literal 2024 Janus action has an unresolved kinetic-sign specification defect. If \(\chi\) and \(\bar\chi\) have the same physical sign, the choice \(\kappa=-1\) creates a transverse-traceless helicity-2 ghost under the standard local two-derivative assumptions. If the constants have opposite physical signs, that particular ghost is avoided, but the Newtonian interaction derivation must be redone.

This is narrower and stronger than an unsupported blanket accusation.

---

## 3.7. Branch A decision table

| Question | Result |
|---|---|
| Is \(\kappa=-1\) explicitly selected by the paper? | **Yes** |
| Does \(\kappa=-1\) alone prove a ghost? | **No** |
| What controls the relative kinetic sign? | \(\operatorname{sgn}(\kappa\chi/\bar\chi)\) |
| If \(\kappa\chi/\bar\chi<0\), can an algebraic potential repair the tensor ghost? | **No** |
| Is the sign of \(\bar\chi\) fixed unambiguously in the paper? | **No** |
| Is the displayed sign of \(\chi\) internally clear? | **No** |
| Current status | **Specification defect with a conditional ghost theorem** |

---

# 4. Branch B — Healthy Hassan-Rosen benchmark

## 4.1. Purpose

Branch B is a control experiment.

The question is not whether Hassan-Rosen bigravity is “the Janus model.” It is not.

The question is:

> What happens when the missing interaction sector is replaced by a mathematically explicit, local, ghost-free bimetric benchmark with healthy kinetic terms and separate matter sectors?

This reveals which part of the Janus force law is difficult to obtain from a healthy spin-2 completion.

---

## 4.2. Benchmark action

Consider:

\[
\begin{aligned}
S_{\rm HR}
={}&
\frac{M_g^2}{2}
\int d^4x\sqrt{-g}\,R(g)
+
\frac{M_f^2}{2}
\int d^4x\sqrt{-f}\,R(f)
\\
&-
m^2M_g^2
\int d^4x\sqrt{-g}
\sum_{n=0}^{4}
\beta_n
e_n\left(\sqrt{g^{-1}f}\right)
\\
&+
S_+[g,\psi_+]
+
S_-[f,\psi_-].
\end{aligned}
\tag{4.1}
\]

Assume:

\[
M_g^2>0,
\qquad
M_f^2>0.
\tag{4.2}
\]

The Hassan-Rosen tuning controls the generic Boulware-Deser scalar ghost.

The matter sectors are separate:

\[
\psi_+
\longleftrightarrow
g_{\mu\nu},
\tag{4.3}
\]

\[
\psi_-
\longleftrightarrow
f_{\mu\nu}.
\tag{4.4}
\]

---

## 4.3. Linear mass eigenstates

Around a proportional background, define canonically normalized fluctuations:

\[
u_{\mu\nu},
\qquad
v_{\mu\nu}.
\tag{4.5}
\]

Let:

\[
M
=
\sqrt{M_g^2+M_f^2}.
\tag{4.6}
\]

Define the massless mode:

\[
H_{\mu\nu}
=
\frac{
M_gu_{\mu\nu}
+
M_fv_{\mu\nu}
}{M},
\tag{4.7}
\]

and the massive mode:

\[
M_{\mu\nu}^{\rm spin2}
=
\frac{
M_fu_{\mu\nu}
-
M_gv_{\mu\nu}
}{M}.
\tag{4.8}
\]

The inverse transformation is:

\[
u_{\mu\nu}
=
\frac{
M_gH_{\mu\nu}
+
M_fM_{\mu\nu}^{\rm spin2}
}{M},
\tag{4.9}
\]

\[
v_{\mu\nu}
=
\frac{
M_fH_{\mu\nu}
-
M_gM_{\mu\nu}^{\rm spin2}
}{M}.
\tag{4.10}
\]

The source coupling is:

\[
\boxed{
\mathcal L_{\rm src}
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
M_{\mu\nu}^{\rm spin2}
\left(
\frac{M_f}{M_g}T_+^{\mu\nu}
-
\frac{M_g}{M_f}T_-^{\mu\nu}
\right)
}
\tag{4.11}
\]

The structure is clear:

- the healthy massless mode couples with the **same** sign to both sectors;
- the healthy massive mode couples with **opposite** signs.

This already predicts a massless attractive cross contribution plus a Yukawa-suppressed repulsive cross contribution.

---

## 4.4. Exact linear post-Newtonian response matrix

Manuel Hohmann derived the post-Newtonian solution of ghost-free bimetric gravity with two separate matter sectors around proportional flat backgrounds.

Use his rescaled Planck masses:

\[
\tilde m_g>0,
\qquad
\tilde m_f>0,
\tag{4.12}
\]

and massive-mode inverse range:

\[
\mu>0.
\tag{4.13}
\]

Define:

\[
y(r)
=
e^{-\mu r},
\tag{4.14}
\]

\[
\Sigma
=
\tilde m_g^2+\tilde m_f^2.
\tag{4.15}
\]

The Newtonian coefficients entering the two metric time-time perturbations can be assembled into the symmetric matrix:

\[
\boxed{
\boldsymbol{\alpha}(r)
=
\frac{1}{24\pi\Sigma}
\begin{pmatrix}
3+4\frac{\tilde m_f^2}{\tilde m_g^2}y
&
3-4y
\\[6pt]
3-4y
&
3+4\frac{\tilde m_g^2}{\tilde m_f^2}y
\end{pmatrix}
}
\tag{4.16}
\]

The decomposition into massless and massive exchange is:

\[
\boxed{
\boldsymbol{\alpha}(r)
=
\frac{3}{24\pi\Sigma}
\begin{pmatrix}
1&1\\
1&1
\end{pmatrix}
+
\frac{4e^{-\mu r}}{24\pi\Sigma}
\begin{pmatrix}
\tilde m_f^2/\tilde m_g^2&-1\\
-1&\tilde m_g^2/\tilde m_f^2
\end{pmatrix}
}
\tag{4.17}
\]

The two matrices are rank-one outer products:

\[
\begin{pmatrix}
1&1\\
1&1
\end{pmatrix}
=
\begin{pmatrix}
1\\
1
\end{pmatrix}
\begin{pmatrix}
1&1
\end{pmatrix},
\tag{4.18}
\]

\[
\begin{pmatrix}
\tilde m_f^2/\tilde m_g^2&-1\\
-1&\tilde m_g^2/\tilde m_f^2
\end{pmatrix}
=
\begin{pmatrix}
\tilde m_f/\tilde m_g\\
-\tilde m_g/\tilde m_f
\end{pmatrix}
\begin{pmatrix}
\tilde m_f/\tilde m_g&
-\tilde m_g/\tilde m_f
\end{pmatrix}.
\tag{4.19}
\]

Thus:

- the massless matrix is positive semidefinite;
- the massive matrix is positive semidefinite;
- the off-diagonal entry of the massive matrix is negative.

The theory is not using a negative-energy mediator. It is superposing two healthy exchange channels with different charge vectors.

---

## 4.5. Exact cross-sector sign change

The cross-sector coefficient is:

\[
\boxed{
\alpha_{+-}(r)
=
\frac{
3-4e^{-\mu r}
}{
24\pi
\left(
\tilde m_g^2+\tilde m_f^2
\right)
}
}
\tag{4.20}
\]

For the sign convention used in the PPN solution:

- \(\alpha_{+-}>0\) corresponds to attraction;
- \(\alpha_{+-}<0\) corresponds to repulsion.

The sign changes when:

\[
3-4e^{-\mu r_*}
=
0.
\tag{4.21}
\]

Therefore:

\[
e^{-\mu r_*}
=
\frac34.
\tag{4.22}
\]

Hence:

\[
\boxed{
r_*
=
\frac{
\ln(4/3)
}{
\mu
}
}
\tag{4.23}
\]

Numerically:

\[
\ln(4/3)
\approx
0.287682.
\tag{4.24}
\]

Therefore:

\[
\boxed{
r_*
\approx
0.287682\,\mu^{-1}
}
\tag{4.25}
\]

The three regimes are:

| Distance regime | Cross-sector coefficient | Linearized force |
|---|---:|---|
| \(0<r<r_*\) | \(\alpha_{+-}<0\) | Repulsive |
| \(r=r_*\) | \(\alpha_{+-}=0\) | Cancels |
| \(r>r_*\) | \(\alpha_{+-}>0\) | Attractive |

At large distance:

\[
e^{-\mu r}
\rightarrow
0,
\tag{4.26}
\]

so:

\[
\boxed{
\alpha_{+-}(r)
\longrightarrow
\frac{
3
}{
24\pi
\left(
\tilde m_g^2+\tilde m_f^2
\right)
}
>0
}
\tag{4.27}
\]

The long-range cross interaction is attractive.

---

## 4.6. Like-sector signs

The diagonal coefficients are:

\[
\alpha_{++}(r)
=
\frac{
3\tilde m_g^2
+
4\tilde m_f^2e^{-\mu r}
}{
24\pi
\tilde m_g^2
\left(
\tilde m_f^2+\tilde m_g^2
\right)
},
\tag{4.28}
\]

\[
\alpha_{--}(r)
=
\frac{
3\tilde m_f^2
+
4\tilde m_g^2e^{-\mu r}
}{
24\pi
\tilde m_f^2
\left(
\tilde m_f^2+\tilde m_g^2
\right)
}.
\tag{4.29}
\]

For positive Planck masses:

\[
\alpha_{++}(r)>0,
\tag{4.30}
\]

\[
\alpha_{--}(r)>0.
\tag{4.31}
\]

Like sectors attract at every distance in the linear regime.

---

## 4.7. Comparison with the Janus target matrix

The Janus Newtonian target is:

\[
Q_{\rm J}
=
\begin{pmatrix}
1&-1\\
-1&1
\end{pmatrix}.
\tag{4.32}
\]

The healthy Hassan-Rosen response contains an unavoidable long-range term:

\[
\frac{3}{24\pi\Sigma}
\begin{pmatrix}
1&1\\
1&1
\end{pmatrix}.
\tag{4.33}
\]

This massless matrix has the wrong off-diagonal sign for universal Janus repulsion.

The repulsive contribution is:

\[
\frac{4e^{-\mu r}}{24\pi\Sigma}
\begin{pmatrix}
\tilde m_f^2/\tilde m_g^2&-1\\
-1&\tilde m_g^2/\tilde m_f^2
\end{pmatrix}.
\tag{4.34}
\]

But it decays exponentially.

Therefore:

> Healthy Hassan-Rosen bigravity with separate minimal matter sectors can produce a repulsive cross force over a finite linearized distance window, but it cannot produce universal cross-sector repulsion at arbitrarily long range.

---

## 4.8. Linear-regime limitation

The result above is a linear post-Newtonian result.

Near sufficiently compact sources, nonlinear Vainshtein screening may invalidate the linear approximation.

Therefore the exact transition radius:

\[
r_*=
\frac{\ln(4/3)}{\mu}
\tag{4.35}
\]

must be interpreted carefully.

If:

\[
r_*
\tag{4.36}
\]

lies inside a Vainshtein region, the short-distance repulsive branch cannot be trusted without solving the nonlinear equations.

The robust asymptotic statement remains:

\[
r\rightarrow\infty
\quad\Longrightarrow\quad
\alpha_{+-}>0.
\tag{4.37}
\]

The surviving massless attraction does not depend on the short-distance nonlinear details.

---

## 4.9. Branch B verdict

| Question | Result |
|---|---|
| Does healthy Hassan-Rosen bigravity close the interaction tensors? | **Yes** |
| Does it control the generic Boulware-Deser ghost? | **Yes** |
| Are both spin-2 kinetic terms healthy? | **Yes** |
| Do like sectors attract in the linear regime? | **Yes** |
| Can opposite sectors repel over a finite range? | **Yes** |
| Is the cross-sector repulsion universal and long-range? | **No** |
| Why not? | The massive repulsive term is Yukawa suppressed while the massless attractive term survives |
| Status as Janus completion | **Rejected as an automatic universal implementation with separate minimal matter couplings** |

---

# 5. Branch C — Canonical scalar mediator with opposite sector charges

## 5.1. Motivation

Branch B shows that a healthy bimetric spin-2 completion does not automatically generate universal Janus repulsion.

However, the Newtonian Janus sign matrix is:

\[
Q_{\rm J}
=
\begin{pmatrix}
1&-1\\
-1&1
\end{pmatrix}.
\tag{5.1}
\]

This matrix factorizes:

\[
Q_{\rm J}
=
q q^{\mathsf T},
\tag{5.2}
\]

with:

\[
q
=
\begin{pmatrix}
1\\
-1
\end{pmatrix}.
\tag{5.3}
\]

This suggests a stable rank-one mediator carrying opposite charges.

---

## 5.2. Covariant scalar action

Introduce a scalar mediator \(\varphi\) and declare a mediator metric:

\[
q_{\mu\nu}.
\tag{5.4}
\]

Consider:

\[
\begin{aligned}
S_\varphi
={}&
-\frac12
\int d^4x
\sqrt{-q}
\left[
q^{\mu\nu}
\partial_\mu\varphi
\partial_\nu\varphi
+
m_\varphi^2\varphi^2
\right]
\\
&-
g_\varphi
\int d^4x
\sqrt{-q}
\,
\varphi
\left(
J_+
-
J_-
\right).
\end{aligned}
\tag{5.5}
\]

Here:

- \(m_\varphi\ge0\) is the scalar mass;
- \(g_\varphi\) is a coupling constant;
- \(J_+\) and \(J_-\) are covariantly defined scalar source densities;
- the scalar kinetic term has the ordinary sign.

The equation of motion is:

\[
\boxed{
\left(
\Box_q
-
m_\varphi^2
\right)
\varphi
=
g_\varphi
\left(
J_+
-
J_-
\right)
}
\tag{5.6}
\]

---

## 5.3. Static Green function

In a weak-field static region:

\[
\Box_q
\rightarrow
\nabla^2.
\tag{5.7}
\]

For a point source:

\[
J(\mathbf x)
=
Q\delta^{(3)}(\mathbf x),
\tag{5.8}
\]

the Yukawa Green function satisfies:

\[
\left(
\nabla^2-m_\varphi^2
\right)
\frac{
e^{-m_\varphi r}
}{
4\pi r
}
=
-\delta^{(3)}(\mathbf x).
\tag{5.9}
\]

Therefore:

\[
\varphi(r)
=
-
\frac{
g_\varphi Q
}{
4\pi r
}
e^{-m_\varphi r}.
\tag{5.10}
\]

Let the sector sign be:

\[
s_i
=
\begin{cases}
+1,& \text{positive sector},\\
-1,& \text{negative sector}.
\end{cases}
\tag{5.11}
\]

Let point-particle scalar charges be:

\[
Q_i
=
s_i m_i.
\tag{5.12}
\]

The exchange potential is:

\[
\boxed{
V_{ij}(r)
=
-
\frac{
g_\varphi^2
s_is_j
m_im_j
}{
4\pi r
}
e^{-m_\varphi r}
}
\tag{5.13}
\]

Thus:

\[
s_is_j=+1
\quad\Longrightarrow\quad
V_{ij}<0,
\tag{5.14}
\]

which is attractive, while:

\[
s_is_j=-1
\quad\Longrightarrow\quad
V_{ij}>0,
\tag{5.15}
\]

which is repulsive.

---

## 5.4. Response matrix

The static scalar response matrix is:

\[
\boxed{
Q_\varphi(r)
=
\frac{
g_\varphi^2
e^{-m_\varphi r}
}{
4\pi
}
\begin{pmatrix}
1&-1\\
-1&1
\end{pmatrix}
}
\tag{5.16}
\]

Therefore:

\[
Q_\varphi(r)
\propto
Q_{\rm J}.
\tag{5.17}
\]

For:

\[
m_\varphi=0,
\tag{5.18}
\]

the interaction is long-range:

\[
Q_\varphi(r)
=
\frac{
g_\varphi^2
}{
4\pi
}
Q_{\rm J}.
\tag{5.19}
\]

For:

\[
m_\varphi>0,
\tag{5.20}
\]

the force is Yukawa suppressed.

---

## 5.5. Stability of the scalar exchange

The scalar Hamiltonian density in a local inertial frame is:

\[
\mathcal H_\varphi
=
\frac12
\dot\varphi^2
+
\frac12
(\nabla\varphi)^2
+
\frac12
m_\varphi^2\varphi^2
+
g_\varphi\varphi(J_+-J_-).
\tag{5.21}
\]

The free-field energy is bounded below:

\[
\mathcal H_{\varphi,\rm free}
=
\frac12
\dot\varphi^2
+
\frac12
(\nabla\varphi)^2
+
\frac12
m_\varphi^2\varphi^2
\ge0.
\tag{5.22}
\]

The attraction-repulsion pattern arises from the opposite signs of the charges, not from a wrong-sign kinetic term.

## Result

\[
\boxed{
\text{The Janus Newtonian sign matrix does not require a ghost.}
}
\tag{5.23}
\]

---

# 6. Scalar-mediator liabilities

The scalar route proves logical possibility. It does not yet prove phenomenological viability.

## 6.1. The mediator metric must be declared

The action contains:

\[
q_{\mu\nu}.
\tag{6.1}
\]

The theory must state whether:

\[
q_{\mu\nu}
=
g_{\mu\nu},
\tag{6.2}
\]

\[
q_{\mu\nu}
=
\bar g_{\mu\nu},
\tag{6.3}
\]

\[
q_{\mu\nu}
=
G_{\mu\nu}^{\rm eff}(g,\bar g),
\tag{6.4}
\]

or whether:

\[
q_{\mu\nu}
\tag{6.5}
\]

is a third metric.

Each choice changes the conservation laws, causal cones, cosmology, and stability audit.

---

## 6.2. Weak-equivalence-principle test

If the scalar charge-to-mass ratio depends on composition:

\[
\frac{Q_A}{m_A}
\neq
\frac{Q_B}{m_B},
\tag{6.6}
\]

two test bodies fall differently in an external scalar field.

The Eötvös ratio is:

\[
\eta_{AB}
=
2
\frac{
a_A-a_B
}{
a_A+a_B
}.
\tag{6.7}
\]

The MICROSCOPE mission found no violation for titanium and platinum test masses and reported:

\[
\eta({\rm Ti,Pt})
=
\left[
-1.5
\pm2.3_{\rm stat}
\pm1.5_{\rm syst}
\right]
\times10^{-15}.
\tag{6.8}
\]

A Janus-inspired scalar extension must therefore choose one of three paths:

1. make the ordinary-sector scalar charge sufficiently universal;
2. make the coupling sufficiently weak locally;
3. introduce an explicit screening mechanism.

Exact universality can evade the leading composition-dependent test. It does not remove all Solar-System and post-Newtonian constraints.

---

## 6.3. Solar-System post-Newtonian constraints

A scalar-tensor embedding generally modifies the effective Newton constant and PPN parameters.

The Cassini radio-science experiment measured:

\[
\gamma
=
1+
(2.1\pm2.3)\times10^{-5}.
\tag{6.9}
\]

A recent general scalar-tensor analysis shows that a massive scalar produces a Yukawa-type fifth force, and that lunar laser ranging, Cassini, and Mercury-precession measurements impose stringent distance-dependent bounds on its strength and mediator mass.

Within an ordinary matter sector, the scalar Yukawa force is attractive.

That is compatible with the scalar template above:

\[
s_i=s_j=+1
\quad\Longrightarrow\quad
V_{ij}<0.
\tag{6.10}
\]

The cross-sector force is repulsive because:

\[
s_i=-s_j.
\tag{6.11}
\]

The implication is practical:

> A scalar strong enough to reorganize cosmic structure must either have an environmentally suppressed local coupling, a sufficiently long-distance activation mechanism, or a carefully tuned parameter regime.

---

## 6.4. Screening is a new model, not a footnote

Nonlinear scalar theories can screen fifth forces in dense environments.

Examples include:

- chameleon mechanisms;
- symmetron mechanisms;
- Vainshtein-like scalar derivative screening;
- density-dependent effective masses.

A screening theory must supply:

1. the scalar potential;
2. the matter coupling function;
3. the environmental dependence;
4. laboratory predictions;
5. Solar-System predictions;
6. galactic and void-scale predictions;
7. cosmological background evolution;
8. perturbation equations.

A screening mechanism cannot be invoked as a decorative fog bank. It must be written into the action.

---

## 6.5. Lensing audit

Suppose ordinary matter is coupled through a conformally related metric:

\[
\tilde g_{\mu\nu}
=
A^2(\varphi)
g_{\mu\nu}.
\tag{6.12}
\]

For a null curve:

\[
ds^2
=
g_{\mu\nu}dx^\mu dx^\nu
=
0.
\tag{6.13}
\]

Then:

\[
d\tilde s^2
=
\tilde g_{\mu\nu}dx^\mu dx^\nu
=
A^2(\varphi)
ds^2
=
0.
\tag{6.14}
\]

Thus the null cones are unchanged.

In four dimensions, Maxwell theory is conformally invariant. In geometric optics, conformal rescaling preserves null geodesics up to reparametrization.

Therefore a purely conformal scalar coupling can change massive-particle dynamics without directly bending photon trajectories through a new independent scalar force.

Lensing can still change indirectly through:

- scalar backreaction on the metric potentials;
- non-conformal photon couplings;
- disformal terms;
- an additional metric sector.

For Janus, this is a major gate because the programme includes claims about negative gravitational lensing in negative-mass-dominated regions.

## Result

A scalar mediator is not observationally complete until its lensing mechanism is derived explicitly.

---

## 6.6. Cosmological-background and perturbation audit

A cosmologically relevant scalar satisfies a background equation of the form:

\[
\ddot{\bar\varphi}
+
3H\dot{\bar\varphi}
+
m_\varphi^2\bar\varphi
=
g_\varphi
\left(
\bar J_+
-
\bar J_-
\right),
\tag{6.15}
\]

with model-dependent modifications if the mediator metric differs from the visible metric.

Its perturbations obey:

\[
\delta\ddot\varphi
+
3H\delta\dot\varphi
+
\left(
\frac{k^2}{a^2}
+
m_\varphi^2
\right)
\delta\varphi
=
g_\varphi
\left(
\delta J_+
-
\delta J_-
\right)
+
\text{metric-source terms}.
\tag{6.16}
\]

The scalar therefore modifies:

- growth of structure;
- void dynamics;
- integrated Sachs-Wolfe effects;
- lensing through metric backreaction;
- the matter power spectrum;
- possibly the CMB.

A viable scalar completion needs a Boltzmann-code implementation.

---

## 6.7. Is the scalar still “gravity”?

There are two interpretations.

### Interpretation A — Additional fifth force

The scalar is an extra field alongside the two metrics.

Then Janus is enlarged into a multichannel interaction theory.

### Interpretation B — Scalar-tensor gravity

The scalar is integrated into the gravitational sector through nonminimal or effective-metric couplings.

Then the theory must be written as a complete scalar-tensor or multimetric action and audited accordingly.

Either route is legitimate as a research direction.

Neither route is already contained in the unspecified interaction tensors of the 2024 paper unless the action is written explicitly.

---

## 6.8. Branch C verdict

| Question | Result |
|---|---|
| Can a canonical scalar produce like-attraction and unlike-repulsion? | **Yes** |
| Does it require a wrong-sign kinetic term? | **No** |
| Does it reproduce the Janus Newtonian matrix? | **Yes, up to normalization and range** |
| Is it already the published Janus model? | **No** |
| Is local viability automatic? | **No** |
| Must WEP, Cassini, LLR, lensing, screening, and cosmology be audited? | **Yes** |
| Status | **Open extension route** |

---

# 7. Comparative result matrix

| Feature | Literal Janus action | Healthy Hassan-Rosen benchmark | Canonical opposite-charge scalar |
|---|---|---|---|
| Explicit interaction action | Incomplete | Yes | Yes, as a template |
| Two dynamical metrics | Intended | Yes | Optional |
| Healthy spin-2 kinetic signs | Unresolved | Yes | Depends on accompanying metric sector |
| Generic BD ghost controlled | Not demonstrated | Yes | Separate issue |
| Like-sector attraction | Intended | Yes | Yes |
| Unlike-sector repulsion | Intended | Only over a finite linear range | Yes |
| Universal long-range repulsion | Claimed | No | Yes if \(m_\varphi=0\) |
| Local constraints | Not fully derived | PPN and Vainshtein constrained | Fifth-force and WEP constrained |
| Lensing mechanism | Claimed | Derived from metric perturbations | Requires metric backreaction or extra coupling |
| Current verdict | Specification defect | Healthy control model, not automatic Janus | Open extension route |

---

# 8. Principal conclusions

## Conclusion 1 — The earlier kinetic-sign statement must remain conditional

The symbol:

\[
\kappa=-1
\tag{8.1}
\]

does not by itself prove a ghost.

The physical relative sign is:

\[
\operatorname{sgn}
\left(
\frac{\kappa\chi}{\bar\chi}
\right).
\tag{8.2}
\]

The 2024 paper does not specify \(\bar\chi\) clearly enough to close the question, and its displayed value of \(\chi\) is sign-ambiguous.

## Conclusion 2 — A precise ghost theorem is available

If:

\[
\frac{\kappa\chi}{\bar\chi}<0,
\tag{8.3}
\]

then an ordinary two-dynamical-metric local completion has a negative transverse-traceless kinetic direction.

No algebraic potential can remove it.

## Conclusion 3 — Healthy Hassan-Rosen bigravity does not yield universal Janus repulsion

Its exact linear post-Newtonian cross coefficient is:

\[
\alpha_{+-}(r)
=
\frac{
3-4e^{-\mu r}
}{
24\pi
\left(
\tilde m_g^2+\tilde m_f^2
\right)
}.
\tag{8.4}
\]

The force is repulsive only for:

\[
r<
\frac{\ln(4/3)}{\mu},
\tag{8.5}
\]

and attractive at sufficiently large distance.

## Conclusion 4 — The Janus Newtonian matrix is not intrinsically ghostly

A canonical scalar with opposite sector charges gives:

\[
Q_\varphi(r)
\propto
e^{-m_\varphi r}
\begin{pmatrix}
1&-1\\
-1&1
\end{pmatrix}.
\tag{8.6}
\]

Its free kinetic energy is positive.

## Conclusion 5 — The scalar escape route changes the model

A scalar mediator introduces a new sector requiring:

- a declared mediator metric;
- covariant source definitions;
- equivalence-principle tests;
- Solar-System tests;
- screening analysis;
- lensing derivation;
- cosmological perturbation equations.

It is a viable research branch, not an invisible patch.

---

# 9. Iteration 4 work package

Iteration 4 should construct and compare explicit minimal action prototypes.

## Prototype A — Fully normalized literal Janus branches

Write two complete sign-normalized versions:

\[
\operatorname{sgn}(\chi)
=
\operatorname{sgn}(\bar\chi),
\tag{9.1}
\]

and:

\[
\operatorname{sgn}(\chi)
=
-
\operatorname{sgn}(\bar\chi).
\tag{9.2}
\]

For each branch:

1. derive the metric equations;
2. derive the Newtonian limit;
3. derive the transverse-traceless Hessian;
4. state whether the desired sign law and tensor stability can coexist.

## Prototype B — Minimal scalar-mediated extension

Choose a definite mediator metric:

\[
q_{\mu\nu}.
\tag{9.3}
\]

Then derive:

1. the complete action;
2. all metric variations;
3. the scalar equation;
4. the linked Noether identity;
5. the Newtonian matrix;
6. the FLRW background equations;
7. the linear scalar perturbations;
8. the lensing prediction.

## Prototype C — Composite-metric or trimetric route

Write an explicit effective or trimetric matter coupling and determine:

1. the physical metric seen by photons;
2. the physical metric seen by each matter sector;
3. the cutoff or full ghost-free completion;
4. the mass eigenstates;
5. the weak-field matrix;
6. whether long-range Janus repulsion is possible.

---

# 10. Source notes

## [1] 2024 Janus formulation

Jean-Pierre Petit, Florent Margnat, and Hicham Zejli,  
*A bimetric cosmological model based on Andreï Sakharov’s twin universe approach*,  
*The European Physical Journal C* 84, 1226 (2024).  

<https://link.springer.com/article/10.1140/epjc/s10052-024-13569-w>

Relevant points:

- Minkowski signature: equation (1);
- displayed Einstein constant: equation (57);
- two-layer action: equation (80);
- interaction tensors: equations (86)–(89);
- choice \(\kappa=-1\): equations (90)–(91).

## [2] Ghost-free Hassan-Rosen benchmark

S. F. Hassan and Rachel A. Rosen,  
*Bimetric Gravity from Ghost-free Massive Gravity*,  
JHEP 02 (2012) 126.  

<https://arxiv.org/abs/1109.3515>

Relevant point:

- nonlinear bimetric theory with one massless and one massive spin-2 field, free of the generic Boulware-Deser ghost.

## [3] Post-Newtonian two-sector bimetric solution

Manuel Hohmann,  
*Post-Newtonian parameter \(\gamma\) and the deflection of light in ghost-free massive bimetric gravity*,  
Phys. Rev. D 95, 124049 (2017).  

<https://arxiv.org/abs/1701.07700>

Relevant points:

- two separate matter sectors;
- static point-source solution;
- equations (78a)–(78f);
- effective Newtonian constant and \(\gamma\): equation (79);
- distance-dependent Yukawa contribution;
- asymptotic indistinguishability of visible- and dark-sector gravitational effects on large scales within the analysed regime.

## [4] MICROSCOPE final WEP result

Pierre Touboul et al.,  
*MICROSCOPE Mission: Final Results of the Test of the Equivalence Principle*,  
Phys. Rev. Lett. 129, 121102 (2022).  

<https://arxiv.org/abs/2209.15487>

Relevant point:

\[
\eta({\rm Ti,Pt})
=
[-1.5\pm2.3_{\rm stat}\pm1.5_{\rm syst}]
\times10^{-15}.
\]

## [5] Cassini radio-science result

Bruno Bertotti, Luciano Iess, and Paolo Tortora,  
*A test of general relativity using radio links with the Cassini spacecraft*,  
Nature 425, 374–376 (2003).  

<https://ui.adsabs.harvard.edu/abs/2003Natur.425..374B>

Relevant point:

\[
\gamma
=
1+
(2.1\pm2.3)\times10^{-5}.
\]

## [6] Scalar-tensor Yukawa constraints

Xing Zhang,  
*Constraining the attractive fifth force in the general free scalar-tensor gravity with solar system experiments*,  
*The European Physical Journal C* 84, 501 (2024).  

<https://arxiv.org/html/2305.06752v2>

Relevant points:

- a general free scalar-tensor model produces an attractive Yukawa-type fifth force in the ordinary sector;
- LLR, Cassini, and Mercury-precession tests constrain its distance-dependent strength and range.

## [7] Screening review

Clare Burrage and Jeremy Sakstein,  
*Tests of Chameleon Gravity*,  
Living Rev. Relativ. 21, 1 (2018).  

<https://arxiv.org/abs/1709.09071>

Relevant point:

- nonlinear screening can suppress scalar fifth forces in dense environments, but viable models require explicit laboratory, astrophysical, and cosmological testing.

## [8] Conformal invariance of Maxwell theory

Jeremy Côté, Valerio Faraoni, and Andrea Giusti,  
*Revisiting the conformal invariance of Maxwell's equations in curved spacetime*,  
Gen. Relativ. Gravit. 51, 117 (2019).  

<https://arxiv.org/abs/1905.09968>

Relevant points:

- four-dimensional Maxwell equations are conformally invariant;
- conformal transformations preserve light cones;
- null geodesics are preserved up to parametrization.

---

# 11. Final assessment

Iteration 3 closes one loop and opens another.

The kinetic-sign question is now mathematically precise:

\[
\frac{\kappa\chi}{\bar\chi}<0
\]

implies a transverse-traceless tensor ghost under the ordinary local two-derivative assumptions.

But the 2024 Janus paper does not specify the constants clearly enough to determine whether that inequality is intended.

The healthy Hassan-Rosen benchmark shows that removing the ghost does not automatically recover the Janus force law. Its cross interaction changes sign with distance and becomes attractive at long range.

The scalar mediator demonstrates that Janus-style repulsion is not forbidden in principle. The price is architectural honesty: the scalar must be declared, varied, screened or constrained, coupled to photons or metric backreaction for lensing, and evolved cosmologically.

The next iteration should stop speaking in silhouettes and build explicit minimal prototypes.

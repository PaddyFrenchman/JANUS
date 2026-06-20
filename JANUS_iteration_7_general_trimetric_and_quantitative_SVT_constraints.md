# JANUS Project — Iteration 7

## Generalized trimetric tree and quantitative scalar-vector-tensor constraints

**Project:** JANUS  
**Iteration:** 7  
**Status:** Completed research checkpoint  
**Date:** 2026-05-30  

**Purpose**

Iteration 6 solved a symmetric three-site trimetric tree and wrote a minimal dual-sector scalar-vector-tensor (SVT) prototype.

Iteration 7 removes the trimetric symmetry assumptions and turns the SVT prototype into a quantitative viability audit.

The iteration has three workstreams:

1. **General trimetric tree**
   - unequal metric kinetic scales;
   - unequal edge interaction strengths;
   - exact nonzero spin-2 eigenvalues;
   - exact spectral response matrix;
   - proof that the linear cross-sector repulsion interval exists and is unique;
   - analytic bounds on its width.

2. **Quantitative SVT constraints**
   - scalar-force threshold for universal JANUS repulsion;
   - Cassini, MICROSCOPE, GW170817, preferred-frame, and strong-field pulsar constraints;
   - proof that an unscreened long-range scalar strong enough to dominate the universal graviton channel is locally excluded;
   - required cone-matching condition for an aether-disformal photon metric.

3. **Fold-kernel and brane continuation**
   - a causal parent-mediator kernel model;
   - the tensor-zero-mode versus radion tension in two-brane models;
   - the next comparison target.

---

# 1. Executive conclusions

## 1.1. General tree-trimetric theorem

For a healthy connected three-site tree

\[
g^{(+)}
\longleftrightarrow
g^{(0)}
\longleftrightarrow
g^{(-)},
\]

with positive kinetic scales and positive edge weights, there is:

- one massless spin-2 mode;
- two massive spin-2 modes.

In the linear Fierz-Pauli static regime, the cross-sector coefficient is

\[
\boxed{
\mathcal G_{+-}(r)
=
\frac{G_\star}{4\pi r\,N^2}
\left[
1
-
\zeta
\frac{\lambda_+}{\Delta}
e^{-m_-r}
+
\zeta
\frac{\lambda_-}{\Delta}
e^{-m_+r}
\right],
}
\tag{1.1}
\]

where

\[
N^2=M_+^2+M_0^2+M_-^2,
\tag{1.2}
\]

\[
m_\pm=\sqrt{\lambda_\pm},
\tag{1.3}
\]

\[
\Delta=\lambda_+-\lambda_->0,
\tag{1.4}
\]

and

\[
\zeta=\frac43
\tag{1.5}
\]

for the usual linear Fierz-Pauli nonrelativistic projector weight.

The bracket in (1.1) is strictly increasing. It starts negative and ends positive.

Therefore there is exactly one cross-force sign change:

\[
\boxed{
0<r<r_c
\quad\Longrightarrow\quad
\text{linear cross-sector repulsion},
}
\tag{1.6}
\]

\[
\boxed{
r>r_c
\quad\Longrightarrow\quad
\text{linear cross-sector attraction}.
}
\tag{1.7}
\]

## 1.2. Analytic bounds on the repulsive interval

The unique transition radius obeys

\[
\boxed{
\frac{\ln\zeta}{m_-}
<
r_c
<
\frac{1}{m_-}
\ln\!\left(
\zeta\frac{\lambda_+}{\Delta}
\right).
}
\tag{1.8}
\]

Thus a parametrically broad repulsive interval requires a light lower massive mode \(m_-\), and possibly a near-degeneracy that enlarges \(\lambda_+/\Delta\).

## 1.3. Scalar repair theorem

If a healthy massless scalar with opposite sector charges is added, the asymptotic cross coefficient becomes

\[
\mathcal G_{+-}^{(\infty)}(r)
=
\frac{1}{4\pi r}
\left(
\frac{G_\star}{N^2}
-
\Gamma_\chi
\right).
\tag{1.9}
\]

Universal asymptotic JANUS repulsion requires

\[
\boxed{
\Gamma_\chi
>
\frac{G_\star}{N^2}.
}
\tag{1.10}
\]

One canonical scalar is therefore the smallest clean asymptotic repair.

## 1.4. Quantitative SVT conclusion

An **unscreened** long-range scalar strong enough to reverse the universal graviton channel is incompatible with Solar-System bounds.

In the physical scalar-charge normalization used below, universal long-range cross-sector repulsion requires

\[
\alpha^2>1,
\tag{1.11}
\]

while Cassini requires approximately

\[
\alpha^2
e^{-m_\phi r_{\rm Cassini}}
\lesssim
10^{-5}.
\tag{1.12}
\]

Therefore the viable route requires:

- environmental screening;
- scale dependence;
- a suppressed local effective charge;
- or a more elaborate cancellation mechanism.

## 1.5. Aether-disformal cone condition

If photons see an aether-disformal metric, while tensor waves propagate with Einstein-aether speed

\[
c_T^2=\frac{1}{1-c_{13}},
\tag{1.13}
\]

then GW170817 requires the photon and tensor cones to match to order \(10^{-15}\).

For a background photon metric

\[
\hat g_{\mu\nu}
=
g_{\mu\nu}
+
B A_\mu A_\nu,
\tag{1.14}
\]

the matching condition is

\[
\boxed{
(1-c_{13})(1-B)
=
1
+
O(10^{-15}).
}
\tag{1.15}
\]

For small coefficients:

\[
\boxed{
B
=
-c_{13}
+
O(c_{13}^2,10^{-15}).
}
\tag{1.16}
\]

A large late-time disformal photon-cone shift is therefore unavailable unless the tensor cone is shifted in lockstep with extraordinary precision.

---

# Part I — General trimetric tree

# 2. General three-site action and assumptions

Consider three metrics:

\[
g^{(+)}_{\mu\nu},
\qquad
g^{(0)}_{\mu\nu},
\qquad
g^{(-)}_{\mu\nu}.
\tag{2.1}
\]

The interaction graph is the tree

\[
g^{(+)}
\longleftrightarrow
g^{(0)}
\longleftrightarrow
g^{(-)}.
\tag{2.2}
\]

Assume:

\[
M_+>0,
\qquad
M_0>0,
\qquad
M_->0,
\tag{2.3}
\]

and positive edge weights

\[
w_L>0,
\qquad
w_R>0.
\tag{2.4}
\]

At the transverse-traceless level, expand around a common proportional background:

\[
g^{(i)}_{\mu\nu}
=
\bar g_{\mu\nu}
+
\frac{1}{M_i}
h^{(i)}_{\mu\nu},
\qquad
i\in\{+,0,-\}.
\tag{2.5}
\]

The canonical TT field vector is

\[
\mathbf h
=
\begin{pmatrix}
h^{(+)}\\
h^{(0)}\\
h^{(-)}
\end{pmatrix}.
\tag{2.6}
\]

---

# 3. Weighted incidence matrix and TT mass matrix

Define

\[
B
=
\begin{pmatrix}
1/M_+ & -1/M_0 & 0\\[4pt]
0 & 1/M_0 & -1/M_-
\end{pmatrix},
\tag{3.1}
\]

and

\[
W
=
\begin{pmatrix}
w_L & 0\\
0 & w_R
\end{pmatrix}.
\tag{3.2}
\]

The TT mass matrix is the weighted graph Laplacian

\[
\boxed{
\mathsf L
=
B^{\mathsf T}WB.
}
\tag{3.3}
\]

Explicitly,

\[
\boxed{
\mathsf L
=
\begin{pmatrix}
w_L/M_+^2
&
-w_L/(M_+M_0)
&
0
\\[5pt]
-w_L/(M_+M_0)
&
(w_L+w_R)/M_0^2
&
-w_R/(M_0M_-)
\\[5pt]
0
&
-w_R/(M_0M_-)
&
w_R/M_-^2
\end{pmatrix}.
}
\tag{3.4}
\]

Since \(W\) is positive definite,

\[
\mathsf L\succeq0.
\tag{3.5}
\]

Because the graph is connected,

\[
\operatorname{rank}B=2,
\tag{3.6}
\]

so

\[
\operatorname{rank}\mathsf L=2.
\tag{3.7}
\]

There is one null mode and two positive massive modes.

---

# 4. Universal massless mode

Solve

\[
Bv_0=0.
\tag{4.1}
\]

The equations are

\[
\frac{v_{0,+}}{M_+}
=
\frac{v_{0,0}}{M_0}
=
\frac{v_{0,-}}{M_-}.
\tag{4.2}
\]

Therefore

\[
\boxed{
v_0
=
\frac{1}{N}
\begin{pmatrix}
M_+\\
M_0\\
M_-
\end{pmatrix},
}
\tag{4.3}
\]

where

\[
\boxed{
N^2
=
M_+^2+M_0^2+M_-^2.
}
\tag{4.4}
\]

The universal massless graviton is

\[
H_0
=
\frac{
M_+h^{(+)}
+
M_0h^{(0)}
+
M_-h^{(-)}
}{
N
}.
\tag{4.5}
\]

---

# 5. Exact nonzero eigenvalues

Instead of diagonalizing the \(3\times3\) matrix directly, diagonalize the \(2\times2\) edge-space matrix

\[
\mathsf K
=
W^{1/2}BB^{\mathsf T}W^{1/2}.
\tag{5.1}
\]

Define

\[
A
=
w_L
\left(
\frac{1}{M_+^2}
+
\frac{1}{M_0^2}
\right),
\tag{5.2}
\]

\[
C
=
w_R
\left(
\frac{1}{M_0^2}
+
\frac{1}{M_-^2}
\right),
\tag{5.3}
\]

\[
D
=
\frac{\sqrt{w_Lw_R}}{M_0^2}.
\tag{5.4}
\]

Then

\[
\boxed{
\mathsf K
=
\begin{pmatrix}
A & -D\\
-D & C
\end{pmatrix}.
}
\tag{5.5}
\]

The two nonzero TT eigenvalues are

\[
\boxed{
\lambda_\pm
=
\frac{
A+C
\pm
\sqrt{
(A-C)^2+4D^2
}
}{
2
}.
}
\tag{5.6}
\]

Define

\[
\boxed{
\Delta
=
\lambda_+-\lambda_-
=
\sqrt{
(A-C)^2+4D^2
}.
}
\tag{5.7}
\]

The physical masses are

\[
\boxed{
m_\pm=\sqrt{\lambda_\pm}.
}
\tag{5.8}
\]

Because \(w_L,w_R,M_i^2>0\),

\[
\lambda_+>\lambda_->0.
\tag{5.9}
\]

The product is

\[
\boxed{
\lambda_+\lambda_-
=
\frac{
w_Lw_R
\left(
M_+^2+M_0^2+M_-^2
\right)
}{
M_+^2M_0^2M_-^2
}
=
\frac{
w_Lw_RN^2
}{
M_+^2M_0^2M_-^2
}.
}
\tag{5.10}
\]

---

# 6. Exact massive eigenvectors

For a nonzero eigenvalue \(\lambda\), define the normalized edge-space vector

\[
u_\lambda
=
\frac{1}{
\sqrt{
D^2+(A-\lambda)^2
}
}
\begin{pmatrix}
D\\
A-\lambda
\end{pmatrix}.
\tag{6.1}
\]

It satisfies

\[
\mathsf K u_\lambda
=
\lambda u_\lambda.
\tag{6.2}
\]

The corresponding normalized vertex-space eigenvector is

\[
\boxed{
v_\lambda
=
\frac{1}{\sqrt{\lambda}}
B^{\mathsf T}
W^{1/2}
u_\lambda.
}
\tag{6.3}
\]

Its endpoint matter charges are

\[
\boxed{
c_\lambda
=
\begin{pmatrix}
v_{\lambda,+}/M_+\\
v_{\lambda,-}/M_-
\end{pmatrix}
=
\frac{1}{\sqrt{\lambda}}
\begin{pmatrix}
\sqrt{w_L}\,u_{\lambda,1}/M_+^2\\[4pt]
-\sqrt{w_R}\,u_{\lambda,2}/M_-^2
\end{pmatrix}.
}
\tag{6.4}
\]

The massless endpoint charge vector is

\[
\boxed{
c_0
=
\frac{1}{N}
\begin{pmatrix}
1\\
1
\end{pmatrix}.
}
\tag{6.5}
\]

---

# 7. Exact spectral response matrix

Let the endpoint matter sectors couple minimally:

\[
\mathcal L_{\rm src}
=
\frac12
\left(
\frac{h^{(+)}_{\mu\nu}}{M_+}T_+^{\mu\nu}
+
\frac{h^{(-)}_{\mu\nu}}{M_-}T_-^{\mu\nu}
\right).
\tag{7.1}
\]

The static linear response matrix is

\[
\boxed{
\boldsymbol{\mathcal G}(r)
=
\frac{G_\star}{4\pi r}
\left[
c_0c_0^{\mathsf T}
+
\zeta
e^{-m_-r}
c_-c_-^{\mathsf T}
+
\zeta
e^{-m_+r}
c_+c_+^{\mathsf T}
\right].
}
\tag{7.2}
\]

The coefficient

\[
\zeta=\frac43
\tag{7.3}
\]

is the standard linear Fierz-Pauli nonrelativistic projector weight of a massive spin-2 exchange relative to the massless spin-2 exchange.

Equation (7.2) is the exact \(2\times2\) source-response matrix up to the common normalization \(G_\star\).

---

# 8. Closed-form cross-sector coefficient

A compact derivation uses the resolvent.

Let

\[
z=k^2.
\tag{8.1}
\]

The endpoint cross-resolvent is

\[
\mathcal R_{+-}(z)
=
\frac{1}{M_+M_-}
\left[
(z\mathbb I+\mathsf L)^{-1}
\right]_{+-}.
\tag{8.2}
\]

Direct inversion gives

\[
\boxed{
\mathcal R_{+-}(z)
=
\frac{
w_Lw_R
}{
M_+^2M_0^2M_-^2
}
\frac{1}{
z(z+\lambda_-)(z+\lambda_+)
}.
}
\tag{8.3}
\]

Using (5.10), partial fractions yield

\[
\boxed{
\mathcal R_{+-}(z)
=
\frac{1}{N^2}
\left[
\frac{1}{z}
-
\frac{\lambda_+}{\Delta}
\frac{1}{z+\lambda_-}
+
\frac{\lambda_-}{\Delta}
\frac{1}{z+\lambda_+}
\right].
}
\tag{8.4}
\]

Including the Fierz-Pauli projector weight for the two massive terms gives the real-space cross coefficient

\[
\boxed{
\mathcal G_{+-}(r)
=
\frac{
G_\star
}{
4\pi r\,N^2
}
F(r),
}
\tag{8.5}
\]

with

\[
\boxed{
F(r)
=
1
-
\zeta
\frac{\lambda_+}{\Delta}
e^{-m_-r}
+
\zeta
\frac{\lambda_-}{\Delta}
e^{-m_+r}.
}
\tag{8.6}
\]

---

# 9. Unique sign-change theorem

## Theorem

For

\[
\zeta>1,
\qquad
\lambda_+>\lambda_->0,
\tag{9.1}
\]

the function \(F(r)\) in (8.6) has exactly one positive zero.

## Proof

At the origin,

\[
F(0)
=
1
-
\zeta
\frac{\lambda_+-\lambda_-}{\Delta}
=
1-\zeta
<0.
\tag{9.2}
\]

At infinity,

\[
\lim_{r\to\infty}F(r)=1>0.
\tag{9.3}
\]

Differentiate:

\[
F'(r)
=
\frac{\zeta}{\Delta}
\left[
\lambda_+m_-
e^{-m_-r}
-
\lambda_-m_+
e^{-m_+r}
\right].
\tag{9.4}
\]

The ratio of the first positive term to the second is

\[
\frac{
\lambda_+m_-e^{-m_-r}
}{
\lambda_-m_+e^{-m_+r}
}
=
\sqrt{
\frac{\lambda_+}{\lambda_-}
}
e^{(m_+-m_-)r}
>1.
\tag{9.5}
\]

Therefore

\[
F'(r)>0
\quad
\text{for all}
\quad
r\ge0.
\tag{9.6}
\]

So \(F\) is strictly increasing.

Since it starts negative and ends positive, it has one and only one positive zero.

\[
\boxed{
\exists!\, r_c>0:
F(r_c)=0.
}
\tag{9.7}
\]

QED.

---

# 10. Bounds on the repulsive interval

Because

\[
e^{-m_+r}<e^{-m_-r}
\quad
\text{for}
\quad
r>0,
\tag{10.1}
\]

and

\[
\frac{\lambda_+}{\Delta}
-
\frac{\lambda_-}{\Delta}
=
1,
\tag{10.2}
\]

one has

\[
F(r)
<
1
-
\zeta e^{-m_-r}.
\tag{10.3}
\]

Therefore

\[
F\!\left(
\frac{\ln\zeta}{m_-}
\right)<0.
\tag{10.4}
\]

Since \(F\) is increasing,

\[
\boxed{
r_c
>
\frac{\ln\zeta}{m_-}.
}
\tag{10.5}
\]

Also,

\[
F(r)
>
1
-
\zeta
\frac{\lambda_+}{\Delta}
e^{-m_-r}.
\tag{10.6}
\]

Hence

\[
F\!\left[
\frac{1}{m_-}
\ln\!\left(
\zeta
\frac{\lambda_+}{\Delta}
\right)
\right]
>0.
\tag{10.7}
\]

Therefore

\[
\boxed{
r_c
<
\frac{1}{m_-}
\ln\!\left(
\zeta
\frac{\lambda_+}{\Delta}
\right).
}
\tag{10.8}
\]

Combining:

\[
\boxed{
\frac{\ln\zeta}{m_-}
<
r_c
<
\frac{1}{m_-}
\ln\!\left(
\zeta
\frac{\lambda_+}{\Delta}
\right).
}
\tag{10.9}
\]

---

# 11. Interpretation of the trimetric bounds

For the Fierz-Pauli value

\[
\zeta=\frac43,
\tag{11.1}
\]

the lower bound is

\[
r_c
>
\frac{\ln(4/3)}{m_-}
\simeq
\frac{0.2876820725}{m_-}.
\tag{11.2}
\]

The repulsive range is broadened primarily by:

1. making \(m_-\) small;
2. reducing \(\Delta\), which increases \(\lambda_+/\Delta\).

A near-degenerate pair

\[
\lambda_+\approx\lambda_-
\tag{11.3}
\]

can enlarge the upper bound.

However, such tuning must be audited for:

- strong coupling;
- Vainshtein scales;
- cosmological stability;
- observational graviton-mass constraints.

---

# 12. Recovery of the symmetric Iteration 6 result

Set

\[
M_+=M_0=M_-=M,
\tag{12.1}
\]

\[
w_L=w_R=w.
\tag{12.2}
\]

Then

\[
\lambda_-=w/M^2,
\qquad
\lambda_+=3w/M^2.
\tag{12.3}
\]

With

\[
m^2=w/M^2,
\tag{12.4}
\]

the cross bracket becomes

\[
F(r)
=
1
-
2e^{-mr}
+
\frac23
e^{-\sqrt3\,mr}.
\tag{12.5}
\]

Its root is

\[
mr_c
=
0.4094522809\ldots
\tag{12.6}
\]

Thus

\[
\boxed{
r_c
=
\frac{
0.4094522809\ldots
}{
m
}.
}
\tag{12.7}
\]

This matches Iteration 6.

---

# 13. Minimal scalar repair in the general tree

Add a healthy massless scalar \(\chi\) with source vector

\[
q_\chi
=
\begin{pmatrix}
1\\
-1
\end{pmatrix}.
\tag{13.1}
\]

Its static response is

\[
\boldsymbol{\mathcal G}_\chi(r)
=
\frac{
\Gamma_\chi
}{
4\pi r
}
\begin{pmatrix}
1&-1\\
-1&1
\end{pmatrix},
\qquad
\Gamma_\chi>0.
\tag{13.2}
\]

At large distance the trimetric Yukawa modes vanish, so

\[
\boldsymbol{\mathcal G}_{\rm total}(r)
\longrightarrow
\frac{1}{4\pi r}
\left[
\frac{G_\star}{N^2}
\begin{pmatrix}
1&1\\
1&1
\end{pmatrix}
+
\Gamma_\chi
\begin{pmatrix}
1&-1\\
-1&1
\end{pmatrix}
\right].
\tag{13.3}
\]

The asymptotic cross coefficient is

\[
\mathcal G_{+-}^{(\infty)}
=
\frac{1}{4\pi r}
\left(
\frac{G_\star}{N^2}
-
\Gamma_\chi
\right).
\tag{13.4}
\]

Therefore universal long-range JANUS repulsion requires

\[
\boxed{
\Gamma_\chi
>
\frac{G_\star}{N^2}.
}
\tag{13.5}
\]

The same-sector coefficient remains positive:

\[
\mathcal G_{++}^{(\infty)}
=
\frac{1}{4\pi r}
\left(
\frac{G_\star}{N^2}
+
\Gamma_\chi
\right)
>0.
\tag{13.6}
\]

---

# 14. Trimetric verdict

| Item | Result |
|---|---|
| Architecture | General three-site healthy trimetric tree |
| Kinetic scales | \(M_+,M_0,M_->0\) |
| Edge weights | \(w_L,w_R>0\) |
| Spectrum | One massless and two massive spin-2 modes |
| Exact massive eigenvalues | Eq. (5.6) |
| Exact eigenvectors | Eq. (6.3) |
| Exact response matrix | Eq. (7.2) |
| Exact cross coefficient | Eq. (8.5) |
| Repulsive interval | Unique finite interval \(0<r<r_c\) |
| Transition-radius bounds | Eq. (10.9) |
| Asymptotics | Cross-sector attraction returns |
| Smallest clean repair | One massless canonical opposite-charge scalar |
| Verdict | Retained building block, insufficient alone |

---

# Part II — Quantitative SVT audit

# 15. Concrete dual-sector Einstein-scalar-aether model

## 15.1. Fields

Use:

\[
g_{\mu\nu},
\qquad
A^\mu,
\qquad
\phi,
\qquad
\lambda,
\qquad
\psi_+,
\qquad
\psi_-,
\qquad
\mathcal A_\mu.
\tag{15.1}
\]

The vector obeys

\[
A_\mu A^\mu=-1
\tag{15.2}
\]

in the mostly-plus convention.

## 15.2. Aether kinetic tensor

Define

\[
K^{\alpha\beta}{}_{\mu\nu}
=
c_1g^{\alpha\beta}g_{\mu\nu}
+
c_2\delta^\alpha_\mu\delta^\beta_\nu
+
c_3\delta^\alpha_\nu\delta^\beta_\mu
-
c_4A^\alpha A^\beta g_{\mu\nu}.
\tag{15.3}
\]

The exact sign of the \(c_4\) term depends on convention.  
All observable formulas below use the standard Einstein-aether combinations

\[
c_{13}=c_1+c_3,
\qquad
c_{14}=c_1+c_4,
\qquad
c_{123}=c_1+c_2+c_3.
\tag{15.4}
\]

## 15.3. Einstein-frame action

Take

\[
\boxed{
\begin{aligned}
S_{\rm SVT}
={}&
\int d^4x\sqrt{-g}
\Bigg[
\frac{M_{\rm P}^2}{2}R
-
\frac12(\nabla\phi)^2
-
V(\phi)
\\
&\qquad
-
\frac{M_{\rm P}^2}{2}
K^{\alpha\beta}{}_{\mu\nu}
\nabla_\alpha A^\mu
\nabla_\beta A^\nu
+
\lambda(A_\mu A^\mu+1)
\Bigg]
\\
&+
S_+\!\left[
e^{+2\alpha\phi/M_{\rm P}}
\hat g_{\mu\nu},
\psi_+
\right]
+
S_-\!\left[
e^{-2\alpha\phi/M_{\rm P}}
\hat g_{\mu\nu},
\psi_-
\right]
\\
&+
S_{\rm EM}\!\left[
\hat g_{\mu\nu},
\mathcal A_\mu
\right],
\end{aligned}
}
\tag{15.5}
\]

where

\[
\boxed{
\hat g_{\mu\nu}
=
g_{\mu\nu}
+
B A_\mu A_\nu.
}
\tag{15.6}
\]

Interpretation:

- \(g_{\mu\nu}\): Einstein-frame metric;
- \(\phi\): opposite-charge scalar mediator;
- \(A^\mu\): dynamical preferred-frame field;
- \(\hat g_{\mu\nu}\): common aether-disformal metric seen by photons before sectoral conformal rescaling;
- \(+\) and \(-\) sectors: opposite scalar charges.

The model is intentionally minimal.  
It is not claimed to be viable yet.

---

# 16. Unscreened scalar-force matrix

Normalize the physical scalar charge so the static scalar correction to Newtonian exchange is \(\alpha_s\alpha_t\).

Choose

\[
\alpha_+=+\alpha,
\qquad
\alpha_-=-\alpha.
\tag{16.1}
\]

For a scalar mass \(m_\phi\),

\[
\boxed{
\boldsymbol G_{\rm eff}(r)
=
G_T
\left[
\begin{pmatrix}
1&1\\
1&1
\end{pmatrix}
+
\alpha^2e^{-m_\phi r}
\begin{pmatrix}
1&-1\\
-1&1
\end{pmatrix}
\right]
}
\tag{16.2}
\]

in the simplest shared-tensor-channel limit.

Therefore

\[
G_{++}(r)
=
G_T
\left[
1+\alpha^2e^{-m_\phi r}
\right],
\tag{16.3}
\]

\[
\boxed{
G_{+-}(r)
=
G_T
\left[
1-\alpha^2e^{-m_\phi r}
\right].
}
\tag{16.4}
\]

Same-sector attraction is automatic.

Cross-sector repulsion requires

\[
\alpha^2e^{-m_\phi r}>1.
\tag{16.5}
\]

Universal long-range repulsion requires

\[
\boxed{
m_\phi=0
\quad
\text{or a cosmologically enormous range},
}
\tag{16.6}
\]

and

\[
\boxed{
\alpha^2>1.
}
\tag{16.7}
\]

---

# 17. Cassini scalar bound

For the ordinary massless or sufficiently long-range scalar-tensor subsector, the visible-sector PPN parameter is

\[
\boxed{
\gamma_{\rm vis}(r)
=
\frac{
1-\alpha^2e^{-m_\phi r}
}{
1+\alpha^2e^{-m_\phi r}
}.
}
\tag{17.1}
\]

Hence

\[
\gamma_{\rm vis}-1
=
-\frac{
2\alpha^2e^{-m_\phi r}
}{
1+\alpha^2e^{-m_\phi r}
}.
\tag{17.2}
\]

For weak coupling,

\[
|\gamma_{\rm vis}-1|
\simeq
2\alpha^2e^{-m_\phi r}.
\tag{17.3}
\]

The Cassini radio-science result is

\[
\gamma
=
1+
(2.1\pm2.3)\times10^{-5}.
\tag{17.4}
\]

At order of magnitude, an unscreened scalar active over Solar-System distances must satisfy

\[
\boxed{
\alpha^2e^{-m_\phi r_{\rm Cassini}}
\lesssim
10^{-5}.
}
\tag{17.5}
\]

For a massless unscreened scalar:

\[
\boxed{
|\alpha|
\lesssim
\text{a few}\times10^{-3}.
}
\tag{17.6}
\]

Compare this with the universal-repulsion requirement

\[
\alpha^2>1.
\tag{17.7}
\]

They are incompatible by roughly five orders of magnitude in \(\alpha^2\).

## Result

\[
\boxed{
\text{An unscreened long-range scalar strong enough to reverse the graviton channel is locally excluded.}
}
\tag{17.8}
\]

This does not exclude a screened, environment-dependent, scale-dependent, or nonlocally projected scalar sector.

---

# 18. MICROSCOPE weak-equivalence-principle bound

If scalar charges depend on composition, write

\[
\alpha_A,
\qquad
\alpha_B,
\qquad
\alpha_E
\tag{18.1}
\]

for two laboratory materials and the Earth.

The scalar contribution to differential free fall is approximately

\[
\eta_{AB}
\simeq
\alpha_E
\left(
\alpha_A-\alpha_B
\right)
\tag{18.2}
\]

in the weak-coupling long-range limit.

MICROSCOPE reported

\[
\boxed{
\eta({\rm Ti,Pt})
=
\left[
-1.5
\pm2.3_{\rm stat}
\pm1.5_{\rm syst}
\right]
\times10^{-15}.
}
\tag{18.3}
\]

Therefore a visible-sector scalar must be:

1. nearly composition universal;
2. screened in the local environment;
3. sufficiently short-ranged locally;
4. or some combination of the above.

A universal scalar avoids the leading composition-dependent WEP bound.  
It does **not** evade Cassini or strong-field constraints.

---

# 19. Aether preferred-frame PPN parameters

For the pure Einstein-aether benchmark, Foster and Jacobson found

\[
\gamma=\beta=1,
\tag{19.1}
\]

while the preferred-frame parameters are

\[
\boxed{
\alpha_1
=
-\frac{
8(c_3^2+c_1c_4)
}{
2c_1-c_1^2+c_3^2
},
}
\tag{19.2}
\]

and

\[
\boxed{
\begin{aligned}
\alpha_2
={}&
\frac{
(2c_{13}-c_{14})^2
}{
c_{123}(2-c_{14})
}
\\
&-
\frac{
12c_3c_{13}
+
2c_1c_{14}(1-2c_{14})
+
(c_1^2-c_3^2)
(4-6c_{13}+7c_{14})
}{
(2-c_{14})
(2c_1-c_1^2+c_3^2)
}.
\end{aligned}
}
\tag{19.3}
\]

Their benchmark preferred-frame constraints were

\[
|\alpha_1|
\lesssim
10^{-4},
\tag{19.4}
\]

\[
|\alpha_2|
\lesssim
4\times10^{-7}.
\tag{19.5}
\]

The full JANUS-inspired SVT model is not identical to pure Einstein-aether theory.  
Its PPN parameters must be recomputed because of:

- the scalar;
- the sectoral conformal metrics;
- the disformal photon metric;
- possible screening.

Nevertheless, (19.2)–(19.5) are mandatory benchmark conditions for the aether subsector.

---

# 20. GW170817 tensor-speed constraint

The joint GW170817 / GRB 170817A observation constrained the tensor-wave speed relative to the electromagnetic speed to the approximate range

\[
-3\times10^{-15}
<
\frac{c_{\rm GW}-c_\gamma}{c_\gamma}
<
7\times10^{-16}.
\tag{20.1}
\]

In Einstein-aether theory,

\[
\boxed{
c_T^2
=
\frac{1}{1-c_{13}}.
}
\tag{20.2}
\]

If photons couple directly to \(g_{\mu\nu}\), this implies

\[
\boxed{
|c_{13}|
\lesssim
10^{-15}.
}
\tag{20.3}
\]

In the present SVT prototype, photons see

\[
\hat g_{\mu\nu}
=
g_{\mu\nu}
+
BA_\mu A_\nu.
\tag{20.4}
\]

On a Minkowski background with

\[
A_\mu=(-1,0,0,0),
\tag{20.5}
\]

one has

\[
d\hat s^2
=
-(1-B)dt^2
+
d\mathbf x^2.
\tag{20.6}
\]

Therefore

\[
\boxed{
c_\gamma^2
=
1-B.
}
\tag{20.7}
\]

The observable tensor-to-photon speed ratio is

\[
\boxed{
\frac{c_T^2}{c_\gamma^2}
=
\frac{1}{
(1-c_{13})(1-B)
}.
}
\tag{20.8}
\]

GW170817 therefore requires

\[
\boxed{
(1-c_{13})(1-B)
=
1
+
O(10^{-15}).
}
\tag{20.9}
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
\tag{20.10}
\]

## Result

The vector-disformal photon channel is not free to roam.

A large present-day photon-cone shift is ruled out unless the tensor cone is aligned with it to extraordinary precision.

---

# 21. Strong-field pulsar constraints

The vector sector is also constrained by compact binaries.

A 2021 analysis extended binary-pulsar bounds into the region of Einstein-aether parameter space still viable after GW170817.

A May 2026 preprint using precision timing of PSR J1738+0333 reports the most stringent strong-field bounds from a single binary pulsar system to date.

Therefore a JANUS-inspired SVT theory must calculate:

- neutron-star sensitivities;
- dipole radiation;
- conservative preferred-frame effects;
- dissipative modifications;
- scalarization or vectorization effects.

A model that passes Solar-System tests can still fail in the strong-field regime.

---

# 22. Screening is compulsory, not optional

The quantitative conflict is now explicit.

Universal scalar-driven JANUS repulsion wants

\[
\alpha^2>1.
\tag{22.1}
\]

Unscreened Solar-System gravity wants approximately

\[
\alpha^2
e^{-m_\phi r_{\rm Cassini}}
\lesssim10^{-5}.
\tag{22.2}
\]

Therefore a viable dual-sector SVT theory requires a mechanism such as:

- chameleon screening;
- symmetron screening;
- k-mouflage;
- Vainshtein-type derivative screening;
- environmental decoupling;
- a nonlocal projection suppressing local coupling;
- a scale-dependent effective charge.

The screening action must be written explicitly and audited for:

- stability;
- laboratory tests;
- Solar-System tests;
- galaxy dynamics;
- void dynamics;
- CMB;
- structure growth.

---

# 23. Quantitative SVT verdict

| Item | Result |
|---|---|
| Architecture | Einstein-scalar-aether with opposite sectoral conformal charges |
| Universal scalar repulsion threshold | \(\alpha^2>1\) in shared-tensor normalization |
| Cassini unscreened bound | \(\alpha^2e^{-m_\phi r_{\rm Cassini}}\lesssim10^{-5}\) |
| WEP requirement | Composition universality or screening |
| Aether preferred-frame conditions | \(\alpha_1,\alpha_2\) must satisfy tight bounds |
| Tensor speed | Cone matching at order \(10^{-15}\) |
| Strong-field requirement | Binary-pulsar sensitivities and radiation channels |
| Lensing | Possible through aether-disformal physical metric, but tightly constrained |
| Verdict | Open only as a screened or scale-dependent theory |

---

# Part III — Fold-kernel and brane continuation

# 24. Causal parent-mediator fold kernel

## 24.1. Parent action

Let a stable parent mediator \(\Xi\) couple to fold currents

\[
J_+,
\qquad
J_-.
\tag{24.1}
\]

Take

\[
\boxed{
S_\Xi
=
\frac12
\langle
\Xi,
\mathcal P\Xi
\rangle
+
\langle
\Xi,
J_+-J_-
\rangle.
}
\tag{24.2}
\]

The parent equation is

\[
\mathcal P\Xi
=
-(J_+-J_-).
\tag{24.3}
\]

Formally,

\[
\Xi
=
-\mathcal P^{-1}
(J_+-J_-).
\tag{24.4}
\]

Substitution gives

\[
\boxed{
S_{\rm eff}
=
-\frac12
\left\langle
J_+-J_-,
\mathcal P^{-1}
(J_+-J_-)
\right\rangle.
}
\tag{24.5}
\]

The source-space matrix is exactly

\[
\boxed{
Q_{\rm fold}
=
\begin{pmatrix}
1&-1\\
-1&1
\end{pmatrix}.
}
\tag{24.6}
\]

## 24.2. Static flat-space example

For

\[
\mathcal P
=
-\Box+m_\Xi^2,
\tag{24.7}
\]

the static Green function is

\[
G_\Xi(r)
=
\frac{
e^{-m_\Xi r}
}{
4\pi r
}.
\tag{24.8}
\]

Therefore

\[
\boxed{
\boldsymbol{\mathcal G}_{\rm fold}(r)
=
G_\Xi(r)
Q_{\rm fold}.
}
\tag{24.9}
\]

A massless parent mediator yields universal long-range JANUS-style interaction.

## 24.3. Causal prescription

The effective action naturally contains a symmetric kernel.

A causal equation requires a retarded prescription.

A retarded kernel

\[
G_{\rm ret}(x,y)
\tag{24.10}
\]

is not symmetric under exchange of \(x,y\).

Therefore a causal effective theory should be derived using:

- an in-in / Schwinger-Keldysh effective action;
- a local parent theory evolved causally;
- or a post-variation retarded prescription justified by the parent initial-value problem.

## Verdict

**The parent-mediator fold route remains one of the cleanest faithful or near-faithful JANUS extensions.**

Its next decisive step is to specify the geometric relation between folds and the photon coupling.

---

# 25. Two-brane tensor-plus-radion tension

For two branes, write the static response schematically as

\[
\boxed{
\boldsymbol{\mathcal G}_{\rm brane}(r)
=
\frac{G_0}{r}
\begin{pmatrix}
1&1\\
1&1
\end{pmatrix}
+
\sum_{n\ge1}
\frac{
e^{-m_nr}
}{
r
}
v_nv_n^{\mathsf T}
+
\frac{
G_\rho e^{-m_\rho r}
}{
r
}
\beta\beta^{\mathsf T}.
}
\tag{25.1}
\]

Here:

- \(G_0>0\): tensor zero-mode strength;
- \(v_n\): Kaluza-Klein brane-coupling vectors;
- \(\rho\): radion;
- \(\beta=(\beta_+,\beta_-)^{\mathsf T}\): radion brane-charge vector.

If

\[
\beta_+\beta_-<0,
\tag{25.2}
\]

the radion cross contribution is repulsive.

However, if

\[
m_\rho>0,
\tag{25.3}
\]

then

\[
e^{-m_\rho r}\to0
\quad
\text{as}
\quad
r\to\infty.
\tag{25.4}
\]

The attractive tensor zero mode survives.

Universal long-range JANUS repulsion therefore requires:

1. a massless or ultralight radion;
2. radion cross strength exceeding \(G_0\);
3. decoupling of the tensor zero mode;
4. or another massless opposite-charge bulk mediator.

But an unscreened massless radion behaves like a long-range scalar-tensor force and is locally constrained.

## Result

The two-brane route contains the same basic tension as the SVT route:

> The mode capable of restoring long-range JANUS repulsion is also the mode that must be screened or hidden locally.

---

# 26. Updated cross-branch design rule

The healthy-mediator rule now has a quantitative extension.

For mediator modes \(n\),

\[
\boldsymbol{\mathcal G}(r)
=
\sum_n
G_n(r)
q_nq_n^{\mathsf T}.
\tag{26.1}
\]

To obtain universal asymptotic JANUS repulsion, at least one **non-decaying** mode must have opposite sector charges:

\[
q_{n,+}q_{n,-}<0.
\tag{26.2}
\]

A purely massive opposite-charge mode can produce only finite-range repulsion.

Thus:

\[
\boxed{
\text{Universal JANUS repulsion requires a massless, ultralight, or nonlocally projected opposite-charge channel.}
}
\tag{26.3}
\]

That channel must then be reconciled with local gravity tests.

---

# 27. Registry updates

## A6 — General tree trimetric gravity

| Field | Updated record |
|---|---|
| Status | Fully diagonalized for arbitrary positive \(M_i,w_e\) |
| New theorem | Exactly one finite linear cross-repulsion interval for \(\zeta>1\) |
| New formulas | Eqs. (5.6), (7.2), (8.5), (10.9) |
| Main blocker | Asymptotic massless attraction |
| Next step | Cosmological background and Vainshtein audit |

## B9/B10 — Dual-sector SVT

| Field | Updated record |
|---|---|
| Status | Quantitative local constraints added |
| New theorem | Unscreened universal scalar repulsion conflicts with Cassini |
| New condition | Photon/tensor cone matching Eq. (20.9) |
| Main blocker | Screening and strong-field constraints |
| Next step | Write an explicit screened action and derive full PPN parameters |

## D5/F1 — Fold kernel

| Field | Updated record |
|---|---|
| Status | Parent-mediator model explicit |
| New formula | Eq. (24.5) |
| Main blocker | Causal and geometric implementation |
| Next step | In-in causal derivation |

## E4 — Stabilized two-brane model

| Field | Updated record |
|---|---|
| Status | Tensor-plus-radion asymptotic tension explicit |
| Main blocker | Massless repulsive radion versus local scalar constraints |
| Next step | Stabilized toy model with screened or projected radion |

---

# 28. Iteration 8 work package

## Iteration 8 — Screened opposite-charge mediator and cosmological viability

### Workstream A — Screened SVT completion

Choose one explicit screening mechanism.

Recommended first branch:

\[
\text{k-mouflage or chameleon scalar}
+
\text{aether cone alignment}.
\]

Then derive:

1. full screened scalar action;
2. environmental effective mass or kinetic suppression;
3. local solution around the Sun;
4. Cassini-safe parameter region;
5. galaxy and void unscreening conditions;
6. two-sector force matrix;
7. photon lensing kernel;
8. tensor-speed alignment.

### Workstream B — Trimetric cosmology

For the general tree trimetric model:

1. derive proportional FLRW branches;
2. calculate background Friedmann equations;
3. derive tensor perturbations on FLRW;
4. identify Higuchi-like and gradient-stability conditions;
5. compare the massive-mode ranges with the repulsive-window bounds.

### Workstream C — Fold-kernel causality

1. formulate the parent mediator on an explicit two-fold geometry;
2. derive the in-in effective action;
3. obtain the retarded kernel;
4. calculate the static and cosmological kernels;
5. compare local screening requirements with the SVT route.

---

# 29. Principal source notes

## Trimetric and multigravity graph structure

- James H. C. Scargill, Johannes Noller, and Pedro G. Ferreira,  
  *Cycles of interactions in multi-gravity theories*  
  <https://arxiv.org/abs/1410.7774>

- James H. C. Scargill and Johannes Noller,  
  *Strong-coupling scales and the graph structure of multi-gravity theories*  
  <https://arxiv.org/abs/1511.02877>

- Joakim Flinckman and S. F. Hassan,  
  *On the Uniqueness of Ghost-Free Multi-Gravity — II: Constraining antisymmetrised multi spin-2 interactions*  
  <https://arxiv.org/abs/2604.07625>

## Scalar-tensor PPN

- Manuel Hohmann, Laur Järv, Piret Kuusk, and Erik Randla,  
  *Post-Newtonian parameters \(\gamma\) and \(\beta\) of scalar-tensor gravity with a general potential*  
  <https://arxiv.org/abs/1309.0031>

- Manuel Hohmann et al.,  
  *Post-Newtonian parameter \(\gamma\) for multiscalar-tensor gravity with a general potential*  
  <https://arxiv.org/abs/1607.02356>

## Cassini

- Bruno Bertotti, Luciano Iess, and Paolo Tortora,  
  *A test of general relativity using radio links with the Cassini spacecraft*  
  *Nature* 425, 374–376 (2003).  
  <https://ui.adsabs.harvard.edu/abs/2003Natur.425..374B>

## MICROSCOPE

- Pierre Touboul et al.,  
  *MICROSCOPE Mission: Final Results of the Test of the Equivalence Principle*  
  <https://arxiv.org/abs/2209.15487>

## Einstein-aether PPN

- Brendan Z. Foster and Ted Jacobson,  
  *Post-Newtonian parameters and constraints on Einstein-aether theory*  
  <https://arxiv.org/abs/gr-qc/0509083>

## GW170817

- B. P. Abbott et al., LIGO Scientific Collaboration, Virgo Collaboration, Fermi GBM, and INTEGRAL,  
  *Gravitational Waves and Gamma-rays from a Binary Neutron Star Merger: GW170817 and GRB 170817A*  
  <https://arxiv.org/abs/1710.05834>

- Jacob Oost, Shinji Mukohyama, and Anzhong Wang,  
  *Constraints on Einstein-aether theory after GW170817*  
  <https://arxiv.org/abs/1802.04303>

## Pulsars and strong-field aether constraints

- Toral Gupta et al.,  
  *New binary pulsar constraints on Einstein-æther theory after GW170817*  
  <https://arxiv.org/abs/2104.04596>

- Massimo Vaglio et al.,  
  *Constraints on Einstein-aether gravity from the precision timing of PSR J1738+0333*  
  <https://arxiv.org/abs/2605.01436>

## Fold kernels and nonlocal effective actions

- A. O. Barvinsky,  
  *Nonlocal action for long-distance modifications of gravity theory*  
  <https://arxiv.org/abs/hep-th/0304229>

- Sergio Hernández-Cuenca,  
  *Wormholes and Factorization in Exact Effective Theory*  
  <https://arxiv.org/abs/2404.10035>

## Two-brane route

- Lisa Randall and Raman Sundrum,  
  *A Large Mass Hierarchy from a Small Extra Dimension*  
  <https://arxiv.org/abs/hep-ph/9905221>

- Walter D. Goldberger and Mark B. Wise,  
  *Modulus Stabilization with Bulk Fields*  
  <https://arxiv.org/abs/hep-ph/9907447>

---

# 30. Final assessment

Iteration 7 converts the leading open branches into a sharper decision tree.

The generalized trimetric result is now exact:

- any healthy three-site tree has one finite linear repulsive interval;
- the interval is unique;
- the asymptotic massless graviton restores attraction;
- the interval can be widened only by lowering the lighter massive scale or tuning the massive spectrum.

The SVT result is equally sharp:

- a massless opposite-charge scalar is the smallest clean asymptotic repair;
- an unscreened scalar strong enough to reverse gravity is excluded locally;
- screening or scale dependence is mandatory;
- an aether-disformal photon metric can address lensing only while respecting a \(10^{-15}\)-level cone-matching constraint.

The next iteration must stop treating screening as a word and turn it into equations.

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


---

# Annex A

# JANUS Project — Iteration 2 Annex A

## Detailed disposition of candidate covariant action families

**Project:** JANUS  
**Parent document:** *Iteration 2 — Candidate covariant interaction actions: classification, integrability audit, and kinetic-sign test*  
**Annex:** A  
**Date:** 2026-05-30  
**Purpose:** Explain in depth why each candidate action family is excluded, conditionally excluded, insufficient as stated, or retained as an open extension route.

---

# A.1. Why this annex is necessary

The phrase “rule out” can conceal several logically different conclusions.

A theory may fail because it is mathematically inconsistent. It may instead be internally consistent but incapable of reproducing the Janus interaction law. A third possibility is that the proposal is too incomplete to evaluate. These cases must not be mixed together.

This annex therefore uses four verdicts.

| Verdict | Meaning |
|---|---|
| **Excluded as a direct Janus completion** | The family cannot reproduce the required Janus architecture or force law under its stated assumptions. |
| **Conditionally excluded** | The family fails if an explicit set of assumptions holds. The escape conditions are listed. |
| **Insufficient as stated** | The family is not yet a closed theory. It cannot be accepted or rejected decisively until missing data are supplied. |
| **Open extension route** | The family remains mathematically possible, but it changes or enlarges the published Janus model and must pass further tests. |

The objective is not to prune the tree theatrically. It is to label every branch accurately.

---

# A.2. Common test bench

Every admissible covariant completion must begin from a declared action of the form:

\[
\begin{aligned}
S_{\mathrm{tot}}
={}&
\frac{M_g^2}{2}
\int d^4x\,\sqrt{|g|}\,R(g)
+
\frac{\sigma M_f^2}{2}
\int d^4x\,\sqrt{|f|}\,R(f)
\\
&+
S_+[g,\psi_+]
+
S_-[f,\psi_-]
+
S_{\mathrm{int}}[g,f,\psi_+,\psi_-].
\end{aligned}
\tag{A.2.1}
\]

Here:

- \(g_{\mu\nu}\) and \(f_{\mu\nu}\) are the two metrics;
- \(M_g^2>0\) and \(M_f^2>0\) are positive normalization scales;
- \(\sigma=\pm1\) records the physical relative sign of the two kinetic terms after an overall sign convention has been fixed;
- \(\psi_+\) and \(\psi_-\) denote matter fields in the two sectors;
- \(S_{\mathrm{int}}\) is the interaction action.

The induced interaction tensors are:

\[
V^{(g)}_{\mu\nu}
=
-\frac{2}{\sqrt{|g|}}
\frac{\delta S_{\mathrm{int}}}{\delta g^{\mu\nu}},
\tag{A.2.2}
\]

\[
V^{(f)}_{\mu\nu}
=
-\frac{2}{\sqrt{|f|}}
\frac{\delta S_{\mathrm{int}}}{\delta f^{\mu\nu}}.
\tag{A.2.3}
\]

A proposed completion must pass seven gates.

| Gate | Requirement |
|---|---|
| **Closure** | All metric and matter equations follow from the same declared action. |
| **Covariance** | The diffeomorphism symmetry is stated and respected. |
| **Integrability** | The two metric variations are compatible as derivatives of one action. |
| **Noether consistency** | Conservation identities follow from symmetry and equations of motion. |
| **Janus weak-field sign law** | Like sectors attract and opposite sectors repel. |
| **Linear stability** | No wrong-sign kinetic mode, tachyon, or gradient instability is present. |
| **Nonlinear stability** | The Boulware–Deser scalar ghost and related constraint failures are absent or controlled below an explicit cutoff. |

The Janus weak-field target may be encoded by:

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
}_{Q_{\mathrm J}}
\begin{pmatrix}
\rho_+\\
\rho_-
\end{pmatrix}.
\tag{A.2.4}
\]

The target matrix satisfies:

\[
Q_{\mathrm J}
=
\begin{pmatrix}
1\\
-1
\end{pmatrix}
\begin{pmatrix}
1 & -1
\end{pmatrix},
\tag{A.2.5}
\]

with eigenvalues:

\[
0,
\qquad
2.
\tag{A.2.6}
\]

It is rank one and positive semidefinite.

This observation matters throughout the annex:

> The Newtonian attraction-repulsion rule does not itself require a negative-energy mediator. A stable mediator with opposite sector charges can generate the same matrix.

The difficulty is to embed that rule in a closed relativistic theory.

---

# A.3. The published 2024 Janus two-layer interaction functionals

## A.3.1. Proposed structure

The 2024 paper writes:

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
\tag{A.3.1}
\]

The paper states that:

\[
\kappa=-1
\tag{A.3.2}
\]

is required to obtain the desired Newtonian interaction laws.

The interaction part is:

\[
S_{\mathrm{int}}^{\mathrm J}
=
\int d^4x\,\sqrt{|g|}\,\mathcal S
+
\int d^4x\,\sqrt{|\bar g|}\,\bar{\mathcal S}.
\tag{A.3.3}
\]

## A.3.2. The missing dependency declaration

If these functionals describe genuine cross-sector effects, one expects:

\[
\mathcal S
=
\mathcal S[g,\bar g,\psi_+,\psi_-],
\tag{A.3.4}
\]

\[
\bar{\mathcal S}
=
\bar{\mathcal S}[g,\bar g,\psi_+,\psi_-].
\tag{A.3.5}
\]

Then the complete variation with respect to \(g^{\mu\nu}\) is:

\[
\frac{\delta S_{\mathrm{int}}^{\mathrm J}}
{\delta g^{\mu\nu}}
=
\frac{\delta(\sqrt{|g|}\mathcal S)}
{\delta g^{\mu\nu}}
+
\frac{\delta(\sqrt{|\bar g|}\bar{\mathcal S})}
{\delta g^{\mu\nu}}.
\tag{A.3.6}
\]

Similarly:

\[
\frac{\delta S_{\mathrm{int}}^{\mathrm J}}
{\delta \bar g^{\mu\nu}}
=
\frac{\delta(\sqrt{|g|}\mathcal S)}
{\delta \bar g^{\mu\nu}}
+
\frac{\delta(\sqrt{|\bar g|}\bar{\mathcal S})}
{\delta \bar g^{\mu\nu}}.
\tag{A.3.7}
\]

The published derivation displays only one term in each metric equation. This creates a fork.

### Branch 1: nonzero cross-variations

If:

\[
\frac{\delta(\sqrt{|\bar g|}\bar{\mathcal S})}
{\delta g^{\mu\nu}}
\neq0,
\tag{A.3.8}
\]

or:

\[
\frac{\delta(\sqrt{|g|}\mathcal S)}
{\delta \bar g^{\mu\nu}}
\neq0,
\tag{A.3.9}
\]

the omitted terms belong in the field equations.

### Branch 2: vanishing cross-variations

If both cross-variations vanish, then the theory must explicitly state how the opposite-sector matter distribution enters the remaining functional. Otherwise the word “interaction” is a label without a mechanism.

## A.3.3. Why the Bianchi identities do not repair the omission

For a common interaction action:

\[
S_{\mathrm{int}}
=
S_{\mathrm{int}}[g,\bar g,\psi_+,\psi_-],
\tag{A.3.10}
\]

the induced tensors satisfy a functional integrability condition:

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
\tag{A.3.11}
\]

provided the mixed second derivatives of the action commute.

Diagonal diffeomorphism invariance gives a linked density-weighted Noether identity:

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
\tag{A.3.12}
\]

on the matter equations of motion.

Neither identity permits two interaction tensors to be invented independently.

## Verdict

**Insufficient as stated.**

The 2024 functionals are not rejected as impossible. They are rejected as a completed derivation because the dependency graph and full variation are not supplied.

## What would reopen the branch?

A complete specification must provide:

1. the arguments of \(\mathcal S\) and \(\bar{\mathcal S}\);
2. all metric and matter variations;
3. the exact diffeomorphism group;
4. the resulting Noether identity;
5. the linearized kinetic matrix;
6. the Newtonian sign matrix.

---

# A.4. Two uncoupled Einstein-Hilbert sectors

## A.4.1. Action

Consider:

\[
\begin{aligned}
S_0
={}&
\frac{M_g^2}{2}
\int d^4x\,\sqrt{|g|}R(g)
+
\frac{M_f^2}{2}
\int d^4x\,\sqrt{|f|}R(f)
\\
&+
S_+[g,\psi_+]
+
S_-[f,\psi_-].
\end{aligned}
\tag{A.4.1}
\]

There is no interaction action:

\[
S_{\mathrm{int}}=0.
\tag{A.4.2}
\]

## A.4.2. Proof of decoupling

Variation gives:

\[
M_g^2G_{\mu\nu}(g)
=
T^{(+)}_{\mu\nu},
\tag{A.4.3}
\]

\[
M_f^2G_{\mu\nu}(f)
=
T^{(-)}_{\mu\nu}.
\tag{A.4.4}
\]

The mixed metric derivative vanishes:

\[
\frac{\delta^2S_0}
{\delta g^{\mu\nu}(x)\delta f^{\rho\sigma}(y)}
=
0.
\tag{A.4.5}
\]

At tree level, a positive-sector source cannot emit a field that couples to a negative-sector detector. The connected cross-sector exchange amplitude is:

\[
\mathcal A_{+-}=0.
\tag{A.4.6}
\]

The target matrix is instead:

\[
Q_0
=
\begin{pmatrix}
1 & 0\\
0 & 1
\end{pmatrix}.
\tag{A.4.7}
\]

This does not equal:

\[
Q_{\mathrm J}
=
\begin{pmatrix}
1 & -1\\
-1 & 1
\end{pmatrix}.
\tag{A.4.8}
\]

## Verdict

**Excluded as a direct Janus completion.**

This family is mathematically clean but physically irrelevant to the required cross-sector force.

## Escape condition

Add an interaction. Once an interaction is added, the model belongs to another family below.

---

# A.5. Local cross-couplings that retain two independent massless gravitons

## A.5.1. Intended architecture

A tempting idea is to preserve:

- two independent massless spin-2 fields;
- separate graviton gauge symmetries;
- a local cross interaction;
- no massive spin-2 state.

## A.5.2. No-go boundary

Boulanger, Damour, Gualtieri and Henneaux studied consistent deformations of a collection of Pauli-Fierz massless spin-2 fields. Under their assumptions:

1. spacetime dimension is at least three;
2. the interaction is local;
3. the deformation is smooth in the coupling;
4. the action contains at most two derivatives;
5. the free limit is a sum of Pauli-Fierz actions;
6. the kinetic internal-space metric is positive definite;
7. the deformation must remain ghost-free;

there is no nontrivial cross-coupling mixing distinct massless gravitons.

The allowed deformation is a sum of independent Einstein-Hilbert actions, possibly with cosmological constants.

In schematic form:

\[
S
=
\sum_A
\frac{M_A^2}{2}
\int d^4x\sqrt{|g_A|}
\left(
R(g_A)-2\Lambda_A
\right).
\tag{A.5.1}
\]

No Yang-Mills-like spin-2 mixing survives.

## A.5.3. Consequence for Janus

A local two-metric Janus completion cannot retain two fully independent massless gravities while adding an ordinary local two-derivative cross interaction.

A successful local bimetric completion must usually reduce:

\[
\mathrm{Diff}_g
\times
\mathrm{Diff}_f
\tag{A.5.2}
\]

to a diagonal diffeomorphism group and generate:

- one massless spin-2 mode;
- one massive spin-2 mode.

## Verdict

**Conditionally excluded.**

The exclusion is theorem-level within the stated assumptions.

## Escape conditions

The branch can reopen only by leaving the theorem's domain, for example:

- introduce a massive spin-2 mode;
- introduce additional mediator fields;
- allow nonlocality;
- allow higher-derivative or Lorentz-violating structures;
- make one metric nondynamical;
- accept an indefinite kinetic metric and then confront ghosts.

---

# A.6. Generic local algebraic bimetric potential

## A.6.1. Action

A natural local covariant interaction is:

\[
S_V
=
-\mu^4
\int d^4x\,\sqrt{|g|}
\,U(S),
\tag{A.6.1}
\]

with:

\[
S
=
\sqrt{g^{-1}f}.
\tag{A.6.2}
\]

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
\tag{A.6.3}
\]

This action is covariant under a diagonal diffeomorphism.

## A.6.2. Why covariance is not enough

A massive spin-2 field has five physical polarizations.

A generic nonlinear massive-gravity or bimetric potential propagates an additional sixth scalar degree of freedom: the Boulware-Deser mode.

The core Hamiltonian issue may be sketched using ADM variables. Write:

\[
g_{\mu\nu}
\longrightarrow
(N,N^i,\gamma_{ij}),
\tag{A.6.4}
\]

\[
f_{\mu\nu}
\longrightarrow
(L,L^i,\phi_{ij}).
\tag{A.6.5}
\]

In general relativity, the lapse \(N\) is a Lagrange multiplier. Its equation imposes a Hamiltonian constraint.

For a generic nonlinear potential:

\[
U
=
U(N,L,N^i,L^i,\gamma_{ij},\phi_{ij}),
\tag{A.6.6}
\]

the lapses and shifts enter nonlinearly. The lapse equation then solves for a lapse rather than imposing a constraint. The lost constraint allows the unwanted scalar mode to propagate.

The problem is not that the action lacks covariance. The problem is that covariance alone does not preserve the nonlinear constraint architecture needed for the correct degree-of-freedom count.

## Verdict

**Excluded generically.**

A generic algebraic potential closes the field equations but reintroduces the Boulware-Deser ghost.

## Escape condition

Use the specially tuned dRGT/Hassan-Rosen potential described next.

---

# A.7. Hassan-Rosen bimetric potential with positive kinetic signs

## A.7.1. Action

The ghost-free benchmark uses:

\[
S_{\mathrm{HR}}
=
-\mu^4
\int d^4x\sqrt{|g|}
\sum_{n=0}^{4}
\beta_ne_n(S),
\tag{A.7.1}
\]

where:

\[
S=\sqrt{g^{-1}f}.
\tag{A.7.2}
\]

The \(e_n(S)\) are the elementary symmetric polynomials.

With positive kinetic terms:

\[
\sigma=+1.
\tag{A.7.3}
\]

The tuning preserves the nonlinear Hamiltonian and secondary constraints that remove the generic Boulware-Deser mode.

## A.7.2. Why this family is not rejected as a theory

This is a genuine closed bimetric theory.

It has:

- an explicit action;
- explicit interaction tensors;
- diagonal diffeomorphism invariance;
- one massless spin-2 mode;
- one massive spin-2 mode;
- a known nonlinear mechanism removing the generic Boulware-Deser ghost.

It is therefore the correct control specimen for any Janus completion.

## A.7.3. Why it fails as an automatic Janus implementation

Assume separate minimal matter couplings:

\[
S_m
=
S_+[g,\psi_+]
+
S_-[f,\psi_-].
\tag{A.7.4}
\]

Linearise around a common proportional background and use canonically normalized perturbations:

\[
u_{\mu\nu},
\qquad
v_{\mu\nu}.
\tag{A.7.5}
\]

Define:

\[
M
=
\sqrt{M_g^2+M_f^2},
\tag{A.7.6}
\]

\[
H_{\mu\nu}
=
\frac{
M_gu_{\mu\nu}
+
M_fv_{\mu\nu}
}{M},
\tag{A.7.7}
\]

\[
M_{\mu\nu}^{\mathrm{spin2}}
=
\frac{
M_fu_{\mu\nu}
-
M_gv_{\mu\nu}
}{M}.
\tag{A.7.8}
\]

The inverse transformation is:

\[
u_{\mu\nu}
=
\frac{
M_gH_{\mu\nu}
+
M_fM_{\mu\nu}^{\mathrm{spin2}}
}{M},
\tag{A.7.9}
\]

\[
v_{\mu\nu}
=
\frac{
M_fH_{\mu\nu}
-
M_gM_{\mu\nu}^{\mathrm{spin2}}
}{M}.
\tag{A.7.10}
\]

The source coupling becomes:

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
\tag{A.7.11}
\]

The sign pattern is unavoidable under the stated coupling:

- the massless mode couples with the same sign to the two sectors;
- the massive mode couples with opposite signs.

For nonrelativistic sources, the cross potential has the schematic structure:

\[
V_{+-}(r)
=
-
\frac{G_0m_+m_-}{r}
+
\frac{G_m m_+m_-}{r}
e^{-m_{\mathrm{FP}}r},
\tag{A.7.12}
\]

where:

\[
G_0>0,
\qquad
G_m>0.
\tag{A.7.13}
\]

The first term is the attraction generated by the healthy massless mode.

The second term is the repulsion generated by the healthy massive mode carrying opposite source charges.

At large distance:

\[
r\gg m_{\mathrm{FP}}^{-1},
\tag{A.7.14}
\]

so:

\[
e^{-m_{\mathrm{FP}}r}
\longrightarrow
0.
\tag{A.7.15}
\]

Therefore:

\[
V_{+-}(r)
\longrightarrow
-
\frac{G_0m_+m_-}{r}.
\tag{A.7.16}
\]

The long-range cross interaction becomes attractive.

The exact coefficient \(G_m/G_0\) depends on normalization, background, tensor projectors, and the regime in which linear perturbation theory is valid. Nonlinear Vainshtein screening may modify the short-distance behavior.

None of these qualifications alters the robust long-distance statement: the massive Yukawa term decays while the massless term survives.

## Verdict

**Excluded as a direct universal Janus completion under separate minimal matter couplings.**

The theory itself is not excluded. Its automatic identification with the Janus force law is excluded.

## Escape conditions

This branch may reopen only if the massless cross coupling is modified or removed, for example by:

- a specially engineered effective matter coupling;
- an additional mediator;
- a projection or symmetry eliminating the unwanted coupling;
- a nonlocal fold map;
- a more elaborate multimetric completion.

Each escape route creates a new theory and must be audited separately.

---

# A.8. Hassan-Rosen-type potential with opposite kinetic signs

## A.8.1. Connection to the Janus coefficient

The 2024 Janus action has:

\[
\frac{1}{2\chi}
\int\sqrt{|g|}R(g),
\tag{A.8.1}
\]

and:

\[
\frac{\kappa}{2\bar\chi}
\int\sqrt{|\bar g|}\bar R(\bar g),
\tag{A.8.2}
\]

with:

\[
\kappa=-1.
\tag{A.8.3}
\]

After fixing an overall sign convention, define the relative kinetic sign:

\[
\sigma
=
\operatorname{sgn}
\left(
\frac{\kappa\chi}{\bar\chi}
\right).
\tag{A.8.4}
\]

If:

\[
\chi>0,
\qquad
\bar\chi>0,
\qquad
\kappa=-1,
\tag{A.8.5}
\]

then:

\[
\sigma=-1.
\tag{A.8.6}
\]

## A.8.2. Quadratic transverse-traceless proof

Linearise:

\[
g_{\mu\nu}
=
\gamma_{\mu\nu}
+
h_{\mu\nu},
\tag{A.8.7}
\]

\[
f_{\mu\nu}
=
\gamma_{\mu\nu}
+
\ell_{\mu\nu}.
\tag{A.8.8}
\]

Restrict to physical transverse-traceless helicity-2 components.

The kinetic Lagrangian has the form:

\[
\mathcal L_{\mathrm{kin}}^{\mathrm{TT}}
=
\frac{M_g^2}{8}
(\dot h_{ij}^{\mathrm{TT}})^2
-
\frac{M_f^2}{8}
(\dot \ell_{ij}^{\mathrm{TT}})^2
+\text{spatial gradients}.
\tag{A.8.9}
\]

The time-derivative Hessian is:

\[
K
=
\begin{pmatrix}
M_g^2 & 0\\
0 & -M_f^2
\end{pmatrix}.
\tag{A.8.10}
\]

It has inertia:

\[
(1_+,1_-).
\tag{A.8.11}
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
\tag{A.8.12}
\]

where \(R\) is any invertible real field redefinition.

Then:

\[
K'
=
R^{\mathsf T}KR.
\tag{A.8.13}
\]

By Sylvester's law of inertia, the numbers of positive and negative eigenvalues are invariant under such a congruence transformation.

Therefore:

\[
K'
\quad
\text{also has inertia}
\quad
(1_+,1_-).
\tag{A.8.14}
\]

An algebraic bimetric potential contains no time derivatives. It can change the mass matrix, but not the signature of the highest-derivative kinetic Hessian.

Thus at least one propagating helicity-2 combination has negative kinetic energy.

## A.8.3. Why this is not the Boulware-Deser ghost

The Boulware-Deser mode is an unwanted nonlinear scalar degree of freedom.

The present obstruction is already visible in the physical tensor sector:

\[
h_{ij}^{\mathrm{TT}},
\qquad
\ell_{ij}^{\mathrm{TT}}.
\tag{A.8.15}
\]

Even a Hassan-Rosen potential tuned to remove the Boulware-Deser scalar does not flip the wrong-sign tensor kinetic eigenvalue.

## Verdict

**Conditionally excluded.**

If the physical coefficients imply opposite Einstein-Hilbert kinetic signs for two dynamical metrics, an ordinary local algebraic interaction cannot remove the helicity-2 ghost.

## Escape conditions

The conclusion changes only if at least one assumption is changed:

1. \(\bar\chi\) has the opposite physical sign, so the normalized kinetic signs become equal;
2. one metric is nondynamical;
3. a new constraint or gauge symmetry removes the entire negative-energy tensor mode;
4. the theory is nonlocal, Lorentz violating, higher dimensional, or otherwise outside the standard two-derivative framework;
5. the negative-sign term is not intended as a propagating Einstein-Hilbert kinetic term.

Each escape condition must be implemented explicitly. It cannot be inferred from the desired Newtonian sign rule.

---

# A.9. Direct minimal coupling of the same matter species to both metrics

## A.9.1. Naive action

Consider:

\[
S_m
=
\int d^4x\sqrt{|g|}
\mathcal L(g,\psi)
+
\int d^4x\sqrt{|f|}
\mathcal L(f,\psi).
\tag{A.9.1}
\]

The same matter field:

\[
\psi
\tag{A.9.2}
\]

sees both metrics independently.

## A.9.2. Why this is tempting

It appears to solve the communication problem. Matter can interact with both geometries without an additional mediator.

## A.9.3. Why it fails generically

The Hassan-Rosen constraint structure is delicate. It is not enough for the pure spin-2 potential to be tuned correctly. The matter coupling must preserve the lapse dependence needed for the Hamiltonian constraint.

Primary-source analyses show that direct double minimal coupling of the same matter species to both metrics generically:

1. reintroduces a classical Boulware-Deser ghost;
2. generates loop corrections that detune the special graviton potential;
3. lowers the scale at which the effective theory becomes unreliable.

The conceptual reason is that the same matter Hamiltonian depends on both lapses and shifts in a manner that destroys the linear constraint structure.

## Verdict

**Excluded generically as a fundamental Janus completion.**

## Escape condition

Replace direct double minimal coupling with:

- separate matter sectors;
- a carefully specified composite effective metric;
- a multimetric completion;
- an additional mediator.

---

# A.10. Separate matter species, each minimally coupled to one metric

## A.10.1. Action

Consider:

\[
S_m
=
\int d^4x\sqrt{|g|}
\mathcal L_+(g,\psi_+)
+
\int d^4x\sqrt{|f|}
\mathcal L_-(f,\psi_-).
\tag{A.10.1}
\]

Each matter population follows its own metric.

## A.10.2. Why this assignment is valuable

This assignment avoids the generic pathology of coupling the same species minimally to both metrics.

It is compatible with the standard Hassan-Rosen benchmark.

It also resembles the Janus narrative: two populations move on distinct geodesics.

## A.10.3. Why it is insufficient by itself

There are three branches.

### Branch 1: no metric interaction

If:

\[
S_{\mathrm{int}}=0,
\tag{A.10.2}
\]

the sectors are decoupled:

\[
\mathcal A_{+-}=0.
\tag{A.10.3}
\]

### Branch 2: positive-kinetic Hassan-Rosen interaction

If the metrics interact through a positive-kinetic Hassan-Rosen potential, Section A.7 applies. The massless mode couples with the same sign to the two sectors and produces a surviving long-range attraction.

### Branch 3: opposite Einstein-Hilbert kinetic signs

If the Janus \(\kappa=-1\) coefficient produces opposite kinetic signs, Section A.8 applies. One helicity-2 mode is a ghost under standard assumptions.

## Verdict

**Not excluded as a matter assignment. Insufficient as a complete Janus mechanism.**

This is an ingredient, not a finished recipe.

## What would reopen the branch?

Add a separately audited interaction architecture, such as:

- a stable opposite-charge mediator;
- a specially engineered effective metric;
- a nonlocal fold mapping;
- a multimetric completion.

---

# A.11. Composite effective metric matter coupling

## A.11.1. Candidate metric

A special composite metric has been proposed:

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
\tag{A.11.1}
\]

with:

\[
S=\sqrt{g^{-1}f}.
\tag{A.11.2}
\]

Equivalently:

\[
G
=
g(aI+bS)^2.
\tag{A.11.3}
\]

Matter is coupled through:

\[
S_m
=
\int d^4x
\sqrt{|G|}
\mathcal L(G,\psi).
\tag{A.11.4}
\]

## A.11.2. Why this branch cannot be dismissed casually

The primary literature is nuanced.

One analysis proposed the composite metric and found the Boulware-Deser ghost absent in representative limits, with loop corrections preserving the special potential structure below an effective cutoff.

A nonlinear Hamiltonian analysis argued that the necessary constraints survive in an appropriate set of variables.

A further analysis argued that the standard constraint disappears on generic backgrounds and that a ghost reappears above the strong-coupling scale, while still allowing an effective regime below a cutoff.

A later trimetric construction showed how a related effective coupling can arise as the leading term of a fully ghost-free higher-order completion.

These statements are not identical because they concern different formulations, variables, truncations, and validity ranges.

## A.11.3. Why it is not yet a Janus completion

Even if the coupling is accepted as a valid effective interaction below a cutoff, Janus still needs to show:

1. which matter species couple to \(G_{\mu\nu}\);
2. whether positive and negative sectors couple with opposite signs;
3. whether photons couple to \(G_{\mu\nu}\), affecting lensing;
4. whether the Janus matrix:

\[
Q_{\mathrm J}
=
\begin{pmatrix}
1&-1\\
-1&1
\end{pmatrix}
\tag{A.11.5}
\]

emerges in the Newtonian limit;
5. the cutoff scale;
6. whether a trimetric or higher-order completion is required;
7. whether the published two-fold interpretation survives.

## Verdict

**Open extension route. Not ruled out. Not accepted as a Janus solution without an explicit formulation.**

## Required next step

Write the exact action, identify the physical matter couplings, derive the weak-field matrix, and state whether the construction is:

- fundamental;
- an effective field theory below a cutoff;
- the truncation of a trimetric completion.

---

# A.12. New kinetic mixing or derivative metric interactions

## A.12.1. Why this branch is attractive

The ghost found in Section A.8 arises from the Einstein-Hilbert kinetic-sign matrix.

One might try to repair it by adding derivative interactions between the metrics.

A schematic attempt is:

\[
S_{\mathrm{der}}
=
\int d^4x\,
\mathcal L_{\mathrm{der}}
[g,f,\partial g,\partial f,\partial^2g,\partial^2f].
\tag{A.12.1}
\]

The hope is to modify the kinetic Hessian.

## A.12.2. Metric-formulation no-go result

De Rham, Matas and Tolley examined new Lorentz-invariant kinetic interactions for massive gravity and multigravity.

In four-dimensional metric formulation, they found that, up to total derivatives, the only two-derivative kinetic term avoiding additional ghost degrees of freedom is the Einstein-Hilbert term.

Their perturbative analysis shows that proposed new kinetic interactions inevitably propagate extra degrees of freedom.

## A.12.3. Vielbein-formulation qualification

A later analysis studied analogous terms in the first-order vielbein formulation.

The new terms introduce extra Lorentz-sector degrees of freedom. These modes are infinitely strongly coupled on Minkowski spacetime and are not part of the desired spin-2 multiplet.

## A.12.4. Consequence for Janus

An ordinary local Lorentz-invariant two-derivative kinetic mixing cannot be used as a clean patch for the opposite-sign Hessian.

## Verdict

**Conditionally excluded as a standard local Lorentz-invariant two-derivative rescue.**

## Escape conditions

Leave the theorem's domain by introducing:

- controlled higher derivatives;
- degeneracy conditions;
- Lorentz violation;
- nonlocality;
- higher-dimensional parent theories;
- an effective-field-theory cutoff.

Every escape route inherits a new stability and initial-value audit.

---

# A.13. Nondynamical second metric

## A.13.1. Action

One may freeze the second metric:

\[
f_{\mu\nu}
=
f_{\mu\nu}^{\mathrm{ref}}.
\tag{A.13.1}
\]

The action becomes a massive-gravity-type theory:

\[
S
=
\frac{M_g^2}{2}
\int d^4x\sqrt{|g|}R(g)
+
S_{\mathrm{int}}[g,f^{\mathrm{ref}}]
+
S_m.
\tag{A.13.2}
\]

There is no Einstein-Hilbert kinetic term for \(f_{\mu\nu}\).

## A.13.2. Why this avoids the relative tensor ghost

There is only one propagating metric kinetic operator.

The wrong-sign two-by-two kinetic Hessian of Section A.8 no longer exists.

## A.13.3. Why this changes the Janus model

The second geometry no longer responds dynamically to its own matter sector.

There is no reciprocal equation:

\[
\bar G_{\mu\nu}(\bar g)
=
\cdots
\tag{A.13.3}
\]

for a negative-sector spacetime.

The architecture is no longer a symmetric pair of interacting folds.

## Verdict

**Excluded as a faithful completion of the published two-dynamical-metric Janus model.**

**Open as a different massive-gravity-inspired extension.**

## Required next step

Explain what replaces the dynamics of the negative fold and how reciprocal forces arise.

---

# A.14. Canonical mediator field with opposite sector charges

## A.14.1. Scalar template

Introduce a canonical mediator:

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
J_+-J_-
\right).
\end{aligned}
\tag{A.14.1}
\]

Here \(q_{\mu\nu}\) is a declared mediator metric.

The static weak-field equation is:

\[
\left(
\nabla^2-m_\varphi^2
\right)
\varphi
=
-\left(
J_+-J_-
\right).
\tag{A.14.2}
\]

For point charges:

\[
q_i=s_ig_\varphi m_i,
\qquad
s_i\in\{+1,-1\},
\tag{A.14.3}
\]

the potential is:

\[
V_{ij}(r)
=
-
\frac{q_iq_j}{4\pi r}
e^{-m_\varphi r}.
\tag{A.14.4}
\]

Hence:

\[
s_is_j=+1
\quad\Longrightarrow\quad
V_{ij}<0,
\tag{A.14.5}
\]

and:

\[
s_is_j=-1
\quad\Longrightarrow\quad
V_{ij}>0.
\tag{A.14.6}
\]

Like charges attract and unlike charges repel.

## A.14.2. Why this branch matters

This construction proves that the Janus Newtonian matrix does not require a ghost.

The kinetic energy of \(\varphi\) has the standard sign.

## A.14.3. Why it is not a free victory

The scalar introduces an additional force. It is not automatically equivalent to gravity.

The theory must answer:

1. Which metric is \(q_{\mu\nu}\)?
2. How are \(J_+\) and \(J_-\) constructed covariantly?
3. Is the scalar coupling universal for ordinary matter?
4. Does it violate weak-equivalence-principle constraints?
5. Is a screening mechanism required?
6. What is the mediator range?
7. Does the scalar affect photons directly?
8. If photons do not couple, how are lensing claims reproduced?
9. How does \(\varphi\) modify FLRW evolution and structure growth?
10. Is the interaction still “purely gravitational” or is it an additional fifth force?

## Verdict

**Open extension route. Not ruled out.**

It is not a completion of the published pure two-metric action unless the authors explicitly enlarge the theory.

---

# A.15. Vector or tensor mediator with opposite sector charges

## A.15.1. Why consider other mediators?

The rank-one matrix:

\[
Q_{\mathrm J}
=
qq^{\mathsf T},
\qquad
q=
\begin{pmatrix}
1\\
-1
\end{pmatrix},
\tag{A.15.1}
\]

can be generated by an exchanged mediator carrying opposite charges.

The mediator need not be scalar.

## A.15.2. Vector mediator caveat

For a canonical vector field, the static force law between like charges is normally repulsive and between unlike charges attractive.

That is the opposite of the Janus target.

Changing the vector kinetic sign would reverse the force law but introduce a ghost.

Therefore a simple canonical vector mediator is not suitable.

## A.15.3. Tensor mediator caveat

A healthy massless spin-2 field couples universally to stress-energy with a sign structure constrained by gauge invariance and positivity.

Obtaining opposite charges for two matter sectors while preserving a healthy relativistic spin-2 gauge theory is nontrivial and returns the analysis to the multigraviton and bimetric constraints already discussed.

## Verdict

| Mediator | Verdict |
|---|---|
| Canonical scalar | Open extension route |
| Canonical vector | Excluded as a direct sign match |
| Additional tensor | Insufficient as stated; must pass spin-2 consistency constraints |

---

# A.16. Nonlocal fold-mapping interaction

## A.16.1. Template

A covariant nonlocal interaction may take the form:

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
\mathcal O_+[g,\psi_+](x)
\mathcal O_-[f,\psi_-](y).
\end{aligned}
\tag{A.16.1}
\]

## A.16.2. Why this may fit the fold picture

If two folds are related by a nontrivial map:

\[
F:\mathcal M_+\rightarrow\mathcal M_-,
\tag{A.16.2}
\]

then pointwise interaction on one common manifold may not be the correct architecture.

The kernel could encode:

- antipodal identification;
- a covering map;
- retardation;
- causal propagation through a parent geometry;
- higher-dimensional locality projected into four dimensions.

## A.16.3. Why it cannot yet be evaluated

Without a kernel, the theory does not specify:

1. the map between folds;
2. tensor-index transport;
3. causal support;
4. boundary conditions;
5. initial data;
6. conservation laws;
7. whether the equations are integro-differential but well posed;
8. whether ghosts or acausal modes appear;
9. the Newtonian limit.

## Verdict

**Insufficient as stated. Open extension route.**

It cannot be ruled out, but it cannot be credited with solving the closure problem until the kernel is written.

---

# A.17. Constitutive interaction tensors without an action

## A.17.1. Template

One may postulate:

\[
\mathcal T_{\mu\nu}
=
\mathcal F_{\mu\nu}
[T_-,g,f],
\tag{A.17.1}
\]

\[
\bar{\mathcal T}_{\mu\nu}
=
\bar{\mathcal F}_{\mu\nu}
[T_+,g,f].
\tag{A.17.2}
\]

## A.17.2. Why this can be useful

A constitutive tensor may be valuable for:

- fitting rotation curves;
- simulating void formation;
- exploring Newtonian phenomenology;
- testing whether an effective sign rule matches data.

## A.17.3. Why it is not a fundamental completion

The prescribed tensors must still pass:

1. functional integrability;
2. the linked Noether identity;
3. covariance;
4. causality;
5. the initial-value problem;
6. linear stability;
7. nonlinear stability.

A divergence constraint does not prove any of these.

Iteration 1 established explicitly that, even under static spherical symmetry:

\[
B'
+
\frac{f'}{f}B
+
\frac{\nu'}{2}(B-A)
+
\frac{2}{r}(B-C)
=
0
\tag{A.17.3}
\]

leaves two arbitrary radial functions.

Conservation is not a constitutive law.

## Verdict

**Excluded as a fundamental action-level completion.**

**Retained as a phenomenological model class.**

---

# A.18. Trimetric or multimetric completion

## A.18.1. Motivation

A third metric or additional spin-2 field may be introduced to:

- mediate interactions;
- provide a ghost-free completion of an effective composite coupling;
- separate the observed metric from the interaction metric;
- generate the desired sign matrix through a larger mode-mixing structure.

## A.18.2. Why it is not ruled out

A trimetric construction has been shown to generate a ghost-free completion whose low-order expansion reproduces an effective bimetric matter coupling with higher-order corrections.

This proves that some couplings that look incomplete in a two-metric truncation can arise from a larger healthy theory.

## A.18.3. Why it is not yet Janus

A multimetric extension must specify:

1. the number of metrics;
2. kinetic signs;
3. interaction graph;
4. allowed potential terms;
5. matter-coupling metric;
6. mass eigenstates;
7. source-coupling matrix;
8. Boulware-Deser constraints;
9. Newtonian sign matrix;
10. cosmological branches.

Adding fields does not guarantee the Janus law. It increases the design space and the audit burden.

## Verdict

**Open extension route. Not ruled out.**

It is no longer the published minimal two-fold action.

---

# A.19. Higher-derivative curvature interactions

## A.19.1. Broad template

One may add:

\[
S_{\mathrm{HD}}
=
\int d^4x\sqrt{|g|}
\left[
\alpha R^2
+
\beta R_{\mu\nu}R^{\mu\nu}
+
\cdots
\right]
+
\text{cross-curvature terms}.
\tag{A.19.1}
\]

## A.19.2. Why this is not a simple repair

Higher derivatives usually enlarge the propagating spectrum.

Generic nondegenerate higher-derivative theories introduce additional modes and may generate Ostrogradsky instabilities or massive spin-2 ghosts.

Special combinations, degeneracies, topological terms, effective-field-theory interpretations, or higher-dimensional origins can modify this conclusion.

## Verdict

**Not categorically ruled out. Rejected as an unanalysed patch.**

A higher-derivative proposal must state:

- its exact operators;
- its cutoff;
- its degree-of-freedom count;
- its degeneracy conditions;
- its linear spectrum;
- its initial-value formulation.

---

# A.20. Summary decision matrix

| Family | Verdict | Core reason | Main escape route |
|---|---|---|---|
| Published 2024 Janus \(\mathcal S,\bar{\mathcal S}\) functionals | **Insufficient as stated** | Dependencies and cross-variations are not fully declared | Supply complete action and full variation |
| Uncoupled Einstein-Hilbert sectors | **Excluded as direct Janus completion** | Cross-sector exchange amplitude is zero | Add an audited interaction |
| Local mixing of two independent massless gravitons | **Conditionally excluded** | Multigraviton no-go theorem under locality and two-derivative assumptions | Massive mode, mediator, nonlocality, or other assumption change |
| Generic algebraic bimetric potential | **Excluded generically** | Boulware-Deser scalar ghost | Hassan-Rosen tuning |
| Positive-kinetic Hassan-Rosen with separate minimal matter | **Excluded as automatic universal Janus implementation** | Long-range massless cross attraction survives; repulsive massive term is Yukawa suppressed | Alter matter coupling or add structure |
| Hassan-Rosen-type theory with opposite kinetic signs | **Conditionally excluded** | Transverse-traceless kinetic Hessian has signature \((+,-)\) | Change sign normalization, remove a metric mode, or leave standard framework |
| Same species minimally coupled directly to both metrics | **Excluded generically** | Classical ghost and loop detuning of tuned potential | Composite metric or separate sectors |
| Separate species minimally coupled separately | **Viable ingredient, insufficient alone** | Does not itself generate universal cross repulsion | Add audited interaction architecture |
| Composite effective metric | **Open extension route** | Formulation and cutoff dependent; sign law not yet derived | Exact EFT or trimetric completion |
| New local two-derivative kinetic mixing | **Conditionally excluded** | Einstein-Hilbert uniqueness under standard assumptions | Nonlocality, Lorentz breaking, higher dimensions, controlled EFT |
| Nondynamical second metric | **Excluded as faithful Janus completion** | Removes reciprocal second-fold dynamics | Reinterpret as massive-gravity extension |
| Canonical scalar mediator | **Open extension route** | Can generate sign law but adds a fifth-force sector | Specify metric, charges, screening, lensing, cosmology |
| Canonical vector mediator | **Excluded as direct sign match** | Healthy vector exchange gives opposite force-sign pattern | Noncanonical structure, which needs stability audit |
| Additional tensor mediator | **Insufficient as stated** | Returns to spin-2 consistency problem | Explicit action and mode analysis |
| Nonlocal fold kernel | **Insufficient as stated; open extension** | Kernel, causal map, and initial-value problem are missing | Supply explicit nonlocal action |
| Constitutive tensors without action | **Excluded as fundamental completion** | Conservation does not imply integrability or stability | Retain only as phenomenological model |
| Trimetric or multimetric completion | **Open extension route** | Larger healthy constructions exist, but Janus matrix not derived | Write explicit multimetric action |
| Higher-derivative curvature interactions | **Not categorically excluded; rejected as patch** | Extra modes and stability burden | Exact degenerate or EFT construction |

---

# A.21. What is genuinely ruled out at this stage?

The following statements are supported strongly enough to be used as filters.

## A.21.1. The Bianchi identities do not construct the missing Janus tensors

They impose differential constraints. They do not replace an interaction action.

## A.21.2. Two uncoupled metrics cannot generate Janus repulsion

Their cross-sector amplitude is identically zero.

## A.21.3. Two independent interacting massless gravitons are blocked under standard assumptions

The local two-derivative multigraviton no-go theorem applies.

## A.21.4. A generic algebraic bimetric potential is not acceptable

Without Hassan-Rosen tuning, the Boulware-Deser mode returns.

## A.21.5. A relative Einstein-Hilbert kinetic sign \((+,-)\) is not repaired by an algebraic potential

The transverse-traceless kinetic Hessian retains a negative eigenvalue by Sylvester's law of inertia.

## A.21.6. Direct minimal coupling of one matter species to both metrics is not a safe shortcut

It generically destroys the ghost-free constraint structure.

## A.21.7. A healthy positive-kinetic Hassan-Rosen theory is not automatically Janus

With separate minimal matter couplings, its long-range massless exchange couples the sectors with the same sign.

---

# A.22. What remains open?

The following routes remain open research questions rather than rejected branches.

1. A fully declared Janus-specific interaction action with all cross-variations included.
2. A composite effective metric with an explicit validity regime or a trimetric completion.
3. A canonical scalar mediator with opposite sector charges and a viable screening, lensing, and cosmological sector.
4. A nonlocal fold-mapping kernel derived from a parent geometry.
5. A multimetric completion with a healthy mode spectrum and the required weak-field matrix.
6. A carefully controlled higher-derivative or Lorentz-violating effective theory, if its degree-of-freedom count and cutoff are explicit.

These are not minor amendments. Each route is a new model-development programme.

---

# A.23. Recommended next move

Iteration 3 should not broaden the candidate tree further before completing the quadratic audit.

The highest-value next calculations are:

1. derive the transverse-traceless quadratic expansion of the literal 2024 Janus kinetic terms;
2. fix the physical sign of \(\chi\) and \(\bar\chi\);
3. calculate the exact static cross potential for the positive-kinetic Hassan-Rosen benchmark;
4. identify whether any modified matter coupling can remove the surviving massless cross attraction without reintroducing a ghost;
5. construct the smallest explicit opposite-charge scalar-mediator action and test its observational liabilities.

---

# A.24. Primary-source bibliography

## Janus 2024 formulation

Jean-Pierre Petit, Gilles Margnat, and Hatim Zejli,  
*A bimetric cosmological model based on Andreï Sakharov's twin universe approach*,  
*The European Physical Journal C* 84 (2024).  
<https://link.springer.com/article/10.1140/epjc/s10052-024-13569-w>

Relevant passages:

- two-layer action and interaction tensors: equations (80)–(91);
- Bianchi identities and separate conditions: equations (97)–(104);
- Newtonian approximation and interaction tensors: equations (123), (128)–(131);
- statement that the strong-field interaction tensor need not be supplied because its form is imposed by the Bianchi identities: Section 14 and conclusion.

## Ghost-free bimetric benchmark

S. F. Hassan and Rachel A. Rosen,  
*Bimetric Gravity from Ghost-free Massive Gravity*,  
JHEP 02 (2012) 126.  
<https://arxiv.org/abs/1109.3515>

Relevant point:

- construction of a nonlinear bimetric theory containing one massless and one massive spin-2 field and free of the Boulware-Deser ghost.

## No-go theorem for interacting massless gravitons

Nicolas Boulanger, Thibault Damour, Leonardo Gualtieri, and Marc Henneaux,  
*Inconsistency of interacting, multi-graviton theories*,  
Nucl. Phys. B597 (2001) 127–171.  
<https://arxiv.org/abs/hep-th/0007220>

Relevant point:

- no consistent ghost-free local mixing of distinct massless spin-2 fields with at most two derivatives under the theorem's assumptions.

## Direct and composite matter couplings

Claudia de Rham, Lavinia Heisenberg, and Raquel H. Ribeiro,  
*On couplings to matter in massive (bi-)gravity*,  
Class. Quantum Grav. 32 (2015) 035022.  
<https://arxiv.org/abs/1408.1678>

Relevant points:

- single-metric matter coupling preserves the special graviton potential at one loop;
- direct same-species coupling to both metrics produces a classical ghost and loop detuning;
- proposal of a composite effective metric.

## Composite coupling Hamiltonian analysis

S. F. Hassan, Mikica Kocic, and Angnis Schmidt-May,  
*Absence of ghost in a new bimetric-matter coupling*,  
arXiv:1409.1909.  
<https://arxiv.org/abs/1409.1909>

Relevant point:

- nonlinear Hamiltonian analysis arguing that the composite matter coupling preserves the necessary constraints.

## Composite coupling cutoff nuance

Claudia de Rham, Lavinia Heisenberg, and Raquel H. Ribeiro,  
*Ghosts & Matter Couplings in Massive (bi-&multi-)Gravity*,  
Phys. Rev. D 90, 124042 (2014).  
<https://arxiv.org/abs/1409.3834>

Relevant point:

- the standard constraint disappears on generic backgrounds for the effective coupling; the Boulware-Deser ghost reappears above the strong-coupling scale, while a useful effective regime can remain below a cutoff.

## Trimetric completion

Marvin Lüben and Angnis Schmidt-May,  
*Ghost-free completion of an effective matter coupling in bimetric theory*,  
JHEP 11 (2018) 100.  
<https://arxiv.org/abs/1804.04671>

Relevant point:

- a related effective bimetric coupling can be obtained as the leading term of a fully ghost-free trimetric completion with higher-order corrections.

## No-go result for new kinetic interactions

Claudia de Rham, Andrew Matas, and Andrew J. Tolley,  
*New Kinetic Interactions for Massive Gravity?*,  
Class. Quantum Grav. 31 (2014) 165004.  
<https://arxiv.org/abs/1311.6485>

Relevant point:

- in four-dimensional metric formulation, no new Lorentz-invariant ghost-free two-derivative kinetic interactions exist beyond Einstein-Hilbert terms up to total derivatives.

## Vielbein kinetic-interaction qualification

Claudia de Rham, Andrew Matas, and Andrew J. Tolley,  
*New Kinetic Terms for Massive Gravity and Multi-gravity: A No-Go in Vielbein Form*,  
Class. Quantum Grav. 32 (2015) 215027.  
<https://arxiv.org/abs/1505.00831>

Relevant point:

- proposed new vielbein kinetic terms introduce additional Lorentz-sector degrees of freedom that are infinitely strongly coupled on Minkowski spacetime.

---

# A.25. Final conclusion

The candidate-action landscape is narrower than it first appears, but it is not barren.

The published 2024 Janus formulation has not yet supplied a complete interaction action. Ordinary shortcuts fail:

- uncoupled metrics do not interact;
- interacting independent massless gravitons hit a no-go boundary;
- generic bimetric potentials carry the Boulware-Deser ghost;
- opposite Einstein-Hilbert kinetic signs carry a tensor ghost under standard assumptions;
- direct double matter coupling reintroduces a ghost;
- healthy positive-kinetic Hassan-Rosen bigravity does not automatically produce universal cross-sector repulsion.

The surviving routes are genuine extensions:

- an explicit composite-metric or trimetric completion;
- a stable opposite-charge mediator;
- a nonlocal fold-mapping action;
- a larger multimetric architecture;
- a carefully controlled theory outside the ordinary local two-derivative framework.

The next iteration must calculate rather than speculate: the literal Janus transverse-traceless kinetic Hessian and the exact positive-kinetic Hassan-Rosen cross potential are the two decisive pieces of unfinished arithmetic.

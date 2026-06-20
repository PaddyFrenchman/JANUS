# JANUS Iteration 15 — Reduced AeST-plus-slip Hessian, inference scaffold, and exact-background trigravity perturbation proxy

**Project:** JANUS  
**Iteration:** 15  
**Status:** Completed reduced symbolic audit with explicit limitations  
**Date:** 2026-05-31  

---

## 1. Scope

Iteration 14 ended with two unresolved formal tasks:

1. determine whether an AeST-like visible-frame completion with an auxiliary slip mode can reach

\[
R_A
=
\frac{\epsilon_A^{\rm lens}}
{\epsilon_A^{\rm force}}
\ge21
\]

without introducing a ghost or gradient instability;

2. move the exact path-trigravity background into a perturbation engine.

Iteration 15 makes a substantial but deliberately bounded advance.

It does **not** claim a complete covariant AeST perturbation reduction on FLRW, and it does **not** claim a completed exact scalar-sector trigravity Hessian.

Instead it provides:

- an explicit reduced two-field AeST-plus-slip scalar block;
- exact no-ghost and hyperbolicity tests for that reduced block;
- two mathematically viable ways to reach \(R_A=21\);
- a numerical tuning audit;
- a masked mock-catalogue likelihood scaffold;
- a jackknife covariance and template-shuffle null test;
- an exact-background trigravity tensor-tree perturbation proxy;
- the explicit Schur-complement architecture required for the full scalar reduction.

The remaining walls are now narrow and visible.

---

# Part I — Reduced AeST-plus-slip Hessian

## 2. Reduced scalar block

After gauge fixing and constraint elimination, let the retained scalar mediators be

\[
\mathbf u
=
\begin{pmatrix}
\chi\\
\pi
\end{pmatrix}.
\]

Here:

- \(\chi\) is the fold-odd screened scalar;
- \(\pi\) is the auxiliary slip mediator introduced in Iteration 14.

The reduced quadratic action is:

\[
\boxed{
S_{\rm red}^{(2)}
=
\frac12
\int d^4x\,a^3
\left[
\dot{\mathbf u}^{T}K\dot{\mathbf u}
-
\frac{
\partial_i\mathbf u^{T}G\partial_i\mathbf u
}{a^2}
-
\mathbf u^{T}M^2\mathbf u
+
2\mathcal J\,\mathbf g^{T}\mathbf u
\right].
}
\]

The explicit benchmark matrices are:

\[
\boxed{
K
=
\begin{pmatrix}
1.00&0.25\\
0.25&1.20
\end{pmatrix},
}
\]

\[
\boxed{
G
=
\begin{pmatrix}
1.00&0.15\\
0.15&1.10
\end{pmatrix},
}
\]

\[
\boxed{
M^2
=
\begin{pmatrix}
0.04&0\\
0&0.25
\end{pmatrix},
}
\]

and:

\[
\boxed{
\mathbf g
=
\begin{pmatrix}
1\\
0.8
\end{pmatrix}.
}
\]

This is a reduced-EFT benchmark.

It is not claimed to be the fully derived AeST-plus-slip FLRW Hessian.

---

## 3. No-ghost and hyperbolicity conditions

For a real symmetric two-field block:

\[
K
=
\begin{pmatrix}
K_{11}&K_{12}\\
K_{12}&K_{22}
\end{pmatrix},
\]

the no-ghost conditions are:

\[
\boxed{
K_{11}>0,
\qquad
\det K>0.
}
\]

For:

\[
G
=
\begin{pmatrix}
G_{11}&G_{12}\\
G_{12}&G_{22}
\end{pmatrix},
\]

gradient stability requires:

\[
\boxed{
G_{11}>0,
\qquad
\det G>0.
}
\]

The squared scalar sound speeds are the eigenvalues of:

\[
\boxed{
K^{-1}G.
}
\]

For the explicit benchmark:

| Quantity | Value |
|---|---:|
| \(K\) eigenvalue 1 | 0.830741760 |
| \(K\) eigenvalue 2 | 1.369258240 |
| \(G\) eigenvalue 1 | 0.891886117 |
| \(G\) eigenvalue 2 | 1.208113883 |
| \(c_{s,1}^2\) | 0.881719111 |
| \(c_{s,2}^2\) | 1.074324845 |

All are positive.

### Result 15.1

The explicit reduced scalar block is ghost-free and hyperbolic.

---

## 4. Static response

At reference scale:

\[
k=1,
\]

the quasistatic response is:

\[
\boxed{
\mathbf u_*
=
\left(
Gk^2+M^2
\right)^{-1}
\mathbf g\,
\mathcal J.
}
\]

Numerically:

\[
\boxed{
\mathbf u_*
=
\begin{pmatrix}
0.890336591\\
0.493666305
\end{pmatrix}
\mathcal J.
}
\]

Let:

\[
\mathbf q_\Psi
\]

project the response into the Newtonian potential and:

\[
\mathbf q_\Phi
\]

project it into the spatial metric potential.

Then:

\[
\boxed{
\epsilon_A^{\rm force}
=
2\mathbf q_\Psi^T\mathbf u_*,
}
\]

\[
\boxed{
\epsilon_A^{\rm lens}
=
(\mathbf q_\Psi+\mathbf q_\Phi)^T\mathbf u_*.
}
\]

Therefore:

\[
\boxed{
R_A
=
\frac{
(\mathbf q_\Psi+\mathbf q_\Phi)^T\mathbf u_*
}{
2\mathbf q_\Psi^T\mathbf u_*
}.
}
\]

---

## 5. Route A — Dynamically large anisotropic-stress projection

Choose:

\[
\mathbf q_\Psi
=
\begin{pmatrix}
1\\
0
\end{pmatrix},
\]

\[
\mathbf q_\Phi
=
\begin{pmatrix}
41\\
0
\end{pmatrix}.
\]

Then:

\[
\boxed{
R_A=21.000000000.
}
\]

This reaches the optical target without a Newtonian-force cancellation.

Its cost is explicit:

\[
\boxed{
q_{\Phi}/q_{\Psi}=41.
}
\]

The field equations must dynamically generate a very large spatial-potential response.

### Verdict

Mathematically healthy within the reduced block.

Dynamically unexplained.

---

## 6. Route B — Newtonian-channel cancellation

Choose:

\[
\mathbf q_\Psi
=
\begin{pmatrix}
1\\
-1.73514055
\end{pmatrix},
\]

\[
\mathbf q_\Phi
=
\begin{pmatrix}
1\\
1
\end{pmatrix}.
\]

Then:

\[
\boxed{
R_A=21.000000000.
}
\]

The Newtonian projection is small because two contributions nearly cancel.

Define the tuning score:

\[
\boxed{
\mathcal T_\Psi
=
\frac{
|\mathbf q_\Psi^T\mathbf u_*|
}{
\sum_i|q_{\Psi,i}u_{*,i}|
}.
}
\]

The benchmark gives:

\[
\boxed{
\mathcal T_\Psi
=
0.019323281.
}
\]

That is a cancellation at approximately the two-percent level.

After scaling the total coupling so that:

\[
\epsilon_A^{\rm force}=0.05,
\]

the optical response is:

\[
\epsilon_A^{\rm lens}
=
1.050000000.
\]

With the inherited:

\[
\epsilon_\chi=0.05,
\]

one obtains:

\[
\mu_{++}
=
1.10,
\]

and:

\[
\Sigma_{+-}
=
-0.10.
\]

### Verdict

Mathematically possible.

Radiatively fragile unless a symmetry protects the Newtonian cancellation.

---

## 7. Projection scan

A Monte Carlo scan of:

\[
200,000
\]

order-one random projection pairs was performed using the same healthy reduced block.

Among positive-force samples, the fraction satisfying:

\[
21
\le
R_A
<
1000
\]

was:

\[
\boxed{
0.007273379.
}
\]

For those selected samples, the Newtonian tuning-score quantiles were:

| Quantile | \(\mathcal T_\Psi\) |
|---:|---:|
| 10% | 0.003894191 |
| 50% | 0.022534947 |
| 90% | 0.153276102 |

The projection-hierarchy quantiles were:

| Quantile | \(\max|q_\Phi|/\max|q_\Psi|\) |
|---:|---:|
| 10% | 0.710786201 |
| 50% | 2.174165971 |
| 90% | 13.885964532 |

### Result 15.2

Large optical slip is algebraically possible inside a healthy reduced block.

It is not generic.

The scan identifies two recurring mechanisms:

1. a large spatial-potential hierarchy;
2. a Newtonian-force cancellation.

Neither is yet derived naturally from the covariant AeST-plus-slip action.

![Reduced AeST projection scan](./JANUS_iteration15_AeST_projection_scan.png)

---

# Part II — Data-facing inference scaffold

## 8. Purpose

Iteration 14 generated a synthetic Dipole-Repeller-scale catalogue.

Iteration 15 adds:

- a deterministic angular mask;
- a source-redshift window;
- a template-amplitude fit;
- a sector jackknife;
- a radial covariance;
- a template-shuffle null test.

This is a software and inference self-test.

It is not evidence for a real astronomical signal.

---

## 9. Synthetic survey mask

The mask removes:

1. one inner-field quadrant patch;
2. one circular bright-star hole;
3. sources outside:
   \[
   0.20<z_s<2.50.
   \]

The original mock catalogue contains:

\[
50,000
\]

sources.

The selected sample contains:

\[
\boxed{
42,053
}
\]

sources.

The retained fraction is:

\[
\boxed{
0.841060000.
}
\]

---

## 10. Template fit

Fit:

\[
\Delta m_{\rm observed}
=
A
\Delta m_{\rm template}
+
b
+
\epsilon.
\]

The recovered amplitude is:

\[
\boxed{
A
=
0.993296036
\pm
0.012966259
}
\]

from the analytic covariance.

The 24-sector jackknife gives:

\[
\boxed{
\sigma_{A,{\rm JK}}
=
0.013139042.
}
\]

The offset is:

\[
\boxed{
b
=
0.000798677
\pm
0.000880147.
}
\]

The reduced chi-square is:

\[
\boxed{
\chi^2_\nu
=
0.993729360.
}
\]

The improvement over a constant-only model is:

\[
\boxed{
\Delta\chi^2
=
5868.512569290.
}
\]

### Result 15.3

The masked mock pipeline recovers the injected lensing template amplitude correctly.

![Masked radial mock residual](./JANUS_iteration15_masked_radial_residual.png)

---

## 11. Template-shuffle null test

Randomly shuffle the radial template over the selected catalogue:

\[
500
\]

times.

The null distribution has:

\[
\bar A_{\rm null}
=
0.000661159,
\]

\[
\sigma_{A,{\rm null}}
=
0.014286851.
\]

The true recovered amplitude is separated from the shuffle null by:

\[
\boxed{
69.478915092
}
\]

standard deviations.

This large separation is expected because the signal was injected by construction.

It verifies that the pipeline can distinguish the correct morphology from scrambled templates.

![Template-shuffle null test](./JANUS_iteration15_template_shuffle_null.png)

---

## 12. E/B null ledger

The Iteration-14 scalar convergence map has:

\[
\boxed{
P_B/P_E
=
1.057e-32.
}
\]

That is numerical zero.

The injected transverse-vector benchmark has a nonzero B-mode template.

A real catalogue analysis should therefore use:

- scalar E-mode template;
- scalar B-mode null;
- vector B-mode template;
- curl-deflection template;
- random-point and rotated-template nulls.

---

# Part III — Exact-background path-trigravity perturbation scaffold

## 13. Exact background retained

Iteration 14 integrated the published finite branch:

\[
\beta_{1,1}\beta_{2,1},
\qquad
B_{11}=1.5,
\qquad
r_1(N=0)=0.51.
\]

That exact background remains the anchor.

Iteration 15 adds a tensor-tree perturbation proxy evaluated directly along it.

---

## 14. Tensor-tree canonical proxy

Use canonical background scales:

\[
\mathbf c
=
\begin{pmatrix}
1\\
r_1\\
r_1r_2
\end{pmatrix}.
\]

Define the path incidence matrix:

\[
B
=
\begin{pmatrix}
1/c_+&-1/c_0&0\\
0&1/c_0&-1/c_-
\end{pmatrix}.
\]

Choose the diagnostic edge matrix:

\[
W
=
\mu_0^2
\begin{pmatrix}
r_1&0\\
0&r_2
\end{pmatrix},
\]

with:

\[
\mu_0=4H_0.
\]

Then:

\[
\boxed{
L_{\rm tensor}
=
B^TWB.
}
\]

The two nonzero eigenvalues are:

\[
\lambda_-(N),
\qquad
\lambda_+(N).
\]

Define Higuchi-like tensor-tree diagnostics:

\[
\boxed{
\mathcal H_-(N)
=
\lambda_-(N)-2H^2(N),
}
\]

\[
\boxed{
\mathcal H_+(N)
=
\lambda_+(N)-2H^2(N).
}
\]

---

## 15. Numerical proxy result

The simple canonical proxy is numerically valid over:

\[
\boxed{
-1.714211
\le
N
\le
3.000000.
}
\]

Earlier than this, the finite branch approaches:

\[
r_1r_2\to0,
\]

and the chosen canonical normalization becomes singular.

That is a limitation of the proxy, not proof of a physical instability.

At:

\[
N=0,
\]

the proxy gives:

\[
\lambda_-
=
38.431394616H_0^2,
\]

\[
\lambda_+
=
354.474191310H_0^2.
\]

Across its valid interval:

\[
\boxed{
\min\mathcal H_-
=
25.773909074H_0^2,
}
\]

\[
\boxed{
\min\mathcal H_+
=
71.938607231H_0^2.
}
\]

Both remain positive.

### Result 15.4

The exact-background tensor-tree proxy does not encounter a Higuchi-like tensor sign failure in its valid interval.

This does **not** prove scalar-sector stability.

![Exact-background trigravity tensor-tree proxy](./JANUS_iteration15_trigravity_tensor_tree_proxy.png)

---

## 16. Scalar constraint-reduction engine

For scalar perturbations, split variables into:

- dynamical fields:
  \[
  \mathbf q;
  \]
- nondynamical lapse/shift-type constraints:
  \[
  \mathbf n.
  \]

Write the quadratic block schematically as:

\[
S^{(2)}
=
\frac12
\int
\left[
\dot{\mathbf q}^TK_{qq}\dot{\mathbf q}
-
\mathbf q^TG_{qq}\mathbf q
+
2\mathbf n^TC_q\mathbf q
+
\mathbf n^TN_{nn}\mathbf n
\right].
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

In particular:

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

### Engine skeleton

```python
# Constraint elimination skeleton for the scalar sector.
# q: dynamical scalar perturbations
# n: lapse/shift-type nondynamical perturbations
#
# S^(2) = 1/2 [dot(q)^T Kqq dot(q)
#              - q^T Gqq q
#              + 2 n^T Cq q
#              + n^T Nnn n]
#
# Solve constraints:
#     n_* = - Nnn^{-1} Cq q
#
# Reduced operator:
#     O_red = O_qq - Cq^T Nnn^{-1} Cq
#
# In particular:
#     K_red = K_qq - K_qn K_nn^{-1} K_nq
#     G_red = G_qq - G_qn G_nn^{-1} G_nq
```

### Remaining wall

The exact coefficient matrices for the evolving:

\[
\beta_{1,1}\beta_{2,1}
\]

branch have not yet been generated from the full second-order multimetric action.

This requires a dedicated symbolic variation engine.

---

# Part IV — Updated JANUS verdict

## 17. What Iteration 15 resolves

Iteration 15 establishes:

1. a healthy reduced AeST-plus-slip Hessian can support:
   \[
   R_A=21;
   \]
2. there are two mechanisms:
   - large anisotropic-stress projection;
   - Newtonian-channel cancellation;
3. the cancellation mechanism can work at roughly two-percent tuning;
4. the large-slip region is algebraically available but not generic;
5. the synthetic data-facing pipeline survives masking, covariance estimation, and null testing;
6. the exact-background trigravity tensor-tree proxy remains Higuchi-positive in its valid interval;
7. the remaining trigravity scalar problem is now an explicit symbolic Schur-complement build.

---

## 18. What remains unresolved

### AeST-plus-slip

Still missing:

- derivation of the reduced benchmark matrices from the full covariant action;
- proof that:
  \[
  R_A\ge21
  \]
  occurs in a radiatively stable coefficient region;
- strong-field and binary-pulsar audit of the added slip mediator;
- full cosmological background and perturbation audit.

### Data-facing confrontation

Still missing:

- real sky coordinates and catalogues;
- survey masks and photometric calibration;
- intrinsic-alignment treatment;
- shape-noise covariance;
- foreground subtraction;
- catalogue-level likelihood against survey data.

### Trigravity

Still missing:

- exact scalar second-order action;
- lapse and shift elimination on the evolving branch;
- reduced scalar kinetic and gradient matrices;
- sound-speed eigenvalues;
- strong-coupling and branch-singularity map.

---

## 19. Ranking after Iteration 15

| Rank | Route | Verdict |
|---:|---|---|
| 1 | Visible-frame AeST-like fold-odd completion with auxiliary slip mode | reduced healthy target exists; covariant coefficient-space derivation still required |
| 2 | Hybrid heavy-even / k-mouflage-odd paired scalar | strongest implementable reciprocal scalar prototype |
| 3 | Exact-background path trigravity finite branch | background solved and tensor proxy healthy; scalar perturbation closure open |
| 4 | Minimal pure Einstein-aether longitudinal mode | stable but optically insufficient |
| 5 | Photon-only algebraic disformal slip | ruled out unless tensor principal metric moves with photon metric |
| 6 | Standard inverse-power chameleon | local module only |
| 7 | One-field opposite-charge symmetron | rejected |

---

# Part V — Iteration 16 work package

## Iteration 16 — Covariant coefficient derivation and exact multimetric scalar reduction

### Workstream A — AeST-plus-slip coefficient derivation

Starting from:

\[
S_{\rm AeST}
+
S_\pi
+
S_{\rm odd},
\]

derive the reduced matrices:

\[
K,
\qquad
G,
\qquad
M^2,
\qquad
\mathbf g,
\qquad
\mathbf q_\Psi,
\qquad
\mathbf q_\Phi
\]

directly from the covariant action.

Then determine whether the:

\[
R_A\ge21
\]

region survives:

- no-ghost conditions;
- hyperbolicity;
- tensor/photon cone alignment;
- radiative-stability estimates;
- preferred-frame constraints;
- binary-pulsar constraints.

### Workstream B — Real-catalogue adapter

Implement:

- catalogue import;
- celestial coordinates;
- survey masks;
- redshift calibration;
- covariance blocks;
- random-point null tests;
- E/B and curl templates;
- likelihood export.

### Workstream C — Symbolic trigravity Hessian

Generate the complete scalar second-order action on the exact:

\[
\beta_{1,1}\beta_{2,1}
\]

background.

Integrate constraints symbolically and numerically evaluate:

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

4. Tobias Mistele, Stacy McGaugh and Sabine Hossenfelder, *Aether scalar tensor theory confronted with weak lensing data at small accelerations*, arXiv:2301.03499.  
   https://arxiv.org/abs/2301.03499

5. Peter Verwayen, Constantinos Skordis and Céline Bœhm, *Aether Scalar Tensor theory: Quasistatic spherical solutions and their phenomenology*, arXiv:2304.05134.  
   https://arxiv.org/abs/2304.05134

6. Macarena Lagos, Tessa Baker, Pedro G. Ferreira and Johannes Noller, *A general theory of linear cosmological perturbations: scalar-tensor and vector-tensor theories*, arXiv:1604.01396.  
   https://arxiv.org/abs/1604.01396

7. Marvin Lüben, Yashar Akrami, Luca Amendola and Adam R. Solomon, *Aller guten Dinge sind drei: Cosmology with three interacting spin-2 fields*, arXiv:1604.04285.  
   https://arxiv.org/abs/1604.04285

8. Daisuke Yamauchi, Toshiya Namikawa and Atsushi Taruya, *Weak lensing generated by vector perturbations and detectability of cosmic strings*, arXiv:1205.2139.  
   https://arxiv.org/abs/1205.2139

---

# Embedded figures

- `JANUS_iteration15_AeST_projection_scan.png`
- `JANUS_iteration15_masked_radial_residual.png`
- `JANUS_iteration15_template_shuffle_null.png`
- `JANUS_iteration15_trigravity_tensor_tree_proxy.png`

---

# Generated Markdown deliverables

- `/mnt/data/JANUS_iteration_15_reduced_AeST_plus_slip_and_trigravity_perturbation_scaffold.md`
- `/mnt/data/JANUS_project_dossier_v16_complemented.md`

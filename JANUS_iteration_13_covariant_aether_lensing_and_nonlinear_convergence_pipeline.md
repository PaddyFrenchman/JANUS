# JANUS Iteration 13 — Covariant aether lensing sector and nonlinear convergence pipeline

**Project:** JANUS  
**Iteration:** 13  
**Status:** Completed benchmark derivation with explicit no-go boundary and reproducible ray-tracing outputs  
**Date:** 2026-05-31  

---

## 1. Executive result

Iteration 12 left one optical term unresolved:

\[
\Sigma_{+-}=1-\epsilon_\Xi-\epsilon_A.
\]

The fold-odd scalar term \(\epsilon_\Xi\) was explicit. The aether term \(\epsilon_A\) was not.

Iteration 13 derives a linear longitudinal-aether benchmark, ray-traces three negative-lens morphologies, and evolves a declared path-trigravity ratio proxy.

The main result is sharp:

> A stable, luminal minimal Einstein-aether longitudinal mode is optically too weak. It cannot produce negative hidden-sector convergence while keeping the same-sector force close to ordinary gravity. A viable completion needs a slip-enhanced AeST-like response, noncanonical aether structure, or an additional healthy mediator.

The calculation converts a vague architectural preference into a quantitative design target.

---

# Part I — Covariant aether lensing benchmark

## 2. Covariant action

Use Einstein-aether gravity:

\[
S_{\ae}
=
\frac{M_{\rm P}^2}{2}
\int d^4x\sqrt{-g}
\left[
R
-
K^{\alpha\beta}{}_{\mu\nu}
\nabla_\alpha A^\mu
\nabla_\beta A^\nu
+
\lambda(A_\mu A^\mu+1)
\right].
\]

The derivative tensor is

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
\]

Define

\[
c_{13}=c_1+c_3,
\qquad
c_{14}=c_1+c_4,
\qquad
c_{123}=c_1+c_2+c_3.
\]

The fold-odd k-mouflage scalar remains present:

\[
S_\chi
=
\int d^4x\sqrt{-g}
\left[
\mathcal M_\chi^4K_\chi(X_\chi)-U_\chi(\chi)
\right],
\]

with

\[
K_\chi(X)=-1+X+X^3.
\]

The fold-odd matter source is

\[
\mathcal J=T_+-T_-.
\]

---

## 3. Linear aether modes and stability conditions

Around flat spacetime with constant unit timelike aether, the Einstein-aether sector contains:

- two spin-2 modes;
- two spin-1 modes;
- one spin-0 mode.

The tensor speed is

\[
c_T^2=\frac{1}{1-c_{13}}.
\]

The scalar-mode kinetic coefficient and speed are

\[
Q_A
=
\frac{(1-c_{13})(2+c_{13}+3c_2)}{c_{123}},
\]

\[
c_A^2
=
\frac{c_{123}(2-c_{14})}
{c_{14}(1-c_{13})(2+c_{13}+3c_2)}.
\]

The transverse-vector kinetic coefficient and speed are

\[
Q_V=c_{14},
\]

\[
c_V^2
=
\frac{2c_1-c_{13}(2c_1-c_{13})}
{2c_{14}(1-c_{13})}.
\]

The minimum flat-background stability gates are

\[
Q_A>0,
\qquad
c_A^2>0,
\qquad
Q_V>0,
\qquad
c_V^2>0,
\qquad
c_T^2>0.
\]

---

## 4. Explicit stable and luminal benchmark

Choose:

| Parameter | Value |
|---|---:|
| \(c_1\) | 1e-05 |
| \(c_2\) | 1e-05 |
| \(c_3\) | -1e-05 |
| \(c_4\) | 0 |
| \(c_{13}\) | 0 |
| \(c_{14}\) | 1e-05 |
| \(c_{123}\) | 1e-05 |

The derived quantities are:

| Quantity | Value |
|---|---:|
| \(Q_A\) | 200003 |
| \(c_A^2\) | 0.999980000 |
| \(Q_V\) | 1e-05 |
| \(c_V^2\) | 1.000000000 |
| \(c_T^2\) | 1.000000000 |
| \(\alpha_1\) | -4e-05 |
| \(\alpha_2\) | 1.00001e-10 |

This diagnostic point is:

- linearly ghost-free;
- hyperbolic at flat-background level;
- luminal in the tensor sector;
- compatible with the standard preferred-frame benchmark bounds at this order.

It is not a complete cosmological fit.

---

## 5. Longitudinal aether response

Let \(v_A\) denote the gauge-invariant longitudinal aether scalar mode.

At quadratic level, write

\[
S_A^{(2)}
=
\frac{M_{\rm P}^2}{2}
\int d^4x\,a^3Q_A
\left[
\dot v_A^2
-
c_A^2\frac{(\nabla v_A)^2}{a^2}
-
m_A^2v_A^2
\right].
\]

Parameterize the lowest-order fold-odd source term as

\[
S_{AJ}
=
\int d^4x\,a^3
\frac{g_J}{M_{\rm P}}
v_A
\left(
\delta\rho_+-\delta\rho_-
\right).
\]

This source term is a benchmark operator.

A complete two-fold covariant theory must derive it from declared matter metrics or a scalar-aether mixing operator. It is not automatically forced by pure Einstein-aether gravity.

In the quasistatic limit:

\[
v_A(k,a)
=
\frac{g_J/M_{\rm P}}
{Q_A(c_A^2k^2/a^2+m_A^2)}
\left(
\delta\rho_+-\delta\rho_-
\right).
\]

---

## 6. Force and lensing projections

Write the visible potentials as

\[
\Psi_+
=
\Psi_E
+
\frac{q_{\Psi\chi}\chi}{M_{\rm P}}
+
\frac{q_{\Psi A}v_A}{M_{\rm P}},
\]

\[
\Phi_+
=
\Phi_E
+
\frac{q_{\Phi\chi}\chi}{M_{\rm P}}
+
\frac{q_{\Phi A}v_A}{M_{\rm P}}.
\]

Massive visible matter responds to \(\Psi_+\).

Positive-energy photons respond to

\[
W_+=\frac{\Phi_++\Psi_+}{2}.
\]

Define

\[
A_A(k,a)
=
\frac{k^2}{k^2+a^2m_A^2/c_A^2}.
\]

The aether-force and aether-lensing coefficients are

\[
\epsilon_A^{\rm force}
=
\frac{2g_Jq_{\Psi A}}{Q_Ac_A^2}
A_A(k,a),
\]

\[
\epsilon_A^{\rm lens}
=
\frac{g_J(q_{\Psi A}+q_{\Phi A})}{Q_Ac_A^2}
A_A(k,a).
\]

The benchmark kernels are

\[
\mu_{++}
=
1+\epsilon_\chi+\epsilon_A^{\rm force},
\]

\[
\mu_{+-}
=
1-\epsilon_\chi-\epsilon_A^{\rm force},
\]

\[
\Sigma_{++}
=
1+\epsilon_\chi+\epsilon_A^{\rm lens},
\]

\[
\Sigma_{+-}
=
1-\epsilon_\chi-\epsilon_A^{\rm lens}.
\]

A hidden-sector overdensity is a negative lens when

\[
\Sigma_{+-}<0.
\]

---

## 7. Minimal pure-aether diagnostic fails

For the minimal pure Einstein-aether scalar polarization benchmark, use

\[
q_{\Psi A}=1,
\qquad
q_{\Phi A}=\frac{c_{14}}{2}.
\]

The lensing-to-force ratio is

\[
R_A^{\rm minimal}
=
\frac{\epsilon_A^{\rm lens}}
{\epsilon_A^{\rm force}}
=
\frac{1+c_{14}/2}{2}
\simeq
0.500002500.
\]

Impose a conservative same-sector force budget:

\[
\mu_{++}-1\le0.10.
\]

Allocate:

\[
\epsilon_\chi=0.05,
\qquad
\epsilon_A^{\rm force}=0.05.
\]

Then:

\[
\epsilon_A^{\rm lens}
\simeq
0.025000125,
\]

and:

\[
\Sigma_{+-}
\simeq
0.924999875
>0.
\]

### Iteration-13 no-go boundary

The stable minimal pure-aether scalar mode does not generate negative convergence while ordinary gravity remains close to acceptable.

---

## 8. Slip-enhancement target for an AeST-like completion

Keep:

\[
\epsilon_\chi=0.05,
\qquad
\epsilon_A^{\rm force}=0.05.
\]

Then:

\[
\mu_{++}=1.100000.
\]

Negative convergence requires:

\[
\epsilon_A^{\rm lens}>0.95.
\]

Choose a diagnostic target:

\[
\epsilon_A^{\rm lens}=1.050000.
\]

Then:

\[
\Sigma_{+-}=-0.100000.
\]

The required lensing-to-force ratio is:

\[
R_A
=
\frac{\epsilon_A^{\rm lens}}
{\epsilon_A^{\rm force}}
=
21.000000.
\]

Equivalently:

\[
\frac{q_{\Phi A}}{q_{\Psi A}}
=
41.000000.
\]

### Interpretation

A successful completion needs a large positive spatial-potential response relative to the Newtonian-force response.

Pure Einstein-aether polarization does not provide it.

An AeST-like or generalized-aether completion must generate it dynamically through:

- scalar-vector mixing;
- noncanonical aether functions;
- anisotropic stress;
- or an additional stable mediator.

The required slip is now a numerical design target.

---

## 9. Transverse-vector optical signature

The longitudinal scalar mode modifies E-mode convergence and shear.

A genuine transverse-vector perturbation can additionally produce:

- B-mode cosmic shear;
- curl-mode deflection.

These would be distinctive tests of an aether completion.

The current pipeline models the scalar E-mode sector only.

---

# Part II — Nonlinear convergence maps

## 10. Ray-tracing equations

In Fourier space:

\[
\hat\gamma_1
=
\frac{k_x^2-k_y^2}{k_x^2+k_y^2}
\hat\kappa,
\]

\[
\hat\gamma_2
=
\frac{2k_xk_y}{k_x^2+k_y^2}
\hat\kappa.
\]

The shear magnitude is:

\[
|\gamma|
=
\sqrt{\gamma_1^2+\gamma_2^2}.
\]

The magnification is:

\[
\mu
=
\frac{1}{(1-\kappa)^2-|\gamma|^2}.
\]

The magnitude shift is:

\[
\Delta m
=
-2.5\log_{10}\mu.
\]

---

## 11. Profile comparison

Three projected hidden-sector profiles were ray-traced:

1. a uniform negative sphere;
2. a shell-like negative profile;
3. a compensated void-wall profile.

| Profile | Central mean \(\Delta m\) | Radius of maximum dimming | Maximum mean \(\Delta m\) |
|---|---:|---:|---:|
| uniform negative sphere | 0.303478 | 0.006250 | 0.303478 |
| shell like negative profile | 0.000000 | 0.906250 | 0.294755 |
| compensated void wall | 0.246050 | 0.006250 | 0.246050 |

### Finding 13.1

The uniform negative sphere produces central dimming.

The shell-like profile produces a ring-shaped demagnification pattern.

The compensated void-wall profile produces a sign-changing optical morphology:

- a dimmed core;
- a compensating bright or weakly magnified wall;
- a shear ridge near the transition.

The ring is a projected-profile signature, not a universal synonym for negative mass.

---

## 12. Ray-tracing deliverables

Generated scalar E-mode maps:

- convergence \(\kappa\);
- shear magnitude \(|\gamma|\);
- magnitude shift \(\Delta m\).

Arrays:

- `JANUS_iteration13_raytrace_maps.npz`

Radial profiles:

- `JANUS_iteration13_raytrace_radial_profiles.csv`

Summary:

- `JANUS_iteration13_raytrace_profile_summary.csv`

---

# Part III — Evolving-ratio path-trigravity diagnostic

## 13. Scope boundary

A complete generic FLRW trigravity scalar audit requires:

1. the exact background-ratio equations;
2. lapse-ratio evolution;
3. time-dependent constraint elimination;
4. exact reduced scalar matrices.

That calculation remains open.

Iteration 13 implements an **adiabatic instantaneous-proportional proxy**.

It detects where a declared ratio trajectory drives the instantaneous reduced eigenvalues toward strong coupling or a Higuchi-type sign failure.

It is not a solved cosmological branch.

---

## 14. Declared ratio trajectory

Let:

\[
r_L(z)
=
1+0.18\frac{z}{1+z},
\]

\[
r_R(z)
=
1-0.12\frac{z}{1+z}.
\]

Let:

\[
w_L(z)=m_0^2r_L(z),
\]

\[
w_R(z)=m_0^2r_R(z),
\]

with:

\[
m_0=4H_0.
\]

Define:

\[
c_+=1,
\qquad
c_0=r_L,
\qquad
c_-=r_Lr_R.
\]

The instantaneous canonical mass matrix is:

\[
L(z)
=
B(z)^TW(z)B(z),
\]

with:

\[
B(z)
=
\begin{pmatrix}
1/c_+ & -1/c_0 & 0 \\
0 & 1/c_0 & -1/c_-
\end{pmatrix},
\]

and:

\[
W(z)
=
\operatorname{diag}(w_L,w_R).
\]

---

## 15. Instantaneous reduced matrices

Let:

\[
\lambda_-(z),
\qquad
\lambda_+(z)
\]

be the nonzero mass eigenvalues.

Use:

\[
H^2(z)
=
H_0^2
\left[
0.3(1+z)^3+0.7
\right].
\]

The adiabatic proxy matrices are:

\[
K_{\rm red}(z)
=
\begin{pmatrix}
1-2H^2/\lambda_- & 0 \\
0 & 1-2H^2/\lambda_+
\end{pmatrix},
\]

\[
G_{\rm red}(z)
=
K_{\rm red}(z).
\]

The equality of the gradient and kinetic matrices applies only inside this instantaneous proportional proxy.

Flags:

- healthy: \(\min K>0.05\);
- strong-coupling warning: \(0<\min K<0.05\);
- ghost or gradient failure: \(\min K\le0\).

---

## 16. Numerical boundaries

The first strong-coupling warning occurs near:

\[
z\simeq1.820.
\]

The first sign failure occurs near:

\[
z\simeq1.870.
\]

### Finding 13.2

Allowing the ratios to evolve shifts the boundary relative to the fixed-mass continuation.

It does not automatically cure the problem.

A viable path-trigravity cosmology must solve the ratio evolution dynamically and remain in the positive reduced-matrix region throughout the relevant history.

---

# Part IV — Updated verdict

## 17. What Iteration 13 resolves

Iteration 13 replaces the placeholder \(\epsilon_A\) with an explicit longitudinal-aether benchmark calculation.

It establishes:

1. stable and luminal Einstein-aether points exist;
2. the minimal pure-aether scalar polarization is optically too weak;
3. negative hidden-sector convergence with a modest matter-force deviation requires large slip enhancement;
4. that enhancement must be derived from a broader AeST-like or generalized-aether action;
5. nonlinear convergence morphologies are profile-dependent and directly ray-traceable;
6. trigravity ratio evolution must be tracked dynamically because stability boundaries remain nearby.

---

## 18. Updated ranking

| Rank | Route | Verdict |
|---:|---|---|
| 1 | Fold-odd k-mouflage plus AeST-like slip-enhanced aether response | strongest route; slip-generating covariant action still required |
| 2 | Hybrid heavy-even / k-mouflage-odd paired scalar | strongest implementable reciprocal scalar prototype |
| 3 | Path trigravity with dynamically evolved ratios | finite-range benchmark; full FLRW constraint reduction still open |
| 4 | Minimal pure Einstein-aether longitudinal completion | stable but optically insufficient |
| 5 | Scalar-only direct TeVeS-like completion | explicit weak-field kernel, coupling-overlap obstruction remains |
| 6 | Standard inverse-power chameleon | local module only |
| 7 | One-field opposite-charge symmetron | rejected |

---

# Part V — Iteration 14 work package

## Iteration 14 — Slip-generating AeST action and data-facing convergence observables

### Workstream A — Covariant slip-generating action

Construct the smallest two-fold action capable of producing:

\[
\frac{q_{\Phi A}}{q_{\Psi A}}
\gtrsim
41.000000
\]

without introducing:

- a ghost;
- a gradient instability;
- a tensor-speed mismatch;
- an unacceptable same-sector force enhancement.

Candidate operators:

- noncanonical generalized-aether functions;
- scalar-aether kinetic mixing;
- controlled derivative-disformal terms;
- an additional heavy stable auxiliary mediator.

### Workstream B — Data-facing ray tracing

Extend the ray tracer to:

- source-redshift distributions;
- angular-diameter distances;
- E/B shear decomposition;
- curl-mode deflection from transverse aether perturbations;
- compensated profiles calibrated to Dipole-Repeller-scale geometry;
- mock-catalogue magnitude residuals.

### Workstream C — Full path-trigravity background solver

Replace the declared ratio proxy with:

- exact minisuperspace background equations;
- lapse-ratio evolution;
- dynamic \(r_L(a)\), \(r_R(a)\);
- exact time-dependent constraint elimination;
- reduced scalar kinetic and gradient matrices;
- numerical branch tracking.

---

# References

1. T. Jacobson, *Einstein-aether gravity: a status report*, arXiv:0801.1547.  
   https://arxiv.org/abs/0801.1547

2. J. Oost, S. Mukohyama, A. Wang, *Constraints on Einstein-aether theory after GW170817*, arXiv:1802.04303.  
   https://arxiv.org/abs/1802.04303

3. C. Skordis, T. Zlosnik, *A new relativistic theory for Modified Newtonian Dynamics*, arXiv:2007.00082.  
   https://arxiv.org/abs/2007.00082

4. C. Skordis, T. Zlosnik, *Aether scalar tensor theory: Linear stability on Minkowski space*, arXiv:2109.13287.  
   https://arxiv.org/abs/2109.13287

5. M. Bataki, C. Skordis, T. Zlosnik, *Aether scalar tensor theory: Hamiltonian Formalism*, arXiv:2307.15126.  
   https://arxiv.org/abs/2307.15126

6. T. Mistele, S. McGaugh, S. Hossenfelder, *Aether scalar tensor theory confronted with weak lensing data at small accelerations*, arXiv:2301.03499.  
   https://arxiv.org/abs/2301.03499

7. M. Pantiri et al., *Ray-traced weak lensing convergence in screened modified gravity theories*, arXiv:2604.08393.  
   https://arxiv.org/abs/2604.08393

8. D. Yamauchi et al., *Weak lensing generated by vector perturbations and detectability of cosmic strings*, arXiv:1205.2139.  
   https://arxiv.org/abs/1205.2139

9. J. Flinckman, S. F. Hassan, *Mass spectrum and linear perturbations of ghost-free multi-spin-2 theory*, arXiv:2410.09439.  
   https://arxiv.org/abs/2410.09439

10. M. Lüben et al., *Aller guten Dinge sind drei: Cosmology with three interacting spin-2 fields*, arXiv:1604.04285.  
    https://arxiv.org/abs/1604.04285

---

# Generated exports

- `/mnt/data/JANUS_iteration_13_covariant_aether_lensing_and_nonlinear_convergence_pipeline.md`
- `/mnt/data/janus_iteration13_pipeline.py`
- `/mnt/data/JANUS_iteration13_package.zip`
- `/mnt/data/JANUS_project_dossier_v14_complemented.md`

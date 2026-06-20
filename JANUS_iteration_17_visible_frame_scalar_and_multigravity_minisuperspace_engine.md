# JANUS Iteration 17 — Visible-frame scalar reduction boundary, celestial catalogue deployment, and exact multigravity minisuperspace Hessian

**Project:** JANUS  
**Iteration:** 17  
**Status:** Completed exact partial reduction with explicit remaining full-FLRW wall  
**Date:** 2026-05-31  

---

## 1. Executive result

Iteration 17 advances the JANUS programme along three fronts.

### Exact results obtained

1. In the minimal visible-frame AeST quasistatic limit:

\[
\Psi=\Phi.
\]

Therefore the modified force response and modified Weyl-lensing response coincide:

\[
\boxed{
R_A
=
\frac{\epsilon_A^{\rm lens}}
{\epsilon_A^{\rm force}}
=
1.
}
\]

Minimal visible-frame AeST is therefore cone-safe but cannot by itself generate the Iteration-13 target:

\[
R_A\ge21.
\]

2. A generalized two-mediator visible-frame reduction shows that a fold-odd scalar source can be transferred into an aether-like channel by healthy mixing.

However, mixing alone does not remove the optical hierarchy problem.

A benchmark with:

\[
\lambda=-0.95
\]

still requires an anisotropic-stress projection of approximately:

\[
\eta\simeq42.2
\]

to reach:

\[
R_A\simeq21.045.
\]

3. The exact diagonal minisuperspace interaction potential for the:

\[
\beta_{1,1}\beta_{2,1}
\]

path-trigravity branch has been generated symbolically.

For the pairwise:

\[
\beta_1
\]

interactions, the lapse-lapse Hessian is identically zero:

\[
\boxed{
H_{NN}=0.
}
\]

This makes lapse linearity and the primary constraint structure manifest in minisuperspace.

### Boundaries retained

- The visible-frame scalar calculation is an exact quasistatic reduced audit, not the complete FLRW scalar Hessian of the covariant AeST-plus-fold action.
- The multigravity Hessian engine is exact for diagonal minisuperspace perturbations of the pairwise interaction potential. It is not yet the complete inhomogeneous scalar perturbation reduction with shifts, shear scalars, and Einstein-Hilbert kinetic blocks.
- The catalogue deployment code is ready for real inputs but has been validated only on synthetic sources.

---

# Part I — Visible-frame scalar reduction

## 2. Minimal AeST lensing theorem

Use the visible metric:

\[
q_{\mu\nu}
\]

as the shared principal metric for:

- positive-energy photons;
- visible matter;
- tensor gravitational waves.

The minimal AeST quasistatic weak-field limit gives:

\[
\boxed{
\Psi=\Phi.
}
\]

Massive particles respond to:

\[
\Psi.
\]

Photons respond to the Weyl potential:

\[
W
=
\frac{\Psi+\Phi}{2}.
\]

Therefore:

\[
W=\Psi,
\]

and:

\[
\boxed{
R_A
=
\frac{\delta W}{\delta\Psi}
=
1.
}
\]

### Result 17.1

Minimal visible-frame AeST avoids the photon/tensor cone mismatch.

It does not produce enhanced negative lensing.

This is a precise limitation, not a defect in bookkeeping.

---

## 3. Generalized two-mediator reduction

Retain two static mediator perturbations:

\[
\mathbf u
=
\begin{pmatrix}
\Xi\\
v_A
\end{pmatrix}.
\]

Use the reduced static kernel:

\[
\boxed{
H
=
\begin{pmatrix}
1&\lambda\\
\lambda&1
\end{pmatrix},
\qquad
|\lambda|<1.
}
\]

The fold-odd source vector is:

\[
\boxed{
\mathbf g
=
\begin{pmatrix}
1\\
\varepsilon_A^{\rm direct}
\end{pmatrix}.
}
\]

The first component is the derived reciprocal scalar trace source.

The direct aether source is constrained by multimessenger cone alignment:

\[
\varepsilon_A^{\rm direct}
\sim
2\times10^{-15}.
\]

The static response is:

\[
\boxed{
\mathbf u_*
=
H^{-1}
\mathbf g
\,
\mathcal J.
}
\]

Let:

\[
\mathbf p
=
\begin{pmatrix}
1\\
0
\end{pmatrix}
\]

project into the Newtonian-force channel.

Let:

\[
\mathbf r
=
\begin{pmatrix}
0\\
\eta
\end{pmatrix}
\]

be an anisotropic-stress projection into the spatial-potential channel.

Then:

\[
\epsilon_A^{\rm force}
=
\mathbf p^T
\mathbf u_*,
\]

\[
\epsilon_A^{\rm lens}
=
\left(
\mathbf p
+
\frac12
\mathbf r
\right)^T
\mathbf u_*.
\]

Therefore:

\[
\boxed{
R_A
=
1
+
\frac{
\mathbf r^T\mathbf u_*
}{
2\mathbf p^T\mathbf u_*
}.
}
\]

---

## 4. Explicit healthy benchmark

Choose:

\[
\lambda
=
-0.950000,
\]

\[
\eta
=
42.200000.
\]

Then:

\[
H
=
\begin{pmatrix}
1&-0.950000\\
-0.950000&1
\end{pmatrix}.
\]

Its eigenvalues are:

\[
\boxed{
\lambda_H^{(1)}
=
0.050000000,
}
\]

\[
\boxed{
\lambda_H^{(2)}
=
1.950000000.
}
\]

Both are positive.

The static response is:

\[
\boxed{
\mathbf u_*
=
\begin{pmatrix}
10.256410256\\
9.743589744
\end{pmatrix}
\mathcal J.
}
\]

The Newtonian projection is:

\[
\epsilon_A^{\rm force}
=
10.256410256.
\]

The optical projection is:

\[
\epsilon_A^{\rm lens}
=
215.846153846.
\]

Hence:

\[
\boxed{
R_A
=
21.045000000.
}
\]

### Result 17.2

Healthy mixing can transfer the reciprocal scalar source into an aether-like channel.

But the benchmark still needs:

\[
\eta
\simeq
42.
\]

Dynamic mixing does not dissolve the hierarchy-or-cancellation theorem.

It merely changes where the hierarchy lives.

![Visible-frame mixing scan](./JANUS_iteration17_visible_frame_mixing.png)

---

## 5. Hierarchy-or-cancellation theorem retained

Define:

\[
\delta
=
\frac{
|\mathbf q_\Psi^T\mathbf v|
}{
\|\mathbf q_\Psi\|
\,
\|\mathbf v\|
},
\]

and:

\[
\Lambda
=
\frac{
\|\mathbf q_\Phi\|
}{
\|\mathbf q_\Psi\|
}.
\]

Then:

\[
\boxed{
|R_A|
\le
\frac12
\left(
1+\frac{\Lambda}{\delta}
\right).
}
\]

Therefore:

\[
\boxed{
R_A\ge21
\quad\Longrightarrow\quad
\frac{\Lambda}{\delta}
\ge41.
}
\]

A large JANUS optical response still requires:

- a large spatial-potential hierarchy;
- a few-percent Newtonian-force cancellation;
- or both.

![Hierarchy-or-cancellation theorem](./JANUS_iteration17_hierarchy_or_cancellation.png)

---

# Part II — Celestial catalogue deployment

## 6. Supergalactic-to-ICRS transformation

Iteration 16 stored the Dipole-Repeller centre in supergalactic Cartesian velocity coordinates:

\[
\boxed{
[SGX,SGY,SGZ]
=
[11,000,-6,000,10,000]
\ \mathrm{km\,s^{-1}}.
}
\]

Iteration 17 adds an explicit coordinate transformation.

Use the supergalactic basis:

- supergalactic x-axis:
  \[
  SGL=0,
  \quad
  SGB=0,
  \]
  at Galactic:
  \[
  l=137.37^\circ,
  \quad
  b=0^\circ;
  \]
- north supergalactic pole:
  \[
  l=47.37^\circ,
  \quad
  b=6.32^\circ.
  \]

The transformed Galactic direction is:

\[
\boxed{
l
=
93.431686^\circ,
}
\]

\[
\boxed{
b
=
-17.657620^\circ.
}
\]

Using the standard J2000 Galactic-to-ICRS rotation, the approximate ICRS direction is:

\[
\boxed{
RA
=
336.955960^\circ,
}
\]

\[
\boxed{
Dec
=
36.855359^\circ.
}
\]

The radial velocity-coordinate norm remains:

\[
\boxed{
R
=
16031.220
\ \mathrm{km\,s^{-1}}.
}
\]

Generated configuration:

- `JANUS_iteration17_dipole_repeller_icrs_config.json`

### Scope note

This is a coordinate deployment aid.

It does not convert the reconstructed velocity-coordinate distance into a precision cosmological distance estimator.

---

## 7. Catalogue adapter v2

Generated adapter:

- `janus_iteration17_catalog_adapter_v2.py`

The adapter now supports:

- built-in Dipole-Repeller centre transformation;
- tangent-plane projection;
- redshift and quality cuts;
- weighted template fit;
- template-shuffle null;
- rotation-null angle export;
- JSON likelihood-summary export.

Required columns:

| Column | Meaning |
|---|---|
| `ra_deg` | source right ascension |
| `dec_deg` | source declination |
| `z_source` | source redshift |
| `magnitude_residual` | calibrated magnitude residual |
| `magnitude_error` | residual uncertainty |
| `template_delta_magnitude` | JANUS lensing template |

Optional:

| Column | Meaning |
|---|---|
| `object_id` | source identifier |
| `quality_flag` | positive value retains source |

---

## 8. Celestial self-test

The self-test uses synthetic sky coordinates centred on:

\[
RA
=
336.955960^\circ,
\]

\[
Dec
=
36.855359^\circ.
\]

Input sources:

\[
50,000.
\]

Selected sources:

\[
49,020.
\]

The recovered amplitude is:

\[
\boxed{
A
=
1.001992888
\pm
0.011179184.
}
\]

The shuffle-null distribution has:

\[
\bar A_{\rm null}
=
-0.000096627,
\]

\[
\sigma_{\rm null}
=
0.011162824.
\]

The injected template is separated by:

\[
\boxed{
89.770255
}
\]

null standard deviations.

### Interpretation

The celestial adapter path works.

This is a software self-test, not observational evidence.

![Catalogue-adapter null test](./JANUS_iteration17_catalog_adapter_null_test.png)

---

# Part III — Exact path-trigravity minisuperspace Hessian

## 9. Pairwise beta-one path potential

Consider the path:

\[
g_+
\longleftrightarrow
g_0
\longleftrightarrow
g_-.
\]

Restrict to diagonal minisuperspace metrics with lapses:

\[
N_+,
\qquad
N_0,
\qquad
N_-,
\]

and scale factors:

\[
a_+,
\qquad
a_0,
\qquad
a_-.
\]

For:

\[
\beta_1
\]

pair interactions, the exact diagonal minisuperspace path potential is:

\[
\boxed{
\begin{aligned}
U_{\rm path}
=
&
\beta_{1,1}
\left(
N_0a_+^3
+
3N_+a_+^2a_0
\right)
\\
&
+
\beta_{2,1}
\left(
N_-a_0^3
+
3N_0a_0^2a_-
\right).
\end{aligned}
}
\]

This expression is generated from the pairwise dRGT/vielbein structure.

---

## 10. Exact lapse linearity

Let:

\[
\mathbf N
=
\begin{pmatrix}
N_+\\
N_0\\
N_-
\end{pmatrix},
\]

and:

\[
\mathbf a
=
\begin{pmatrix}
a_+\\
a_0\\
a_-
\end{pmatrix}.
\]

The full potential Hessian is split into:

\[
\boxed{
H
=
\begin{pmatrix}
H_{NN}&H_{Na}\\
H_{aN}&H_{aa}
\end{pmatrix}.
}
\]

Direct symbolic differentiation gives:

\[
\boxed{
H_{NN}
=
\begin{pmatrix}
0&0&0\\
0&0&0\\
0&0&0
\end{pmatrix}.
}
\]

The mixed lapse-scale block is:

\[
\boxed{
H_{Na}
=
\begin{pmatrix}
6\beta_{1,1}a_0a_+&
3\beta_{1,1}a_+^2&
0
\\
3\beta_{1,1}a_+^2&
6\beta_{2,1}a_0a_-&
3\beta_{2,1}a_0^2
\\
0&
3\beta_{2,1}a_0^2&
0
\end{pmatrix}.
}
\]

The scale-scale block is:

\[
\boxed{
H_{aa}
=
\begin{pmatrix}
6\beta_{1,1}(N_0a_+ + N_+a_0)&
6\beta_{1,1}N_+a_+&
0
\\
6\beta_{1,1}N_+a_+&
6\beta_{2,1}(N_0a_-+N_-a_0)&
6\beta_{2,1}N_0a_0
\\
0&
6\beta_{2,1}N_0a_0&
0
\end{pmatrix}.
}
\]

### Result 17.3

The pairwise:

\[
\beta_1
\]

path potential is exactly linear in all three lapses in diagonal minisuperspace.

The primary constraint architecture is manifest.

This is the first explicit interaction-Hessian component of the arbitrary-background multigravity engine.

---

## 11. Evaluation along the exact branch

Evaluate the Hessian along the exact Iteration-14 background:

\[
\beta_{1,1}\beta_{2,1},
\qquad
B_{11}=1.5,
\qquad
r_1(N=0)=0.51.
\]

Use instantaneous normalized scales:

\[
a_+=1,
\]

\[
a_0=r_1,
\]

\[
a_-=r_1r_2,
\]

and normalized lapses:

\[
N_+=1,
\]

\[
N_0=N_1/a,
\]

\[
N_-=N_2/a.
\]

Across the integrated branch:

\[
\min
\sigma_{\min}
(H_{Na})
=
3.338852014e-31.
\]

The largest mixed singular value is:

\[
\max
\sigma_{\max}
(H_{Na})
=
7.312463213e+00.
\]

The scale-scale potential Hessian spans:

\[
\min
\lambda(H_{aa})
=
-5.999992843e+00,
\]

to:

\[
\max
\lambda(H_{aa})
=
1.467874115e+01.
\]

### Interpretation

The mixed lapse-scale constraint couplings remain explicitly computable throughout the branch.

The scale-scale potential block is not positive definite.

That is not, by itself, a ghost diagnosis.

The full scalar stability problem requires:

- Einstein-Hilbert kinetic blocks;
- shift perturbations;
- scalar shear perturbations;
- gauge fixing;
- full constraint elimination.

![Mixed lapse-scale singular values](./JANUS_iteration17_multigravity_HNa_singular_values.png)

![Scale-scale potential Hessian eigenvalues](./JANUS_iteration17_multigravity_Haa_eigenvalues.png)

---

## 12. Executable minisuperspace engine

Generated engine:

- `janus_iteration17_multigravity_minisuperspace_engine.py`

The engine:

1. constructs the exact path potential;
2. differentiates it symbolically;
3. extracts:
   \[
   H_{NN},
   \quad
   H_{Na},
   \quad
   H_{aa};
   \]
4. verifies:
   \[
   H_{NN}=0.
   \]

Generated machine-readable files:

- `JANUS_iteration17_multigravity_minisuperspace_hessian.json`
- `JANUS_iteration17_multigravity_minisuperspace_hessian_scan.csv`

---

## 13. Remaining full multigravity wall

The new engine solves the diagonal potential sector.

It does not yet solve the complete scalar perturbation problem.

The next engine layer must add:

1. scalar lapse perturbations:
   \[
   A_i;
   \]
2. scalar shifts:
   \[
   B_i;
   \]
3. curvature perturbations:
   \[
   \psi_i;
   \]
4. scalar shears:
   \[
   E_i;
   \]
5. Einstein-Hilbert kinetic terms;
6. the complete pairwise potential expansion in Fourier space;
7. gauge fixing;
8. Schur elimination;
9. numerical evaluation of:
   \[
   K_{\rm red}(N,k),
   \]
   \[
   G_{\rm red}(N,k),
   \]
   \[
   c_s^2(N,k).
   \]

The arbitrary-background vielbein-to-metric perturbation formalism remains the appropriate route.

---

# Part IV — Updated verdict

## 14. What Iteration 17 resolves

Iteration 17 establishes:

1. minimal visible-frame AeST gives:
   \[
   R_A=1;
   \]
2. healthy scalar-aether mixing can transfer the fold-odd source into an aether-like channel;
3. mixing alone does not remove the need for a large anisotropic-stress projection or Newtonian cancellation;
4. the Dipole-Repeller centre is transformed from supergalactic Cartesian velocity coordinates to an approximate ICRS sky direction;
5. catalogue deployment code is ready for real survey inputs;
6. the exact pairwise:
   \[
   \beta_1
   \]
   path potential is generated symbolically;
7. exact minisuperspace lapse linearity is verified:
   \[
   H_{NN}=0;
   \]
8. mixed lapse-scale and scale-scale potential Hessians are evaluated along the exact cosmological branch.

---

## 15. What remains unresolved

### Visible-frame optical completion

Still missing:

- a complete covariant scalar reduction on Minkowski and FLRW backgrounds;
- dynamically generated anisotropic stress large enough to reach:
  \[
  R_A\ge21;
  \]
- no-ghost and hyperbolicity tests for that full reduction;
- preferred-frame constraints;
- binary-pulsar constraints;
- strong-field horizon analysis.

### Catalogue confrontation

Still missing:

- an actual selected survey catalogue;
- photometric calibration;
- survey masks;
- foreground and extinction modelling;
- covariance validation;
- non-axisymmetric templates;
- rotation-null template recomputation;
- observational likelihood.

### Trigravity

Still missing:

- full inhomogeneous scalar expansion;
- Einstein-Hilbert scalar kinetic blocks;
- shift and shear constraint blocks;
- full Schur reduction;
-:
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

## 16. Updated ranking

| Rank | Route | Verdict |
|---:|---|---|
| 1 | Visible-frame AeST-like fold-odd completion with dynamically generated anisotropic stress | cone-safe base; minimal limit gives \(R_A=1\); enhanced healthy slip remains open |
| 2 | Hybrid heavy-even / k-mouflage-odd paired scalar | strongest implementable reciprocal scalar prototype |
| 3 | Exact-background path trigravity finite branch with symbolic minisuperspace Hessian engine | lapse linearity verified; full scalar reduction open |
| 4 | Minimal pure Einstein-aether longitudinal mode | stable but optically insufficient |
| 5 | Direct disformal aether-source route on shared tensor metric | covariantly derivable but multimessenger-suppressed |
| 6 | Photon-only algebraic disformal slip | ruled out unless tensor principal metric moves with photon metric |
| 7 | Standard inverse-power chameleon | local module only |
| 8 | One-field opposite-charge symmetron | rejected |

---

# Part V — Iteration 18 work package

## Iteration 18 — Full Fourier scalar blocks and survey-catalogue confrontation

### Workstream A — Covariant visible-frame scalar block

Expand:

\[
S_{\rm core}
[q,A,\varphi]
+
S_\Xi[q,\Xi]
+
\sum_s
S_m^{(s)}[\psi_s,h_s]
\]

around:

1. Minkowski background;
2. FLRW background.

Derive:

- scalar gauge transformations;
- unit-aether constraint;
- lapse and shift constraints;
- reduced kinetic matrix;
- reduced gradient matrix;
- static response matrix;
- generated:
  \[
  \Phi-\Psi;
  \]
-:
  \[
  R_A(k,a);
  \]
- no-ghost and hyperbolicity region.

### Workstream B — Survey catalogue deployment

Use:

- `janus_iteration17_catalog_adapter_v2.py`

with a selected catalogue.

Add:

- extinction correction;
- photometric zero-point handling;
- configurable sky masks;
- random-centre nulls;
- rotated non-axisymmetric templates;
- covariance blocks;
- likelihood report.

### Workstream C — Full multigravity scalar Fourier engine

Extend:

- `janus_iteration17_multigravity_minisuperspace_engine.py`

to include:

\[
A_i,
\quad
B_i,
\quad
\psi_i,
\quad
E_i.
\]

Construct:

\[
K_{qq},
\quad
G_{qq},
\quad
K_{qn},
\quad
G_{qn},
\quad
K_{nn},
\quad
G_{nn}.
\]

Then output:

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

4. Xiao-Bin Lai, Yu-Zhi Fan, Yu-Qi Dong and Yu-Xiao Liu, *Cosmological perturbations and gravitational waves in the general Einstein-vector theory*, arXiv:2602.12536.  
   https://arxiv.org/abs/2602.12536

5. Yu-Qi Dong, Shinji Mukohyama and Yu-Xiao Liu, *Propagation and polarization of gravitational waves on curved spacetime backgrounds in Einstein-Æther theory*, arXiv:2601.13061.  
   https://arxiv.org/abs/2601.13061

6. Walter Arata, Stefano Liberati and Giulio Neri, *A Covariant Phase Space Approach to Einstein-Æther Gravity*, arXiv:2603.28851.  
   https://arxiv.org/abs/2603.28851

7. Massimo Vaglio et al., *Constraints on Einstein-aether gravity from the precision timing of PSR J1738+0333*, arXiv:2605.01436.  
   https://arxiv.org/abs/2605.01436

8. Yehuda Hoffman, Daniel Pomarède, R. Brent Tully and Hélène Courtois, *The Dipole Repeller*, arXiv:1702.02483.  
   https://arxiv.org/abs/1702.02483

9. Marvin Lüben, Yashar Akrami, Luca Amendola and Adam R. Solomon, *Aller guten Dinge sind drei: Cosmology with three interacting spin-2 fields*, arXiv:1604.04285.  
   https://arxiv.org/abs/1604.04285

10. Kieran Wood, *New formalism for perturbations of massive gravity theories around arbitrary background spacetimes*, arXiv:2509.15055.  
    https://arxiv.org/abs/2509.15055

11. J. Flinckman and S. F. Hassan, *Mass spectrum and linear perturbations of ghost-free multi-spin-2 theory*, arXiv:2410.09439.  
    https://arxiv.org/abs/2410.09439

12. Astropy documentation, *Supergalactic Coordinates*.  
    https://docs.astropy.org/en/stable/api/astropy.coordinates.Supergalactic.html

---

# Generated exports

## Markdown files

- `/mnt/data/JANUS_iteration_17_visible_frame_scalar_and_multigravity_minisuperspace_engine.md`
- `/mnt/data/JANUS_iteration17_charts.md`
- `/mnt/data/JANUS_project_dossier_v18_complemented.md`

## Code

- `/mnt/data/janus_iteration17_catalog_adapter_v2.py`
- `/mnt/data/janus_iteration17_multigravity_minisuperspace_engine.py`

## Machine-readable outputs

- `/mnt/data/JANUS_iteration17_visible_frame_benchmark.json`
- `/mnt/data/JANUS_iteration17_visible_frame_mixing_scan.csv`
- `/mnt/data/JANUS_iteration17_visible_frame_mixing_threshold.csv`
- `/mnt/data/JANUS_iteration17_dipole_repeller_icrs_config.json`
- `/mnt/data/JANUS_iteration17_catalog_adapter_self_test_input.csv`
- `/mnt/data/JANUS_iteration17_catalog_adapter_self_test_summary.csv`
- `/mnt/data/JANUS_iteration17_multigravity_minisuperspace_hessian.json`
- `/mnt/data/JANUS_iteration17_multigravity_minisuperspace_hessian_scan.csv`

## Figures

- `/mnt/data/JANUS_iteration17_visible_frame_mixing.png`
- `/mnt/data/JANUS_iteration17_hierarchy_or_cancellation.png`
- `/mnt/data/JANUS_iteration17_catalog_adapter_null_test.png`
- `/mnt/data/JANUS_iteration17_multigravity_HNa_singular_values.png`
- `/mnt/data/JANUS_iteration17_multigravity_Haa_eigenvalues.png`

## Package

- `/mnt/data/JANUS_iteration17_package.zip`

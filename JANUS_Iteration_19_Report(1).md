# JANUS Iteration 19 - Covariant soft-slip action, Pan-STARRS target-field pilot, and boost-eliminated shift-inclusive trigravity proxy

**Project:** JANUS  
**Iteration:** 19  
**Status:** Completed covariant reduced-action checkpoint, query-ready survey selection, and shift-inclusive adiabatic trigravity proxy  
**Date:** 2026-05-31  

---

## 1. Executive result

Iteration 19 delivers three useful advances and refuses one false victory.

### Result A - An explicit covariant soft-slip action now generates the Fourier prototype coefficients

Iteration 18 treated:

\[
\sigma,
\qquad
\alpha,
\qquad
\lambda,
\qquad
m_\pi
\]

as reduced coefficients.

Iteration 19 embeds them in a declared hypersurface-orthogonal aether effective action.

The resulting quasistatic Fourier block reproduces:

\[
R_A(k)
=
1+
\frac{\sigma\lambda k^2}
{2(\alpha k^2+m_\pi^2)}.
\]

The previous trade-off survives in covariant clothing:

\[
R_A(\infty)\ge21
\quad\Longrightarrow\quad
\alpha<\left(\frac{\sigma}{40}\right)^2.
\]

A large optical response still needs one or more of:

- a large spatial-potential projection;
- a Newtonian-channel cancellation;
- a soft scalar-gradient mode;
- a mixed version of the three.

### Result B - Pan-STARRS DR2 is selected as the next target-field **coverage pilot**

Pantheon+ failed because the Dipole-Repeller line of sight was not sampled by usable background supernovae at the inherited angular scale.

Pan-STARRS1 DR2 is geometrically suitable for the next ingestion step because its public catalogue covers the sky north of declination:

\[
-30^\circ,
\]

while the target lies at:

\[
Dec
\simeq
36.855^\circ.
\]

A:

\[
469
\]

tile MAST query manifest has been generated for the inherited:

\[
8.195167^\circ
\]

template radius.

The current artifact runtime cannot resolve the live MAST host, so the live counts remain unexecuted. No counts have been fabricated.

### Result C - The trigravity scalar proxy now includes relative shifts through exact Lorentz-boost elimination

The boost-free tetrad ansatz used in the previous step is not enough: it makes the pairwise interaction potential shift-blind.

Iteration 19 adds the relative Lorentz boost on each edge and eliminates it algebraically.

The resulting exact edge stiffness is:

\[
\boxed{
U_{\rm shift}^{(2)}
=
\frac{
\beta_1 a_L^4 a_R^2 k^2
}{
2(N_La_R+N_Ra_L)
}
(B_L-B_R)^2.
}
\]

This restores the relative-shift coupling needed for the helicity-zero reduction.

The resulting adiabatic subhorizon proxy is not uniformly healthy. It is also not a final no-go theorem.

---

# Part I - Explicit covariant soft-slip action

## 2. Declared action

Let:

\[
h^{\mu\nu}
=
q^{\mu\nu}
+
A^\mu A^\nu
\]

be the spatial projector orthogonal to the unit aether:

\[
q^{\mu\nu}A_\mu A_\nu=-1.
\]

Retain:

- the reciprocal fold-odd scalar:
  \[
  \Xi;
  \]
- a visible-frame slip mediator:
  \[
  \pi.
  \]

Declare:

\[
\boxed{
\begin{aligned}
S_{19}
=
\int d^4x\sqrt{-q}
\Bigg[
&
-
\frac12
q^{\mu\nu}
\nabla_\mu\Xi
\nabla_\nu\Xi
-
\frac12m_\Xi^2\Xi^2
\\
&
-
\frac12
(A^\mu\nabla_\mu\pi)^2
-
\frac{\alpha}{2}
h^{\mu\nu}
\nabla_\mu\pi
\nabla_\nu\pi
\\
&
+
\lambda
h^{\mu\nu}
\nabla_\mu\Xi
\nabla_\nu\pi
-
\frac12m_\pi^2\pi^2
\\
&
+
\frac{\beta_\Xi}{M_{\rm P}}
\Xi\mathcal J
+
\frac{\sigma M_{\rm P}}{2}
\pi\mathcal R_A
\Bigg].
\end{aligned}
}
\]

Here:

\[
\mathcal R_A
\]

is the intrinsic Ricci scalar of the hypersurfaces orthogonal to:

\[
A_\mu.
\]

### Interpretation

The operator:

\[
\pi\mathcal R_A
\]

is a covariant foliation-EFT operator on the hypersurface-orthogonal aether branch.

It provides a declared origin for the spatial-potential projection:

\[
\sigma.
\]

### Scope boundary

This is an explicit covariant effective-action route.

It is not yet certified as a complete nonlinear AeST extension.

The following remain mandatory:

- Hamiltonian and degeneracy audit;
- preferred-frame analysis;
- binary-pulsar audit;
- strong-field horizon analysis;
- radiative-stability audit beyond naive dimensional analysis.

---

## 3. Fourier reduction

At quadratic quasistatic order, retain:

\[
\mathbf u
=
\begin{pmatrix}
\Xi\\
\pi
\end{pmatrix}.
\]

The spatial-gradient block is:

\[
\boxed{
G
=
\begin{pmatrix}
1&-\lambda\\
-\lambda&\alpha
\end{pmatrix}.
}
\]

The Fourier operator is:

\[
\boxed{
H(k)
=
k^2G
+
\begin{pmatrix}
m_\Xi^2&0\\
0&m_\pi^2
\end{pmatrix}.
}
\]

The reciprocal source is:

\[
\mathcal J\Xi.
\]

Define visible potentials:

\[
\boxed{
\delta\Psi
=
\Xi,
}
\]

\[
\boxed{
\delta\Phi
=
\Xi+\sigma\pi.
}
\]

Therefore:

\[
\boxed{
\delta W
=
\frac{\delta\Psi+\delta\Phi}{2}
=
\Xi+
\frac{\sigma\pi}{2}.
}
\]

The second scalar equation gives:

\[
\boxed{
\frac{\pi}{\Xi}
=
\frac{\lambda k^2}
{\alpha k^2+m_\pi^2}.
}
\]

Hence:

\[
\boxed{
R_A(k)
=
1+
\frac{\sigma\lambda k^2}
{2(\alpha k^2+m_\pi^2)}.
}
\]

At high wavenumber:

\[
\boxed{
R_A(\infty)
=
1+
\frac{\sigma\lambda}{2\alpha}.
}
\]

The activation scale is:

\[
\boxed{
k_{\rm act}
=
\frac{m_\pi}{\sqrt{\alpha}}.
}
\]

---

## 4. Stability conditions

The reduced time-kinetic block is positive by construction.

Gradient stability requires:

\[
\boxed{
\alpha>0,
\qquad
\alpha-\lambda^2>0.
}
\]

Mass stability at the prototype level requires:

\[
\boxed{
m_\Xi^2\ge0,
\qquad
m_\pi^2\ge0.
}
\]

The high-wavenumber target:

\[
R_A\ge21
\]

requires:

\[
\frac{\sigma\lambda}{\alpha}
\ge40.
\]

Combining this with:

\[
\lambda^2<\alpha
\]

gives:

\[
\boxed{
R_A(\infty)\ge21
\quad\Longrightarrow\quad
\alpha
<
\left(
\frac{\sigma}{40}
\right)^2.
}
\]

### Result 19.1

The Fourier-slip trade-off is now derived from a declared covariant operator set.

---

## 5. Benchmark scan

Use:

\[
m_\Xi^2=10^{-6},
\qquad
m_\pi^2=10^{-2}.
\]

Choose an 80% margin below the positivity ceiling.

| \(\sigma\) | \(\alpha\) | \(\lambda\) | minimum gradient eigenvalue | \(k_{\rm act}/k_{\rm ref}\) | NDA loop / margin | \(R_A(\infty)\) |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0.0005 | 0.02 | 9.9960012e-05 | 4.472136 | 0.025330296 | 21.000 |
| 3 | 0.0045 | 0.06 | 0.00089676873 | 1.490712 | 0.025330296 | 21.000 |
| 10 | 0.05 | 0.2 | 0.0096117968 | 0.4472136 | 0.025330296 | 21.000 |
| 20 | 0.2 | 0.4 | 0.034314575 | 0.2236068 | 0.025330296 | 21.000 |
| 41 | 0.8405 | 0.82 | 0.09638104 | 0.10907649 | 0.025330296 | 21.000 |
| 60 | 1.8 | 1.2 | 0.13508894 | 0.074535599 | 0.025330296 | 21.000 |

### Reading the table

For:

\[
\sigma=1,
\]

the soft mode is extremely slow.

For:

\[
\sigma\simeq41,
\]

the gradient block is much more comfortable, but the spatial-potential projection is itself large.

The optical hierarchy has changed costume, not disappeared.

![Covariant soft-slip trade-off](./JANUS_iteration19_covariant_soft_slip_tradeoff.png)

---

## 6. Low-wavenumber behavior

At:

\[
k\to0,
\]

one obtains:

\[
\boxed{
R_A(k)\to1.
}
\]

The enhanced optical response turns on above:

\[
k_{\rm act}.
\]

This is useful phenomenologically because the large-slip sector need not dominate the longest wavelengths automatically.

It is not a complete cosmological safety proof.

Recent general Einstein-vector cosmology work finds that scalar instabilities can occur at small wavenumber on nonzero vector backgrounds. The complete FLRW reduction remains mandatory.

![Scale activation](./JANUS_iteration19_covariant_soft_slip_scale_activation.png)

---

## 7. Radiative-sensitivity indicator

Use the naive dimensional-analysis estimate:

\[
\delta\alpha_{\rm loop}
\sim
\frac{\lambda^2}{16\pi^2}.
\]

Compare it with the gradient margin:

\[
\Delta_G
=
\alpha-\lambda^2.
\]

The generated diagnostic is:

\[
\frac{\delta\alpha_{\rm loop}}{\Delta_G}.
\]

### Important limitation

This is a warning gauge, not a renormalisation calculation.

The covariant operator basis, symmetry structure, counterterms and strong-coupling scale must be derived explicitly.

![Radiative sensitivity indicator](./JANUS_iteration19_radiative_sensitivity_indicator.png)

---

# Part II - Survey selection and Pan-STARRS DR2 target-field pilot

## 8. Why the catalogue changed

Iteration 18 ruled out Pantheon+ as the primary targeted catalogue for the inherited template because no selected background supernova sampled the target field within two template radii.

Iteration 19 selects a dense imaging route instead.

The immediate aim is not yet a final lensing likelihood.

The immediate aim is to ingest real target-field source density and build a calibrated magnification-count pilot.

---

## 9. Survey comparison

Generated file:

- `JANUS_iteration19_survey_candidate_matrix.csv`

| Survey | Useful strength | Iteration-19 decision |
|---|---|---|
| Pan-STARRS1 DR2 | very broad northern imaging coverage; public stack-object API | selected as target-field coverage and galaxy-count pilot |
| DESI Legacy Imaging Surveys DR10 | broad imaging footprint; useful follow-up catalogue and photo-z crossmatch route | retained for overlap verification |
| HSC-SSP PDR3 / S19A | public weak-lensing shape products | retain only if target overlap is demonstrated |
| KiDS DR5 | weak-lensing-optimised public products | retain only if target overlap is demonstrated |

---

## 10. Why Pan-STARRS DR2 is selected

The official Pan-STARRS catalogue interface states that PS1 covers:

\[
30,000
\]

square degrees north of:

\[
Dec=-30^\circ.
\]

The target is:

\[
RA
\simeq
336.955960^\circ,
\]

\[
Dec
\simeq
36.855359^\circ.
\]

Therefore the target is inside the survey's geometric declination coverage.

The MAST API supports:

- DR2 stack-object queries;
- count queries;
- RA, Dec and radius cone searches;
- paging;
- column filtering.

Standard cone searches are limited to:

\[
0.5^\circ.
\]

Iteration 19 therefore tiles the inherited target region with:

\[
0.45^\circ
\]

cones.

---

## 11. Target-field tiling

Template radius:

\[
8.195167^\circ.
\]

Cone radius:

\[
0.45^\circ.
\]

Grid spacing:

\[
0.70^\circ.
\]

Generated tile count:

\[
\boxed{
469.
}
\]

Generated files:

- `JANUS_iteration19_panstarrs_target_tiling_manifest.csv`
- `JANUS_iteration19_panstarrs_query_config.json`
- `janus_iteration19_panstarrs_count_downloader.py`

![Pan-STARRS target tiling](./JANUS_iteration19_panstarrs_target_tiling.png)

---

## 12. Runtime probe

The live MAST probe was:

\[
\boxed{
\text{failed}.
}
\]

Recorded detail:

```text
URLError: <urlopen error [Errno -3] Temporary failure in name resolution>
```

Generated file:

- `JANUS_iteration19_panstarrs_runtime_probe.json`

### Result 19.2

The survey-selection and query architecture are complete.

The live target-field counts were not retrieved in the current artifact runtime because DNS resolution is unavailable.

No numerical count map is claimed.

---

## 13. Science boundary for Pan-STARRS

Pan-STARRS DR2 is selected for:

- geometric target coverage;
- source-density ingestion;
- a number-count magnification pilot.

It is not, by itself:

- a native shear catalogue;
- a complete photometric-redshift solution;
- a calibrated JANUS likelihood.

A science-grade count analysis still requires:

- star-galaxy separation calibration;
- depth and seeing maps;
- Galactic extinction correction;
- completeness correction;
- source-redshift calibration;
- random-centre controls;
- rotated-template controls;
- covariance estimation.

---

# Part III - Relative boosts and the shift-inclusive trigravity proxy

## 14. Why the relative Lorentz boost is required

A triangular tetrad carrying a scalar shift can be written schematically as:

\[
E_L
=
\begin{pmatrix}
N_L&0\\
ikB_La_L&a_L
\end{pmatrix}
\oplus
\begin{pmatrix}
a_L&0\\
0&a_L
\end{pmatrix}.
\]

A boost-free pair potential misses the relative-shift coupling.

Introduce the relative scalar boost:

\[
\Lambda(ik\nu).
\]

For a:

\[
\beta_1
\]

edge, use:

\[
U_{LR}
=
\beta_1
\det(E_L)
\operatorname{Tr}
\left(
E_L^{-1}
\Lambda(ik\nu)
E_R
\right).
\]

---

## 15. Exact boost elimination

At quadratic order, the shift-boost terms are:

\[
\boxed{
U_{LR,\,B\nu}^{(2)}
=
-
\frac{\beta_1a_L^2k^2\nu}{2}
\left[
-2a_La_RB_L
+2a_La_RB_R
+(N_La_R+N_Ra_L)\nu
\right].
}
\]

The algebraic boost equation gives:

\[
\boxed{
\nu_*
=
\frac{a_La_R(B_L-B_R)}
{N_La_R+N_Ra_L}.
}
\]

Substitution yields:

\[
\boxed{
U_{LR,\,\rm shift}^{(2)}
=
\frac{
\beta_1a_L^4a_R^2k^2
}{
2(N_La_R+N_Ra_L)
}
(B_L-B_R)^2.
}
\]

Generated files:

- `JANUS_iteration19_relative_boost_elimination.json`
- `janus_iteration19_shift_inclusive_trigravity_proxy_engine.py`

### Result 19.3

The relative Lorentz boost is not optional decoration.

It is the algebraic bridge that restores the relative-shift stiffness.

---

## 16. Adiabatic subhorizon proxy

Retain the exact Iteration-14 path background.

Use the Iteration-18 interaction-potential Hessian for:

\[
A_i,
\qquad
\psi_i,
\qquad
E_i.
\]

Add:

- relative shifts:
  \[
  B_i;
  \]
- boost-eliminated edge stiffness;
- instantaneous ADM Einstein-Hilbert scalar blocks.

Gauge fix:

\[
E_+=0,
\qquad
B_+=0.
\]

Let:

\[
\mathbf E
=
\begin{pmatrix}
E_0\\
E_-
\end{pmatrix}.
\]

The lapse constraints yield:

\[
\boxed{
\boldsymbol\psi
=
P\mathbf E,
}
\]

with:

\[
\boxed{
P
=
\left[
2M^2Na k^2-H_{A\psi}
\right]^{-1}
H_{AE}.
}
\]

Let:

\[
Q
\]

be the relative-shift stiffness matrix generated by the two boost-eliminated edges.

The proxy kinetic matrix is:

\[
\boxed{
K_{\rm proxy}
=
2\operatorname{sym}
\left[
-3P^TWP
+2k^2P^TWS_E
+k^4P^TRS_BQ^{-1}S_B^TRP
\right].
}
\]

The static proxy matrix is:

\[
\boxed{
V_{\rm proxy}
=
-2\operatorname{sym}
\left[
P^TSP
-
\frac12
T^TH_{qq}T
\right].
}
\]

Define:

\[
\boxed{
c_{s,\rm proxy}^2
=
\operatorname{eig}
\left(
K_{\rm proxy}^{-1}
V_{\rm proxy}
\right)
/k^2.
}
\]

---

## 17. Proxy scan

Generated scan:

- `JANUS_iteration19_shift_inclusive_adiabatic_proxy_scan.csv`

Total sampled points:

\[
8,845.
\]

Valid matrix reductions:

\[
5,856.
\]

Failed or singular reductions:

\[
2,989.
\]

Healthy fraction among valid points:

\[
\boxed{
0.578893.
}
\]

At the present epoch:

\[
N=0,
\]

the healthy fraction is:

\[
\boxed{
0.770492.
}
\]

The sampled healthy present-epoch wavenumber intervals are:

| minimum \(k/k_{\rm ref}\) | maximum \(k/k_{\rm ref}\) |
|---:|---:|
| 0.01 | 0.398107171 |
| 3.98107171 | 100 |

![Proxy health map](./JANUS_iteration19_shift_inclusive_proxy_health_map.png)

![Present-epoch proxy](./JANUS_iteration19_shift_inclusive_proxy_present_epoch.png)

---

## 18. Interpretation of the proxy

The proxy is not uniformly healthy.

It contains:

- singular regions;
- negative kinetic-eigenvalue regions;
- negative sound-speed-proxy regions;
- disconnected healthy wavenumber bands at the present epoch.

### What this rules out

It rules out any claim that the selected exact background is already demonstrated to be scalar-stable.

### What this does not rule out

It is not a final no-go theorem.

The proxy omits:

- Hubble-dependent Einstein-Hilbert terms;
- matter perturbations;
- time derivatives of constraint maps;
- the full arbitrary-background Lorentz sector;
- a complete FLRW gauge-invariant reduction.

Generated files:

- `JANUS_iteration19_shift_inclusive_adiabatic_proxy_summary.json`
- `JANUS_iteration19_shift_inclusive_reduction_spec.json`
- `JANUS_iteration19_proxy_health_by_epoch.csv`
- `JANUS_iteration19_proxy_present_healthy_intervals.csv`

### Result 19.4

The correct status is:

> shift-inclusive scalar stability remains open, with explicit warning regions now mapped.

---

# Part IV - Updated JANUS verdict

## 19. What Iteration 19 resolves

Iteration 19 establishes:

1. an explicit covariant foliation-EFT action generating:
   \[
   \alpha,
   \quad
   \lambda,
   \quad
   \sigma,
   \quad
   m_\pi;
   \]
2. the reduced response:
   \[
   R_A(k)
   =
   1+
   \frac{\sigma\lambda k^2}
   {2(\alpha k^2+m_\pi^2)};
   \]
3. the covariant soft-slip trade-off:
   \[
   R_A(\infty)\ge21
   \Longrightarrow
   \alpha<(\sigma/40)^2;
   \]
4. a naive-dimensional-analysis radiative-sensitivity ledger;
5. Pan-STARRS DR2 as the next query-ready target-field number-count pilot;
6. a 469-tile MAST manifest and downloader;
7. exact relative-boost elimination;
8. exact generation of relative-shift stiffness;
9. a shift-inclusive adiabatic subhorizon trigravity proxy;
10. an explicit health map showing warning regions.

---

## 20. What remains unresolved

### Optical completion

Still missing:

- full Hamiltonian and degeneracy audit of:
  \[
  \pi\mathcal R_A;
  \]
- complete FLRW perturbation reduction;
- preferred-frame parameters;
- binary-pulsar sensitivities;
- strong-field solutions;
- loop calculation beyond NDA.

### Survey confrontation

Still missing:

- live Pan-STARRS target-field query execution;
- calibrated extended-source selection;
- completeness map;
- extinction map;
- photo-z crossmatch;
- random-centre count likelihood;
- rotated-template likelihood;
- shear-catalog overlap search.

### Trigravity

Still missing:

- full FLRW Einstein-Hilbert blocks;
- matter perturbation blocks;
- time-dependent gauge-invariant reduction;
- complete Lorentz-sector elimination;
- final:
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

## 21. Updated ranking

| Rank | Route | Verdict |
|---:|---|---|
| 1 | Visible-frame fold-odd completion with covariant soft-slip operator | explicit effective action now declared; hierarchy-versus-soft-mode burden remains; full nonlinear audit open |
| 2 | Hybrid heavy-even / k-mouflage-odd paired scalar | strongest implementable reciprocal scalar prototype |
| 3 | Exact-background path trigravity with boost-eliminated shift-inclusive proxy | relative shifts restored; warning regions mapped; full FLRW scalar verdict open |
| 4 | Minimal pure Einstein-aether longitudinal mode | stable but optically insufficient |
| 5 | Direct disformal aether-source route on shared tensor metric | covariantly derivable but multimessenger-suppressed |
| 6 | Photon-only algebraic disformal slip | ruled out unless tensor principal metric moves with photon metric |
| 7 | Standard inverse-power chameleon | local module only |
| 8 | One-field opposite-charge symmetron | rejected |

---

# Part V - Iteration 20 work package

## Iteration 20 - Live target-field ingestion and full FLRW boost-inclusive scalar reduction

### Workstream A - Nonlinear optical audit

For:

\[
S_{19},
\]

derive:

- Hamiltonian constraint structure;
- degeneracy conditions;
- complete Minkowski spectrum;
- FLRW scalar blocks;
- preferred-frame parameters;
- binary-pulsar sensitivity estimates;
- radiative counterterm basis;
- strong-coupling scale.

### Workstream B - Execute the Pan-STARRS pilot

Run:

- `janus_iteration19_panstarrs_count_downloader.py`

against:

- `JANUS_iteration19_panstarrs_target_tiling_manifest.csv`.

Then add:

- extended-source calibration;
- extinction correction;
- depth and seeing control;
- completeness correction;
- external photo-z crossmatch;
- radial count profile;
- random-centre likelihood;
- survey-overlap search for a native shear catalogue.

### Workstream C - Complete the trigravity FLRW engine

Starting from the boost-eliminated architecture:

1. retain the full edge Lorentz sector;
2. add Hubble-dependent Einstein-Hilbert blocks;
3. add matter perturbations;
4. build gauge-invariant variables;
5. integrate constraints;
6. output:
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

# Sources

1. Constantinos Skordis and Tom Zlosnik, *Aether scalar tensor theory: Linear stability on Minkowski space*, arXiv:2109.13287.  
   https://arxiv.org/abs/2109.13287

2. Marianthi Bataki, Constantinos Skordis and Tom Zlosnik, *Aether scalar tensor theory: Hamiltonian Formalism*, arXiv:2307.15126.  
   https://arxiv.org/abs/2307.15126

3. Xiao-Bin Lai, Yu-Zhi Fan, Yu-Qi Dong and Yu-Xiao Liu, *Cosmological perturbations and gravitational waves in the general Einstein-vector theory*, arXiv:2602.12536.  
   https://arxiv.org/abs/2602.12536

4. Massimo Vaglio et al., *Constraints on Einstein-aether gravity from the precision timing of PSR J1738+0333*, arXiv:2605.01436.  
   https://arxiv.org/abs/2605.01436

5. MAST, *Pan-STARRS Catalog - Catalogs.MAST API documentation*.  
   https://catalogs.mast.stsci.edu/docs/panstarrs.html

6. MAST, *PanSTARRS Catalog Search*.  
   https://catalogs.mast.stsci.edu/panstarrs/

7. Legacy Surveys, *Data Release 10 Description*.  
   https://www.legacysurvey.org/dr10/description/

8. HSC-SSP, *S19A Shape Catalog (PDR3)*.  
   https://hsc-release.mtk.nao.ac.jp/doc/index.php/s19a-shape-catalog-pdr3/

9. KiDS, *KiDS DR5*.  
   https://kids.strw.leidenuniv.nl/DR5/index.php

10. Marvin Lüben, Yashar Akrami, Luca Amendola and Adam R. Solomon, *Aller guten Dinge sind drei: Cosmology with three interacting spin-2 fields*, arXiv:1604.04285.  
    https://arxiv.org/abs/1604.04285

11. Kieran Wood, *New formalism for perturbations of massive gravity theories around arbitrary background spacetimes*, arXiv:2509.15055.  
    https://arxiv.org/abs/2509.15055

---

# Generated exports

## Markdown files

- `/mnt/data/JANUS_iteration_19_covariant_soft_slip_panstarrs_and_shift_inclusive_proxy.md`
- `/mnt/data/JANUS_iteration19_charts.md`
- `/mnt/data/JANUS_project_dossier_v20_complemented.md`

## Package

- `/mnt/data/JANUS_iteration19_package.zip`

## Covariant soft-slip route

- `/mnt/data/JANUS_iteration19_covariant_soft_slip_action.json`
- `/mnt/data/JANUS_iteration19_covariant_soft_slip_benchmarks.csv`
- `/mnt/data/JANUS_iteration19_covariant_soft_slip_scale_scan.csv`
- `/mnt/data/janus_iteration19_covariant_soft_slip_prototype.py`
- `/mnt/data/JANUS_iteration19_covariant_soft_slip_tradeoff.png`
- `/mnt/data/JANUS_iteration19_covariant_soft_slip_scale_activation.png`
- `/mnt/data/JANUS_iteration19_radiative_sensitivity_indicator.png`

## Survey selection and Pan-STARRS pilot

- `/mnt/data/JANUS_iteration19_survey_candidate_matrix.csv`
- `/mnt/data/JANUS_iteration19_panstarrs_query_config.json`
- `/mnt/data/JANUS_iteration19_panstarrs_target_tiling_manifest.csv`
- `/mnt/data/JANUS_iteration19_panstarrs_runtime_probe.json`
- `/mnt/data/janus_iteration19_panstarrs_count_downloader.py`
- `/mnt/data/JANUS_iteration19_panstarrs_target_tiling.png`

## Trigravity shift-inclusive proxy

- `/mnt/data/JANUS_iteration19_relative_boost_elimination.json`
- `/mnt/data/JANUS_iteration19_shift_inclusive_reduction_spec.json`
- `/mnt/data/JANUS_iteration19_shift_inclusive_adiabatic_proxy_scan.csv`
- `/mnt/data/JANUS_iteration19_shift_inclusive_adiabatic_proxy_summary.json`
- `/mnt/data/JANUS_iteration19_proxy_health_by_epoch.csv`
- `/mnt/data/JANUS_iteration19_proxy_present_healthy_intervals.csv`
- `/mnt/data/janus_iteration19_shift_inclusive_trigravity_proxy_engine.py`
- `/mnt/data/JANUS_iteration19_shift_inclusive_proxy_health_map.png`
- `/mnt/data/JANUS_iteration19_shift_inclusive_proxy_present_epoch.png`

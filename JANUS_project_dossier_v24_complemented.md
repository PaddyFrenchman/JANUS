# JANUS Project Dossier v24 — complemented through Iteration 23

## Scope

This dossier is a continuity document for the JANUS exploratory modified-gravity programme. It preserves the operative conclusions from Iterations 13–22 and appends the complete Iteration-23 result. It is not a claim of observational confirmation and not a substitute for peer review.

## Standing architecture entering Iteration 23

- Two reciprocal matter folds couple through shared mediator fields.
- The fold-odd screened scalar source is derived from the fold metrics rather than inserted by hand.
- Minimal pure Einstein-aether longitudinal response is linearly viable as a benchmark but optically too weak.
- Direct algebraic fold-odd disformal sourcing is constrained by the tensor-photon cone gate when tensors remain on a separate shared metric.
- Large negative hidden-sector convergence requires an enhanced Weyl response, with the Iteration-13 diagnostic target `R_A = 21` and `q_PhiA/q_PsiA = 41`.
- The Iteration-19 soft-slip EFT provides an explicit spatial-response route but leaves a hierarchy-versus-soft-mode burden and nonlinear audit.
- Pan-STARRS DR2 was selected as a geometrically covered number-count pilot after Pantheon+ failed the targeted-background coverage test.
- The exact path-trigravity branch passed a background-regularity audit, while scalar stability remained open. Iteration 22 added an executable Schur reducer and mapped proxy warning regions.

## Iteration 23 insertion

# JANUS — Iteration 23
## Local cone-safe environmental solutions, external Pan-STARRS execution, and physical trigravity coefficient generation

**Date:** 2026-06-01  
**Status:** completed as a diagnostic and implementation iteration. No observational detection claim and no full cosmological-stability claim are made.

## Executive verdict

Iteration 23 closes three engineering gaps left by Iteration 22.

1. The environmental optical-slip route now has an explicit **cone-safe matching line**. The previous foliation-selective operator is promoted to a matched ADM family:

```text
S_slip(eta) = (sigma M_P / 2) ∫ N sqrt(gamma) pi [ R^(3) + eta (K_ij K^ij - K^2) ].
```

For a local environmental background `x_env = sigma pi_bar / M_P`, the visible-frame tensor cone obeys:

```text
c_T^2 / c_gamma^2 = (1 + x_env) / (1 + eta x_env).
```

The line `eta = 1` aligns the tensor and photon cones exactly at principal-symbol level. This must be structural, not fitted numerically.

2. The Pan-STARRS target-field branch now has a portable external runner. The inherited Dipole-Repeller centre `[SGX,SGY,SGZ] = [11000,-6000,10000] km/s` transforms to:

```text
RA  = 336.955960101 deg
Dec = 36.855359047 deg
```

The regenerated manifest contains **469 tiles**: 437 core tiles and 32 edge supplements. The bundle executes real MAST count queries when run on a machine with outbound DNS and HTTPS. No live counts were fabricated in this runtime.

3. The trigravity branch now contains a physical `beta_1` interaction-Hessian engine. It expands the vielbein edge potential, retains the scalar relative boost, eliminates that boost by a Schur complement, assembles the `+ -- 0 -- -` path, and emits explicit coefficient audits. The relative-shift block has the expected graph-Laplacian structure: one diagonal scalar-shift zero mode and two positive relative-shift modes for positive edge weights.

## Workstream A — matched cone-safe environmental completion

### A.1 Problem inherited from Iteration 22

The soft-slip route can amplify the spatial response, but a background value of the slip mediator can also renormalise the tensor-gradient coefficient. An unmatched optical operator therefore risks violating the multimessenger gate even when its scalar-sector purpose is modest.

### A.2 Matched ADM family

Use the diagnostic family:

```text
S_slip(eta) = (sigma M_P / 2) ∫ N sqrt(gamma) pi [ R^(3) + eta (K_ij K^ij - K^2) ].
```

Here `R^(3)` is the intrinsic curvature of the visible foliation and `K_ij` is its extrinsic curvature. Around a slowly varying local background, define:

```text
x_env = sigma pi_bar / M_P.
```

The tensor-gradient and tensor-kinetic normalisations are:

```text
F_grad = 1 + x_env,
F_kin  = 1 + eta x_env.
```

Therefore:

```text
c_T^2 / c_gamma^2 = F_grad / F_kin.
```

The exact matching line is:

```text
eta = 1  =>  c_T = c_gamma.
```

Positivity still requires `F_grad > 0` and `F_kin > 0`.

### A.3 Why approximate matching is not enough

Using the Iteration-19 diagnostic benchmark:

```text
sigma  = 41
alpha  = 0.8405
lambda = 0.82
Xi/M_P = 0.0001
m_pi R = 1.0
```

and the local-scale approximation:

```text
pi_bar / Xi_bar ~= lambda / [alpha + (m_pi R)^2],
```

gives:

```text
x_env ~= 1.826677533279e-03.
```

For the conservative `10^-15` cone gate, linearised tolerance demands:

```text
|eta - 1| <= 1.094883997620e-12.
```

This is not a credible free numerical adjustment. The matching relation must descend from the covariant action, a visible-frame formulation, or a symmetry-protected degeneracy condition.

### A.4 Boundary of the result

The matched line fixes a principal-symbol tensor-cone problem. It does **not** yet prove:

- scalar degeneracy or absence of an Ostrogradsky mode;
- radiative stability of the matched relation;
- acceptable preferred-frame parameters;
- binary-pulsar safety;
- FLRW stability at small wavenumber;
- strong-field causal-horizon consistency.

The curved-background Einstein-aether and general Einstein-vector literature reinforces this caution: flat-space checks are necessary but insufficient, mode mixing can appear on curved backgrounds, and nonzero vector backgrounds can create small-wavenumber scalar trouble.

## Workstream B — external Pan-STARRS execution bundle

### B.1 Coordinate transform

Input centre:

```text
[SGX, SGY, SGZ] = [11000, -6000, 10000] km/s
SGL = -28.610459666 deg
SGB = 38.592908385 deg
radius = 16031.219542 km/s
```

Derived target centre:

```text
galactic l = 93.431685534 deg
galactic b = -17.657619977 deg
ICRS RA    = 336.955960101 deg
ICRS Dec   = 36.855359047 deg
```

### B.2 Tiling manifest

Configuration:

```text
template radius = 8.195167 deg
cone radius     = 0.45 deg
grid step       = 0.7 deg
tile count      = 469
```

The manifest contains a clipped square-grid core plus angularly distributed edge supplements. It targets the official MAST DR2 stack-object count endpoint. The count product is intentionally a pilot observable, not a final shear or convergence catalogue.

### B.3 External execution commands

```bash
python janus_iteration23_panstarrs_external_runner.py \
  --manifest JANUS_iteration23_panstarrs_target_tiling_manifest.csv \
  --output JANUS_iteration23_panstarrs_live_counts.csv \
  --ledger JANUS_iteration23_panstarrs_live_execution_ledger.json \
  --resume

python janus_iteration23_panstarrs_radial_adapter.py \
  --counts JANUS_iteration23_panstarrs_live_counts.csv \
  --summary JANUS_iteration23_panstarrs_raw_radial_profile.csv \
  --ledger JANUS_iteration23_panstarrs_raw_radial_ledger.json
```

### B.4 Scientific boundary

A raw count profile must not be interpreted as a JANUS signal. Before any likelihood claim, add:

- extended-source calibration and star-galaxy separation;
- extinction correction;
- seeing and depth controls;
- completeness modelling;
- overlap treatment for adjacent cones;
- external photometric-redshift crossmatch;
- random-centre and rotated-template null tests;
- survey-mask propagation and covariance blocks.

Pan-STARRS remains a geometric-coverage and number-count pilot, not a native weak-lensing shear catalogue.

## Workstream C — physical `beta_1` path-trigravity coefficient engine

### C.1 Edge potential

For each left-right edge, the engine expands:

```text
U_LR = beta_1 det(E_L) Tr(E_L^-1 Lambda(k nu) E_R).
```

It keeps scalar perturbations:

```text
A_L, A_R, B_L, B_R, psi_L, psi_R, E_L, E_R, nu.
```

The relative scalar rapidity `nu` is algebraic. Eliminating it yields:

```text
nu_* = a_L a_R (B_L - B_R) / (N_L a_R + N_R a_L).
```

The resulting action stiffness for the relative shift is:

```text
C_LR = beta_1 a_L^4 a_R^2 k^2 / (N_L a_R + N_R a_L),
Q_LR = C_LR [[1,-1],[-1,1]].
```

### C.2 Path assembly

For the `+ -- 0 -- -` tree, the shift block is a weighted path-graph Laplacian. It has one diagonal scalar-diffeomorphism zero mode and two relative modes. The generated fixture scan reports:

```text
fixture rows = 1617
maximum Hessian symmetry error = 0.000e+00
minimum positive relative-shift stiffness eigenvalue = 1.668069803562e-09
```

The fixture background is explicitly marked as a software contract. It is not substituted for the exact evolving branch.

### C.3 Remaining full reduction

The engine now supplies physical interaction-potential coefficients. The following are still mandatory before a scalar-stability verdict:

1. import the exact evolving `r_1(N), r_2(N)` background and lapse-ratio solution;
2. add Hubble-dependent Einstein-Hilbert scalar blocks;
3. add matter perturbations;
4. retain the remaining Lorentz sector;
5. construct gauge-invariant variables;
6. integrate all nondynamical constraints;
7. output `K_red(N,k)`, `G_red(N,k)` and `c_s^2(N,k)`.

## Updated ranking after Iteration 23

1. **Visible-frame fold-odd completion with matched cone-safe slip operator.** The principal tensor-cone obstruction now has an explicit structural escape route. Scalar degeneracy, radiative stability and phenomenology remain open.
2. **Hybrid heavy-even / k-mouflage-odd paired scalar.** Still the strongest immediately implementable reciprocal scalar prototype.
3. **Exact-background path trigravity with physical `beta_1` coefficient generator.** Interaction coefficients are now generated from the vielbein edge potential with boost elimination. Full FLRW scalar reduction remains open.
4. **Minimal pure Einstein-aether longitudinal mode.** Stable benchmark but optically insufficient.
5. **Direct disformal aether-source route on a shared tensor metric.** Covariantly derivable but multimessenger-suppressed unless the physical principal cone moves with the visible metric.
6. **Photon-only algebraic disformal slip.** Rejected unless photon and tensor cones are structurally aligned.

## Iteration 24 queue

### Workstream A — covariant matched-completion audit

- derive the fully covariant khronometric or visible-frame action that enforces `eta = 1`;
- perform Hamiltonian and degeneracy counting;
- derive Minkowski and FLRW scalar blocks;
- compute radiative counterterm basis and strong-coupling scale;
- evaluate PPN, pulsar and strong-field causal-horizon constraints.

### Workstream B — live Pan-STARRS ingestion and calibrated null tests

- execute the external runner;
- ingest counts and metadata;
- add overlap-aware density estimation;
- include extinction, depth, seeing and completeness controls;
- run random-centre and rotated-template nulls;
- search for external photo-z and shear-catalogue overlap.

### Workstream C — exact FLRW multigravity reduction

- feed the exact path background into the physical coefficient engine;
- add EH, matter and complete Lorentz blocks;
- generate gauge-invariant constraints;
- Schur-reduce the complete scalar action;
- publish `K_red`, `G_red`, `c_s^2` stability maps.

## Generated artifacts

See `JANUS_iteration23_charts.md`, `JANUS_iteration23_artifact_index.md`, and the packaged ZIP archive.

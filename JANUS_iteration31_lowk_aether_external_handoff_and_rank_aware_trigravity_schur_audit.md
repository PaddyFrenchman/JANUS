# JANUS Iteration 31 — Low-k aether mixing neighborhood, strict external handoff, and rank-aware trigravity constraint Schur audit

**Project:** JANUS  
**Iteration:** 31  
**Date:** 2026-06-02  
**Status:** Completed checkpoint with an explicit algebraic low-k neighborhood and a rank-aware trigravity constraint audit; full physical reductions remain gated

---

## Executive conclusions

Iteration 31 advances both leading theory branches but refuses two tempting shortcuts.

1. The retained Xi-pi kinetic block admits a finite positive neighborhood after adding the longitudinal aether scalar. The package derives the determinant analytically and maps the coefficient-space region numerically.
2. That neighborhood is not a complete FLRW stability proof. The actual background-dependent Xi-pi-aether mixing coefficients still have to be derived from the universal visible-metric action after lapse, shift and aether-constraint elimination.
3. Updated strong-field pulsar bounds cannot be applied from weak-field PPN coefficients alone. A neutron-star sensitivity grid and likelihood adapter are now specified as required inputs.
4. The official Pan-STARRS endpoints again fail at DNS resolution in the artifact runtime. No live profile, frozen filter or fabricated count is emitted.
5. The trigravity branch now has a symbolic gauge-fixed nondynamical constraint Hessian and an exact-branch rank/conditioning scan.
6. The physical scalar gate remains closed. Constraint rank is necessary, but physical K_red, G_red and c_s^2 still require the time-dependent canonical Schur reduction, the full dynamic coupling matrices and first-order dust treatment.

---

# Part I — Low-k Xi-pi-aether algebraic neighborhood

## 1. Declared scalar test harness

Use the diagnostic scalar variables

\[
y=
(\delta\Xi,\delta\pi,\sigma_A)^T.
\]

Declare the kinetic test matrix

\[
K_{\Xi\pi A}
=
\begin{pmatrix}
1 & -\lambda & \epsilon_{\Xi A}\\
-\lambda & \alpha & \epsilon_{\pi A}\\
\epsilon_{\Xi A} & \epsilon_{\pi A} & q_S
\end{pmatrix}.
\]

For the retained point

```text
alpha   = 0.8405
lambda  = 0.82
qS      = 2003.0
cS^2    = 99850.22416375435
qV      = 1e-08
cV^2    = 1.0
```

the analytic determinant is:

\[
\det K_{\Xi\pi A}
=
- \alpha \epsilon_{XiA}^{2} + \alpha q_{S} - 2 \epsilon_{XiA} \epsilon_{piA} \lambda - \epsilon_{piA}^{2} - \lambda^{2} q_{S}.
\]

The package scans **58081** mixing points. Of these, **50997** retain positive kinetic and gradient proxy matrices in the declared harness.

## 2. Boundary of the result

This is a coefficient-space neighborhood test, not the missing cosmological derivation. The next reduction must derive

\[
\epsilon_{\Xi A}(N,k),
\qquad
\epsilon_{\pi A}(N,k),
\]

and the exact gradient and mass matrices from the universal visible-metric action.

The geometric-optics registry from Iteration 30 cannot be extrapolated into a small-k certificate. Curved-background high-frequency control and low-k FLRW stability are separate workstreams.

## 3. Strong-field adapter contracts

The package adds:

```text
JANUS_iteration31_psr_j1738_strong_field_adapter_contract.json
JANUS_iteration31_aether_horizon_flux_contract.json
```

Weak-field PPN compatibility remains necessary but insufficient. The binary-pulsar pass requires neutron-star sensitivities, equation-of-state scans and the updated timing likelihood. The compact-object pass requires mode-dependent horizons and the irreducible aether-flux contribution.

---

# Part II — Strict external-profile execution

## 4. Artifact-runtime result

The official DR2 stack metadata and count probes were attempted:

```text
metadata failure class   = dns
live metadata rows       = 0
live catalogue counts    = 0
fabricated counts        = 0
filter freeze status     = blocked
measured profile emitted = false
```

The network-ready package contains:

```text
janus_iteration31_panstarrs_external_runner_v9.py
janus_iteration31_metadata_filter_freezer_v2.py
janus_iteration31_networked_density_profile_pipeline_v6.py
```

The filter freezer refuses to invent metadata-backed filters. The profile pipeline refuses to emit a density profile without live counts and every declared control.

---

# Part III — Rank-aware trigravity constraint audit

## 5. Gauge-fixed constraint variable order

Apply the diagonal scalar gauge choice:

\[
B_+=0,
\qquad
E_+=0.
\]

Audit the nondynamical variables:

\[
n=
(\phi_+,\phi_0,\phi_-,B_0,B_-,\nu_L,\nu_R,\delta_{dust})^T.
\]

The package exports the symbolic constraint Hessian:

```text
JANUS_iteration31_trigravity_constraint_symbolic_hessian.json
```

It combines:

- the three declared EH lapse and shift terms;
- the two auxiliary Lorentz-boost blocks;
- the visible-plus dust density multiplier.

## 6. Exact-branch rank scan

The scan contains:

```text
rows                              = 32923
full-rank rows                    = 32923
rank-deficient rows               = 0
scaled-condition warnings >1e12   = 0
minimum scaled singular value     = 6.733923617502e-06
maximum scaled condition number   = 2.402793208702e+05
minimum raw singular value        = 5.285481638337e-58
```

The audit makes the early-time conditioning issue explicit rather than hiding it inside a matrix inverse.

## 7. Why K_red, G_red and c_s2 remain blocked

The package does not publish physical scalar matrices.

The remaining work is:

- instantiate the full dynamic variable order;
- combine EH, interaction, Lorentz and dust conventions in one normalized assembler;
- include the lapse-curvature-shear interaction couplings;
- retain time derivatives of the background-dependent constraint map;
- canonically reduce the first-order dust sector;
- apply rank-aware exclusion masks;
- then separate the physical kinetic, gradient and mass matrices.

Until that work is complete, the strict gate refuses:

\[
K_{red}(N,k),
\qquad
G_{red}(N,k),
\qquad
c_s^2(N,k).
\]

---

## Updated ranking after Iteration 31

1. **Universal visible-metric fold-odd optical completion with coupled Xi-pi screening and explicit Einstein-aether benchmark.** A finite low-k algebraic mixing neighborhood exists; the exact FLRW and strong-field reductions remain open.
2. **Hybrid heavy-even / k-mouflage-odd paired scalar with independent optical-slip sector.**
3. **cT=1 DHOST or broader luminal scalar-tensor optical completion.**
4. **Exact-background path trigravity with interaction, EH, Lorentz, matter and rank-aware constraint audit.** Full physical scalar matrices remain blocked at the canonical Schur reduction.
5. **Khronometric optical completion as benchmark family.**
6. **Photon-only algebraic slip.** Rejected unless embedded in a universal physical metric.

---

## Next queued task

**Iteration 32 — Full Xi-pi-aether FLRW action, canonical trigravity Schur reducer, and external profile execution**

### Workstream A
Derive the actual background-dependent Xi-pi-aether scalar and vector blocks from the universal visible-metric action. Eliminate lapse, shift and aether constraints. Publish low-k stability maps only for the derived matrices. Add the neutron-star sensitivity adapter and horizon-flux bookkeeping.

### Workstream B
Execute the Pan-STARRS v9 package on a networked machine. Freeze live metadata-backed filters, join controls, run nulls and emit the first measured number-density residual profile without calling it lensing.

### Workstream C
Assemble the complete time-dependent scalar action using one global convention. Perform canonical dust reduction and rank-aware Schur elimination. Publish K_red, G_red and c_s^2 only if the physical gate opens.

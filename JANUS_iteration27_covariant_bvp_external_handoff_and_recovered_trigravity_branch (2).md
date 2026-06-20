# JANUS Iteration 27 — Covariant coupled boundary-value closure, strict external-profile handoff, and recovered exact trigravity branch

**Project:** JANUS  
**Iteration:** 27  
**Status:** Completed research checkpoint with explicit unresolved optical and scalar-stability gates  
**Date:** 2026-06-01

---

## Executive conclusions

Iteration 27 advances all three active workstreams without converting diagnostic outputs into stronger claims than they support.

1. The coupled \(\Xi\)-\(\pi\) branch is now formulated as a covariant-origin quasi-static spherical boundary-value problem. A regular continuation solver was executed on a smooth Solar-profile fixture and an NFW halo fixture. The scanned local Jacobian remains positive.
2. The scalar-only optical boundary is sharper: a direct conformal scalar perturbation cancels from the Weyl sum. The coupled scalar-force closure therefore does **not** prove negative convergence. A non-conformal universal visible-metric slip sector, anisotropic stress, or an equivalent optical mechanism remains mandatory.
3. The first live Pan-STARRS pass remains externally blocked inside the artifact runtime because `catalogs.mast.stsci.edu` cannot be resolved. The network-ready runner and strict measured-profile pipeline are packaged; no count was fabricated.
4. The original Iteration-14 path-trigravity ODE has been recovered from the File Library and executed locally. The exact finite branch, its Bianchi-fixed lapse ratios and its physical \(\beta_1\) relative-shift spectrum are regenerated. The upstream-background blocker is closed.
5. Full trigravity scalar stability remains blocked by the missing Einstein-Hilbert scalar, matter, complete Lorentz, gauge and Schur-reduction blocks. The recovered background does not license counterfeit \(K_{\rm red}\), \(G_{\rm red}\), or \(c_s^2\) maps.

---

# Part I — Coupled covariant-origin spherical closure

## 1. Declared action slice

Retain the cone-safe visible metric \(q_{\mu\nu}\) and the Jordan parent:

\[
S_J
=
\frac{M_P^2}{2}
\int d^4x\sqrt{-q}\,F(\pi)R[q],
\qquad
F(\pi)=1+\frac{\sigma\pi}{M_P}.
\]

Add a fold-odd k-mouflage channel, an even cubic-Horndeski channel and kinetic mixing:

\[
\mathcal L_{\Xi\pi}
=
-\frac12(\nabla\Xi)^2
-\frac{[(\nabla\Xi)^2]^3}{2\Lambda_\Xi^8}
-\frac{\alpha}{2}(\nabla\pi)^2
+\lambda\nabla_\mu\Xi\nabla^\mu\pi
-\frac{(\nabla\pi)^2\Box\pi}{2\Lambda_3^3}
+\frac{\beta_\Xi}{M_P}\Xi\mathcal J_{\rm odd}
+\frac{\alpha_E}{M_P}\pi T_{\rm even}.
\]

The cubic-Horndeski term is compatible with the luminal visible-frame corridor because the retained \(G_4\) depends on \(\pi\), not \(X\), and \(G_5=0\). The recent luminal-Horndeski screening literature gives a systematic master-equation framework for identifying screening regimes in this class.

## 2. Static spherical flux equations

After the quasi-static spherical reduction and declared normalization, the regular branch obeys:

\[
s+3s^5-\lambda t
=
f_{\rm odd}
\left(\frac{r_K}{r}\right)^2
\frac{m(<r)}{M},
\]

\[
\alpha t+\frac{t^2}{4}-\lambda s
=
\left(\frac{r_V}{r}\right)^3
\frac{m(<r)}{M}.
\]

The local Jacobian is:

\[
J=
\begin{pmatrix}
1+15s^4 & -\lambda\\
-\lambda & \alpha+t/2
\end{pmatrix}.
\]

Use:

```text
alpha              = 0.8405
lambda             = 0.82
alpha - lambda^2   = 0.168100000000
beta_Xi            = 0.8
alpha_E^2          = 0.166611129623459
r_K,Xi(Sun)        = 2000 AU
r_V,pi(Sun)        = 100000 AU
```

The solver follows the branch inward from \(s,t\to0\) at large radius. This regular-continuation rule prevents silent root switching when the nonlinear equations admit multiple algebraic branches.

## 3. Numerical boundary-value audit

Generated rows:

```text
Solar smooth-profile rows   = 420
NFW halo-profile rows       = 420
all nonlinear rows passed   = true
minimum Jacobian eigenvalue = 0.0972499665616
maximum scaled residual     = 1.37636129995e-12
```

At the nearest sampled radius to \(1\,\mathrm{AU}\):

```text
Xi-pi cross-sector response proxy = -1.22220570165e-07
minimum local Jacobian eigenvalue  = 9622481.75473
```

For a \(10^{15}M_\odot\) NFW halo fixture:

```text
r_K,Xi  = 0.306623094623 Mpc
r_V,pi  = 0.048481368111 Mpc
```

At the nearest sampled radius to \(1\,\mathrm{Mpc}\):

```text
cross-sector response proxy       = -2.99040376478
minimum local Jacobian eigenvalue = 0.158591990142
```

The branch remains numerically regular on both fixtures. This is a meaningful closure of the reduced radial composition law. It is not yet a curved-space Solar-System likelihood or a compact-object proof.

## 4. Direct conformal optical cancellation theorem

Let a physical metric be conformally related to an Einstein-frame metric:

\[
\tilde q_{\mu\nu}
=
A^2(\varphi)q^E_{\mu\nu}.
\]

At linear order in Newtonian gauge:

\[
\delta\tilde\Psi
=
\delta\Psi_E+\delta\ln A,
\]

\[
\delta\tilde\Phi
=
\delta\Phi_E-\delta\ln A.
\]

Therefore:

\[
\boxed{
\delta\tilde W
=
\frac{\delta\tilde\Phi+\delta\tilde\Psi}{2}
=
\frac{\delta\Phi_E+\delta\Psi_E}{2}.
}
\]

The direct conformal scalar perturbation cancels from the Weyl sum. This matches the conformal invariance of null trajectories.

### Result 27.1

The negative cross-sector force proxy does not establish negative convergence. A JANUS-specific optical signature still requires a dynamically healthy non-conformal universal visible-metric slip sector, an anisotropic-stress channel, or an equivalent construction.

---

# Part II — Strict external catalogue handoff

## 5. Live MAST attempt

The bundle attempted the documented Pan-STARRS DR2 `stack` metadata and count endpoints.

```text
live metadata rows retrieved = 0
live catalogue counts        = 0
fabricated counts            = 0
measured density profile     = not emitted
```

Both requests failed at DNS resolution inside the artifact runtime. The package records the failed requests and error classes in:

- `JANUS_iteration27_artifact_runtime_mast_probe_ledger.json`.

## 6. External execution contract

Generated:

```text
janus_iteration27_panstarrs_external_runner_v5.py
janus_iteration27_networked_density_profile_pipeline_v2.py
JANUS_iteration27_external_control_contract.json
JANUS_iteration27_panstarrs_target_tiling_with_legacy_layers.csv
```

The strict pipeline requires live counts plus extinction, Gaia source-density and bright-star controls, Legacy coverage, depth and mask controls, seeing, Pan-STARRS completeness and overlap-aware effective area. It refuses to emit a measured profile if any component is missing.

### Result 27.2

The observational workstream is executable but not executed in this restricted environment. A residual number-density profile must not be relabelled as lensing before null tests, redshift calibration, magnification-bias modelling and shear cross-checks.

---

# Part III — Recovered exact path-trigravity branch

## 7. Recovery provenance

The original Iteration-14 solver source was recovered from the File Library. The regenerated branch uses the original finite-branch equation rather than an interpolation of previously quoted minima.

Use:

\[
B_{11}=1.5,
\qquad
r_1(N=0)=0.51.
\]

The positive second-ratio branch is:

\[
r_2^+(r_1)
=
\frac{\sqrt{12B_{11}^2r_1^6+1}-1}{6B_{11}r_1^3}.
\]

The exact equation is:

\[
r_1'
=
\frac{3r_1(1-3r_1^2+3B_{11}r_1^3r_2)(1+3r_2^2)}
{1-12B_{11}r_1^3r_2+3r_1^2(1+3r_2^2)}.
\]

The Bianchi-fixed lapse ratios are:

\[
\frac{N_1}{a}
=
r_1+r_1',
\]

\[
\frac{N_2}{a}
=
r_1r_2+r_1'r_2+r_1r_2'.
\]

## 8. Recovered background audit

Generated:

- `JANUS_iteration27_recovered_exact_path_trigravity_background.csv`;
- `janus_iteration27_exact_path_trigravity_recovery_engine.py`;
- `JANUS_iteration27_exact_branch_recovery_ledger.json`.

Summary:

```text
background rows                  = 803
N range                          = [-5.000000, 3.000000]
max |Bianchi-1 residual|         = 0.000e+00
max |Bianchi-2 residual|         = 0.000e+00
Omega_m(N=0)                     = 0.295292829776
w_eff(N=0)                       = -0.881841757197
Omega_m(N=3)                     = 3.24589821492e-05
w_eff(N=3)                       = -1.00243244144
```

The reconstructed branch reproduces matter domination in the past and approaches the finite late-time accelerating branch.

## 9. Physical relative-shift spectrum on the exact background

For each edge:

\[
C_{LR}
=
\frac{\beta_1a_L^4a_R^2k^2}{N_La_R+N_Ra_L}.
\]

The path block is:

\[
Q_{\rm shift}
=
\begin{pmatrix}
C_L & -C_L & 0\\
-C_L & C_L+C_R & -C_R\\
0 & -C_R & C_R
\end{pmatrix}.
\]

Exact-background spectrum audit:

```text
physical shift rows              = 32923
maximum |diagonal zero mode|      = 1.11011814852e-07
minimum positive relative mode   = 1.02395908867e-58
```

The recovered exact branch preserves one diagonal scalar-shift zero mode and two positive physical relative-shift modes over the declared scan.

The extremely small minimum relative stiffness occurs in the deep early-time tail as the interaction scale collapses toward zero. It is a conditioning and possible strong-coupling warning, not a scalar-stability certificate.

## 10. Tensor-tree diagnostic proxy

The exact-background tensor-tree proxy is also regenerated:

```text
proxy rows                       = 455
minimum Higuchi-like margin (-)  = 25.7739090739 H0^2
minimum Higuchi-like margin (+)  = 71.9386072311 H0^2
```

This remains a tensor diagnostic proxy. It is not a scalar-stability certificate.

## 11. Remaining scalar wall

The upstream exact-background blocker is closed. The following physical blocks remain absent:

```text
eh_plus.json
eh_zero.json
eh_minus.json
lorentz_left.json
lorentz_right.json
matter.json
gauge_map.json
schur_map.json
```

Until those blocks are generated from the complete second-order action, the project must not publish:

\[
K_{\rm red}(N,k),
\qquad
G_{\rm red}(N,k),
\qquad
c_s^2(N,k).
\]

### Result 27.3

Trigravity has moved forward one rung: the exact evolving branch is recovered, imported and audited. The remaining obstruction is no longer missing background data. It is the genuine symbolic generation of the complete physical scalar quadratic action.

---

# Updated ranking after Iteration 27

| Rank | Route | Verdict |
|---:|---|---|
| 1 | Visible-frame fold-odd completion with cubic-Horndeski screening and coupled \(\Xi\)-\(\pi\) radial closure | strongest force-sector branch; negative lensing remains unproven because the direct conformal Weyl term cancels |
| 2 | Hybrid heavy-even / k-mouflage-odd paired scalar with an independent optical-slip sector | remains a credible implementation route |
| 3 | \(c_T=1\) DHOST or broader luminal-Horndeski optical completion | valuable extension, but interior-screening and compact-object gates remain severe |
| 4 | Exact-background path trigravity with recovered finite branch and physical \(\beta_1\) shift spectrum | upstream branch recovered; complete scalar Hessian still missing |
| 5 | Khronometric or aether optical completion | retained benchmark extension; PPN, pulsar and horizon audits mandatory |
| 6 | Photon-only algebraic slip | rejected unless embedded in a universal physical-metric completion |

---

# Iteration 28 queue

## Iteration 28 — Non-conformal luminal optical completion, external profile execution, and symbolic trigravity scalar-Hessian generator

### Workstream A — optical completion

- choose one universal visible-metric non-conformal completion compatible with \(c_T=c_\gamma\);
- derive the full Weyl kernel rather than the force kernel only;
- quantify whether \(\Sigma_{+-}<0\) can coexist with acceptable \(\mu_{++}\);
- retain the coupled \(\Xi\)-\(\pi\) BVP as the environmental screening module;
- audit FLRW positivity, compact objects, pulsars, counterterms and cutoff.

### Workstream B — measured external profile

- run the Pan-STARRS v5 runner on a network-enabled machine;
- freeze metadata-backed filters;
- join extinction, Gaia and Legacy controls;
- emit the first measured residual-density profile with rotated and random-centre nulls;
- keep density residuals and lensing claims strictly separate.

### Workstream C — full trigravity scalar Hessian

- use the recovered exact finite branch;
- generate the three Einstein-Hilbert scalar blocks;
- add matter and complete Lorentz blocks;
- construct the gauge map and Schur reducer;
- publish physical \(K_{\rm red}\), \(G_{\rm red}\), \(c_s^2\), Higuchi, tachyonic, gradient and strong-coupling maps.

---

# Generated artifacts

See `JANUS_iteration27_artifact_index.md` and `JANUS_iteration27_charts.md`.

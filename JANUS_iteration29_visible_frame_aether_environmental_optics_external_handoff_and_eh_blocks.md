# JANUS Iteration 29 — Visible-frame Einstein-aether benchmark, environmental optical reactivation, strict external execution, and three-metric EH scalar blocks

**Project:** JANUS  
**Iteration:** 29  
**Date:** 2026-06-02  
**Status:** Completed checkpoint with explicit weak-field vector benchmark and partially opened trigravity scalar gate

---

## Executive conclusions

Iteration 29 advances the leading optical branch and removes one layer of the trigravity blocker without converting open strong-field problems into decorative checkmarks.

1. A concrete universal visible-frame Einstein-aether benchmark is now declared. The tensor-speed condition is imposed structurally through `c13=0`. On the retained sub-slice `c1=c14`, `c3=-c1`, `c4=0`, the vector mode is luminal and the remaining scalar mode is positive and superluminal.
2. The retained benchmark passes the flat-background no-ghost, gradient, vacuum-Cherenkov, weak-field preferred-frame and BBN-style expansion-rate gates used in the declared scan.
3. The benchmark is not a complete health certificate. Updated strong-field pulsar constraints, neutron-star sensitivities, curved-background polarization mixing, black-hole causal horizons and radiative closure remain open.
4. The coupled Xi-pi environmental envelope shows the intended separation of scales: the odd optical channel is strongly suppressed around the Solar fixture and reactivates on large scales. The resulting Sigma_+- remains a theoretical Weyl-kernel proxy, not an observed convergence.
5. The official Pan-STARRS runtime probe again failed cleanly at DNS resolution. No measured profile was emitted and no catalogue count was fabricated.
6. The three physical Einstein-Hilbert scalar ADM blocks are now exported for the plus, zero and minus metrics on the recovered exact path-trigravity branch. The strict gate still refuses K_red, G_red and c_s^2 because the Lorentz, matter and Schur blocks remain incomplete.

---

# Part I — Explicit visible-frame vector benchmark

## 1. Universal physical metric

Retain the universal optical metric from Iteration 28:

\[
\widehat q_{\mu\nu}
=
e^{-2\varphi}q_{\mu\nu}
-
2\sinh(2\varphi)U_\mu U_\nu,
\qquad
\varphi=\frac{\beta_\gamma\Xi}{M_P}.
\]

Visible matter, photons, the spin-2 kinetic parent and the aether benchmark are all formulated in the same visible frame \(\widehat q_{\mu\nu}\).

## 2. Einstein-aether action

Use

\[
S_A
=
\frac{M_P^2}2
\int d^4x\sqrt{-\widehat q}
\left[
R[\widehat q]
-
K^{\alpha\beta}_{\mu\nu}
\widehat\nabla_\alpha U^\mu
\widehat\nabla_\beta U^\nu
+
\Lambda_U(\widehat q_{\mu\nu}U^\mu U^\nu+1)
\right],
\]

with

\[
K^{\alpha\beta}_{\mu\nu}
=
c_1\widehat q^{\alpha\beta}\widehat q_{\mu\nu}
+
c_2\delta^\alpha_\mu\delta^\beta_\nu
+
c_3\delta^\alpha_\nu\delta^\beta_\mu
-
c_4U^\alpha U^\beta\widehat q_{\mu\nu}.
\]

## 3. Linear mode audit

The retained tensor-luminal condition is

\[
c_{13}=c_1+c_3=0.
\]

For the diagnostic sub-slice

\[
c_1=c_{14},
\qquad
c_3=-c_1,
\qquad
c_4=0,
\]

the vector mode obeys \(c_V^2=1\). The retained benchmark is:

```text
c1       = 1e-08
c2       = 0.001
c3       = -1e-08
c4       = 0
c13      = 0
c14      = 1e-08
qT       = 1
qV       = 1e-08
qS       = 2003
cT^2     = 1
cV^2     = 1
cS^2     = 99850.2241638
alpha1   = -4e-08
alpha2   = -4.999949925e-09
Gcos/GN  = 0.998502241638
```

The parameter scan contains **37800** rows, of which **19068** pass the declared weak-field and flat-background mode gate.

## 4. Open vector-sector gates

The benchmark remains provisional. The following tasks are not waived:

- updated strong-field pulsar analysis using neutron-star sensitivities;
- curved-background scalar-vector-tensor propagation and polarization mixing;
- FLRW small-k stability after coupling to the Xi-pi sector;
- neutron-star scalarisation and compact-object sensitivities;
- black-hole causal horizons and aether flux charges;
- counterterm and cutoff audit.

---

# Part II — Environmental optical reactivation

## 5. Coupled susceptibility envelope

Retain the Iteration-27 spherical benchmark:

\[
s+3s^5-\lambda t
=
\left(\frac{r_K}r\right)^2,
\]

\[
\alpha t+\frac{t^2}4-\lambda s
=
\left(\frac{r_V}r\right)^3.
\]

Normalize the local response with the inverse Jacobian. The odd optical susceptibility is screened close to the Solar fixture and returns to approximately its linear value on large scales.

At approximately one AU:

```text
S_Xi                      = 2.060017414340e-08
S_pi                      = 5.389887958989e-09
mu_++ proxy               = 1.000000028164e+00
mu_+- proxy               = 9.999999754278e-01
Sigma_+- optical proxy    = 1.019999975897e+00
```

For the \(10^{15}M_\odot\) fixture at approximately \(R_{DR}=30.66\) Mpc:

```text
S_Xi                      = 9.988629212983e-01
S_pi                      = 9.985786516248e-01
mu_++ proxy               = 2.611293173592e+00
mu_+- proxy               = 5.420409506833e-02
Sigma_+- optical proxy    = -1.486840756367e-01
```

The cross-sector optical proxy becomes negative at large scale in the retained 100 Mpc-range diagnostic slice. It remains a theory-side kernel, not a measured lensing signal.

---

# Part III — External catalogue execution

## 6. Runtime probe

The package targets the documented Pan-STARRS DR2 stack endpoints:

```text
/metadata.json
/count.json
```

The artifact runtime result is:

```text
metadata probe status       = failed
metadata failure class      = dns
count probe status          = failed
count failure class         = dns
live metadata rows          = 0
live catalogue counts       = 0
fabricated counts           = 0
measured profile emitted    = false
```

The networked bundle contains:

```text
janus_iteration29_panstarrs_external_runner_v7.py
janus_iteration29_networked_density_profile_pipeline_v4.py
JANUS_iteration29_external_control_contract.json
```

---

# Part IV — Physical three-metric EH scalar blocks

## 7. ADM expansion

For each metric, export the Einstein-Hilbert parent:

\[
S_{EH}
=
\frac{M^2}2
\int dt\,d^3x\,
N\sqrt\gamma
\left[
{}^{(3)}R
+
K_{ij}K^{ij}
-
K^2
\right].
\]

Use the declared one-real-mode ADM completion:

\[
N_{full}=N e^{\epsilon\phi\cos(kx)},
\qquad
N^x=-\epsilon kB\sin(kx),
\]

\[
\gamma_{xx}
=
a^2 e^{2\epsilon(\psi-k^2E)\cos(kx)},
\qquad
\gamma_{yy}=\gamma_{zz}
=
a^2e^{2\epsilon\psi\cos(kx)}.
\]

After expansion to quadratic order and wavelength averaging:

\[
\mathcal L_{EH,scalar}^{(2)}
=
-\frac{M^2a}{4N}P.
\]

The exact polynomial \(P\) is exported in `JANUS_iteration29_eh_scalar_adm_operator.json`.

The recovered exact branch feeds three numerical exports:

```text
eh_plus.json
eh_zero.json
eh_minus.json
JANUS_iteration29_three_metric_eh_scalar_background_coefficients.csv
```

## 8. Strict boundary

The following blocks are still incomplete:

```text
lorentz_left.json
lorentz_right.json
matter.json
schur_map.json
```

Therefore no physical scalar stability maps were published:

\[
K_{red}(N,k),
\qquad
G_{red}(N,k),
\qquad
c_s^2(N,k).
\]

The EH wall is partially cleared. The remaining wall is now narrower and more honest.

---

## Updated ranking after Iteration 29

1. **Universal visible-metric fold-odd optical completion with coupled Xi-pi screening and an explicit Einstein-aether benchmark.** Weak-field vector slice passed; strong-field and curved-background gates remain open.
2. **Hybrid heavy-even / k-mouflage-odd paired scalar with an independent optical-slip sector.**
3. **cT=1 DHOST or broader luminal scalar-tensor optical completion.**
4. **Exact-background path trigravity with physical interaction Hessian and three EH scalar blocks.** Full reducer remains blocked at Lorentz, matter and Schur inputs.
5. **Khronometric optical completion as a benchmark family.**
6. **Photon-only algebraic slip.** Rejected unless embedded in a universal physical metric.

---

## Next queued task

**Iteration 30 — Curved-background vector audit, networked catalogue execution, and Lorentz/matter trigravity blocks**

### Workstream A
Apply the explicit vector benchmark to Minkowski, FLRW and weakly inhomogeneous backgrounds. Derive scalar-vector mixing, small-k conditions, preferred-frame and compact-object gates. Add aether-horizon and flux-charge bookkeeping.

### Workstream B
Execute the Pan-STARRS v7 package on a networked machine. Freeze metadata-backed filters, join dust, Gaia and Legacy controls, run nulls, and publish the first measured residual-density profile without relabelling it as lensing.

### Workstream C
Derive the two complete Lorentz/relative-boost blocks and the declared matter scalar block. Instantiate the gauge-invariant basis and Schur map. Publish K_red, G_red and c_s^2 only if the strict gate opens.

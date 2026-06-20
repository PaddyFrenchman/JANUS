# JANUS Iteration 28 — Universal non-conformal optical slice, strict external-profile handoff, and symbolic trigravity interaction Hessian

**Project:** JANUS  
**Iteration:** 28  
**Status:** Completed research checkpoint with explicit vector-sector and full-scalar-reduction gates  
**Date:** 2026-06-02

---

## Executive conclusions

Iteration 28 advances all three active workstreams without promoting diagnostics into proofs.

1. A universal non-conformal visible-metric optical slice has been written explicitly. In the aligned weak-static limit, the odd scalar enters both visible metric potentials with the same sign and therefore survives in the Weyl sum. This removes the direct conformal cancellation found in Iteration 27.
2. The tensor-speed gate remains structural only if photons, visible matter and the spin-2 kinetic parent all use the same visible metric. A photon-only disformal patch remains rejected.
3. For the retained diagnostic values beta_gamma=beta_Xi=0.8 and epsilon_even=0.02, the Dipole-Repeller-scale cross-sector Weyl kernel becomes negative when the odd-mediator range exceeds approximately **60.727522 Mpc**. A 100 Mpc diagnostic range gives Sigma_+-≈**-0.150014474**.
4. This is not yet a complete optical theory. The unit-timelike vector sector, its perturbations, preferred-frame constraints, compact-object gates and radiative closure remain open.
5. The artifact runtime again could not resolve the official MAST host. No measured residual-density profile was emitted and no catalogue count was fabricated.
6. The recovered exact path-trigravity branch now feeds a symbolic interaction-Hessian generator. It emits the exact diagonal-minisuperspace H_NN, H_Na and H_aa blocks and the physical beta1 relative-shift block on the recovered branch.
7. The strict scalar reducer still refuses a full K_red, G_red or c_s^2 publication because the Einstein-Hilbert, Lorentz, matter, gauge and Schur blocks are absent.

---

# Part I — Universal visible-metric optical completion

## 1. Non-conformal visible metric

Introduce a unit timelike vector A_mu and define the visible physical metric

\[
\widehat q_{\mu\nu}
=
e^{-2\varphi}q_{\mu\nu}
-
2\sinh(2\varphi)A_\mu A_\nu,
\qquad
q^{\mu\nu}A_\mu A_\nu=-1.
\]

Use

\[
\varphi=\frac{\beta_\gamma\Xi}{M_P}.
\]

The construction is admissible as a JANUS optical candidate only if visible matter, photons and the spin-2 kinetic parent all couple to the same metric \(\widehat q_{\mu\nu}\). This is a universal visible-frame rule, not a photon-only retrofit.

## 2. Weak-field Weyl map

For an aligned static vector, the visible potentials obey

\[
\Psi_+=\Psi_{\rm seed}+\varphi,
\qquad
\Phi_+=\Phi_{\rm seed}+\varphi.
\]

Hence

\[
W_+
=
\frac{\Phi_++\Psi_+}2
=
W_{\rm seed}+\varphi.
\]

Unlike the direct conformal scalar perturbation, the non-conformal contribution survives in the Weyl sum.

## 3. Diagnostic optical kernel

For an odd mediator with range \(m_\Xi^{-1}\), use

\[
\Sigma_{+-}(k,a)
=
1+\epsilon_{\rm even}
-
\frac{2\beta_\gamma\beta_\Xi}{Z_\Xi}
\frac{k^2}{k^2+a^2m_\Xi^2/Z_\Xi}.
\]

At the diagnostic scale \(R_{\rm DR}=30.66\,{\rm Mpc}\), set

```text
beta_gamma       = 0.8
beta_Xi          = 0.8
epsilon_even     = 0.02
threshold range  = 60.727522337 Mpc
Sigma_+-(100Mpc) = -0.150014474176
```

The negative-kernel condition is achieved in this declared slice. It remains a theoretical kernel, not an observational detection.

## 4. Hard gates

The vector action must still be chosen and audited. The minimum remaining checks are:

- scalar and vector no-ghost conditions;
- hyperbolicity and cone alignment;
- preferred-frame PPN limits;
- binary-pulsar radiation;
- neutron-star scalarisation;
- black-hole and causal-horizon regularity;
- environmental screening of the optical scalar;
- FLRW perturbation positivity;
- counterterm and cutoff control.

---

# Part II — Strict external catalogue handoff

## 5. Runtime status

The official Pan-STARRS DR2 stack metadata and count probes were attempted.

```text
metadata probe status      = failed
metadata failure class     = dns
count probe status         = failed
count failure class        = dns
live catalogue counts      = 0
fabricated catalogue rows  = 0
measured profile emitted   = false
```

The external execution bundle contains:

```text
janus_iteration28_panstarrs_external_runner_v6.py
janus_iteration28_external_control_joiner.py
janus_iteration28_networked_density_profile_pipeline_v3.py
JANUS_iteration28_external_control_contract.json
```

The profile pipeline remains deliberately strict: it will not emit a measured number-density residual unless live MAST rows and every declared foreground, completeness, area and null-test control exist.

---

# Part III — Symbolic trigravity interaction Hessian

## 6. Exact path potential

For the beta1 path graph

\[
g_+\longleftrightarrow g_0\longleftrightarrow g_-,
\]

retain

\[
U_{\rm path}
=
\beta_L(N_0a_+^3+3N_+a_+^2a_0)
+
\beta_R(N_-a_0^3+3N_0a_0^2a_-).
\]

The symbolic generator confirms

\[
H_{NN}=0
\]

identically in diagonal minisuperspace.

It also exports exact symbolic forms for

\[
H_{Na},
\qquad
H_{aa}.
\]

This is an interaction-potential constraint check, not the complete inhomogeneous scalar Hessian.

## 7. Exact-background interaction scan

The recovered finite branch from Iteration 27 supplies **803** background rows. The new scan evaluates the symbolic potential blocks and the physical beta1 relative-shift spectrum on that branch.

```text
exact-background rows                       = 803
minimum relative-shift stiffness at k/H0=1  = 1.023959088671e-54
maximum absolute diagonal zero mode         = 1.470502062131e-11
minimum mixed-block singular value          = 4.490823705098e-36
```

The extremely soft early-time tail remains a strong-coupling warning. Positivity of the relative-shift modes is not a complete scalar-stability proof.

## 8. Strict scalar gate

The full reducer correctly refuses publication of

\[
K_{\rm red}(N,k),
\qquad
G_{\rm red}(N,k),
\qquad
c_s^2(N,k)
\]

until the following physical inputs exist:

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

---

## Result ledger

### Result 28.1
The direct conformal optical cancellation is bypassed by a universal non-conformal visible metric whose aligned weak-field limit gives \(W_+=W_{\rm seed}+\varphi\).

### Result 28.2
The construction remains only a diagnostic candidate until the vector sector is derived and audited. Structural luminality requires universal use of the visible metric by photons and tensor modes.

### Result 28.3
The first measured residual-density profile remains externally blocked in this artifact runtime. No live catalogue count was fabricated.

### Result 28.4
The exact path-trigravity branch now feeds a symbolic interaction-Hessian generator. The full scalar proof remains blocked at the genuine missing physical blocks, not at the background.

---

## Updated ranking after Iteration 28

1. **Universal visible-metric fold-odd optical completion with coupled Xi-pi screening.** Strongest integrated route, but vector-sector health and compact-object audits remain open.
2. **Hybrid heavy-even / k-mouflage-odd paired scalar with an independent optical-slip sector.**
3. **c_T=1 DHOST or broader luminal scalar-tensor optical completion.**
4. **Exact-background path trigravity with symbolic interaction Hessian and positive relative-shift spectrum.** Full scalar reducer still blocked.
5. **Khronometric or aether optical completion as a benchmark family.**
6. **Photon-only algebraic slip.** Rejected unless embedded in a universal physical metric.

---

## Next queued task

**Iteration 29 — Healthy vector-sector derivation, external profile execution, and full trigravity EH scalar blocks**

### Workstream A
Choose an explicit unit-timelike vector action for the universal visible metric. Derive scalar/vector perturbations, no-ghost, hyperbolicity, preferred-frame, pulsar, neutron-star and horizon gates. Recompute Sigma_+- and mu_++ with environmental screening.

### Workstream B
Execute the Pan-STARRS v6 bundle on a networked machine. Freeze metadata-backed filters, join dust, Gaia and Legacy controls, run rotated and random-centre nulls, and emit the first measured number-density residual profile without relabelling it as lensing.

### Workstream C
Derive and export the three Einstein-Hilbert scalar blocks on the recovered exact branch. Add Lorentz, matter, gauge and Schur blocks. Publish physical K_red, G_red and c_s^2 maps only if the strict gate opens.

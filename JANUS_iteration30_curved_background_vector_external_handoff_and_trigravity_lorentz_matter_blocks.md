# JANUS Iteration 30 — Curved-background vector audit, strict external-profile handoff, and Lorentz/matter trigravity blocks

**Project:** JANUS  
**Iteration:** 30  
**Date:** 2026-06-02  
**Status:** Completed checkpoint with curved-background vector registry, exact relative-boost blocks, declared dust block and strict Schur refusal

---

## Executive conclusions

Iteration 30 removes two more layers of ambiguity while leaving the final stability certificate behind a deliberately locked gate.

1. The retained visible-frame Einstein-aether benchmark has been mapped onto a curved-background high-frequency audit registry. The scan identifies where the geometric-optics expansion is parametrically controlled. It does not replace the missing low-k FLRW scalar and vector matrices.
2. Recent curved-background Einstein-aether results make the next step sharper: the local mode count survives at leading order, while next-to-leading transport generates polarization mixing. The JANUS vector audit must therefore retain both a low-k cosmological branch and a high-frequency mixing branch.
3. Strong-field bookkeeping remains open. Updated PSR J1738+0333 bounds, neutron-star sensitivities, black-hole causal horizons and irreducible aether flux charges must be applied to the JANUS visible frame.
4. The Pan-STARRS runtime probe again failed cleanly at DNS resolution. The package freezes no metadata-backed filters, emits no measured density profile and fabricates no catalogue values.
5. The two beta1 relative-Lorentz-boost scalar blocks are now derived exactly for the declared diagonal-vielbein t-x boost ansatz. Eliminating the auxiliary boost reproduces the positive relative-shift graph Laplacian.
6. A covariant irrotational pressureless-dust scalar block coupled to the visible plus metric is now exported.
7. The strict trigravity gate now stops at one remaining artifact: the full assembled rank-aware Schur map. No physical K_red, G_red or c_s^2 maps are published.

---

# Part I — Curved-background visible-frame vector audit

## 1. Leading-order geometric-optics registry

Retain the Iteration-29 benchmark:

```text
c1  = 1e-08
c2  = 0.001
c3  = -1e-08
c4  = 0
c13 = 0
c14 = 1e-08
cT  = 1
cV  = 1
cS  = 315.990860886
```

For each mode, define the high-frequency validity proxy

\[
\epsilon_{\rm GO}
=
\frac{aH}{c_{\rm mode}k}.
\]

The package exports a scan across the recovered exact FLRW background and a wide k/H0 range. The largest tensor or vector threshold for the declared condition \(\epsilon_{\rm GO}<0.1\) is approximately:

\[
k/H_0 > 212.822372077.
\]

This is a geometric-optics control parameter. It is not a cosmological small-k stability condition.

## 2. Polarization-mixing boundary

The curved-background literature shows that leading order retains two tensor, two vector and one scalar modes on vorticity-free slowly varying backgrounds. At next-to-leading order, tensor graviton number is conserved, vector and scalar transport is not, and polarization mixing appears.

For JANUS, this means:

- the luminal tensor slice remains necessary;
- flat-space positivity remains necessary;
- neither is sufficient;
- the scalar-tensor mixing channel must be propagated through the visible metric and Xi-pi sector.

## 3. Strong-field registry

The package records open gates for:

- updated PSR J1738+0333 strong-field timing constraints;
- neutron-star sensitivities;
- metric, spin-0, spin-1, spin-2 and universal horizons;
- even- and odd-parity perturbations in an aether-orthogonal frame;
- irreducible aether horizon-flux charge;
- radiative closure after coupling the aether and Xi-pi sectors.

---

# Part II — Strict external-profile handoff

## 4. Artifact-runtime status

The official Pan-STARRS DR2 stack metadata and count endpoints were attempted.

```text
metadata failure class   = dns
live metadata rows       = 0
live catalogue counts    = 0
fabricated counts        = 0
filter freeze status     = blocked
measured profile emitted = false
```

Generated network-ready files:

```text
janus_iteration30_panstarrs_external_runner_v8.py
janus_iteration30_metadata_filter_freezer.py
janus_iteration30_networked_density_profile_pipeline_v5.py
JANUS_iteration30_external_profile_contract.json
```

The filter-freezer refuses to emit query filters until live metadata exists. The density pipeline refuses profile emission until live counts and every declared external control are present.

---

# Part III — Exact Lorentz boost blocks

## 5. Pairwise beta1 boost expansion

For one path edge, retain:

\[
U_{LR}
=
\beta_1 \det(E_L)
\operatorname{Tr}
\left(
E_L^{-1}\Lambda(k\nu)E_R
\right).
\]

Expanding the declared scalar t-x tetrad ansatz to quadratic order gives:

\[
U_{LR}^{(2)}
=
\frac{\beta_1a_L^2k^2}2
\left[
(N_La_R+N_Ra_L)\nu^2
-
2a_La_R(B_L-B_R)\nu
\right].
\]

The auxiliary Lorentz scalar solves:

\[
\nu_*
=
\frac{a_La_R(B_L-B_R)}
{N_La_R+N_Ra_L}.
\]

After elimination:

\[
U_{LR,red}^{(2)}
=
-
\frac{\beta_1a_L^4a_R^2k^2}
{2(N_La_R+N_Ra_L)}
(B_L-B_R)^2.
\]

The action convention therefore reproduces the positive relative-shift stiffness:

\[
C_{LR}
=
\frac{\beta_1a_L^4a_R^2k^2}
{N_La_R+N_Ra_L}.
\]

On the recovered exact branch:

```text
minimum edge denominator D_LR      = 2.863063683627e-35
minimum positive C_LR at k/H0=1    = 1.023959088671e-54
```

Both edge denominators and both boost-eliminated stiffnesses remain positive over the declared scan.

---

# Part IV — Declared covariant matter block

## 6. Irrotational dust action

For the controlled matter benchmark, couple pressureless dust only to the visible plus metric:

\[
S_{dust}
=
-\frac12
\int d^4x\sqrt{-g_+}\,
\rho
\left[
g_+^{\mu\nu}\partial_\mu T\partial_\nu T+1
\right].
\]

Use:

\[
\dot{\bar T}=N_+,
\qquad
T=\bar T+\epsilon v\cos(kx),
\qquad
\rho=\bar\rho(1+\epsilon\delta\cos(kx)).
\]

The exact declared quadratic scalar block is exported in:

```text
JANUS_iteration30_irrotational_dust_scalar_block.json
matter.json
```

The density perturbation \(\delta\) is a multiplier and \(v\) is the dust velocity potential. This is a covariant benchmark matter block, not a universal matter-coupling theorem.

---

# Part V — Trigravity assembly boundary

## 7. Imported interaction-potential block

The package carries forward the exact Iteration-18 Fourier-aligned beta1 interaction-potential Hessian with lapse, curvature and shear scalars:

```text
JANUS_iteration30_imported_iteration18_fourier_interaction_hessian.json
```

Iteration 30 adds the shift and relative-boost sectors, the three EH blocks, the gauge registry and the declared dust block.

## 8. Final remaining wall

The complete blocks are now:

```text
eh_plus.json
eh_zero.json
eh_minus.json
lorentz_left.json
lorentz_right.json
matter.json
gauge_map.json
```

The remaining incomplete block is:

```text
schur_map.json
```

The full assembler must instantiate a common global variable ordering, combine normalizations, gauge-fix rank-aware constraints, eliminate lapses, shifts, boosts and dust multipliers, and separate physical kinetic, gradient and mass matrices.

Until that is complete, the package refuses publication of:

\[
K_{red}(N,k),
\qquad
G_{red}(N,k),
\qquad
c_s^2(N,k).
\]

---

## Updated ranking after Iteration 30

1. **Universal visible-metric fold-odd optical completion with coupled Xi-pi screening and explicit Einstein-aether benchmark.** Curved-background audit registry added; low-k, strong-field and radiative gates remain open.
2. **Hybrid heavy-even / k-mouflage-odd paired scalar with independent optical-slip sector.**
3. **cT=1 DHOST or broader luminal scalar-tensor optical completion.**
4. **Exact-background path trigravity with interaction, EH, Lorentz and declared matter blocks.** Full physical reducer remains blocked only at the rank-aware Schur map.
5. **Khronometric optical completion as benchmark family.**
6. **Photon-only algebraic slip.** Rejected unless embedded in a universal physical metric.

---

## Next queued task

**Iteration 31 — Rank-aware trigravity Schur assembler, low-k vector matrices, and external measured-profile execution**

### Workstream A
Derive the coupled Xi-pi-aether FLRW scalar and vector matrices across low and intermediate k. Apply the retained benchmark to curved-background mixing, neutron-star sensitivities, binary-pulsar timing and causal horizons.

### Workstream B
Execute the Pan-STARRS v8 bundle on a networked machine. Freeze metadata-backed filters, join dust, Gaia and Legacy controls, run rotated and random-centre nulls, and emit the first measured residual-density profile without calling it lensing.

### Workstream C
Instantiate the global scalar variable order, assemble the interaction, EH, Lorentz and dust blocks, perform rank-aware gauge fixing and the full Schur complement, and publish K_red, G_red and c_s^2 only if the physical gate opens.

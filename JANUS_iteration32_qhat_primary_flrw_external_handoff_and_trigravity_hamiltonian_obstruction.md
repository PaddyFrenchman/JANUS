# JANUS Iteration 32 — qhat-primary FLRW principal blocks, strict external handoff, and trigravity Hamiltonian degree-count obstruction

**Project:** JANUS  
**Iteration:** 32  
**Date:** 2026-06-02  
**Status:** Completed checkpoint with a clean visible-frame principal audit and a formal trigravity Hamiltonian blocker

---

## Executive conclusions

Iteration 32 makes the architecture sharper by separating a clean result from a seductive but invalid shortcut.

1. The universal visible-metric branch now has an explicit frame split. In the qhat-primary formulation, the aligned-FLRW principal symbol is transparent: the Xi-pi block is positive, the frozen-metric longitudinal aether block is positive, and the transverse vector block is positive. This is a genuine principal-symbol benchmark.
2. The alternative q-primary composite formulation is not automatically equivalent for stability purposes. Substituting qhat(q,Xi,U) inside the curvature and aether terms generates derivative mixing and requires an explicit degeneracy audit.
3. The low-k cosmological certificate remains open because frozen-metric principal positivity does not replace metric-constraint elimination, background-dependent masses or curved-background transport.
4. The Pan-STARRS artifact runtime again fails at DNS resolution. The v10 network bundle is packaged with metadata-backed filter refusal and zero fabricated values.
5. The trigravity Lagrangian reducer has hit a real degree-count obstruction. Preserving the common shift equation improves the kinetic count, but the present one-mode assembler still retains more scalar kinetic directions than a ghost-free three-metric tree should propagate.
6. Therefore the remaining trigravity task is Hamiltonian, not cosmetic: import the nonlinear lapse-linear variables, edgewise shift redefinitions and primary-secondary constraint chain before publishing any physical K_red, G_red or c_s2 map.

---

# Part I — qhat-primary visible-frame audit

## 1. Frame bifurcation

Retain:

\[
\widehat q_{\mu\nu}
=
e^{-2\varphi}q_{\mu\nu}
-
2\sinh(2\varphi)U_\mu U_\nu,
\qquad
\varphi=\frac{\beta_\gamma\Xi}{M_P}.
\]

Two formulations must be distinguished.

### Frame A: qhat-primary

Treat \(\widehat q_{\mu\nu}\) as the primary visible metric. Write photons, visible matter, the spin-2 Einstein-Hilbert term and the Einstein-aether sector directly in that frame.

On aligned FLRW, the Xi-pi principal block is:

\[
K_{\Xi\pi}
=
G_{\Xi\pi}
=
\begin{pmatrix}
1 & -\lambda\\
-\lambda & \alpha
\end{pmatrix}.
\]

For

```text
alpha             = 0.8405
lambda            = 0.82
alpha-lambda^2    = 0.16810000000000014
```

its eigenvalues are:

```text
[0.09638104045606871, 1.7441189595439313]
```

Both are positive.

### Frame B: q-primary composite

Treat \(q_{\mu\nu}\) as primary and substitute \(\widehat q(q,\Xi,U)\) into the curvature and aether actions.

That substitution generates derivative mixing. It must be treated as a composite disformal higher-derivative system and subjected to a separate degeneracy audit.

## 2. Frozen-metric FLRW principal blocks

For the longitudinal aether scalar \(u\), the frozen-metric principal block is:

\[
S_u^{(2)}
\supset
\frac{M_P^2}2
\int a^3
\left[
c_{14}\frac{k^2}{a^2}\dot u^2
-
c_{123}\frac{k^4}{a^4}u^2
\right].
\]

Hence:

\[
c_{u,\mathrm{frozen}}^2
=
\frac{c_{123}}{c_{14}}
=
100000.0.
\]

For the transverse aether vector:

\[
c_{V,\mathrm{frozen}}^2
=
\frac{c_1}{c_{14}}
=
1.0.
\]

The metric-reduced flat-background benchmark remains:

```text
cS^2 = 99850.22416375435
cV^2 = 1.0
cT^2 = 1.0
```

Generated frozen-metric FLRW scan rows:

```text
65043
```

Principal-gate passing rows:

```text
65043
```

## 3. Boundary of the result

The qhat-primary result is a principal-symbol benchmark, not the final low-k cosmological action.

Still required:

- full metric lapse and shift elimination;
- background-dependent aether constraint reduction;
- exact mass matrix;
- low-k stability map;
- curved-background polarization transport;
- pulsar, neutron-star and horizon audits.

---

# Part II — Strict external profile handoff

## 4. Official API contract

The packaged runner follows the official Pan-STARRS DR2 stack API:

```text
/panstarrs/dr2/stack
/panstarrs/dr2/stack/count.json
/panstarrs/dr2/stack/metadata.json
```

The artifact-runtime result is:

```text
metadata failure class   = dns
live metadata rows       = 0
live catalogue counts    = 0
fabricated counts        = 0
filter freeze status     = blocked
measured profile emitted = false
```

Generated:

```text
janus_iteration32_panstarrs_external_runner_v10.py
janus_iteration32_metadata_filter_freezer_v3.py
janus_iteration32_networked_density_profile_pipeline_v7.py
```

The profile remains a number-density observable only. It must not be relabelled lensing without calibration and shear cross-checks.

---

# Part III — Trigravity degree-count obstruction

## 5. Ghost-free tree expectation

A ghost-free tree of three interacting spin-2 fields should propagate:

\[
2+5(N-1)=12
\]

spin-2 degrees of freedom for \(N=3\): one massless spin-2 field and two massive spin-2 fields.

The vacuum scalar helicity-0 expectation is therefore:

\[
2.
\]

## 6. Two reducer audits

### Audit A: preserve the common shift equation

Use:

\[
E_+=0,
\qquad
\psi_+=0,
\]

while retaining \(B_+\) until after variation.

At the present epoch and \(k/H_0=1\):

```text
constraint rank             = 8
scaled constraint condition = 6.902922992435781
reduced kinetic rank        = 4
kinetic eigenvalues         = [0.0005385554669049694, 0.005918552830513657, 0.03663008227823768, 0.39972682598127507]
```

### Audit B: premature common-shift gauge

Set:

\[
B_+=0,
\qquad
E_+=0
\]

before variation.

At the present epoch and \(k/H_0=1\):

```text
constraint rank             = 7
scaled constraint condition = 5.488482368172853
reduced kinetic rank        = 5
kinetic eigenvalues         = [0.0005389622875806617, 0.00592246048385748, 0.0385510759707427, 0.4210331844094741, 3.0]
```

The premature shift gauge overcounts even more strongly because it deletes the diagonal shift equation before variation.

## 7. Verdict

The constraint-preserving audit improves the result but still yields more kinetic scalar directions than the ghost-free tree expectation.

Across the declared scan:

```text
audit rows                                  = 16863
constraint-preserving over-ranked rows      = 8985
```

This does not prove that the underlying tree theory is ghostly. It proves that the current one-real-mode Lagrangian assembler is not yet a faithful canonical reduction of the ghost-free Hamiltonian theory.

The missing structure is the nonlinear primary-secondary constraint chain.

## 8. Required Hamiltonian recovery

Before any physical scalar-stability map is allowed, the trigravity branch must:

- use lapse-linear ADM or multivielbein variables;
- retain the diagonal shift equation;
- perform the edgewise shift redefinitions;
- derive both ghost-eliminating primary constraints;
- enforce time preservation and derive secondary constraints;
- confirm the phase-space count;
- extract only the two physical helicity-0 cosmological scalars;
- then publish K_red, G_red and c_s2.

Until then:

\[
K_{red},
\qquad
G_{red},
\qquad
c_s^2
\]

remain withheld.

---

## Updated ranking after Iteration 32

1. **Universal visible-metric qhat-primary fold-odd optical completion with coupled Xi-pi screening and explicit Einstein-aether benchmark.** Principal-symbol FLRW blocks are healthy; full low-k, strong-field and compact-object reductions remain open.
2. **Hybrid heavy-even / k-mouflage-odd paired scalar with independent optical-slip sector.**
3. **cT=1 DHOST or broader luminal scalar-tensor optical completion.**
4. **Exact-background path trigravity.** The interaction graph remains theoretically viable, but the present perturbative assembler fails the canonical degree-count test and must be rebuilt around the Hamiltonian primary-secondary constraints.
5. **Khronometric optical completion as benchmark family.**
6. **Photon-only algebraic slip.** Rejected unless embedded in a universal physical metric.

---

## Next queued task

**Iteration 33 — qhat-primary low-k metric reduction, multivielbein Hamiltonian constraint importer, and external profile execution**

### Workstream A
Derive the qhat-primary lapse, shift and aether-constraint reduction on FLRW. Export the actual low-k scalar, vector and mass matrices and apply compact-object adapters.

### Workstream B
Execute the Pan-STARRS v10 package on a networked machine. Freeze live metadata-backed filters, join controls, run nulls and emit the first measured number-density residual profile without calling it lensing.

### Workstream C
Rebuild the path-trigravity reducer in lapse-linear Hamiltonian variables. Import edgewise shift redefinitions, derive primary and secondary constraints, verify the 12-mode phase-space count, and only then construct physical helicity-0 K_red, G_red and c_s2 maps.

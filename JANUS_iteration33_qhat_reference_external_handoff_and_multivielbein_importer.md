# JANUS Iteration 33 — qhat-primary zero-gradient low-k reference branch, strict external handoff, and multivielbein Hamiltonian importer

**Project:** JANUS  
**Iteration:** 33  
**Date:** 2026-06-03  
**Status:** Completed checkpoint with one closed reference slice, an honest activated-branch blocker, and a formal tree-level Hamiltonian importer

---

## Executive conclusions

Iteration 33 makes progress by closing one controlled slice and refusing to confuse it with the full activated theory.

1. The qhat-primary architecture now has a closed aligned zero-gradient low-k reference branch. Its kinetic, gradient and mass matrices are explicit, its dispersion relation is scanned across the recovered FLRW fixture, and every exported row is non-tachyonic.
2. This reference branch is not the environmentally activated JANUS optical theory. Nonzero Xi and pi backgrounds, matter-dependent screening, metric lapse/shift reduction and the full aether constraint chain remain open.
3. AeST Hamiltonian work is retained as an architectural benchmark: it demonstrates how a universal matter metric, scalar and unit-timelike vector theory can be reduced nonperturbatively using Dirac-Bergman constraints. Its degree count must not be copied into JANUS unchanged because JANUS has a distinct Xi-pi sector.
4. The artifact runtime still cannot resolve the official MAST host. The v11 Pan-STARRS runner, DNS preflight and strict metadata-backed profile handoff are packaged with zero fabricated values.
5. The path-trigravity branch now has a formal tree-level Hamiltonian importer. The graph incidence matrix has rank two, the exact cosmological branch keeps both edge denominators positive, and the relative-shift stiffnesses remain positive.
6. The importer is not the final Hamiltonian reduction. The explicit primary-secondary constraints and their Poisson-bracket matrix still have to be derived on the cosmological branch before physical helicity-0 matrices can be published.

---

# Part I — Closed qhat-primary low-k reference branch

## 1. Declared reference slice

Use the qhat-primary visible-frame action slice:

\[
S_{ref}
=
\int d^4x\sqrt{-\widehat q}
\left[
\frac{M_P^2}2R[\widehat q]
-
\frac12(\widehat\nabla\Xi)^2
-
\frac{\alpha}2(\widehat\nabla\pi)^2
+
\lambda\widehat\nabla_\mu\Xi\widehat\nabla^\mu\pi
-
\frac12m_\Xi^2\Xi^2
-
\frac12m_\pi^2\pi^2
+
\mathcal L_{EA}[\widehat q,U]
\right].
\]

Audit the aligned FLRW zero-gradient branch:

\[
\overline{\nabla\Xi}=0,
\qquad
\overline{\nabla\pi}=0.
\]

Use the canonically normalized reference variables:

\[
z=
(\delta\Xi,\delta\pi,u_c)^T,
\qquad
u_c=
\sqrt{c_{14}}\frac{k}a u_A.
\]

## 2. Explicit matrices

The declared reference matrices are:

\[
K_{ref}
=
\begin{pmatrix}
1 & -\lambda & 0\\
-\lambda & \alpha & 0\\
0 & 0 & 1
\end{pmatrix},
\]

\[
G_{ref}
=
\begin{pmatrix}
1 & -\lambda & 0\\
-\lambda & \alpha & 0\\
0 & 0 & c_{123}/c_{14}
\end{pmatrix}.
\]

The mass matrix is:

\[
M_{ref}^2
=
\operatorname{diag}
\left(
m_\Xi^2,
m_\pi^2,
m_A^2
\right).
\]

Use:

```text
alpha                = 0.8405
lambda               = 0.82
alpha-lambda^2       = 0.16810000000000014
c14                  = 1e-08
c123                 = 0.001
c_u,frozen^2         = 100000.0
Xi diagnostic range  = 100.0 Mpc
mXi/H0               = 42.827493999999994
mpi/H0               = 0.0
mA/H0                = 0.0
```

The scan contains:

```text
rows                       = 65043
tachyon-free rows          = 65043
kinetic-positive rows      = 65043
gradient-positive rows     = 65043
minimum omega^2/H0^2       = 2.478600436007e-09
```

This is a closed low-k reference branch.

## 3. Boundary of the result

The environmentally activated optical branch remains separate.

Still required:

- nonzero Xi and pi background evolution;
- metric lapse and shift elimination on that activated branch;
- the unit-aether constraint chain;
- matter-dependent screening;
- full low-k mass matrix;
- curved-background transport;
- neutron-star, pulsar and horizon audits;
- radiative closure.

## 4. Hamiltonian roadmap

The package exports:

```text
JANUS_iteration33_qhat_primary_adm_constraint_registry.json
JANUS_iteration33_qhat_primary_compact_object_adapter_contract.json
```

AeST Hamiltonian work is used as a workflow benchmark, not as an identity claim. The AeST action has its own full nonperturbative constraint analysis and reported physical degree count. JANUS must repeat that work for its distinct Xi-pi action.

---

# Part II — External profile handoff

## 5. Runtime result

The official Pan-STARRS DR2 stack metadata and count endpoints were attempted.

```text
metadata failure class   = dns
resolved diagnostic hosts = 0
live metadata rows       = 0
live catalogue counts    = 0
fabricated counts        = 0
filter freeze status     = blocked
measured profile emitted = false
```

Generated:

```text
janus_iteration33_network_preflight.py
janus_iteration33_panstarrs_external_runner_v11.py
janus_iteration33_metadata_filter_freezer_v4.py
janus_iteration33_networked_density_profile_pipeline_v8.py
```

The profile remains a number-density observable only.

---

# Part III — Formal tree-level Hamiltonian importer

## 6. Path graph

For:

\[
g_+
\longleftrightarrow
g_0
\longleftrightarrow
g_-,
\]

use the incidence matrix:

\[
B=
\begin{pmatrix}
1 & -1 & 0\\
0 & 1 & -1
\end{pmatrix}.
\]

Its rank is:

\[
\operatorname{rank}B
=
2.
\]

The two edges are independent.

## 7. Constraint skeleton

Register the abstract edge-chain ordering:

\[
(P_L,P_R,S_L,S_R).
\]

The independent second-class skeleton is:

\[
\Omega_{edge}
=
\begin{pmatrix}
0 & 0 & 1 & 0\\
0 & 0 & 0 & 1\\
-1 & 0 & 0 & 0\\
0 & -1 & 0 & 0
\end{pmatrix}.
\]

Its rank is:

\[
4.
\]

This is an algebraic importer skeleton, not the true cosmological Poisson-bracket matrix.

## 8. Exact-branch edge audit

The recovered exact branch contains:

```text
rows                          = 803
all edge denominators > 0     = True
all edge stiffnesses > 0      = True
minimum edge stiffness        = 1.023959088671e-54
```

The early-time edge scale remains extremely soft. That is a strong-coupling warning.

## 9. Hamiltonian boundary

The underlying tree architecture remains admissible as a ghost-free candidate, but the cosmological Hamiltonian reduction is not yet complete.

Still required:

- lapse-linear variables;
- edgewise shift redefinitions;
- the preserved diagonal shift equation;
- explicit primary constraints;
- time-preservation equations;
- explicit secondary constraints;
- the true Poisson-bracket matrix;
- phase-space reduction to two helicity-0 scalars;
- only then physical \(K_{red}\), \(G_{red}\), and \(c_s^2\).

---

## Updated ranking after Iteration 33

1. **Universal visible-metric qhat-primary fold-odd optical completion with coupled Xi-pi screening and explicit Einstein-aether benchmark.** A closed zero-gradient low-k reference branch now exists. The activated environmental and compact-object reductions remain open.
2. **Hybrid heavy-even / k-mouflage-odd paired scalar with independent optical-slip sector.**
3. **cT=1 DHOST or broader luminal scalar-tensor optical completion.**
4. **Exact-background path trigravity.** A formal tree-level Hamiltonian importer is registered and both cosmological edge denominators remain nonzero. The explicit primary-secondary cosmological reduction remains open.
5. **Khronometric optical completion as benchmark family.**
6. **Photon-only algebraic slip.** Rejected unless embedded in a universal physical metric.

---

## Next queued task

**Iteration 34 — Activated qhat-primary ADM reduction, explicit multivielbein primary constraints, and external control execution**

### Workstream A
Turn on the environmental Xi and pi backgrounds in qhat-primary variables. Derive the activated ADM lapse, shift and aether-constraint blocks. Export the background-dependent scalar kinetic, gradient and mass matrices only where the constraint chain is explicit.

### Workstream B
Execute the Pan-STARRS v11 package on a networked machine. Freeze live metadata-backed filters, join dust, Gaia and Legacy controls, run nulls and emit the first measured number-density residual profile without calling it lensing.

### Workstream C
Write the path-trigravity Hamiltonian in lapse-linear variables. Derive the two primary constraints on the cosmological branch, preserve them in time, generate the secondary constraints and evaluate their Poisson-bracket rank before extracting the two helicity-0 scalar modes.

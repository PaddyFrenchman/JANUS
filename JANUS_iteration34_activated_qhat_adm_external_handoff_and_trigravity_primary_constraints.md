# JANUS Iteration 34 — Activated qhat-primary principal fixture, strict external control handoff, and explicit trigravity minisuperspace primary constraints

**Project:** JANUS  
**Iteration:** 34  
**Date:** 2026-06-03  
**Status:** Completed checkpoint with an activated fixed-metric scalar fixture, a stricter external-control bundle, and explicit lapse-linear trigravity minisuperspace primaries

---

## Executive conclusions

Iteration 34 closes another layer while keeping the real gates visible.

1. The qhat-primary branch now has an activated fixed-metric principal fixture. The odd k-mouflage background follows the retained shift-current scaling, the even cubic-Horndeski channel receives an explicit smooth coefficient fixture, and the resulting scalar principal matrices remain positive throughout the exported scan.
2. This is not the final activated FLRW stability result. The qhat lapse, shift, unit-aether constraint chain and Horndeski metric braiding remain outside the fixed-metric fixture and are explicitly locked behind the ADM gate.
3. The external profile branch gains a DNS preflight, a v12 Pan-STARRS runner and a tile-level controls template. The artifact runtime still resolves none of the official MAST hosts, so no live profile is emitted and no catalogue value is fabricated.
4. The trigravity branch now has explicit lapse-linear minisuperspace primary constraints:
   C_plus, C_0 and C_minus.
5. Their adjacent Poisson brackets define two explicit candidate secondaries:
   S_left={C_plus,C_0} and S_right={C_0,C_minus}.
6. On the recovered Bianchi branch, these candidate secondaries vanish kinematically. In the controlled fixture, their preservation matrix has rank two across the complete scan, leaving one common lapse direction.
7. This is an architectural advance, not the full ghost-elimination proof. The inhomogeneous Hamiltonian, exact canonical normalization dictionary, shift redefinitions and true field-theory Poisson matrix remain mandatory before any physical trigravity K_red, G_red or c_s2 map is allowed.

---

# Part I — Activated qhat-primary fixed-metric fixture

## 1. Odd k-mouflage background

Retain:

\[
a^3(y_\Xi+3y_\Xi^5)
=
\text{constant},
\qquad
y_\Xi(a=1)
=
0.00184784.
\]

Then:

\[
K_\Xi
=
1+3y_\Xi^4,
\qquad
Z_\Xi
=
1+15y_\Xi^4.
\]

## 2. Even cubic-Horndeski coefficient fixture

For the declared cubic convention:

\[
\mathcal L_\pi
=
-\frac{\alpha}2(\nabla\pi)^2
-
\frac{(\nabla\pi)^2\Box\pi}{2\Lambda_3^3},
\]

define:

\[
b_\pi
=
\frac{H\dot{\bar\pi}}{\Lambda_3^3},
\qquad
d_\pi
=
\frac{\ddot{\bar\pi}}{\Lambda_3^3}.
\]

Use the declared smooth fixture:

\[
b_\pi(a)
=
-\frac{0.01}{1+a^3},
\]

\[
d_\pi
=
\frac{db_\pi}{dN}
-
b_\pi\frac{d\ln H}{dN}.
\]

This is a coefficient fixture, not a solved cosmological background.

The fixed-metric principal coefficients are:

\[
Q_\pi
=
\alpha-6b_\pi,
\]

\[
C_\pi
=
\alpha-2(d_\pi+2b_\pi).
\]

## 3. Activated scalar gate

The scalar principal blocks are:

\[
K_{\Xi\pi}
=
\begin{pmatrix}
Z_\Xi & -\lambda\\
-\lambda & Q_\pi
\end{pmatrix},
\]

\[
G_{\Xi\pi}
=
\begin{pmatrix}
K_\Xi & -\lambda\\
-\lambda & C_\pi
\end{pmatrix}.
\]

The aligned frozen-metric aether scalar is appended canonically with gradient coefficient:

\[
c_u^2
=
\frac{c_{123}}{c_{14}}
=
100000.0.
\]

Generated:

```text
background fixture rows             = 803
activated principal scan rows       = 65043
passing rows                        = 65043
minimum det K_scalar                = 1.681074036746e-01
minimum det G_scalar                = 1.662434028947e-01
minimum K_scalar eigenvalue         = 9.638510062064e-02
minimum G_scalar eigenvalue         = 9.536236515863e-02
minimum omega^2/H0^2                = 2.478600436007e-09
```

## 4. Locked ADM gate

The fixed-metric fixture does not include:

- qhat lapse and shift elimination;
- the unit-aether constraint chain;
- cubic-Horndeski metric braiding;
- a solved activated pi background;
- the activated reduced mass matrix.

The package therefore exports the contract:

```text
JANUS_iteration34_qhat_primary_activated_adm_contract.json
```

and refuses an activated cosmological certificate.

---

# Part II — Strict external control execution

## 5. Runtime result

The artifact runtime tested:

```text
catalogs.mast.stsci.edu
ps1images.stsci.edu
mastweb.stsci.edu
```

Result:

```text
resolved official hosts     = 0
metadata failure class      = dns
live metadata rows          = 0
live catalogue counts       = 0
fabricated catalogue values = 0
filter freeze status        = blocked
measured profile emitted    = false
```

Generated:

```text
janus_iteration34_network_preflight.py
janus_iteration34_panstarrs_external_runner_v12.py
janus_iteration34_metadata_filter_freezer_v5.py
janus_iteration34_external_controls_template_builder.py
janus_iteration34_networked_density_profile_pipeline_v9.py
JANUS_iteration34_external_controls_template.csv
```

The output remains a number-density residual only.

---

# Part III — Explicit trigravity minisuperspace primaries

## 6. Lapse-linear Hamiltonian

Use the flat minisuperspace Hamiltonian:

\[
H
=
N_+ C_+
+
N_0 C_0
+
N_- C_-.
\]

The explicit lapse coefficients are:

\[
C_+
=
-\frac{p_+^2}{12M_+^2a_+}
+
\rho a_+^3
+
3m^2\beta_La_+^2a_0,
\]

\[
C_0
=
-\frac{p_0^2}{12M_0^2a_0}
+
m^2\beta_La_+^3
+
3m^2\beta_Ra_0^2a_-,
\]

\[
C_-
=
-\frac{p_-^2}{12M_-^2a_-}
+
m^2\beta_Ra_0^3.
\]

These are explicit minisuperspace primary lapse constraints.

## 7. Candidate secondary constraints

The adjacent Poisson brackets give:

\[
S_L
=
\{C_+,C_0\},
\]

\[
S_R
=
\{C_0,C_-\}.
\]

Their exact symbolic forms are exported in:

```text
JANUS_iteration34_trigravity_minisuperspace_primary_secondary_symbolic.json
```

On the recovered Bianchi branch, both vanish kinematically because the adjacent metrics satisfy the matched expansion relation:

\[
a_LH_L
=
a_RH_R.
\]

## 8. Candidate-secondary preservation scan

Under the declared controlled dictionary fixture:

```text
Mplus^2   = 1
M0^2      = 1
Mminus^2  = 4/9
m^2/H0^2  = 0.921185843429
beta_L    = 1.5
beta_R    = 1
```

the preservation scan gives:

```text
rows                                   = 803
rank-two preservation rows             = 803
minimum scaled singular value          = 1.073568221334e-06
maximum scaled condition number        = 9.314731752750e+05
maximum |S_left| residual              = 1.238042971959e-11
maximum |S_right| residual             = 4.641717323476e-12
```

The rank-two preservation matrix leaves one common lapse direction, as expected for the minisuperspace gauge orbit.

## 9. Canonical normalization audit

The plus-metric constraint reconstructs:

\[
m^2/H_0^2
\approx
0.921185843429.
\]

The result is almost constant across the branch.

The minimal minus-metric closure also reconstructs an almost constant:

\[
M_-^2
\approx
0.444444444443.
\]

The minimal middle-metric closure drifts:

```text
M0^2 minimum = 0.724963282128
M0^2 maximum = 0.999999999982
```

Therefore the recovered reduced background equations do not by themselves encode the complete canonical normalization dictionary required for an on-shell field-theory proof.

## 10. Trigravity boundary

Iteration 34 does not publish:

\[
K_{red},
\qquad
G_{red},
\qquad
c_s^2.
\]

Still required:

- the original full canonical dictionary;
- the inhomogeneous lapse-linear Hamiltonian;
- edgewise shift redefinitions;
- field-theory primary and secondary constraints;
- the true Poisson-bracket matrix;
- phase-space reduction to exactly two helicity-0 modes.

---

## Updated ranking after Iteration 34

1. **Universal visible-metric qhat-primary fold-odd optical completion with coupled Xi-pi screening and explicit Einstein-aether benchmark.** The activated fixed-metric principal fixture is healthy, but the full activated ADM reduction remains open.
2. **Hybrid heavy-even / k-mouflage-odd paired scalar with independent optical-slip sector.**
3. **cT=1 DHOST or broader luminal scalar-tensor optical completion.**
4. **Exact-background path trigravity.** Explicit minisuperspace primary constraints and candidate secondaries are now derived. The inhomogeneous Hamiltonian proof and physical helicity-0 reduction remain open.
5. **Khronometric optical completion as benchmark family.**
6. **Photon-only algebraic slip.** Rejected unless embedded in a universal physical metric.

---

## Next queued task

**Iteration 35 — Activated qhat-primary constraint elimination, canonical dictionary recovery, and inhomogeneous multivielbein secondary importer**

### Workstream A
Derive the activated qhat-primary lapse, shift and unit-aether constraint matrices including cubic-Horndeski metric braiding. Replace the declared pi fixture with a solved background current. Export reduced scalar, vector and mass matrices only after rank-aware elimination.

### Workstream B
Execute the Pan-STARRS v12 package on a networked machine, populate the control template, run rotated and random-centre nulls and emit the first measured number-density residual profile without calling it lensing.

### Workstream C
Recover the original path-trigravity canonical normalization dictionary. Lift the minisuperspace candidate secondaries into the inhomogeneous lapse-linear Hamiltonian, implement edgewise shift redefinitions and evaluate the true Poisson-bracket matrix before extracting the two helicity-0 modes.

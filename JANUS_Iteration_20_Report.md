# JANUS Iteration 20 — Fold-parity audit, environmental optical slip, Pan-STARRS retry bundle, and FLRW sensitivity envelope

**Project:** JANUS  
**Iteration:** 20  
**Status:** Completed parity audit and controlled principal-block reduction; live catalogue ingestion remains network-blocked  
**Date:** 2026-05-31  

---

## 1. Executive result

Iteration 20 corrects one architectural flaw, sharpens one mathematical branch, and refuses two false victories.

### Result A — The Iteration 19 soft-slip action is not fold-symmetric as written

Iteration 19 retained:

\[
\lambda
h^{\mu\nu}
\nabla_\mu\Xi
\nabla_\nu\pi
\]

and:

\[
\frac{\sigma M_{\rm P}}{2}
\pi\mathcal R_A.
\]

Under exact fold exchange:

\[
\Xi\mapsto-\Xi,
\]

while:

\[
q_{\mu\nu},
\qquad
A_\mu,
\qquad
\mathcal R_A
\]

remain even.

The mixed-gradient operator requires:

\[
\pi\mapsto-\pi.
\]

The bare curvature-slip operator requires:

\[
\pi\mapsto+\pi.
\]

No fixed parity for:

\[
\pi
\]

can satisfy both requirements.

Therefore:

\[
\boxed{
S_{19}
\text{ is not a faithful Level-I fold-symmetric completion as written.}
}
\]

It remains a useful Level-II visible-frame EFT if explicit fold breaking or an odd spurion is declared.

### Result B — A parity-preserving completion exists, but its optical enhancement is environmental

Introduce an odd slip field:

\[
\pi_o\mapsto-\pi_o.
\]

Replace the bare optical operator with:

\[
\boxed{
S_{\rm optical}^{(20)}
=
\int d^4x\sqrt{-q}
\,
\frac{\sigma M_{\rm P}}{2f_\Xi}
\Xi\pi_o\mathcal R_A.
}
\]

This operator is fold-even.

Around a background:

\[
\bar\Xi,
\]

it induces:

\[
\boxed{
\sigma_{\rm eff}
=
\sigma
\frac{\bar\Xi}{f_\Xi}.
}
\]

The optical enhancement vanishes on an exactly symmetric background:

\[
\bar\Xi=0.
\]

A faithful JANUS optical sector therefore becomes environmental.

### Result C — Pan-STARRS live counts remain blocked by runtime DNS

The official MAST documentation confirms that DR2 stack searches use:

\[
/panstarrs/dr2/stack
\]

and that counts are obtained by appending:

\[
/count.
\]

Iteration 20 probes the live endpoint directly.

The artifact runtime still cannot resolve:

\[
\texttt{catalogs.mast.stsci.edu}.
\]

No raw counts have been fabricated.

A checkpoint downloader and retry manifest are generated for execution in a network-enabled environment.

### Result D — The trigravity proxy becomes less trustworthy once omitted FLRW terms are acknowledged

Iteration 20 introduces gauge-invariant scalar building blocks and a declared sensitivity envelope for the omitted Hubble-dependent terms.

The sensitivity envelope is not a physical completion.

It quantifies how much of the Iteration 19 proxy result is robust against plausible omitted-FLRW corrections.

At envelope scales from:

\[
0.1
\]

to:

\[
1.0,
\]

only approximately:

\[
16\%\text{ to }24\%
\]

of valid proxy points remain robustly healthy.

This is not a no-go theorem.

It is a warning flare.

---

# Part I — Fold-parity audit

## 2. Iteration 19 operator pair

The Iteration 19 action used:

\[
\boxed{
\lambda
h^{\mu\nu}
\nabla_\mu\Xi
\nabla_\nu\pi
+
\frac{\sigma M_{\rm P}}{2}
\pi\mathcal R_A.
}
\]

The fold exchange is:

\[
\mathfrak F:
\quad
\Xi\mapsto-\Xi.
\]

The shared geometric fields are even:

\[
q_{\mu\nu}
\mapsto
q_{\mu\nu},
\]

\[
A_\mu
\mapsto
A_\mu,
\]

\[
\mathcal R_A
\mapsto
\mathcal R_A.
\]

---

## 3. Parity obstruction theorem

For constant:

\[
\lambda,
\qquad
\sigma,
\]

the gradient mixing:

\[
h^{\mu\nu}
\nabla_\mu\Xi
\nabla_\nu\pi
\]

is fold-even only if:

\[
\pi
\]

is odd.

The curvature coupling:

\[
\pi\mathcal R_A
\]

is fold-even only if:

\[
\pi
\]

is even.

Hence:

\[
\boxed{
\lambda\sigma\neq0
\quad\Longrightarrow\quad
\text{no fixed fold parity for }\pi
\text{ makes both operators invariant.}
}
\]

### Result 20.1

The Iteration 19 operator pair is a Level-II visible-frame extension unless it is equipped with:

1. explicit fold breaking;
2. an odd spurion;
3. a replacement optical operator.

---

## 4. Parity-preserving replacement

Introduce:

\[
\pi_o
\mapsto
-\pi_o.
\]

Retain the gradient mixing:

\[
\boxed{
\lambda
h^{\mu\nu}
\nabla_\mu\Xi
\nabla_\nu\pi_o.
}
\]

Replace the optical term by:

\[
\boxed{
\frac{\sigma M_{\rm P}}{2f_\Xi}
\Xi
\pi_o
\mathcal R_A.
}
\]

Since:

\[
\Xi\pi_o
\]

is fold-even, the replacement is invariant.

### Background reduction

Write:

\[
\Xi
=
\bar\Xi
+
\delta\Xi.
\]

At quadratic order around a background with:

\[
\bar\Xi\neq0,
\]

the optical coupling contains:

\[
\boxed{
\frac{\sigma_{\rm eff}M_{\rm P}}{2}
\pi_o
\delta\mathcal R_A,
}
\]

where:

\[
\boxed{
\sigma_{\rm eff}
=
\sigma
\frac{\bar\Xi}{f_\Xi}.
}
\]

### Result 20.2

The faithful optical enhancement is environmental.

If the folds are exactly balanced:

\[
\bar\Xi=0,
\]

then:

\[
\sigma_{\rm eff}=0,
\]

and the enhanced slip disappears.

---

# Part II — Principal scalar Hamiltonian and Minkowski spectrum

## 5. Declared two-scalar principal block

Retain:

\[
\mathbf u
=
\begin{pmatrix}
\Xi\\
\pi_o
\end{pmatrix}.
\]

The quadratic principal action is:

\[
\boxed{
S_u^{(2)}
=
\frac12
\int d^4x\,a^3
\left[
\dot{\mathbf u}^T\dot{\mathbf u}
-
\frac{
\partial_i\mathbf u^TG\partial_i\mathbf u
}{a^2}
-
\mathbf u^TM^2\mathbf u
\right].
}
\]

Use:

\[
\boxed{
G
=
\begin{pmatrix}
1&-\lambda\\
-\lambda&\alpha
\end{pmatrix},
}
\]

and:

\[
\boxed{
M^2
=
\begin{pmatrix}
m_\Xi^2&0\\
0&m_\pi^2
\end{pmatrix}.
}
\]

The canonical momenta are:

\[
P_\Xi
=
\dot\Xi,
\]

\[
P_\pi
=
\dot\pi_o.
\]

The Hamiltonian density is:

\[
\boxed{
\mathcal H_u^{(2)}
=
\frac12
\mathbf P^T\mathbf P
+
\frac12
\frac{
\partial_i\mathbf u^TG\partial_i\mathbf u
}{a^2}
+
\frac12
\mathbf u^TM^2\mathbf u.
}
\]

---

## 6. Principal stability conditions

The declared scalar block is positive if:

\[
\boxed{
\alpha>0,
}
\]

\[
\boxed{
\alpha-\lambda^2>0,
}
\]

\[
\boxed{
m_\Xi^2\ge0,
\qquad
m_\pi^2\ge0.
}
\]

This proves positivity of the two-scalar principal block.

It does not replace the nonlinear Hamiltonian analysis of the full metric-aether theory.

---

## 7. Exact Minkowski spectrum

For physical wavenumber:

\[
p,
\]

the frequency eigenvalues are:

\[
\boxed{
\begin{aligned}
\omega_\pm^2(p)
=
\frac12
\Bigg[
&
(1+\alpha)p^2
+
m_\Xi^2
+
m_\pi^2
\\
&
\pm
\sqrt{
\left[
(1-\alpha)p^2
+
m_\Xi^2
-
m_\pi^2
\right]^2
+
4\lambda^2p^4
}
\Bigg].
\end{aligned}
}
\]

The static response is:

\[
\boxed{
\frac{\pi_o}{\Xi}
=
\frac{
\lambda p^2
}{
\alpha p^2+m_\pi^2
}.
}
\]

The Weyl ratio is:

\[
\boxed{
R_A(p)
=
1+
\frac{
\sigma_{\rm eff}
\lambda p^2
}{
2(\alpha p^2+m_\pi^2)
}.
}
\]

![Parity-preserving Minkowski spectrum](./JANUS_iteration20_minkowski_dispersion.png)

![Environmental optical activation](./JANUS_iteration20_environmental_slip_activation.png)

---

## 8. Environmental benchmark table

Use:

\[
m_\Xi^2
=
10^{-4}H_0^2,
\]

\[
m_\pi^2
=
H_0^2.
\]

At an 80% margin below the gradient-positivity ceiling:

| $\sigma_{\rm eff}$ | $\bar\Xi/f_\Xi$ for $\sigma=1$ | $\alpha$ | $\lambda$ | $g_{\min}$ | $p_{\rm act}/H_0$ | NDA indicator |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 0.0005 | 0.02 | 9.9960012e-05 | 44.72136 | 0.0253303 |
| 10 | 10 | 0.05 | 0.2 | 0.0096117968 | 4.472136 | 0.0253303 |
| 41 | 41 | 0.8405 | 0.82 | 0.09638104 | 1.0907649 | 0.0253303 |

### Interpretation

With:

\[
\sigma=1,
\]

reaching:

\[
\sigma_{\rm eff}=41
\]

requires:

\[
\frac{\bar\Xi}{f_\Xi}
=
41.
\]

The burden has moved into the environmental background.

A large ultraviolet coefficient:

\[
\sigma
\]

could lower the required background ratio, but it would itself require radiative and strong-coupling scrutiny.

---

# Part III — FLRW principal block

## 9. FLRW equations

For:

\[
\mathbf u
=
(\Xi,\pi_o)^T,
\]

the principal FLRW equations are:

\[
\boxed{
\ddot{\mathbf u}
+
3H
\dot{\mathbf u}
+
\left[
\frac{k^2}{a^2}
G
+
M^2
\right]
\mathbf u
=
\mathbf S.
}
\]

The physical wavenumber is:

\[
p
=
\frac{k}{a}.
\]

The instantaneous eigenfrequencies are the Minkowski expressions evaluated at:

\[
p=k/a.
\]

Iteration 20 scans the moderate benchmark:

\[
\sigma_{\rm eff}=10,
\]

on the exact Iteration 14 background.

### Scope

This is a principal-block FLRW audit.

It does not include the complete coupled metric-aether scalar Hessian.

![Illustrative FLRW adiabatic margin](./JANUS_iteration20_flrw_adiabatic_margin.png)

---

## 10. Radiative counterterm ledger

A symmetry-compatible counterterm basis up to four derivatives includes:

\[
(\nabla\Xi)^2,
\]

\[
(A^\mu\nabla_\mu\pi_o)^2,
\]

\[
h^{\mu\nu}
\nabla_\mu\pi_o
\nabla_\nu\pi_o,
\]

\[
h^{\mu\nu}
\nabla_\mu\Xi
\nabla_\nu\pi_o,
\]

\[
\Xi^2,
\qquad
\pi_o^2,
\]

\[
\frac{\Xi\pi_o}{f_\Xi}
\mathcal R_A,
\]

\[
\mathcal R_A^2,
\]

\[
(\nabla_\mu A^\mu)^2,
\]

\[
a_\mu a^\mu,
\]

\[
K_{\mu\nu}K^{\mu\nu},
\]

\[
K^2.
\]

### Result 20.3

The parity-preserving completion is a workable EFT branch.

It is not radiatively closed until the full counterterm basis is audited and power counted.

---

## 11. Preferred-frame and binary-pulsar boundary

The new optical EFT uses a preferred foliation.

However, Iteration 20 does **not** assign quantitative preferred-frame parameters because the core aether kinetic sector remains undeclared.

A numerical map to:

\[
\alpha_1^{\rm PPN},
\qquad
\alpha_2^{\rm PPN},
\]

and compact-object sensitivities requires explicit aether coefficients.

### Result 20.4

The preferred-frame audit is not numerically identifiable from the optical operator alone.

The next action must declare the core khronometric or AeST coefficients before applying Solar-System and pulsar bounds.

---

# Part IV — Pan-STARRS live ingestion retry

## 12. Official API route

The official MAST Pan-STARRS documentation states that:

- DR2 stack-object searches use:
  \[
  /panstarrs/dr2/stack;
  \]
- count queries append:
  \[
  /count;
  \]
- metadata queries append:
  \[
  /metadata;
  \]
- RA, Dec, and radius cone searches are supported.

Iteration 20 retains the:

\[
469
\]

tile manifest from Iteration 19.

---

## 13. Live probe result

The live probe tested:

\[
4
\]

representative count URLs.

Each failed before HTTP negotiation because the runtime could not resolve:

\[
\texttt{catalogs.mast.stsci.edu}.
\]

The error was:

\[
\boxed{
\texttt{Temporary failure in name resolution}.
}
\]

### Result 20.5

Live Pan-STARRS ingestion remains blocked by the artifact runtime network.

No counts were invented.

Generated files:

- `JANUS_iteration20_panstarrs_live_probe.json`
- `JANUS_iteration20_panstarrs_retry_manifest.csv`
- `JANUS_iteration20_panstarrs_calibration_plan.json`
- `janus_iteration20_panstarrs_checkpoint_downloader.py`

---

## 14. Checkpoint downloader

The new downloader:

- resumes pending or failed tiles;
- writes a checkpoint after each tile;
- stores raw payloads;
- stores raw counts;
- preserves errors;
- supports a tile limit for test runs;
- never substitutes synthetic counts.

This is ready for a network-enabled execution environment.

---

# Part V — Gauge-invariant trigravity reduction scaffold

## 15. Scalar gauge transformations

For each metric:

\[
i
\in
\{+,0,-\},
\]

retain:

\[
A_i,
\qquad
B_i,
\qquad
\psi_i,
\qquad
E_i.
\]

Use:

\[
\boxed{
\begin{aligned}
ds_i^2
=
&
-
N_i^2
(1+2A_i)
dt^2
+
2N_i a_i
\partial_jB_i
dt\,dx^j
\\
&
+
a_i^2
\left[
(1+2\psi_i)
\delta_{jk}
+
2\partial_j\partial_kE_i
\right]
dx^jdx^k.
\end{aligned}
}
\]

Under diagonal scalar diffeomorphisms:

\[
t
\mapsto
t+T,
\]

\[
x^i
\mapsto
x^i+\partial^iL,
\]

use:

\[
A_i
\mapsto
A_i
-
\dot T
-
\frac{\dot N_i}{N_i}
T,
\]

\[
B_i
\mapsto
B_i
+
\frac{N_i}{a_i}
T
-
\frac{a_i}{N_i}
\dot L,
\]

\[
\psi_i
\mapsto
\psi_i
-
\frac{\dot a_i}{a_i}
T,
\]

\[
E_i
\mapsto
E_i
-
L.
\]

---

## 16. Gauge-invariant variables

Define:

\[
\boxed{
X_i
=
\frac{a_i}{N_i}
B_i
-
\frac{a_i^2}{N_i^2}
\dot E_i.
}
\]

Then:

\[
X_i
\mapsto
X_i+T.
\]

Define Bardeen-like potentials:

\[
\boxed{
\Phi_i
=
A_i
+
\dot X_i
+
\frac{\dot N_i}{N_i}
X_i,
}
\]

\[
\boxed{
\Psi_i
=
\psi_i
+
\frac{\dot a_i}{a_i}
X_i.
}
\]

Define relative edge variables:

\[
\boxed{
\Delta X_{ij}
=
X_i-X_j,
}
\]

\[
\boxed{
\Delta E_{ij}
=
E_i-E_j.
}
\]

These are diagonal-gauge invariant.

The exact Iteration 19 boost elimination supplies the relative-shift stiffness.

### Result 20.6

The next FLRW engine now has an explicit gauge-invariant variable basis.

---

## 17. Omitted-FLRW sensitivity envelope

Iteration 19 produced an adiabatic subhorizon proxy.

It omitted:

- Hubble-dependent terms;
- matter perturbations;
- time derivatives of the constraint maps;
- the complete Lorentz sector;
- a full gauge-invariant reduction.

Iteration 20 does not invent the missing coefficients.

Instead, it defines a robustness envelope:

\[
\boxed{
u_H
=
\frac{H^2}{H^2+k^2}.
}
\]

For each proxy diagnostic:

\[
D,
\]

the declared uncertainty scale is:

\[
\boxed{
\Delta D
=
c
u_H
\left(
|D|
+
D_{\rm floor}
\right).
}
\]

This is a sensitivity test.

It is not a physical completion.

---

## 18. Sensitivity results

| Envelope scale | Valid proxy points | Robust healthy | Robust unhealthy | Indeterminate |
|---:|---:|---:|---:|---:|
| 0.10 | 5856 | 0.239754 | 0.421107 | 0.339139 |
| 0.30 | 5856 | 0.195867 | 0.421107 | 0.383026 |
| 1.00 | 5856 | 0.158641 | 0.371243 | 0.470116 |

### Interpretation

At a mild envelope:

\[
c=0.10,
\]

only:

\[
23.98\%
\]

of valid proxy points remain robustly healthy.

At:

\[
c=1,
\]

only:

\[
15.86\%
\]

remain robustly healthy.

The indeterminate region grows as omitted-FLRW sensitivity is admitted.

![Trigravity omitted-FLRW sensitivity](./JANUS_iteration20_trigravity_hubble_sensitivity.png)

![Present-epoch trigravity envelope](./JANUS_iteration20_trigravity_present_epoch_envelope.png)

### Result 20.7

The Iteration 19 adiabatic proxy is useful as a warning map.

It is not strong enough to support a scalar-stability claim.

---

# Part VI — Updated verdict

## 19. What Iteration 20 resolves

Iteration 20 establishes:

1. a parity obstruction in the bare Iteration 19 soft-slip operator pair;
2. a parity-preserving replacement:
   \[
   \Xi\pi_o\mathcal R_A/f_\Xi;
   \]
3. environmental optical activation:
   \[
   \sigma_{\rm eff}
   =
   \sigma\bar\Xi/f_\Xi;
   \]
4. the exact two-scalar Minkowski spectrum;
5. principal-block Hamiltonian positivity conditions;
6. an illustrative FLRW principal scan;
7. a radiative counterterm ledger;
8. a precise preferred-frame identifiability boundary;
9. a live MAST endpoint retry with an honest DNS-blocked result;
10. a checkpoint Pan-STARRS downloader;
11. a gauge-invariant trigravity scalar basis;
12. a sensitivity envelope showing that the previous proxy is fragile under omitted-FLRW terms.

---

## 20. What remains unresolved

### Optical EFT

Still missing:

- a full nonlinear Hamiltonian and degeneracy audit;
- a declared core aether kinetic sector;
- quantitative:
  \[
  \alpha_1^{\rm PPN},
  \qquad
  \alpha_2^{\rm PPN};
  \]
- compact-object sensitivities;
- binary-pulsar constraints;
- a radiative-stability calculation;
- a strong-coupling scale beyond NDA indicators;
- a cosmological solution for:
  \[
  \bar\Xi(t).
  \]

### Survey ingestion

Still missing:

- network-enabled execution of the Pan-STARRS downloader;
- raw tile counts;
- star-galaxy calibration;
- extinction, depth, seeing, and completeness corrections;
- external photometric-redshift crossmatch;
- radial number-count profile;
- random-centre likelihood;
- shear-catalog overlap.

### Trigravity

Still missing:

- exact Hubble-dependent Einstein-Hilbert blocks;
- matter perturbations;
- full edge Lorentz sector;
- exact constraint elimination;
-:
  \[
  K_{\rm red}(N,k);
  \]
-:
  \[
  G_{\rm red}(N,k);
  \]
-:
  \[
  c_s^2(N,k).
  \]

---

## 21. Updated ranking

| Rank | Route | Verdict |
|---:|---|---|
| 1 | Parity-preserving visible-frame fold-odd completion with environmental soft-slip operator | strongest faithful or near-faithful optical route; enhancement requires nonzero background fold asymmetry |
| 2 | Hybrid heavy-even / k-mouflage-odd paired scalar | strongest implementable reciprocal scalar prototype |
| 3 | Exact-background path trigravity with boost-eliminated shift proxy and gauge-invariant FLRW scaffold | warning map strengthened; exact stability verdict open |
| 4 | Iteration 19 bare soft-slip action | demoted to Level-II visible-frame EFT unless explicit fold breaking or a spurion is declared |
| 5 | Minimal pure Einstein-aether longitudinal mode | stable but optically insufficient |
| 6 | Direct disformal aether-source route on shared tensor metric | covariantly derivable but multimessenger-suppressed |
| 7 | Photon-only algebraic disformal slip | ruled out unless tensor principal metric moves with photon metric |
| 8 | Standard inverse-power chameleon | local module only |
| 9 | One-field opposite-charge symmetron | rejected |

---

# Part VII — Iteration 21 work package

## Iteration 21 — Environmental background dynamics, network ingestion execution, and exact FLRW block assembly

### Workstream A — Faithful optical EFT

For the parity-preserving action:

\[
S_{20}^{\rm sym}
\supset
\lambda
h^{\mu\nu}
\nabla_\mu\Xi
\nabla_\nu\pi_o
+
\frac{\sigma M_{\rm P}}{2f_\Xi}
\Xi\pi_o\mathcal R_A,
\]

derive:

- the full nonlinear ADM Hamiltonian;
- degeneracy conditions;
- FLRW background equations for:
  \[
  \bar\Xi(t);
  \]
- environmental solutions in overdensities and voids;
-:
  \[
  \sigma_{\rm eff}(t,\mathbf x);
  \]
- PPN mapping after declaring a core aether sector;
- compact-object sensitivities;
- binary-pulsar gates;
- radiative counterterms and strong-coupling scale.

### Workstream B — Execute target-field ingestion

Run:

- `janus_iteration20_panstarrs_checkpoint_downloader.py`

against:

- `JANUS_iteration20_panstarrs_retry_manifest.csv`

in a network-enabled environment.

Then generate:

- raw count map;
- radial count profile;
- calibrated extended-source counts;
- extinction and depth maps;
- completeness model;
- external photo-z crossmatch;
- random-centre null;
- rotated-template null;
- shear-catalog overlap report.

### Workstream C — Exact trigravity FLRW reduction

Using the gauge-invariant variables:

\[
\Phi_i,
\qquad
\Psi_i,
\qquad
\Delta X_{ij},
\qquad
\Delta E_{ij},
\]

add:

- exact Hubble-dependent Einstein-Hilbert blocks;
- matter perturbations;
- full edge Lorentz variables;
- symbolic and numerical constraint elimination.

Output:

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

1. Catalogs.MAST, *Pan-STARRS Catalog* API documentation.  
   https://catalogs.mast.stsci.edu/docs/panstarrs.html

2. Catalogs.MAST, API documentation index.  
   https://catalogs.mast.stsci.edu/docs/index.html

3. C. Skordis and T. Zlosnik, *Aether scalar tensor theory: Linear stability on Minkowski space*, arXiv:2109.13287.  
   https://arxiv.org/abs/2109.13287

4. M. Bataki, C. Skordis and T. Zlosnik, *Aether scalar tensor theory: Hamiltonian Formalism*, arXiv:2307.15126.  
   https://arxiv.org/abs/2307.15126

5. M. Vaglio et al., *Constraints on Einstein-aether gravity from the precision timing of PSR J1738+0333*, arXiv:2605.01436.  
   https://arxiv.org/abs/2605.01436

6. L. Blanchet et al., *Relativistic Khronon Theory in agreement with Modified Newtonian Dynamics and cosmology*, arXiv:2404.06584.  
   https://arxiv.org/abs/2404.06584

---

# Generated exports

## Markdown files

- `/mnt/data/JANUS_iteration_20_parity_audit_flrw_blocks_and_ingestion_status.md`
- `/mnt/data/JANUS_iteration20_charts.md`
- `/mnt/data/JANUS_iteration20_iteration19_clean_equations_annex.md`
- `/mnt/data/JANUS_project_dossier_v21_complemented.md`

## Package

- `/mnt/data/JANUS_iteration20_package.zip`

## Optical EFT artifacts

- `/mnt/data/JANUS_iteration20_soft_slip_parity_audit.json`
- `/mnt/data/JANUS_iteration20_parity_preserving_spectrum.json`
- `/mnt/data/JANUS_iteration20_parity_preserving_benchmarks.csv`
- `/mnt/data/JANUS_iteration20_minkowski_spectrum_scan.csv`
- `/mnt/data/JANUS_iteration20_flrw_principal_block_scan.csv`
- `/mnt/data/JANUS_iteration20_hamiltonian_counterterm_ppn_ledger.json`
- `/mnt/data/janus_iteration20_parity_preserving_soft_slip.py`
- `/mnt/data/JANUS_iteration20_minkowski_dispersion.png`
- `/mnt/data/JANUS_iteration20_environmental_slip_activation.png`
- `/mnt/data/JANUS_iteration20_flrw_adiabatic_margin.png`

## Pan-STARRS ingestion artifacts

- `/mnt/data/JANUS_iteration20_panstarrs_live_probe.json`
- `/mnt/data/JANUS_iteration20_panstarrs_retry_manifest.csv`
- `/mnt/data/JANUS_iteration20_panstarrs_calibration_plan.json`
- `/mnt/data/janus_iteration20_panstarrs_checkpoint_downloader.py`

## Trigravity artifacts

- `/mnt/data/JANUS_iteration20_trigravity_gauge_invariant_spec.json`
- `/mnt/data/JANUS_iteration20_trigravity_hubble_sensitivity_summary.csv`
- `/mnt/data/JANUS_iteration20_trigravity_hubble_sensitivity_scan.csv`
- `/mnt/data/JANUS_iteration20_trigravity_present_epoch_sensitivity.csv`
- `/mnt/data/janus_iteration20_flrw_gauge_invariant_proxy.py`
- `/mnt/data/JANUS_iteration20_trigravity_hubble_sensitivity.png`
- `/mnt/data/JANUS_iteration20_trigravity_present_epoch_envelope.png`

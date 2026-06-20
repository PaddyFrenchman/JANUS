# JANUS Iteration 11 — Full FLRW branch audit and screened reciprocal benchmark fits

**Project:** JANUS  
**Iteration:** 11  
**Status:** Completed benchmark audit with explicit open gates  
**Date:** 2026-05-31  

---

## 1. Scope and methodological note

Iteration 10 established a hierarchy of viable directions:

1. the **screened fold-odd k-mouflage parent** as the strongest faithful or near-faithful JANUS route;
2. the **paired two-scalar reciprocal model** as the strongest potential-based branch;
3. **path trigravity** as the cleanest finite-range healthy spin-2 benchmark;
4. an explicit **aether-disformal photon metric** as the minimum serious lensing architecture.

Iteration 11 turns those branches into explicit benchmark calculations.

This report does **not** claim a global likelihood fit to CMB, BAO, supernova, weak-lensing, or large-scale-structure data. Such a claim would require a Boltzmann solver, nonlinear simulations, a declared dataset, priors, and a statistical pipeline.

The report instead performs three falsifiable mathematical tasks:

- choose one concrete fold-odd k-mouflage parameter point and test local suppression, galactic activation, background drift, and linear kernels;
- leave Minkowski space and audit one exact proportional **de Sitter** path-trigravity branch;
- decide which upgrade of the paired two-scalar model is mathematically least artificial.

---

# Part I — Workstream A
# Screened fold-odd k-mouflage benchmark point

## 2. Model

Let the folds be

\[
\mathfrak M = \mathcal M_+ \sqcup \mathcal M_-,
\]

with involution

\[
\iota:\mathcal M_+ \leftrightarrow \mathcal M_-.
\]

Define the fold-odd source

\[
\mathcal J = J_+ - \iota^\ast J_-.
\]

The mediator action is

\[
\boxed{
S_\Xi
=
\int d^4x\sqrt{-g}
\left[
\mathcal M_\Xi^4 K(X_\Xi)
-
U(\Xi)
\right]
+
\frac{\beta_\Xi}{M_{\rm P}}
\int d^4x\sqrt{-g}\,\Xi\mathcal J
}
\]

with

\[
X_\Xi
=
-
\frac{
g^{\mu\nu}
\nabla_\mu\Xi
\nabla_\nu\Xi
}{
2\mathcal M_\Xi^4
},
\]

and

\[
\boxed{
K(X)=-1+X+X^3.
}
\]

The benchmark potential is

\[
\boxed{
U(\Xi)=\frac12m_\Xi^2\Xi^2.
}
\]

It is deliberately light enough to support galactic and sub-Mpc effects while suppressing very-large-scale modifications.

---

## 3. Explicit benchmark point

| Parameter | Value | Purpose |
|---|---:|---|
| Scalar coupling | \(\beta_\Xi=0.8\) | strong enough to allow unlike-sector repulsion on sufficiently short unscreened scales |
| Solar screening radius | \(r_{K,\odot}=0.1\,\mathrm{pc}\) | hides local fifth force through the planetary zone |
| Kinetic scale | \(\mathcal M_\Xi=0.000410685\,\mathrm{eV}\) | derived from \(r_{K,\odot}\) |
| Scalar range | \(m_\Xi^{-1}=1\,\mathrm{Mpc}\) | activates galactic and sub-Mpc channel, suppresses horizon-scale modifications |
| Scalar mass | \(m_\Xi=6.39493e-30\,\mathrm{eV}\) | inverse Mpc |
| Aether cone parameter | \(c_{13}=1.0e-16\) | conservative cone-alignment benchmark |
| Photon disformal parameter | \(B_\gamma=-1.0e-16\) | chosen to satisfy tensor/photon cone alignment |
| Present drift parameter | \(\varepsilon_0\equiv\beta_\Xi\dot{\bar\Xi}_0/(H_0M_{\rm P})=1.0e-04\) | illustrative small background drift |

The benchmark is not unique. Its role is to show that the local, galactic, and background gates can be evaluated together.

---

## 4. Static spherical screening equation

For a spherical fold charge

\[
Q_c=M_{c,+}-M_{c,-},
\]

the exterior equation is

\[
K_X\,\Xi'(r)
=
\frac{
\beta_\Xi Q_c
}{
4\pi M_{\rm P}r^2
}.
\]

Define

\[
s
=
\frac{
|\Xi'|
}{
\sqrt2\,\mathcal M_\Xi^2
},
\qquad
u=\frac{r_K}{r},
\]

with

\[
r_K
=
\left(
\frac{
\beta_\Xi|Q_c|
}{
4\pi\sqrt2 M_{\rm P}\mathcal M_\Xi^2
}
\right)^{1/2}.
\]

The equation becomes

\[
\boxed{
s+3s^5=u^2.
}
\]

The nonlinear screening factor is

\[
\boxed{
K_X=1+3s^4.
}
\]

The scalar-to-Newtonian force ratio is

\[
\boxed{
\frac{F_\Xi}{F_N}
\simeq
\frac{
2\beta_\Xi^2
}{
K_X
}.
}
\]

---

## 5. Local screening scan

For the selected solar screening radius:

| Distance from solar source | Distance | \(u=r_K/r\) | \(K_X\) | \(F_\Xi/F_N\) |
|---|---:|---:|---:|---:|
| Solar radius | 2.25461e-08 pc | 4.43536e+06 | 5.37663e+10 | 2.38067e-11 |
| 1 AU | 4.84814e-06 pc | 20626.5 | 9.96562e+06 | 1.28442e-07 |
| 10 AU | 4.84814e-05 pc | 2062.65 | 250325 | 5.11335e-06 |
| 100 AU | 0.000484814 pc | 206.265 | 6288.08 | 0.00020356 |
| 0.01 pc | 0.01 pc | 10 | 49.7951 | 0.0257054 |
| 0.1 pc | 0.1 pc | 1 | 1.53723 | 0.832665 |
| 1 pc | 1 pc | 0.1 | 1 | 1.28 |
| 1 kpc | 1000 pc | 0.0001 | 1 | 1.28 |

### Finding A1

At the solar radius,

\[
\frac{F_\Xi}{F_N}
\simeq
2.381e-11.
\]

At 1 AU,

\[
\frac{F_\Xi}{F_N}
\simeq
1.284e-07.
\]

At 10 AU,

\[
\frac{F_\Xi}{F_N}
\simeq
5.113e-06.
\]

The benchmark therefore hides the scalar efficiently across the inner planetary zone.

At 1 pc and 1 kpc, the kinetic factor has relaxed back to

\[
K_X\simeq1,
\]

so the scalar is essentially unscreened.

### Interpretation

The model passes a **local-versus-galactic separation gate**:

- local spatial gradients are strongly screened;
- diffuse galactic environments retain an active odd-sector scalar.

This is a benchmark gate, not a complete Solar-System fit. Planetary ephemerides, lunar perihelion constraints, binary pulsars, and source-dependent screening profiles still require dedicated calculation.

---

## 6. Background equation and compensated benchmark history

On FLRW,

\[
ds^2=-dt^2+a^2(t)d\mathbf x^2,
\]

the homogeneous scalar obeys

\[
a^{-3}
\frac{d}{dt}
\left[
a^3K_X\dot{\bar\Xi}
\right]
+
U_{,\Xi}
=
-
\frac{
\beta_\Xi
}{
M_{\rm P}
}
\left(
\bar J_+-\bar J_-
\right).
\]

For the illustrative compensated benchmark, take

\[
\bar J_+-\bar J_-\simeq0,
\]

and assume the light mass term is negligible over the sampled late-time interval.

Define

\[
y
=
\frac{
\dot{\bar\Xi}
}{
\sqrt2\,\mathcal M_\Xi^2
}.
\]

Then

\[
a^3
\left(
y+3y^5
\right)
=
\mathrm{constant}.
\]

The background kinetic coefficient is

\[
\mathcal Z(a)
=
K_X+2XK_{XX}
=
1+15y^4.
\]

The present benchmark values are

\[
y_0=0.00184784,
\qquad
K_{X,0}=1,
\qquad
\mathcal Z_0=1.
\]

The implied present drift is

\[
\boxed{
\left|
\frac{
\dot G
}{
G
}
\right|_0
\simeq
1.38853e-14\,\mathrm{yr}^{-1}.
}
\]

This is below a conservative lunar-laser-ranging benchmark of order \(10^{-12}\,\mathrm{yr}^{-1}\).

---

## 7. Sample redshift evolution

In the ultraviolet or short-range unscreened limit \(k\gg am_\Xi\), define

\[
\mu_{++}^{\rm UV}(a)
=
1+
\frac{
2\beta_\Xi^2
}{
\mathcal Z(a)
},
\]

\[
\mu_{+-}^{\rm UV}(a)
=
1-
\frac{
2\beta_\Xi^2
}{
\mathcal Z(a)
}.
\]

The sample history is:

| \(z\) | \(a\) | \(y\) | \(K_X\) | \(\mathcal Z\) | \(\mu_{++}^{UV}\) | \(\mu_{+-}^{UV}\) | \(|\dot G/G|\) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1.000000 | 0.00184784 | 1 | 1 | 2.28 | -0.28 | 1.38853e-14 yr⁻¹ |
| 0.5 | 0.666667 | 0.00623646 | 1 | 1 | 2.28 | -0.28 | 4.6863e-14 yr⁻¹ |
| 1 | 0.500000 | 0.0147827 | 1 | 1 | 2.28 | -0.279999 | 1.11083e-13 yr⁻¹ |
| 2 | 0.333333 | 0.0498908 | 1.00002 | 1.00009 | 2.27988 | -0.279881 | 3.74897e-13 yr⁻¹ |
| 3 | 0.250000 | 0.118193 | 1.00059 | 1.00293 | 2.27626 | -0.276264 | 8.88142e-13 yr⁻¹ |
| 5 | 0.166667 | 0.376452 | 1.06025 | 1.30125 | 1.98367 | 0.016332 | 2.8288e-12 yr⁻¹ |
| 10 | 0.090909 | 0.879627 | 2.79604 | 9.98021 | 1.12825 | 0.871746 | 6.60984e-12 yr⁻¹ |

### Finding A2

At low redshift, the short-range cross channel is repulsive:

\[
\mu_{+-}^{\rm UV}<0.
\]

At earlier times the cosmological kinetic coefficient grows. The odd force is progressively suppressed, and by the sample value

\[
z=5
\]

the ultraviolet cross coefficient is no longer negative.

This gives a useful built-in feature:

> the benchmark can activate repulsion late without imposing the same strength at high redshift.

The exact history depends on the background source contrast, the potential, and initial conditions. The table is an illustrative solution, not a fit.

---

## 8. Scale-dependent growth kernels

For scalar mass

\[
m_\Xi=1\,\mathrm{Mpc}^{-1},
\]

the quasistatic kernels are

\[
\boxed{
\mu_{++}(k,a)
=
1+
\frac{
2\beta_\Xi^2
}{
\mathcal Z(a)
}
\frac{
k^2
}{
k^2+a^2m_\Xi^2/\mathcal Z(a)
},
}
\]

\[
\boxed{
\mu_{+-}(k,a)
=
1-
\frac{
2\beta_\Xi^2
}{
\mathcal Z(a)
}
\frac{
k^2
}{
k^2+a^2m_\Xi^2/\mathcal Z(a)
}.
}
\]

Numerically:

| \(z\) | \(k\) [Mpc⁻¹] | activation factor | \(\mu_{++}\) | \(\mu_{+-}\) |
|---:|---:|---:|---:|---:|
| 0 | 0.001 | 9.99999e-07 | 1 | 0.999999 |
| 0 | 0.01 | 9.999e-05 | 1.00013 | 0.999872 |
| 0 | 0.1 | 0.00990099 | 1.01267 | 0.987327 |
| 0 | 1 | 0.5 | 1.64 | 0.36 |
| 0 | 10 | 0.990099 | 2.26733 | -0.267327 |
| 0 | 1e+03 | 0.999999 | 2.28 | -0.279999 |
| 1 | 0.001 | 3.99999e-06 | 1.00001 | 0.999995 |
| 1 | 0.01 | 0.00039984 | 1.00051 | 0.999488 |
| 1 | 0.1 | 0.0384616 | 1.04923 | 0.950769 |
| 1 | 1 | 0.8 | 2.024 | -0.0239994 |
| 1 | 10 | 0.997506 | 2.27681 | -0.276807 |
| 1 | 1e+03 | 1 | 2.28 | -0.279999 |
| 2 | 0.001 | 9.00076e-06 | 1.00001 | 0.999988 |
| 2 | 0.01 | 0.000899274 | 1.00115 | 0.998849 |
| 2 | 0.1 | 0.0825758 | 1.10569 | 0.894313 |
| 2 | 1 | 0.900008 | 2.1519 | -0.151904 |
| 2 | 10 | 0.99889 | 2.27846 | -0.278461 |
| 2 | 1e+03 | 1 | 2.27988 | -0.279881 |
| 5 | 0.001 | 4.68429e-05 | 1.00005 | 0.999954 |
| 5 | 0.01 | 0.00466266 | 1.00459 | 0.995413 |
| 5 | 0.1 | 0.31901 | 1.3138 | 0.6862 |
| 5 | 1 | 0.979099 | 1.96311 | 0.0368914 |
| 5 | 10 | 0.999787 | 1.98346 | 0.0165419 |
| 5 | 1e+03 | 1 | 1.98367 | 0.016332 |

### Finding A3

At the present epoch:

- horizon and large-linear scales are nearly GR-like;
- the scalar becomes noticeable around \(k\sim1\,\mathrm{Mpc}^{-1}\);
- the cross channel becomes repulsive only on sub-Mpc scales;
- galactic scales are fully active.

This is a much more viable benchmark than a massless scalar with order-one coupling, because it avoids a wholesale order-one modification of large-scale growth.

---

## 9. Cross-repulsion activation scale

The unlike-sector kernel becomes negative when

\[
\mu_{+-}(k,a)<0.
\]

The transition occurs at:

| \(z\) | \(\mathcal Z(a)\) | threshold \(k_{rep}\) | approximate transition length \(k_{rep}^{-1}\) |
|---:|---:|---:|---:|
| 0 | 1 | 1.88982 Mpc⁻¹ | 0.52915 Mpc |
| 1 | 1 | 0.944912 Mpc⁻¹ | 1.0583 Mpc |
| 2 | 1.00009 | 0.630045 Mpc⁻¹ | 1.58719 Mpc |
| 3 | 1.00293 | 0.474945 Mpc⁻¹ | 2.10551 Mpc |
| 5 | 1.30125 | no repulsive band | no repulsive band |

### Finding A4

At \(z=0\), unlike-sector repulsion begins around

\[
k_{rep}
\simeq
1.88982\,\mathrm{Mpc}^{-1},
\]

corresponding to a characteristic length of about

\[
0.52915\,\mathrm{Mpc}.
\]

By \(z=5\), the sample kinetic background suppresses the odd force enough that there is no repulsive band.

---

## 10. Minimal lensing benchmark

Photons see

\[
\tilde g_{\mu\nu}^{(\gamma)}
=
g_{\mu\nu}
+
B_\gamma A_\mu A_\nu.
\]

Tensor waves in the aether sector propagate with

\[
c_T^2
=
\frac{
1
}{
1-c_{13}
}.
\]

Photon and tensor cones match when

\[
\boxed{
(1-c_{13})(1-B_\gamma)
=
1+O(10^{-15}).
}
\]

The benchmark choice

\[
c_{13}=1.0e-16,
\qquad
B_\gamma=-1.0e-16
\]

satisfies this gate to leading order.

Define the photon-frame phenomenological lensing kernel

\[
\Sigma_\gamma(k,a)
=
1+
\frac{
\Delta_\gamma(k,a)
}{
\Phi+\Psi
}.
\]

For the **minimal baseline benchmark**, set

\[
\Delta_\gamma=0,
\]

so

\[
\boxed{
\Sigma_\gamma=1.
}
\]

This baseline does **not** solve any additional lensing anomaly. It merely shows that the fold-odd scalar can be embedded without automatically spoiling photon propagation.

A serious JANUS lensing model must calculate \(\Delta_\gamma\) from an explicit aether perturbation sector and compare it with weak-lensing data.

---

## 11. Constraint ledger for the benchmark

| Gate | Benchmark status | Comment |
|---|---|---|
| Inner Solar-System fifth force | Pass at benchmark level | strong spatial-gradient suppression |
| Galactic activation | Pass at benchmark level | scalar nearly unscreened by 1 pc–1 kpc |
| Large-scale linear growth | Improved relative to massless scalar | finite 1 Mpc range suppresses very-large-scale modifications |
| Present \(|\dot G/G|\) | Pass at illustrative level | benchmark value \(1.389e-14\,\mathrm{yr}^{-1}\) |
| WEP | Not automatically violated at tree level | requires universal visible coupling and loop audit |
| Binary pulsars | Open | scalar and aether radiation channels must be calculated |
| GW170817 cone matching | Pass by construction at benchmark level | requires radiative stability of the tuning |
| Weak lensing | Open | minimal baseline has \(\Sigma_\gamma=1\) |
| Nonlinear structure | Open | simulation pipeline required |

### Workstream-A verdict

The selected fold-odd k-mouflage point passes a meaningful **local-to-galactic benchmark gate** and avoids gross horizon-scale modifications.

It is not yet an observationally fitted model.

Its most important remaining risks are:

1. cosmological drift outside the compensated benchmark;
2. binary-pulsar radiation;
3. nonlinear structure growth;
4. lensing completion;
5. radiative stability of the cone alignment.

---

# Part II — Workstream B
# Exact proportional de Sitter path-trigravity scalar audit

## 12. Why the branch is changed from Iteration 10

Iteration 10 used a proportional Minkowski benchmark.

Iteration 11 leaves Minkowski space, but it does **not** pretend to solve the full arbitrary evolving-FLRW problem.

The exact calculable next step is a proportional **de Sitter** branch.

On a proportional Einstein background, ghost-free multimetric perturbations diagonalize into:

- one universal massless spin-2 mode;
- two Fierz-Pauli massive spin-2 modes.

This is a controlled result.

---

## 13. Selected symmetric path branch

Use

\[
g_+
\leftrightarrow
g_0
\leftrightarrow
g_-,
\]

with equal effective kinetic scales and equal edge weights on a common de Sitter background:

\[
\bar g_+
=
\bar g_0
=
\bar g_-
=
\bar g_{\rm dS},
\]

\[
H=\mathrm{constant}.
\]

The metric mass eigenstates are

\[
h_{(0)}
=
\frac{
h_+ + h_0 + h_-
}{
\sqrt3
},
\]

\[
h_{(1)}
=
\frac{
h_+-h_-
}{
\sqrt2
},
\]

\[
h_{(2)}
=
\frac{
h_+-2h_0+h_-
}{
\sqrt6
}.
\]

The two massive eigenvalues are

\[
\boxed{
m_1^2=m^2,
\qquad
m_2^2=3m^2.
}
\]

---

## 14. Reduced helicity-0 Hessian on de Sitter

For a Fierz-Pauli massive spin-2 field on exact de Sitter, the helicity-0 kinetic coefficient changes sign at the Higuchi value

\[
m_a^2=2H^2.
\]

After extracting positive normalization factors, the reduced scalar kinetic matrix in the mass basis can be written

\[
\boxed{
K_{\rm red}^{\rm dS}
=
\begin{pmatrix}
1-2H^2/m^2 & 0
\\
0 & 1-2H^2/(3m^2)
\end{pmatrix}.
}
\]

De Sitter symmetry gives the same normalized gradient matrix:

\[
\boxed{
G_{\rm red}^{\rm dS}
=
K_{\rm red}^{\rm dS}.
}
\]

Therefore

\[
\boxed{
c_{s,1}^2=c_{s,2}^2=1.
}
\]

The no-ghost conditions are

\[
m^2>2H^2,
\]

and

\[
3m^2>2H^2.
\]

The first condition is the restrictive one.

---

## 15. Explicit de Sitter benchmark point

Choose

\[
\boxed{
m=2H.
}
\]

Then

\[
K_{\rm red}^{\rm dS}
=
\begin{pmatrix}
0.5 & 0
\\
0 & 0.833333
\end{pmatrix}.
\]

Both helicity-0 modes are healthy.

The corresponding masses are

\[
m_1=2H,
\qquad
m_2=2\sqrt3H.
\]

### Finding B1

The finite-range path-trigravity repulsive mode can coexist with the de Sitter Higuchi bound on this selected branch.

---

## 16. Repulsive window and Vainshtein overlap

The symmetric-tree linear transition radius remains

\[
r_c
=
\frac{
0.4094522809
}{
m
}.
\]

With

\[
m=2H_0/c,
\]

the present-day scale is

\[
\boxed{
r_c
\simeq
904.109\,\mathrm{Mpc}.
}
\]

The visible-sector Vainshtein estimate is

\[
r_V^{(+)}
\sim
\left(
\frac{
r_S
}{
m^2
}
\right)^{1/3}.
\]

For a solar-mass source,

\[
\boxed{
r_V^{(+)}
\simeq
77.5621\,\mathrm{pc}.
}
\]

The overlap gate is

\[
r_Sm<0.06865.
\]

Here

\[
\boxed{
r_Sm
=
4.33407e-23.
}
\]

The gate is amply satisfied.

### Finding B2

For the selected de Sitter benchmark:

- the helicity-0 modes are healthy;
- the Vainshtein radius is far below the finite repulsive-window transition scale;
- the spin-2 repulsive window survives as a mathematically available finite-range effect.

---

## 17. Important limitation

This does **not** prove that arbitrary path-trigravity FLRW cosmologies are stable.

A generic evolving FLRW background introduces:

- time-dependent metric ratios;
- matter-dependent constraint coefficients;
- scalar mixing beyond the exact de Sitter eigenbasis;
- possible gradient instabilities;
- branch-dependent strong coupling.

The exact proportional de Sitter branch is a serious benchmark, not a global solution map.

### Workstream-B verdict

**Pass as an exact proportional de Sitter benchmark.**

The next step is numerical continuation away from de Sitter with the full reduced scalar matrices evaluated along the background trajectory.

---

# Part III — Workstream C
# Upgrading the paired two-scalar model

## 18. Baseline problem

The paired two-scalar branch has:

\[
m_\chi^2=m_{\rm env}^2,
\]

\[
m_\sigma^2=m_{\rm env}^2+2\mu^2.
\]

The odd mode \(\chi\) carries the JANUS charge vector.

In the simplest quartic environmental model,

\[
m_{\rm env}
\propto
\rho^{1/3}.
\]

Using

\[
\frac{
\rho_{\rm lab}
}{
\rho_{\rm void}
}
\sim
10^{29},
\]

the mass hierarchy is

\[
\frac{
m_{\rm lab}
}{
m_{\rm void}
}
\sim
4.64\times10^9.
\]

Iteration 10 showed:

- kpc-range activation plus local hiding is plausible;
- Mpc-range activation is strained;
- Hubble-range activation is not achieved by simple mass-only hiding.

---

## 19. Upgrade option 1 — Odd-mode kinetic screening

Give the light odd field a shift-symmetric k-mouflage kinetic sector:

\[
\boxed{
\mathcal L_\chi
=
\mathcal M_\chi^4
K_\chi
\left(
-
\frac{
(\nabla\chi)^2
}{
2\mathcal M_\chi^4
}
\right)
-
U_\chi(\chi),
}
\]

with

\[
K_\chi(X)
=
-1+X+X^3.
\]

The even mode remains conventionally massive.

### Advantages

- screening is reciprocal because it depends on \(|\nabla\chi|\);
- a light odd mode can remain long-ranged in diffuse regions;
- local suppression no longer relies solely on an enormous environmental mass;
- approximate shift symmetry helps radiative stability.

### Cost

- cosmological time drift remains a live constraint;
- nonlinear perturbation simulations remain required.

---

## 20. Upgrade option 2 — Steeper environmental potential

Consider a monomial environmental potential

\[
V(\chi)
\propto
|\chi|^p,
\qquad
p>2.
\]

Balancing a linear density source against the potential derivative gives

\[
|\chi_{\min}|
\propto
\rho^{1/(p-1)}.
\]

The environmental mass scales as

\[
\boxed{
m_{\rm env}
\propto
\rho^{\alpha_p},
\qquad
\alpha_p
=
\frac{
p-2
}{
2(p-1)
}.
}
\]

To hide a force locally at AU scale while keeping it active in a void, the minimum required mass ratios are:

| Void activation target | Void mass scale | Required \(m_{lab}/m_{void}\) | Required exponent \(\alpha\) for density ratio \(10^{29}\) |
|---|---:|---:|---:|
| 1 kpc | 6.39493e-27 eV | 2.06265e+08 | 0.286704 |
| 1 Mpc | 6.39493e-30 eV | 2.06265e+11 | 0.390153 |
| Hubble radius | 1.44807e-33 eV | 9.10904e+14 | 0.515844 |

Representative monomial exponents give:

| \(p\) | \(\alpha_p=(p-2)/[2(p-1)]\) | Achievable mass ratio for \(\rho_{lab}/\rho_{void}=10^{29}\) |
|---:|---:|---:|
| 4 | 0.333333 | 4.64159e+09 |
| 5 | 0.375 | 7.49894e+10 |
| 6 | 0.4 | 3.98107e+11 |
| 8 | 0.428571 | 2.6827e+12 |
| 10 | 0.444444 | 7.74264e+12 |
| 20 | 0.473684 | 5.45559e+13 |
| 100 | 0.494949 | 2.25702e+14 |

### Finding C1

- Quartic scaling \(p=4\) is enough for kpc-range activation.
- A sextic-like scaling \(p\ge6\) can plausibly reach Mpc-scale activation while hiding locally.
- No finite monomial power reaches the Hubble-range requirement in this simple density-ratio estimate because

\[
\lim_{p\to\infty}
\alpha_p
=
\frac12
<
0.515844.
\]

### Interpretation

A steeper potential is useful, but it does not fully solve horizon-scale JANUS mediation.

---

## 21. Upgrade option 3 — Protected light odd mode

Impose an approximate odd-sector shift symmetry

\[
\chi
\mapsto
\chi+c.
\]

A small potential

\[
U_\chi(\chi)
\]

then softly breaks the symmetry.

### Advantages

- protects an ultralight odd mode against large radiative corrections;
- naturally distinguishes the heavy even mode from the light odd mode.

### Limitation

A symmetry-protected light field is still locally dangerous if it couples with gravitational strength.

Protection is not screening.

---

## 22. Least-artificial continuation

The strongest continuation is not one of the three upgrades in isolation.

It is the combination:

\[
\boxed{
\text{heavy even mode}
+
\text{shift-symmetric k-mouflage odd mode}
+
\text{soft odd potential}.
}
\]

This hybrid is minimal in function:

- the heavy even mode controls same-sign scalar contamination;
- the light odd mode carries JANUS repulsion;
- k-mouflage screens local gradients reciprocally;
- approximate shift symmetry protects the light odd mode.

### Workstream-C verdict

**Preferred upgrade:** kinetic screening plus approximate odd-mode shift symmetry.

A steeper environmental potential remains useful as a secondary branch, especially for Mpc-scale rather than horizon-scale activation.

---

# Part IV — Updated ranking and next programme

## 23. Updated ranking after Iteration 11

| Rank | Route | Current assessment |
|---:|---|---|
| 1 | Fold-odd k-mouflage parent with finite-range mass and aether-disformal photon baseline | strongest explicit faithful benchmark; local and galactic gates pass |
| 2 | Paired two-scalar model upgraded with odd-mode k-mouflage and approximate shift symmetry | least-artificial potential-based continuation |
| 3 | Proportional de Sitter path trigravity | healthy exact finite-range spin-2 benchmark |
| 4 | Steeper-potential paired scalar branch | plausible Mpc-range environmental branch |
| 5 | Standard inverse-power chameleon | visible-sector screening module only |
| 6 | One-field opposite-charge symmetron | rejected as reciprocal screen |

---

## 24. What is now proven, what is not

### Proven or explicitly derived within the benchmark assumptions

- reciprocal local k-mouflage screening under fold exchange;
- a wide local-to-galactic screening window for one explicit parameter point;
- scale-dependent cross-repulsion threshold for the selected finite-range odd scalar;
- a compensated late-time background sample with small present drift;
- exact helicity-0 positivity for one proportional de Sitter path-trigravity branch;
- environmental-scaling limits of the paired scalar monomial upgrade.

### Not yet proven

- a global cosmological fit;
- nonlinear structure formation compatible with survey data;
- a complete binary-pulsar calculation;
- a radiatively stable ultraviolet completion;
- a fitted photon-lensing sector;
- stability over a generic evolving FLRW path-trigravity trajectory.

---

# Part V — Iteration 12 work package

## Iteration 12 — Numerical evolution pipeline and observational confrontation

### Workstream A — Fold-odd k-mouflage numerical integrator

Build a reproducible numerical module that evolves:

\[
\bar\Xi(a),
\qquad
H(a),
\qquad
\mu_{++}(k,a),
\qquad
\mu_{+-}(k,a),
\qquad
\Sigma_\gamma(k,a).
\]

Scan:

\[
\beta_\Xi,
\qquad
\mathcal M_\Xi,
\qquad
m_\Xi,
\qquad
\varepsilon_0,
\qquad
c_{13},
\qquad
B_\gamma.
\]

Produce exclusion plots for:

- Solar-System suppression;
- \(\dot G/G\);
- dwarf activation;
- linear-growth distortion;
- weak lensing;
- cone alignment.

### Workstream B — Numerical continuation of the de Sitter trigravity branch

Start from

\[
m=2H_0
\]

and integrate away from exact de Sitter.

At each time step compute:

- background ratios;
- reduced scalar Hessian;
- gradient matrix;
- Higuchi eigenvalues;
- Vainshtein overlap;
- repulsive-window scale.

### Workstream C — Hybrid paired scalar implementation

Write the upgraded action:

\[
S_{\sigma\chi}
=
S_\sigma^{\rm heavy}
+
S_\chi^{\rm kmouflage}
+
S_{\rm mix}
+
S_{\rm matter}.
\]

Derive:

- local screened profiles;
- odd-mode radiative-stability conditions;
- cosmological perturbation kernels;
- lensing embedding;
- relation to the fold-parent route.

---

# 25. Source notes

Primary sources and recent technical references used for this iteration:

1. Philippe Brax and Patrick Valageas, *Non-screening of the Cosmological Background in K-mouflage modified gravity*, arXiv:1806.09414  
   <https://arxiv.org/abs/1806.09414>

2. Philippe Brax et al., *Solar System Tests of K-mouflage Gravity*, arXiv:1504.01493  
   <https://arxiv.org/abs/1504.01493>

3. Ashim Sen Gupta, Bartolomeo Fiorini, and Tessa Baker, *K-mouflage at high k: extending the reach of Hi-COLA*, arXiv:2407.00855  
   <https://arxiv.org/abs/2407.00855>

4. Mattia Pantiri et al., *Ray-traced weak lensing convergence in screened modified gravity theories*, arXiv:2604.08393  
   <https://arxiv.org/abs/2604.08393>

5. Massimo Vaglio et al., *Constraints on Einstein-aether gravity from the precision timing of PSR J1738+0333*, arXiv:2605.01436  
   <https://arxiv.org/abs/2605.01436>

6. Jacob Oost, Shinji Mukohyama, and Anzhong Wang, *Constraints on Einstein-aether theory after GW170817*, arXiv:1802.04303  
   <https://arxiv.org/abs/1802.04303>

7. J. Flinckman and S. F. Hassan, *Mass spectrum and linear perturbations of ghost-free multi-spin-2 theory*, arXiv:2410.09439  
   <https://arxiv.org/abs/2410.09439>

8. Kouichi Nomura and Jiro Soda, *When is Multimetric Gravity Ghost-free?*, arXiv:1207.3637  
   <https://arxiv.org/abs/1207.3637>

9. Matteo Fasiello and Andrew J. Tolley, *Cosmological perturbations in Massive Gravity and the Higuchi bound*, arXiv:1206.3852  
   <https://arxiv.org/abs/1206.3852>

10. Marvin Lüben et al., *Aller guten Dinge sind drei: Cosmology with three interacting spin-2 fields*, arXiv:1604.04285  
   <https://arxiv.org/abs/1604.04285>

11. Antonio De Felice et al., *Stable cosmology in chameleon bigravity*, arXiv:1711.04655  
   <https://arxiv.org/abs/1711.04655>

---

# 26. Final assessment

Iteration 11 produces the first explicit JANUS-inspired benchmark that passes a nontrivial sequence of mathematical gates:

- reciprocal local screening;
- inner Solar-System suppression;
- galactic activation;
- late-time scale-dependent cross repulsion;
- finite-range protection against gross horizon-scale growth distortions;
- tensor/photon cone alignment at benchmark level.

The result is not a validated cosmology.

It is something more useful at this stage:

> a falsifiable benchmark narrow enough to implement numerically and broad enough to survive the first local-versus-galactic audit.

The path-trigravity branch also advances:

> one exact proportional de Sitter branch supports healthy helicity-0 modes and retains a finite repulsive spin-2 window outside the Vainshtein zone.

Finally, the paired two-scalar model acquires a more disciplined future:

> the least-artificial upgrade is a heavy even scalar plus a shift-symmetric k-mouflage odd scalar, not an endlessly steeper potential.

---

# Generated exports

- `/mnt/data/JANUS_iteration_11_full_report.md`
- `/mnt/data/JANUS_project_dossier_v12_complemented.md`

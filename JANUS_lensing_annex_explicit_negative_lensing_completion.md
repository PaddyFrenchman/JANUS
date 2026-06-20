# JANUS Lensing Annex — Explicit negative-lensing analysis and weak-field completion

**Status:** New focused annex for the JANUS project  
**Date:** 2026-05-31  

## 1. Why the lensing gap matters

The published 2024 JANUS article claims that ordinary positive-energy photons passing through a negative-mass region should be repelled and that background sources behind the Dipole Repeller should be attenuated in a ring-shaped pattern.

That claim is physically specific enough to be tested, but it is not yet mathematically complete.

A lensing prediction requires four declared ingredients:

1. the metric followed by positive-energy photons;
2. the perturbation equations determining its two scalar potentials;
3. the line-of-sight convergence kernel;
4. the projected density profile of the proposed negative-sector structure.

Without these ingredients, “negative gravitational lensing” is only a sketch.

---

## 2. Weak-lensing observable

Use the positive-photon physical metric

\[
d\tilde s_\gamma^2
=
a^2(\eta)
\left[
-(1+2\Psi_\gamma)d\eta^2
+
(1-2\Phi_\gamma)d\mathbf x^2
\right].
\]

The Weyl potential is

\[
\boxed{
W_\gamma
=
\frac{
\Phi_\gamma+\Psi_\gamma
}{
2
}.
}
\]

For sources at comoving distance \(\chi_s\), the convergence is

\[
\boxed{
\kappa(\boldsymbol\theta)
=
\int_0^{\chi_s}
d\chi\,
\frac{
\chi(\chi_s-\chi)
}{
\chi_s
}
\nabla_\perp^2
W_\gamma
\left(
\chi\boldsymbol\theta,\chi
\right).
}
\]

In the thin-lens limit,

\[
\boxed{
\kappa(R)
=
\frac{
\Sigma_{\rm eff}(R)
}{
\Sigma_{\rm crit}
}.
}
\]

The magnification is

\[
\boxed{
\mu
=
\frac{
1
}{
(1-\kappa)^2-|\gamma|^2
}.
}
\]

For weak lensing,

\[
\mu\simeq1+2\kappa.
\]

Therefore

\[
\boxed{
\kappa<0
\quad\Longrightarrow\quad
\mu<1
\quad\Longrightarrow\quad
\Delta m=-2.5\log_{10}\mu>0.
}
\]

A negative lens makes background sources dimmer.

---

## 3. The ring claim is not generic

For a spherical negative-density object, the deflection angle vanishes on the central ray by symmetry.

That does **not** imply that the convergence or demagnification vanishes at the center.

For a uniform spherical effective density

\[
\rho_{\rm eff}=-\rho_0
\quad
(r<R_s),
\]

the projected density is

\[
\boxed{
\Sigma_{\rm eff}(R)
=
-2\rho_0
\sqrt{
R_s^2-R^2
},
\qquad
R<R_s.
}
\]

Thus the convergence is most negative at the center:

\[
\kappa(0)<0.
\]

The central ray has zero *deflection angle* but nonzero *demagnification*.

A ring-shaped attenuation pattern requires additional structure, such as:

- a shell-like negative-sector density distribution;
- a hollow conglomerate;
- a compensated profile;
- or a selection effect dominated by the radial derivative of the deflection.

### Toy-profile result

For an illustrative central convergence amplitude

\[
|\kappa(0)|=0.12,
\]

the uniform-sphere profile reaches its maximum dimming at

\[
R/R_s=0.000,
\]

with

\[
\Delta m_{\max}\simeq 0.246\,\mathrm{mag}.
\]

For a shell-like projected profile, the maximum dimming occurs at

\[
R/R_s=0.851,
\]

with

\[
\Delta m_{\max}\simeq 0.240\,\mathrm{mag}.
\]

### Conclusion

The JANUS prediction should be reformulated:

> A negative-sector conglomerate predicts negative convergence and statistical demagnification. A ring-shaped signal is a profile-dependent subcase, not a universal consequence of negative mass.

---

## 4. Why the Iteration-11 baseline does not generate direct negative lensing

Iteration 11 used the minimal photon metric

\[
\tilde g_{\mu\nu}^{(\gamma)}
=
g_{\mu\nu}
+
B_\gamma A_\mu A_\nu,
\]

with a constant background \(B_\gamma\) chosen to match the tensor and photon cones.

For an aligned unit timelike vector and a constant \(B_\gamma\), the leading quasistatic effect is a background cone renormalization.

After time-coordinate normalization, this does not automatically add a new weak-lensing Weyl potential.

Therefore the baseline condition

\[
\Sigma_\gamma=1
\]

was honest but incomplete.

To obtain a JANUS lensing signal, the photon metric must carry a perturbative fold-odd contribution.

---

## 5. TeVeS/AeST-inspired weak-field repair

A minimal weak-field completion is inspired by the TeVeS mechanism and the AeST architecture.

For fold label

\[
s=+1
\quad\text{or}\quad
s=-1,
\]

define

\[
\boxed{
\tilde g_{\mu\nu}^{(s)}
=
e^{-2s\varphi}
g_{\mu\nu}
-
2\sinh(2s\varphi)
A_\mu A_\nu.
}
\]

Let positive-energy photons and ordinary matter follow

\[
\tilde g_{\mu\nu}^{(+)},
\]

while negative-sector matter and negative-energy photons follow

\[
\tilde g_{\mu\nu}^{(-)}.
\]

Write the Einstein-frame metric as

\[
ds_E^2
=
a^2
\left[
-(1+2\Psi_E)d\eta^2
+
(1-2\Phi_E)d\mathbf x^2
\right].
\]

With

\[
A_\mu\simeq(-1,0,0,0),
\qquad
|\varphi|\ll1,
\]

the physical potentials become

\[
\boxed{
\Psi_s
=
\Psi_E+s\varphi,
}
\]

\[
\boxed{
\Phi_s
=
\Phi_E+s\varphi.
}
\]

Hence the Weyl potential is

\[
\boxed{
W_s
=
W_E+s\varphi.
}
\]

This is the missing lensing term.

It has two attractive features:

1. visible massive matter and positive-energy photons follow the same physical metric, preserving the visible-sector equivalence-principle logic;
2. the fold-odd mediator contributes directly to light deflection with the same sign structure as the force law.

---

## 6. Explicit scale-dependent positive-photon lensing kernel

Let the screened fold-odd scalar obey

\[
\left[
\mathcal Z(a)
\frac{
k^2
}{
a^2
}
+
m_\Xi^2
\right]
\delta\Xi_k
=
\frac{
\beta_\Xi
}{
M_{\rm P}
}
\left(
\delta\rho_{+,k}
-
\delta\rho_{-,k}
\right).
\]

Let

\[
\varphi
=
\frac{
\beta_\gamma\Xi
}{
M_{\rm P}
}.
\]

Then the positive-photon Weyl equation can be written

\[
\boxed{
-k^2W_+
=
4\pi Ga^2
\left[
\Sigma_{++}(k,a)
\delta\rho_+
+
\Sigma_{+-}(k,a)
\delta\rho_-
\right].
}
\]

The direct lensing coefficients are

\[
\boxed{
\Sigma_{++}(k,a)
=
1+
\frac{
2\beta_\gamma\beta_\Xi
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
\Sigma_{+-}(k,a)
=
1-
\frac{
2\beta_\gamma\beta_\Xi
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

A hidden-sector overdensity acts as a negative lens for positive-energy photons when

\[
\boxed{
\Sigma_{+-}(k,a)<0.
}
\]

---

## 7. Range required for a Dipole-Repeller-scale signal

The published JANUS discussion describes a large void roughly

\[
100\ \text{million light-years}
\]

across, corresponding to

\[
R_{\rm DR}
\simeq
30.660\,\mathrm{Mpc}.
\]

Take the benchmark

\[
\beta_\gamma
=
\beta_\Xi
=
0.8,
\qquad
\mathcal Z_0\simeq1.
\]

Then

\[
2\beta_\gamma\beta_\Xi
=
1.28.
\]

Negative lensing at scale

\[
k\sim R_{\rm DR}^{-1}
\]

requires

\[
\boxed{
m_\Xi^{-1}
>
\frac{
R_{\rm DR}
}{
\sqrt{
2\beta_\gamma\beta_\Xi-1
}
}
\simeq
57.942\,\mathrm{Mpc}.
}
\]

### Consequence

The Iteration-11 benchmark

\[
m_\Xi^{-1}=1\,\mathrm{Mpc}
\]

cannot generate negative lensing on Dipole-Repeller scales.

A range of at least approximately

\[
58\,\mathrm{Mpc}
\]

is needed for this specific coupling choice.

A convenient diagnostic benchmark is

\[
m_\Xi^{-1}=100\,\mathrm{Mpc}.
\]

At that range, for a \(30.7\) Mpc-scale structure,

\[
\Sigma_{+-}
\simeq
-0.170.
\]

The hidden overdensity becomes a genuine negative lens.

---

## 8. New obstruction: ordinary k-mouflage coupling bounds

In standard conformally coupled k-mouflage models, Solar-System and time-drift analyses constrain the ordinary coupling parameter to roughly

\[
\beta\lesssim0.1.
\]

But an equivalence-principle-preserving one-field lensing completion with

\[
\beta_\gamma=\beta_\Xi=\beta
\]

requires

\[
2\beta^2>1
\]

before \(\Sigma_{+-}\) can become negative at any scale.

That is

\[
\boxed{
\beta
>
\frac{
1
}{
\sqrt2
}
\simeq0.707.
}
\]

There is no overlap with the standard \(\beta\lesssim0.1\) bound.

### Conclusion

A plain one-field, ordinary conformally coupled k-mouflage model cannot simultaneously:

- pass the standard time-drift bound;
- preserve universal visible-sector coupling;
- and generate full negative convergence.

This is a genuine obstruction.

---

## 9. Attempted resolution

The most economical remaining route is an **AeST-inspired fold-odd vector-scalar completion**.

The scalar and vector sectors should be separated functionally:

1. a fold-odd k-mouflage mode supplies reciprocal local screening;
2. an aether sector contributes controlled Weyl-potential slip or vector anisotropic stress;
3. ordinary matter and positive-energy photons remain coupled to the same visible physical metric;
4. tensor propagation is constrained to the physical photon cone;
5. the large-scale hidden-sector lensing coefficient is generated by the combined scalar-vector response, not by a single ordinary conformal coupling.

At linear level, write

\[
\boxed{
\Sigma_{+-}
=
1
-
\epsilon_\Xi(k,a)
-
\epsilon_A(k,a),
}
\]

while the ordinary matter-force kernel is

\[
\boxed{
\mu_{+-}
=
1
-
\epsilon_\Xi(k,a).
}
\]

The aether contribution

\[
\epsilon_A
\]

must come from the vector perturbation equations, not from a hand-written photon-only coupling.

The target inequalities are

\[
\boxed{
\epsilon_\Xi
\ll1
\quad\text{in locally tested visible environments},
}
\]

and

\[
\boxed{
\epsilon_\Xi
+
\epsilon_A
>
1
\quad\text{on the negative-lens scale}.
}
\]

This does not yet constitute a full covariant solution.

It does identify the precise missing calculation:

> derive the aether scalar perturbation sector and determine whether a healthy, luminal, equivalence-principle-preserving vector response can supply \(\epsilon_A\) without destabilizing cosmology.

---

## 10. Revised lensing verdict

### Resolved at weak-field phenomenological level

- the correct observable is negative convergence, not merely ray deflection;
- the dimming signal is computable;
- the ring pattern is profile-dependent;
- the direct lensing kernel is explicit;
- the required mediator range is explicit.

### Not yet resolved at full covariant level

- a one-field ordinary k-mouflage completion fails the coupling-overlap test;
- the aether contribution \(\epsilon_A\) has not yet been derived from a complete two-fold action;
- a full convergence-spectrum fit requires ray tracing and nonlinear density maps.

---

# References

1. J.-P. Petit, F. Margnat, H. Zejli, *A bimetric cosmological model based on Andreï Sakharov’s twin universe approach*, EPJ C 84, 1226 (2024); arXiv:2412.04644.
2. M. Pantiri et al., *Ray-traced weak lensing convergence in screened modified gravity theories*, arXiv:2604.08393.
3. J. D. Bekenstein, *Relativistic gravitation theory for the MOND paradigm*, arXiv:astro-ph/0403694.
4. C. Skordis, T. Zlosnik, *A new relativistic theory for Modified Newtonian Dynamics*, arXiv:2007.00082.
5. M. Bataki, C. Skordis, T. Zlosnik, *Aether scalar tensor theory: Hamiltonian Formalism*, arXiv:2307.15126.
6. A. Barreira et al., *K-mouflage gravity models that pass Solar System and cosmological constraints*, arXiv:1504.01493.
7. P. Brax, P. Valageas, *Non-screening of the Cosmological Background in K-mouflage modified gravity*, arXiv:1806.09414.

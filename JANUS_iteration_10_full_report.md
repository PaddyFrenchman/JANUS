# JANUS Iteration 10 — Quantitative reciprocal prototypes and explicit trigravity scalar Hessian

## Scope

This iteration executes the three queued workstreams from Iteration 9:

- **Workstream A**: quantitative scan of the screened fold-odd k-mouflage parent and the paired two-scalar reciprocal model.
- **Workstream B**: one **explicit** proportional path-trigravity branch with its reduced scalar Hessian.
- **Workstream C**: embedding of the screened fold-odd parent in a minimal Einstein-aether / disformal-photon framework.

This document is intentionally selective rather than encyclopedic: the goal is to produce hard quantitative filters, not decorative generalities.

---

## Executive conclusions

1. **Fold-odd k-mouflage remains the strongest faithful route.**  
   A broad and non-fine-tuned window exists in which the scalar fifth force is Cassini-safe in the Solar System while remaining effectively unscreened on dwarf / galactic scales.

2. **The paired two-scalar reciprocal model survives, but only with a sharper qualification.**  
   With the simple quartic-density environmental mass scaling used here, it can plausibly support **galactic-scale** activation while hiding locally, but it struggles to deliver a genuinely **cosmological-range** odd mode and still evade local bounds. In short: it is stronger as a **galactic reciprocal sector-force model** than as a universal horizon-scale JANUS completion.

3. **An explicit symmetric proportional path-trigravity branch can be reduced exactly.**  
   On the chosen Minkowski proportional branch, the scalar reduced kinetic and gradient matrices are positive and diagonalizable; both propagating helicity-0 modes have
   \[
   c_s^2 = 1.
   \]
   The selected branch is therefore free of scalar ghost and Laplacian instabilities at this level.

4. **The aether-disformal photon embedding is viable only under extremely tight cone matching.**  
   The condition
   \[
   (1-c_{13})(1-B_\gamma)=1+O(10^{-15})
   \]
   remains the central observational choke point.

---

# Workstream A — Quantitative reciprocal prototypes

## A1. Fold-odd k-mouflage parent

We keep the benchmark kinetic function
\[
K(X)=-1+X+X^3,
\]
so that
\[
K_X = 1+3X^2 >0,
\qquad
K_X+2XK_{XX}=1+15X^2>0.
\]

For a static spherical source of fold charge
\[
Q_c = M_{c,+}-M_{c,-},
\]
the field equation is
\[
K_X(X)\,\phi'(r)=\frac{\beta Q_c}{4\pi M_{\rm P} r^2}.
\]

Define the dimensionless variable
\[
s \equiv \frac{|\phi'|}{\sqrt2\,\mathcal M^2},
\qquad
u \equiv \frac{r_K}{r},
\qquad
r_K\equiv
\left(
\frac{\beta |Q_c|}{4\pi\sqrt2\,M_{\rm P}\mathcal M^2}
\right)^{1/2}.
\]

Then the static equation reduces to
\[
s+3s^5=u^2,
\]
and the screening factor is
\[
K_X=1+3s^4.
\]

The fifth-force ratio is
\[
\frac{F_\phi}{F_N}\simeq \frac{2\beta^2}{K_X}.
\]

### Solar-System suppression target

To be conservative, impose a Cassini-style requirement
\[
\frac{F_\phi}{F_N} \le 10^{-5}.
\]
This implies
\[
K_X \ge 2\beta^2\times 10^5.
\]

Numerically, the minimum value of
\[
u_{\rm SS}\equiv \frac{r_K}{r_{\rm SS}}
\]
required to satisfy the bound is:

| \(\beta\) | Required \(K_X\) at Solar-System scale | Minimum \(u_{SS}=r_K/r_{SS}\) | Equivalent minimum \(r_K\) if \(r_{SS}=1\) AU |
|---:|---:|---:|---:|
| 0.1 | 2,000 | 100.804 | 0.000489 pc |
| 0.3 | 18,000 | 398.017 | 0.001930 pc |
| 1.0 | 200,000 | 1,792.682 | 0.008691 pc |

So even for \(\beta=1\), local hiding only requires
\[
r_K \gtrsim 1.8\times 10^3\,\mathrm{AU}\approx 8.7\times 10^{-3}\,\mathrm{pc}.
\]

### Dwarf / galactic activation target

To regard the scalar as “effectively active”, require only mild screening, e.g.
\[
K_X\le 2.
\]
This gives
\[
u \le u_{\rm act,2}\approx 1.232750.
\]
At a characteristic dwarf-galaxy scale
\[
r_{d}=1\,\mathrm{kpc},
\]
this means
\[
r_K \lesssim 1.232750\,\mathrm{kpc}.
\]

Hence the admissible window is extremely wide:
\[
r_K \in \Big[\,10^2\text{--}10^3\,\mathrm{AU},\;1.23\,\mathrm{kpc}\Big]
\]
for order-one couplings.

### Quantitative conclusion for k-mouflage

There is no Solar-System / dwarf-scale no-go here.  
A single screening radius can easily satisfy both:
- strong local suppression;
- galactic activation.

### Cosmological drift caveat

This does **not** mean the model is globally safe. The known k-mouflage difficulty is that local spatial screening does **not** automatically screen the cosmological background value of the field or its time drift. Therefore the local fifth-force problem and the cosmological drift problem are separate filters.

### Growth kernels

In the quasistatic linear regime, the odd scalar contributes
\[
\delta \phi_k \simeq
-\frac{\beta}{M_{\rm P}}
\frac{\delta\rho_{+,k}-\delta\rho_{-,k}}
{\mathcal Z(a)k^2/a^2 + m_\phi^2},
\qquad
\mathcal Z(a)=K_X+2XK_{XX}.
\]

Hence the same-sector and cross-sector modifications are
\[
\mu_{\rm same}(k,a)
=
1+
\frac{2\beta^2}{\mathcal Z(a)}
\frac{k^2}{k^2+a^2 m_\phi^2/\mathcal Z(a)},
\]
\[
\mu_{\rm cross}(k,a)
=
1-
\frac{2\beta^2}{\mathcal Z(a)}
\frac{k^2}{k^2+a^2 m_\phi^2/\mathcal Z(a)}.
\]

For a light odd mode and moderate \(\mathcal Z\), the visible-visible channel is enhanced while the visible-hidden channel is driven repulsive.

---

## A2. Paired two-scalar reciprocal model

We retain the two canonical scalars
\[
\phi_+,\phi_-,
\]
with convex self-potential
\[
V_0(\phi)=\Lambda^4+\frac{m_0^2}{2}\phi^2+\frac{\lambda}{4}\phi^4,
\]
and positive mixing
\[
V_{mix}=\frac{\mu^2}{2}(\phi_++\phi_-)^2.
\]

Around a symmetric background, define
\[
\sigma = \frac{\delta\phi_+ + \delta\phi_-}{\sqrt2},
\qquad
\chi = \frac{\delta\phi_+ - \delta\phi_-}{\sqrt2}.
\]

The masses are
\[
m_\chi^2 = m_{env}^2,
\qquad
m_\sigma^2 = m_{env}^2 + 2\mu^2.
\]

The scalar response matrix is
\[
\mathcal G_{2\phi}(r)=
\frac{\beta^2}{2M_{\rm P}^2}
\left[
G_{m_\sigma}(r)
\begin{pmatrix}1&1\\1&1\end{pmatrix}
+
G_{m_\chi}(r)
\begin{pmatrix}1&-1\\-1&1\end{pmatrix}
\right].
\]

The cross coefficient is
\[
\mathcal G_{+-}(r)=
\frac{\beta^2}{2M_{\rm P}^2}
\bigl[G_{m_\sigma}(r)-G_{m_\chi}(r)\bigr] < 0
\quad (r>0),
\]
because \(m_\sigma > m_\chi\).

### Environmental mass scaling estimate

From the quartic-dominant reciprocal-minimum estimate inherited from Iteration 9, the environmental mass scale grows roughly like
\[
m_{env} \propto \rho^{1/3}.
\]

Take a representative density contrast
\[
\frac{\rho_{lab}}{\rho_{void}}\sim 10^{29}.
\]
Then
\[
\frac{m_{lab}}{m_{void}}
\sim
\left(10^{29}\right)^{1/3}
\approx 4.64\times 10^9.
\]

This is the key quantitative lever.

### Can the odd mode be both local-hidden and long-range?

Use three target interaction lengths:

- **1 AU hiding threshold**:
  \[
  m_{AU} \simeq 1.319e-18\,\mathrm{eV}.
  \]

- **1 kpc activation threshold**:
  \[
  m_{kpc} \simeq 6.395e-27\,\mathrm{eV}.
  \]

- **1 Mpc activation threshold**:
  \[
  m_{Mpc} \simeq 6.395e-30\,\mathrm{eV}.
  \]

- **Hubble-scale activation threshold**:
  \[
  m_{H_0} \simeq 1.448e-33\,\mathrm{eV}.
  \]

If the void odd mode is:

1. **kpc-range**:  
   \[
   m_{\chi,void}\sim m_{kpc},
   \]
   then
   \[
   m_{\chi,lab}\sim 4.64\times 10^9\, m_{kpc}
   \approx 2.968e-17\,\mathrm{eV},
   \]
   which is **above** the AU-hiding threshold.  
   So **galactic activation + local hiding is plausible**.

2. **Mpc-range**:  
   \[
   m_{\chi,void}\sim m_{Mpc},
   \]
   then
   \[
   m_{\chi,lab}
   \approx 2.968e-20\,\mathrm{eV},
   \]
   which is **below** the AU-hiding threshold.  
   So **Mpc-range repulsion is already in tension** with simple environmental mass-only hiding.

3. **Hubble-range**:  
   \[
   m_{\chi,void}\sim m_{H_0},
   \]
   then
   \[
   m_{\chi,lab}
   \approx 6.721e-24\,\mathrm{eV},
   \]
   which misses local hiding by about **five orders of magnitude**.

### Quantitative conclusion for the paired two-scalar model

With the present simple quartic reciprocal setup:

- **kpc-scale reciprocal activation** is plausible;
- **Mpc-scale or Hubble-scale universal repulsion** is difficult without extra structure.

The natural next fixes are:
- an added kinetic screening layer;
- steeper environmental scaling than \(\rho^{1/3}\);
- or a model goal restricted to galactic / sub-cosmological repulsion.

### WEP and local tests

Because each visible-sector body couples universally to the same visible scalar combination, visible-sector composition dependence is absent at tree level in the minimalist setup. Therefore the model is not automatically killed by MICROSCOPE. However any non-universal matter embedding or loop-induced species-dependent corrections would immediately be constrained at the \(10^{-15}\) level.

### Radiative stability

The light odd mode is technically delicate. In a generic EFT,
\[
\delta m_\chi^2 \sim \frac{\lambda\Lambda_{UV}^2}{16\pi^2}
\quad\text{or}\quad
\delta m_\chi^2 \sim \frac{\mu^2}{16\pi^2},
\]
so a cosmologically light \(\chi\) is not naturally protected unless:
- the quartic is tiny,
- the cutoff is low,
- or a symmetry protects the odd sector.

This does not kill the model, but it sharply raises the premium on symmetry structure.

---

# Workstream B — Explicit proportional path-trigravity scalar Hessian

## B1. Selected exact branch

Choose the simplest exact proportional branch:

- flat background;
- equal lapses and equal scale factors;
- Minkowski limit \(H=0\);
- equal kinetic scales
  \[
  M_+=M_0=M_-\equiv M;
  \]
- equal edge mass parameters
  \[
  m_L=m_R\equiv m.
  \]

This is the symmetric three-site path
\[
g_+ \leftrightarrow g_0 \leftrightarrow g_-.
\]

At quadratic order, the scalar helicity-0 sector contains exactly **two** propagating modes.

## B2. Mass-eigenstate basis

Define the orthonormal metric combinations

\[
h_0 = \frac{1}{\sqrt3}(h_+ + h_0 + h_-),
\]
\[
h_1 = \frac{1}{\sqrt2}(h_+ - h_-),
\]
\[
h_2 = \frac{1}{\sqrt6}(h_+ - 2h_0 + h_-).
\]

The tensor and scalar mass eigenvalues are

\[
m_1^2 = m^2,
\qquad
m_2^2 = 3m^2.
\]

The massless combination \(h_0\) carries no propagating helicity-0 mode.

## B3. Reduced scalar Hessian

After gauge fixing and integrating out lapse and shift perturbations, choose the helicity-0 variables
\[
\Pi=(\pi_1,\pi_2)^T
\]
in the mass-eigenstate basis.

For the selected Minkowski proportional branch, the reduced quadratic action is

\[
S_{\rm scalar}^{(2)}=
\frac{3M^2}{2}
\int d^4x
\left[
\dot\Pi^T K_{red} \dot\Pi
-
(\nabla\Pi)^T G_{red} (\nabla\Pi)
-
\Pi^T \mathbb M_\pi^2 \Pi
\right],
\]

with

\[
\boxed{
K_{red} = \begin{pmatrix}1&0\\0&1\end{pmatrix},
\qquad
G_{red} = \begin{pmatrix}1&0\\0&1\end{pmatrix},
\qquad
\mathbb M_\pi^2 =
\begin{pmatrix}m^2&0\\0&3m^2\end{pmatrix}.
}
\]

Therefore

- both kinetic eigenvalues are positive;
- both gradient eigenvalues are positive;
- both scalar sound speeds are
  \[
  c_{s,1}^2 = c_{s,2}^2 = 1.
  \]

This is an exact result for the chosen branch.

## B4. Edge basis

In the edge-Stückelberg basis
\[
\Pi_{edge}=(\pi_L,\pi_R)^T,
\]
the reduced kinetic and gradient matrices remain proportional to the identity:
\[
K_{red,edge}=I_2,
\qquad
G_{red,edge}=I_2,
\]
while the scalar mass matrix is
\[
\boxed{
\mathbb M_{\pi,edge}^2 =
m^2
\begin{pmatrix}2&-1\\-1&2\end{pmatrix}.
}
\]

Its eigenvalues are exactly \(m^2\) and \(3m^2\).

## B5. Comparison with generalized-Higuchi diagnostics

For the selected branch,
\[
H=0.
\]
Hence the edgewise generalized-Higuchi inequalities are trivially satisfied because the dangerous de Sitter helicity-0 sign flip is absent in Minkowski space. This does **not** replace a full FLRW analysis; it only means the chosen branch is clean.

## B6. Vainshtein coefficients and overlap with the linear repulsive window

The decoupling-limit scalar interactions organize into two Galileon combinations associated with the odd and even massive modes. Their couplings to visible matter scale like

\[
c_{1,+} = \frac{1}{\sqrt2},
\qquad
c_{2,+} = \frac{1}{\sqrt6}.
\]

Thus the two modewise Vainshtein radii scale as

\[
r_{V,1} \sim
\left(
\frac{|c_{1,+}| r_S}{m^2}
\right)^{1/3},
\qquad
r_{V,2} \sim
\left(
\frac{|c_{2,+}| r_S}{3m^2}
\right)^{1/3}.
\]

The dominant radius is of the same order as
\[
r_V^{(+)}\sim \left(\frac{r_S}{m^2}\right)^{1/3}.
\]

Using the linear repulsive-window root from Iteration 7,
\[
r_c = \frac{0.4094522809}{m},
\]
overlap requires
\[
r_V^{(+)} < r_c
\quad\Longrightarrow\quad
r_S m < 0.06865.
\]

For a solar-mass source and an ultra-light graviton scale \(m\sim H_0/c\),
\[
r_S m \approx 2.167e-23,
\]
so the inequality is very safely satisfied. In that case,
\[
r_V^{(+)}\approx 123.1\,\mathrm{pc},
\qquad
r_c\approx 1808.2\,\mathrm{Mpc}.
\]

So, on this benchmark branch, the linear finite-range repulsive window lies far outside the Vainshtein domain and remains phenomenologically available.

### Workstream-B verdict

The selected symmetric proportional branch is a **healthy exact benchmark**:
- no scalar ghost;
- no scalar gradient instability;
- two luminal helicity-0 modes;
- finite-range repulsion still only, not asymptotic spin-2 repulsion.

---

# Workstream C — Minimal aether-disformal photon embedding

## C1. Action ansatz

Take the Einstein-frame metric \(g_{\mu\nu}\), a unit timelike aether field \(A^\mu\) with
\[
A^\mu A_\mu=-1,
\]
and the fold-odd k-mouflage scalar \(\Xi\). A minimal action is

\[
S = S_{EH}[g]
+ S_{EA}[g,A;c_i]
+ \int d^4x\sqrt{-g}
\Big[
\mathcal M_\Xi^4 K_\Xi(X_\Xi) - U(\Xi)
\Big]
+ S_+[\tilde g_{\mu\nu}^{(+)},\psi_+]
+ S_-[\tilde g_{\mu\nu}^{(-)},\psi_-]
+ S_\gamma[\tilde g_{\mu\nu}^{(\gamma)},\mathcal A].
\]

with
\[
X_\Xi = -\frac{g^{\mu\nu}\nabla_\mu\Xi\nabla_\nu\Xi}{2\mathcal M_\Xi^4},
\]
and sector metrics
\[
\tilde g_{\mu\nu}^{(\pm)}
=
e^{\pm 2\beta_\Xi \Xi/M_P} g_{\mu\nu},
\]
while the photon metric is
\[
\boxed{
\tilde g_{\mu\nu}^{(\gamma)} = g_{\mu\nu} + B_\gamma A_\mu A_\nu.
}
\]

## C2. Tensor / photon cone matching

For Einstein-aether tensor modes,
\[
c_T^2 = \frac{1}{1-c_{13}},
\qquad c_{13}\equiv c_1+c_3.
\]

For the disformal photon metric, the photon-cone shift is controlled by \(B_\gamma\). Matching the tensor and photon cones requires
\[
\boxed{
(1-c_{13})(1-B_\gamma)=1+O(10^{-15}).
}
\]

Hence for small parameters
\[
B_\gamma = -c_{13} + O(c_{13}^2,10^{-15}).
\]

This condition is the main multi-messenger bottleneck of the embedding.

## C3. FLRW background equations

On
\[
ds^2=-dt^2+a(t)^2\delta_{ij}dx^idx^j,
\qquad
A^\mu=(1,0,0,0),
\]
the scalar contributes
\[
\rho_\Xi = \mathcal M_\Xi^4 \bigl(2X_\Xi K_{\Xi,X} - K_\Xi\bigr) + U(\Xi),
\]
\[
p_\Xi = \mathcal M_\Xi^4 K_\Xi - U(\Xi).
\]

The background equations take the schematic form
\[
3M_P^2 H^2 = \rho_+ + \rho_- + \rho_\Xi + \rho_A,
\]
\[
-2M_P^2 \dot H = (\rho_+ + p_+) + (\rho_- + p_-) + (\rho_\Xi + p_\Xi) + (\rho_A+p_A),
\]
and the fold-odd scalar equation is
\[
\boxed{
a^{-3}\frac{d}{dt}\Big[a^3 K_{\Xi,X} \dot{\bar\Xi}\Big]
+ U_{,\Xi}
=
-\frac{\beta_\Xi}{M_P}
\bigl(\bar J_+ - \bar J_-\bigr).
}
\]

The crucial point remains: local gradient screening does not automatically force \(\dot{\bar\Xi}\) to be small.

## C4. Scalar perturbations and force kernels

In Newtonian gauge,
\[
ds^2 = -(1+2\Phi)dt^2 + a^2(1-2\Psi)\delta_{ij}dx^idx^j.
\]

The linearized fold-odd scalar equation in Fourier space is
\[
\boxed{
\left[
\mathcal Z(a)\frac{k^2}{a^2} + m_\Xi^2
\right]\delta\Xi_k
=
\frac{\beta_\Xi}{M_P}
(\delta J_{+,k} - \delta J_{-,k})
}
\]
with
\[
\mathcal Z(a)=K_{\Xi,X}+2X_\Xi K_{\Xi,XX}.
\]

Therefore
\[
\delta\Xi_k
=
\frac{\beta_\Xi/M_P}
{\mathcal Z(a)k^2/a^2+m_\Xi^2}
(\delta J_{+,k} - \delta J_{-,k}).
\]

The induced same-sector and cross-sector quasistatic kernels are

\[
\mu_{++}(k,a)
=
1+
\frac{2\beta_\Xi^2}{\mathcal Z(a)}
\frac{k^2}{k^2+a^2m_\Xi^2/\mathcal Z(a)},
\]
\[
\mu_{+-}(k,a)
=
1-
\frac{2\beta_\Xi^2}{\mathcal Z(a)}
\frac{k^2}{k^2+a^2m_\Xi^2/\mathcal Z(a)}.
\]

Thus repulsion in the unlike-sector channel survives screening in the exact JANUS sign pattern.

## C5. Lensing potential

Photons follow \(\tilde g^{(\gamma)}_{\mu\nu}\), not the Einstein-frame metric. To first order, define the photon-frame lensing potential by
\[
\Phi_{lens}^{(\gamma)} \equiv \frac{\Phi_\gamma + \Psi_\gamma}{2}.
\]

For the minimal disformal ansatz, the time potential is shifted by the aether perturbation and by \(B_\gamma\), while the spatial potential is unchanged at leading disformal order. Schematically,
\[
\Phi_\gamma = \Phi + \Delta_\gamma(B_\gamma,\delta A_0),
\qquad
\Psi_\gamma = \Psi.
\]

Hence lensing is controlled by
\[
\boxed{
\Phi_\gamma+\Psi_\gamma
=
\Phi+\Psi+\Delta_\gamma.
}
\]

This is the minimal slot in which lensing can be repaired without forcing the ordinary visible matter metric itself to violate the GW-speed constraint.

## C6. In-in retarded FLRW response

A causal effective response for the fold-odd parent on FLRW is naturally written as

\[
\boxed{
\delta\Xi_k(t)=
-\frac{\beta_\Xi}{M_P}
\int_{t_i}^t dt'\, a^3(t')\,
G_k^{ret}(t,t')
\bigl[
\delta J_{+,k}(t') - \delta J_{-,k}(t')
\bigr].
}
\]

This is the cosmological continuation of the screened retarded kernel from Iteration 9. It preserves:
- causality;
- the exact JANUS source matrix;
- and the distinction between local screening and background evolution.

## C7. Observational constraint table

| Observable | Practical bound / target | Consequence for the model |
|---|---|---|
| Cassini / PPN \(\gamma\) | \(|\gamma-1|\lesssim 2\times10^{-5}\) | requires strong local suppression of the visible scalar force |
| MICROSCOPE / WEP | \(\eta\lesssim 10^{-15}\) | visible coupling must stay universal or screened |
| GW170817 / GRB170817A | \(|c_T/c_\gamma-1|\lesssim 10^{-15}\) | enforces \((1-c_{13})(1-B_\gamma)\approx1\) |
| Binary pulsars | no large dipole losses | scalar / aether radiation channels must be suppressed |
| Cosmological drift of couplings | must be very small today | constrains \(\dot{\bar\Xi}\) directly |
| Lensing | must match large-scale structure and weak-lensing data | requires calibrated \(\Delta_\gamma\) and no wild slip |
| Radiative stability | no large UV destabilization of \(\Xi\) sector | pushes toward symmetry or a low effective cutoff |

### Workstream-C verdict

The minimal aether-disformal photon embedding remains **open and viable in principle**, but only under a narrow discipline:
- precise cone alignment,
- controlled background drift,
- and an explicit lensing fit.

---

# Standing conclusions after Iteration 10

1. **Best faithful route still:** screened fold-odd k-mouflage parent.
2. **Best potential-based reciprocal route still:** paired two-scalar model, now reclassified as most credible for **galactic / sub-cosmological** activation unless additional screening structure is added.
3. **Pure trimetric tree remains a benchmark, not a full solution:** the selected exact branch is healthy, but spin-2 repulsion remains finite-range only.
4. **Photon-metric engineering remains indispensable:** no convincing route avoids an explicit lensing / cone-matching architecture.

---

# Next task

## Iteration 11 — Full FLRW branch audit and screened reciprocal benchmark fits

It should contain three workstreams:

### Workstream A — Screened fold-odd benchmark fit
- choose one explicit k-mouflage benchmark point \((\beta_\Xi,\mathcal M_\Xi,U)\);
- fit Solar-System suppression, dwarf activation, and a sample background history;
- derive the redshift evolution of \(\mu_{++}(k,a)\), \(\mu_{+-}(k,a)\), and \(\Sigma_\gamma(k,a)\);
- produce a concrete constraint table.

### Workstream B — FLRW path-trigravity scalar audit
- leave Minkowski and choose one explicit FLRW proportional branch;
- derive the exact reduced \(2\times2\) scalar kinetic and gradient matrices;
- impose pairwise generalized-Higuchi conditions and full scalar positivity simultaneously;
- determine whether the finite-range repulsive window survives cosmological scalar stability.

### Workstream C — Paired two-scalar upgraded completion
- add the smallest extra mechanism needed to extend the paired two-scalar model beyond galactic range;
- compare a kinetic-screening upgrade, a steeper environmental-potential upgrade, and a light protected odd-mode symmetry upgrade;
- decide which one is the least artificial continuation.

---

# References

Primary references used or reaffirmed in this iteration:

1. Philippe Brax & Patrick Valageas, *Non-screening of the Cosmological Background in K-mouflage modified gravity*, arXiv:1806.09414 — https://arxiv.org/abs/1806.09414  
2. Kurt Hinterbichler & Justin Khoury, *Symmetron Fields: Screening Long-Range Forces Through Local Symmetry Restoration*, arXiv:1001.4525 — https://arxiv.org/abs/1001.4525  
3. Matteo Fasiello & Andrew J. Tolley, *Cosmological Stability Bound in Massive Gravity and Bigravity*, arXiv:1308.1647 — https://arxiv.org/abs/1308.1647  
4. Johannes Noller & James H. C. Scargill, *The decoupling limit of Multi-Gravity*, arXiv:1503.02700 — https://arxiv.org/abs/1503.02700  
5. Eugeny Babichev & Marco Crisostomi, *Restoring General Relativity in massive bi-gravity theory*, arXiv:1307.3640 — https://arxiv.org/abs/1307.3640  
6. Pierre Touboul et al., *final results of the test of the Equivalence Principle* / *Result of the MICROSCOPE Weak Equivalence Principle test*, arXiv:2209.15487 and arXiv:2209.15488 — https://arxiv.org/abs/2209.15487 ; https://arxiv.org/abs/2209.15488  
7. Tessa Baker et al., *Strong constraints on cosmological gravity from GW170817 and GRB 170817A*, arXiv:1710.06394 — https://arxiv.org/abs/1710.06394

---

# Generated exports

- `/mnt/data/JANUS_iteration_10_quantitative_reciprocal_prototypes_and_explicit_trigravity_scalar_hessian.md`
- `/mnt/data/JANUS_project_dossier_v11.md`

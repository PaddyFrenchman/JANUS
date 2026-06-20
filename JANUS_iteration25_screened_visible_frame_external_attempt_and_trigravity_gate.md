# JANUS — Iteration 25
## Screened covariant visible-frame benchmark, external catalogue execution attempt, and strict path-trigravity scalar-block gate

**Date:** 2026-06-01  
**Status:** completed as a proof-oriented benchmark iteration. No observational detection claim and no full trigravity scalar-stability claim are made.

## Executive verdict

Iteration 25 answers the most immediate Iteration-24 question with a qualified **yes**: the cone-safe visible-frame parent admits an explicit luminal-Horndeski local screening slice.

The declared action is:

```text
S = integral sqrt(-q) [
      (M_P^2/2) F(pi) R[q]
      - 1/2 (grad Xi)^2
      - alpha/2 (grad pi)^2
      + lambda grad(Xi).grad(pi)
      - ((grad pi)^2 Box pi)/(2 Lambda_3^3)
      - U(Xi,pi)
    ]
    + sum_s S_m^(s)[psi_s, exp(2 s beta_Xi Xi/M_P) q].
```

with:

```text
F(pi)=1+sigma pi/M_P,
G4(pi)=M_P^2 F(pi)/2,
G4_X=0,
G5=0.
```

The cubic `G3` operator provides Vainshtein screening while leaving the shared visible conformal cone intact. This is a local screening module, not yet the final JANUS optical theory.

## Workstream A — explicit screened visible-frame benchmark

### A.1 Static spherical branch

After Einstein-frame diagonalisation, and on the local slice where the reciprocal `Xi` mode is treated as independently heavy or screened, the dominant radial scalar equation is:

```text
pi_c' + 2 pi_c'^2/(Lambda_3^3 r) = alpha_E M/(4 pi M_P r^2).
```

The regular asymptotically linear branch is:

```text
pi_c' = (Lambda_3^3 r/4) [ sqrt(1+(r_V/r)^3) - 1 ],
r_V^3 = 2 alpha_E M/(pi M_P Lambda_3^3).
```

Relative to the unscreened scalar response:

```text
S_V(r)=2/[1+sqrt(1+(r_V/r)^3)].
```

Deep inside the Vainshtein radius:

```text
S_V(r) ~= 2 (r/r_V)^(3/2).
```

### A.2 Benchmark

Retain:

```text
sigma             = 41.0
alpha             = 0.8405
lambda            = 0.82
alpha-lambda^2    = 0.1681
Z_E local slice   = 2522.3405
alpha_E^2         = 0.166611129623
r_V Sun           = 100000 AU = 0.48481368111 pc
Lambda_3          = 6.48866666099e-11 eV
```

The unscreened local scalar-tensor prediction remains unacceptable:

```text
|gamma_PPN-1| unscreened = 0.285632676378
```

The cubic branch suppresses it to:

```text
solar limb  : 6.68358184864e-12
1 AU        : 2.10748252372e-08
100 AU      : 2.1073937634e-05
```

The 100-AU value lies below the adopted Cassini measurement scale `2.3e-05`. This demonstrates a local screening window in the declared slice. It is not a complete Solar-System likelihood, and it does not replace pulsar or compact-object tests.

### A.3 Large-scale recovery

For a `10^15 M_sun` structure:

```text
r_V = 0.048481368111 Mpc
S_V(1 Mpc) = 0.999971513449
```

Thus the chosen local screening module can be strongly active around the Solar System while being essentially linear at megaparsec scales. This is the desired scale separation.

### A.4 Two-sector force matrix

The local static scalar force kernel separates into an even screened contribution and the reciprocal odd contribution:

```text
Delta G/G_N =
  2 alpha_E^2 S_pi [[ 1,  1],
                    [ 1,  1]]
+ 2 beta_Xi^2 S_Xi [[ 1, -1],
                    [-1,  1]].
```

The displayed benchmark solves the `pi` screening slice. The nonlinear `Xi` screening law and the coupled `Xi-pi` spherical system remain open.

### A.5 FLRW EFT dictionary

For the declared convention:

```text
M_*^2    = M_P^2 F,
alpha_T  = 0,
alpha_M  = dot(F)/(H F),
H M_*^2 alpha_B = 2 dot(pi) [ X_pi G3_X - G4_pi ].
```

The luminal result is structural. Scalar FLRW health is not yet proven: the full two-scalar kinetic and gradient matrices must be evaluated on a solved branch.

### A.6 Remaining hard gates

- solve the coupled nonlinear `Xi-pi` spherical equations;
- neutron-star scalarisation and binary-pulsar radiation;
- black-hole and causal-horizon regularity;
- radiative closure and cutoff audit after mixing;
- complete large-scale lensing kernel and background evolution;
- matter-profile dependence inside screened bodies.

The post-GW170817 literature is explicit that screening can be partially broken inside matter in broader DHOST-like classes. That issue is not waved away here.

## Workstream B — first external catalogue execution attempt

### B.1 Live attempt result

Iteration 25 upgraded the portable runner to:

```text
janus_iteration25_panstarrs_external_runner_v3.py
```

It now probes the official DR2 stack metadata endpoint, distinguishes DNS, transport, HTTP and payload failures, supports a capped pilot, modest pacing and resume mode.

A live metadata request and one live count request were attempted in the artifact runtime. The runtime could not resolve:

```text
catalogs.mast.stsci.edu
```

Therefore:

```text
retrieved live metadata rows = 0
retrieved live catalogue counts = 0
fabricated counts = 0
```

The failure is recorded in the ledgers. The external runner is ready for execution on a networked machine.

### B.2 Control stack

Before interpreting any density residual, the external pass must join:

1. SFD extinction;
2. Gaia DR3 stellar density and bright-star controls;
3. Pan-STARRS quality and completeness columns;
4. DESI Legacy Surveys DR9 North brick coverage, depth and maskbits;
5. seeing and overlap-aware effective area;
6. the 24 rotated-template and 64 random-centre nulls.

### B.3 Shear overlap boundary

The target remains:

```text
RA  = 336.955960101000 deg
Dec = 36.855359047000 deg
l   = 93.431685534000 deg
b   = -17.657619977000 deg
```

Because `|b|=17.657620 deg < 25 deg`, native UNIONS common-footprint shear coverage must not be assumed. CFIS extensions, UNIONS release masks and HSC public field masks require explicit external queries.

## Workstream C — path-trigravity scalar-block gate

Iteration 25 adds:

```text
janus_iteration25_trigravity_physical_scalar_block_engine.py
```

The engine derives the physical beta1 relative scalar-shift block:

```text
C_LR = beta1 a_L^4 a_R^2 k^2/(N_L a_R+N_R a_L),
Q_shift = [[ C_L,       -C_L,      0],
           [-C_L, C_L + C_R,   -C_R],
           [   0,       -C_R,    C_R]].
```

It projects onto the two relative scalar-shift modes and confirms the diagonal zero mode in the fixture audit.

The active workspace does **not** contain the upstream exact evolving branch CSV. Only the Iteration-24 software fixture is present. Reconstructing a time series from summary minima would fabricate data. The new engine therefore refuses to emit physical `K_red`, `G_red` or `c_s^2` maps until the exact branch and all missing blocks are supplied.

Missing blocks:

- exact evolving branch export;
- three Einstein-Hilbert scalar blocks;
- matter perturbation blocks;
- complete Lorentz sector;
- gauge-invariant map;
- nondynamical Schur reduction;
- `K_red`, `G_red`, `c_s^2`;
- generalized Higuchi, tachyonic and gradient tests.

## Updated ranking after Iteration 25

1. **Visible-frame fold-odd completion with covariant `F(pi)R` parent and cubic-Horndeski local screening slice.** The local scale separation exists. Full coupled and compact-object audits remain open.
2. **Hybrid heavy-even / k-mouflage-odd paired scalar with cone-safe visible-frame embedding.** Still the strongest alternative if the cubic branch fails compact-object tests.
3. **`c_T=1` DHOST or luminal-Horndeski extension beyond the minimal cubic slice.** Relevant for broader screening architectures, with inside-matter gates.
4. **Exact-background path trigravity with physical beta1 block generator.** Importer is strict; full scalar stability remains blocked on missing physical blocks and upstream exact branch data.
5. **Khronometric or aether completion.** Remains possible but burdened by preferred-frame, pulsar and horizon constraints.
6. **Photon-only algebraic slip.** Rejected unless embedded in a universal physical-metric completion.

## Next task — Iteration 26

### Workstream A
Solve the coupled nonlinear `Xi-pi` spherical system, include matter profiles, derive thin-shell or Vainshtein composition laws, compute the full lensing kernel, and run pulsar, neutron-star, horizon and radiative-stability audits.

### Workstream B
Execute the networked Pan-STARRS v3 pass, retrieve metadata, freeze documented filters, join SFD, Gaia and Legacy DR9 North controls, execute nulls, and publish the first measured **residual density** profile without calling it lensing prematurely.

### Workstream C
Recover or regenerate the exact path-trigravity branch CSV, add Einstein-Hilbert, matter and Lorentz blocks, construct gauge invariants, perform the full Schur reduction, and publish physical `K_red`, `G_red` and `c_s^2` maps.

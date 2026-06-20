# JANUS Iteration 40 — Canonical visible-dust reduction, full scalar-Fourier beta1 interaction slice, and external v18 control ingestion

## Executive conclusions

Iteration 40 promotes two previously schematic layers into explicit registries while preserving the publication locks.

1. The qhat-primary branch now has a canonical first-order irrotational visible-dust quadratic action under the universal qhat metric. Its variations reproduce the Euler and continuity rows.
2. The dust conserved charge a^3 rho_m is stable across the declared background fixture to relative drift below 9e-13.
3. The qhat low-k registry is convention-matched and the curved-background Einstein-aether invariant basis is explicit. The complete scalar coefficient map and nonlinear Dirac closure remain incomplete, so physical qhat K_red, G_red and M_red remain withheld.
4. The external handoff advances to v18 with a strict control-ingestion script. The artifact runtime still resolves none of the official MAST hosts, so metadata, control ingestion, null execution and the measured profile remain blocked with zero fabricated values.
5. The path-trigravity beta1 interaction slice is extended through O(epsilon^2) to a scalar Fourier basis containing lapse perturbations, psi modes, E modes and relative scalar shifts chi.
6. The scalar-Fourier interaction slice validates against the exact trace-D matrix-square-root expression with an approximately cubic remainder.
7. The registered interaction-slice Hessian has analytic structural rank seven for positive branch inputs. Raw floating-point rank loss in the extreme early tail is a conditioning warning, not a demonstrated algebraic rank loss.
8. The true trigravity secondary Poisson matrix remains blocked because the full canonical EH-momentum insertion and complete primary functionals have not yet been assembled.

## Workstream A — canonical visible dust under qhat

Use the parent fluid action:

S_m=-integral d4x [sqrt(-qhat) rho(n)+J^mu partial_mu ell],

with rho(n)=m n for pressureless dust.

The scalar quadratic first-order action is registered as:

S_dust^(2)=integral dt d3k a^3 rho_m[-delta_m dot(v_m)-n delta_m+3 zeta dot(v_m)+(p^2/2) v_m^2].

The canonical momentum is:

Pi_v=a^3 rho_m(-delta_m+3 zeta).

Variation gives:

dot(v_m)+n=0,

and:

dot(delta_m)+p^2 v_m-3 dot(zeta)=0.

Audit:

```text
canonical dust rows                    = 32923
maximum |a^3 rho_m relative drift|     = 8.626713801114e-13
low-k registry rows                    = 803
curved-background aether-basis rows    = 803
```

Boundary: the complete curved-background aether scalar coefficient map and nonlinear Dirac chain remain open.

## Workstream B — external v18 control ingestion

The official DR2 stack contract is retained:

- /api/v0.1/panstarrs/dr2/stack
- append /metadata.json
- append /count.json
- radius in degrees

The bundle adds a strict external-controls ingestor which merges measured control tables by tile_id and refuses missing values.

```text
resolved official MAST hosts           = 0
metadata failure class                 = dns
live metadata rows                     = 0
live catalogue counts                  = 0
fabricated values                      = 0
rotated-template nulls                 = 24
random-centre nulls                    = 64
profile emitted                        = false
```

## Workstream C — full scalar-Fourier beta1 interaction slice

Choose a Fourier direction aligned with x and define:

h_I=diag(2 psi_I-2 e_I,2 psi_I,2 psi_I),

e_I=p^2 E_I,

u=p chi.

The registered lapse-linear trace-D slice is:

V=beta a_L^3 sqrt(det(I+h_L))[N_R(1+n_R)+N_L(1+n_L) Tr D],

with:

D=sqrt(gamma_L^-1 gamma_R Q) Q^-1.

The exported O(epsilon^2) functional contains:

- n_L and n_R;
- psi_L and psi_R;
- e_L=p^2 E_L and e_R=p^2 E_R;
- relative shift u=p chi.

Validation:

```text
matrix-validation rows                 = 800
median remainder scaling exponent      = 2.989288198807
maximum relative residual              = 2.700224344891e-04
interaction Hessian rows               = 65846
structural-rank audit rows              = 65846
analytic structural rank               = 7
minimum H_chi_chi                       = 8.318965551251e-94
```

The interaction-slice Hessian determinant factors as:

det H=72 A^3 B^2 C(A+B).

For positive branch inputs it is nonzero. The exceptionally small early-time coefficients remain a strong-conditioning warning.

## Locked gates

Still blocked:

- complete curved-background qhat aether scalar coefficient map;
- joint qhat low-k gravity-scalar-aether-dust matrix under one integration-by-parts convention;
- nonlinear qhat aether Poisson chain and physical Schur reduction;
- complete canonical trigravity EH-momentum insertion;
- true trigravity primary functional derivatives;
- true trigravity secondary Poisson matrix;
- phase-space reduction to exactly two helicity-0 modes;
- physical trigravity K_red, G_red and c_s^2.

## Updated ranking after Iteration 40

1. Universal visible-metric qhat-primary fold-odd optical completion with coupled Xi-pi screening and Einstein-aether benchmark. Canonical visible dust is now explicit; curved-background aether coefficient closure and physical Schur reduction remain open.
2. Hybrid heavy-even / k-mouflage-odd paired scalar with independent optical-slip sector.
3. cT=1 DHOST or broader luminal scalar-tensor optical completion.
4. Exact-background path trigravity. The beta1 scalar-Fourier interaction slice now includes E modes and relative shifts and is validated through O(epsilon^2). The true canonical secondary-Poisson reduction remains open.
5. Khronometric optical completion as benchmark family.
6. Photon-only algebraic slip, rejected unless embedded in a universal physical metric.

## Next queued task

**Iteration 41 — curved-background aether coefficient closure, canonical trigravity Poisson insertion, and external v18 execution**

Workstream A: derive the complete curved-background Einstein-aether scalar coefficient map, assemble the joint qhat low-k quadratic matrix with canonical dust, and retry physical Schur rank closure.

Workstream B: run v18 on a networked machine, ingest measured controls, validate the joined catalogue, execute nulls, and emit the first measured number-density residual profile without calling it lensing.

Workstream C: insert the full scalar-Fourier beta1 interaction slice into the canonical EH Hamiltonian, derive every primary functional derivative including momenta, evaluate the true secondary Poisson matrix, and reduce to exactly two helicity-0 modes before publishing stability maps.

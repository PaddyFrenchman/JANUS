# JANUS Iteration 39 — qhat low-k registry, beta1 path-potential expansion, and external v17 measured-profile attempt

## Executive conclusions

Iteration 39 advances both theory branches without opening either physical publication gate prematurely.

1. The qhat-primary branch now has a normalized low-k background registry, a visible-dust linear constraint scaffold, and a normalization-reduced principal aether momentum-chain registry.
2. The qhat physical Schur map remains withheld because a convention-complete low-k quadratic potential matrix, a canonical visible-matter quadratic action, curved-background aether terms, and the full nonlinear aether Poisson chain remain incomplete.
3. The external catalogue layer advances to v17 with metadata-only mode, checkpoint resume, a strict controls joiner, control validation, null execution, and a first measured-profile attempt. The artifact runtime still cannot resolve official MAST hosts, so no catalogue value is fabricated and no profile is emitted.
4. The trigravity branch now contains an explicit beta1 path-edge potential-density expansion through O(epsilon^2), rather than a schematic potential placeholder.
5. A direct matrix-square-root Monte Carlo validation confirms cubic truncation-error scaling for the O(epsilon^2) beta1 expansion.
6. The scalar-conformal beta1 lapse-primary derivatives and Hessians are exported and scanned for both edges of the recovered path branch.
7. The true trigravity secondary Poisson matrix and phase-space reduction remain blocked until the full Fourier E-mode and relative-shift-dependent primary functionals are complete.

## Workstream A — qhat low-k registry and aether chain

The normalized low-k registry contains:

- H^2
- dot(H)
- epsilon_H=-d ln H/dN
- visible-dust density
- Lambda contribution
- Xi contribution
- pi contribution
- closure residual

Visible dust is registered through:

- delta_rho_m=rho_m delta_m
- dot(delta_m)+p^2 v_m-3 dot(zeta)=0
- dot(v_m)+n=0

The normalization-reduced longitudinal aether momentum map is:

Pi_u=MP^2 a^3 c14 p^2(dot(u_A)+n),

with inversion:

dot(u_A)=Pi_u/(MP^2 a^3 c14 p^2)-n.

Audit:

```text
qhat low-k rows                       = 803
aether-chain rows                     = 32923
maximum background closure residual  = 4.656612873077e-08
```

Boundary: these rows are explicit registries, not the final physical qhat mass matrix.

## Workstream B — external v17

```text
resolved official MAST hosts          = 0
metadata failure class                = dns
live metadata rows                    = 0
live catalogue counts                 = 0
fabricated values                     = 0
profile emitted                       = false
rotated-template nulls                = 24
random-centre nulls                   = 64
```

## Workstream C — explicit beta1 edge-density expansion

For one path edge:

V_beta1=beta[sqrt(gamma_L) N_R+sqrt(gamma_L) N_L Tr sqrt(gamma_L^-1 gamma_R)].

Its homogeneous limit is:

V_beta1=beta[N_R a_L^3+3 N_L a_L^2 a_R].

For:

gamma_L=a_L^2(I+h_L),
gamma_R=a_R^2(I+h_R),

define:

d1=Tr(h_L)/2,
d2=(Tr h_L)^2/8-Tr(h_L^2)/4,
A1=h_R-h_L,
A2=h_L^2-h_L h_R,
t1=Tr(A1)/2,
t2=Tr(A2)/2-Tr(A1^2)/8.

Then:

V_beta1^(2)=beta a_L^3{N_R[1+n_R+d1+d2+n_R d1]+N_L(a_R/a_L)[3+t1+3d1+t2+d1 t1+3d2+n_L(3+t1+3d1)]}.

Validation:

```text
matrix-validation rows                 = 800
median residual scaling exponent       = 2.997811493777
maximum tested epsilon                 = 3.000000000000e-02
maximum relative residual              = 7.424773773206e-05
```

The fitted exponent is close to three, as required for the remainder of a second-order expansion.

## Scalar-conformal beta1 derivative registry

For:

gamma_I=a_I^2 exp(2 psi_I) delta_ij,
N_I=Nbar_I(1+n_I),

the second-order density is exported together with its lapse-primary derivatives and Hessian.

```text
background edge-Hessian rows           = 1606
minimum Hessian rank                    = 0
maximum Hessian rank                    = 4
minimum singular value                  = 2.652631505107e-52
```

Boundary: this is a scalar-conformal subsector registry, not a physical stability Hessian.

## Locked gates

Still blocked:

- physical qhat K_red, G_red and M_red;
- convention-complete qhat low-k quadratic assembly;
- canonical visible-matter quadratic action;
- complete nonlinear aether Dirac chain;
- complete trigravity Fourier scalar primary functionals;
- true trigravity secondary Poisson matrix;
- phase-space reduction to exactly two helicity-0 modes;
- physical trigravity K_red, G_red and c_s^2.

## Updated ranking after Iteration 39

1. Universal visible-metric qhat-primary fold-odd optical completion with coupled Xi-pi screening and Einstein-aether benchmark. Low-k background, visible dust, and normalization-reduced aether chain registries are explicit; physical nonlinear rank closure remains open.
2. Hybrid heavy-even / k-mouflage-odd paired scalar with independent optical-slip sector.
3. cT=1 DHOST or broader luminal scalar-tensor optical completion.
4. Exact-background path trigravity. The beta1 edge density is now explicitly expanded through O(epsilon^2) and validated; full secondary-Poisson reduction remains open.
5. Khronometric optical completion as benchmark family.
6. Photon-only algebraic slip, rejected unless embedded in a universal physical metric.

## Next queued task

**Iteration 40 — canonical visible-matter qhat reduction, full scalar beta1 Fourier functionals, and external control ingestion**

Workstream A: assemble a canonical visible-matter quadratic action under the qhat metric, complete convention-matched low-k scalar potentials, derive the curved-background aether lower-derivative chain, and retry physical Schur rank closure.

Workstream B: execute v17 on a networked machine, ingest metadata-backed controls, run the joined profile pipeline and null suite, and emit the first measured number-density residual profile without calling it lensing.

Workstream C: extend the beta1 edge expansion to the complete scalar Fourier basis including E modes and relative shifts, derive every primary functional derivative, evaluate the true secondary Poisson matrix, and reduce to exactly two helicity-0 modes before publishing stability maps.

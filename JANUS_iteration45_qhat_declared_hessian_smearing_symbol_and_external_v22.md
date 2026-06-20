# JANUS Iteration 45 — action-derived qhat declared Hessian, factorized trigravity smearing symbol, and external v22 metadata freeze

## Executive conclusions

Iteration 45 turns the previous row ledgers into two sharper symbolic objects while preserving the physical publication locks.

1. The qhat-primary branch now has one action-derived symbolic quadratic density for the declared Einstein-Hilbert, longitudinal-aether and Xi-pi subset.
2. Its 10x10 Hessian is exported explicitly and scanned across the full (N,k) grid. The n,s auxiliary block retains rank two throughout the scan.
3. The linearized Dirac proxy built from the auxiliary-preservation Jacobian also retains rank two across the complete grid.
4. The retained longitudinal-aether benchmark exposes a frozen-metric proxy cone speed squared c123/c14=100000. This is not the final physical scalar speed after mixing and constraint elimination, but it is a mandatory retuning warning before phenomenological use.
5. The qhat physical Schur map remains blocked because background-cancelled mass rows, the nonlinear longitudinal-aether lower-derivative Hamiltonian, curved-background Poisson brackets, and the full physical degree count remain incomplete.
6. The trigravity branch now has an explicit factorized smearing derivative operator D_smear=i diag(p_left,p_right) B and a weighted path-incidence symbol L_smear=B^T W B.
7. The smearing symbol retains one exact common mode and two positive relative directions across all recovered-branch rows.
8. The trigravity physical gate remains blocked because the complete distributional contractions, full EH scalar-Fourier insertion, true secondary-Poisson matrix, and two-helicity-0 phase-space reduction remain incomplete.
9. The external lane advances to v22 with a metadata-backed filter-freeze stage. Counts are refused unless live metadata exposes the requested nDetections field. Artifact-runtime DNS remains unavailable, so no live profile is emitted and no value is fabricated.

## Workstream A — action-derived qhat declared Hessian

Use the declared variables:

- coordinates: zeta, delta_Xi, delta_pi, u_A
- velocities: dot_zeta, dot_delta_Xi, dot_delta_pi, dot_u_A
- auxiliaries: n, s

Define:

- X=dot(zeta)-H n
- q=p^2 u_A
- y=s+q

The declared quadratic density is generated from:

### Einstein-Hilbert

L_EH=-6 X^2-4 X s+2 p^2 zeta^2+4 p^2 n zeta.

### Longitudinal aether

L_A=
-c13[3 X^2-2 X(s+p^2 u_A)+(s+p^2 u_A)^2]
-c2[3 X-(s+p^2 u_A)]^2
+c14 p^2[dot(u_A)+n]^2.

### Xi-pi effective subset

L_Xipi=
Z_Xi dot(delta_Xi)^2
+Q_pi dot(delta_pi)^2
-2 lambda dot(delta_Xi)dot(delta_pi)
-K_Xi p^2 delta_Xi^2
-C_pi p^2 delta_pi^2
+2 lambda p^2 delta_Xi delta_pi.

Audit:

```text
qhat declared-Hessian rows                   = 32923
auxiliary rank-two rows                      = 32923
linearized Dirac-proxy rank-two rows         = 32923
minimum |det C_aux|                          = 1.120921232822e+01
minimum auxiliary singular value             = 1.164682844478e+00
minimum declared pre-Schur kinetic eigenvalue = -7.151614370149e-15
minimum known static-subset eigenvalue        = -9.747169151422e+17
```

Boundary: canonical dust remains a separate first-order chain. The action-derived subset is explicit, but it is not the complete low-k Hessian and not the physical Schur reduction.

## Frozen-metric longitudinal cone-risk flag

In the frozen-metric limit:

L_u=(M_P^2 a^3/2)[c14 p^2 dot(u_A)^2-c123 p^4 u_A^2].

The proxy speed squared is:

c_u,proxy^2=c123/c14=100000.

Interpretation: this is a stiff proxy cone. It is not the final physical scalar cone after mixing and constraint elimination, but the retained parameter slice should be retuned before phenomenological use.

## Workstream B — external v22 metadata-backed filter freeze

The official DR2 stack contract remains:

- service base: https://catalogs.mast.stsci.edu/api/v0.1/panstarrs
- stack path: /panstarrs/dr2/stack
- append /count or /count.json
- append /metadata or /metadata.json
- metadata endpoint uses GET
- RA and Dec are decimal values
- radius is in degrees
- documented radius range: 0 < radius <= 1.0 degrees

Iteration 45 inserts a metadata-backed filter-freeze stage:

1. network preflight
2. live metadata probe
3. filter freeze only if live metadata exposes nDetections
4. checkpointed counts
5. measured-control audit
6. measured-control ingestion
7. counts-controls join
8. number-density profile
9. null-suite execution

Audit:

```text
resolved official MAST hosts             = 0
metadata failure class                   = dns
live metadata rows                       = 0
live catalogue counts                    = 0
fabricated values                        = 0
rotated-template nulls                   = 24
random-centre nulls                      = 64
profile emitted                          = false
```

Boundary: any future emitted profile is a number-density residual, not a lensing detection.

## Workstream C — factorized trigravity smearing symbol

Retain the path incidence matrix:

B=[[1,-1,0],[0,1,-1]].

Define the smearing derivative factor:

D_smear=i diag(p_left,p_right) B.

Use positive background response weights:

w_left=(p_left ||R_left||)^2,

w_right=(p_right ||R_right||)^2.

Then:

L_smear=B^T diag(w_left,w_right) B.

The exact common mode is:

(1,1,1).

Stable relative eigenvalues:

lambda_plus=w_left+w_right+sqrt(w_left^2-w_left w_right+w_right^2),

lambda_minus=3 w_left w_right/lambda_plus.

Audit:

```text
factorized smearing-symbol rows          = 16863
rank-two rows                            = 16863
positive-relative-mode rows              = 16863
minimum relative mode minus              = 2.743791654678e-10
minimum relative mode plus               = 4.717626702690e-03
maximum |numeric common mode|            = 2.696573734283e-03
maximum exact common-vector residual     = 1.953125000000e-03
```

Interpretation: the factorized graph symbol retains one exact common mode and two positive relative directions. Numerical common-mode drift remains conditioning noise in the extreme branch tail.

Boundary: this is not the true field-theory secondary-Poisson matrix.

## Locked gates

Still blocked:

- complete qhat background-cancelled gravity-scalar-dust mass rows;
- nonlinear longitudinal-aether lower-derivative Hamiltonian;
- complete curved-background aether Poisson brackets;
- qhat first-/second-class classification and physical degree count;
- physical qhat K_red, G_red, M_red and scalar cone;
- complete trigravity distributional smearing contractions;
- full scalar-Fourier EH insertion;
- true trigravity secondary-Poisson matrix;
- exact two-helicity-0 phase-space reduction;
- physical trigravity K_red, G_red and c_s^2;
- live Pan-STARRS number-density residual profile.

## Updated ranking after Iteration 45

1. Universal visible-metric qhat-primary fold-odd optical completion with coupled Xi-pi screening and Einstein-aether benchmark. The declared symbolic Hessian and linearized Dirac proxy are explicit. The current longitudinal parameter slice now carries a stiff-cone retuning flag, and the nonlinear physical reduction remains open.
2. Hybrid heavy-even / k-mouflage-odd paired scalar with independent optical-slip sector.
3. cT=1 DHOST or broader luminal scalar-tensor optical completion.
4. Exact-background path trigravity. The factorized smearing symbol retains one exact common mode and two positive relative directions. The true secondary-Poisson matrix and two-helicity-0 reduction remain open.
5. Khronometric optical completion as benchmark family.
6. Photon-only algebraic slip, rejected unless embedded in a universal physical metric.

## Next queued task

**Iteration 46 — qhat cone retuning and nonlinear constraint classification, full trigravity distributional contraction, and external v22 execution**

Workstream A: search a cone-safer qhat aether parameter slice, re-run the action-derived Hessian, derive the nonlinear longitudinal-aether lower-derivative Hamiltonian, classify first- and second-class constraints, and publish physical matrices only if the physical degree count closes.

Workstream B: execute the v22 shell runbook on a networked machine, freeze metadata-backed filters, ingest measured controls, validate the joined catalogue, execute nulls, and emit the first measured number-density residual profile without calling it lensing.

Workstream C: evaluate the complete trigravity distributional smearing contractions and EH scalar-Fourier insertion, construct the true secondary-Poisson matrix, and reduce phase space to exactly two helicity-0 modes before publishing stability maps.

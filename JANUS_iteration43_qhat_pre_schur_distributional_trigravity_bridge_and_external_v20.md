# JANUS Iteration 43 — coupled qhat pre-Schur chain, trigravity distributional-symbol bridge, and external v20 network handoff

## Executive conclusions

Iteration 43 advances the two theory branches into rank-aware bridge calculations while preserving the physical publication locks.

1. The qhat-primary branch now has a normalized coupled lapse-shift-dust auxiliary chain that retains the canonical first-order dust structure.
2. The 3x3 auxiliary-chain Jacobian is algebraically solvable across the complete sampled (N,k) grid.
3. A candidate principal-plus-braiding kinetic Schur subset is nonnegative within the declared numerical tolerance across the full scan. This is a pre-Schur benchmark, not the physical qhat K_red matrix.
4. The physical qhat publication gate remains blocked because the complete low-k potential matrix, nonlinear aether Dirac chain, and physical degree count remain incomplete.
5. The trigravity branch now has an explicit distributional primary-bracket registry: the Einstein-Hilbert Dirac algebra, the interaction cross-bracket template, and the weighted path-graph relative-symbol matrix.
6. The weighted path symbol retains one exact common mode and two positive relative modes across the recovered branch.
7. The early-time relative mode remains extremely soft, preserving the strong-conditioning warning.
8. The external catalogue lane advances to v20 with a strict shell runbook, control audit, joined-table gate, density-profile pipeline, and null executor. Artifact-runtime DNS remains blocked, so zero catalogue values are fabricated and no measured profile is emitted.

## Workstream A — coupled qhat low-k pre-Schur auxiliary chain

Retain the longitudinal-aether variables from Iteration 42:

- X=dot(zeta)-H n
- s=(k^2/a^2)B
- q=p^2 u_A

Retain the canonical dust action from Iteration 40:

S_dust^(2)=integral a^3 rho_m[-delta_m dot(v_m)-n delta_m+3 zeta dot(v_m)+(p^2/2)v_m^2].

Use the normalized auxiliary-chain variables:

- n=deltaN
- s=(k^2/a^2)B
- delta_m

The constraint rows are:

- C_n=C_nn n+C_ns s-rho_m delta_m+velocity and field sources=0
- C_s=C_ns n+C_ss s+velocity and longitudinal-aether field sources=0
- E_delta=n+dot(v_m)=0
- E_v=dot(delta_m)+p^2 v_m-3 dot(zeta)=0

The normalized chain Jacobian is:

J_chain=
[[C_nn,C_ns,-rho_m],
 [C_ns,C_ss,0],
 [1,0,0]].

Audit:

```text
qhat pre-Schur scan rows                    = 32923
rank-three auxiliary-chain rows            = 32923
minimum |det J_chain|                       = 3.644203027091e-08
minimum J_chain singular value              = 1.116183144424e-08
candidate kinetic-subset nonnegative rows   = 32923
minimum candidate kinetic-subset eigenvalue = -3.432227703852e-15
```

Interpretation: the normalized auxiliary chain is solvable throughout the sampled grid. The tiny negative candidate kinetic-subset minimum is below the declared numerical tolerance and is not treated as a physical instability.

Boundary: this is not the physical qhat Schur reduction.

## Workstream B — external v20 network handoff

Official Pan-STARRS documentation confirms:

- GET or POST catalogue access;
- DR2 stack path /panstarrs/dr2/stack;
- append /count for count queries;
- append /metadata for column metadata;
- metadata endpoint uses GET;
- RA, Dec and radius cone searches use decimal coordinates, with radius in degrees for the catalogue-search examples.

Iteration 43 packages an eight-step shell runbook:

1. network preflight;
2. metadata probe;
3. checkpointed count execution;
4. measured-control audit;
5. measured-control ingestion;
6. counts-controls join;
7. number-density profile pipeline;
8. null-suite execution.

Audit:

```text
resolved official MAST hosts                = 0
metadata failure class                      = dns
live metadata rows                          = 0
live catalogue counts                       = 0
fabricated values                           = 0
rotated-template nulls                      = 24
random-centre nulls                         = 64
profile emitted                             = false
```

Boundary: any future output remains a number-density residual, not a lensing detection.

## Workstream C — trigravity distributional-bracket bridge

Register the Einstein-Hilbert Dirac algebra:

- {C_I[N],C_I[M]}=R_I[gamma_I^ij(N partial_j M-M partial_j N)]
- {R_I[xi],C_I[N]}=C_I[Lie_xi N]
- {R_I[xi],R_I[eta]}=R_I[[xi,eta]]

For the beta1 path interaction, retain the cross-bracket template:

{C_I^EH[N],V_path[M]}
=
integral (delta C_I^EH[N]/delta pi_I^ab)
         (delta V_path[M]/delta gamma_I,ab),

with antisymmetrization under exchanged entries.

Extract the weighted path-graph symbol:

B=[[1,-1,0],[0,1,-1]],

W=diag(w_left,w_right),

L=B^T W B.

The common mode is:

(1,1,1).

Stable relative-symbol eigenvalues are:

lambda_plus=w_left+w_right+sqrt(w_left^2-w_left w_right+w_right^2),

lambda_minus=3 w_left w_right/lambda_plus.

Audit:

```text
distributional-symbol rows                  = 16863
analytic rank-two rows                      = 16863
positive-relative-mode rows                 = 16863
minimum relative mode minus                 = 1.247844832688e-93
minimum relative mode plus                  = 1.343392750720e-31
maximum |numerical common mode|             = 2.862440562357e-07
```

Interpretation: one exact common mode and two positive relative modes survive across the branch. The very soft early-time relative mode remains a conditioning and possible strong-coupling warning.

Boundary: this is an interaction-slice graph-symbol bridge, not the true field-theory secondary-Poisson matrix.

## Locked gates

Still blocked:

- complete convention-matched qhat low-k potential matrix;
- nonlinear qhat aether primary-secondary Dirac chain;
- full qhat rank-aware Schur elimination and physical degree count;
- explicit trigravity distributional cross-bracket evaluation;
- true trigravity secondary-Poisson matrix;
- phase-space reduction to exactly two helicity-0 modes;
- physical trigravity K_red, G_red and c_s^2;
- measured Pan-STARRS number-density residual profile.

## Updated ranking after Iteration 43

1. Universal visible-metric qhat-primary fold-odd optical completion with coupled Xi-pi screening and Einstein-aether benchmark. The normalized lapse-shift-dust pre-Schur chain is solvable and the candidate kinetic subset is nonnegative within tolerance; the physical reduction remains open.
2. Hybrid heavy-even / k-mouflage-odd paired scalar with independent optical-slip sector.
3. cT=1 DHOST or broader luminal scalar-tensor optical completion.
4. Exact-background path trigravity. The global beta1 path derivative registry and distributional graph-symbol bridge retain one common mode plus two positive relative modes; the true field-theory secondary-Poisson matrix remains open.
5. Khronometric optical completion as benchmark family.
6. Photon-only algebraic slip, rejected unless embedded in a universal physical metric.

## Next queued task

**Iteration 44 — complete qhat low-k potential insertion, explicit trigravity cross-brackets, and external v20 network execution**

Workstream A: insert all convention-matched qhat low-k potential rows, complete the nonlinear aether auxiliary chain, evaluate the full rank-aware Schur complement, and publish physical matrices only if the physical degree count closes.

Workstream B: execute the v20 shell runbook on a networked machine, ingest measured controls, validate the joined catalogue, run nulls, and emit the first measured number-density residual profile without calling it lensing.

Workstream C: evaluate the trigravity interaction cross-brackets explicitly in the scalar-Fourier convention, construct the true field-theory secondary-Poisson matrix, and reduce phase space to exactly two helicity-0 modes before publishing stability maps.

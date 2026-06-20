# JANUS Iteration 47 — cone-safer qhat Hamiltonian subset, normalized trigravity distributional edge-chain contractions, and external v24 execution harness

## Executive conclusions

Iteration 47 advances the three active JANUS workstreams while preserving the hard publication boundaries.

1. The qhat-primary branch now has a cone-safer declared-subset longitudinal-aether Hamiltonian using the stored Iteration-46 retuning:
   c13=0, c2=1e-3, c14=1e-3 and c123=1e-3.
2. The frozen-metric longitudinal proxy speed is therefore c123/c14=1, replacing the earlier inherited proxy stiffness c_u^2=1e5.
3. The declared Xi-pi-u_A principal subset passes across all sampled rows, and the known lapse-shift auxiliary subset remains rank two across the complete scan.
4. This does not unlock the physical qhat Schur map: the nonlinear longitudinal-aether lower-derivative Hamiltonian, curved-background Poisson brackets, constraint classification and mixed causal cone remain incomplete.
5. The trigravity branch now has a normalized Fourier distributional edge-chain contraction registry derived from the inherited two-edge relative-shift stiffness rows.
6. The tree graph retains two relative edge modes and one common diagonal zero mode. The antisymmetric four-constraint edge-chain skeleton has analytic structural rank four wherever both edge amplitudes are nonzero.
7. The extreme early-time edge imbalance is now quantified: the maximum conditioning ratio exceeds 8e61. Numeric rank erosion in this tail is a conditioning warning, not a proof of algebraic rank loss.
8. The true trigravity secondary-Poisson matrix remains blocked because complete unnormalized distributional contractions and the full scalar-Fourier Einstein-Hilbert canonical insertion remain incomplete.
9. The external lane advances to v24 with live metadata SHA-256 freeze, exact query-contract freeze, measured-control audit, checkpointed counts, join, profile, null-suite and publication gate.
10. The artifact runtime still resolves zero official MAST hosts. It emits zero fabricated values and no measured profile.

## Provenance bridge

The numerical fixture base is the complete packaged Iteration-42 runtime snapshot. The declared qhat retuning, trigravity phase-space boundary and external-v23 freeze requirements are applied from the stored Iteration-43-to-46 standing conclusions.

This bridge is exported in:

`JANUS_iteration47_standing_state_bridge_43_46.json`

## Workstream A — cone-safer qhat declared-subset Hamiltonian

Retain:

- c1=1e-8
- c2=1e-3
- c3=-1e-8
- c13=0
- c14=1e-3
- c123=1e-3
- implied c4=0.00099999

The declared frozen-metric longitudinal slice is:

L_u=(M_P^2 a^3/2)[c14 p^2(dot(u_A)+n)^2-c123 p^4 u_A^2].

Canonical momentum:

Pi_u=M_P^2 a^3 c14 p^2(dot(u_A)+n).

Velocity inversion:

dot(u_A)=Pi_u/(M_P^2 a^3 c14 p^2)-n.

Declared-subset Hamiltonian:

H_u=Pi_u^2/(2 M_P^2 a^3 c14 p^2)-n Pi_u+(M_P^2 a^3/2)c123 p^4 u_A^2.

Audit:

```text
qhat declared-subset rows                = 32923
principal passing rows                   = 32923
known auxiliary rank-two rows            = 32923
minimum |det C_aux|                      = 2.802303082055e+00
minimum Kdyn eigenvalue                  = 2.478752176666e-14
minimum Gdyn eigenvalue                  = 6.144212353328e-25
frozen-metric proxy speed squared        = 1.000000000000
```

Boundary: this is a declared subset, not the complete nonlinear Hamiltonian or physical scalar-cone certificate.

## Workstream B — external v24 harness

The official DR2 stack contract is retained:

- service base: https://catalogs.mast.stsci.edu/api/v0.1/panstarrs
- stack route: /panstarrs/dr2/stack
- append /metadata or /metadata.json
- append /count or /count.json
- metadata uses GET
- RA and Dec are decimal values
- radius is in degrees

Authorized query contract:

```json
{"nDetections.gte": 2}
```

The v24 runbook has ten stages:

1. network preflight;
2. live metadata-schema SHA-256 freeze;
3. exact query-contract freeze;
4. checkpointed counts;
5. measured-control audit;
6. measured-control ingestion;
7. counts-controls join;
8. number-density profile;
9. null-suite execution;
10. publication gate.

Runtime audit:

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

Boundary: any emitted profile remains a number-density residual, not a lensing detection.

## Workstream C — normalized trigravity distributional edge-chain registry

Use the path graph:

g_plus <-> g_0 <-> g_minus.

Incidence matrix:

B=[[1,-1,0],[0,1,-1]].

Fourier smearing derivative symbol:

D(k)=i k.

Raw edge amplitudes:

kappa_left=|k| H_chi_left_chi_left,

kappa_right=|k| H_chi_right_chi_right.

Normalize:

hat(kappa)_e=kappa_e/max(kappa_left,kappa_right).

The candidate antisymmetric four-chain skeleton in basis:

(P_left,P_right,S_left,S_right)

is:

Omega_edge=
[[0,0,hat(kappa)_left,0],
 [0,0,0,hat(kappa)_right],
 [-hat(kappa)_left,0,0,0],
 [0,-hat(kappa)_right,0,0]].

Its structural determinant is:

det Omega_edge=(kappa_left kappa_right)^2.

The weighted graph Laplacian is:

L=B^T diag(hat(kappa)_left,hat(kappa)_right) B.

Its exact common diagonal zero mode is:

(1,1,1)^T.

Audit:

```text
distributional scan rows                 = 16863
analytic edge-chain rank-four rows       = 16863
numeric rank-four rows at tol=1e-14      = 9114
analytic graph-Laplacian rank-two rows   = 16863
maximum common-mode residual             = 1.110223024625e-16
maximum edge conditioning ratio          = 8.074277639712e+61
```

Boundary: this is a normalized diagnostic registry, not the true unnormalized field-theory secondary-Poisson matrix.

## Locked gates

Still blocked:

- complete nonlinear longitudinal-aether lower-derivative Hamiltonian;
- curved-background qhat Poisson brackets;
- qhat first-/second-class classification;
- physical qhat degree count;
- physical qhat K_red, G_red, M_red and causal cone;
- complete unnormalized trigravity distributional contractions;
- full scalar-Fourier Einstein-Hilbert curvature and momentum insertion;
- true trigravity secondary-Poisson matrix;
- trigravity first-/second-class classification;
- phase-space reduction to exactly two helicity-0 modes;
- physical trigravity K_red, G_red and c_s^2.

## Updated ranking after Iteration 47

1. Universal visible-metric qhat-primary fold-odd optical completion with coupled Xi-pi screening and the cone-safer Einstein-aether benchmark. The declared Hamiltonian proxy is now explicit with c_u^2=1; nonlinear constraint classification and the physical mixed cone remain open.
2. Hybrid heavy-even / k-mouflage-odd paired scalar with independent optical-slip sector.
3. cT=1 DHOST or broader luminal scalar-tensor optical completion.
4. Exact-background path trigravity. The normalized distributional edge-chain registry is explicit and quantifies the extreme soft-tail conditioning; the true field-theory Poisson reduction remains open.
5. Khronometric optical completion as benchmark family.
6. Photon-only algebraic slip, rejected unless embedded in a universal physical metric.

## Next queued task

**Iteration 48 — nonlinear qhat bracket closure, unnormalized trigravity distributional contractions, and external v24 network execution**

Workstream A: derive the nonlinear longitudinal-aether lower-derivative Hamiltonian, evaluate curved-background Poisson brackets, classify constraints, and attempt a physical qhat degree count and mixed-cone certificate.

Workstream B: execute the v24 runbook on a networked machine, freeze live metadata, ingest measured controls, run nulls, and emit the first measured number-density residual profile without calling it lensing.

Workstream C: restore the complete unnormalized trigravity distributional coefficients, insert the full scalar-Fourier Einstein-Hilbert canonical terms, construct the true secondary-Poisson matrix, classify constraints, and reduce phase space to exactly two helicity-0 modes before publishing stability maps.

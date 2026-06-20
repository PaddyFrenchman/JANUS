# JANUS Iteration 48 — qhat known Dirac-subchain closure, unnormalized trigravity distributional coefficients, EH curvature importer, and external v25 harness

## Executive conclusions

Iteration 48 advances the nonlinear bookkeeping without claiming a physical certificate that the algebra has not yet earned.

1. The qhat-primary branch now has an exact unit-normalization registry:
   Gamma=sqrt(1+v^2), with v=|p u_A|.
2. Its O(v^4) expansion is validated at high precision. The omitted remainder scales as O(v^6), with fitted exponent 5.999886392747.
3. The exact known principal qhat Dirac subchain is exported in basis (P_n,P_s,C_n,C_s). Its analytic structural rank is two across the complete scan.
4. Raw floating-point rank erosion appears in the soft tail, but the isolated known subchain retains analytic rank two. The coupled gravity-scalar-dust classification remains open.
5. The trigravity branch now restores the unnormalized raw edge coefficients kappa_left and kappa_right for every registered Fourier row.
6. The raw antisymmetric edge-chain skeleton retains scale-aware structural rank four across the complete scan. Logarithmic determinant diagnostics quantify the soft-tail conditioning without normalizing it away.
7. The Einstein-Hilbert scalar-curvature Fourier importer is explicit:
   delta R^(3)=4 p^2 psi.
   The E mode cancels exactly across all sampled metric-background rows.
8. The trigravity gate remains blocked because the complete background-momentum perturbation map and distributional EH momentum contractions remain incomplete.
9. The external lane advances to v25 with metadata SHA-256 freeze, exact query-contract SHA-256 freeze, measured-control gates, count runner, number-density profile, null suite, publication gate and artifact index.
10. The artifact runtime still resolves zero official MAST hosts, emits zero fabricated values, and produces no measured profile.

## Workstream A — qhat nonlinear unit normalization and exact known Dirac subchain

Use the exact scalar boost proxy:

Gamma=sqrt(1+v^2),

with:

v=|p u_A|.

Expansion through O(v^4):

Gamma=1+(1/2)v^2-(1/8)v^4+O(v^6).

Audit:

```text
normalization validation rows             = 36
fitted omitted-term exponent              = 5.999886392747
expected exponent                         = 6
```

The declared nonlinear lower-derivative operator basis now includes:

- H^2 p^2 u_A^2
- dot(H) p^2 u_A^2
- H p^2 u_A dot(u_A)
- H n p^2 u_A
- p^4 u_A^2
- p^6 u_A^4
- s p^2 u_A
- n p^2 u_A^2
- Pi_u p^2 u_A^2

For the exact known principal subchain, define:

K_u=M_P^2 a^3 c14 p^2,

V_u=M_P^2 a^3 c123 p^4.

Use:

H_known=Pi_u^2/(2 K_u)-n Pi_u+(V_u/2)(s+u_A)^2.

Primary rows:

P_n=0,

P_s=0.

Preservation rows:

C_n=-Pi_u,

C_s=V_u(s+u_A).

The exact known-subchain Dirac matrix in basis:

(P_n,P_s,C_n,C_s)

is:

[[0,0,0,0],
 [0,0,0,-V_u],
 [0,0,0,V_u],
 [0,V_u,-V_u,0]].

Audit:

```text
known Dirac-subchain scan rows            = 32923
analytic structural-rank-two rows         = 32923
numeric rank-two rows at tol=1e-14        = 26134
```

Interpretation: the isolated known aether principal subchain closes exactly. The two remaining null directions cannot be classified physically until the gravity, Xi-pi and visible-dust momentum rows are inserted.

Boundary: no physical qhat degree count, reduced matrices or cone certificate are published.

## Workstream B — external v25 harness

The official Catalogs.MAST DR2 stack contract remains:

- service base: https://catalogs.mast.stsci.edu/api/v0.1/panstarrs
- stack route: /panstarrs/dr2/stack
- append /metadata or /metadata.json
- append /count or /count.json
- RA and Dec are decimal values
- radius is in degrees

Authorized query contract:

```json
{"nDetections.gte":2}
```

Canonical query-contract SHA-256:

```text
cf74f921f5adfbc6fe560981b3b7a82cc9a5f1e27e8944b970345b6ae23c931d
```

The v25 runbook contains eleven stages:

1. network preflight;
2. metadata-schema SHA-256 freeze;
3. exact query-contract and hash freeze;
4. checkpointed counts;
5. measured-control audit;
6. measured-control ingestion;
7. counts-controls join;
8. number-density profile;
9. null suite;
10. publication gate;
11. artifact index.

Runtime audit:

```text
resolved official MAST hosts             = 0
metadata failure class                   = dns
live metadata rows                       = 0
live catalogue counts                    = 0
fabricated values                        = 0
profile emitted                          = false
```

Boundary: any eventual empirical output remains a number-density residual, not a lensing detection.

## Workstream C — raw trigravity distributional coefficients and EH curvature importer

The raw Fourier edge amplitudes are restored as:

kappa_left=|k| H_chi_left_chi_left,

kappa_right=|k| H_chi_right_chi_right.

The unnormalized antisymmetric edge-chain skeleton is:

Omega_edge=
[[0,0,i kappa_left,0],
 [0,0,0,i kappa_right],
 [-i kappa_left,0,0,0],
 [0,-i kappa_right,0,0]].

Its determinant is:

det Omega_edge=(kappa_left kappa_right)^2.

The raw weighted graph Laplacian is:

L_raw=B^T diag(kappa_left,kappa_right) B,

with:

B=[[1,-1,0],[0,1,-1]].

Its nonzero eigenvalues are:

lambda_minus=(kappa_left+kappa_right)-sqrt(kappa_left^2-kappa_left kappa_right+kappa_right^2),

lambda_plus=(kappa_left+kappa_right)+sqrt(kappa_left^2-kappa_left kappa_right+kappa_right^2).

Audit:

```text
raw distributional rows                  = 16863
analytic structural-rank-four rows       = 16863
numeric raw rank-four rows tol=1e-14     = 8375
scale-aware rank-four rows               = 16863
maximum edge-conditioning ratio          = 8.074277639712e+61
minimum log10 |det Omega_edge|           = -2.565055153387e+02
```

The Einstein-Hilbert scalar-curvature importer uses:

h_ij=2 psi delta_ij-2 partial_i partial_j E.

Then:

delta R^(3)=partial_i partial_j h_ij-partial^2 h,

and in Fourier space:

delta R^(3)=4 p^2 psi.

The E-mode coefficient vanishes exactly.

Audit:

```text
EH scalar-curvature scan rows            = 50589
exact E-cancellation rows                = 50589
```

Boundary: the scalar-curvature principal symbol is explicit, but the complete background-momentum perturbation map and distributional EH momentum contractions remain open.

## Locked gates

Still blocked:

- full qhat curved-background lower-derivative coefficients;
- coupled qhat gravity-scalar-dust-aether Poisson matrix;
- qhat first-/second-class classification;
- qhat physical degree count;
- qhat physical K_red, G_red, M_red and causal cone;
- trigravity background-momentum perturbation map;
- complete distributional EH momentum contractions;
- true trigravity secondary-Poisson matrix;
- trigravity first-/second-class classification;
- reduction to exactly two helicity-0 modes;
- physical trigravity K_red, G_red and c_s^2.

## Updated ranking after Iteration 48

1. Universal visible-metric qhat-primary fold-odd optical completion with coupled Xi-pi screening and cone-safer Einstein-aether benchmark. Exact known principal Dirac-subchain closure is now explicit; the coupled nonlinear classification and mixed cone remain open.
2. Hybrid heavy-even / k-mouflage-odd paired scalar with independent optical-slip sector.
3. cT=1 DHOST or broader luminal scalar-tensor optical completion.
4. Exact-background path trigravity. Raw distributional edge coefficients and the EH scalar-curvature importer are explicit; the momentum-sector Poisson completion remains open.
5. Khronometric optical completion as benchmark family.
6. Photon-only algebraic slip, rejected unless embedded in a universal physical metric.

## Next queued task

**Iteration 49 — coupled qhat momentum-row insertion, trigravity EH momentum contractions, and external v25 network execution**

Workstream A: insert gravity, Xi-pi and visible-dust momentum rows into the qhat Dirac matrix, derive the curved-background coefficient map, classify the coupled constraints, and retry the physical degree count and mixed-cone certificate.

Workstream B: execute the v25 runbook on a networked machine, freeze live metadata, ingest measured controls, run nulls, and emit the first measured number-density residual profile without calling it lensing.

Workstream C: derive the trigravity background-momentum perturbation map, insert complete EH momentum contractions into the unnormalized distributional matrix, construct the true secondary-Poisson matrix, classify constraints, and reduce to exactly two helicity-0 modes before publishing stability maps.

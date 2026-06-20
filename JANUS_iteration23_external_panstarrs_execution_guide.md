# JANUS Iteration 23 — external Pan-STARRS execution guide

The artifact runtime could not resolve `catalogs.mast.stsci.edu`, so the package contains a dry-run validated external runner rather than invented counts.

## Target

```text
RA  = 336.955960101 deg
Dec = 36.855359047 deg
Tiles = 469
```

## Execute

```bash
python janus_iteration23_panstarrs_external_runner.py \
  --manifest JANUS_iteration23_panstarrs_target_tiling_manifest.csv \
  --output JANUS_iteration23_panstarrs_live_counts.csv \
  --ledger JANUS_iteration23_panstarrs_live_execution_ledger.json \
  --workers 6 \
  --resume
```

## Build the first raw radial profile

```bash
python janus_iteration23_panstarrs_radial_adapter.py \
  --counts JANUS_iteration23_panstarrs_live_counts.csv \
  --summary JANUS_iteration23_panstarrs_raw_radial_profile.csv \
  --ledger JANUS_iteration23_panstarrs_raw_radial_ledger.json
```

The raw profile is only a transport-layer validation product. It is not scientifically interpretable before overlap, extended-source, extinction, seeing, depth and completeness corrections are applied.

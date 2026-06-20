# JANUS Iteration 25 external catalogue execution guide

## Boundary
The bundled runtime attempted a live MAST metadata request and one live count request. DNS resolution for `catalogs.mast.stsci.edu` failed inside the restricted artifact environment. No counts were fabricated.

## First live Pan-STARRS pass
Run from a networked machine:

```bash
python janus_iteration25_panstarrs_external_runner_v3.py \
  --manifest JANUS_iteration25_panstarrs_target_tiling_manifest.csv \
  --filter-json JANUS_iteration25_panstarrs_filter_fixture.json \
  --output JANUS_iteration25_panstarrs_live_counts.csv \
  --ledger JANUS_iteration25_panstarrs_live_ledger.json \
  --workers 4 --resume
```

Start with metadata and a small cap:

```bash
python janus_iteration25_panstarrs_external_runner_v3.py \
  --manifest JANUS_iteration25_panstarrs_target_tiling_manifest.csv \
  --output probe.csv --ledger probe.json --probe-only

python janus_iteration25_panstarrs_external_runner_v3.py \
  --manifest JANUS_iteration25_panstarrs_target_tiling_manifest.csv \
  --output pilot.csv --ledger pilot.json --max-tiles 10
```

## Required controls before interpretation
Join tile-weighted SFD extinction, Gaia stellar density, Pan-STARRS quality columns, Legacy Surveys DR9 North depth and maskbits, seeing, completeness, and overlap-aware effective area. Execute the 24 rotated-template nulls and 64 random-centre nulls in `JANUS_iteration25_null_test_manifest.csv`.

## Shear overlap
The target has Galactic latitude `-17.657620` degrees. Since its absolute latitude is below 25 degrees, do not assume native UNIONS common-footprint shear coverage. Query CFIS extensions, UNIONS release masks and HSC public field masks explicitly.

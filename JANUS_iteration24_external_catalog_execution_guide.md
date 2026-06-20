# JANUS Iteration 24 — external catalogue execution guide

## 1. Run the real Pan-STARRS DR2 stack-count pass

```bash
python janus_iteration24_panstarrs_external_runner_v2.py \
  --manifest JANUS_iteration24_panstarrs_target_tiling_manifest.csv \
  --filter-json JANUS_iteration24_panstarrs_filter_fixture.json \
  --output JANUS_iteration24_panstarrs_live_counts.csv \
  --ledger JANUS_iteration24_panstarrs_live_execution_ledger.json \
  --resume
```

The empty filter fixture is deliberate. Inspect the MAST `/metadata` endpoint externally, document the chosen constraints, then commit an explicit filter JSON. Do not silently guess undocumented quality columns.

## 2. Prepare control covariates

Create `JANUS_iteration24_panstarrs_live_controls.csv` with `tile_id` plus as many of the following as available:

```text
ebv_sfd
seeing_r_arcsec
depth_r_5sigma
completeness_proxy
stellar_density_gaia
mask_fraction
legacy_brick_coverage
quality_flag
```

## 3. Run the calibrated radial adapter

```bash
python janus_iteration24_panstarrs_calibrated_adapter.py \
  --counts JANUS_iteration24_panstarrs_live_counts.csv \
  --controls JANUS_iteration24_panstarrs_live_controls.csv \
  --summary JANUS_iteration24_panstarrs_calibrated_radial_profile.csv \
  --ledger JANUS_iteration24_panstarrs_calibrated_radial_ledger.json
```

## 4. Execute null tests

Use `JANUS_iteration24_null_test_manifest.csv`:

- rotated-template rows reuse the target-centred catalogue pass;
- random-centre rows require new manifests with identical tile geometry and controls.

## 5. Survey-overlap checks

Use `JANUS_iteration24_external_overlap_registry.json` as a queue. The target is outside the official main UNIONS common footprint because `|b| < 25 deg`; query CFIS extensions and release-specific masks rather than assuming shear coverage.

## Boundary

A calibrated number-count residual is not automatically a lensing measurement. Keep the pilot labelled as a pilot until morphology, masking, completeness, redshift and shear-systematics controls are in place.

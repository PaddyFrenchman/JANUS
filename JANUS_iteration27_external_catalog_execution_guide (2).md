# JANUS Iteration 27 — External catalogue execution guide

## Purpose

This bundle performs the first measured Pan-STARRS residual-number-density pass only when live catalogue counts and every declared control layer are present. It refuses synthetic substitution.

## 1. Retrieve documented Pan-STARRS DR2 stack counts

```bash
python janus_iteration27_panstarrs_external_runner_v5.py \
  --manifest JANUS_iteration27_panstarrs_target_tiling_with_legacy_layers.csv \
  --rows-out JANUS_iteration27_live_panstarrs_counts.csv \
  --ledger JANUS_iteration27_live_panstarrs_runner_ledger.json
```

Use `--max-tiles 5` for a pilot. The official MAST contract is the DR2 `stack` catalogue with `/metadata` and `/count.json` endpoints.

## 2. Build the external-control table

Supply one row per tile with:

```text
tile_id
sfd_ebv
gaia_dr3_source_density_deg2
gaia_dr3_bright_star_density_deg2
legacy_coverage_fraction
legacy_psfdepth_g
legacy_psfdepth_r
legacy_psfdepth_z
legacy_mask_fraction
seeing_proxy_arcsec
panstarrs_completeness_proxy
overlap_effective_area_deg2
```

The manifest already contains the tile-wise Legacy layer decision. For this field, all 469 tiles route to `dr10-south` under the declared rule.

## 3. Emit the measured residual-density profile

```bash
python janus_iteration27_networked_density_profile_pipeline_v2.py \
  --counts JANUS_iteration27_live_panstarrs_counts.csv \
  --controls JANUS_iteration27_external_controls.csv \
  --profile JANUS_iteration27_measured_residual_density_profile.csv \
  --ledger JANUS_iteration27_measured_profile_ledger.json
```

## Scientific boundary

A residual number-density profile is not yet a lensing result. It remains vulnerable to stellar contamination, extinction, depth, seeing, masking, completeness, magnification-bias and redshift-selection effects. Execute the rotated-template and random-centre nulls before physical interpretation.

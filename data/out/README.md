# What is in `data/out/`

All layers are in Stereo 70 (EPSG:3844). Some files are results, some are intermediate steps, and some are negative or invalid results kept on purpose, so the record of what was tried stays complete. Decision numbers (D..) refer to [`DECIZII.md`](../../DECIZII.md).

## Results

| File | What it is |
|---|---|
| `final/` | Final figures (1920×1080) and the technical sheet `fisa_tehnica.md` |
| `loss_2024.gpkg` | Loss per field, the layer behind the map |
| `parcels.parquet` | The 17,466 field boundaries (Fields of The World, CC BY-NC 4.0) |
| `parcel_target.parquet` | Crop group and like-for-like loss per field |
| `parcel_eos.parquet`, `eos_metrics.json` | End-of-season dates and differences (D32, D33) |
| `loss_ci.json` | 95% confidence intervals, block bootstrap |
| `robustete_referinta.json`, `loss_leave_one_year.json`, `loss_prag_ndvi.json`, `loss_qflag.json` | Robustness tests |
| `ins_judete.csv`, `ins_judete.json` | INS statistics used for the consistency check |

The PNG files directly in `data/out/` are working copies; the ones in `final/` are the published versions.

## Intermediate

| File | What it is |
|---|---|
| `parcel_features.parquet` | 67 attributes per field, including TPROD 2017–2024 |
| `parcel_wind.parquet`, `wind_rose.parquet` | Wind exposure |
| `parcel_canals.parquet`, `canals_osm.gpkg` | Distance to irrigation and drainage canals (OpenStreetMap) |

## Negative results, kept on purpose

| File | Why it is not on the map |
|---|---|
| `model_metrics.json`, `vulnerability.parquet`, `vulnerability.gpkg`, `shap_importance.png` | Terrain model: spatial R² ≈ 0 within each crop group (D22). Rerun on 16 December 2026 on 11,044 fields, without the uncertain group (D41) |
| `model_negativ.png` | Figure of the first run (11,965 fields, uncertain group included). Same conclusion; not redrawn. Panel 2 of `harta_erou.png` also quotes that run |
| `irrigation_2024.parquet`, `irrigation_2024.gpkg`, `irrigation_metrics.json`, `irrigation_labels.gpkg` | Sentinel-1 irrigation rule: failed the placebo test, not validated, not delivered (D30, D36) |
| `pivots_2024.parquet`, `pivots_2024.gpkg` | 121 shapes found by geometry; only 6 are actually round (D31) |
| `s1_transitions_2024.csv`, `s1_events_diagnostic.json`, `s1_events_diagnostic.png` | Radar diagnostics behind the placebo test |

## Invalid, do not use

| File | Why |
|---|---|
| `labels.csv` | Manual labels that don't follow the labelling criterion (D36) |
| `validare_parcele_gresite.csv` | Built on those labels, so it has no value |

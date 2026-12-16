# Drought impact on crops in southern Oltenia, 2024: a field-by-field analysis

In summer 2024, southern Oltenia (Romania) got about 72% of its normal rainfall and 23 days above 35 °C. I wanted to know how much the crops actually lost, field by field, and what explains the differences between fields.

Everything here uses open European data and ran at zero cost (Google Earth Engine, Colab, a local PC).

**Live map:** https://lefterpatrickandrei-sketch.github.io/atlas-seceta-2024/

![Loss of seasonal productivity per field, summer 2024](data/out/final/harta_erou.png)

*Figure labels are in Romanian.*

## Main result

| Crop group | Fields | Median loss vs. the field's own history |
|---|---|---|
| Spring crops (maize, sunflower, soy) | 4,973 | **30%** (24–30% depending on the reference years) |
| Autumn crops (wheat, barley, rapeseed) | 6,075 | **0–18%** depending on the reference years |

With the official reference (2017–2023), the 95% confidence interval of the spring median is 27–34% (bootstrap on 5 km blocks). The range in the table is a different uncertainty: what happens when the reference years change (2017–2023: 30%; 2021–2023: 29%; 2020–2023: 24%). Autumn is much more sensitive to that choice, so I report it as a range, not as zero.

National provisional statistics (INS, March 2025) show the same pattern: maize −29%, sunflower −37%, wheat −1%. INS measures yield per county and the atlas measures vegetation productivity per field, so this is a consistency check, not a validation.

The difference comes down to timing. In 2024 the vegetation season ended earlier than usual, by about 10 days for spring crops when compared with the same product version (2021–2023), and earlier still for autumn crops, which had mostly finished before the July–August heat. These are end-of-season dates from HR-VPP, not harvest dates, and they differ from field observations by about 22 days (product manual), so the differences matter more than the exact dates.

## Study area and data

- 1,690 km² between Sadova, Bechet, Dăbuleni and Corabia, down to the Danube, processed in Stereo 70 (EPSG:3844)
- Sentinel-2 (10 m): two cloud-free scenes, 12 April and 11 July 2024
- Copernicus HR-VPP: seasonal productivity (TPROD) and end-of-season date (EOSD), 2017–2024
- ERA5-Land for weather, Sentinel-1 for the irrigation test
- Copernicus DEM, SoilGrids, OpenStreetMap canals for the terrain model

## Method

1. **Field boundaries.** Fields of The World segmentation on Sentinel-2 gave 17,466 fields ≥ 0.5 ha; 13,237 are arable after masking with JRC EUCROPMAP 2022.
2. **Crop group.** April NDVI with a 0.40 threshold separates spring from autumn crops; 93.7% agreement with EUCROPMAP. 1,036 uncertain fields were excluded.
3. **Productivity.** HR-VPP TPROD for each field and year.
4. **Like-for-like baseline.** Each field is compared only with past years when it had the same crop group, with at least two such years (11,048 fields).
5. **Loss.** `LOSS = 1 − TPROD_2024 / median(TPROD_2017–2023, same group)`

### Why like-for-like matters

On these sandy soils an autumn crop produces far more biomass than a spring crop. Field 10,771 had a spring crop in 2024 (TPROD 491). Against the average of all its years (1,062, including wheat years) it would show a 54% loss. Against its other spring-crop years (493) the loss is 0%.

## What didn't work, and why it stays in

**Terrain and soil don't explain the losses within a season.** A LightGBM model with 11 variables (elevation, slope, soil texture and carbon, wind exposure, distance to canals, field size, baseline productivity), validated with spatial block cross-validation on 82 blocks of 5 × 5 km, reaches R² = 0.003 for spring crops and 0.006 for autumn crops. The apparent overall R² of 0.086 only reflects the gap between the two seasons. The model ran on 11,965 fields, before the uncertain crop group was removed from the target, and has not been rerun since.

**Irrigation can't be detected this way.** I flagged a VV backscatter increase ≥ 1.5 dB in dry 12-day windows as irrigation. As a placebo, I ran the same rule on autumn stubble that was already harvested and certainly not irrigated: it "found" irrigation on 3.91% of it, versus 3.40% of growing crops. The signal is soil roughness and tillage, not water, so the layer is not on the map.

**Product version change.** HR-VPP switched from V101 to V105 between 2020 and 2021. On 1,267 stable non-arable control fields, V105 reads 7.4% higher. Recomputing with V105 years only (2021–2023) gives a spring-crop loss of 28.8%, so the spring result holds. The autumn result does not: it rises to 18.5%, which is why autumn is reported as a range.

## How I used AI

Claude and Gemini, working as coding agents in Antigravity, wrote most of the code. I chose the questions, designed the validation and checked every number before it went into the results. Checking changed the outcome three times:

1. The agent first measured loss on raw NDVI. I switched to seasonal productivity (HR-VPP TPROD).
2. The automatic comparison mixed maize years with wheat years. I added the like-for-like constraint.
3. The agent produced an irrigation layer that looked valid. I required the placebo test, and it failed.

All 39 technical decisions are logged in [`DECIZII.md`](DECIZII.md) (in Romanian). The questions I'd expect from a reviewer, with my answers, are in [`docs/qa.md`](docs/qa.md).

## Limitations

- Field boundaries come from a model, not from the cadastre or APIA records.
- Only two crop groups, from a single NDVI threshold; no species-level classification.
- SoilGrids (250 m) is too coarse to separate neighbouring fields.
- The INS figures used for comparison are provisional and measure a different quantity.
- 38% of the extracted fields have small interior holes.
- One season, one region.

## Reproducing

Notebooks and scripts run in order, and all 86 tests pass (`pytest tests`). You need a Copernicus account for HR-VPP (24 files, about 3.5 GB) and an Earth Engine project. Two known gaps: the Sentinel-2 background image for `parcele_ftw.png` has no script in the repo, and the videos are not in git because of their size.

## Repository

```
data/out/final/   final maps and charts
scripts/          processing scripts
notebooks/        analysis notebooks
web/              interactive map
ppt/              slides (Romanian) and the number audit (ppt/_audit/audit.md)
DECIZII.md        decision log (Romanian)
```

## Licences and credits

- Code: MIT (see [`LICENSE`](LICENSE))
- Copernicus CLMS HR-VPP and C3S ERA5-Land © European Union
- Fields of The World model: CC BY-NC 4.0, so the field boundaries and everything derived from them are for non-commercial use only
- OpenStreetMap contributors (ODbL)

## Author

Patrick-Andrei Lefter, geodetic engineer and MSc student (MIDIG, USAMV Bucharest)

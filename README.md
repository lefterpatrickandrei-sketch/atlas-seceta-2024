# Drought impact on crops in southern Oltenia, 2024: a field-by-field analysis

[![tests](https://github.com/lefterpatrickandrei-sketch/atlas-seceta-2024/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/lefterpatrickandrei-sketch/atlas-seceta-2024/actions/workflows/tests.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25299362.svg)](https://doi.org/10.5281/zenodo.25299362)

From April to September 2024, southern Oltenia (Romania) got 72% of its normal rainfall, and the summer had 23 days at or above 35 °C. I wanted to know how much the crops lost, field by field, and what explains the differences between fields.

I compared 11,048 fields with their own past using Copernicus satellite data. Spring-sown crops lost about 30% of their seasonal productivity. Autumn-sown crops lost between 0 and 18%, depending on the reference years.

**Live map:** https://lefterpatrickandrei-sketch.github.io/atlas-seceta-2024/?lang=en  
**Slides with video:** https://lefterpatrickandrei-sketch.github.io/atlas-seceta-2024/slides/

![Map of southern Oltenia: change in vegetation productivity per field in 2024. Spring-sown crops have a median loss of 30%, autumn-sown crops 0 to 18%.](data/out/final/map_en.png)

The data are open, and the processing had no extra cost: Google Earth Engine (non-commercial), Colab (included in a Google AI Pro subscription) and a local PC, in Python (geopandas, rasterio, LightGBM).

For a method review, start with [How solid is the 30%?](#how-solid-is-the-30) and the [reviewer questions](docs/qa.md). To run it yourself, go to [Reproducing](#reproducing).

## Main result

| Crop group | Fields | Median loss vs. the field's own history |
|---|---|---|
| Spring crops (maize, sunflower, soy) | 4,973 | **30%** (24–30% depending on the reference years) |
| Autumn crops (wheat, barley, rapeseed) | 6,075 | **0–18%** depending on the reference years |

With the official reference (2017–2023), the 95% confidence interval of the spring median is 27–34% (bootstrap on 5 km blocks). The range in the table is a different uncertainty: what happens when the reference years change. Autumn is much more sensitive to that choice, so I report it as a range, not as zero.

National yields from the Romanian statistics institute (INS, TEMPO tables updated in June 2026) show the same pattern. This is a consistency check, not a validation: INS measures yield in t/ha for the whole country, the atlas measures vegetation productivity per field.

| National yield in 2024 | vs. 2023 | vs. the 2017–2023 mean |
|---|---|---|
| Maize | −28.9% | −46.8% |
| Sunflower | −35.1% | −49.8% |
| Wheat | −1.5% | −5.7% |

The likely reason for the gap between the two groups is timing. In 2024 the vegetation season ended earlier than usual: by about 10 days for spring crops when compared with the same product version (2021–2023), and earlier still for autumn crops, which had mostly finished before the July–August heat. These are end-of-season dates from HR-VPP, not harvest dates, and they differ from field observations by about 22 days (product manual), so the differences matter more than the exact dates.

## Key numbers

| | |
|---|---|
| Study area | 1,690 km² between Sadova, Bechet, Dăbuleni and Corabia, down to the Danube |
| Fields extracted | 17,466 (≥ 0.5 ha, 826.5 km²) |
| Arable fields | 13,237 |
| Fields with a comparable history | 11,048 |
| Rainfall, April–September 2024 | 266 mm vs. 370 mm normal (1991–2020, ERA5-Land) |
| Max. temperature, June–August | +3.4 / +4.3 / +3.8 °C above normal |
| Days with Tmax ≥ 35 °C | 23 (normal: 5.8), 13 of them in July |

## Data

- Sentinel-2 (10 m): two cloud-free scenes, 12 April and 11 July 2024
- Copernicus HR-VPP: seasonal productivity (TPROD) and end-of-season date (EOSD), 2017–2024
- ERA5-Land for weather, Sentinel-1 (34 passes) for the irrigation test
- Copernicus DEM, ISRIC SoilGrids, OpenStreetMap canals for the terrain model
- JRC EUCROPMAP 2022 for the arable mask and to check the crop groups

All outputs are in Stereo 70 (EPSG:3844); the web map alone uses EPSG:4326.

## Method

```mermaid
flowchart LR
    A[Sentinel-2<br/>April + July 2024] --> B[Fields of The World<br/>17,466 fields]
    B --> C[EUCROPMAP mask<br/>13,237 arable]
    C --> D[April NDVI ≥ 0.40<br/>spring / autumn group]
    E[HR-VPP TPROD<br/>2017–2024] --> F
    D --> F[Like-for-like loss<br/>11,048 fields]
```

1. **Field boundaries.** Fields of The World segmentation on Sentinel-2, fields under 0.5 ha removed.
2. **Arable mask.** JRC EUCROPMAP 2022.
3. **Crop group.** April NDVI with a 0.40 threshold separates spring from autumn crops. Against EUCROPMAP 2022 the groups agree in 93.7% of fields; that check is for 2022 only. 1,036 uncertain fields (NDVI between 0.38 and 0.45, or fodder crops) were excluded.
4. **Like-for-like baseline.** Each field is compared only with past years when it had the same crop group, with at least two such years.
5. **Loss.** `LOSS = 1 − TPROD_2024 / median(TPROD_2017–2023, same group)`

### Why like-for-like matters

On these sandy soils an autumn crop produces far more biomass than a spring crop. Field 10,771 had a spring crop in 2024 (TPROD 491). Against the average of all its years (1,062, including wheat years) it would show a 54% loss. Against its other spring-crop years (493) the loss is 0%.

## How solid is the 30%?

| Test | Spring | Autumn |
|---|---|---|
| Official reference 2017–2023 (95% CI, block bootstrap) | 30.1% (26.6–33.8) | −0.2% (−3.7…+2.6) |
| Reference 2020–2023 | 23.5% | 4.6% |
| Reference 2021–2023, same HR-VPP version as 2024 | 28.8% | 18.5% |
| Leave one reference year out | 28.0–34.4% | −3.6…+3.2% |
| NDVI threshold 0.35 / 0.40 / 0.45 | 28.3 / 30.1 / 31.3% | +1.9 / −0.2 / −1.2% |
| Only good-quality HR-VPP pixels (QFLAG ≥ 7) | 30.2% | 1.5% |

The spring loss stays between 23.5% and 34.4% in all of these tests. Keeping only the highest-quality pixels (QFLAG = 10) gives 36.5%, but on just 2,024 fields, so I don't use it. The autumn result depends on the reference years, which is why it is reported as a range. Scripts: `scripts/loss_ci.py`, `robustete_referinta.py`, `loss_leave_one_year.py`, `loss_prag_ndvi.py`, `loss_qflag.py`.

## What didn't work, and why it stays in

**Terrain and soil don't explain the losses within a season.** A LightGBM model with 11 variables (elevation, slope, soil texture and carbon, wind exposure, distance to canals, field size, crop group, baseline productivity), validated with spatial block cross-validation (GroupKFold on 82 blocks of 5 × 5 km), reaches R² = 0.000 for spring crops and 0.004 for autumn crops. The errors are almost the same as for a baseline that always predicts the group mean of the training blocks (RMSE 0.442 vs. 0.443 for spring, 0.486 vs. 0.487 for autumn). The apparent overall R² of 0.097 only reflects the gap between the two seasons. The model ran on 11,044 fields: the 11,048 with a loss value, minus four without soil data. What separates fields within the same season is still unexplained. One limit: the 5 km block size was set in advance, not derived from the spatial autocorrelation of the data.

**Irrigation can't be detected this way.** I flagged a VV backscatter increase ≥ 1.5 dB in dry 12-day windows as irrigation. As a placebo, I ran the same rule on autumn stubble that was already harvested and not irrigated: it "found" irrigation on 3.91% of it, versus 3.40% of growing crops. The rule can't tell water from other changes in the soil surface, so the layer is not on the map. Tillage is a plausible cause, but I have no field data to confirm it. The placebo isn't perfect either: stubble fields are also ploughed, and valid dry windows exist almost only in August.

**Product version change.** HR-VPP switched from V101 to V105 between 2020 and 2021. On 1,267 stable non-arable control fields, V105 reads 7.4% higher. Recomputing with V105 years only gives a spring loss of 28.8%, so the spring result holds; autumn rises to 18.5%.

## How I used AI

Claude and Gemini, working as coding agents in Antigravity, wrote most of the code. I chose the questions, designed the validation and checked every number before it went into the results.

```mermaid
flowchart LR
    P[Me: question,<br/>criteria] --> A[Agents write code]
    A --> R[Earth Engine / Colab / PC<br/>run it]
    R --> C{Me: check<br/>the numbers}
    C -- wrong --> A
    C -- accepted --> L[DECIZII.md + STATUS.md + git]
```

Checking changed the outcome three times:

1. The agent first measured loss on raw NDVI. I switched to seasonal productivity (HR-VPP TPROD).
2. The automatic comparison mixed maize years with wheat years. I added the like-for-like constraint.
3. The agent produced an irrigation layer that looked valid. I required the placebo test, and it failed.

Evidence, all in Romanian:
- [`DECIZII.md`](DECIZII.md): 42 technical decisions, with date and source
- [`ppt/_audit/audit.md`](ppt/_audit/audit.md): 51 claims in the November 2026 slides, checked against the files on disk at that time (the terrain model was rerun later, see D41)
- [`STATUS.md`](STATUS.md): every stage, its proof, and what remains unverified

The questions I'd expect from a reviewer, with my answers, are in [`docs/qa.md`](docs/qa.md) (English and Romanian).

## Limitations

- Field boundaries come from a model, not from the cadastre or APIA records; 38% of them have small interior holes.
- Only two crop groups, from a single NDVI threshold; no species-level classification.
- TPROD is vegetation productivity, not yield in t/ha.
- SoilGrids (250 m) is too coarse to separate neighbouring fields.
- The INS figures used for comparison measure a different quantity, over a different area.
- One season, one region.

## Reproducing

Notebooks run in order (`notebooks/00` → `04`), then the scripts in `scripts/` and `render/`. Tools: ftw-tools 1.4.3, torchgeo 0.7.2, LightGBM 4.7.0, SHAP 0.54.1.

- You need a Copernicus account for HR-VPP (24 files, about 3.5 GB) and an Earth Engine project. Credentials go in `.env` (see `.env.example`).
- `pip install -r requirements.txt` (Python 3.12), then `python scripts/get_fonts.py` for the Inter fonts the figures and 8 of the tests use.
- `python -m pytest tests -q` runs 86 tests; all pass.
- Known gaps: the Sentinel-2 background image for `parcele_ftw.png` has no script in the repo, and the full-size videos are not in git (720p versions are in `web/slides/`).

[`data/out/README.md`](data/out/README.md) lists every output file and whether it is a result, an intermediate step or a negative result kept on purpose.

## Glossary

- **HR-VPP:** Copernicus High Resolution Vegetation Phenology and Productivity, 10 m, Europe-wide.
- **TPROD:** total seasonal productivity, the area under the season's vegetation index curve.
- **EOSD:** end-of-season date, when vegetation drops below 15% of the season's amplitude. Not the harvest date.
- **Stereo 70 (EPSG:3844):** Romania's national projection.
- **Spatial block cross-validation:** fields in the same 5 × 5 km block are always together in either training or testing, so the model can't score well by memorising neighbours.

## Repository

```
notebooks/        processing steps, 00 to 04
scripts/          robustness tests, diagnostics, web data
render/           figures and videos
data/out/         results (see data/out/README.md)
data/out/final/   final maps and charts
web/              interactive map (GitHub Pages)
tests/            pytest suite
docs/qa.md        reviewer questions and answers
ppt/              slides (English; Romanian originals) and the number audit
```

## Licences and credits

- Code: MIT (see [`LICENSE`](LICENSE))
- Copernicus CLMS HR-VPP and C3S ERA5-Land © European Union; Sentinel-1/2 data: contains modified Copernicus Sentinel data (2024)
- Copernicus DEM GLO-30, provided under COPERNICUS by the European Union and ESA
- JRC EUCROPMAP 2022 (Ghassemi et al. 2024, *Scientific Data* 11)
- ISRIC SoilGrids (CC BY 4.0)
- Fields of The World model: CC BY-NC 4.0, so the field boundaries and everything derived from them are for non-commercial use only
- OpenStreetMap contributors (ODbL)
- Natural Earth (public domain), for the outline of Romania

To cite this work, use "Cite this repository" on GitHub, [`CITATION.cff`](CITATION.cff) or the DOI [10.5281/zenodo.25299362](https://doi.org/10.5281/zenodo.25299362), which always points to the latest version.

## Author

Patrick-Andrei Lefter, geodetic engineer and MSc student (MIDIG, USAMV Bucharest)

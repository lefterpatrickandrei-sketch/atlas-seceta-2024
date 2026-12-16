"""Harta pentru README (1920×1080, EPSG:3844), în engleză: un singur mesaj, texte lizibile și la jumătate de mărime.

Aceleași date, clase și culori ca harta-erou; singura diferență: grupul incert și parcelele fără an comparabil au aceeași clasă gri.
Conturul României (`render/romania.geojson`): Natural Earth 1:10m, domeniu public, simplificat.

Rulare, din rădăcina proiectului: .venv/Scripts/python.exe -X utf8 render/map_en.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / 'render')]

import geopandas as gpd  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from PIL import ImageDraw  # noqa: E402

import atlas  # noqa: E402
from common import BG, LINE, MUTED, TXT, TXT2, F, Layer, card, draw_header, new_canvas  # noqa: E402
from gisday_config import CRS, INTERIM, OUT  # noqa: E402
from r1_hero import SS, aoi_polygon, basemap, label, paint, parcel_colors, to_image, towns  # noqa: E402

MAP_X, MAP_Y, MAP_W, MAP_H = 64, 196, 1230, 740
PX, PW = 1326, 530
LOCATOR = (80, 742, 250, 178)      # x, y, w, h: colțul de sud-vest al hărții, fără culturi
ORANGE = (232, 128, 48)
CLASSES = ('Gain', '0–10% loss', '10–25% loss', '25–40% loss', '40–55% loss', 'Over 55% loss')


def medians(group):
    """Mediana oficială și intervalul după anii de referință, în procente întregi."""
    runs = json.loads((OUT / 'loss_ci.json').read_text(encoding='utf-8'))['pe_grupe'][group]
    values = [abs(round(r['mediana_pct'])) for r in runs.values()]
    return abs(round(runs['oficial_2017_2023']['mediana_pct'])), min(values), max(values), runs['oficial_2017_2023']['n_parcele']


def draw_locator(img, aoi):
    x, y, w, h = LOCATOR
    card(img, (x, y, x + w, y + h))
    country = gpd.read_file(ROOT / 'render' / 'romania.geojson').to_crs(CRS)
    transform, _ = atlas.fit_frame(country.total_bounds, w - 24, h - 52)
    layer = Layer(w, h)
    for polygon in country.geometry:
        layer.poly([(px + 12, py + 10) for px, py in (~transform @ p for p in polygon.exterior.coords)], fill=(74, 82, 94, 255))
    west, south, east, north = aoi.total_bounds
    (x0, y0), (x1, y1) = ~transform @ (west, north), ~transform @ (east, south)
    layer.rect((x0 + 10, y0 + 8, x1 + 14, y1 + 12), outline=ORANGE + (255,), width=3)
    img.alpha_composite(layer.get(), (x, y))
    d = ImageDraw.Draw(img)
    d.text((x + 14, y + h - 36), 'Study area in Romania', font=F(21, 'Medium'), fill=TXT)


def draw_group(d, y, name, crops, figure, note, n):
    d.text((PX + 24, y), name, font=F(27, 'SemiBold'), fill=TXT)
    d.text((PX + 24, y + 34), f'{crops} · {n:,} fields', font=F(22), fill=TXT2)
    d.text((PX + 22, y + 62), figure, font=F(64, 'Bold', True), fill=TXT)
    d.text((PX + 24, y + 140), note, font=F(22), fill=TXT2)


def main():
    parcels = gpd.read_parquet(OUT / 'parcels.parquet').merge(pd.read_parquet(OUT / 'parcel_target.parquet'), on='parcel_id').to_crs(CRS)
    aoi = aoi_polygon()
    colors = parcel_colors(parcels)
    colors[(colors[:, :3] == atlas.INCERT_COLOR).all(axis=1), :3] = atlas.NO_REF_COLOR
    shape = (MAP_H * SS, MAP_W * SS)
    transform, pixel = atlas.fit_frame(np.array(aoi.total_bounds) + np.array([-600, -600, 600, 600]), shape[1], shape[0])
    out, _ = paint(parcels, colors, transform, shape, basemap(INTERIM / 's2_august_2024.tif', transform, shape, aoi))

    spring, spring_lo, spring_hi, spring_n = medians('primavara')
    _, autumn_lo, autumn_hi, autumn_n = medians('toamna')

    img = new_canvas()
    draw_header(img, 'Drought of 2024 · Southern Oltenia, Romania',
                f'Spring-sown crops lost about {spring}% of their productivity',
                'Vegetation productivity of each field in 2024, compared with its own 2017–2023 years with the same crop type', badge=False)
    img.alpha_composite(to_image(out, (MAP_W, MAP_H)), (MAP_X, MAP_Y))
    d = ImageDraw.Draw(img)
    d.rectangle((MAP_X - 1, MAP_Y - 1, MAP_X + MAP_W, MAP_Y + MAP_H), outline=LINE, width=1)
    for town in towns().itertuples():
        col, row = ~transform @ (town.geometry.x, town.geometry.y)
        px, py = MAP_X + col / SS, MAP_Y + row / SS
        d.ellipse((px - 4, py - 4, px + 4, py + 4), fill=TXT, outline=BG, width=1)
        font = F(25, 'SemiBold')
        fits = px + 16 + font.getlength(town.name) < MAP_X + MAP_W
        label(d, (px + 10 if fits else px - 10 - font.getlength(town.name), py - 15), town.name, font)
    draw_locator(img, aoi)

    card(img, (PX, MAP_Y, PX + PW, 592))
    draw_group(d, 212, 'Spring-sown crops', 'maize, sunflower, soy', f'{spring}%', f'median loss ({spring_lo}–{spring_hi}% by reference years)', spring_n)
    d.line((PX + 24, 396, PX + PW - 24, 396), fill=LINE, width=1)
    draw_group(d, 408, 'Autumn-sown crops', 'wheat, barley, rapeseed', f'{autumn_lo}–{autumn_hi}%', 'median loss, depending on reference years', autumn_n)

    card(img, (PX, 608, PX + PW, MAP_Y + MAP_H))
    d.text((PX + 24, 622), 'Change in productivity per field', font=F(24, 'SemiBold'), fill=TXT)
    rows = [(tuple(int(v) for v in rgb), text, False) for rgb, text in zip(atlas.LOSS_CLASS_COLORS, CLASSES)]
    rows += [(atlas.NO_REF_COLOR, 'Not compared: no similar past year, or crop type unclear', False), (atlas.NON_ARABLE_OUTLINE, 'Not arable', True)]
    for i, (color, text, outline) in enumerate(rows):
        x, y = (PX + 24 + (i // 3) * 250, 664 + (i % 3) * 38) if i < 6 else (PX + 24, 784 + (i - 6) * 66)
        d.rounded_rectangle((x, y + 4, x + 34, y + 24), radius=4, fill=BG if outline else color, outline=color, width=2)
        for k, part in enumerate(text.split(', ') if i == 6 else [text]):
            d.text((x + 46, y + k * 27), part + (',' if i == 6 and k == 0 else ''), font=F(22), fill=TXT2)

    length = round(10_000 / (pixel * SS))
    d.rectangle((MAP_X, 960, MAP_X + length, 967), fill=TXT)
    d.text((MAP_X + length + 14, 948), '10 km  ·  north is up  ·  Stereo 70 (EPSG:3844)', font=F(22), fill=TXT2)
    d.text((64, 1000), 'Productivity means seasonal vegetation productivity from satellite (Copernicus HR-VPP TPROD), not yield in tonnes per hectare.', font=F(22), fill=TXT2)
    d.text((64, 1038), 'Patrick-Andrei Lefter, 2026 · Contains modified Copernicus Sentinel data 2024 · CLMS HR-VPP · JRC EUCROPMAP 2022 · Fields of The World (CC BY-NC) · © OpenStreetMap · Natural Earth',
           font=F(18), fill=MUTED)
    target = OUT / 'final' / 'map_en.png'
    img.convert('RGB').save(target, optimize=True)
    print('scris:', target, spring, spring_lo, spring_hi, autumn_lo, autumn_hi, spring_n, autumn_n)


if __name__ == '__main__':
    main()

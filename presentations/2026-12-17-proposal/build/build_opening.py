import os
"""Build the proposal's title slide + Dhaka opening as one offline HTML file.

Inputs (all in the repo):
  figures/S01_data/common/daily_data.csv            daily T_mean and dengue_cases_dhaka (as reported)
  presentations/2026-12-17-proposal/assets/dhaka_city_thanas.geojson   41 Dhaka city thanas (see assets/SOURCES.md)
  presentations/2026-12-17-proposal/assets/fonts/*.woff2               Source Sans 3 / Source Serif 4 (OFL)
  presentations/2026-12-17-proposal/assets/logos/*.png                 SDSU seal and wordmark (supplied by Anusha)
Output:
  presentations/2026-12-17-proposal/sample/opening.html

Weekly values: sums over consecutive 7-day blocks starting 1 January 2022; a block with any missing
day is left empty (null). The last 4 days of 2024 do not make a full block and are not drawn weekly.
Run: python presentations/2026-12-17-proposal/build/build_opening.py [template] [output name]
"""
import base64
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
PRES = ROOT / "presentations" / "2026-12-17-proposal"

daily = pd.read_csv(ROOT / "figures" / "S01_data" / "common" / "daily_data.csv")
block = np.arange(len(daily)) // 7
weekly = []
for _, g in daily.groupby(block):
    if len(g) < 7:
        continue
    c = g["dengue_cases_dhaka"]
    weekly.append([int(g.index[-1]), None if c.isna().any() else int(c.sum())])

data = {
    "temp": [round(float(v), 2) for v in daily["T_mean"]],
    "weekly": weekly,
    "map": json.loads((PRES / "assets" / "dhaka_city_thanas.geojson").read_text()),
    "season": {k: json.loads((ROOT / "figures" / "S02_temperature_fit" / "two_waves" / "results.json").read_text())["params_all_years"][k]
               for k in ("T_m", "eps_1", "phi_1", "eps_2", "phi_2")},
}

# Slide 16: the 95% band of the one-wave model (the current model, docs/01-02; Anusha 15 Dec: "use the old
# equation"), exactly as S03 draws it in figures/S03_temperature_check/one_wave/band.png: 2.5-97.5 percentiles of 200 runs, seed 1, made with the
# S03 step code from the saved S02 parameters and the saved S03 settings (no new fit, no new settings).
import importlib.util
_spec = importlib.util.spec_from_file_location("s03_step", ROOT / "research_steps" / "S03_temperature_check" / "step_code.py")
_s03 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_s03)
_p2 = json.loads((ROOT / "figures" / "S02_temperature_fit" / "one_wave" / "results.json").read_text())["params_all_years"]
_set3 = json.loads((ROOT / "figures" / "S03_temperature_check" / "one_wave" / "manifest.json").read_text())["settings"]
_res3 = json.loads((ROOT / "figures" / "S03_temperature_check" / "one_wave" / "results.json").read_text())
_sim = _s03.simulate_daily_mean(_p2, _set3, len(daily), _set3["band_runs"], 1)
_lo, _hi = np.percentile(_sim, [2.5, 97.5], axis=1)
_T = daily["T_mean"].to_numpy()
_cov1 = 100 * float(((_T >= _lo) & (_T <= _hi)).mean())
assert abs(_cov1 - _res3["coverage_all_by_seed"][0]) < 1e-9, (_cov1, _res3["coverage_all_by_seed"][0])   # same band as S03, seed 1
assert _res3["summary"]["95% band coverage, all days, mean of seeds (%)"] == 93.16                       # the number on slide 16
assert _res3["summary"]["95% band coverage on 2024, model fitted without it, mean of seeds (%)"] == 87.76
data["paths3"] = [[round(float(v), 2) for v in _sim[:, j]] for j in range(3)]   # three of the 200 band runs (seed 1), for the sample-paths slide
data["season1"] = {k: _p2[k] for k in ("T_m", "eps_m_bar", "phi_m")}   # smooth seasonal curve of the temperature model (one_wave, all years)
data["band95"] = {"lo": [round(float(v), 2) for v in _lo], "hi": [round(float(v), 2) for v in _hi]}

# Held-out check (professor's review, 16 Dec: "model versus observed"): the model fitted WITHOUT 2024
# (S02 params_without_test_year), simulated with the same S03 step code and settings, seed 1; band = 2.5-97.5 percentiles.
_ptr = json.loads((ROOT / "figures" / "S02_temperature_fit" / "one_wave" / "results.json").read_text())["params_without_test_year"]
_simt = _s03.simulate_daily_mean(_ptr, _set3, len(daily), _set3["band_runs"], 1)
_lot, _hit = np.percentile(_simt, [2.5, 97.5], axis=1)
_test = pd.to_datetime(daily["date"]).dt.year.to_numpy() == 2024
_covt = 100 * float(((_T >= _lot) & (_T <= _hit))[_test].mean())
assert abs(_covt - _res3["coverage_test_by_seed"][0]) < 1e-9, (_covt, _res3["coverage_test_by_seed"][0])   # same as S03, seed 1
data["held95"] = {"lo": [round(float(v), 2) for v in _lot], "hi": [round(float(v), 2) for v in _hit]}

# Complete model versus observed (professor's review, 16 Dec: "model versus observed, which we have"). Same method as the
# S03 day-night figure (day_night_plot): daily part = the 200 band runs (seed 1), joined linearly between day centres,
# plus B = eps_d sin(2 pi (t + phi_d)) with eps_d stepped hourly (DECISIONS A10), rng seed 1. Per day: max, min, mean of the 24 hours.
_n = len(daily); _dt = 1 / 24; _th = np.arange(_n * 24) * _dt; _mid = np.arange(_n) + 0.5; _R = _sim.shape[1]
_rng = np.random.default_rng(1); _eps = np.empty((_n * 24, _R)); _e = np.full(_R, _p2["eps_d_bar"])
for _k in range(_n * 24):
    _eps[_k] = _e; _e = _e + _p2["r_d"] * (_p2["eps_d_bar"] - _e) * _dt + _p2["sigma_d"] * np.sqrt(_dt) * _rng.standard_normal(_R)
_wave = np.sin(2 * np.pi * (_th + _p2["phi_d"]))
_Th = (np.stack([np.interp(_th, _mid, _sim[:, j]) for j in range(_R)], 1) + _eps * _wave[:, None]).reshape(_n, 24, _R)
_mx, _mn, _me = _Th.max(1), _Th.min(1), _Th.mean(1)
_cmp = {"mean": (float(daily["T_mean"].mean()), float(_me.mean())), "max": (float(daily["T_max"].mean()), float(_mx.mean())),
        "min": (float(daily["T_min"].mean()), float(_mn.mean())),
        "half": (float(((daily["T_max"] - daily["T_min"]) / 2).mean()), float(((_mx - _mn) / 2).mean()))}
assert [round(v, 2) for v in _cmp["mean"]] == [27.11, 27.09] and [round(v, 2) for v in _cmp["max"]] == [31.28, 31.01]
assert [round(v, 2) for v in _cmp["min"]] == [23.56, 23.15] and [round(v, 2) for v in _cmp["half"]] == [3.86, 3.93]
data["obs"] = {"tmax": [round(float(v), 2) for v in daily["T_max"]], "tmin": [round(float(v), 2) for v in daily["T_min"]],
               "mmax": [round(float(v), 2) for v in _mx[:, 0]], "mmin": [round(float(v), 2) for v in _mn[:, 0]]}

total = int(daily["dengue_cases_dhaka"].sum())
missing = int(daily["dengue_cases_dhaka"].isna().sum())
peak = max(v for _, v in weekly if v is not None)
assert len(data["temp"]) == 1096 and len(weekly) == 156
assert (total, missing, peak) == (188187, 8, 8059), (total, missing, peak)
assert 14 <= min(data["temp"]) and max(data["temp"]) <= 34 and peak <= 8100

fonts = ""
for fam, weight, name in [
    ("Source Sans 3", 400, "source-sans-3-latin-400-normal.woff2"),
    ("Source Sans 3", 600, "source-sans-3-latin-600-normal.woff2"),
    ("Source Serif 4", 600, "source-serif-4-latin-600-normal.woff2"),
]:
    b64 = base64.b64encode((PRES / "assets" / "fonts" / name).read_bytes()).decode()
    fonts += (f'@font-face{{font-family:"{fam}";font-weight:{weight};font-display:block;'
              f'src:url(data:font/woff2;base64,{b64}) format("woff2")}}\n')

import sys
template = sys.argv[1] if len(sys.argv) > 1 else "opening_template.html"
outname = sys.argv[2] if len(sys.argv) > 2 else "opening.html"
html = (PRES / "build" / template).read_text()
def png(name):
    return "data:image/png;base64," + base64.b64encode((PRES / "assets" / "logos" / name).read_bytes()).decode()


html = html.replace("__WORDMARK__", png("sdsu_wordmark_horizontal.png")).replace("__SEAL__", png("sdsu_seal_transparent.png"))
html = html.replace("__FONTS__", fonts).replace("__DATA__", json.dumps(data, separators=(",", ":")))
# slide files: build/slides/NN_name.html, each one <section class="slide" ...>...</section>,
# optionally followed by <script>window.SLIDE_INIT["id"]=function(el){...}</script>
parts = sorted((PRES / "build" / os.environ.get("SLIDES_DIR", "slides")).glob("*.html"))
sections, scripts = [], []
for p in parts:
    t = p.read_text()
    i = t.find("<script")
    sections.append(t if i < 0 else t[:i])
    if i >= 0:
        scripts.append(t[i:])
html = html.replace("__SLIDES__", "\n".join(sections)).replace("__SLIDE_SCRIPTS__", "\n".join(scripts))
html = html.replace("__KATEX_CSS__", (PRES / "assets" / "vendor" / "katex.inline.css").read_text())
html = html.replace("__KATEX_JS__", (PRES / "assets" / "vendor" / "katex.min.js").read_text())
html = html.replace("__WORDMARK__", png("sdsu_wordmark_horizontal.png")).replace("__SEAL__", png("sdsu_seal_transparent.png"))
if os.environ.get("ONLY_SLIDE"):   # preview of one slide: open on it and stay on it
    html = html.replace("layout();goPage(0);", "layout();goPage(3);")
    html = html.replace("function goPage(p,atEnd){if(p<0||p>LAST)return;", "function goPage(p,atEnd){if(p<3||p>LAST)return;")
out = PRES / "sample" / outname
out.write_text(html)
print(f"wrote {out.relative_to(ROOT)}: total {total}, missing days {missing}, largest 7-day block {peak}")

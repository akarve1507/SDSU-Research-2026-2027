"""Figures for the written proposal (document/figures/*.pdf), made from the repo's saved data and step code only.

Fig. 2  Dhaka daily temperature (range and mean) and weekly dengue hospital cases, 2022-2024 (S01 data).
Fig. 1  The proposed framework (diagram, Section 2).
Fig. 3  95% band of the temperature model (200 runs, seed 1, all-years fit) against the real daily mean (S03 code).
Fig. 4  Complete model (with the day-night part, hourly) against the real daily range (S03 day-night method, all days).
Fig. 5  Test year: band of the model fitted on 2022-2023 only, against the real 2024 temperatures (S03 code).
Every number quoted in the proposal is checked here against figures/S03_temperature_check/one_wave/results.json.
Run: python presentations/2026-12-17-proposal/document/build/make_figures.py
"""
import importlib.util
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.patches import FancyBboxPatch
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parents[1] / "figures"
OUT.mkdir(exist_ok=True)
RED, BLACK, GRAY, LGRAY = "#A6192E", "#2D2926", "#5F6264", "#8A8D8F"
plt.rcParams.update({"font.family": "Liberation Sans", "font.size": 9, "axes.labelsize": 9, "xtick.labelsize": 8,
                     "ytick.labelsize": 8, "legend.fontsize": 8, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.edgecolor": GRAY, "xtick.color": GRAY, "ytick.color": GRAY, "axes.labelcolor": BLACK,
                     "legend.frameon": False, "savefig.bbox": "tight", "pdf.fonttype": 42})
W = 6.5  # text width (in)

daily = pd.read_csv(ROOT / "figures/S01_data/common/daily_data.csv")
dates = pd.to_datetime(daily["date"]); T = daily["T_mean"].to_numpy(); n = len(daily)
spec = importlib.util.spec_from_file_location("s03", ROOT / "research_steps/S03_temperature_check/step_code.py")
s03 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s03)
fit = json.loads((ROOT / "figures/S02_temperature_fit/one_wave/results.json").read_text())
p, p_tr = fit["params_all_years"], fit["params_without_test_year"]
c = json.loads((ROOT / "figures/S03_temperature_check/one_wave/manifest.json").read_text())["settings"]
res = json.loads((ROOT / "figures/S03_temperature_check/one_wave/results.json").read_text())


def year_axis(ax):
    ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 4, 7, 10]))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b\n%Y"))
    ax.set_xlim(dates.iloc[0], dates.iloc[-1]); ax.grid(axis="y", color="#E3E4E5", lw=0.6)


# Fig. 1: data
cases = daily["dengue_cases_dhaka"]
wk_end, wk = [], []
for b in range(n // 7):
    blk = cases.iloc[7 * b:7 * b + 7]
    wk_end.append(dates.iloc[7 * b + 3]); wk.append(np.nan if blk.isna().any() else blk.sum())
wk = np.array(wk, float)
assert int(cases.sum()) == 188187 and int(np.nanmax(wk)) == 8059 and int(cases.isna().sum()) == 8
fig, (a1, a2) = plt.subplots(2, 1, figsize=(W, 3.6), sharex=True, gridspec_kw={"height_ratios": [1.15, 1], "hspace": 0.12})
a1.fill_between(dates, daily["T_min"], daily["T_max"], color=LGRAY, alpha=0.35, lw=0, label="daily range (minimum to maximum)")
a1.plot(dates, T, color=BLACK, lw=0.8, label="daily mean")
a1.set_ylabel("Temperature (°C)"); a1.legend(loc="lower center", ncol=2, bbox_to_anchor=(0.5, 1.0)); year_axis(a1)
a2.bar(wk_end, wk, width=6, color=RED, lw=0)
miss = np.isnan(wk)
a2.bar(np.array(wk_end)[miss], np.full(miss.sum(), np.nanmax(wk) * 1.05), width=6, color=LGRAY, alpha=0.3, lw=0, label="week with missing days")
a2.set_ylabel("Hospital cases per week"); a2.legend(loc="upper left"); year_axis(a2)
fig.savefig(OUT / "fig2_data.pdf"); plt.close(fig)

# Fig. 1: framework (Section 2)
fig, ax = plt.subplots(figsize=(W, 3.4)); ax.set_xlim(0, 100); ax.set_ylim(0, 70); ax.axis("off")
bw, bh, gap = 17.0, 18.0, 3.75
X = [i * (bw + gap) for i in range(5)]
def box(x, y, title, sub, out=False, dashed=False, w=bw, h=bh):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=1.4", lw=1.0,
                                ec=RED if out else (LGRAY if dashed else BLACK), ls="--" if dashed else "-",
                                fc="#FBEFF1" if out else "white"))
    ax.text(x + w / 2, y + h * 0.66, title, ha="center", va="center", fontsize=6.9, weight="bold",
            color=RED if out else (GRAY if dashed else BLACK), linespacing=1.05)
    if sub: ax.text(x + w / 2, y + h * 0.24, sub, ha="center", va="center", fontsize=5.8, color=GRAY, linespacing=1.05)
def arrow(x0, y0, x1, y1, col=LGRAY, label=None, dy=1.6):
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0), arrowprops=dict(arrowstyle="-|>", color=col, lw=1.0, shrinkA=0, shrinkB=0))
    if label: ax.text((x0 + x1) / 2, (y0 + y1) / 2 + dy, label, ha="center", va="bottom", fontsize=6, color=GRAY, style="italic")
yt, yb, ym = 28, 2, 54
box(X[0], yt, "Stochastic\ntemperature\nmodel", "random seasonal\nand day–night parts")
box(X[1], yt, "Stochastic\nmosquito\nmodel", "random rates and\nlife events")
box(X[2], yt, "Mosquito\npopulation", "mean and spread\nof many paths", out=True)
box(X[3], yt, "Dengue\nrisk", "proportional to\nadult mosquitoes", out=True)
box(X[4], yt, "Dengue model\nand hospital\ncases", "if time allows", dashed=True)
mw = X[1] + bw - X[0]
box(X[0], ym, "MINN", "trained on both models by moment matching", w=mw, h=13)
box(X[0], yb, "Smooth\ntemperature\ncurve", "seasonal and\nday–night sine waves")
box(X[1], yb, "Same\nmosquito model,\nno randomness", "")
box(X[2], yb, "Mosquito\npopulation", "one curve, no spread", out=True)
cy = yt + bh / 2
arrow(X[0] + bw, cy, X[1], cy)
arrow(X[1] + bw, cy, X[2], cy)
arrow(X[2] + bw, cy, X[3], cy, col=RED)
arrow(X[3] + bw, cy, X[4], cy)
cb = yb + bh / 2
arrow(X[0] + bw, cb, X[1], cb); arrow(X[1] + bw, cb, X[2], cb)
arrow(X[0] + bw / 2, yt + bh, X[0] + bw / 2, ym)
arrow(X[1] + bw / 2, yt + bh, X[1] + bw / 2, ym)
ax.annotate("", xy=(X[2] + bw / 2, yt + bh), xytext=(X[1] + bw, ym + 6.5),
            arrowprops=dict(arrowstyle="-|>", color=LGRAY, lw=1.0, connectionstyle="angle,angleA=0,angleB=90", shrinkA=0, shrinkB=0))
ax.text(X[2] + bw / 2 + 1.0, ym + 1.5, "one week ahead", ha="left", va="center", fontsize=6, color=GRAY, style="italic")
ax.annotate("", xy=(X[2] + bw / 2, yb + bh), xytext=(X[2] + bw / 2, yt), arrowprops=dict(arrowstyle="<|-|>", color=RED, lw=1.0, shrinkA=0, shrinkB=0))
ax.text(X[2] + bw / 2 + 1.2, (yb + bh + yt) / 2, "Comparison", ha="left", va="center", fontsize=7, color=RED, weight="bold")
fig.savefig(OUT / "fig1_framework.pdf"); plt.close(fig)

# Fig. 3: 95% band, all-years fit
sim = s03.simulate_daily_mean(p, c, n, c["band_runs"], 1)
lo, hi = np.percentile(sim, [2.5, 97.5], axis=1)
assert abs(100 * ((T >= lo) & (T <= hi)).mean() - res["coverage_all_by_seed"][0]) < 1e-9
assert res["summary"]["95% band coverage, all days, mean of seeds (%)"] == 93.16 and res["summary"]["SD over seeds (%)"] == 0.34
fig, ax = plt.subplots(figsize=(W, 2.3))
ax.fill_between(dates, lo, hi, color=LGRAY, alpha=0.38, lw=0, label="model 95% band (200 runs)")
ax.plot(dates, T, color=BLACK, lw=0.8, label="observed daily mean")
ax.set_ylabel("Daily mean temperature (°C)"); ax.legend(loc="lower center", ncol=2, bbox_to_anchor=(0.5, 1.0)); year_axis(ax)
fig.savefig(OUT / "fig3_band.pdf"); plt.close(fig)

# Fig. 4: complete model (hourly, with day-night part) vs real daily range; same method as S03 day_night_plot, all days
dt = 1 / 24; th = np.arange(n * 24) * dt; mid = np.arange(n) + 0.5; R = sim.shape[1]
rng = np.random.default_rng(1); eps = np.empty((n * 24, R)); e = np.full(R, p["eps_d_bar"])
for k in range(n * 24):
    eps[k] = e; e = e + p["r_d"] * (p["eps_d_bar"] - e) * dt + p["sigma_d"] * np.sqrt(dt) * rng.standard_normal(R)
Th = (np.stack([np.interp(th, mid, sim[:, j]) for j in range(R)], 1) + eps * np.sin(2 * np.pi * (th + p["phi_d"]))[:, None]).reshape(n, 24, R)
mx, mn, me = Th.max(1), Th.min(1), Th.mean(1)
cmp = {"mean": (T.mean(), me.mean()), "max": (daily["T_max"].mean(), mx.mean()), "min": (daily["T_min"].mean(), mn.mean()),
       "half range": (((daily["T_max"] - daily["T_min"]) / 2).mean(), ((mx - mn) / 2).mean())}
assert {k: tuple(round(float(v), 2) for v in x) for k, x in cmp.items()} == \
    {"mean": (27.11, 27.09), "max": (31.28, 31.01), "min": (23.56, 23.15), "half range": (3.86, 3.93)}
fig, ax = plt.subplots(figsize=(W, 2.3))
ax.fill_between(dates, daily["T_min"], daily["T_max"], color=LGRAY, alpha=0.42, lw=0, label="observed daily range")
ax.fill_between(dates, mn[:, 0], mx[:, 0], color=RED, alpha=0.28, lw=0, label="model, one run (hourly range)")
ax.plot(dates, T, color=BLACK, lw=0.7, label="observed daily mean")
ax.set_ylabel("Temperature (°C)"); ax.legend(loc="lower center", ncol=3, bbox_to_anchor=(0.5, 1.0)); year_axis(ax)
fig.savefig(OUT / "fig4_observed.pdf"); plt.close(fig)

# Fig. 5: test year
simt = s03.simulate_daily_mean(p_tr, c, n, c["band_runs"], 1)
lot, hit = np.percentile(simt, [2.5, 97.5], axis=1); test = (dates.dt.year == 2024).to_numpy()
assert abs(100 * ((T >= lot) & (T <= hit))[test].mean() - res["coverage_test_by_seed"][0]) < 1e-9
assert res["summary"]["95% band coverage on 2024, model fitted without it, mean of seeds (%)"] == 87.76
fig, ax = plt.subplots(figsize=(W, 2.3))
tr = ~test; tr[np.argmax(test)] = True
ax.fill_between(dates[tr], lot[tr], hit[tr], color=LGRAY, alpha=0.38, lw=0, label="band, fitted years 2022-2023")
ax.fill_between(dates[test], lot[test], hit[test], color=RED, alpha=0.22, lw=0, label="band predicted for 2024")
ax.axvline(dates[np.argmax(test)], color=RED, lw=0.9, ls="--")
ax.plot(dates, T, color=BLACK, lw=0.8, label="observed daily mean")
ax.set_ylabel("Daily mean temperature (°C)"); ax.legend(loc="lower center", ncol=3, bbox_to_anchor=(0.5, 1.0)); year_axis(ax)
fig.savefig(OUT / "fig5_test_year.pdf"); plt.close(fig)
print("figures written to", OUT)

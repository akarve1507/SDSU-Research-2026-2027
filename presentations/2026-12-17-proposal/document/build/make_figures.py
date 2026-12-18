"""Figures for the written proposal (document/figures/*.pdf), made from the repo's saved data and step code only.

Figure 1  The proposed framework, the five boxes of slide 8 (Section 2.4): fig1_framework.pdf
Figure 2  Development rate at the average temperature and with temperature swings, as on slide 10 (Section 4.1): fig_justification.pdf
Figure 3  Dhaka daily temperature (range and mean) and weekly dengue hospital cases, 2022-2024, S01 data (Section 5.3): fig2_data.pdf
Figure 4  95% band of the temperature model (200 runs, seed 1, all-years fit) against the real daily mean, S03 code (Section 5.4.4): fig3_band.pdf
Figure 5  Complete model (with the day-night part, hourly) against the real daily range (Section 5.4.4): fig4_observed.pdf
Removed from the proposal on 17 Dec: the 2024 test-year figure, now saved to the archive folder only.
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


# Figure 3: data (Section 5.3), file fig2_data.pdf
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

# Figure 2: justification (Section 4.1), drawn from the same function and points as slide 10
a0j, a1j, a2j, epj = 8.044e-5, 11.386, 40.1461, 1e-6
def thj(T):
    T = np.asarray(T, float)
    return np.where((T >= a1j) & (T <= a2j), epj + a0j * T * (T - a1j) * np.sqrt(np.clip(a2j - T, 0, None)), epj)
mj, loj, hij = 27.11, 27.11 - 7, 27.11 + 7
rmj, raj = float(thj(mj)), float((thj(loj) + thj(hij)) / 2)
assert round(rmj, 3) == 0.124 and round(float(thj(loj)), 3) == 0.063 and round(float(thj(hij)), 3) == 0.153 and round(raj, 3) == 0.108
fig, ax = plt.subplots(figsize=(W * 0.78, 2.9))
Tg = np.arange(12, 40.0001, 0.05)
ax.plot(Tg, thj(Tg), color=BLACK, lw=1.6, zorder=2)
ax.plot([mj, mj], [0, rmj], color=BLACK, lw=0.9, ls=(0, (3, 3)), zorder=2)
ax.plot([loj, hij], [thj(loj), thj(hij)], color=RED, lw=1.3, zorder=3)
ax.scatter([loj, hij], [thj(loj), thj(hij)], s=22, color=RED, zorder=4)
ax.scatter([mj], [rmj], s=42, color=BLACK, zorder=5, label="Rate at the average\ntemperature (27.1 °C)")
ax.scatter([mj], [raj], s=42, color=RED, zorder=5, label="Average rate when the\ntemperature swings (half the\ntime at 20 °C, half at 34 °C)")
from matplotlib.patches import Ellipse
ax.add_patch(Ellipse((mj, (rmj + raj) / 2), 2.6, (rmj - raj) + 0.03, fill=False, ec=RED, lw=1.1, zorder=4))
ax.set_xlim(12, 40); ax.set_ylim(0, 0.16)
ax.set_xticks([15, 20, 25, 30, 35, 40]); ax.set_yticks([0, 0.05, 0.10, 0.15])
ax.set_xlabel("Temperature (°C)"); ax.set_ylabel("Development rate,\naquatic stage to adult (per day)")
ax.grid(axis="y", color="#E3E4E5", lw=0.6); ax.spines[["top", "right"]].set_visible(False)
ax.legend(loc="upper left", frameon=False, fontsize=6.8, handletextpad=0.4, borderaxespad=0.1, labelspacing=0.8, handlelength=1.0)
fig.savefig(OUT / "fig_justification.pdf"); plt.close(fig)

# Figure 1: framework (Section 2), the same five boxes as the proposal slide
fig, ax = plt.subplots(figsize=(W, 1.6)); ax.set_xlim(0, 100); ax.set_ylim(0, 24); ax.axis("off")
boxes = [("Stochastic\ntemperature", "Seasonal and\nday-to-day", False),
         ("Stochastic\nmosquito", "Temperature plus\nrandom life events", False),
         ("MINN", "Learns both\nmodels", False),
         ("Mosquito\npopulation", "Predicted mean\nand spread", True),
         ("Dengue\nrisk", "Proportional to\nmosquito numbers", True)]
bw, gap = 17.2, 3.5
for i, (t, d, out) in enumerate(boxes):
    x = i * (bw + gap)
    ax.add_patch(FancyBboxPatch((x, 1), bw, 22, boxstyle="round,pad=0,rounding_size=1.4", lw=1.0,
                                ec=RED if out else BLACK, fc="#FBEFF1" if out else "white"))
    ax.text(x + bw / 2, 16.2, t, ha="center", va="center", fontsize=8, weight="bold", color=RED if out else BLACK, linespacing=1.05)
    ax.text(x + bw / 2, 6.3, d, ha="center", va="center", fontsize=6.8, color=GRAY, linespacing=1.1)
    if i:
        ax.annotate("", xy=(x - 0.3, 12), xytext=(x - gap + 0.3, 12), arrowprops=dict(arrowstyle="-|>", color=RED if i == 4 else LGRAY, lw=1.1))
fig.savefig(OUT / "fig1_framework.pdf"); plt.close(fig)

# Figure 4: 95% band, all-years fit, file fig3_band.pdf
sim = s03.simulate_daily_mean(p, c, n, c["band_runs"], 1)
lo, hi = np.percentile(sim, [2.5, 97.5], axis=1)
assert abs(100 * ((T >= lo) & (T <= hi)).mean() - res["coverage_all_by_seed"][0]) < 1e-9
assert res["summary"]["95% band coverage, all days, mean of seeds (%)"] == 93.16 and res["summary"]["SD over seeds (%)"] == 0.34
fig, ax = plt.subplots(figsize=(W, 2.3))
ax.fill_between(dates, lo, hi, color=LGRAY, alpha=0.38, lw=0, label="model 95% band (200 runs)")
ax.plot(dates, T, color=BLACK, lw=0.8, label="observed daily mean")
ax.set_ylabel("Daily mean temperature (°C)"); ax.legend(loc="lower center", ncol=2, bbox_to_anchor=(0.5, 1.0)); year_axis(ax)
fig.savefig(OUT / "fig3_band.pdf"); plt.close(fig)

# Figure 5: complete model (hourly, with day-night part) vs real daily range; same method as S03 day_night_plot, all days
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

# Removed from the proposal (17 Dec): test year, saved to the archive only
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
fig.savefig(OUT.parent / "archive" / "v8_before_final_2026-12-17" / "figures" / "fig5_test_year_removed.pdf"); plt.close(fig)
print("figures written to", OUT)

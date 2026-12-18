"""Source for the proposal's claim (Sections 2.4 and 5.4.1): mean of the stochastic temperature model vs the smooth profile.
Model: one_wave plug-in, params_all_years (S02), S03 settings (sin bound 0.1, daily step, one-year warm-up); 10 seeds x 2000 runs pooled.
Run from the repo root: python presentations/2026-12-17-proposal/checks/sources/mean_vs_smooth_profile.py"""
import json, sys
import numpy as np, pandas as pd
sys.path.insert(0, 'research_steps')
import common
from plugins import registry
import plugins.temperature.one_wave  # noqa: F401
c = json.load(open('figures/S03_temperature_check/one_wave/manifest.json'))['settings']
p = json.load(open('figures/S02_temperature_fit/one_wave/results.json'))['params_all_years']
tm = registry.get('temperature', 'one_wave')
n = 1096
tot = np.zeros(n); runs = 0
for seed in range(1, 11):
    S = np.asarray(tm.simulate_daily_mean(p, c, n, 2000, seed)); S = S if S.shape[0] == n else S.T
    tot += S.sum(1); runs += S.shape[1]
d = tot / runs - np.asarray(tm.smooth_curve(p, np.arange(n)))
dates = pd.date_range('2022-01-01', periods=n)
print(f'runs pooled: {runs}')
print(f'max |mean - smooth| = {np.abs(d).max():.2f} C on {dates[np.abs(d).argmax()].date()}')
idx = np.where(np.abs(d) > 0.2)[0]
for r in np.split(idx, np.where(np.diff(idx) > 1)[0] + 1):
    print(f'{dates[r[0]].date()} to {dates[r[-1]].date()}: {len(r)} days, difference {d[r].min():+.2f} to {d[r].max():+.2f} C')
print(f'mean |difference| on other days = {np.abs(np.delete(d, idx)).mean():.3f} C')

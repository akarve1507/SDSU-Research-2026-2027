"""S04_mosquito: each track's temperature model linked hour by hour to the Vaidya-Wang mosquito model (A aquatic, M adult females).
One smooth run (no randomness anywhere) and runs x seeds random runs (random temperature + random mosquito events).
The model is the mosquito plug-in chosen in the settings (DECISIONS P41; now vaidya_wang_allen in
plugins/mosquito/vaidya_wang_allen.py): mosquito rates, k, C, the noise terms (Allen's method) and the step rules copied
unchanged from src/mosquito_combined_model.py (one_wave) and src/two_waves_model.py (two_waves)."""
import os, sys
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from plugins import context as plugin_context
from plugins.temperature.base import OMEGA, temperature_for
from plugins.mosquito.base import N_DAYS          # 1 Jan 2022 - 31 Dec 2024

STEP = 'S04_mosquito'
DEPENDS = ['S02_temperature_fit']
PER_TRACK = True
USES = {'temperature': 'code', 'mosquito': 'run'}  # plug-in roles (DECISIONS P41)
PROVIDES = {'mosquito_daily_adults': 'file:daily_adults.csv', 'mosquito_runs': 'file:runs.csv', 'mosquito_model': 'plugin:mosquito'}

def settings(c):
    keys = ['temperature_model', 'sin_limit', 'warmup_days', 'mosquito']
    return {k: c.get(k) for k in keys}

# ---- kept for code outside the steps (same names and results as before 16 Dec 2026); the code is in
#      plugins/mosquito/vaidya_wang_allen.py and plugins/temperature/<name>.py ----
def _mos():
    from plugins import registry
    return registry.get('mosquito', 'vaidya_wang_allen')

def delta(T): return _mos().delta(T)          # egg laying
def theta(T): return _mos().theta(T)          # aquatic -> adult
def mu_a(T): return _mos().mu_a(T)            # aquatic death
def mu_m(T): return _mos().mu_m(T)            # adult death

def smooth_curve(p, t):
    return temperature_for(p).smooth_curve(p, t)

def simulate(p, c, n_runs, seed, random_T=True, random_dn=True, random_mosq=True, n_days=N_DAYS):
    """Hourly coupled model (the mosquito plug-in chosen in the settings, default vaidya_wang_allen). See the plug-in file."""
    mos = plugin_context.resolve_role(c, 'mosquito') if 'mosquito' in (c.get('plugins') or {}) else _mos()
    return mos.simulate(p, c, n_runs, seed, random_T, random_dn, random_mosq, n_days)

def run(c, inputs, out):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.dates as mdates, matplotlib.ticker
    ctx = plugin_context.Context(c, inputs, STEP, DEPENDS); mos = plugin_context.resolve_role(c, 'mosquito')
    p = ctx.view(mos)['temperature_params']; m = c['mosquito']; simulate = mos.simulate
    dates = pd.date_range('2022-01-01', periods=N_DAYS, freq='D')
    A0, M0, _ = simulate(p, c, 1, 0, False, False, False)
    smooth_A, smooth_M = float(A0.mean()), float(M0.mean())
    rows = [{'run': 'smooth (no randomness)', 'seed': '', 'mean aquatic A': smooth_A, 'mean adults M': smooth_M, 'change in M vs smooth (%)': 0.0}]
    keep = None
    for s in m['seeds']:
        A, M, _ = simulate(p, c, m['runs'], s)
        rows.append({'run': f'random ({m["runs"]} runs)', 'seed': s, 'mean aquatic A': float(A.mean()), 'mean adults M': float(M.mean()),
                     'change in M vs smooth (%)': 100 * (M.mean() / smooth_M - 1)})
        if keep is None: keep = M
    tab = pd.DataFrame(rows); tab.round(4).to_csv(os.path.join(out, 'runs.csv'), index=False)
    lo, med, hi = np.percentile(keep, [2.5, 50, 97.5], axis=1)
    pd.DataFrame({'date': dates.strftime('%Y-%m-%d'), 'M smooth': M0[:, 0], 'M random mean (seed 1)': keep.mean(axis=1),
                  'M random 2.5%': lo, 'M random median': med, 'M random 97.5%': hi,
                  **{f'M random {q}%': np.percentile(keep, q, axis=1) for q in (5, 95, 7.5, 92.5)}}).round(3).to_csv(os.path.join(out, 'daily_adults.csv'), index=False)
    rnd = tab[tab['seed'] != '']
    summary = {'smooth run: mean adults M': int(round(smooth_M)), 'smooth run: mean aquatic A': int(round(smooth_A)),
               'random runs, seed 1: mean adults M': int(round(float(rnd['mean adults M'].iloc[0]))),
               'random runs, mean of seeds: mean adults M': int(round(float(rnd['mean adults M'].mean()))),
               'change in M, seed 1 (%)': round(float(rnd['change in M vs smooth (%)'].iloc[0]), 2),
               'change in M, mean of seeds (%)': round(float(rnd['change in M vs smooth (%)'].mean()), 2),
               'smooth run: lowest daily M': int(round(float(M0.min()))), 'smooth run: highest daily M': int(round(float(M0.max())))}
    fig, ax = plt.subplots(figsize=(12, 4.8))
    ax.fill_between(dates, lo, hi, color='tab:orange', alpha=0.25, label=f'95% band ({m["runs"]} random runs, seed 1)')
    ax.plot(dates, keep.mean(axis=1), color='tab:orange', lw=1.2, label='Average of random runs (seed 1)')
    ax.plot(dates, M0[:, 0], color='k', lw=1.2, label='Smooth run')
    ax.set_xlabel('Date (2022-2024)'); ax.set_ylabel('Adult female mosquitoes M'); ax.grid(alpha=0.3)
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f'{v:,.0f}'))
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y')); ax.legend(frameon=False, fontsize=9, loc='upper left', bbox_to_anchor=(1.01, 1))
    ax.set_title(f'Mosquito model, track {c["track"]}'); fig.tight_layout(); fig.savefig(os.path.join(out, 'adults.png'), dpi=200); plt.close(fig)
    # 95/90/85% bands of the adults (DECISIONS A11 and D1: repeat the temperature bands for mosquitoes; tracker R-B5)
    LEVELS = {95: (2.5, 97.5), 90: (5, 95), 85: (7.5, 92.5)}; band_rows = []
    edges = {L: np.percentile(keep, LEVELS[L], axis=1) for L in LEVELS}; inner = {95: 90, 90: 85, 85: None}
    for L in LEVELS:
        band_rows.append({'band (%)': L, 'percentiles': f'{LEVELS[L][0]}-{LEVELS[L][1]}', 'mean width (adults)': float((edges[L][1] - edges[L][0]).mean()),
                          'lowest lower edge (adults)': float(edges[L][0].min()), 'highest upper edge (adults)': float(edges[L][1].max())})
    fig, ax = plt.subplots(figsize=(12, 4.8))
    for L, alpha in zip(LEVELS, (0.18, 0.41, 0.65)):      # rings: each shade is drawn once, so the legend matches the plot
        lo_L, hi_L = edges[L]; k_in = inner[L]
        if k_in is None: ax.fill_between(dates, lo_L, hi_L, color='tab:orange', alpha=alpha, lw=0, label=f'{L}% band ({m["runs"]} random runs, seed 1)')
        else:
            ax.fill_between(dates, lo_L, edges[k_in][0], color='tab:orange', alpha=alpha, lw=0, label=f'{L}% band ({m["runs"]} random runs, seed 1)')
            ax.fill_between(dates, edges[k_in][1], hi_L, color='tab:orange', alpha=alpha, lw=0)
    ax.plot(dates, keep.mean(axis=1), color='tab:red', lw=1.1, label='Average of random runs (seed 1)')
    ax.plot(dates, M0[:, 0], color='k', lw=1.2, label='Smooth run')
    ax.set_xlabel('Date (2022-2024)'); ax.set_ylabel('Adult female mosquitoes M'); ax.grid(alpha=0.3)
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f'{v:,.0f}'))
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y')); ax.legend(frameon=False, fontsize=9, loc='upper left', bbox_to_anchor=(1.01, 1))
    ax.set_title(f'Adult mosquitoes: 95/90/85% bands, track {c["track"]}'); fig.tight_layout(); fig.savefig(os.path.join(out, 'adults_bands_95_90_85.png'), dpi=200); plt.close(fig)
    pd.DataFrame(band_rows).round(2).to_csv(os.path.join(out, 'adult_bands.csv'), index=False)
    for r in band_rows: summary[f'{r["band (%)"]}% band of adults, mean width (seed 1)'] = int(round(r['mean width (adults)']))
    return {'summary': summary, 'runs': tab.to_dict(orient='records'), 'adult_bands': band_rows}

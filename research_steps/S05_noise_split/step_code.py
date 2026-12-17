"""S05_noise_split: which randomness changes the mosquito numbers? (step ④a; professor 10 Dec §1: randomness from two
sources, temperature and the mosquito events). Uses the coupled model of S04 (the mosquito plug-in) unchanged and switches each source on or off:
  smooth (nothing random) · temperature only (daily mean part + day-night size) · daily mean temperature only · day-night size only
  · mosquito events only · everything random.
For each case and each seed: mean adults M and aquatic A over all days 2022-2024 and runs, change in M vs the smooth run,
and a 95% confidence interval of that change over the runs."""
import os, sys, importlib.util
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from plugins import context as plugin_context

STEP = 'S05_noise_split'
DEPENDS = ['S02_temperature_fit', 'S04_mosquito']
PER_TRACK = True
USES = {'temperature': 'code', 'mosquito': 'run'}   # plug-in roles (DECISIONS P41)
PROVIDES = {'noise_split': 'file:noise_split.csv'}

CASES = [  # name, random_T (daily mean part: one_wave A_temp, two_waves X), random_dn (day-night size), random_mosq (mosquito events)
    ('smooth (nothing random)', False, False, False),
    ('temperature only', True, True, False),
    ('daily mean temperature only', True, False, False),
    ('day-night size only', False, True, False),
    ('mosquito events only', False, False, True),
    ('everything random', True, True, True)]

def settings(c):
    if os.environ.get('RESEARCH_QUICK') == '1' and 'RESEARCH_OUT' not in os.environ:
        raise SystemExit('S05: RESEARCH_QUICK=1 is only for notebook check runs. Run "unset RESEARCH_QUICK", then run.py again.')
    return {k: c.get(k) for k in ['temperature_model', 'sin_limit', 'warmup_days', 'mosquito']}

def s04():
    """The S04 step code (kept; the model itself is now the mosquito plug-in, used directly in run())."""
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'S04_mosquito', 'step_code.py')
    spec = importlib.util.spec_from_file_location('S04_for_S05', path); mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod); return mod

def run(c, inputs, out):
    if os.environ.get('RESEARCH_QUICK') == '1':   # reduced settings for the notebook check run only
        import copy as _cp; c = _cp.deepcopy(c); c['mosquito']['runs'] = 10; c['mosquito']['seeds'] = c['mosquito']['seeds'][:1]
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.dates as mdates, matplotlib.ticker
    ctx = plugin_context.Context(c, inputs, STEP, DEPENDS); mos = plugin_context.resolve_role(c, 'mosquito')
    sim = mos.simulate; p = ctx.view(mos)['temperature_params']; m = c['mosquito']
    A0, M0, _ = sim(p, c, 1, 0, False, False, False); smooth_M = float(M0.mean())
    rows, daily = [], {}
    for name, rT, rD, rM in CASES:
        seeds = [None] if not (rT or rD or rM) else m['seeds']
        for s in seeds:
            if s is None: A, M = A0, M0
            else: A, M, _ = sim(p, c, m['runs'], s, rT, rD, rM)
            per_run = 100 * (M.mean(axis=0) / smooth_M - 1); k = len(per_run)
            half = 1.959964 * per_run.std(ddof=1) / np.sqrt(k) if k > 1 else 0.0
            rows.append({'case': name, 'seed': '' if s is None else s, 'runs': M.shape[1], 'mean aquatic A': float(A.mean()),
                         'mean adults M': float(M.mean()), 'change in M vs smooth (%)': 100 * (M.mean() / smooth_M - 1),
                         '95% CI low (%)': float(per_run.mean() - half), '95% CI high (%)': float(per_run.mean() + half)})
            if s in (None, m['seeds'][0]): daily[name] = M.mean(axis=1)
    tab = pd.DataFrame(rows); tab.round(4).to_csv(os.path.join(out, 'noise_split.csv'), index=False)
    g = tab[tab['seed'] != ''].groupby('case', sort=False)['change in M vs smooth (%)']
    means = g.mean(); both = means['everything random']
    summary = {'smooth run: mean adults M': int(round(smooth_M))}
    for name in means.index:
        summary[f'{name}: change in M, mean of seeds (%)'] = f'{means[name]:.2f}'
    se = {}                                          # standard error of the mean of seeds, from each seed's 95% CI
    for name in ['temperature only', 'everything random']:
        h = tab[(tab['case'] == name) & (tab['seed'] != '')]
        se[name] = float(np.sqrt((((h['95% CI high (%)'] - h['95% CI low (%)']) / (2 * 1.959964))**2).sum()) / len(h))
    share = means['temperature only'] / both        # the two cases use different random numbers: 95% interval by the delta method
    half = 1.959964 * abs(share) * np.sqrt((se['temperature only'] / means['temperature only'])**2 + (se['everything random'] / both)**2)
    summary['temperature only, as a share of the change with everything random (%)'] = f'{100 * share:.1f} (95% interval {100 * (share - half):.1f} to {100 * (share + half):.1f})'
    dates = pd.date_range('2022-01-01', periods=len(M0), freq='D')
    fig, ax = plt.subplots(figsize=(12, 4.8))
    for name, col in zip(daily, ['k', 'tab:red', 'tab:orange', 'tab:purple', 'tab:blue', 'tab:green']):
        sm = name.startswith('smooth')           # smooth line dashed and on top: it lies almost on "mosquito events only"
        ax.plot(dates, daily[name], lw=1.2 if sm else 1.0, ls='--' if sm else '-', zorder=5 if sm else 2, color=col,
                label=name + ('' if sm else f' (mean of runs, seed {m["seeds"][0]})'))
    ax.set_xlabel('Date (2022-2024)'); ax.set_ylabel('Adult female mosquitoes M'); ax.grid(alpha=0.3)
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f'{v:,.0f}'))
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y')); ax.legend(frameon=False, fontsize=9, loc='upper left', bbox_to_anchor=(1.01, 1))
    ax.set_title(f'Which randomness changes the adults? Track {c["track"]}'); fig.tight_layout(); fig.savefig(os.path.join(out, 'noise_split.png'), dpi=200); plt.close(fig)
    return {'summary': summary, 'cases': tab.to_dict(orient='records')}

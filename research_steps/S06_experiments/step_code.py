"""S06_experiments: the effect of temperature randomness on the mosquitoes (step ④b; professor 10 Dec §7: change the
temperature values away from the fitted ones and show how much the mosquito population changes; DECISIONS G8).
For each setting: one smooth run and `runs` random runs (seed = first seed) of the S04 coupled model with that setting;
change in mean adults M (all days 2022-2024), random vs smooth, with a 95% confidence interval over the runs.
Sweeps (one value at a time, all others at their fitted values):
  noise sizes   one_wave: sigma_m, sigma_d      two_waves: sigma (random part X), sigma_d
  wave sizes    one_wave: eps_m_bar, eps_d_bar  two_waves: eps_1, eps_2, eps_d_bar
  carrying capacity C and time step (dt_hours)."""
import os, sys, copy, importlib.util
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from plugins import context as plugin_context
from plugins.temperature.base import temperature_for

STEP = 'S06_experiments'
DEPENDS = ['S02_temperature_fit', 'S04_mosquito']
PER_TRACK = True
USES = {'temperature': 'code', 'mosquito': 'run'}   # plug-in roles (DECISIONS P41)
PROVIDES = {'experiments': 'file:experiments.csv'}

NAMES = {'sigma_m': 'σm, seasonal noise', 'sigma': 'σ, daily temperature noise (X)', 'sigma_d': 'σd, day-night noise',
         'eps_m_bar': 'ε̄m, seasonal wave size', 'eps_1': 'ε1, yearly wave size', 'eps_2': 'ε2, half-year wave size',
         'eps_d_bar': 'ε̄d, day-night wave size'}

def settings(c):
    if os.environ.get('RESEARCH_QUICK') == '1' and 'RESEARCH_OUT' not in os.environ:
        raise SystemExit('S06: RESEARCH_QUICK=1 is only for notebook check runs. Run "unset RESEARCH_QUICK", then run.py again.')
    return {k: c.get(k) for k in ['temperature_model', 'sin_limit', 'warmup_days', 'mosquito', 'experiments']}

def s04():
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'S04_mosquito', 'step_code.py')
    spec = importlib.util.spec_from_file_location('S04_for_S06', path); mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod); return mod

def one_setting(sim, p, c, runs, seed):
    _, M0, _ = sim(p, c, 1, 0, False, False, False); _, M, _ = sim(p, c, runs, seed)
    sm = float(M0.mean()); per_run = 100 * (M.mean(axis=0) / sm - 1); half = 1.959964 * per_run.std(ddof=1) / np.sqrt(len(per_run))
    return {'smooth mean adults': sm, 'random mean adults': float(M.mean()), 'change (%)': 100 * (M.mean() / sm - 1),
            '95% CI low (%)': float(per_run.mean() - half), '95% CI high (%)': float(per_run.mean() + half)}

def run(c, inputs, out):
    if os.environ.get('RESEARCH_QUICK') == '1':   # reduced settings for the notebook check run only
        import copy as _cp; c = _cp.deepcopy(c); c['mosquito']['runs'] = 10; c['mosquito']['seeds'] = c['mosquito']['seeds'][:1]
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    ctx = plugin_context.Context(c, inputs, STEP, DEPENDS); mos = plugin_context.resolve_role(c, 'mosquito')
    sim = mos.simulate; p0 = ctx.view(mos)['temperature_params']; e = c['experiments']
    runs, seed = c['mosquito']['runs'], c['mosquito']['seeds'][0]
    tm = temperature_for(p0, c)                       # the values swept are named by the temperature plug-in
    noise = list(tm.NOISE_KEYS); waves = list(tm.WAVE_KEYS)
    for k in noise + waves: NAMES.setdefault(k, tm.PARAM_LABELS.get(k, k))
    rows = []; fitted = one_setting(sim, p0, c, runs, seed)
    for group, keys, factors in [('noise size', noise, e['noise_factors']), ('wave size', waves, e['wave_factors'])]:
        for k in keys:
            for f in factors:
                if f == 1: r = fitted
                else:
                    p = dict(p0); p[k] = p0[k] * f; r = one_setting(sim, p, c, runs, seed)
                rows.append({'group': group, 'parameter': NAMES[k], 'key': k, 'factor': f, 'value': p0[k] * f, **r})
    for C in e['C_values']:
        cc = copy.deepcopy(c); cc['mosquito']['C'] = C
        r = fitted if C == c['mosquito']['C'] else one_setting(sim, p0, cc, runs, seed)
        rows.append({'group': 'carrying capacity', 'parameter': 'C', 'key': 'C', 'factor': C / c['mosquito']['C'], 'value': C, **r})
    for dth in e['dt_hours']:
        cc = copy.deepcopy(c); cc['mosquito']['dt_hours'] = dth
        r = fitted if dth == c['mosquito']['dt_hours'] else one_setting(sim, p0, cc, runs, seed)
        rows.append({'group': 'time step', 'parameter': 'dt (hours)', 'key': 'dt_hours', 'factor': dth / c['mosquito']['dt_hours'], 'value': dth, **r})
    tab = pd.DataFrame(rows)
    tab['smooth mean adults vs fitted (%)'] = 100 * (tab['smooth mean adults'] / fitted['smooth mean adults'] - 1)
    tab['random mean adults vs fitted (%)'] = 100 * (tab['random mean adults'] / fitted['random mean adults'] - 1)
    tab.round(5).to_csv(os.path.join(out, 'experiments.csv'), index=False)
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.6), sharey=True)
    for ax, group in zip(axes, ['noise size', 'wave size']):
        for k in (noise if group == 'noise size' else waves):
            g = tab[tab['key'] == k]
            ax.errorbar(g['factor'], g['change (%)'], yerr=[g['change (%)'] - g['95% CI low (%)'], g['95% CI high (%)'] - g['change (%)']], marker='o', capsize=3, label=NAMES[k])
        ax.axvline(1, color='0.6', ls=':', lw=1); ax.set_xlabel('Factor × fitted value'); ax.grid(alpha=0.3); ax.legend(frameon=False, fontsize=9)
        ax.set_title(f'{group.capitalize()}s')
    axes[0].set_ylabel('Change in mean adults, random vs smooth (%)')
    fig.suptitle(f'Effect of temperature randomness on adult mosquitoes, track {c["track"]}'); fig.tight_layout()
    fig.savefig(os.path.join(out, 'experiments.png'), dpi=200); plt.close(fig)
    summary = {'fitted values: change in adults (%)': round(fitted['change (%)'], 2)}
    for k in noise + waves:
        g = tab[tab['key'] == k].set_index('factor')['change (%)']
        g = g.sort_index(); summary[f'{NAMES[k]}: change at × {g.index[0]:g} / × {g.index[-1]:g} (%)'] = f'{g.iloc[0]:.2f} / {g.iloc[-1]:.2f}'
        h = tab[tab['key'] == k].set_index('factor').sort_index()['random mean adults vs fitted (%)']
        summary[f'{NAMES[k]}: mean adults (random runs) at × {h.index[0]:g} / × {h.index[-1]:g}, vs fitted values (%)'] = f'{h.iloc[0]:+.2f} / {h.iloc[-1]:+.2f}'
    for grp in ['carrying capacity', 'time step']:
        g = tab[tab['group'] == grp]
        summary[f'{grp}: change over {", ".join(f"{v:g}" for v in g["value"])} (%)'] = ' / '.join(f'{v:.2f}' for v in g['change (%)'])
    return {'summary': summary, 'rows': tab.to_dict(orient='records')}

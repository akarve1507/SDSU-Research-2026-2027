"""S09e_dengue_seed: step 5, part c (Anusha 14 Dec; DECISIONS P29). Dengue already present on 1 Jan 2022.
Base: S09d; the model is the dengue plug-in chosen for S09e (now seeded_start, plugins/dengue/seeded_start.py;
DECISIONS P41). S09d is S09's full dengue model with the Mordecai et al. 2017 dengue rates, imports only from 1 Jan 2022 and
immunity fading after 2 years on average. One change: on 1 Jan 2022, I0 people move from Hs to Hi (infectious people at the start of 2022;
Bangladesh reported 28,429 dengue hospitalisations in 2021, so dengue was present at the end of 2021). I0 = 0 is S09d.
Fit (no randomness), for each dengue column: grid over C / N_H, the not-immune share at the start of the warm-up year and I0;
the reported share in closed form (S09). I0 is a starting value, fitted on the training weeks (2022-2023) like the other values.
Main run: at the best I0 for the Dhaka column, S09's own fit (finer grid over C / N_H and the not-immune share) and random version
(200 runs, 95/90/85% bands) run unchanged. Training weeks end in 2022-2023, test 2024."""
import os, sys, importlib.util
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from plugins import context as plugin_context
from plugins.dengue.waning_immunity import omega_of

STEP = 'S09e_dengue_seed'
DEPENDS = ['S01_data', 'S02_temperature_fit', 'S04_mosquito', 'S09_dengue_model', 'S09c_dengue_mordecai', 'S09d_dengue_waning']   # code of S04, S09, S09c, S09d
PER_TRACK = True
USES = {'temperature': 'code', 'mosquito': 'code', 'dengue_s09e': 'run'}   # plug-in roles (DECISIONS P41)

def settings(c):
    return {k: c.get(k) for k in ['temperature_model', 'sin_limit', 'warmup_days', 'mosquito', 'dengue', 'dengue_mordecai', 'dengue_waning', 'dengue_seed', 'test_year']}

def load(name, rel):
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), rel)
    spec = importlib.util.spec_from_file_location(name, path); mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod); return mod

def seed_copy(name, b0):
    """Kept name: the model copy with I0 infectious people on 1 Jan 2022 (now in plugins/dengue/seeded_start.py).
    Returns (model, module with omega_of) as before."""
    from plugins.dengue import seeded_start, waning_immunity
    return seeded_start.seed_copy(name, b0), waning_immunity

def run(c, inputs, out):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    ctx = plugin_context.Context(c, inputs, STEP, DEPENDS); dm = plugin_context.resolve_role(c, 'dengue_s09e'); view = ctx.view(dm)
    S4 = view['mosquito_model']; S9p = load('S09_procedure_for_S09e', os.path.join('S09_dengue_model', 'step_code.py'))   # S09's fit and tables
    b0 = c['dengue']['bite_rate']; S9 = dm.model(c, 'S09_for_S09e')
    wc = dict(c['dengue_waning']); wc.pop('immunity_years'); y_main = wc.pop('immunity_years_main'); S9.OMEGA_W = omega_of(y_main)
    sc_ = dict(c['dengue_seed']); seeds = [float(v) for v in sc_.pop('seed_infectious')]
    if os.environ.get('RESEARCH_QUICK') == '1':
        seeds = [0.0, 1000.0]
    d = dict(c['dengue']); d.update(c['dengue_mordecai']); d.update(wc); d.update(sc_); cc = dict(c); cc['dengue'] = d
    p = view['temperature_params_train']
    daily = ctx['daily_data']; dates = pd.to_datetime(daily['date']); N = S9.N_DAYS
    week = np.arange(N) // 7; nw = week.max() + 1; full = np.bincount(week) == 7
    wk_end = np.array([dates.iloc[min(7 * w_ + 6, N - 1)] for w_ in range(nw)]); years = pd.DatetimeIndex(wk_end).year
    train = (years != c['test_year']) & full; testw = (years == c['test_year']) & full
    dq = S9p.quick(cc)
    r_lo, r_hi, r_n = dq['ratio_grid']; s_lo, s_hi, s_n = dq['susceptible_grid']
    rs = np.geomspace(r_lo, r_hi, int(r_n)); ss_ = np.linspace(s_lo, s_hi, int(s_n))
    G3 = np.array(np.meshgrid(np.arange(len(rs)), np.arange(len(ss_)), np.arange(len(seeds)), indexing='ij')).reshape(3, -1)
    S9.SEED_I = np.array([seeds[k] for k in G3[2]])
    X = S9p.weekly(S9.simulate(S4, p, cc, d, rs[G3[0]], ss_[G3[1]]), week)
    rows, best = [], {}
    for name, col in S9p.COLUMNS.items():
        y, okw = S9p.real_weekly(daily, col, week); tr = train & okw
        rho = S9p.best_rho(X[tr], y[tr]); Ls = S9p.loss(X[tr], y[tr], rho)
        for k, sv in enumerate(seeds):
            m = G3[2] == k; j = np.flatnonzero(m)[int(np.argmin(Ls[m]))]; pr = rho[j] * X[:, j]
            row = {'dengue column': name, 'infectious people on 1 Jan 2022 (I0)': sv, 'carrying capacity per person (C / N_H)': rs[G3[0, j]],
                   'not-immune share at the start of the warm-up year': ss_[G3[1, j]], 'reported share': rho[j], 'loss (training weeks)': Ls[j]}
            for part, mm in [('training weeks', tr), (f'{c["test_year"]} weeks', testw & okw)]:
                s = S9p.scores(pr[mm], y[mm]); row.update({f'{part}: correlation': s['correlation'], f'{part}: R^2': s['R^2'], f'{part}: predicted total': s['predicted total'], f'{part}: real total': s['real total']})
            for Y in (2022, 2023, 2024):
                mY = (years == Y) & full; row[f'peak week {Y} (predicted)'] = str(pd.Timestamp(wk_end[mY][int(np.argmax(pr[mY]))]).date())
                row[f'predicted reported cases, weeks ending in {Y}'] = float(pr[years == Y].sum())
            rows.append(row)
        best[name] = seeds[G3[2, int(np.argmin(Ls))]]
    CMP = pd.DataFrame(rows); CMP.to_csv(os.path.join(out, 'seed_comparison.csv'), index=False)
    # main run at the best I0 for the Dhaka column (fitted on the training weeks)
    i0 = best['Dengue Cases in dhaka']; S9.SEED_I = i0
    res = S9p.run(cc, inputs, out, model=S9, depends=DEPENDS)
    fv = pd.read_csv(os.path.join(out, 'fitted_values.csv')); srows = []
    for _, r in fv.iterrows():
        S9.simulate(S4, p, cc, d, [r['carrying capacity per person (C / N_H)']], [r['not-immune share at start']])
        srows.append({'dengue column': r['dengue column'], 'not-immune share at the start of the warm-up year (fitted)': r['not-immune share at start'],
                      'not-immune share on 1 Jan 2022 (before the I0 people are moved)': float(S9.LAST_DIAG[1][0])})
    SS = pd.DataFrame(srows); SS.to_csv(os.path.join(out, 'start_share_check.csv'), index=False)
    fig, axes = plt.subplots(1, len(S9p.COLUMNS), figsize=(12, 4.4), sharey=True)
    for ax, name in zip(axes, S9p.COLUMNS):
        g = CMP[CMP['dengue column'] == name]
        ax.plot(range(len(g)), g['loss (training weeks)'], 'o-', color='tab:blue'); ax.set_xticks(range(len(g))); ax.set_xticklabels([f'{v:,.0f}' for v in g['infectious people on 1 Jan 2022 (I0)']])
        ax.set_xlabel('Infectious people on 1 Jan 2022 (I0)'); ax.set_title(name); ax.grid(alpha=0.3)
    axes[0].set_ylabel('Best loss on the training weeks'); fig.tight_layout(); fig.savefig(os.path.join(out, 'loss_by_seed.png'), dpi=200); plt.close(fig)
    extra = {'mean years immune (fixed, as S09d)': y_main, 'infectious people on 1 Jan 2022 in the main run (best for the Dhaka column)': f'{i0:,.0f}'}
    for name in S9p.COLUMNS:
        g = CMP[CMP['dengue column'] == name].set_index('infectious people on 1 Jan 2022 (I0)'); ty = f'{c["test_year"]} weeks'
        extra[f'{name}: best I0 (coarse grid)'] = f'{best[name]:,.0f}'
        for k in g.index:
            extra[f'{name}, I0 = {k:,.0f} (coarse grid, no randomness): training / {c["test_year"]} correlation, R^2'] = f'{g.loc[k, "training weeks: correlation"]:.3f}, {g.loc[k, "training weeks: R^2"]:.3f} / {g.loc[k, ty + ": correlation"]:.3f}, {g.loc[k, ty + ": R^2"]:.3f}'
    for _, r in SS.iterrows():
        extra[f'{r["dengue column"]}: not-immune share, start of the warm-up year / 1 Jan 2022 (main run)'] = f'{r["not-immune share at the start of the warm-up year (fitted)"]:.3f} / {r["not-immune share on 1 Jan 2022 (before the I0 people are moved)"]:.3f}'
    res['summary'] = {**extra, **res['summary']}
    return res

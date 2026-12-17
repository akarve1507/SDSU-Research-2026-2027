"""S09d_dengue_waning: step 5, part b (Anusha 14 Dec; DECISIONS P28). Fix 1a: immunity fades.
Base: the S09c model (S09's full dengue model with the Mordecai et al. 2017 dengue rates); the model is the dengue plug-in
chosen for S09d (now waning_immunity, plugins/dengue/waning_immunity.py; DECISIONS P41), with imports only from 1 Jan 2022
(no dengue in the warm-up year). One change: recovered people become not immune again,
    Hr -> Hs at rate omega Hr,   omega = 1 / (365 x mean years immune);   omega = 0: lifelong immunity (S09c).
In the random version this is one more event with its own sqrt(rate) dW (as all other events).
Mean years immune: the main value is fixed from the literature, not fitted (`immunity_years_main`; Reich et al. 2013, J R Soc
Interface 10: 20130414: after a dengue infection, short-term cross-protection against the other types lasts about 1-3 years).
The 2022-2023 cases do not pin it down well (the training R^2 is almost the same for all values; the training loss is lowest
for lifelong immunity, which gives no 2024 wave), and choosing it by the 2024 test weeks would not be a fair test.
Comparison (no randomness, coarse grid), for each dengue column and each value of `immunity_years`: grid over C / N_H and the
not-immune share at the start of the warm-up year; the reported share in closed form (S09). Main run: at the main years immune,
S09's own fit (finer grid) and random version (200 runs, 95/90/85% bands) run unchanged. Training weeks end in 2022-2023, test 2024."""
import os, sys, importlib.util
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from plugins import context as plugin_context
from plugins.dengue.waning_immunity import omega_of        # kept name

STEP = 'S09d_dengue_waning'
DEPENDS = ['S01_data', 'S02_temperature_fit', 'S04_mosquito', 'S09_dengue_model', 'S09c_dengue_mordecai']   # S04, S09, S09c: their code
PER_TRACK = True
USES = {'temperature': 'code', 'mosquito': 'code', 'dengue_s09d': 'run'}   # plug-in roles (DECISIONS P41)

def settings(c):
    return {k: c.get(k) for k in ['temperature_model', 'sin_limit', 'warmup_days', 'mosquito', 'dengue', 'dengue_mordecai', 'dengue_waning', 'test_year']}

def load(name, rel):
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), rel)
    spec = importlib.util.spec_from_file_location(name, path); mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod); return mod

def waning_copy(name, b0, more=()):
    """Kept name: the model copy with fading immunity (now in plugins/dengue/waning_immunity.py)."""
    from plugins.dengue.waning_immunity import waning_copy as f
    return f(name, b0, more)

def run(c, inputs, out):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    ctx = plugin_context.Context(c, inputs, STEP, DEPENDS); dm = plugin_context.resolve_role(c, 'dengue_s09d'); view = ctx.view(dm)
    S4 = view['mosquito_model']; S9p = load('S09_procedure_for_S09d', os.path.join('S09_dengue_model', 'step_code.py'))   # S09's fit and tables
    b0 = c['dengue']['bite_rate']; S9 = dm.model(c, 'S09_for_S09d')
    wc = dict(c['dengue_waning']); yrs_grid = list(wc.pop('immunity_years')); y_main = wc.pop('immunity_years_main')   # None = lifelong
    if os.environ.get('RESEARCH_QUICK') == '1':
        yrs_grid = [y_main, None]
    d = dict(c['dengue']); d.update(c['dengue_mordecai']); d.update(wc); cc = dict(c); cc['dengue'] = d
    p = view['temperature_params_train']
    daily = ctx['daily_data']; dates = pd.to_datetime(daily['date']); N = S9.N_DAYS
    week = np.arange(N) // 7; nw = week.max() + 1; full = np.bincount(week) == 7
    wk_end = np.array([dates.iloc[min(7 * w_ + 6, N - 1)] for w_ in range(nw)]); years = pd.DatetimeIndex(wk_end).year
    train = (years != c['test_year']) & full; testw = (years == c['test_year']) & full
    dq = S9p.quick(cc)
    r_lo, r_hi, r_n = dq['ratio_grid']; s_lo, s_hi, s_n = dq['susceptible_grid']
    rs = np.geomspace(r_lo, r_hi, int(r_n)); ss_ = np.linspace(s_lo, s_hi, int(s_n))
    G3 = np.array(np.meshgrid(np.arange(len(rs)), np.arange(len(ss_)), np.arange(len(yrs_grid)), indexing='ij')).reshape(3, -1)
    S9.OMEGA_W = np.array([omega_of(yrs_grid[k]) for k in G3[2]])
    X = S9p.weekly(S9.simulate(S4, p, cc, d, rs[G3[0]], ss_[G3[1]]), week)
    rows, best = [], {}
    for name, col in S9p.COLUMNS.items():
        y, okw = S9p.real_weekly(daily, col, week); tr = train & okw
        rho = S9p.best_rho(X[tr], y[tr]); Ls = S9p.loss(X[tr], y[tr], rho)
        for k, yv in enumerate(yrs_grid):
            m = G3[2] == k; j = np.flatnonzero(m)[int(np.argmin(Ls[m]))]; pr = rho[j] * X[:, j]
            row = {'dengue column': name, 'mean years immune': 'lifelong' if yv is None else yv, 'carrying capacity per person (C / N_H)': rs[G3[0, j]],
                   'not-immune share at the start of the warm-up year': ss_[G3[1, j]], 'reported share': rho[j], 'loss (training weeks)': Ls[j]}
            for part, mm in [('training weeks', tr), (f'{c["test_year"]} weeks', testw & okw)]:
                sc = S9p.scores(pr[mm], y[mm]); row.update({f'{part}: correlation': sc['correlation'], f'{part}: R^2': sc['R^2'], f'{part}: predicted total': sc['predicted total'], f'{part}: real total': sc['real total']})
            rows.append(row)
        jb = int(np.argmin(Ls)); best[name] = yrs_grid[G3[2, jb]]
    CMP = pd.DataFrame(rows); CMP.to_csv(os.path.join(out, 'immunity_comparison.csv'), index=False)
    # main run: S09's own fit (finer grid) and random version at the main years immune (from the literature)
    yb = y_main; S9.OMEGA_W = omega_of(yb)
    res = S9p.run(cc, inputs, out, model=S9, depends=DEPENDS)
    # not-immune share on 1 Jan 2022 at the fitted values of the main run (immunity fades in the warm-up year too)
    fv = pd.read_csv(os.path.join(out, 'fitted_values.csv')); srows = []
    for _, r in fv.iterrows():
        S9.simulate(S4, p, cc, d, [r['carrying capacity per person (C / N_H)']], [r['not-immune share at start']])
        srows.append({'dengue column': r['dengue column'], 'not-immune share at the start of the warm-up year (fitted)': r['not-immune share at start'],
                      'not-immune share on 1 Jan 2022': float(S9.LAST_DIAG[1][0])})
    SS = pd.DataFrame(srows); SS.to_csv(os.path.join(out, 'start_share_check.csv'), index=False)
    fig, axes = plt.subplots(1, len(S9p.COLUMNS), figsize=(12, 4.4), sharey=True)
    for ax, name in zip(axes, S9p.COLUMNS):
        g = CMP[CMP['dengue column'] == name]; lab = [str(v) for v in g['mean years immune']]
        ax.plot(range(len(g)), g['loss (training weeks)'], 'o-', color='tab:blue'); ax.set_xticks(range(len(g))); ax.set_xticklabels(lab)
        ax.set_xlabel('Mean years immune'); ax.set_title(name); ax.grid(alpha=0.3)
    axes[0].set_ylabel('Best loss on the training weeks'); fig.tight_layout(); fig.savefig(os.path.join(out, 'loss_by_years_immune.png'), dpi=200); plt.close(fig)
    extra = {'mean years immune in the main run (fixed, Reich et al. 2013: about 1-3 years)': 'lifelong' if yb is None else yb}
    for name in S9p.COLUMNS:
        g = CMP[CMP['dengue column'] == name].set_index('mean years immune'); ty = f'{c["test_year"]} weeks'
        extra[f'{name}: years immune with the lowest training loss (coarse grid; not used, see docstring)'] = 'lifelong' if best[name] is None else best[name]
        extra[f'{name}: training loss, lowest / highest over the years immune (coarse grid)'] = f'{g["loss (training weeks)"].min():,.0f} / {g["loss (training weeks)"].max():,.0f}'
        for k in g.index:
            extra[f'{name}, {k} years immune (coarse grid, no randomness): training / {c["test_year"]} correlation, R^2'] = f'{g.loc[k, "training weeks: correlation"]:.3f}, {g.loc[k, "training weeks: R^2"]:.3f} / {g.loc[k, ty + ": correlation"]:.3f}, {g.loc[k, ty + ": R^2"]:.3f}'
    for _, r in SS.iterrows():
        extra[f'{r["dengue column"]}: not-immune share, start of the warm-up year / 1 Jan 2022 (main run)'] = f'{r["not-immune share at the start of the warm-up year (fitted)"]:.3f} / {r["not-immune share on 1 Jan 2022"]:.3f}'
    res['summary'] = {**extra, **res['summary']}
    return res

"""S09c_dengue_mordecai: test of other temperature curves for the dengue rates (Anusha 14 Dec; DECISIONS P27).
The S09 full dengue model, fit and random version run unchanged (S09's own code), except four dengue rates, which use the
Aedes aegypti thermal responses fitted by Mordecai et al. 2017 (PLoS NTD 11: e0005568), as listed in Table 3 of
Nature Communications 12: 1233 (2021). All are Briere curves f(T) = c T (T - T0) sqrt(Tm - T) for T0 < T < Tm, else 0:
    biting rate a(T)                      c = 2.02e-4, T0 = 13.35, Tm = 40.08  (per day)
    infection, human -> mosquito pMI(T)   c = 4.91e-4, T0 = 12.22, Tm = 37.46  (probability, at most 1)
    infectiousness, mosquito -> human b(T) c = 8.49e-4, T0 = 17.05, Tm = 35.83 (probability, at most 1)
    exposed -> infectious mosquito PDR(T) c = 6.65e-5, T0 = 10.68, Tm = 45.90  (per day; Mordecai et al. 2017 supplement Table S2;
                                          the 2021 table prints 6.56e-5, which looks like two swapped digits)
In S09, Ms -> Me happens at rate b beta_m(T) Ms Hi / N_h and Hs -> He at rate b beta_h(T) Hs Mi / N_h (b = 0.1, Table 2.1).
Here b beta_m(T) is replaced by a(T) pMI(T), b beta_h(T) by a(T) b(T), and gamma_m(T) by PDR(T). The mosquito life cycle
(delta, theta, mu_a, mu_m from S04) and all other values (P24) are unchanged. The fit grid is set in `dengue_mordecai`.
Checks added (verifier 62): (1) the warm-up year: new infectious people in 2021 and the not-immune share on 1 Jan 2022 at the fitted
values; (2) a second fit without randomness (coarse grid only) in which imports start only on 1 Jan 2022 (no dengue in the warm-up
year); births in 2021 raise the not-immune share a little by 1 Jan 2022, which is also saved."""
import os, inspect, importlib.util
import numpy as np, pandas as pd

STEP = 'S09c_dengue_mordecai'
DEPENDS = ['S01_data', 'S02_temperature_fit', 'S04_mosquito', 'S09_dengue_model']   # S04, S09: their code
PER_TRACK = True
BRIERE = {'a': (2.02e-4, 13.35, 40.08), 'pMI': (4.91e-4, 12.22, 37.46), 'b': (8.49e-4, 17.05, 35.83), 'PDR': (6.65e-5, 10.68, 45.90)}

def settings(c):
    return {k: c.get(k) for k in ['temperature_model', 'sin_limit', 'warmup_days', 'mosquito', 'dengue', 'dengue_mordecai', 'test_year']}

def load(name, rel):
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), rel)
    spec = importlib.util.spec_from_file_location(name, path); mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod); return mod

def briere(T, key):
    c0, T0, Tm = BRIERE[key]; T = np.asarray(T, float)
    return np.where((T > T0) & (T < Tm), c0 * T * (T - T0) * np.sqrt(np.clip(Tm - T, 0, None)), 0.0)

def s09_copy(name, b0, imports_from_2022=False, extra=()):
    """A private copy of S09's code with the Mordecai rates; its simulate() also records the warm-up year (LAST_DIAG).
    imports_from_2022: no imports before 1 Jan 2022 (t < 0). extra: more (old, new) text changes of simulate() (used by S09d)."""
    S9 = load(name, os.path.join('S09_dengue_model', 'step_code.py'))   # S09 itself is not changed
    S9.beta_m = lambda T: briere(T, 'a') * np.minimum(briere(T, 'pMI'), 1.0) / b0        # so that b beta_m = a pMI
    S9.beta_h = lambda T: briere(T, 'a') * np.minimum(briere(T, 'b'), 1.0) / b0          # so that b beta_h = a b
    S9.gamma_m = lambda T: briere(T, 'PDR')
    src = inspect.getsource(S9.simulate)
    for o, n in [("ad = np.zeros((N_DAYS, G))", "ad = np.zeros((N_DAYS, G)); warm = np.zeros(G); s_at0 = np.full(G, np.nan)"),
                 ("        if t >= -1e-9:\n", "        if t < -1e-9:\n            warm += np.maximum(f[10] + f[16], 0)\n        elif np.isnan(s_at0[0]):\n            s_at0 = Hs / (Hs + He + Hi + Hr)\n        if t >= -1e-9:\n"),
                 ("    return (out, ad) if adults else out", "    global LAST_DIAG; LAST_DIAG = (warm, s_at0)\n    return (out, ad) if adults else out")] + \
                ([("np.full(G, float(imp))])", "np.full(G, float(imp) if t >= 0 else 0.0)])")] if imports_from_2022 else []) + list(extra):
        assert src.count(o) == 1, o; src = src.replace(o, n)
    exec(src, S9.__dict__); return S9

def run(c, inputs, out):
    S4 = load('S04_for_S09c', os.path.join('S04_mosquito', 'step_code.py'))
    b0 = c['dengue']['bite_rate']; S9 = s09_copy('S09_for_S09c', b0)
    cc = dict(c); d = dict(c['dengue']); d.update(c['dengue_mordecai']); cc['dengue'] = d
    res = S9.run(cc, inputs, out)
    p = inputs['S02_temperature_fit']['results']['params_without_test_year']
    fv = pd.read_csv(os.path.join(out, 'fitted_values.csv'))
    # (1) warm-up year at the fitted values (no randomness)
    wrows = []
    for _, r in fv.iterrows():
        S9.simulate(S4, p, cc, d, [r['carrying capacity per person (C / N_H)']], [r['not-immune share at start']]); warm, s_at0 = S9.LAST_DIAG
        wrows.append({'dengue column': r['dengue column'], 'not-immune share at the start of the warm-up year (fitted)': r['not-immune share at start'],
                      'new infectious people in the warm-up year 2021': float(warm[0]), 'not-immune share on 1 Jan 2022': float(s_at0[0])})
    W = pd.DataFrame(wrows); W.to_csv(os.path.join(out, 'warmup_check.csv'), index=False)
    # (2) fit without randomness when imports start only on 1 Jan 2022
    S9v = s09_copy('S09v_for_S09c', b0, imports_from_2022=True)
    daily = pd.read_csv(inputs['S01_data']['daily_data.csv']); dates = pd.to_datetime(daily['date']); N = S9.N_DAYS
    week = np.arange(N) // 7; nw = week.max() + 1; full = np.bincount(week) == 7
    wk_end = np.array([dates.iloc[min(7 * w_ + 6, N - 1)] for w_ in range(nw)]); yrs = pd.DatetimeIndex(wk_end).year
    train = (yrs != c['test_year']) & full; testw = (yrs == c['test_year']) & full
    r_lo, r_hi, r_n = d['ratio_grid']; s_lo, s_hi, s_n = d['susceptible_grid']
    R1, S1 = [a.ravel() for a in np.meshgrid(np.geomspace(r_lo, r_hi, int(r_n)), np.linspace(s_lo, s_hi, int(s_n)), indexing='ij')]
    X = S9v.weekly(S9v.simulate(S4, p, cc, d, R1, S1), week); vrows = []
    for name, col in S9v.COLUMNS.items():
        y, okw = S9v.real_weekly(daily, col, week); tr = train & okw
        rho = S9v.best_rho(X[tr], y[tr]); Ls = S9v.loss(X[tr], y[tr], rho); j = int(np.argmin(Ls)); pr = rho[j] * X[:, j]
        S9v.simulate(S4, p, cc, d, [R1[j]], [S1[j]]); s_at0 = float(S9v.LAST_DIAG[1][0])
        row = {'dengue column': name, 'carrying capacity per person (C / N_H)': R1[j], 'not-immune share at the start of the warm-up year': S1[j],
               'not-immune share on 1 Jan 2022': s_at0, 'reported share': rho[j], 'loss (training weeks)': Ls[j]}
        for part, m in [('training weeks', tr), (f'{c["test_year"]} weeks', testw & okw)]:
            sc = S9v.scores(pr[m], y[m]); row.update({f'{part}: correlation': sc['correlation'], f'{part}: R^2': sc['R^2'], f'{part}: real total': sc['real total'], f'{part}: predicted total': sc['predicted total']})
        for Y in (2022, 2023, 2024):
            m = (yrs == Y) & full; row[f'peak week {Y} (predicted)'] = str(pd.Timestamp(wk_end[m][int(np.argmax(pr[m]))]).date())
        vrows.append(row)
    V = pd.DataFrame(vrows); V.to_csv(os.path.join(out, 'start_2022_fit.csv'), index=False)
    # temperature check with these rates (as for Table 2.1 in the archived S09b): R0^2 shape at a constant temperature with A = C
    Tg = np.round(np.arange(18.0, 36.01, 0.5), 2)
    bm, bh, gm, th, mu = b0 * S9.beta_m(Tg), b0 * S9.beta_h(Tg), S9.gamma_m(Tg), S4.theta(Tg), S4.mu_m(Tg)
    suit = np.sqrt(bm * bh * gm / (gm + mu) * th / mu ** 2)
    pd.DataFrame({'temperature (C)': Tg, 'a(T) pMI(T): human -> mosquito (per day)': bm, 'a(T) b(T): mosquito -> human (per day)': bh,
                  'PDR(T) (per day)': gm, 'mean days exposed -> infectious (1 / PDR)': np.where(gm > 0, 1 / np.where(gm > 0, gm, 1), np.inf),
                  'share of exposed mosquitoes that live to be infectious': gm / (gm + mu), 'theta': th, 'mu_m': mu,
                  'relative suitability (R0 shape, max = 1)': suit / suit.max()}).to_csv(os.path.join(out, 'temperature_suitability.csv'), index=False)
    daily = pd.read_csv(inputs['S01_data']['daily_data.csv']); dates = pd.to_datetime(daily['date'])
    mT = daily.groupby(dates.dt.month)['T_mean'].mean()
    pd.DataFrame({'month': mT.index, 'mean daily temperature 2022-2024 (C)': mT.values,
                  'relative suitability at that temperature': np.interp(mT.values, Tg, suit / suit.max())}).to_csv(os.path.join(out, 'monthly_suitability.csv'), index=False)
    extra = {'temperature of the highest suitability (C) / mean days exposed -> infectious at 28 C': f'{float(Tg[int(np.argmax(suit))]):.1f} / {1 / float(briere(28.0, "PDR")):.1f}'}
    for _, r in W.iterrows():
        extra[f'{r["dengue column"]}: warm-up year 2021 (fitted values): new infectious people / not-immune share on 1 Jan 2022'] = f'{r["new infectious people in the warm-up year 2021"]:,.0f} / {r["not-immune share on 1 Jan 2022"]:.3f}'
    for _, r in V.iterrows():
        extra[f'{r["dengue column"]}, imports only from 1 Jan 2022, no randomness (coarse grid): C / N_H / not-immune share at the start of the warm-up year (on 1 Jan 2022) / reported share'] = f'{r["carrying capacity per person (C / N_H)"]:.3f} / {r["not-immune share at the start of the warm-up year"]:.3f} ({r["not-immune share on 1 Jan 2022"]:.3f}) / {r["reported share"]:.4f}'
        ty = f'{c["test_year"]} weeks'
        extra[f'{r["dengue column"]}, imports only from 1 Jan 2022: training / {c["test_year"]} correlation, R^2'] = f'{r["training weeks: correlation"]:.3f}, {r["training weeks: R^2"]:.3f} / {r[ty + ": correlation"]:.3f}, {r[ty + ": R^2"]:.3f}'
        extra[f'{r["dengue column"]}, imports only from 1 Jan 2022: {c["test_year"]} real / predicted total cases'] = f'{r[ty + ": real total"]:,.0f} / {r[ty + ": predicted total"]:,.0f}'
    res['summary'] = {**extra, **res['summary']}
    return res

"""S09b_dengue_rain: test of rain as an input to the full dengue model (way A, Anusha 14 Dec; DECISIONS P25).
Same model as S09 (Vaidya and Wang Eq. 2.1; S09's rates, choices P24, fit and random version), with one change: the carrying
capacity of the aquatic stage follows the measured rain,
    C(t) = C0 x max((1 - w) + w x R_L(t) / mean(R_L), 0.01),
R_L(t) = mean measured daily rain of the last L days (data column 'precip', units as in the data file), mean(R_L) over 2022-2024.
w = 0 is the S09 model (constant C); w = 1: C follows the rain fully. The floor 0.01 keeps C above zero in dry spells.
The warm-up year 2021 has no rain data: it uses the rain of 2022.
Rain is measured data, not modelled: the random version has random temperature and random events, but the same measured rain.
Fit (no randomness), for each dengue column: grid over C0 / N_H, the not-immune share s0, w and L, the reported share in closed
form (as S09); then a finer grid over C0 / N_H and s0 at the best w and L. Training weeks end in 2022-2023, test 2024."""
import os, importlib.util
import numpy as np, pandas as pd

STEP = 'S09b_dengue_rain'
DEPENDS = ['S01_data', 'S02_temperature_fit', 'S04_mosquito', 'S09_dengue_model']   # S04, S09: rates and helpers (code)
PER_TRACK = True
OMEGA = 2 * np.pi / 365.0

def settings(c):
    return {k: c.get(k) for k in ['data_file', 'temperature_model', 'sin_limit', 'warmup_days', 'mosquito', 'dengue', 'dengue_rain', 'test_year']}

def load(name, rel):
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), rel)
    spec = importlib.util.spec_from_file_location(name, path); mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod); return mod

def quick(c):
    r = dict(c['dengue_rain'])
    if os.environ.get('RESEARCH_QUICK') == '1':
        r.update(ratio_grid=[6, 60, 4], susceptible_grid=[0.4, 1.0, 3], rain_weights=[0.0, 1.0], rain_windows=[28], refine_points=3, random_runs=4)
    return r

def rain_windows(c, windows, W, n_days):
    """R_L(day) / mean(R_L) for days -W .. n_days-1 (rows) and each window L (columns)."""
    x = pd.read_excel(os.path.join(c['root'], c['data_file']))
    rain = x['precip'].to_numpy(float); assert len(rain) == n_days and not np.isnan(rain).any()
    pad = int(np.ceil((W + max(windows)) / 365.0)) + 1
    ext = np.concatenate([rain[:365]] * pad + [rain])          # warm-up years: the rain of 2022
    out = []
    for L in windows:
        cs = np.concatenate([[0.0], np.cumsum(ext)]); rl = (cs[L:] - cs[:-L]) / L      # mean of the last L days, ending on each day
        rl = rl[-(W + n_days):]; out.append(rl / rl[W:].mean())
    return np.stack(out, 1), rain

def simulate(S4, S9, p, c, d, ratio, s0, w, Lidx, RL, rng=None, adults=False):
    """S09's hourly model with C(t) = C0 max((1 - w) + w R_L(t)/mean, 0.01); one parameter set per column (arrays of length G)."""
    ratio = np.asarray(ratio, float); s0 = np.asarray(s0, float); w = np.asarray(w, float); Lidx = np.asarray(Lidx, int)
    G = len(ratio); NH = d['N_H']; C0 = ratio * NH
    mu_h, b, gh, ah, k = d['mu_h'], d['bite_rate'], d['gamma_h'], d['alpha_h'], c['mosquito']['k']
    imp = d['imports_per_day']; Lam = mu_h * NH; n_days = S9.N_DAYS
    dt = d['dt_hours'] / 24.0; W = c['warmup_days']; per_day = int(round(1 / dt)); sq = np.sqrt(dt)
    fac = np.maximum((1 - w)[None, :] + w[None, :] * RL[:, Lidx], 0.01)         # (W + n_days, G)
    A = C0 * fac[0] / 2; Ms = C0 * fac[0] / 2; Me = np.zeros(G); Mi = np.zeros(G)
    Hs = s0 * NH; He = np.zeros(G); Hi = np.zeros(G); Hr = (1 - s0) * NH
    one = p['temperature_model'] == 'one_wave_amplitude_eq4'; rnd = rng is not None
    eps_d = np.full(G, p['eps_d_bar'])
    if one:
        Atemp = np.full(G, p['eps_m_bar'] * np.sin(OMEGA * (-W + p['phi_m']))); lim = c['sin_limit']
    else:
        X = np.zeros(G); a_ou = np.exp(-p['r'] * dt); sd_ou = p['sigma'] * np.sqrt((1 - a_ou**2) / (2 * p['r']))
    out = np.zeros((n_days, G)); acc = np.zeros(G); ad = np.zeros((n_days, G)); fill = np.zeros((n_days, G))
    for n in range(int(round((W + n_days) / dt))):
        t = -W + n * dt; C = C0 * fac[n // per_day]; dn = eps_d * np.sin(2 * np.pi * (t + p['phi_d']))
        if one:
            th = OMEGA * (t + p['phi_m']); s, cth = np.sin(th), np.cos(th)
            seas = p['T_m'] + (Atemp if rnd else p['eps_m_bar'] * s)
        else:
            seas = S4.smooth_curve(p, t) + (X if rnd else 0.0)
        T = seas + dn
        Nh = Hs + He + Hi + Hr; mum = S4.mu_m(T)
        ev = np.stack([k * S4.delta(T) * np.maximum(1 - A / C, 0) * (Ms + Me + Mi), S4.theta(T) * A, S4.mu_a(T) * A,
                       b * S9.beta_m(T) * Ms * Hi / Nh, S9.gamma_m(T) * Me, mum * Ms, mum * Me, mum * Mi,
                       np.full(G, Lam), b * S9.beta_h(T) * Hs * Mi / Nh, gh * He, ah * Hi,
                       mu_h * Hs, mu_h * He, mu_h * Hi, mu_h * Hr, np.full(G, float(imp))])   # same 17 events as S09
        f = ev * dt
        if rnd:
            f = f + np.sqrt(ev) * rng.standard_normal(ev.shape) * sq
        A = np.maximum(A + f[0] - f[1] - f[2], 0); Ms = np.maximum(Ms + f[1] - f[3] - f[5], 0)
        Me = np.maximum(Me + f[3] - f[4] - f[6], 0); Mi = np.maximum(Mi + f[4] - f[7], 0)
        Hs = np.maximum(Hs + f[8] - f[9] - f[12] - f[16], 0); He = np.maximum(He + f[9] - f[10] - f[13], 0)
        Hi = np.maximum(Hi + f[10] + f[16] - f[11] - f[14], 0); Hr = np.maximum(Hr + f[11] - f[15], 0)
        if rnd:
            if one:
                ss = np.where(abs(s) < lim, np.where(s >= 0, lim, -lim), s)
                Atemp = Atemp + (p['r_m'] * p['eps_m_bar'] * s - p['r_m'] * Atemp + OMEGA * Atemp * cth / ss) * dt + p['sigma_m'] * sq * rng.standard_normal(G)
            else:
                X = a_ou * X + sd_ou * rng.standard_normal(G)
            eps_d = eps_d + p['r_d'] * (p['eps_d_bar'] - eps_d) * dt + p['sigma_d'] * sq * rng.standard_normal(G)
        if t >= -1e-9:
            acc += np.maximum(f[10] + f[16], 0)
            if (n + 1) % per_day == 0:
                out[int(round(t + dt)) - 1] = acc; acc[:] = 0; ad[int(round(t + dt)) - 1] = (Ms + Me + Mi) / NH; fill[int(round(t + dt)) - 1] = A / C
    return (out, ad, fill) if adults else out

def run(c, inputs, out):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.dates as mdates, matplotlib.ticker
    S4 = load('S04_for_S09b', os.path.join('S04_mosquito', 'step_code.py')); S9 = load('S09_for_S09b', os.path.join('S09_dengue_model', 'step_code.py'))
    r = quick(c); d = dict(c['dengue']); p = inputs['S02_temperature_fit']['results']['params_without_test_year']
    daily = pd.read_csv(inputs['S01_data']['daily_data.csv']); dates = pd.to_datetime(daily['date']); N = S9.N_DAYS
    assert len(daily) == N and str(dates.iloc[0].date()) == '2022-01-01'
    RL, rain = rain_windows(c, r['rain_windows'], c['warmup_days'], N)
    week = np.arange(N) // 7; nw = week.max() + 1
    wk_end = np.array([dates.iloc[min(7 * w_ + 6, N - 1)] for w_ in range(nw)]); full = np.bincount(week) == 7
    yrs = pd.DatetimeIndex(wk_end).year; test = yrs == c['test_year']; train = ~test & full; testw = test & full
    sim = lambda *a, **k: simulate(S4, S9, p, c, d, *a, RL=RL, **k)
    # 1. coarse grid over C0/N_H, s0, w, L (no randomness)
    r_lo, r_hi, r_n = r['ratio_grid']; s_lo, s_hi, s_n = r['susceptible_grid']
    rs = np.geomspace(r_lo, r_hi, int(r_n)); ss_ = np.linspace(s_lo, s_hi, int(s_n)); ws = np.array(r['rain_weights'], float); Ls = list(r['rain_windows'])
    G4 = np.array(np.meshgrid(np.arange(len(rs)), np.arange(len(ss_)), np.arange(len(ws)), np.arange(len(Ls)), indexing='ij')).reshape(4, -1)
    X1 = S9.weekly(sim(rs[G4[0]], ss_[G4[1]], ws[G4[2]], G4[3]), week)
    fits, grid_rows, cmp_rows = {}, [], []
    for name, col in S9.COLUMNS.items():
        y, okw = S9.real_weekly(daily, col, week); tr = train & okw
        rho1 = S9.best_rho(X1[tr], y[tr]); L1 = S9.loss(X1[tr], y[tr], rho1)
        for i in range(len(L1)):
            grid_rows.append({'dengue column': name, 'grid': 'coarse', 'carrying capacity per person (C0 / N_H)': rs[G4[0, i]], 'not-immune share at start': ss_[G4[1, i]],
                              'rain weight w': ws[G4[2, i]], 'rain window L (days)': Ls[G4[3, i]], 'reported share': rho1[i], 'loss (training weeks)': L1[i]})
        j = int(np.argmin(L1)); jw, jl = G4[2, j], G4[3, j]
        # 2. finer grid over C0/N_H and s0 at the best w and L
        ir, is_ = G4[0, j], G4[1, j]
        rr = np.geomspace(rs[max(ir - 1, 0)], rs[min(ir + 1, len(rs) - 1)], int(r['refine_points']))
        sv = np.linspace(ss_[max(is_ - 1, 0)], ss_[min(is_ + 1, len(ss_) - 1)], int(r['refine_points']))
        R2, S2 = [a.ravel() for a in np.meshgrid(rr, sv, indexing='ij')]
        X2 = S9.weekly(sim(R2, S2, np.full(len(R2), ws[jw]), np.full(len(R2), jl)), week)
        rho2 = S9.best_rho(X2[tr], y[tr]); L2 = S9.loss(X2[tr], y[tr], rho2); j2 = int(np.argmin(L2))
        for i in range(len(L2)):
            grid_rows.append({'dengue column': name, 'grid': 'fine', 'carrying capacity per person (C0 / N_H)': R2[i], 'not-immune share at start': S2[i],
                              'rain weight w': ws[jw], 'rain window L (days)': Ls[jl], 'reported share': rho2[i], 'loss (training weeks)': L2[i]})
        _, adl, fil = sim([R2[j2]], [S2[j2]], [ws[jw]], [jl], adults=True)
        fits[name] = {'ratio': float(R2[j2]), 's0': float(S2[j2]), 'w': float(ws[jw]), 'L': int(Ls[jl]), 'Lidx': int(jl), 'rho': float(rho2[j2]),
                      'loss': float(L2[j2]), 'adults': float(adl.mean()), 'fill': (float(fil.min()), float(fil.mean()), float(fil.max())), 'y': y, 'okw': okw, 'x_fit': X2[:, j2]}
        # best loss for each rain weight (over C0/N_H, s0, L; coarse grid): does rain help?
        for iw, wv in enumerate(ws):
            msk = G4[2] == iw; jj = np.flatnonzero(msk)[int(np.argmin(L1[msk]))]; det = rho1[jj] * X1[:, jj]
            row = {'dengue column': name, 'rain weight w': wv, 'best rain window L (days)': Ls[G4[3, jj]] if wv > 0 else np.nan, 'carrying capacity per person (C0 / N_H)': rs[G4[0, jj]],
                   'not-immune share at start': ss_[G4[1, jj]], 'reported share': rho1[jj], 'loss (training weeks)': L1[jj]}
            for part, mask in [('training weeks', tr), (f'{c["test_year"]} weeks', testw & okw)]:
                sc = S9.scores(det[mask], y[mask]); row[f'{part}: correlation'] = sc['correlation']; row[f'{part}: R^2'] = sc['R^2']
                row[f'{part}: predicted total'] = sc['predicted total']
            cmp_rows.append(row)
    pd.DataFrame(grid_rows).to_csv(os.path.join(out, 'fit_grid.csv'), index=False)
    # temperature check of the dengue rates (Table 2.1): relative transmission suitability, the shape of R0 at a constant
    # temperature T with the aquatic stage full (A = C): R0^2 is proportional to beta_h beta_m gamma_m/(gamma_m + mu_m) theta / mu_m^2
    Tg = np.round(np.arange(18.0, 34.01, 0.5), 2)
    bh, bm, gmT, thT, muT = S9.beta_h(Tg), S9.beta_m(Tg), S9.gamma_m(Tg), S4.theta(Tg), S4.mu_m(Tg)
    suit = np.sqrt(bh * bm * gmT / (gmT + muT) * thT / muT ** 2)
    pd.DataFrame({'temperature (C)': Tg, 'beta_h': bh, 'beta_m': bm, 'gamma_m (per day)': gmT, 'mean days exposed -> infectious (1 / gamma_m)': 1 / gmT,
                  'share of exposed mosquitoes that live to be infectious': gmT / (gmT + muT), 'theta': thT, 'mu_m': muT,
                  'relative suitability (R0 shape, max = 1)': suit / suit.max()}).to_csv(os.path.join(out, 'temperature_suitability.csv'), index=False)
    mT = daily.groupby(dates.dt.month)['T_mean'].mean()
    pd.DataFrame({'month': mT.index, 'mean daily temperature 2022-2024 (C)': mT.values,
                  'relative suitability at that temperature': np.interp(mT.values, Tg, suit / suit.max())}).to_csv(os.path.join(out, 'monthly_suitability.csv'), index=False)
    T_best = float(Tg[int(np.argmax(suit))])
    CMP = pd.DataFrame(cmp_rows); CMP.to_csv(os.path.join(out, 'rain_weight_comparison.csv'), index=False)
    # 3. random version with the fitted values (measured rain; random temperature and events)
    rng = np.random.default_rng(r['seed']); rows, cov_rows, band, fit_rows = [], [], {}, []
    for name in S9.COLUMNS:
        F = fits[name]; y = F['y']; nr = int(r['random_runs'])
        D = sim(np.full(nr, F['ratio']), np.full(nr, F['s0']), np.full(nr, F['w']), np.full(nr, F['Lidx']), rng=rng) * F['rho']
        Wk = S9.weekly(D, week); band[name] = (Wk, F['rho'] * F['x_fit'])
        fit_rows.append({'dengue column': name, 'carrying capacity per person (C0 / N_H)': F['ratio'], 'not-immune share at start': F['s0'],
                         'rain weight w': F['w'], 'rain window L (days)': F['L'] if F['w'] > 0 else np.nan, 'reported share': F['rho'],
                         'mean adult female mosquitoes per person, 2022-2024 (no randomness)': F['adults'],
                         'A / C at the end of each day, 2022-2024 (no randomness): min / mean / max': ' / '.join(f'{v:.3f}' for v in F['fill']), 'loss (training weeks)': F['loss']})
        for part, mask in [('training weeks', train & F['okw']), (f'{c["test_year"]} weeks', testw & F['okw'])]:
            det = F['rho'] * F['x_fit']
            rows.append({'dengue column': name, 'period': part, 'prediction': 'no randomness (fitted)', **S9.scores(det[mask], y[mask])})
            rows.append({'dengue column': name, 'period': part, 'prediction': f'mean of {nr} random runs', **S9.scores(Wk.mean(1)[mask], y[mask])})
            for lv in S9.LEVELS:
                lo, hi = np.percentile(Wk, [(100 - lv) / 2, 100 - (100 - lv) / 2], axis=1)
                cov_rows.append({'dengue column': name, 'period': part, 'band level (%)': lv,
                                 'share of real weeks inside the band (%)': 100 * float(np.mean((y[mask] >= lo[mask]) & (y[mask] <= hi[mask]))),
                                 'mean band width (cases per week)': float(np.mean(hi[mask] - lo[mask]))})
        peaks = {}; mw = Wk.mean(1)
        for Y in (2022, 2023, 2024):
            m = yrs == Y; yy = np.where(F['okw'], y, np.nan); jp = int(np.argmax(np.where(full[m], mw[m], -np.inf))); gj = int(np.flatnonzero(m)[jp])
            rising = gj + 1 < nw and bool(full[gj + 1]) and mw[gj + 1] > mw[gj]
            peaks[Y] = (str(pd.Timestamp(wk_end[m][np.nanargmax(yy[m])]).date()), str(pd.Timestamp(wk_end[m][jp]).date()) + (' (still rising at the end of the year)' if rising else ''))
        F['peaks'] = peaks
    pd.DataFrame(fit_rows).to_csv(os.path.join(out, 'fitted_values.csv'), index=False)
    S = pd.DataFrame(rows); S.to_csv(os.path.join(out, 'scores.csv'), index=False)
    COV = pd.DataFrame(cov_rows); COV.to_csv(os.path.join(out, 'band_coverage.csv'), index=False)
    wk_tab = {'week ending': [str(pd.Timestamp(x).date()) for x in wk_end], 'measured rain in the week': S9.weekly(rain, week)}
    for name in S9.COLUMNS:
        Wk, det = band[name]; wk_tab[f'real cases, {name}'] = np.where(fits[name]['okw'], fits[name]['y'], np.nan)
        wk_tab[f'predicted, no randomness, {name}'] = det; wk_tab[f'predicted, mean of random runs, {name}'] = Wk.mean(1)
        for q in (2.5, 5, 7.5, 92.5, 95, 97.5): wk_tab[f'predicted {q}%, {name}'] = np.percentile(Wk, q, axis=1)
    pd.DataFrame(wk_tab).round(3).to_csv(os.path.join(out, 'weekly_cases.csv'), index=False)
    # figures
    we = wk_end[full]
    fig, axes = plt.subplots(len(S9.COLUMNS) + 1, 1, figsize=(12, 10.5), sharex=True, gridspec_kw={'height_ratios': [3, 3, 1.3]})
    for ax, name in zip(axes, S9.COLUMNS):
        Wk, det = band[name]; Wk, det = Wk[full], det[full]
        for lv, al in [(95, 0.15), (90, 0.25), (85, 0.4)]:
            lo, hi = np.percentile(Wk, [(100 - lv) / 2, 100 - (100 - lv) / 2], axis=1)
            ax.fill_between(we, lo, hi, color='tab:red', alpha=al, lw=0, label=f'{lv}% band of the random runs')
        ax.plot(we, Wk.mean(1), color='tab:red', lw=1.3, label='Predicted: mean of the random runs')
        ax.plot(we, det, color='tab:blue', lw=1.0, ls='--', label='Predicted: no randomness (fitted on 2022–2023)')
        ax.plot(we, np.where(fits[name]['okw'], fits[name]['y'], np.nan)[full], color='k', lw=0.9, label='Real weekly cases')
        ax.set_ylabel('Dengue cases per week'); ax.set_title(f'{name} (rain weight w = {fits[name]["w"]:g}' + (f', window L = {fits[name]["L"]} days)' if fits[name]['w'] > 0 else ', no rain)')); ax.grid(alpha=0.3)
        ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f'{v:,.0f}'))
        ax.legend(frameon=False, fontsize=9, loc='upper left', bbox_to_anchor=(1.01, 1))
    axes[-1].bar(we, S9.weekly(rain, week)[full], width=6, color='tab:cyan', label='Measured rain per week (data file units)')
    axes[-1].set_ylabel('Rain per week'); axes[-1].grid(alpha=0.3); axes[-1].legend(frameon=False, fontsize=9, loc='upper left', bbox_to_anchor=(1.01, 1))
    axes[-1].set_xlabel('Date (week ending)'); axes[-1].xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
    fig.suptitle(f'Full dengue model with rain vs Dhaka cases, track {c["track"]}'); fig.tight_layout()
    fig.savefig(os.path.join(out, 'cases_bands_95_90_85.png'), dpi=200); plt.close(fig)
    fig, axes = plt.subplots(1, len(S9.COLUMNS), figsize=(12, 4.4), sharey=True)
    for ax, name in zip(axes, S9.COLUMNS):
        g = CMP[CMP['dengue column'] == name]
        ax.plot(g['rain weight w'], g['loss (training weeks)'], 'o-', color='tab:blue')
        ax.set_xlabel('Rain weight w (0 = no rain, as S09)'); ax.set_title(name); ax.grid(alpha=0.3)
    axes[0].set_ylabel('Best loss on the training weeks'); fig.tight_layout(); fig.savefig(os.path.join(out, 'loss_by_rain_weight.png'), dpi=200); plt.close(fig)
    summary = {}
    for name in S9.COLUMNS:
        F = fits[name]; g = CMP[CMP['dengue column'] == name].set_index('rain weight w')
        summary[f'{name}: rain weight w / window L (days)'] = f'{F["w"]:g} / ' + (f'{F["L"]}' if F['w'] > 0 else '- (no rain)')
        summary[f'{name}: carrying capacity per person (C0 / N_H) / not-immune share / reported share'] = f'{F["ratio"]:.2f} / {F["s0"]:.3f} / {F["rho"]:.4f}'
        summary.setdefault('temperature of the highest suitability (C) / mean days exposed -> infectious at 28 C (Table 2.1)', f'{T_best:.1f} / {1 / float(S9.gamma_m(np.array(28.0))):,.0f}')
        summary[f'{name}: A / C (how full the aquatic stage is), 2022-2024, no randomness: min / mean / max'] = ' / '.join(f'{v:.3f}' for v in F['fill'])
        summary[f'{name}: best training loss without rain (w = 0) / best with rain (coarse grid)'] = f'{g.loc[0.0, "loss (training weeks)"]:,.0f} / {g.loc[g.index > 0, "loss (training weeks)"].min():,.0f}'
        for part in ['training weeks', f'{c["test_year"]} weeks']:
            for pred in ['no randomness (fitted)', f'mean of {int(r["random_runs"])} random runs']:
                gg = S[(S['dengue column'] == name) & (S['period'] == part) & (S['prediction'] == pred)].iloc[0]
                summary[f'{name}, {part}, {pred}: correlation / R^2'] = f'{gg["correlation"]:.3f} / {gg["R^2"]:.3f}'
            gg = S[(S['dengue column'] == name) & (S['period'] == part) & (S['prediction'] == 'no randomness (fitted)')].iloc[0]
            summary[f'{name}, {part}: real / predicted total cases (no randomness)'] = f'{gg["real total"]:,.0f} / {gg["predicted total"]:,.0f}'
            cv = COV[(COV['dengue column'] == name) & (COV['period'] == part)].set_index('band level (%)')['share of real weeks inside the band (%)']
            summary[f'{name}, {part}: real weeks inside the 95/90/85% bands (%)'] = ' / '.join(f'{cv[lv]:.1f}' for lv in S9.LEVELS)
        summary[f'{name}: peak week real / predicted (mean of random runs)'] = '; '.join(f'{Y}: {a} / {b}' for Y, (a, b) in F['peaks'].items())
    return {'summary': summary, 'settings_used': r}

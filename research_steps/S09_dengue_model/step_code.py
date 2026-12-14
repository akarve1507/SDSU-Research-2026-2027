"""S09_dengue_model: the full dengue model of Vaidya and Wang (Eq. 2.1, Table 2.1) driven by each track's temperature model
(DECISIONS G9; Anusha's decision of 14 Dec to build it, P23).
Mosquitoes: A (aquatic), Ms, Me, Mi (adult females: susceptible, exposed, infectious); humans: Hs, He, Hi, Hr.
Mosquito rates delta, theta, mu_a, mu_m from S04; dengue rates gamma_m(T), beta_m(T), beta_h(T) and the human rates from Table 2.1.
Choices not given in the paper (Claude's choices, tracker Q17, to be checked with the professor):
  Lambda_h = mu_h N_H (constant population); C = ratio x N_H; egg laying uses max(1 - A/C, 0);
  imported infections: `imports_per_day` people per day move from Hs to Hi (a fixed rate), so the number of people stays the same;
  temperature: the parameters fitted without the test year (S02 `params_without_test_year`), so 2024 is not used anywhere in the fit;
  start on 1 Jan of the warm-up year: A = Ms = C/2, no infected people, Hs = s0 N_H, Hr = (1 - s0) N_H.
Weeks with a missing day in a dengue column are left out of the fit and the scores for that column.
Fit (no randomness: smooth temperature with the mean day-night wave): for each dengue column, the carrying capacity of the aquatic stage per person (ratio = C / N_H) and
  the not-immune share at the start s0 on a grid, then a finer grid; the reported share rho in closed form.
  Loss on the training weeks (end day not in the test year): sum (sqrt(rho x) - sqrt(y))^2, x = predicted new infectious people
  per week, y = real cases per week; best rho = (sum sqrt(x y) / sum x)^2 (at most 1).
Random version: the 16 events (8 mosquito, 8 human) and the imports each get one sqrt(rate) dW term (Allen's method, as S04),
  with the random temperature of S04; `random_runs` runs per dengue column; 95/90/85% bands of the predicted reported cases."""
import os, importlib.util
import numpy as np, pandas as pd

STEP = 'S09_dengue_model'
DEPENDS = ['S01_data', 'S02_temperature_fit', 'S04_mosquito']   # S04: mosquito rates (code)
PER_TRACK = True
OMEGA = 2 * np.pi / 365.0
N_DAYS = 1096                     # 1 Jan 2022 - 31 Dec 2024
COLUMNS = {'Dengue Cases in dhaka': 'dengue_cases_dhaka', 'cases_corrected': 'dengue_cases_corrected'}
LEVELS = [95, 90, 85]

def settings(c):
    return {k: c.get(k) for k in ['temperature_model', 'sin_limit', 'warmup_days', 'mosquito', 'dengue', 'test_year']}

def s04():
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'S04_mosquito', 'step_code.py')
    spec = importlib.util.spec_from_file_location('S04_for_S09', path); mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod); return mod

def quick(c):
    d = dict(c['dengue'])
    if os.environ.get('RESEARCH_QUICK') == '1':
        d.update(ratio_grid=[6, 40, 5], susceptible_grid=[0.2, 1.0, 3], refine_points=3, random_runs=4, import_sensitivity=[1.0])
    return d

# ---- Dengue rates (Vaidya and Wang, Table 2.1), as in explore_full_model.py ----
def gamma_m(T):                   # exposed -> infectious mosquito
    return np.exp(0.0768 * T) / (5e4 / 3)

def beta_m(T):                    # human -> mosquito transmission probability
    x = np.maximum(T, 0); return 1e-6 + x**7 / (18.9871**7 + x**7)

def beta_h(T):                    # mosquito -> human transmission probability
    ins = (T >= 12.286) & (T <= 32.461)
    return np.where(ins, 1e-6 + 1.044e-3 * T * (T - 12.286) * np.sqrt(np.clip(32.461 - T, 0, None)), 1e-6)

def simulate(S4, p, c, d, ratio, s0, rng=None, imports=None, adults=False):
    """Hourly full model for parameter sets ratio, s0 (arrays of equal length G). rng None: no randomness (smooth temperature
    with the mean day-night wave); otherwise random temperature (as S04) and one sqrt(rate) dW per event.
    ratio = carrying capacity of the aquatic stage per person (C / N_H).
    Returns daily new infectious humans (He -> Hi plus imports), shape (N_DAYS, G); with adults=True also the end-of-day
    adult female mosquitoes per person (Ms + Me + Mi) / N_H."""
    ratio = np.asarray(ratio, float); s0 = np.asarray(s0, float); G = len(ratio); NH = d['N_H']; C = ratio * NH
    mu_h, b, gh, ah, k = d['mu_h'], d['bite_rate'], d['gamma_h'], d['alpha_h'], c['mosquito']['k']
    imp = d['imports_per_day'] if imports is None else imports; Lam = mu_h * NH
    dt = d['dt_hours'] / 24.0; W = c['warmup_days']; per_day = int(round(1 / dt)); sq = np.sqrt(dt)
    A = C / 2; Ms = C / 2; Me = np.zeros(G); Mi = np.zeros(G)
    Hs = s0 * NH; He = np.zeros(G); Hi = np.zeros(G); Hr = (1 - s0) * NH
    one = p['temperature_model'] == 'one_wave_amplitude_eq4'; rnd = rng is not None
    eps_d = np.full(G, p['eps_d_bar'])
    if one:
        Atemp = np.full(G, p['eps_m_bar'] * np.sin(OMEGA * (-W + p['phi_m']))); lim = c['sin_limit']
    else:
        X = np.zeros(G); a_ou = np.exp(-p['r'] * dt); sd_ou = p['sigma'] * np.sqrt((1 - a_ou**2) / (2 * p['r']))
    out = np.zeros((N_DAYS, G)); acc = np.zeros(G); ad = np.zeros((N_DAYS, G))
    for n in range(int(round((W + N_DAYS) / dt))):
        t = -W + n * dt; dn = eps_d * np.sin(2 * np.pi * (t + p['phi_d']))
        if one:
            th = OMEGA * (t + p['phi_m']); s, cth = np.sin(th), np.cos(th)
            seas = p['T_m'] + (Atemp if rnd else p['eps_m_bar'] * s)
        else:
            seas = S4.smooth_curve(p, t) + (X if rnd else 0.0)
        T = seas + dn
        Nh = Hs + He + Hi + Hr; mum = S4.mu_m(T); bmT = beta_m(T); bhT = beta_h(T); gmT = gamma_m(T)
        ev = np.stack([k * S4.delta(T) * np.maximum(1 - A / C, 0) * (Ms + Me + Mi),   # 0 eggs -> A
                       S4.theta(T) * A,                                               # 1 A -> Ms
                       S4.mu_a(T) * A,                                                # 2 A dies
                       b * bmT * Ms * Hi / Nh,                                        # 3 Ms -> Me (bites infectious human)
                       gmT * Me,                                                      # 4 Me -> Mi
                       mum * Ms, mum * Me, mum * Mi,                                  # 5-7 adult deaths
                       np.full(G, Lam),                                               # 8 births -> Hs
                       b * bhT * Hs * Mi / Nh,                                        # 9 Hs -> He (bitten by infectious mosquito)
                       gh * He,                                                       # 10 He -> Hi
                       ah * Hi,                                                       # 11 Hi -> Hr
                       mu_h * Hs, mu_h * He, mu_h * Hi, mu_h * Hr,                    # 12-15 human deaths
                       np.full(G, float(imp))])                                       # 16 imported infection Hs -> Hi (fixed number per day)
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
                out[int(round(t + dt)) - 1] = acc; acc[:] = 0; ad[int(round(t + dt)) - 1] = (Ms + Me + Mi) / NH
    return (out, ad) if adults else out

def real_weekly(daily, col, week):
    """Real cases per week and whether the week is complete (no missing day in that column)."""
    v = daily[col].to_numpy(float); miss = np.isnan(v)
    return weekly(np.where(miss, 0.0, v), week), weekly(miss.astype(float), week) == 0

def weekly(daily_values, week):
    """Sum daily values (days x G) into weeks; week = week number of each day."""
    nw = week.max() + 1; out = np.zeros((nw,) + daily_values.shape[1:])
    np.add.at(out, week, daily_values); return out

def best_rho(x, y):
    """Closed-form reported share for the loss sum (sqrt(rho x) - sqrt(y))^2, at most 1. x: (weeks, G), y: (weeks,)."""
    rho = (np.sqrt(x * y[:, None]).sum(0) / np.maximum(x.sum(0), 1e-12)) ** 2
    return np.minimum(rho, 1.0)

def loss(x, y, rho):
    return ((np.sqrt(rho[None, :] * x) - np.sqrt(y)[:, None]) ** 2).sum(0)

def scores(pred, y):
    r = float(np.corrcoef(pred, y)[0, 1]) if pred.std() > 0 and y.std() > 0 else float('nan')
    return {'correlation': r, 'R^2': float(1 - np.sum((y - pred) ** 2) / np.sum((y - y.mean()) ** 2)),
            'real total': float(y.sum()), 'predicted total': float(pred.sum())}

def run(c, inputs, out):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.dates as mdates, matplotlib.ticker
    S4 = s04(); d = quick(c); p = inputs['S02_temperature_fit']['results']['params_without_test_year']; cc = dict(c); cc['dengue'] = d
    daily = pd.read_csv(inputs['S01_data']['daily_data.csv']); dates = pd.to_datetime(daily['date'])
    assert len(daily) == N_DAYS and str(dates.iloc[0].date()) == '2022-01-01'
    week = np.arange(N_DAYS) // 7; nw = week.max() + 1
    wk_end = np.array([dates.iloc[min(7 * w + 6, N_DAYS - 1)] for w in range(nw)]); full = np.bincount(week) == 7
    test = pd.DatetimeIndex(wk_end).year == c['test_year']; train = ~test & full; testw = test & full
    # 1. coarse grid (no randomness)
    r_lo, r_hi, r_n = d['ratio_grid']; s_lo, s_hi, s_n = d['susceptible_grid']
    R1, S1 = np.meshgrid(np.geomspace(r_lo, r_hi, int(r_n)), np.linspace(s_lo, s_hi, int(s_n)), indexing='ij')
    X1 = weekly(simulate(S4, p, cc, d, R1.ravel(), S1.ravel()), week)
    fits, grid_rows = {}, []
    for name, col in COLUMNS.items():
        y, okw = real_weekly(daily, col, week); tr = train & okw     # weeks with a missing day are left out
        rho1 = best_rho(X1[tr], y[tr]); L1 = loss(X1[tr], y[tr], rho1); j = int(np.argmin(L1))
        for i in range(len(L1)):
            grid_rows.append({'dengue column': name, 'grid': 'coarse', 'carrying capacity per person (C / N_H)': R1.ravel()[i], 'not-immune share at start': S1.ravel()[i], 'reported share': rho1[i], 'loss (training weeks)': L1[i]})
        # 2. finer grid around the best coarse point (one coarse step on each side)
        rs = np.geomspace(r_lo, r_hi, int(r_n)); ss_ = np.linspace(s_lo, s_hi, int(s_n)); ir, is_ = np.unravel_index(j, R1.shape)
        rr = np.geomspace(rs[max(ir - 1, 0)], rs[min(ir + 1, len(rs) - 1)], int(d['refine_points']))
        sv = np.linspace(ss_[max(is_ - 1, 0)], ss_[min(is_ + 1, len(ss_) - 1)], int(d['refine_points']))
        R2, S2 = np.meshgrid(rr, sv, indexing='ij'); X2 = weekly(simulate(S4, p, cc, d, R2.ravel(), S2.ravel()), week)
        rho2 = best_rho(X2[tr], y[tr]); L2 = loss(X2[tr], y[tr], rho2); j2 = int(np.argmin(L2))
        for i in range(len(L2)):
            grid_rows.append({'dengue column': name, 'grid': 'fine', 'carrying capacity per person (C / N_H)': R2.ravel()[i], 'not-immune share at start': S2.ravel()[i], 'reported share': rho2[i], 'loss (training weeks)': L2[i]})
        _, adl = simulate(S4, p, cc, d, [float(R2.ravel()[j2])], [float(S2.ravel()[j2])], adults=True)
        fits[name] = {'adults': float(adl.mean()), 'ratio': float(R2.ravel()[j2]), 's0': float(S2.ravel()[j2]), 'rho': float(rho2[j2]), 'loss': float(L2[j2]),
                      'L1': L1.reshape(R1.shape), 'y': y, 'okw': okw, 'x_fit': X2[:, j2]}
    pd.DataFrame(grid_rows).to_csv(os.path.join(out, 'fit_grid.csv'), index=False)
    # the valley of the loss: for each not-immune share, the best carrying capacity per person (coarse grid)
    val_rows = []
    for name in COLUMNS:
        L1 = fits[name]['L1']
        for js, sv0 in enumerate(S1[0]):
            ir = int(np.argmin(L1[:, js])); val_rows.append({'dengue column': name, 'not-immune share at start': sv0, 'best carrying capacity per person (C / N_H)': R1[ir, 0],
                                                            'carrying capacity per person x not-immune share': R1[ir, 0] * sv0, 'loss (training weeks)': L1[ir, js],
                                                            'loss / best loss': L1[ir, js] / L1.min()})
    pd.DataFrame(val_rows).to_csv(os.path.join(out, 'fit_valley.csv'), index=False)
    # 3. imports: same fitted ratio and s0, other import numbers (rho refitted in closed form)
    imp_rows = []
    for name in COLUMNS:
        F = fits[name]; y = F['y']; tr = train & F['okw']
        for imp in d['import_sensitivity']:
            x = weekly(simulate(S4, p, cc, d, [F['ratio']], [F['s0']], imports=imp), week)
            rho = best_rho(x[tr], y[tr]); pr = rho[0] * x[:, 0]
            imp_rows.append({'dengue column': name, 'imported infections per day': imp, 'reported share (refitted)': float(rho[0]),
                             'loss (training weeks)': float(loss(x[tr], y[tr], rho)[0]),
                             **{f'predicted reported cases {Y}': float(pr[pd.DatetimeIndex(wk_end).year == Y].sum()) for Y in (2022, 2023, 2024)}})
    pd.DataFrame(imp_rows).to_csv(os.path.join(out, 'import_sensitivity.csv'), index=False)
    # 4. random version: random_runs runs with the fitted values of each column
    rng = np.random.default_rng(d['seed']); rows, cov_rows, band, fit_rows = [], [], {}, []
    for name in COLUMNS:
        F = fits[name]; y = F['y']; nr = int(d['random_runs'])
        D = simulate(S4, p, cc, d, np.full(nr, F['ratio']), np.full(nr, F['s0']), rng=rng) * F['rho']   # predicted reported cases per day
        Wk = weekly(D, week); band[name] = (Wk, F['rho'] * F['x_fit'])
        fit_rows.append({'dengue column': name, 'carrying capacity per person (C / N_H)': F['ratio'],
                         'mean adult female mosquitoes per person, 2022-2024 (no randomness)': F['adults'], 'not-immune share at start': F['s0'],
                         'reported share': F['rho'], 'loss (training weeks)': F['loss']})
        for part, mask in [('training weeks', train & F['okw']), (f'{c["test_year"]} weeks', testw & F['okw'])]:
            det = F['rho'] * F['x_fit']
            rows.append({'dengue column': name, 'period': part, 'prediction': 'no randomness (fitted)', **scores(det[mask], y[mask])})
            rows.append({'dengue column': name, 'period': part, 'prediction': f'mean of {nr} random runs', **scores(Wk.mean(1)[mask], y[mask])})
            for lv in LEVELS:
                lo, hi = np.percentile(Wk, [(100 - lv) / 2, 100 - (100 - lv) / 2], axis=1)
                cov_rows.append({'dengue column': name, 'period': part, 'band level (%)': lv,
                                 'share of real weeks inside the band (%)': 100 * float(np.mean((y[mask] >= lo[mask]) & (y[mask] <= hi[mask]))),
                                 'mean band width (cases per week)': float(np.mean(hi[mask] - lo[mask]))})
        peaks = {}
        for Y in (2022, 2023, 2024):
            m = pd.DatetimeIndex(wk_end).year == Y
            yy = np.where(F['okw'], y, np.nan)
            mw = Wk.mean(1); mf = np.where(full[m], mw[m], -np.inf); jp = int(np.argmax(mf)); gj = int(np.flatnonzero(m)[jp])
            rising = gj + 1 < nw and bool(full[gj + 1]) and mw[gj + 1] > mw[gj]   # next week (in the next year) is higher
            peaks[Y] = (str(pd.Timestamp(wk_end[m][np.nanargmax(yy[m])]).date()),
                        str(pd.Timestamp(wk_end[m][jp]).date()) + (' (still rising at the end of the year)' if rising else ''))
        fits[name]['peaks'] = peaks
    pd.DataFrame(fit_rows).to_csv(os.path.join(out, 'fitted_values.csv'), index=False)
    S = pd.DataFrame(rows); S.to_csv(os.path.join(out, 'scores.csv'), index=False)
    COV = pd.DataFrame(cov_rows); COV.to_csv(os.path.join(out, 'band_coverage.csv'), index=False)
    wk_tab = {'week ending': [str(pd.Timestamp(x).date()) for x in wk_end]}
    for name in COLUMNS:
        Wk, det = band[name]; wk_tab[f'real cases, {name}'] = np.where(fits[name]['okw'], fits[name]['y'], np.nan); wk_tab[f'predicted, no randomness, {name}'] = det
        wk_tab[f'predicted, mean of random runs, {name}'] = Wk.mean(1)
        for q in (2.5, 5, 7.5, 92.5, 95, 97.5): wk_tab[f'predicted {q}%, {name}'] = np.percentile(Wk, q, axis=1)
    pd.DataFrame(wk_tab).round(3).to_csv(os.path.join(out, 'weekly_cases.csv'), index=False)
    # figures
    fig, axes = plt.subplots(len(COLUMNS), 1, figsize=(12, 8), sharex=True); we = wk_end[full]
    for ax, name in zip(axes, COLUMNS):
        Wk, det = band[name]; Wk, det = Wk[full], det[full]; mn = Wk.mean(1)
        for lv, al in [(95, 0.15), (90, 0.25), (85, 0.4)]:
            lo, hi = np.percentile(Wk, [(100 - lv) / 2, 100 - (100 - lv) / 2], axis=1)
            ax.fill_between(we, lo, hi, color='tab:red', alpha=al, lw=0, label=f'{lv}% band of the random runs')
        ax.plot(we, mn, color='tab:red', lw=1.3, label='Predicted: mean of the random runs')
        ax.plot(we, det, color='tab:blue', lw=1.0, ls='--', label='Predicted: no randomness (fitted on 2022–2023)')
        ax.plot(we, np.where(fits[name]['okw'], fits[name]['y'], np.nan)[full], color='k', lw=0.9, label='Real weekly cases')
        ax.set_ylabel('Dengue cases per week'); ax.set_title(name); ax.grid(alpha=0.3)
        ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f'{v:,.0f}'))
        ax.legend(frameon=False, fontsize=9, loc='upper left', bbox_to_anchor=(1.01, 1))
    axes[-1].set_xlabel('Date (week ending)'); axes[-1].xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
    fig.suptitle(f'Full dengue model vs Dhaka cases, track {c["track"]}'); fig.tight_layout()
    fig.savefig(os.path.join(out, 'cases_bands_95_90_85.png'), dpi=200); plt.close(fig)
    fig, axes = plt.subplots(1, len(COLUMNS), figsize=(12, 4.6))
    for ax, name in zip(axes, COLUMNS):
        L1 = fits[name]['L1']; im = ax.pcolormesh(R1, S1, np.log10(L1), shading='auto', cmap='viridis')
        ax.plot(fits[name]['ratio'], fits[name]['s0'], 'w*', ms=12, label='best fit')
        ax.set_xscale('log'); ax.set_xlabel('Carrying capacity per person (C / N_H)'); ax.set_ylabel('Not-immune share at start')
        ax.set_title(name); fig.colorbar(im, ax=ax, label='log10 loss (training weeks)'); ax.legend(frameon=False, loc='upper right')
    fig.tight_layout(); fig.savefig(os.path.join(out, 'fit_loss_map.png'), dpi=200); plt.close(fig)
    summary = {}
    for name in COLUMNS:
        F = fits[name]
        summary[f'{name}: mean adult female mosquitoes per person, 2022-2024 (no randomness)'] = round(F['adults'], 1)
        summary[f'{name}: carrying capacity per person (C / N_H) / not-immune share / reported share'] = f'{F["ratio"]:.2f} / {F["s0"]:.3f} / {F["rho"]:.4f}'
        for part in ['training weeks', f'{c["test_year"]} weeks']:
            g = S[(S['dengue column'] == name) & (S['period'] == part)].set_index('prediction').iloc[1]
            summary[f'{name}, {part}: correlation / R^2 (mean of random runs)'] = f'{g["correlation"]:.3f} / {g["R^2"]:.3f}'
            summary[f'{name}, {part}: real / predicted total cases'] = f'{g["real total"]:,.0f} / {g["predicted total"]:,.0f}'
            cv = COV[(COV['dengue column'] == name) & (COV['period'] == part)].set_index('band level (%)')['share of real weeks inside the band (%)']
            summary[f'{name}, {part}: real weeks inside the 95/90/85% bands (%)'] = ' / '.join(f'{cv[lv]:.1f}' for lv in LEVELS)
        summary[f'{name}: peak week real / predicted'] = '; '.join(f'{Y}: {a} / {b}' for Y, (a, b) in F['peaks'].items())
    return {'summary': summary, 'settings_used': d}

"""S03_temperature_check: how well each track's temperature model matches the real daily mean temperature.
95% band coverage (all days; test year with the model fitted on the other years), band width, monthly spread, figures."""
import os
import numpy as np, pandas as pd

STEP = 'S03_temperature_check'
DEPENDS = ['S01_data', 'S02_temperature_fit']
PER_TRACK = True
OMEGA = 2 * np.pi / 365.0

def settings(c):
    keys = ['temperature_model', 'sin_limit', 'temperature_dt_days', 'band_runs', 'band_seeds', 'warmup_days', 'test_year']
    return {k: c.get(k) for k in keys}

def smooth_curve(p, t):
    if p['temperature_model'] == 'one_wave_amplitude_eq4':
        return p['T_m'] + p['eps_m_bar'] * np.sin(OMEGA * (t + p['phi_m']))
    return p['T_m'] + p['eps_1'] * np.sin(OMEGA * (t + p['phi_1'])) + p['eps_2'] * np.sin(2 * OMEGA * (t + p['phi_2']))

def simulate_daily_mean(p, c, n_days, n_runs, seed):
    """Daily mean temperature T_m + seasonal part (the day-night part averages out over a day)."""
    rng = np.random.default_rng(seed); W = c['warmup_days']
    t = np.arange(-W, n_days, dtype=float); out = np.zeros((n_days, n_runs))
    if p['temperature_model'] == 'one_wave_amplitude_eq4':      # docs/02 Eq. 12, daily Euler step, |sin| >= limit
        th = OMEGA * (t + p['phi_m']); s, cth = np.sin(th), np.cos(th); lim = c['sin_limit']; dt = c['temperature_dt_days']
        A = np.full(n_runs, p['eps_m_bar'] * s[0])
        for k in range(len(t)):
            if k >= W: out[k - W] = A
            ss = np.sign(s[k]) * max(abs(s[k]), lim) if s[k] != 0 else lim
            A = A + (p['r_m'] * p['eps_m_bar'] * s[k] - p['r_m'] * A + OMEGA * A * cth[k] / ss) * dt + p['sigma_m'] * np.sqrt(dt) * rng.standard_normal(n_runs)
        return p['T_m'] + out
    a = np.exp(-p['r']); sd = p['sigma'] * np.sqrt((1 - a**2) / (2 * p['r'])); X = np.zeros(n_runs)
    for k in range(len(t)):                                    # two waves: exact OU step for X
        if k >= W: out[k - W] = X
        X = a * X + sd * rng.standard_normal(n_runs)
    return smooth_curve(p, np.arange(n_days, dtype=float))[:, None] + out

def coverage(T, sim, days):
    lo, hi = np.percentile(sim, [2.5, 97.5], axis=1); inside = (T >= lo) & (T <= hi)
    return 100 * inside[days].mean(), float((hi - lo)[days].mean()), inside

def run(c, inputs, out):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.dates as mdates
    daily = pd.read_csv(inputs['S01_data']['daily_data.csv']); T = daily['T_mean'].to_numpy(); n = len(T)
    dates = pd.to_datetime(daily['date']); years = dates.dt.year.to_numpy(); months = dates.dt.month.to_numpy()
    R = inputs['S02_temperature_fit']['results']; p = R['params_all_years']; p_tr = R['params_without_test_year']
    t = np.arange(n, dtype=float); S = smooth_curve(p, t); test = years == c['test_year']; ALL = np.ones(n, bool)
    cov_all, cov_test, widths = [], [], []
    for s in range(1, c['band_seeds'] + 1):
        ca, w, inside1 = coverage(T, simulate_daily_mean(p, c, n, c['band_runs'], s), ALL)
        ct, _, _ = coverage(T, simulate_daily_mean(p_tr, c, n, c['band_runs'], s), test)
        cov_all.append(ca); cov_test.append(ct); widths.append(w)
        if s == 1: inside_seed1 = inside1
    sim1 = simulate_daily_mean(p, c, n, c['band_runs'], 1)
    res_d = T - S; res_s = sim1 - S[:, None]
    monthly = pd.DataFrame({'month': range(1, 13),
                            'data spread around the curve (C)': [res_d[months == m].std(ddof=1) for m in range(1, 13)],
                            'model spread around the curve (C)': [res_s[months == m].std(ddof=1, axis=0).mean() for m in range(1, 13)],
                            'mean error of the curve (C)': [(S - T)[months == m].mean() for m in range(1, 13)],
                            'coverage, seed 1 (%)': [100 * inside_seed1[months == m].mean() for m in range(1, 13)]})
    monthly['spread ratio'] = monthly['model spread around the curve (C)'] / monthly['data spread around the curve (C)']
    monthly.round(6).to_csv(os.path.join(out, 'monthly.csv'), index=False)
    r2 = 1 - np.sum((T - S)**2) / np.sum((T - T.mean())**2)
    summary = {'95% band coverage, all days, mean of seeds (%)': round(float(np.mean(cov_all)), 2),
               'SD over seeds (%)': round(float(np.std(cov_all, ddof=1)), 2),
               f'95% band coverage on {c["test_year"]}, model fitted without it, mean of seeds (%)': round(float(np.mean(cov_test)), 2),
               'mean band width (C)': round(float(np.mean(widths)), 3),
               'R^2 of the smooth seasonal curve': round(float(r2), 3),
               'peak day of the smooth curve (day 1 = 1 Jan)': int(np.argmax(S[:365])) + 1,
               'largest monthly error of the curve (C)': round(float(monthly['mean error of the curve (C)'].abs().max()), 2),
               'mean |spread ratio - 1| over months': round(float((monthly['spread ratio'] - 1).abs().mean()), 3)}
    if p['temperature_model'] == 'two_waves_ou':
        half = 1.959964 * p['sigma'] / np.sqrt(2 * p['r']); half_t = 1.959964 * p_tr['sigma'] / np.sqrt(2 * p_tr['r'])
        summary['exact 95% band coverage, all days (%)'] = round(100 * float((np.abs(T - S) <= half).mean()), 2)
        summary[f'exact 95% band coverage on {c["test_year"]}, fitted without it (%)'] = round(100 * float((np.abs(T - smooth_curve(p_tr, t)) <= half_t)[test].mean()), 2)
        summary['exact band width (C)'] = round(2 * half, 3)
    lo, hi = np.percentile(sim1, [2.5, 97.5], axis=1)
    fig, ax = plt.subplots(figsize=(12, 4.8))
    ax.fill_between(dates, lo, hi, alpha=0.25, color='tab:green', label='95% band (200 runs, seed 1)')
    ax.plot(dates, S, color='tab:green', lw=1.5, label='Smooth seasonal curve'); ax.plot(dates, T, color='k', lw=0.7, label='Real daily mean')
    ax.set_xlabel('Date (2022-2024)'); ax.set_ylabel('Daily mean temperature (°C)'); ax.grid(alpha=0.3)
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y')); ax.legend(frameon=False, fontsize=9, loc='upper left', bbox_to_anchor=(1.01, 1))
    ax.set_title(f'Temperature model, track {c["track"]}'); fig.tight_layout(); fig.savefig(os.path.join(out, 'band.png'), dpi=200); plt.close(fig)
    return {'summary': summary, 'coverage_all_by_seed': cov_all, 'coverage_test_by_seed': cov_test}

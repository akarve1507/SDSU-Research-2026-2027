"""S03_temperature_check: how well each track's temperature model matches the real daily mean temperature.
95% band coverage (all days; test year with the model fitted on the other years), band width, monthly spread, figures."""
import os
import numpy as np, pandas as pd

STEP = 'S03_temperature_check'
DEPENDS = ['S01_data', 'S02_temperature_fit']
PER_TRACK = True
OMEGA = 2 * np.pi / 365.0

def settings(c):
    keys = ['temperature_model', 'sin_limit', 'temperature_dt_days', 'band_runs', 'band_seeds', 'warmup_days', 'test_year',
            'data_band_levels', 'data_band_window_days', 'sample_paths', 'day_night_plot_start', 'day_night_plot_days']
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
    extra, extra_summary = bands_and_paths(c, T, S, dates, p, sim1, out, plt, mdates)
    day_night_plot(c, daily, dates, S, p, sim1, out, plt, mdates)
    summary.update(extra_summary)
    return {'summary': summary, 'coverage_all_by_seed': cov_all, 'coverage_test_by_seed': cov_test, **extra}

LEVELS = {95: (2.5, 97.5), 90: (5, 95), 85: (7.5, 92.5)}     # DECISIONS A11

def data_band(T, level, window):
    """The data's own band (DECISIONS A12, P13): percentiles of the real daily means in a centred window of `window` days."""
    q_lo, q_hi = LEVELS[level]; s = pd.Series(T)
    r = s.rolling(window, center=True, min_periods=window // 2 + 1)
    return r.quantile(q_lo / 100).to_numpy(), r.quantile(q_hi / 100).to_numpy()

def bands_and_paths(c, T, S, dates, p, sim1, out, plt, mdates):
    """Model bands 95/90/85% (DECISIONS A11), the data's own 90% and 95% bands (A12, P13), sample paths and the
    one-plot figure with data, band, one random run ('mimic') and the smooth curve (A13)."""
    n = len(T); seeds = range(1, c['band_seeds'] + 1); cov = {L: [] for L in LEVELS}; wid = {L: [] for L in LEVELS}
    dbands = {L: data_band(T, L, c['data_band_window_days']) for L in c['data_band_levels']}
    ovl = {L: [] for L in dbands}; ins = {L: [] for L in dbands}
    for s in seeds:
        sim = sim1 if s == 1 else simulate_daily_mean(p, c, n, c['band_runs'], s)
        for L, (a, b) in LEVELS.items():
            lo, hi = np.percentile(sim, [a, b], axis=1)
            cov[L].append(100 * float(((T >= lo) & (T <= hi)).mean())); wid[L].append(float((hi - lo).mean()))
            if L in dbands:      # share of each day's data band that the model band covers; days with the whole data band inside
                dlo, dhi = dbands[L]
                ovl[L].append(100 * float((np.clip(np.minimum(hi, dhi) - np.maximum(lo, dlo), 0, None) / (dhi - dlo)).mean()))
                ins[L].append(100 * float(((dlo >= lo) & (dhi <= hi)).mean()))
    rmse = np.sqrt(((sim1 - T[:, None])**2).mean(axis=0)); j = int(np.argmin(rmse))   # "mimic" (DECISIONS P17): the run closest to the data
    rows, summ = [], {}
    for L, (a, b) in LEVELS.items():
        row = {'band (%)': L, 'percentiles': f'{a}-{b}',
            'model coverage of real days, mean of seeds (%)': float(np.mean(cov[L])), 'SD over seeds (%)': float(np.std(cov[L], ddof=1)),
            'model band width, mean of seeds (C)': float(np.mean(wid[L]))}
        if L != 95: summ[f'{L}% model band coverage, mean of seeds (%)'] = round(float(np.mean(cov[L])), 2)
        if L in dbands:
            dlo, dhi = dbands[L]
            row['data band width (C)'] = float(np.mean(dhi - dlo))
            row['share of the data band covered by the model band, mean over days and seeds (%)'] = float(np.mean(ovl[L]))
            row['days with the whole data band inside the model band, mean of seeds (%)'] = float(np.mean(ins[L]))
            summ[f'{L}% data band ({c["data_band_window_days"]}-day window) mean width (C)'] = round(row['data band width (C)'], 3)
            summ[f'{L}% data band: share covered by the {L}% model band, mean of seeds (%)'] = round(row['share of the data band covered by the model band, mean over days and seeds (%)'], 2)
            summ[f'{L}% data band: days wholly inside the {L}% model band, mean of seeds (%)'] = round(row['days with the whole data band inside the model band, mean of seeds (%)'], 2)
        rows.append(row)
    pd.DataFrame(rows).round(4).to_csv(os.path.join(out, 'bands.csv'), index=False)
    summ['"mimic" run: number of the run closest to the real data (of 200, seed 1)'] = j + 1
    summ['"mimic" run: RMSE to the real daily mean (C)'] = round(float(rmse[j]), 3)
    fmt = lambda ax: (ax.set_xlabel('Date (2022-2024)'), ax.set_ylabel('Daily mean temperature (°C)'), ax.grid(alpha=0.3),
                      ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y')),
                      ax.legend(frameon=False, fontsize=9, loc='upper left', bbox_to_anchor=(1.01, 1)))
    # 1. model bands 95/90/85
    fig, ax = plt.subplots(figsize=(12, 4.8))
    edges = {L: np.percentile(sim1, LEVELS[L], axis=1) for L in LEVELS}; inner = {95: 90, 90: 85, 85: None}
    for L, alpha in zip(LEVELS, (0.18, 0.41, 0.65)):      # rings: each shade is drawn once, so the legend matches the plot
        lo, hi = edges[L]; k = inner[L]
        if k is None: ax.fill_between(dates, lo, hi, color='tab:green', alpha=alpha, lw=0, label=f'{L}% band ({c["band_runs"]} runs, seed 1)')
        else:
            ax.fill_between(dates, lo, edges[k][0], color='tab:green', alpha=alpha, lw=0, label=f'{L}% band ({c["band_runs"]} runs, seed 1)')
            ax.fill_between(dates, edges[k][1], hi, color='tab:green', alpha=alpha, lw=0)
    ax.plot(dates, S, color='tab:green', lw=1.5, label='Smooth seasonal curve'); ax.plot(dates, T, color='k', lw=0.7, label='Real daily mean')
    fmt(ax); ax.set_title(f'Model bands 95/90/85%, track {c["track"]}'); fig.tight_layout(); fig.savefig(os.path.join(out, 'bands_95_90_85.png'), dpi=200); plt.close(fig)
    # 2. data's own bands vs model band, one figure per level
    for L in c['data_band_levels']:
        lo, hi = np.percentile(sim1, LEVELS[L], axis=1); dlo, dhi = data_band(T, L, c['data_band_window_days'])
        fig, ax = plt.subplots(figsize=(12, 4.8))
        ax.fill_between(dates, lo, hi, color='tab:blue', alpha=0.22, lw=0, label=f'Model: {L}% band ({c["band_runs"]} runs, seed 1)')
        ax.fill_between(dates, dlo, dhi, color='tab:orange', alpha=0.35, lw=0, label=f'Real data: {L}% band ({c["data_band_window_days"]}-day window)')
        ax.plot(dates, sim1[:, j], color='tab:green', lw=0.7, label='Random run closest to the data ("mimic")')
        ax.plot(dates, S, color='navy', lw=1.5, ls='--', label='Smooth seasonal curve'); ax.plot(dates, T, color='tab:red', lw=0.7, label='Real daily mean')
        fmt(ax); ax.set_title(f'Data band vs model band ({L}%), track {c["track"]}'); fig.tight_layout()
        fig.savefig(os.path.join(out, f'data_band_{L}.png'), dpi=200); plt.close(fig)
    # 3. sample paths (Allen style)
    k = c['sample_paths']; fig, ax = plt.subplots(figsize=(12, 4.8))
    for i_run in range(k): ax.plot(dates, sim1[:, i_run], lw=0.6, alpha=0.8, label=f"Random run {i_run + 1}")
    ax.plot(dates, sim1.mean(axis=1), color='tab:red', lw=1.4, label=f'Mean of the {sim1.shape[1]} runs')
    ax.plot(dates, S, color='k', lw=1.6, ls='--', label='Smooth seasonal curve')
    fmt(ax); ax.set_title(f'{k} random runs of the model, track {c["track"]}'); fig.tight_layout(); fig.savefig(os.path.join(out, 'sample_paths.png'), dpi=200); plt.close(fig)
    # 4. one plot: real data, 95% band, one random run ("mimic"), smooth curve (DECISIONS A13)
    lo, hi = np.percentile(sim1, LEVELS[95], axis=1); fig, ax = plt.subplots(figsize=(12, 4.8))
    ax.fill_between(dates, lo, hi, color='tab:green', alpha=0.22, lw=0, label=f'95% band ({c["band_runs"]} runs, seed 1)')
    ax.plot(dates, sim1[:, j], color='tab:blue', lw=0.7, label='Random run closest to the data ("mimic")')
    ax.plot(dates, S, color='k', lw=1.5, ls='--', label='Smooth seasonal curve'); ax.plot(dates, T, color='tab:red', lw=0.7, label='Real daily mean')
    fmt(ax); ax.set_title(f'Real data, random and smooth model, track {c["track"]}'); fig.tight_layout(); fig.savefig(os.path.join(out, 'one_plot.png'), dpi=200); plt.close(fig)
    return {'bands': rows}, summ

def day_night_plot(c, daily, dates, S, p, sim1, out, plt, mdates):
    """Day-night (hourly) zoom (DECISIONS A10; professor's drawing, panel 2; tracker R-A8): T = daily part + B, B = eps_d sin(2 pi (t + phi_d)),
    eps_d stepped hourly (A10). Daily part: random run 1 (sim1[:, 0]) and the smooth curve, joined linearly between day centres."""
    start = pd.Timestamp(c['day_night_plot_start']); days = c['day_night_plot_days']
    i0 = int(np.flatnonzero(dates == start)[0]); dt = 1 / 24; nh = days * 24
    th = i0 + np.arange(nh) * dt; rng = np.random.default_rng(1); eps = np.empty(nh); e = p['eps_d_bar']
    for k in range(nh):
        eps[k] = e; e = e + p['r_d'] * (p['eps_d_bar'] - e) * dt + p['sigma_d'] * np.sqrt(dt) * rng.standard_normal()
    wave = np.sin(2 * np.pi * (th + p['phi_d'])); mid = np.arange(len(S)) + 0.5
    T_rand = np.interp(th, mid, sim1[:, 0]) + eps * wave; T_smooth = np.interp(th, mid, S) + p['eps_d_bar'] * wave
    hours = start + pd.to_timedelta(np.arange(nh), unit='h'); d = daily.iloc[i0:i0 + days]; dd = pd.to_datetime(d['date'])
    fig, ax = plt.subplots(figsize=(12, 4.8))
    ax.plot(hours, T_rand, color='tab:blue', lw=0.9, label='One random run, hourly')
    ax.plot(hours, T_smooth, color='k', lw=1.2, ls='--', label='Smooth model, hourly')
    ax.scatter(dd + pd.Timedelta(hours=15), d['T_max'], color='tab:red', marker='^', s=22, zorder=3, label='Real daily maximum')
    ax.scatter(dd + pd.Timedelta(hours=3), d['T_min'], color='tab:red', marker='v', s=22, zorder=3, label='Real daily minimum')
    ax.set_xlabel(f'Date ({start.year})'); ax.set_ylabel('Temperature (°C)'); ax.grid(alpha=0.3)
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%d %b')); ax.legend(frameon=False, fontsize=9, loc='upper left', bbox_to_anchor=(1.01, 1))
    ax.set_title(f'Day-night temperature, {days} days, track {c["track"]}'); fig.tight_layout(); fig.savefig(os.path.join(out, 'day_night.png'), dpi=200); plt.close(fig)

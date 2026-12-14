"""S04_mosquito: each track's temperature model linked hour by hour to the Vaidya-Wang mosquito model (A aquatic, M adult females).
One smooth run (no randomness anywhere) and runs x seeds random runs (random temperature + random mosquito events).
Mosquito rates, k, C, the noise terms (Allen's method) and the step rules are copied unchanged from
src/mosquito_combined_model.py (one_wave) and src/two_waves_model.py (two_waves)."""
import os
import numpy as np, pandas as pd

STEP = 'S04_mosquito'
DEPENDS = ['S02_temperature_fit']
PER_TRACK = True
OMEGA = 2 * np.pi / 365.0
N_DAYS = 1096                     # 1 Jan 2022 - 31 Dec 2024

def settings(c):
    keys = ['temperature_model', 'sin_limit', 'warmup_days', 'mosquito']
    return {k: c.get(k) for k in keys}

# ---- Mosquito rates (Vaidya and Wang), unchanged ----
def delta(T):                     # egg laying
    x = np.maximum(T, 0.0)
    return 1e-6 + 9.531 * x**7.084 / (22.55**7.084 + x**7.084)

def theta(T):                     # aquatic -> adult
    inside = (T >= 11.386) & (T <= 40.1461)
    return np.where(inside, 1e-6 + 8.044e-5 * T * (T - 11.386) * np.sqrt(np.clip(40.1461 - T, 0, None)), 1e-6)

def mu_a(T):                      # aquatic death
    return 2.914 - 0.4986*T + 0.03099*T**2 - 0.0008236*T**3 + 7.975e-6*T**4

def mu_m(T):                      # adult death
    return 0.1901 - 0.0134*T + 2.739e-4*T**2

def smooth_curve(p, t):
    if p['temperature_model'] == 'one_wave_amplitude_eq4':
        return p['T_m'] + p['eps_m_bar'] * np.sin(OMEGA * (t + p['phi_m']))
    return p['T_m'] + p['eps_1'] * np.sin(OMEGA * (t + p['phi_1'])) + p['eps_2'] * np.sin(2 * OMEGA * (t + p['phi_2']))

def simulate(p, c, n_runs, seed, random_T=True, random_dn=True, random_mosq=True, n_days=N_DAYS):
    """Hourly coupled model. random_T: random part of the daily mean temperature (one_wave: A_temp of Eq. 12; two_waves: X);
    random_dn: random day-night amplitude eps_d; random_mosq: random mosquito events.
    Returns end-of-day A, end-of-day M and daily mean temperature, each (n_days, n_runs).
    For S05: "random temperature only" (docs/04 noise split) = random_T=True, random_dn=True, random_mosq=False."""
    m = c['mosquito']; k, C = m['k'], m['C']; dt = m['dt_hours'] / 24.0; W = c['warmup_days']
    per_day = int(round(1 / dt)); n_steps = int(round((W + n_days) / dt)); sq = np.sqrt(dt)
    rng = np.random.default_rng(seed)
    A = np.full(n_runs, C / 2.0); M = np.full(n_runs, C / 2.0)
    eps_d = np.full(n_runs, p['eps_d_bar'])
    one = p['temperature_model'] == 'one_wave_amplitude_eq4'
    if one:
        Atemp = np.full(n_runs, p['eps_m_bar'] * np.sin(OMEGA * (-W + p['phi_m']))); lim = c['sin_limit']
    else:
        X = np.zeros(n_runs); a = np.exp(-p['r'] * dt); sd = p['sigma'] * np.sqrt((1 - a**2) / (2 * p['r']))
    A_out = np.zeros((n_days, n_runs)); M_out = np.zeros((n_days, n_runs)); T_out = np.zeros((n_days, n_runs)); T_sum = np.zeros(n_runs)
    for n in range(n_steps):
        t = -W + n * dt
        dn = eps_d * np.sin(2 * np.pi * (t + p['phi_d']))
        if one:
            th = OMEGA * (t + p['phi_m']); s, cth = np.sin(th), np.cos(th)
            seas = p['T_m'] + Atemp if random_T else p['T_m'] + p['eps_m_bar'] * s
        else:
            seas = smooth_curve(p, t) + X
        T = seas + dn
        lam1 = k * delta(T) * np.maximum(1 - A / C, 0) * M; lam2 = theta(T) * A; lam3 = mu_a(T) * A; lam4 = mu_m(T) * M
        dA = (lam1 - lam2 - lam3) * dt; dM = (lam2 - lam4) * dt
        if random_mosq:
            dW = rng.standard_normal((4, n_runs)) * sq
            dA = dA + np.sqrt(lam1) * dW[0] - np.sqrt(lam2) * dW[1] - np.sqrt(lam3) * dW[2]
            dM = dM + np.sqrt(lam2) * dW[1] - np.sqrt(lam4) * dW[3]
        A = np.maximum(A + dA, 0.0); M = np.maximum(M + dM, 0.0)
        if one and random_T:              # docs/02 Eq. 12 at the hourly step, |sin| >= sin_limit (as in src/mosquito_combined_model.py)
            ss = np.where(abs(s) < lim, np.where(s >= 0, lim, -lim), s)
            Atemp = Atemp + (p['r_m'] * p['eps_m_bar'] * s - p['r_m'] * Atemp + OMEGA * Atemp * cth / ss) * dt + p['sigma_m'] * sq * rng.standard_normal(n_runs)
        if not one and random_T:          # exact OU step for X
            X = a * X + sd * rng.standard_normal(n_runs)
        if random_dn:
            eps_d = eps_d + p['r_d'] * (p['eps_d_bar'] - eps_d) * dt + p['sigma_d'] * sq * rng.standard_normal(n_runs)
        day = int(np.floor(t + 1e-9))
        if day >= 0:
            T_sum += T
            if (n + 1) % per_day == 0:
                A_out[day] = A; M_out[day] = M; T_out[day] = T_sum / per_day; T_sum[:] = 0
    return A_out, M_out, T_out

def run(c, inputs, out):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.dates as mdates, matplotlib.ticker
    p = inputs['S02_temperature_fit']['results']['params_all_years']; m = c['mosquito']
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

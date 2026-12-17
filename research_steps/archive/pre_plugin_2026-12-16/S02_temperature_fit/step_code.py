"""S02_temperature_fit: fit the temperature model of each track from the daily data.
one_wave  = the current model (docs/02, Eq. 9-11);  two_waves = two-sine seasonal curve + OU anomaly X (DECISIONS P7).
The day-night part (Eq. 11) is fitted the same way in both tracks."""
import os, json
import numpy as np, pandas as pd

STEP = 'S02_temperature_fit'
DEPENDS = ['S01_data']
PER_TRACK = True
OMEGA = 2 * np.pi / 365.0

def settings(c):
    keys = ['temperature_model', 'sin_limit', 'day_night', 'test_year']
    return {k: c.get(k) for k in keys}

def fit_one_wave(T, t, years, mask, sin_limit):
    """docs/02 Eq. 9 (seasonal sine; amplitude = average of yearly fits; phase from all years) and Eq. 10 (r_m, sigma_m)."""
    T_m = T[mask].mean()
    amps = []
    for y in np.unique(years[mask]):
        m = mask & (years == y)
        X = np.column_stack([np.ones(m.sum()), np.sin(OMEGA * t[m]), np.cos(OMEGA * t[m])])
        b = np.linalg.lstsq(X, T[m], rcond=None)[0]; amps.append(np.hypot(b[1], b[2]))
    X = np.column_stack([np.ones(mask.sum()), np.sin(OMEGA * t[mask]), np.cos(OMEGA * t[mask])])
    b = np.linalg.lstsq(X, T[mask], rcond=None)[0]
    eps_m_bar = float(np.mean(amps)); phi_m = float((np.arctan2(b[2], b[1]) / OMEGA) % 365)
    th = OMEGA * (t + phi_m); s, cth = np.sin(th), np.cos(th); A = T - T_m
    i = np.where(mask[:-1] & mask[1:])[0]; keep = i[np.abs(s[i]) > sin_limit]
    Y = (A[keep + 1] - A[keep]) - OMEGA * A[keep] * cth[keep] / s[keep]
    Xr = eps_m_bar * s[keep] - A[keep]
    r_m = float((Xr @ Y) / (Xr @ Xr)); sigma_m = float(np.std(Y - r_m * Xr, ddof=1))
    return {'T_m': float(T_m), 'eps_m_bar': eps_m_bar, 'phi_m': phi_m, 'r_m': r_m, 'sigma_m': sigma_m,
            'yearly_amplitudes': [float(a) for a in amps], 'pairs_used': int(len(keep)), 'pairs_total': int(len(i))}

def fit_two_waves(T, t, mask):
    """Least squares on 1 and 2 cycles per year; AR(1) on X = T - S -> exact OU (r, sigma)."""
    tt = t[mask]
    X = np.column_stack([np.ones(mask.sum()), np.sin(OMEGA*tt), np.cos(OMEGA*tt), np.sin(2*OMEGA*tt), np.cos(2*OMEGA*tt)])
    b = np.linalg.lstsq(X, T[mask], rcond=None)[0]
    p = {'T_m': float(b[0]), 'eps_1': float(np.hypot(b[1], b[2])), 'phi_1': float((np.arctan2(b[2], b[1]) / OMEGA) % 365),
         'eps_2': float(np.hypot(b[3], b[4])), 'phi_2': float((np.arctan2(b[4], b[3]) / (2*OMEGA)) % (365/2))}
    Xa = T - seasonal_two_waves(p, t); i = np.where(mask[:-1] & mask[1:])[0]
    rho = (Xa[i] @ Xa[i+1]) / (Xa[i] @ Xa[i]); res = Xa[i+1] - rho * Xa[i]
    p['r'] = float(-np.log(rho)); p['sigma'] = float(np.std(res, ddof=1) * np.sqrt(2 * p['r'] / (1 - rho**2)))
    return p

def seasonal_two_waves(p, t):
    return p['T_m'] + p['eps_1'] * np.sin(OMEGA * (t + p['phi_1'])) + p['eps_2'] * np.sin(2 * OMEGA * (t + p['phi_2']))

def seasonal_one_wave(p, t):
    return p['T_m'] + p['eps_m_bar'] * np.sin(OMEGA * (t + p['phi_m']))

def fit_day_night(eps_obs, mask):
    """docs/02 Eq. 11 (same in both tracks)."""
    e = eps_obs; eps_d_bar = float(e[mask].mean()); i = np.where(mask[:-1] & mask[1:])[0]
    Y = e[i+1] - e[i]; X = eps_d_bar - e[i]
    r_d = float((X @ Y) / (X @ X)); sigma_d = float(np.std(Y - r_d * X, ddof=1))
    return {'eps_d_bar': eps_d_bar, 'r_d': r_d, 'sigma_d': sigma_d}

def fit(c, daily, mask):
    T = daily['T_mean'].to_numpy(); t = np.arange(len(T), dtype=float)
    years = pd.to_datetime(daily['date']).dt.year.to_numpy()
    if c['temperature_model'] == 'one_wave_amplitude_eq4':
        p = fit_one_wave(T, t, years, mask, c['sin_limit'])
    elif c['temperature_model'] == 'two_waves_ou':
        p = fit_two_waves(T, t, mask)
    else:
        raise ValueError(c['temperature_model'])
    p.update(fit_day_night(daily['eps_d_obs'].to_numpy(), mask)); p['phi_d'] = c['day_night']['phi_d']
    p['temperature_model'] = c['temperature_model']
    return p

def run(c, inputs, out):
    daily = pd.read_csv(inputs['S01_data']['daily_data.csv'])
    years = pd.to_datetime(daily['date']).dt.year.to_numpy()
    p_all = fit(c, daily, np.ones(len(daily), bool))
    p_train = fit(c, daily, years != c['test_year'])
    keys = [k for k in p_all if not isinstance(p_all[k], (list, str))]
    summary = {f'{k} (fit on all years)': round(p_all[k], 6) for k in keys}
    summary.update({f'{k} (fit without {c["test_year"]})': round(p_train[k], 6) for k in keys})
    return {'summary': summary, 'params_all_years': p_all, 'params_without_test_year': p_train}

"""Temperature model `one_wave` (the current model, as shared with the professor; docs/01, docs/02 Eq. 9-12).
T = T_m + A + B:  seasonal amplitude A with mean reversion towards eps_m_bar sin(theta_m), theta_m = omega (t + phi_m),
dA = (r_m eps_m_bar sin theta_m - r_m A + omega A cos theta_m / sin theta_m) dt + sigma_m dW, |sin theta_m| >= sin_limit.
Code moved unchanged on 16 Dec 2026 (DECISIONS P41) from: S02 fit_one_wave, S03 simulate_daily_mean (daily step),
S04 simulate (hourly step), S07 Track (linear form), S08 paths (torch hourly step)."""
import numpy as np
from plugins.registry import register
from plugins.temperature.base import TemperatureModel, OMEGA

@register('temperature', 'one_wave')
class OneWave(TemperatureModel):
    """One seasonal sine wave with a random amplitude A (docs/02 Eq. 4/12; |sin| >= sin_limit)."""
    MODEL_ID = 'one_wave_amplitude_eq4'
    SETTINGS = ['sin_limit', 'temperature_dt_days', 'day_night', 'warmup_days']
    NOISE_KEYS = ['sigma_m', 'sigma_d']; WAVE_KEYS = ['eps_m_bar', 'eps_d_bar']
    PARAM_LABELS = {'sigma_m': 'σm, seasonal noise', 'eps_m_bar': 'ε̄m, seasonal wave size'}
    MINN_SCALE1 = 5.0
    ADDED = '2026-12-07 (docs/02); plug-in 2026-12-16'
    SOURCE = 'docs/02 Eq. 9-12; DECISIONS A6, A8, A9; 10 Dec meeting'

    def fit_seasonal(self, T, t, years, mask, c):
        return self.fit_one_wave(T, t, years, mask, c['sin_limit'])

    def fit_one_wave(self, T, t, years, mask, sin_limit):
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

    def smooth_curve(self, p, t):
        return p['T_m'] + p['eps_m_bar'] * np.sin(OMEGA * (t + p['phi_m']))

    def simulate_daily_mean(self, p, c, n_days, n_runs, seed):
        """Daily mean temperature T_m + seasonal part (the day-night part averages out over a day).
        docs/02 Eq. 12, daily Euler step, |sin| >= limit."""
        rng = np.random.default_rng(seed); W = c['warmup_days']
        t = np.arange(-W, n_days, dtype=float); out = np.zeros((n_days, n_runs))
        th = OMEGA * (t + p['phi_m']); s, cth = np.sin(th), np.cos(th); lim = c['sin_limit']; dt = c['temperature_dt_days']
        A = np.full(n_runs, p['eps_m_bar'] * s[0])
        for k in range(len(t)):
            if k >= W: out[k - W] = A
            ss = np.sign(s[k]) * max(abs(s[k]), lim) if s[k] != 0 else lim
            A = A + (p['r_m'] * p['eps_m_bar'] * s[k] - p['r_m'] * A + OMEGA * A * cth[k] / ss) * dt + p['sigma_m'] * np.sqrt(dt) * rng.standard_normal(n_runs)
        return p['T_m'] + out

    # hourly (S04, S05, S06, S09 family): docs/02 Eq. 12 at the hourly step, |sin| >= sin_limit (as in src/mosquito_combined_model.py)
    def _hourly_start(self, p, c, n, dt, st):
        W = c['warmup_days']
        st['Atemp'] = np.full(n, p['eps_m_bar'] * np.sin(OMEGA * (-W + p['phi_m']))); st['lim'] = c['sin_limit']

    def _hourly_seasonal(self, p, st, t, random_T):
        th = OMEGA * (t + p['phi_m']); s, cth = np.sin(th), np.cos(th); st['s'], st['cth'] = s, cth
        return p['T_m'] + st['Atemp'] if random_T else p['T_m'] + p['eps_m_bar'] * s

    def _hourly_seasonal_step(self, p, st, dt, sq, rng, n):
        s, cth, lim, Atemp = st['s'], st['cth'], st['lim'], st['Atemp']
        ss = np.where(abs(s) < lim, np.where(s >= 0, lim, -lim), s)
        st['Atemp'] = Atemp + (p['r_m'] * p['eps_m_bar'] * s - p['r_m'] * Atemp + OMEGA * Atemp * cth / ss) * dt + p['sigma_m'] * sq * rng.standard_normal(n)

    # torch hourly (S08 paths)
    def torch_T(self, p, aux, tt, y1, dn, torch):
        th = OMEGA * (tt + p['phi_m']); aux['s'], aux['cs'] = torch.sin(th), torch.cos(th)
        return p['T_m'] + y1 + dn

    def torch_y1_step(self, p, c, aux, y1, dt, sq, gen, n, torch):
        s, cs = aux['s'], aux['cs']
        lim = c['sin_limit']; ss = torch.where(s.abs() < lim, torch.where(s >= 0, torch.full_like(s, lim), torch.full_like(s, -lim)), s)
        return y1 + (p['r_m'] * p['eps_m_bar'] * s - p['r_m'] * y1 + OMEGA * y1 * cs / ss) * dt + p['sigma_m'] * sq * torch.randn(n, generator=gen)

    # linear form (S07): y1 = A
    def ak(self, p, lim, t, lib):
        th = OMEGA * (t + p['phi_m']); s, c = lib.sin(th), lib.cos(th)
        if lib is np:
            ss = np.where(np.abs(s) < lim, np.where(s >= 0, lim, -lim), s)
        else:
            ss = lib.where(s.abs() < lim, lib.where(s >= 0, lib.full_like(s, lim), lib.full_like(s, -lim)), s)
        return p['r_m'] * p['eps_m_bar'] * s, OMEGA * c / ss - p['r_m']

    def minn_sigma1(self, p): return p['sigma_m']
    def minn_phase(self, p): return p['phi_m']
    def minn_base(self, p, t): return p['T_m']

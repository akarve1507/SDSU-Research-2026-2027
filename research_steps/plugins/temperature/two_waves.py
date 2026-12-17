"""Temperature model `two_waves` (parallel track, DECISIONS P7): seasonal curve with 1 and 2 cycles per year
S(t) = T_m + eps_1 sin(omega (t + phi_1)) + eps_2 sin(2 omega (t + phi_2)) plus an OU random part X, dX = -r X dt + sigma dW.
Code moved unchanged on 16 Dec 2026 (DECISIONS P41) from: S02 fit_two_waves / seasonal_two_waves, S03 smooth_curve and
simulate_daily_mean (exact OU step), S03 exact band, S04 simulate (hourly exact OU step), S07 Track, S08 paths."""
import numpy as np
from plugins.registry import register
from plugins.temperature.base import TemperatureModel, OMEGA

@register('temperature', 'two_waves')
class TwoWaves(TemperatureModel):
    """Two-sine seasonal curve (1 and 2 cycles per year) + Ornstein-Uhlenbeck anomaly X (exact OU steps)."""
    MODEL_ID = 'two_waves_ou'
    SETTINGS = ['day_night', 'warmup_days']
    NOISE_KEYS = ['sigma', 'sigma_d']; WAVE_KEYS = ['eps_1', 'eps_2', 'eps_d_bar']
    PARAM_LABELS = {'sigma': 'σ, daily temperature noise (X)', 'eps_1': 'ε1, yearly wave size', 'eps_2': 'ε2, half-year wave size'}
    MINN_SCALE1 = 2.0
    ADDED = '2026-12-12 (DECISIONS P7); plug-in 2026-12-16'
    SOURCE = 'DECISIONS P7; notebooks/10_temperature_two_waves_trial, notebooks/11_two_waves_track'

    def fit_seasonal(self, T, t, years, mask, c):
        return self.fit_two_waves(T, t, mask)

    def fit_two_waves(self, T, t, mask):
        """Least squares on 1 and 2 cycles per year; AR(1) on X = T - S -> exact OU (r, sigma)."""
        tt = t[mask]
        X = np.column_stack([np.ones(mask.sum()), np.sin(OMEGA*tt), np.cos(OMEGA*tt), np.sin(2*OMEGA*tt), np.cos(2*OMEGA*tt)])
        b = np.linalg.lstsq(X, T[mask], rcond=None)[0]
        p = {'T_m': float(b[0]), 'eps_1': float(np.hypot(b[1], b[2])), 'phi_1': float((np.arctan2(b[2], b[1]) / OMEGA) % 365),
             'eps_2': float(np.hypot(b[3], b[4])), 'phi_2': float((np.arctan2(b[4], b[3]) / (2*OMEGA)) % (365/2))}
        Xa = T - self.smooth_curve(p, t); i = np.where(mask[:-1] & mask[1:])[0]
        rho = (Xa[i] @ Xa[i+1]) / (Xa[i] @ Xa[i]); res = Xa[i+1] - rho * Xa[i]
        p['r'] = float(-np.log(rho)); p['sigma'] = float(np.std(res, ddof=1) * np.sqrt(2 * p['r'] / (1 - rho**2)))
        return p

    def smooth_curve(self, p, t):
        return p['T_m'] + p['eps_1'] * np.sin(OMEGA * (t + p['phi_1'])) + p['eps_2'] * np.sin(2 * OMEGA * (t + p['phi_2']))

    def simulate_daily_mean(self, p, c, n_days, n_runs, seed):
        """Daily mean temperature: smooth curve + X, exact OU step for X (the day-night part averages out over a day)."""
        rng = np.random.default_rng(seed); W = c['warmup_days']
        t = np.arange(-W, n_days, dtype=float); out = np.zeros((n_days, n_runs))
        a = np.exp(-p['r']); sd = p['sigma'] * np.sqrt((1 - a**2) / (2 * p['r'])); X = np.zeros(n_runs)
        for k in range(len(t)):                                    # two waves: exact OU step for X
            if k >= W: out[k - W] = X
            X = a * X + sd * rng.standard_normal(n_runs)
        return self.smooth_curve(p, np.arange(n_days, dtype=float))[:, None] + out

    def exact_band_summary(self, p, p_tr, T, S, t, test, test_year):
        """S03: the exact 95% band of the OU model (normal, stationary sd sigma / sqrt(2 r))."""
        summary = {}
        half = 1.959964 * p['sigma'] / np.sqrt(2 * p['r']); half_t = 1.959964 * p_tr['sigma'] / np.sqrt(2 * p_tr['r'])
        summary['exact 95% band coverage, all days (%)'] = round(100 * float((np.abs(T - S) <= half).mean()), 2)
        summary[f'exact 95% band coverage on {test_year}, fitted without it (%)'] = round(100 * float((np.abs(T - self.smooth_curve(p_tr, t)) <= half_t)[test].mean()), 2)
        summary['exact band width (C)'] = round(2 * half, 3)
        return summary

    # hourly (S04, S05, S06, S09 family): exact OU step for X
    def _hourly_start(self, p, c, n, dt, st):
        st['X'] = np.zeros(n); st['a'] = np.exp(-p['r'] * dt); st['sd'] = p['sigma'] * np.sqrt((1 - st['a']**2) / (2 * p['r']))

    def _hourly_seasonal(self, p, st, t, random_T):
        return self.smooth_curve(p, t) + (st['X'] if random_T else 0.0)

    def _hourly_seasonal_step(self, p, st, dt, sq, rng, n):
        st['X'] = st['a'] * st['X'] + st['sd'] * rng.standard_normal(n)

    # torch hourly (S08 paths)
    def torch_setup(self, p, c, dt):
        a = np.exp(-p['r'] * dt); sd = p['sigma'] * np.sqrt((1 - a ** 2) / (2 * p['r']))
        return {'a': a, 'sd': sd}

    def torch_T(self, p, aux, tt, y1, dn, torch):
        return p['T_m'] + p['eps_1'] * torch.sin(OMEGA * (tt + p['phi_1'])) + p['eps_2'] * torch.sin(2 * OMEGA * (tt + p['phi_2'])) + y1 + dn

    def torch_y1_step(self, p, c, aux, y1, dt, sq, gen, n, torch):
        return aux['a'] * y1 + aux['sd'] * torch.randn(n, generator=gen)

    # linear form (S07): y1 = X
    def ak(self, p, lim, t, lib):
        return 0 * t, 0 * t - p['r']

    def minn_sigma1(self, p): return p['sigma']
    def minn_phase(self, p): return p['phi_1']
    def minn_base(self, p, t): return self.smooth_curve(p, t)

"""Temperature slot contract (DECISIONS P41).

A temperature plug-in is one model of the daily mean temperature (seasonal part + random part). The day-night part
(docs/02 Eq. 11: eps_d with mean reversion, wave sin(2 pi (t + phi_d))) is the same for every model and lives here.
Temperature equations stay in sin/cos form.

What every temperature plug-in must give (the output contract):
  fit_seasonal(T, t, years, mask, c) -> dict of fitted values (numbers), the model's own part
  fit(c, daily, mask)                -> fitted values + day-night values + 'temperature_model' (= MODEL_ID)   [done here]
  smooth_curve(p, t)                 -> smooth seasonal daily mean temperature (°C), same shape as t
  simulate_daily_mean(p, c, n_days, n_runs, seed) -> random daily mean temperature (°C), shape (n_days, n_runs)
  hourly model, used by the mosquito and dengue models (numpy):
      st = hourly_start(p, c, n, dt);  T = hourly_T(p, st, t, random_T);  hourly_step(p, st, dt, sq, rng, n, random_T, random_dn)
  hourly model for torch paths (S08):  aux = torch_setup(p, c, dt);  T = torch_T(p, aux, tt, y1, dn, torch);
      y1 = torch_y1_step(p, c, aux, y1, dt, sq, gen, n, torch)
  linear form for the MINN (S07):  dy1 = (a(t) + k(t) y1) dt + sigma dW:  ak(p, lim, t, lib), minn_sigma1(p), minn_phase(p),
      minn_base(p, t) (temperature = base + y1), MINN_SCALE1 (input scale of y1)
  NOISE_KEYS, WAVE_KEYS (values swept in S06), exact_band_summary(...) (extra S03 results, may be empty)
"""
from abc import ABC, abstractmethod
import numpy as np

OMEGA = 2 * np.pi / 365.0

class TemperatureModel(ABC):
    MODEL_ID = None               # value of `temperature_model` in the settings and in the fitted values
    REQUIRES = ['daily_data']     # for fitting (S02); simulation takes the fitted values directly
    PROVIDES = ['temperature_params', 'temperature_params_train']
    SETTINGS = ['day_night', 'warmup_days']
    NOISE_KEYS = []; WAVE_KEYS = []; PARAM_LABELS = {}
    MINN_SCALE1 = 1.0
    ADDED = ''; SOURCE = ''

    # ---- fitting ----
    @abstractmethod
    def fit_seasonal(self, T, t, years, mask, c): ...

    def fit_day_night(self, eps_obs, mask):
        """docs/02 Eq. 11 (same in both tracks)."""
        e = eps_obs; eps_d_bar = float(e[mask].mean()); i = np.where(mask[:-1] & mask[1:])[0]
        Y = e[i+1] - e[i]; X = eps_d_bar - e[i]
        r_d = float((X @ Y) / (X @ X)); sigma_d = float(np.std(Y - r_d * X, ddof=1))
        return {'eps_d_bar': eps_d_bar, 'r_d': r_d, 'sigma_d': sigma_d}

    def fit(self, c, daily, mask):
        import pandas as pd
        if self.MODEL_ID is not None and c['temperature_model'] != self.MODEL_ID:
            raise ValueError(f"settings: temperature_model is {c['temperature_model']!r} but the temperature plug-in {self.NAME!r} is {self.MODEL_ID!r}")
        T = daily['T_mean'].to_numpy(); t = np.arange(len(T), dtype=float)
        years = pd.to_datetime(daily['date']).dt.year.to_numpy()
        p = self.fit_seasonal(T, t, years, mask, c)
        p.update(self.fit_day_night(daily['eps_d_obs'].to_numpy(), mask)); p['phi_d'] = c['day_night']['phi_d']
        p['temperature_model'] = c['temperature_model']   # = MODEL_ID (checked above)
        return p

    # ---- smooth curve and daily simulation ----
    @abstractmethod
    def smooth_curve(self, p, t): ...

    @abstractmethod
    def simulate_daily_mean(self, p, c, n_days, n_runs, seed): ...

    def exact_band_summary(self, p, p_tr, T, S, t, test, test_year):
        return {}

    # ---- hourly model (numpy): seasonal part from the plug-in, day-night part here ----
    def hourly_start(self, p, c, n, dt):
        st = {'eps_d': np.full(n, p['eps_d_bar'])}
        self._hourly_start(p, c, n, dt, st); return st

    def hourly_T(self, p, st, t, random_T):
        dn = st['eps_d'] * np.sin(2 * np.pi * (t + p['phi_d']))
        seas = self._hourly_seasonal(p, st, t, random_T)
        return seas + dn

    def hourly_step(self, p, st, dt, sq, rng, n, random_T, random_dn):
        """One step of the random parts, after the mosquito/dengue random numbers of the same step (fixed order)."""
        if random_T: self._hourly_seasonal_step(p, st, dt, sq, rng, n)
        if random_dn:
            st['eps_d'] = st['eps_d'] + p['r_d'] * (p['eps_d_bar'] - st['eps_d']) * dt + p['sigma_d'] * sq * rng.standard_normal(n)

    @abstractmethod
    def _hourly_start(self, p, c, n, dt, st): ...
    @abstractmethod
    def _hourly_seasonal(self, p, st, t, random_T): ...
    @abstractmethod
    def _hourly_seasonal_step(self, p, st, dt, sq, rng, n): ...

    # ---- hourly model (torch paths, S08) ----
    def torch_dn(self, p, ed, tt, torch):
        return ed * torch.sin(2 * np.pi * (tt + p['phi_d']))

    def torch_ed_step(self, p, ed, dt, sq, gen, n, torch):
        return ed + p['r_d'] * (p['eps_d_bar'] - ed) * dt + p['sigma_d'] * sq * torch.randn(n, generator=gen)

    def torch_setup(self, p, c, dt):
        return {}
    @abstractmethod
    def torch_T(self, p, aux, tt, y1, dn, torch): ...
    @abstractmethod
    def torch_y1_step(self, p, c, aux, y1, dt, sq, gen, n, torch): ...

    # ---- linear form for the MINN (S07, S08) ----
    @abstractmethod
    def ak(self, p, lim, t, lib): ...
    @abstractmethod
    def minn_sigma1(self, p): ...
    @abstractmethod
    def minn_phase(self, p): ...
    @abstractmethod
    def minn_base(self, p, t): ...

def temperature_for(p, c=None):
    """The temperature plug-in for fitted values p: the one chosen in the settings (c['plugins']['temperature']) if given,
    otherwise the one whose MODEL_ID equals p['temperature_model'] (so old settings and saved manifests keep working)."""
    from plugins import registry
    name = ((c or {}).get('plugins') or {}).get('temperature') if isinstance(c, dict) else None
    if name:
        tm = registry.get('temperature', name)
        if 'temperature_model' in p and p['temperature_model'] != tm.MODEL_ID:
            raise ValueError(f"fitted values are for {p['temperature_model']!r} but the settings choose the temperature plug-in {name!r} ({tm.MODEL_ID!r})")
        return tm
    return registry.find_by('temperature', 'MODEL_ID', p['temperature_model'])

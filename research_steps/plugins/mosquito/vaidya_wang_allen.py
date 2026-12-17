"""Mosquito model `vaidya_wang_allen`: Vaidya-Wang A (aquatic) and M (adult females), linked hour by hour to the track's
temperature plug-in; random version with one sqrt(rate) dW term per event (Allen's method).
Rates, k, C, the noise terms and the step rules are copied unchanged from src/mosquito_combined_model.py (one_wave) and
src/two_waves_model.py (two_waves), via research_steps/S04_mosquito/step_code.py (moved here on 16 Dec 2026, DECISIONS P41).
`vaidya_wang_smooth` is the same model with all randomness switched off (as in the smooth comparison run of S04; not used by any step)."""
import numpy as np
from plugins.registry import register
from plugins.mosquito.base import MosquitoModel, N_DAYS
from plugins.temperature.base import temperature_for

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

def simulate(p, c, n_runs, seed, random_T=True, random_dn=True, random_mosq=True, n_days=N_DAYS):
    """Hourly coupled model. random_T: random part of the daily mean temperature (one_wave: A_temp of Eq. 12; two_waves: X);
    random_dn: random day-night amplitude eps_d; random_mosq: random mosquito events.
    Returns end-of-day A, end-of-day M and daily mean temperature, each (n_days, n_runs).
    For S05: "random temperature only" (docs/04 noise split) = random_T=True, random_dn=True, random_mosq=False.
    Random numbers in each hourly step, in this order: mosquito events (4 per run), then the temperature plug-in
    (its seasonal random part, then eps_d)."""
    m = c['mosquito']; k, C = m['k'], m['C']; dt = m['dt_hours'] / 24.0; W = c['warmup_days']
    per_day = int(round(1 / dt)); n_steps = int(round((W + n_days) / dt)); sq = np.sqrt(dt)
    rng = np.random.default_rng(seed)
    A = np.full(n_runs, C / 2.0); M = np.full(n_runs, C / 2.0)
    TM = temperature_for(p, c); st = TM.hourly_start(p, c, n_runs, dt)
    A_out = np.zeros((n_days, n_runs)); M_out = np.zeros((n_days, n_runs)); T_out = np.zeros((n_days, n_runs)); T_sum = np.zeros(n_runs)
    for n in range(n_steps):
        t = -W + n * dt
        T = TM.hourly_T(p, st, t, random_T)
        lam1 = k * delta(T) * np.maximum(1 - A / C, 0) * M; lam2 = theta(T) * A; lam3 = mu_a(T) * A; lam4 = mu_m(T) * M
        dA = (lam1 - lam2 - lam3) * dt; dM = (lam2 - lam4) * dt
        if random_mosq:
            dW = rng.standard_normal((4, n_runs)) * sq
            dA = dA + np.sqrt(lam1) * dW[0] - np.sqrt(lam2) * dW[1] - np.sqrt(lam3) * dW[2]
            dM = dM + np.sqrt(lam2) * dW[1] - np.sqrt(lam4) * dW[3]
        A = np.maximum(A + dA, 0.0); M = np.maximum(M + dM, 0.0)
        TM.hourly_step(p, st, dt, sq, rng, n_runs, random_T, random_dn)
        day = int(np.floor(t + 1e-9))
        if day >= 0:
            T_sum += T
            if (n + 1) % per_day == 0:
                A_out[day] = A; M_out[day] = M; T_out[day] = T_sum / per_day; T_sum[:] = 0
    return A_out, M_out, T_out

def torch_paths(torch, p, c, t0, Y0, X0, h, K, gen):
    """K random paths of the hourly equations from (t0, temperature state Y0 = (y1, eps_d), mosquito state X0 = (A, M)),
    in torch (S08); returns the end-of-day (A, M) for s = 1..h: shape (h, N, K, 2). Same equations, order and clipping as
    simulate(); the temperature part comes from the track's temperature plug-in (moved unchanged from S08 on 16 Dec 2026).
    Random numbers in each step, in this order: mosquito events (4 per path), y1, eps_d."""
    m = c['mosquito']; k, C = m['k'], m['C']; dt = m['dt_hours'] / 24.0; per_day = int(round(1 / dt)); sq = np.sqrt(dt)
    N = t0.shape[0]; t = t0.repeat_interleave(K); y1 = Y0[:, 0].repeat_interleave(K); ed = Y0[:, 1].repeat_interleave(K)
    A = X0[:, 0].repeat_interleave(K); M = X0[:, 1].repeat_interleave(K)
    TM = temperature_for(p, c)
    rate = lambda f, T: torch.as_tensor(f(T.numpy()))
    aux = TM.torch_setup(p, c, dt)
    out = []
    for n in range(h * per_day):
        tt = t + n * dt; dn = TM.torch_dn(p, ed, tt, torch)
        T = TM.torch_T(p, aux, tt, y1, dn, torch)
        lam1 = k * rate(delta, T) * torch.clamp(1 - A / C, min=0) * M; lam2 = rate(theta, T) * A
        lam3 = rate(mu_a, T) * A; lam4 = rate(mu_m, T) * M
        dW = torch.randn(4, len(t), generator=gen) * sq
        A = torch.clamp(A + (lam1 - lam2 - lam3) * dt + torch.sqrt(lam1) * dW[0] - torch.sqrt(lam2) * dW[1] - torch.sqrt(lam3) * dW[2], min=0)
        M = torch.clamp(M + (lam2 - lam4) * dt + torch.sqrt(lam2) * dW[1] - torch.sqrt(lam4) * dW[3], min=0)
        y1 = TM.torch_y1_step(p, c, aux, y1, dt, sq, gen, len(t), torch)
        ed = TM.torch_ed_step(p, ed, dt, sq, gen, len(t), torch)
        if (n + 1) % per_day == 0: out.append(torch.stack([A, M], 1).view(N, K, 2))
    return torch.stack(out, 0)

@register('mosquito', 'vaidya_wang_allen')
class VaidyaWangAllen(MosquitoModel):
    """Vaidya-Wang A and M, hourly steps, one sqrt(rate) dW per event (Allen); random temperature from the track plug-in."""
    ADDED = '2026-12-13 (S04); plug-in 2026-12-16'
    SOURCE = 'Vaidya and Wang; professor 10 Dec (C = 10,000 or more, DECISIONS G7); src/mosquito_combined_model.py'
    def delta(self, T): return delta(T)
    def theta(self, T): return theta(T)
    def mu_a(self, T): return mu_a(T)
    def mu_m(self, T): return mu_m(T)
    def simulate(self, p, c, n_runs, seed, random_T=True, random_dn=True, random_mosq=True, n_days=N_DAYS):
        return simulate(p, c, n_runs, seed, random_T, random_dn, random_mosq, n_days)
    def torch_paths(self, torch, p, c, t0, Y0, X0, h, K, gen):
        return torch_paths(torch, p, c, t0, Y0, X0, h, K, gen)

@register('mosquito', 'vaidya_wang_smooth')
class VaidyaWangSmooth(VaidyaWangAllen):
    """The same model with no randomness anywhere (smooth temperature with the mean day-night wave), as in the S04 smooth run."""
    ADDED = '2026-12-16 (plug-in only; not used by any step)'
    SOURCE = 'DECISIONS P41: the S04 smooth run as its own plug-in (S04 makes its smooth run by calling the chosen plug-in with the random flags off)'
    def simulate(self, p, c, n_runs, seed, random_T=False, random_dn=False, random_mosq=False, n_days=N_DAYS):
        return simulate(p, c, n_runs, seed, False, False, False, n_days)

"""
Two-wave temperature track (DECISIONS P7): an ALTERNATIVE to the current temperature model, kept side by side.
Nothing in the current model, notebooks 01-10 or docs 01-12 is changed by this file.

Temperature (daily mean), sin/cos form, no division by sin(theta):
    T(t) = T_m + eps_1*sin(theta_1) + eps_2*sin(theta_2) + X(t)
    theta_1 = (2*pi/365)*(t + phi_1),  theta_2 = (4*pi/365)*(t + phi_2)
    dX = -r*X dt + sigma dW                      (random part, pulls back to 0)
Hourly temperature adds the day-night wave exactly as in the current model (decision A10):
    B = eps_d*sin(2*pi*(t + phi_d)),  d eps_d = r_d*(eps_d_bar - eps_d) dt + sigma_d dW_d
Mosquito equations, rates, k, C and the noise terms (Allen's method) are copied unchanged from
src/mosquito_combined_model.py (cells M1-M2).
Trial and checks that led to this track: notebooks 09 and 10, notes/audit/.
"""
import numpy as np
import pandas as pd

OMEGA = 2 * np.pi / 365.0

# ---- Day-night part: same values as the current model (docs/02, section 3) ----
EPS_D_BAR, R_D, SIGMA_D, PHI_D = 3.858957, 0.277695, 0.883995, 0.625

# ---- Mosquito model: copied unchanged from src/mosquito_combined_model.py ----
k      = 0.5          # fraction of eggs that become female aquatic mosquitoes
C      = 10_000       # aquatic carrying capacity (working value)

def delta(T):         # oviposition (egg-laying) rate
    x = np.maximum(T - 0.0, 0.0)
    return 1e-6 + 9.531 * x**7.084 / (22.55**7.084 + x**7.084)

def theta(T):         # maturation rate, aquatic -> adult
    inside = (T >= 11.386) & (T <= 40.1461)
    return np.where(inside,
                    1e-6 + 8.044e-5 * T * (T - 11.386) * np.sqrt(np.clip(40.1461 - T, 0, None)),
                    1e-6)

def mu_a(T):          # aquatic death rate
    return 2.914 - 0.4986*T + 0.03099*T**2 - 0.0008236*T**3 + 7.975e-6*T**4

def mu_m(T):          # adult death rate
    return 0.1901 - 0.0134*T + 2.739e-4*T**2


def load_data(path):
    """Daily mean, max, min in deg C; t = 0 is 1 Jan 2022."""
    df = pd.read_excel(path)
    df['datetime'] = pd.to_datetime(df['datetime'])
    df = df.sort_values('datetime').reset_index(drop=True)
    T = ((df['temp'] - 32) * 5 / 9).to_numpy()
    T_max = ((df['tempmax'] - 32) * 5 / 9).to_numpy()
    T_min = ((df['tempmin'] - 32) * 5 / 9).to_numpy()
    return df['datetime'], T, T_max, T_min


def fit_two_waves(T_obs, mask=None):
    """Least squares on 1 and 2 cycles per year, then AR(1) on the daily anomaly -> exact OU (r, sigma)."""
    t = np.arange(len(T_obs), dtype=float)
    if mask is None:
        mask = np.ones(len(T_obs), bool)
    tt = t[mask]
    Xd = np.column_stack([np.ones(mask.sum()), np.sin(OMEGA*tt), np.cos(OMEGA*tt),
                          np.sin(2*OMEGA*tt), np.cos(2*OMEGA*tt)])
    b = np.linalg.lstsq(Xd, T_obs[mask], rcond=None)[0]
    P = dict(T_m=b[0],
             eps_1=np.hypot(b[1], b[2]), phi_1=(np.arctan2(b[2], b[1]) / OMEGA) % 365,
             eps_2=np.hypot(b[3], b[4]), phi_2=(np.arctan2(b[4], b[3]) / (2*OMEGA)) % (365/2))
    X = T_obs - seasonal(P, t)
    i = np.where(mask[:-1] & mask[1:])[0]
    phi = (X[i] @ X[i+1]) / (X[i] @ X[i])
    res = X[i+1] - phi * X[i]
    P['r'] = -np.log(phi)
    P['sigma'] = res.std(ddof=1) * np.sqrt(2 * P['r'] / (1 - phi**2))
    return P


def seasonal(P, t):
    """Smooth seasonal curve (two waves, sin form)."""
    return (P['T_m'] + P['eps_1'] * np.sin(OMEGA * (t + P['phi_1']))
            + P['eps_2'] * np.sin(2 * OMEGA * (t + P['phi_2'])))


def simulate_daily(P, n_days, n_runs, seed, warmup=365):
    """Daily mean temperature, exact OU step for X; returns (n_days, n_runs)."""
    rng = np.random.default_rng(seed)
    a = np.exp(-P['r']); sd = P['sigma'] * np.sqrt((1 - a**2) / (2 * P['r']))
    X = np.zeros(n_runs); out = np.zeros((n_days, n_runs))
    for kk in range(warmup + n_days):
        if kk >= warmup:
            out[kk - warmup] = X
        X = a * X + sd * rng.standard_normal(n_runs)
    return seasonal(P, np.arange(n_days, dtype=float))[:, None] + out


def simulate_mosquito(P, n_days, random_T=True, random_dn=True, random_mosq=True, n_runs=200, seed=1,
                      C_val=C, dt=1/24, warmup=365, A0=None, M0=None, T_hourly_override=None):
    """
    Hourly coupled temperature + mosquito model. Returns daily (end-of-day) A_aq and M_s, shape (n_days, n_runs).
    random_T: random part X of the daily temperature; random_dn: random day-night amplitude eps_d;
    random_mosq: random mosquito events. All False = smooth (deterministic) run.
    T_hourly_override: function t -> temperature (array of n_runs or scalar) used instead of the model
    for t >= 0 (warm-up year still uses the smooth two-wave curve); used for the real-temperature run.
    """
    rng = np.random.default_rng(seed)
    A0 = C_val / 2 if A0 is None else A0
    M0 = C_val / 2 if M0 is None else M0
    A_aq = np.full(n_runs, float(A0)); M_s = np.full(n_runs, float(M0))
    X = np.zeros(n_runs); eps_d = np.full(n_runs, EPS_D_BAR)
    a = np.exp(-P['r'] * dt); sd = P['sigma'] * np.sqrt((1 - a**2) / (2 * P['r']))
    n_steps = int(round((warmup + n_days) / dt)); per_day = int(round(1 / dt))
    A_out = np.zeros((n_days, n_runs)); M_out = np.zeros((n_days, n_runs))
    for n in range(n_steps):
        t = -warmup + n * dt
        if T_hourly_override is not None and t >= 0:
            T = T_hourly_override(t) * np.ones(n_runs)
        else:
            T = seasonal(P, t) + X + eps_d * np.sin(2 * np.pi * (t + PHI_D))
        lam1 = k * delta(T) * np.maximum(1 - A_aq / C_val, 0) * M_s
        lam2 = theta(T) * A_aq; lam3 = mu_a(T) * A_aq; lam4 = mu_m(T) * M_s
        if random_mosq:
            dW = rng.standard_normal((4, n_runs)) * np.sqrt(dt)
        else:
            dW = np.zeros((4, n_runs))
        A_aq = np.maximum(A_aq + (lam1 - lam2 - lam3) * dt + np.sqrt(lam1) * dW[0]
                          - np.sqrt(lam2) * dW[1] - np.sqrt(lam3) * dW[2], 0)
        M_s = np.maximum(M_s + (lam2 - lam4) * dt + np.sqrt(lam2) * dW[1] - np.sqrt(lam4) * dW[3], 0)
        if random_T:
            X = a * X + sd * rng.standard_normal(n_runs)
        if random_dn:
            eps_d = eps_d + R_D * (EPS_D_BAR - eps_d) * dt + SIGMA_D * np.sqrt(dt) * rng.standard_normal(n_runs)
        if t >= 0 and (n + 1) % per_day == 0:
            day = int(round(t + dt)) - 1
            if 0 <= day < n_days:
                A_out[day] = A_aq; M_out[day] = M_s
    return A_out, M_out

"""Combined temperature + mosquito model (deterministic + 200 stochastic runs).
Same code as notebooks/03_mosquito_combined/Mosquito_temperature_model.ipynb.
"""
# =====================================================================
# CELL M1: Settings, parameters and the four mosquito rate formulas
# =====================================================================
import time
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# ---- Temperature model parameters (fitted from the Dhaka data) ----
T_m           = 27.114659
epsilon_m_bar = 4.541995
phi_m         = 268.3952
r_m           = 0.111365
sigma_m       = 1.037413
epsilon_d_bar = 3.858957
phi_d         = 0.625
r_d           = 0.277695
sigma_d       = 0.883995
tau_m, tau_d  = 365.0, 1.0
omega_m, omega_d = 2 * np.pi / tau_m, 2 * np.pi / tau_d

# ---- Mosquito model parameters (Vaidya and Wang, Table in Section 4) ----
k      = 0.5          # fraction of eggs that become female aquatic mosquitoes
C      = 10_000       # aquatic carrying capacity (working value, to confirm with professor)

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

# ---- Time grid: hourly steps, 1 warm-up year (2021) + 2022-2024 ----
dt        = 1 / 24                      # 1 hour, in days
WARMUP    = 365                         # days of warm-up before 1 Jan 2022
N_DAYS    = 1096                        # 1 Jan 2022 - 31 Dec 2024
t_start   = -WARMUP                     # t = 0 is 1 Jan 2022
n_steps   = int(round((WARMUP + N_DAYS) / dt))
dates     = pd.date_range('2022-01-01', periods=N_DAYS, freq='D')
print(f"Hourly steps: {n_steps}  (warm-up {WARMUP} days + {N_DAYS} days)")


# =====================================================================
# CELL M2: Simulate the combined temperature + mosquito model
#   Temperature:  T = T_m + A_temp + eps_d * sin(theta_d)
#   Mosquitoes:   A_aq (aquatic), M_s (adult females), N_M = M_s
#   stochastic_temp = False -> smooth (deterministic) temperature
#   stochastic_mosq = False -> deterministic mosquito equations
# =====================================================================
def simulate(n_runs=1, stochastic_temp=False, stochastic_mosq=False, seed=0,
             A0=C/2, M0=C/2):
    rng = np.random.default_rng(seed)
    # temperature state
    th_m0 = omega_m * (t_start + phi_m)
    A_temp = np.full(n_runs, epsilon_m_bar * np.sin(th_m0))
    eps_d  = np.full(n_runs, epsilon_d_bar)
    # mosquito state
    A_aq = np.full(n_runs, float(A0))
    M_s  = np.full(n_runs, float(M0))

    out_T  = np.zeros((N_DAYS, n_runs))     # daily mean temperature
    out_A  = np.zeros((N_DAYS, n_runs))     # aquatic, end of each day
    out_M  = np.zeros((N_DAYS, n_runs))     # adults, end of each day
    T_sum  = np.zeros(n_runs)
    sq     = np.sqrt(dt)

    for n in range(n_steps):
        t = t_start + n * dt
        th_m = omega_m * (t + phi_m)
        s, c = np.sin(th_m), np.cos(th_m)
        th_d = omega_d * (t + phi_d)

        # ---- temperature at this hour ----
        if stochastic_temp:
            T = T_m + A_temp + eps_d * np.sin(th_d)
        else:
            T = np.full(n_runs, T_m + epsilon_m_bar * s + epsilon_d_bar * np.sin(th_d))

        # ---- the four rates and the four event rates ----
        lam1 = k * delta(T) * np.maximum(1 - A_aq / C, 0) * M_s   # new aquatic (eggs)
        lam2 = theta(T) * A_aq                                    # aquatic -> adult
        lam3 = mu_a(T) * A_aq                                     # aquatic death
        lam4 = mu_m(T) * M_s                                      # adult death

        # ---- mosquito step (Euler / Euler-Maruyama) ----
        dA = (lam1 - lam2 - lam3) * dt
        dM = (lam2 - lam4) * dt
        if stochastic_mosq:
            dW = rng.standard_normal((4, n_runs)) * sq
            dA += np.sqrt(lam1) * dW[0] - np.sqrt(lam2) * dW[1] - np.sqrt(lam3) * dW[2]
            dM += np.sqrt(lam2) * dW[1] - np.sqrt(lam4) * dW[3]
        A_aq = np.maximum(A_aq + dA, 0.0)
        M_s  = np.maximum(M_s + dM, 0.0)

        # ---- temperature step (only for stochastic temperature) ----
        if stochastic_temp:
            s_safe = np.where(abs(s) < 0.1, np.where(s >= 0, 0.1, -0.1), s)
            A_temp = A_temp + (r_m * epsilon_m_bar * s - r_m * A_temp
                               + omega_m * A_temp * c / s_safe) * dt \
                            + sigma_m * sq * rng.standard_normal(n_runs)
            eps_d = eps_d + r_d * (epsilon_d_bar - eps_d) * dt \
                          + sigma_d * sq * rng.standard_normal(n_runs)

        # ---- save daily values (after the warm-up year) ----
        day = int(np.floor(t + 1e-9))
        if day >= 0:
            T_sum += T
            if (n + 1) % 24 == 0:
                out_T[day] = T_sum / 24
                out_A[day] = A_aq
                out_M[day] = M_s
                T_sum[:] = 0
    return out_T, out_A, out_M


# =====================================================================
# CELL M3: Run the model
#   (1) deterministic: smooth temperature + deterministic mosquito equations
#   (2) stochastic:    stochastic temperature + stochastic mosquito equations, 200 runs
# =====================================================================
t0 = time.time()
T_det, A_det, M_det = simulate(n_runs=1, stochastic_temp=False, stochastic_mosq=False)
print(f"Deterministic run done in {time.time() - t0:.1f} s")

N_RUNS = 200
t0 = time.time()
T_sto, A_sto, M_sto = simulate(n_runs=N_RUNS, stochastic_temp=True, stochastic_mosq=True, seed=1)
print(f"{N_RUNS} stochastic runs done in {time.time() - t0:.1f} s")

summary = pd.DataFrame({
    '': ['Aquatic A_aq', 'Adult females M_s'],
    'Deterministic: mean': [A_det.mean(), M_det.mean()],
    'Deterministic: min':  [A_det.min(),  M_det.min()],
    'Deterministic: max':  [A_det.max(),  M_det.max()],
    'Stochastic (200 runs): mean': [A_sto.mean(), M_sto.mean()],
}).round(0)
print(summary.to_string(index=False))


# =====================================================================
# CELL M4: Plots
# =====================================================================
def fmt(ax):
    ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 7]))
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
    ax.grid(alpha=0.3)

# --- Plot 1: deterministic mosquito population with the temperature that drives it
fig, ax = plt.subplots(3, 1, figsize=(14, 10), sharex=True)
ax[0].plot(dates, T_det[:, 0], color='#898781')
ax[0].set_ylabel('Temperature (°C)'); ax[0].set_title('Deterministic temperature (daily mean)')
ax[1].plot(dates, A_det[:, 0], color='#2a78d6')
ax[1].set_ylabel('Aquatic mosquitoes'); ax[1].set_title('Aquatic mosquitoes A(t), deterministic')
ax[2].plot(dates, M_det[:, 0], color='#eb6834')
ax[2].set_ylabel('Adult female mosquitoes'); ax[2].set_title('Adult female mosquitoes M_s(t), deterministic')
for a in ax: fmt(a)
plt.tight_layout(); plt.show()

# --- Plot 2: deterministic vs 3 stochastic runs
fig, ax = plt.subplots(2, 1, figsize=(14, 8), sharex=True)
colors = ['#1baf7a', '#9b59b6', '#e0a800']
for j, col in enumerate(colors):
    ax[0].plot(dates, A_sto[:, j], color=col, linewidth=0.9, label=f'Stochastic run {j+1}')
    ax[1].plot(dates, M_sto[:, j], color=col, linewidth=0.9, label=f'Stochastic run {j+1}')
ax[0].plot(dates, A_det[:, 0], color='black', linestyle='--', linewidth=1.5, label='Deterministic')
ax[1].plot(dates, M_det[:, 0], color='black', linestyle='--', linewidth=1.5, label='Deterministic')
ax[0].set_ylabel('Aquatic mosquitoes'); ax[0].set_title('Aquatic mosquitoes: deterministic vs stochastic runs')
ax[1].set_ylabel('Adult female mosquitoes'); ax[1].set_title('Adult female mosquitoes: deterministic vs stochastic runs')
for a in ax: fmt(a); a.legend(fontsize=8, loc='lower right')
plt.tight_layout(); plt.show()

# --- Plot 3: 95 / 90 / 85 % bands from 200 runs
fig, ax = plt.subplots(2, 1, figsize=(14, 8), sharex=True)
for a, X, Xd, name in [(ax[0], A_sto, A_det, 'Aquatic mosquitoes'),
                       (ax[1], M_sto, M_det, 'Adult female mosquitoes')]:
    for lo, hi, al, lab in [(2.5, 97.5, 0.20, '95% band'), (5, 95, 0.30, '90% band'), (7.5, 92.5, 0.45, '85% band')]:
        a.fill_between(dates, np.percentile(X, lo, 1), np.percentile(X, hi, 1),
                       color='#2a78d6', alpha=al, linewidth=0, label=lab)
    a.plot(dates, np.median(X, 1), color='#2a78d6', linewidth=1.2, label='Median of 200 runs')
    a.plot(dates, Xd[:, 0], color='black', linestyle='--', linewidth=1.3, label='Deterministic')
    a.set_ylabel(name); a.set_title(f'{name}: 200 stochastic runs'); fmt(a)
    a.legend(fontsize=8, loc='lower right', ncol=2)
plt.tight_layout(); plt.show()

"""MMNN prediction for the mosquito population (combined temperature + mosquito model).
Same code as notebooks/04_mmnn_mosquito/MMNN_mosquito.ipynb, as one Python file.
Run from the repo root:  python src/mmnn_mosquito.py
"""
DATA_PATH = "data/dhaka_weather_dengue_2022_2024.xlsx"

# =====================================================================
# STEP 1: Settings and parameters
# =====================================================================
import time
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import torch
import torch.nn as nn

torch.set_default_dtype(torch.float64)

# ---- Temperature model (fitted Dhaka values) ----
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

# ---- Mosquito model (Vaidya and Wang, Section 4 of the paper) ----
k = 0.5
C = 10_000            # carrying capacity: working value (to confirm with the professor)
SCALE = 1000.0        # inside the network, mosquito numbers are in thousands

# ---- Prediction and training settings (same as the temperature MMNN) ----
HORIZONS = [1, 7]
N_RUNS   = 5
ITERS    = 3000
BATCH    = 256
LR       = 1e-2

# The four temperature-dependent rates (work for numpy arrays and torch tensors)
def delta(T):
    x = T.clamp(min=0.0) if torch.is_tensor(T) else np.maximum(T, 0.0)
    return 1e-6 + 9.531 * x**7.084 / (22.55**7.084 + x**7.084)

def theta(T):
    if torch.is_tensor(T):
        inside = (T >= 11.386) & (T <= 40.1461)
        val = 1e-6 + 8.044e-5 * T * (T - 11.386) * torch.sqrt((40.1461 - T).clamp(min=0.0))
        return torch.where(inside, val, torch.full_like(T, 1e-6))
    inside = (T >= 11.386) & (T <= 40.1461)
    return np.where(inside, 1e-6 + 8.044e-5 * T * (T - 11.386) * np.sqrt(np.clip(40.1461 - T, 0, None)), 1e-6)

def mu_a(T): return 2.914 - 0.4986*T + 0.03099*T**2 - 0.0008236*T**3 + 7.975e-6*T**4
def mu_m(T): return 0.1901 - 0.0134*T + 2.739e-4*T**2


# =====================================================================
# STEP 2: Upload the Dhaka data (actual temperature)
# =====================================================================
def load_data(path):
    df = pd.read_excel(path)
    df['datetime'] = pd.to_datetime(df['datetime'])
    return df.sort_values('datetime').reset_index(drop=True)

# (in Colab this is replaced by files.upload())
df = load_data(DATA_PATH)
T_obs   = ((df['temp']    - 32) * 5 / 9).to_numpy()
T_max   = ((df['tempmax'] - 32) * 5 / 9).to_numpy()
T_min   = ((df['tempmin'] - 32) * 5 / 9).to_numpy()
dates   = df['datetime']
n_days  = len(T_obs)
A_obs   = T_obs - T_m                 # observed seasonal part
eps_obs = (T_max - T_min) / 2         # observed day-night amplitude
print(f"Loaded {n_days} days, from {dates.iloc[0].date()} to {dates.iloc[-1].date()}")


# =====================================================================
# STEP 3: Mosquitoes driven by the ACTUAL Dhaka temperature
#   Hourly temperature from the data: T = T_obs(day) + eps_obs(day) * sin(theta_d)
#   Deterministic mosquito equations, hourly steps, 1 warm-up year.
#   This gives the mosquito numbers at the start of every day, which are
#   the starting points for the predictions (like the real temperature days).
# =====================================================================
def mosquitoes_from_temperature(actual=True, A0=C/2, M0=C/2, warmup=365):
    dt = 1 / 24
    A_aq, M_s = A0, M0
    A_start = np.zeros(n_days); M_start = np.zeros(n_days)
    for n in range(int((warmup + n_days) / dt)):
        t = -warmup + n * dt
        day = int(np.floor(t + 1e-9))
        if day < 0 or not actual:   # warm-up year (or smooth temperature)
            T = T_m + epsilon_m_bar * np.sin(omega_m * (t + phi_m)) + epsilon_d_bar * np.sin(omega_d * (t + phi_d))
        else:                       # actual Dhaka temperature
            T = T_obs[day] + eps_obs[day] * np.sin(omega_d * (t + phi_d))
        if day >= 0 and abs(t - day) < 1e-9:
            A_start[day], M_start[day] = A_aq, M_s
        lam1 = k * delta(T) * max(1 - A_aq / C, 0) * M_s
        lam2, lam3, lam4 = theta(T) * A_aq, mu_a(T) * A_aq, mu_m(T) * M_s
        A_aq = max(A_aq + (lam1 - lam2 - lam3) * dt, 0.0)
        M_s  = max(M_s + (lam2 - lam4) * dt, 0.0)
    return A_start, M_start

t = time.time()
A_aq_obs, M_s_obs = mosquitoes_from_temperature(actual=True)    # driven by actual temperature
A_aq_det, M_s_det = mosquitoes_from_temperature(actual=False)   # driven by the smooth average curve
print(f"Mosquitoes driven by actual temperature: done in {time.time() - t:.1f} s")
print(f"Adult females: min {M_s_obs.min():.0f}, mean {M_s_obs.mean():.0f}, max {M_s_obs.max():.0f}")

# Starting state on every day: X = (A_temp, eps_d, A_aq, M_s)
X_start = np.stack([A_obs, eps_obs, A_aq_obs, M_s_obs], 1)


# =====================================================================
# STEP 4: The combined stochastic model (temperature + mosquitoes)
#   State X = (A_temp, eps_d, A_aq, M_s);  6 independent Wiener processes:
#   W_m, W_d for temperature, W_1..W_4 for the 4 mosquito events (Allen).
# =====================================================================
D_STATE, D_W = 4, 6
TARGET_NAMES = ['Adult females M_s', 'Aquatic A_aq']
K = 2

def temperature(t, X):
    return T_m + X[:, 0] + X[:, 1] * torch.sin(omega_d * (t + phi_d))

def step(t, X, dW, dt):
    """One Euler-Maruyama step of the combined model. Returns new X and G*dW parts."""
    A_t, e, A_aq, M_s = X[:, 0], X[:, 1], X[:, 2], X[:, 3]
    th = omega_m * (t + phi_m)
    s, c = torch.sin(th), torch.cos(th)
    sign = torch.where(s >= 0, torch.ones_like(s), -torch.ones_like(s))
    s_safe = torch.where(s.abs() < 0.1, 0.1 * sign, s)
    T = temperature(t, X)
    lam1 = k * delta(T) * (1 - A_aq / C).clamp(min=0.0) * M_s
    lam2, lam3, lam4 = theta(T) * A_aq, mu_a(T) * A_aq, mu_m(T) * M_s
    sq = lambda v: torch.sqrt(v.clamp(min=0.0))
    new = torch.stack([
        A_t + (r_m * epsilon_m_bar * s - r_m * A_t + omega_m * A_t * c / s_safe) * dt + sigma_m * dW[:, 0],
        e + r_d * (epsilon_d_bar - e) * dt + sigma_d * dW[:, 1],
        (A_aq + (lam1 - lam2 - lam3) * dt + sq(lam1) * dW[:, 2] - sq(lam2) * dW[:, 3] - sq(lam3) * dW[:, 4]).clamp(min=0.0),
        (M_s + (lam2 - lam4) * dt + sq(lam2) * dW[:, 3] - sq(lam4) * dW[:, 5]).clamp(min=0.0),
    ], 1)
    return new

def simulate(t0, X0, N, dt, gen):
    M = X0.shape[0]
    X = torch.zeros(N + 1, M, D_STATE); X[0] = X0
    dW = torch.randn(N, M, D_W, generator=gen) * np.sqrt(dt)
    for n in range(N):
        X[n + 1] = step(t0 + n * dt, X[n], dW[n], dt)
    return X, dW

def targets(X_end):
    """What we predict: adult females and aquatic mosquitoes (in thousands) at the end."""
    return torch.stack([X_end[:, 3], X_end[:, 2]], 1) / SCALE

def features(t, X):
    """Network inputs: temperature state, seasonal phase, mosquito numbers (scaled)."""
    th = omega_m * (t + phi_m)
    return torch.stack([X[:, 0] / 5.0, (X[:, 1] - epsilon_d_bar) / 1.3,
                        torch.sin(th), torch.cos(th),
                        X[:, 2] / C, X[:, 3] / (4 * C)], 1)


# =====================================================================
# STEP 5: Prediction from the stochastic equations (Monte Carlo)
# =====================================================================
def monte_carlo_prediction(h, M_per_day=2000, seed=11):
    N = 24 * h if h <= 2 else 4 * h
    dt = h / N
    gen = torch.Generator().manual_seed(seed)
    starts = np.arange(n_days - h)
    out = np.zeros((len(starts), K))
    for chunk in np.array_split(starts, 40):
        t0 = torch.tensor(np.repeat(chunk, M_per_day), dtype=torch.float64)
        X0 = torch.tensor(np.repeat(X_start[chunk], M_per_day, axis=0))
        X, _ = simulate(t0, X0, N, dt, gen)
        out[chunk] = targets(X[-1]).reshape(len(chunk), M_per_day, K).mean(1).numpy()
    return out


# =====================================================================
# STEP 6: The MMNN (same design as for temperature)
# =====================================================================
D_IN = 6
H    = D_IN + 10

def block(d_out, final_bn=True):
    layers = [nn.BatchNorm1d(D_IN),
              nn.Linear(D_IN, H, bias=False), nn.BatchNorm1d(H), nn.ReLU(),
              nn.Linear(H, H, bias=False), nn.BatchNorm1d(H), nn.ReLU()]
    if final_bn:
        layers += [nn.Linear(H, d_out, bias=False), nn.BatchNorm1d(d_out)]
    else:
        layers += [nn.Linear(H, d_out)]
    return nn.Sequential(*layers)

class MMNN(nn.Module):
    def __init__(self, N):
        super().__init__()
        self.N = N
        self.u0 = block(K, final_bn=False)                       # learns the CHANGE over h days
        with torch.no_grad():
            self.u0[-1].bias.zero_()
            self.u0[-1].weight.mul_(0.1)
        self.z_nets = nn.ModuleList([block(K * D_W) for _ in range(N)])

    def start_value(self, t0, X0):
        # prediction = today's mosquito numbers + change learned by the network
        return targets(X0) + self.u0(features(t0, X0))

    def forward(self, t0, X, dW, dt):
        Y = self.start_value(t0, X[0])
        for n in range(self.N):
            Z = self.z_nets[n](features(t0 + n * dt, X[n])).view(-1, K, D_W)
            Y = Y + torch.einsum('mkd,md->mk', Z, dW[n])         # MMNN step: Y_{n+1} = Y_n + Z_n dW_n
        return Y

    def predict(self, t0, X0):
        self.eval()
        with torch.no_grad():
            return self.start_value(t0, X0).numpy()


# =====================================================================
# STEP 7: Train the networks (and track the error during training)
# =====================================================================
EVAL_EVERY = 100

def rel_err_all(pred, ref):
    return 100 * np.mean(np.abs(pred - ref) / np.abs(ref))

def train_one(h, seed, iters=None, verbose=True):
    iters = iters or ITERS
    N = 24 * h if h <= 2 else 4 * h
    dt = h / N
    torch.manual_seed(seed)
    gen = torch.Generator().manual_seed(1000 + seed)
    rng = np.random.default_rng(seed)
    starts = np.arange(n_days - h)
    t_all = torch.tensor(starts, dtype=torch.float64)
    X0_all = torch.tensor(X_start[starts])

    model = MMNN(N)
    opt = torch.optim.Adam(model.parameters(), lr=LR)
    sched = torch.optim.lr_scheduler.MultiStepLR(opt, milestones=[int(0.6 * iters)], gamma=0.1)

    loss_hist, err_steps, err_hist = [], [], []
    model.train()
    for it in range(iters):
        idx = rng.integers(0, len(starts), BATCH)
        t0 = torch.tensor(starts[idx], dtype=torch.float64)
        X0 = torch.tensor(X_start[idx])
        X, dW = simulate(t0, X0, N, dt, gen)
        loss = torch.mean((model(t0, X, dW, dt) - targets(X[-1])) ** 2)
        opt.zero_grad(); loss.backward(); opt.step(); sched.step()
        loss_hist.append(loss.item())
        if it % EVAL_EVERY == 0 or it == iters - 1:
            pred = model.predict(t_all, X0_all); model.train()
            err_steps.append(it); err_hist.append(rel_err_all(pred, MC[h]))
        if verbose and it % 1000 == 0:
            print(f"      iter {it:5d}   loss {loss.item():.5f}   relative error {err_hist[-1]:.3f}%")
    return model.predict(t_all, X0_all), np.array(loss_hist), np.array(err_steps), np.array(err_hist)


# =====================================================================
# STEP 7B: Run the training (5 runs for 1 day and for 7 days)
# =====================================================================
MC = {}
for h in HORIZONS:
    t = time.time()
    MC[h] = monte_carlo_prediction(h)
    print(f"Monte Carlo prediction, {h} day(s) ahead: done in {time.time() - t:.1f} s")

NN_pred, NN_loss, NN_time, NN_err, ERR_STEPS = {}, {}, {}, {}, None
for h in HORIZONS:
    preds, losses, times, errs = [], [], [], []
    for seed in range(N_RUNS):
        print(f"Horizon {h} day(s), run {seed + 1}/{N_RUNS}")
        t = time.time()
        p, l, steps, e = train_one(h, seed)
        times.append(time.time() - t); preds.append(p); losses.append(l); errs.append(e)
    NN_pred[h] = np.array(preds); NN_loss[h] = np.array(losses)
    NN_time[h] = np.mean(times);  NN_err[h]  = np.array(errs); ERR_STEPS = steps


# =====================================================================
# STEP 8: Error tables
#   Table 1: MMNN prediction vs stochastic equations (Monte Carlo)
#   Table 2: every method vs the mosquitoes driven by the actual temperature
# =====================================================================
def rmse(a, b):     return np.sqrt(np.mean((a - b) ** 2))
def rel_err(a, b):  return 100 * np.mean(np.abs(a - b) / np.abs(b))

rows1 = []
for h in HORIZONS:
    for j, name in enumerate(TARGET_NAMES):
        errs = [rel_err(NN_pred[h][r][:, j], MC[h][:, j]) for r in range(N_RUNS)]
        rows1.append({'Horizon (days)': h, 'Quantity': name,
                      'Relative error, mean (%)': round(np.mean(errs), 4),
                      'Relative error, SD (%)': round(np.std(errs), 4),
                      'Runtime per run (s)': round(NN_time[h], 1)})
table1 = pd.DataFrame(rows1)
print("TABLE 1. MMNN prediction vs stochastic equations (Monte Carlo)")
print(table1.to_string(index=False))

ref_all = np.stack([M_s_obs, A_aq_obs], 1) / SCALE        # driven by actual temperature
det_all = np.stack([M_s_det, A_aq_det], 1) / SCALE        # driven by the smooth average curve
rows2 = []
for h in HORIZONS:
    starts = np.arange(n_days - h)
    ref = ref_all[starts + h]
    nn_mean = NN_pred[h].mean(0)
    for j, name in enumerate(TARGET_NAMES):
        for method, pred in [('Deterministic (smooth temperature)', det_all[starts + h, j]),
                             ('Stochastic equations (Monte Carlo)', MC[h][:, j]),
                             ('MMNN prediction', nn_mean[:, j])]:
            rows2.append({'Horizon (days)': h, 'Quantity': name, 'Method': method,
                          'RMSE (mosquitoes)': round(SCALE * rmse(pred, ref[:, j]), 1),
                          'Relative error (%)': round(rel_err(pred, ref[:, j]), 3)})
table2 = pd.DataFrame(rows2)
pd.set_option('display.width', 220)
print("\nTABLE 2. Error against the mosquitoes driven by the actual Dhaka temperature")
print(table2.to_string(index=False))


# =====================================================================
# STEP 9: Plots (time series, scatter, error during training)
# =====================================================================
import matplotlib.dates as mdates
def fmt(a):
    a.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 7]))
    a.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y')); a.grid(alpha=0.3)

fig, ax = plt.subplots(len(HORIZONS), 1, figsize=(16, 5 * len(HORIZONS)))
for a, h in zip(np.atleast_1d(ax), HORIZONS):
    starts = np.arange(n_days - h); d = dates.iloc[starts + h]
    a.plot(d, SCALE * ref_all[starts + h, 0], color='#898781', linewidth=1.2, label='Driven by actual temperature')
    a.plot(d, SCALE * MC[h][:, 0], color='#2a78d6', linewidth=1.0, label='Stochastic equations (Monte Carlo)')
    a.plot(d, SCALE * NN_pred[h].mean(0)[:, 0], color='#eb6834', linewidth=1.0, linestyle='--', label='MMNN prediction')
    a.set_title(f'Adult female mosquitoes predicted {h} day(s) ahead')
    a.set_ylabel('Adult female mosquitoes'); fmt(a); a.legend(loc='lower right', fontsize=9)
plt.tight_layout(); plt.show()

fig, ax = plt.subplots(1, len(HORIZONS), figsize=(7 * len(HORIZONS), 6))
for a, h in zip(np.atleast_1d(ax), HORIZONS):
    x, y = SCALE * MC[h][:, 0], SCALE * NN_pred[h].mean(0)[:, 0]
    a.scatter(x, y, s=6, color='#2a78d6', alpha=0.6)
    a.plot([x.min(), x.max()], [x.min(), x.max()], color='#0b0b0b', linestyle='--', linewidth=1, label='Perfect agreement')
    a.set_title(f'{h} day(s) ahead: MMNN vs stochastic equations (adults)')
    a.set_xlabel('Stochastic equations, Monte Carlo'); a.set_ylabel('MMNN prediction')
    a.grid(alpha=0.3); a.legend()
plt.tight_layout(); plt.show()

fig, ax = plt.subplots(1, len(HORIZONS), figsize=(7 * len(HORIZONS), 5))
for a, h in zip(np.atleast_1d(ax), HORIZONS):
    m, sd = NN_err[h].mean(0), NN_err[h].std(0)
    a.semilogy(ERR_STEPS, m, color='#2a78d6', linewidth=1.5, label=f'Mean of {N_RUNS} runs')
    a.fill_between(ERR_STEPS, np.maximum(m - sd, 1e-6), m + sd, color='#2a78d6', alpha=0.25, linewidth=0, label='Mean ± SD')
    a.set_title(f'{h} day(s) ahead: final error {m[-1]:.3f}% ± {sd[-1]:.3f}%')
    a.set_xlabel('Iteration step'); a.set_ylabel('Relative error vs stochastic equations (%)')
    a.grid(alpha=0.3, which='both'); a.legend()
plt.tight_layout(); plt.show()


# =====================================================================
# STEP 10: Error regression line (perfect: slope 0, intercept 0) and t-test
#   x = stochastic value (Monte Carlo), y = MMNN prediction (adult females)
# =====================================================================
from scipy import stats

fig, ax = plt.subplots(1, len(HORIZONS), figsize=(7 * len(HORIZONS), 6))
reg_rows, ttest_rows = [], []
for a, h in zip(np.atleast_1d(ax), HORIZONS):
    x_sto = SCALE * MC[h][:, 0]
    mmnn  = SCALE * NN_pred[h].mean(0)[:, 0]
    err   = mmnn - x_sto
    fe = stats.linregress(x_sto, err)                    # error = slope * x + intercept
    xx = np.array([x_sto.min(), x_sto.max()])
    a.scatter(x_sto, err, s=6, color='#2a78d6', alpha=0.5, label='Each starting day')
    a.axhline(0, color='#0b0b0b', linestyle='--', linewidth=1.2, label='Perfect (slope 0, intercept 0)')
    a.plot(xx, fe.slope * xx + fe.intercept, color='#eb6834', linewidth=2,
           label=f'Regression line: error = {fe.slope:.5f} x + {fe.intercept:.2f}')
    a.text(0.03, 0.97, f'slope = {fe.slope:.5f}\nintercept = {fe.intercept:.2f}\nmean error = {err.mean():.2f} mosquitoes',
           transform=a.transAxes, va='top', fontsize=10, bbox=dict(facecolor='white', edgecolor='#cccccc'))
    a.set_title(f'{h} day(s) ahead: MMNN error vs stochastic equations (adults)')
    a.set_xlabel('Stochastic equations, Monte Carlo (adult females)')
    a.set_ylabel('Error = MMNN prediction − stochastic')
    a.grid(alpha=0.3); a.legend(loc='lower right', fontsize=8)
    reg_rows.append({'Horizon (days)': h, 'Slope': round(fe.slope, 6), 'Intercept': round(fe.intercept, 2),
                     'Mean error (mosquitoes)': round(err.mean(), 2),
                     'Mean error (%)': round(100 * np.mean(err / x_sto), 4)})

    # best-fit line y = m x + c, y on the line, t-test between x and the line values
    fit = stats.linregress(x_sto, mmnn)
    y_line = fit.slope * x_sto + fit.intercept
    t_two, p_two = stats.ttest_ind(x_sto, y_line, equal_var=False)
    ttest_rows.append({'Horizon (days)': h, 'm (slope)': round(fit.slope, 5), 'c (intercept)': round(fit.intercept, 2),
                       'Mean of x': round(x_sto.mean(), 1), 'Mean of y on line': round(y_line.mean(), 1),
                       't (two-sample)': round(t_two, 4), 'p (two-sample)': round(p_two, 4),
                       'Result': 'Not statistically different' if p_two > 0.05 else 'Statistically different'})
plt.tight_layout(); plt.show()

print("Error regression (adult females): error = slope * x + intercept   (perfect: slope 0, intercept 0)")
print(pd.DataFrame(reg_rows).to_string(index=False))
print("\nt-test between x (stochastic value) and y (best-fit line value)   (p > 0.05 = not statistically different)")
print(pd.DataFrame(ttest_rows).to_string(index=False))


# =====================================================================
# STEP 11 (optional, about 25 minutes): Does the number of hidden layers matter?
# =====================================================================
LAYER_HORIZON = 1
HIDDEN_LIST   = [0, 1, 2, 3, 4]
N_RUNS_L      = 3

def block_h(d_out, n_hidden, final_bn=True):
    layers = [nn.BatchNorm1d(D_IN)]; d_prev = D_IN
    for _ in range(n_hidden):
        layers += [nn.Linear(d_prev, H, bias=False), nn.BatchNorm1d(H), nn.ReLU()]; d_prev = H
    layers += [nn.Linear(d_prev, d_out, bias=False), nn.BatchNorm1d(d_out)] if final_bn else [nn.Linear(d_prev, d_out)]
    return nn.Sequential(*layers)

class MMNN_H(MMNN):
    def __init__(self, N, n_hidden):
        nn.Module.__init__(self)
        self.N = N
        self.u0 = block_h(K, n_hidden, final_bn=False)
        with torch.no_grad():
            self.u0[-1].bias.zero_(); self.u0[-1].weight.mul_(0.1)
        self.z_nets = nn.ModuleList([block_h(K * D_W, n_hidden) for _ in range(N)])

def train_layers(h, seed, n_hidden):
    N = 24 * h if h <= 2 else 4 * h
    dt = h / N
    torch.manual_seed(seed)
    gen = torch.Generator().manual_seed(1000 + seed)
    rng = np.random.default_rng(seed)
    starts = np.arange(n_days - h)
    model = MMNN_H(N, n_hidden)
    opt = torch.optim.Adam(model.parameters(), lr=LR)
    sched = torch.optim.lr_scheduler.MultiStepLR(opt, milestones=[int(0.6 * ITERS)], gamma=0.1)
    model.train()
    for it in range(ITERS):
        idx = rng.integers(0, len(starts), BATCH)
        t0 = torch.tensor(starts[idx], dtype=torch.float64)
        X, dW = simulate(t0, torch.tensor(X_start[idx]), N, dt, gen)
        loss = torch.mean((model(t0, X, dW, dt) - targets(X[-1])) ** 2)
        opt.zero_grad(); loss.backward(); opt.step(); sched.step()
    return model.predict(torch.tensor(starts, dtype=torch.float64), torch.tensor(X_start[starts]))

h = LAYER_HORIZON
rows = []
for n_hidden in HIDDEN_LIST:
    errs, times = [], []
    for seed in range(N_RUNS_L):
        print(f"Hidden layers = {n_hidden}, run {seed + 1}/{N_RUNS_L}")
        t = time.time(); p = train_layers(h, seed, n_hidden); times.append(time.time() - t)
        errs.append(rel_err(p[:, 0], MC[h][:, 0]))
    rows.append({'Hidden layers per network': n_hidden,
                 'Relative error vs stochastic eqs, mean (%)': round(np.mean(errs), 4),
                 'Relative error vs stochastic eqs, SD (%)': round(np.std(errs), 4),
                 'Runtime per run (s)': round(np.mean(times), 1)})
layer_table = pd.DataFrame(rows)
print(f"TABLE 3. Effect of the number of hidden layers (adult females, {h} day ahead, {N_RUNS_L} runs each)")
print(layer_table.to_string(index=False))

fig, ax = plt.subplots(figsize=(8, 5))
ax.errorbar(HIDDEN_LIST, layer_table.iloc[:, 1], yerr=layer_table.iloc[:, 2],
            color='#2a78d6', marker='o', capsize=4, linewidth=1.5)
ax.set_xticks(HIDDEN_LIST); ax.set_xlabel('Hidden layers per small network')
ax.set_ylabel('Relative error vs stochastic equations (%)')
ax.set_title(f'Effect of network depth on the MMNN prediction error (adults, {h} day ahead)')
ax.grid(alpha=0.3); plt.tight_layout(); plt.show()

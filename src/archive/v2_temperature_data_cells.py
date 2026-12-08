# =====================================================================
# CELL C1: Imports, settings, and fitted temperature parameters
# =====================================================================
import time
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import torch
import torch.nn as nn

torch.set_default_dtype(torch.float64)

# Fitted parameters of the stochastic temperature model (Table 7.1 of the paper)
T_m           = 27.114659
epsilon_m_bar = 4.541995
phi_m         = 268.3952
r_m           = 0.111365
sigma_m       = 1.037413
epsilon_d_bar = 3.858957
phi_d         = 0.625
r_d           = 0.277695
sigma_d       = 0.883995

tau_m, tau_d = 365.0, 1.0
omega_m = 2 * np.pi / tau_m
omega_d = 2 * np.pi / tau_d

# Forecast horizons (days ahead) and training settings
HORIZONS = [1, 7]     # predict 1 day ahead and 7 days ahead
N_RUNS   = 5          # independent runs per horizon (as in Han, Jentzen and E)
ITERS    = 3000       # training iterations per run
BATCH    = 256        # random paths per iteration
LR       = 1e-2       # learning rate (divided by 10 after 60% of the iterations)


# =====================================================================
# CELL C2: Load the Dhaka temperature data
# =====================================================================
from google.colab import files
uploaded = files.upload()
df = pd.read_excel(list(uploaded.keys())[0])
df['datetime'] = pd.to_datetime(df['datetime'])
df = df.sort_values('datetime').reset_index(drop=True)

T_obs   = ((df['temp']    - 32) * 5 / 9).to_numpy()   # daily mean (°C)
T_max   = ((df['tempmax'] - 32) * 5 / 9).to_numpy()   # daily max (°C)
T_min   = ((df['tempmin'] - 32) * 5 / 9).to_numpy()   # daily min (°C)
dates   = df['datetime']
n_days  = len(T_obs)

# Observed state on each day:  A_obs = T_obs - T_m,  eps_d_obs = (T_max - T_min)/2
A_obs   = T_obs - T_m
eps_obs = (T_max - T_min) / 2

print(f"Loaded {n_days} days, from {dates.iloc[0].date()} to {dates.iloc[-1].date()}")


# =====================================================================
# CELL C3: The stochastic temperature model (forward SDE)
#   State X = (A(t), eps_d(t)).   B(t) = eps_d(t) * sin(theta_d(t)).
#   Temperature T(t) = T_m + A(t) + B(t).
# =====================================================================

def drift(t, X):
    """Drift of the boxed dA(t) equation and of the diurnal amplitude eps_d(t)."""
    A, e = X[:, 0], X[:, 1]
    th = omega_m * (t + phi_m)
    s, c = torch.sin(th), torch.cos(th)
    s_safe = torch.where(s.abs() < 0.1, torch.where(s >= 0, 0.1, -0.1), s)
    dA = r_m * epsilon_m_bar * s - r_m * A + omega_m * A * c / s_safe
    de = r_d * (epsilon_d_bar - e)
    return torch.stack([dA, de], dim=1)

SIG = torch.tensor([sigma_m, sigma_d])

def simulate(t0, X0, N, dt, gen):
    """Euler-Maruyama random paths of X from start times t0 and start states X0."""
    M = X0.shape[0]
    X = torch.zeros(N + 1, M, 2); X[0] = X0
    dW = torch.randn(N, M, 2, generator=gen) * np.sqrt(dt)
    for n in range(N):
        X[n + 1] = X[n] + drift(t0 + n * dt, X[n]) * dt + SIG * dW[n]
    return X, dW

def daily_targets(X_end):
    """Daily mean, max, min temperature from the state at the end of the horizon:
       mean = T_m + A,   max = T_m + A + eps_d,   min = T_m + A - eps_d."""
    A, e = X_end[:, 0], X_end[:, 1]
    return torch.stack([T_m + A, T_m + A + e, T_m + A - e], dim=1)

def features(t, X):
    """Network inputs: scaled A, scaled eps_d, and the seasonal phase (sin, cos)."""
    th = omega_m * (t + phi_m)
    return torch.stack([X[:, 0] / 5.0, (X[:, 1] - epsilon_d_bar) / 1.3,
                        torch.sin(th), torch.cos(th)], dim=1)

TARGET_NAMES = ['Daily mean', 'Daily max', 'Daily min']
K = 3   # number of predicted quantities


# =====================================================================
# CELL C4: Reference prediction from the stochastic equations (Monte Carlo)
#   For every start day, simulate 2000 random paths and average.
# =====================================================================

def monte_carlo_prediction(h, M_per_day=2000, seed=11):
    N = 24 * h if h <= 2 else 4 * h
    dt = h / N
    gen = torch.Generator().manual_seed(seed)
    starts = np.arange(n_days - h)
    out = np.zeros((len(starts), K))
    for chunk in np.array_split(starts, 40):
        t0 = torch.tensor(np.repeat(chunk, M_per_day), dtype=torch.float64)
        X0 = torch.tensor(np.repeat(np.stack([A_obs[chunk], eps_obs[chunk]], 1), M_per_day, axis=0))
        X, _ = simulate(t0, X0, N, dt, gen)
        out[chunk] = daily_targets(X[-1]).reshape(len(chunk), M_per_day, K).mean(1).numpy()
    return out

MC = {}
for h in HORIZONS:
    t = time.time()
    MC[h] = monte_carlo_prediction(h)
    print(f"Monte Carlo prediction, {h} day(s) ahead: done in {time.time() - t:.1f} s")


# =====================================================================
# CELL C5: The deep BSDE network (Han, Jentzen and E, 2018)
#   One small network per time step; the start value u(0, x) is also a
#   network so it can be evaluated at every observed start day.
# =====================================================================
D_IN = 4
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

class DeepBSDE(nn.Module):
    def __init__(self, N):
        super().__init__()
        self.N = N
        self.u0 = block(K, final_bn=False)                 # u(0, x): the prediction
        with torch.no_grad():                              # start near sensible values
            self.u0[-1].bias.copy_(torch.tensor([T_m, T_m + epsilon_d_bar, T_m - epsilon_d_bar]))
            self.u0[-1].weight.mul_(0.1)
        self.z_nets = nn.ModuleList([block(K * 2) for _ in range(N)])   # Z at each time step

    def forward(self, t0, X, dW, dt):
        Y = self.u0(features(t0, X[0]))                    # (M, K)
        for n in range(self.N):
            Z = self.z_nets[n](features(t0 + n * dt, X[n])).view(-1, K, 2)
            Y = Y + torch.einsum('mkd,md->mk', Z, dW[n])   # BSDE step (f = 0)
        return Y

    def predict(self, t0, X0):
        self.eval()
        with torch.no_grad():
            return self.u0(features(t0, X0)).numpy()


# =====================================================================
# CELL C6: Train the networks (this takes a while)
# =====================================================================

def train_one(h, seed):
    N = 24 * h if h <= 2 else 4 * h
    dt = h / N
    torch.manual_seed(seed)
    gen = torch.Generator().manual_seed(1000 + seed)
    rng = np.random.default_rng(seed)
    starts = np.arange(n_days - h)

    model = DeepBSDE(N)
    opt = torch.optim.Adam(model.parameters(), lr=LR)
    sched = torch.optim.lr_scheduler.MultiStepLR(opt, milestones=[int(0.6 * ITERS)], gamma=0.1)

    model.train()
    loss_hist = []
    for it in range(ITERS):
        idx = rng.integers(0, len(starts), BATCH)          # random real start days
        t0 = torch.tensor(starts[idx], dtype=torch.float64)
        X0 = torch.tensor(np.stack([A_obs[idx], eps_obs[idx]], 1))
        X, dW = simulate(t0, X0, N, dt, gen)
        Y_end = model(t0, X, dW, dt)
        loss = torch.mean((Y_end - daily_targets(X[-1])) ** 2)
        opt.zero_grad(); loss.backward(); opt.step(); sched.step()
        loss_hist.append(loss.item())
        if it % 1000 == 0:
            print(f"      iter {it:5d}   loss {loss.item():.4f}")

    t_all = torch.tensor(starts, dtype=torch.float64)
    X0_all = torch.tensor(np.stack([A_obs[starts], eps_obs[starts]], 1))
    return model.predict(t_all, X0_all), np.array(loss_hist)

NN_pred, NN_loss, NN_time = {}, {}, {}
for h in HORIZONS:
    preds, losses, times = [], [], []
    for seed in range(N_RUNS):
        print(f"Horizon {h} day(s), run {seed + 1}/{N_RUNS}")
        t = time.time()
        p, l = train_one(h, seed)
        times.append(time.time() - t); preds.append(p); losses.append(l)
    NN_pred[h] = np.array(preds)          # (runs, days, K)
    NN_loss[h] = np.array(losses)
    NN_time[h] = np.mean(times)


# =====================================================================
# CELL C7: Error comparison tables
# =====================================================================
obs_all = np.stack([T_obs, T_max, T_min], 1)

def rmse(a, b):     return np.sqrt(np.mean((a - b) ** 2))
def rel_err(a, b):  return 100 * np.mean(np.abs(a - b) / np.abs(b))

# Table 1: neural network vs stochastic equations (Monte Carlo)
rows1 = []
for h in HORIZONS:
    for k, name in enumerate(TARGET_NAMES):
        errs = [rel_err(NN_pred[h][r][:, k], MC[h][:, k]) for r in range(N_RUNS)]
        rows1.append({'Horizon (days)': h, 'Quantity': name,
                      'Relative error, mean (%)': round(np.mean(errs), 3),
                      'Relative error, SD (%)': round(np.std(errs), 3),
                      'Runtime per run (s)': round(NN_time[h], 1)})
table1 = pd.DataFrame(rows1)
print("TABLE 1. Deep BSDE network vs stochastic equations (Monte Carlo)")
print(table1.to_string(index=False))

# Table 2: all methods vs the actual data
rows2 = []
for h in HORIZONS:
    starts = np.arange(n_days - h)
    obs = obs_all[starts + h]
    t1 = starts + h
    det_mean = T_m + epsilon_m_bar * np.sin(omega_m * (t1 + phi_m))
    det = np.stack([det_mean, det_mean + epsilon_d_bar, det_mean - epsilon_d_bar], 1)
    nn_mean = NN_pred[h].mean(0)
    for k, name in enumerate(TARGET_NAMES):
        for method, pred in [('Deterministic profile', det[:, k]),
                             ('Stochastic equations (Monte Carlo)', MC[h][:, k]),
                             ('Deep BSDE network', nn_mean[:, k])]:
            rows2.append({'Horizon (days)': h, 'Quantity': name, 'Method': method,
                          'RMSE (°C)': round(rmse(pred, obs[:, k]), 3),
                          'Relative error (%)': round(rel_err(pred, obs[:, k]), 2)})
table2 = pd.DataFrame(rows2)
print("\nTABLE 2. Prediction error against the actual Dhaka data")
print(table2.to_string(index=False))


# =====================================================================
# CELL C8: Plots
# =====================================================================
fig, ax = plt.subplots(len(HORIZONS), 1, figsize=(16, 5 * len(HORIZONS)))
ax = np.atleast_1d(ax)
for a, h in zip(ax, HORIZONS):
    starts = np.arange(n_days - h)
    d_target = dates.iloc[starts + h]
    a.plot(d_target, T_obs[starts + h], color='#898781', linewidth=1.0, label='Actual data: daily mean')
    a.plot(d_target, MC[h][:, 0], color='#2a78d6', linewidth=1.0, label='Stochastic equations (Monte Carlo)')
    a.plot(d_target, NN_pred[h].mean(0)[:, 0], color='#eb6834', linewidth=1.0, linestyle='--',
           label='Deep BSDE network')
    a.set_title(f'Daily mean temperature predicted {h} day(s) ahead')
    a.set_xlabel('Date'); a.set_ylabel('Temperature (°C)')
    a.grid(alpha=0.3); a.legend(loc='lower right', fontsize=9)
plt.tight_layout(); plt.show()

fig, ax = plt.subplots(1, len(HORIZONS), figsize=(7 * len(HORIZONS), 6))
ax = np.atleast_1d(ax)
for a, h in zip(ax, HORIZONS):
    a.scatter(MC[h][:, 0], NN_pred[h].mean(0)[:, 0], s=6, color='#2a78d6', alpha=0.6)
    lo, hi = MC[h][:, 0].min(), MC[h][:, 0].max()
    a.plot([lo, hi], [lo, hi], color='#0b0b0b', linestyle='--', linewidth=1, label='Perfect agreement')
    a.set_title(f'{h} day(s) ahead: network vs stochastic equations')
    a.set_xlabel('Stochastic equations, Monte Carlo (°C)'); a.set_ylabel('Deep BSDE network (°C)')
    a.grid(alpha=0.3); a.legend()
plt.tight_layout(); plt.show()

fig, ax = plt.subplots(figsize=(9, 5))
for c, h in zip(['#2a78d6', '#eb6834'], HORIZONS):
    m, s = NN_loss[h].mean(0), NN_loss[h].std(0)
    ax.semilogy(m, color=c, linewidth=1.2, label=f'{h} day(s) ahead (mean of {N_RUNS} runs)')
    ax.fill_between(np.arange(len(m)), np.maximum(m - s, 1e-6), m + s, color=c, alpha=0.2, linewidth=0)
ax.set_xlabel('Iteration step'); ax.set_ylabel('Training loss (log scale)')
ax.set_title('Training loss of the deep BSDE network')
ax.grid(alpha=0.3, which='both'); ax.legend()
plt.tight_layout(); plt.show()

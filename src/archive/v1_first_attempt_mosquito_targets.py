# =====================================================================
# CELL B1: Imports and settings
# =====================================================================
import time
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import torch
import torch.nn as nn

torch.set_default_dtype(torch.float64)   # double precision, for accurate small errors
device = torch.device('cpu')

# ---------------------------------------------------------------------
# Fitted temperature parameters (same values as Table 7.1 of the paper)
# ---------------------------------------------------------------------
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

# ---------------------------------------------------------------------
# Time grid for the deep BSDE method
# ---------------------------------------------------------------------
t0     = 0.0      # start: 1 January 2022 (day 0 of the data)
T_end  = 7.0      # horizon: 7 days
N      = 56       # number of time steps (3-hour steps)
dt     = (T_end - t0) / N
d      = 2        # dimension of the state X = (A, eps_d)

# Starting state: both components start on their long-term mean
x0 = np.array([epsilon_m_bar * np.sin(omega_m * (t0 + phi_m)), epsilon_d_bar])

print(f"Time step dt = {dt:.4f} days ({dt*24:.1f} hours), N = {N} steps")
print(f"Start state x0 = (A(0), eps_d(0)) = ({x0[0]:.4f}, {x0[1]:.4f})")


# =====================================================================
# CELL B2: The forward SDE (our temperature model) and the 3 problems
# =====================================================================

def drift_np(t, x):
    """Drift of X = (A, eps_d): the boxed dA equation and the eps_d equation."""
    A, e = x[..., 0], x[..., 1]
    th = omega_m * (t + phi_m)
    s, c = np.sin(th), np.cos(th)
    s_safe = np.where(np.abs(s) < 0.1, np.where(s >= 0, 0.1, -0.1), s)
    dA = r_m * epsilon_m_bar * s - r_m * A + omega_m * A * c / s_safe
    de = r_d * (epsilon_d_bar - e)
    return np.stack([dA, de], axis=-1)

SIG_np = np.array([sigma_m, sigma_d])

def temp_np(t, x):
    """Temperature T(t) = T_m + A(t) + eps_d(t) sin(theta_d(t))."""
    return T_m + x[..., 0] + x[..., 1] * np.sin(omega_d * (t + phi_d))

def mu_m_np(T):
    """Adult mosquito mortality rate (Vaidya and Wang)."""
    return 0.1901 - 0.0134 * T + 2.739e-4 * T**2

def sample_paths_np(M, rng):
    """Simulate M random paths of X with Euler-Maruyama."""
    X = np.zeros((N + 1, M, d)); X[0] = x0
    dW = rng.standard_normal((N, M, d)) * np.sqrt(dt)
    for n in range(N):
        X[n + 1] = X[n] + drift_np(t0 + n * dt, X[n]) * dt + SIG_np * dW[n]
    return X, dW

t_grid = t0 + dt * np.arange(N + 1)

# The three quantities u(0, x0) we compute
#   g = value at the end,  k = killing rate (0 if none)
PROBLEMS = {
    'Expected temperature':
        dict(g=lambda X: temp_np(t_grid[N], X[N]), k=None, y0_range=(15.0, 30.0)),
    'Expected adult mortality rate':
        dict(g=lambda X: mu_m_np(temp_np(t_grid[N], X[N])), k=None, y0_range=(0.0, 0.1)),
    'Adult survival probability':
        dict(g=lambda X: np.ones(X.shape[1]),
             k=lambda n, X: mu_m_np(temp_np(t_grid[n], X[n])), y0_range=(0.0, 1.0)),
}

# Exact (analytical) value of the expected temperature, equation (3.16)
T_exact = (T_m + epsilon_m_bar * np.sin(omega_m * (T_end + phi_m))
               + epsilon_d_bar * np.sin(omega_d * (T_end + phi_d)))
print(f"Analytical expected temperature at day {T_end:g}: {T_exact:.4f} °C")


# =====================================================================
# CELL B3: Reference values by plain Monte Carlo (many random paths)
# =====================================================================
M_ref = 400_000
rng_ref = np.random.default_rng(2024)

reference = {}
for name, P in PROBLEMS.items():
    vals = []
    for chunk in range(8):
        X, _ = sample_paths_np(M_ref // 8, rng_ref)
        if P['k'] is None:
            vals.append(P['g'](X))
        else:
            discount = np.exp(-sum(P['k'](n, X) * dt for n in range(N)))
            vals.append(discount * P['g'](X))
    v = np.concatenate(vals)
    reference[name] = (v.mean(), v.std() / np.sqrt(len(v)))
    print(f"{name:32s} Monte Carlo reference = {v.mean():.6f}  (± {v.std()/np.sqrt(len(v)):.6f})")


# =====================================================================
# CELL B4: The deep BSDE network (same design as Han, Jentzen and E)
# =====================================================================

def subnetwork():
    """One small network for one time step: d -> d+10 -> d+10 -> d,
    with batch normalization and ReLU, as in the paper."""
    H = d + 10
    return nn.Sequential(
        nn.BatchNorm1d(d),
        nn.Linear(d, H, bias=False), nn.BatchNorm1d(H), nn.ReLU(),
        nn.Linear(H, H, bias=False), nn.BatchNorm1d(H), nn.ReLU(),
        nn.Linear(H, d, bias=False), nn.BatchNorm1d(d),
    )

class DeepBSDE(nn.Module):
    def __init__(self, y0_range):
        super().__init__()
        lo, hi = y0_range
        self.y0 = nn.Parameter(torch.empty(1).uniform_(lo, hi))      # guess of u(0, x0)
        self.z0 = nn.Parameter(torch.empty(1, d).uniform_(-0.1, 0.1))  # guess of sigma^T grad u at t=0
        self.nets = nn.ModuleList([subnetwork() for _ in range(N - 1)])

    def forward(self, X, dW, k_rates):
        """X: (N+1, M, d) paths, dW: (N, M, d) increments,
        k_rates: (N, M) killing rates (zeros if none). Returns Y_N."""
        M = X.shape[1]
        Y = self.y0 * torch.ones(M)
        Z = self.z0 * torch.ones(M, d)
        for n in range(N):
            if n > 0:
                Z = self.nets[n - 1](X[n])
            # BSDE step:  Y_{n+1} = Y_n - f dt + Z . dW,  with f = -k Y
            Y = Y * (1.0 + k_rates[n] * dt) + torch.sum(Z * dW[n], dim=1)
        return Y


# =====================================================================
# CELL B5: Training function
# =====================================================================

def train_deep_bsde(name, seed, iters=2000, batch=64, lr=1e-2, print_every=500):
    P = PROBLEMS[name]
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    model = DeepBSDE(P['y0_range'])
    opt = torch.optim.Adam(model.parameters(), lr=lr)
    sched = torch.optim.lr_scheduler.MultiStepLR(opt, milestones=[iters // 2], gamma=0.1)

    y0_hist, loss_hist = [], []
    start = time.time()
    for it in range(iters):
        X_np, dW_np = sample_paths_np(batch, rng)
        g_np = P['g'](X_np)
        if P['k'] is None:
            k_np = np.zeros((N, batch))
        else:
            k_np = np.stack([P['k'](n, X_np) for n in range(N)])

        X, dW = torch.tensor(X_np), torch.tensor(dW_np)
        g, k = torch.tensor(g_np), torch.tensor(k_np)

        Y_N = model(X, dW, k)
        loss = torch.mean((Y_N - g) ** 2)       # match the known end value

        opt.zero_grad()
        loss.backward()
        opt.step()
        sched.step()

        y0_hist.append(model.y0.item())
        loss_hist.append(loss.item())
        if print_every and it % print_every == 0:
            print(f"   iter {it:5d}   loss {loss.item():.3e}   u(0,x0) ≈ {model.y0.item():.6f}")
    runtime = time.time() - start
    return model.y0.item(), np.array(y0_hist), np.array(loss_hist), runtime


# =====================================================================
# CELL B6: Run all 3 problems, 5 independent runs each (as in the paper)
# =====================================================================
n_runs = 5
results = {}

for name in PROBLEMS:
    print(f"\n=== {name} ===")
    finals, hists, times = [], [], []
    for seed in range(n_runs):
        print(f" run {seed + 1}/{n_runs}")
        y, hist, _, rt = train_deep_bsde(name, seed)
        finals.append(y); hists.append(hist); times.append(rt)
    results[name] = dict(finals=np.array(finals), hists=np.array(hists), times=np.array(times))


# =====================================================================
# CELL B7: Error comparison table
# =====================================================================
rows = []
for name, R in results.items():
    ref, ref_se = reference[name]
    rel_err = np.abs(R['finals'] - ref) / np.abs(ref)
    rows.append({
        'Quantity': name,
        'Reference (Monte Carlo)': ref,
        'Deep BSDE (mean of 5 runs)': R['finals'].mean(),
        'SD over runs': R['finals'].std(),
        'Relative error (mean)': f"{100 * rel_err.mean():.3f}%",
        'Relative error (SD)': f"{100 * rel_err.std():.3f}%",
        'Runtime per run (s)': round(R['times'].mean(), 1),
    })
table = pd.DataFrame(rows)
pd.set_option('display.width', 200)
print(table.to_string(index=False))

# Extra check: expected temperature against the exact analytical value
R = results['Expected temperature']
rel_exact = np.abs(R['finals'] - T_exact) / abs(T_exact)
print(f"\nExpected temperature vs analytical value {T_exact:.4f} °C: "
      f"relative error {100 * rel_exact.mean():.3f}% (SD {100 * rel_exact.std():.3f}%)")


# =====================================================================
# CELL B8: Plots in the style of Han, Jentzen and E (Fig. 1)
# =====================================================================
fig, ax = plt.subplots(1, 3, figsize=(18, 5))
for a, (name, R) in zip(ax, results.items()):
    ref = reference[name][0]
    mean, sd = R['hists'].mean(0), R['hists'].std(0)
    its = np.arange(len(mean))
    a.plot(its, mean, color='#2a78d6', linewidth=1.5, label='Deep BSDE estimate (mean of 5 runs)')
    a.fill_between(its, mean - sd, mean + sd, color='#2a78d6', alpha=0.25, linewidth=0,
                   label='Mean ± SD')
    a.axhline(ref, color='#0b0b0b', linestyle='--', linewidth=1.5, label='Monte Carlo reference')
    a.set_title(name)
    a.set_xlabel('Iteration step')
    a.set_ylabel('u(0, x0)')
    pad = 0.15 * abs(ref)
    a.set_ylim(ref - pad, ref + pad)
    a.grid(alpha=0.3)
    a.legend(fontsize=8, loc='lower right')
plt.tight_layout()
plt.show()

fig, ax = plt.subplots(figsize=(9, 5))
colors = ['#2a78d6', '#eb6834', '#1baf7a']
for c, (name, R) in zip(colors, results.items()):
    ref = reference[name][0]
    rel = np.abs(R['hists'] - ref) / abs(ref)
    ax.semilogy(rel.mean(0), color=c, linewidth=1.3, label=name)
ax.set_xlabel('Iteration step')
ax.set_ylabel('Relative error (log scale)')
ax.set_title('Relative error of the deep BSDE method during training (mean of 5 runs)')
ax.grid(alpha=0.3, which='both')
ax.legend()
plt.tight_layout()
plt.show()

"""Learner slot contract (DECISIONS P41): the neural networks (MINN = Math-model Informed Neural Network).

Two kinds of temperature learner (S07) and one kind of mosquito learner (S08). What each must RETURN (output contract):
  TemperatureLearner, KIND = 'expected_value' (S07 Part A):
      fit_predict(view, mc, h, setting, run_id) -> {'state': array (N, 2)}: predicted (y1, eps_d) at t0 + h for every start
      day t0 of the problem (N = number of start days); `setting` = the data weight lambda.
  TemperatureLearner, KIND = 'moments' (S07 Part B):
      fit_predict(view, mc, h, setting, run_id) -> {'mean': array (N, 2), 'var': array (N, 2)}: predicted mean and variance
      of (y1, eps_d) at t0 + h; `setting` = the method number (its place in the list in the settings).
  MosquitoLearner (S08):
      train(view, mc, run_id, layers=None) -> (network, {'run', 'seconds', 'final loss'})
      predict(view, network, ids, s) -> (mean, var): torch tensors (len(ids), 2) for (A, M) at s days ahead.
The step turns these into the standard tables (partA_runs.csv, partB_runs.csv, predictions.csv; check_vs_monte_carlo.csv ...),
so the later steps never change when a learner is swapped.
Shared pieces used by the current learners (moved unchanged from S07 on 16 Dec 2026): Track, build, features, paths, c8_test.
"""
from abc import ABC, abstractmethod
import numpy as np
from plugins.temperature.base import OMEGA, temperature_for

class TemperatureLearner(ABC):
    KIND = None                     # 'expected_value' or 'moments'
    REQUIRES = ['minn_problem']
    PROVIDES = []
    SETTINGS = ['minn']             # the existing `minn:` section of config/tracks.yaml
    ADDED = ''; SOURCE = ''

    @abstractmethod
    def fit_predict(self, view, mc, h, setting, run_id): ...

class MosquitoLearner(ABC):
    REQUIRES = ['mosquito_start_states', 'path_bank']
    PROVIDES = ['predicted_mean', 'predicted_variance']
    SETTINGS = ['minn_mosquito']
    ADDED = ''; SOURCE = ''

    @abstractmethod
    def train(self, view, mc, run_id, layers=None): ...
    @abstractmethod
    def predict(self, view, net, ids, s): ...

class Track:
    """The track's temperature model written as two linear equations for y = (y1, eps_d) (from S07, 13 Dec).
    The model-specific parts (a(t), k(t), sigma, phase, base) come from the temperature plug-in."""
    def __init__(self, p, c):
        self.p = p; self.tm = temperature_for(p, c)
        self.one = p['temperature_model'] == 'one_wave_amplitude_eq4'      # kept for code that reads it; not used for choices
        self.lim = c.get('sin_limit', 0.1)
        self.sig = np.array([self.tm.minn_sigma1(p), p['sigma_d']])
        self.phase = self.tm.minn_phase(p)
        self.scale1 = self.tm.MINN_SCALE1

    def base(self, t):
        """temperature = base(t) + y1"""
        return self.tm.minn_base(self.p, t)

    def y1_obs(self, T, t):
        return T - self.base(t)

    def ak(self, t, lib):
        """a(t), k(t) of dy1 = (a + k y1) dt + sigma dW; lib = numpy or torch."""
        return self.tm.ak(self.p, self.lim, t, lib)

    def drift(self, t, Y, lib):
        a, k = self.ak(t, lib)
        return lib.stack([a + k * Y[:, 0], self.p['r_d'] * (self.p['eps_d_bar'] - Y[:, 1])], 1)

    def exact_moments(self, t0, y0, h, dt=1 / 240):
        """RK4 on dm = a + k m, dv = 2 k v + sigma^2 (and the same for eps_d)."""
        rd, ed = self.p['r_d'], self.p['eps_d_bar']
        def f(t, m1, v1, m2, v2):
            a, k = self.ak(t, np)
            return a + k * m1, 2 * k * v1 + self.sig[0] ** 2, rd * (ed - m2), -2 * rd * v2 + self.sig[1] ** 2
        y = [y0[:, 0].astype(float).copy(), np.zeros(len(t0)), y0[:, 1].astype(float).copy(), np.zeros(len(t0))]
        for i in range(int(round(h / dt))):
            t = t0 + i * dt
            k1 = f(t, *y); k2 = f(t + dt / 2, *[a + dt / 2 * b for a, b in zip(y, k1)])
            k3 = f(t + dt / 2, *[a + dt / 2 * b for a, b in zip(y, k2)]); k4 = f(t + dt, *[a + dt * b for a, b in zip(y, k3)])
            y = [a + dt / 6 * (q1 + 2 * q2 + 2 * q3 + q4) for a, q1, q2, q3, q4 in zip(y, k1, k2, k3, k4)]
        return y   # m1, v1, m2, v2

class MinnProblem:
    """Everything a temperature learner needs for one horizon (made inside S07, name 'minn_problem')."""
    def __init__(self, track, Y0, OBS, years, test_year, h):
        import torch
        self.track, self.Y0, self.OBS, self.h = track, Y0, OBS, h
        self.Yt = torch.tensor(Y0); self.n = len(Y0)
        self.idx = np.arange(self.n - h); self.t0n = self.idx.astype(float); self.t_end = self.t0n + h
        self.train_days = years != test_year

    def targets(self, y1, e, t):
        """daily mean, max, min"""
        base = self.track.base(t)
        return np.stack([base + y1, base + y1 + e, base + y1 - e], -1)

def build(torch, track, width, layers, n_out):
    seq = []; n_in = 5
    for _ in range(layers): seq += [torch.nn.Linear(n_in, width), torch.nn.Tanh()]; n_in = width
    seq.append(torch.nn.Linear(n_in, n_out)); return torch.nn.Sequential(*seq)

def features(torch, track, t0, y0, s, h):
    th = OMEGA * (t0 + track.phase)
    return torch.stack([y0[:, 0] / track.scale1, (y0[:, 1] - track.p['eps_d_bar']) / 1.3, torch.sin(th), torch.cos(th), s / h], 1)

def paths(torch, track, t0, y0, h, n_steps, K, gen, keep_all=True):
    """Euler-Maruyama paths of the model with dW (K per start day)."""
    dt = h / n_steps; M = y0.shape[0]; Y = y0.repeat_interleave(K, 0); t = t0.repeat_interleave(K)
    sig = torch.tensor(track.sig); out = [Y]
    for i in range(n_steps):
        Y = Y + track.drift(t + i * dt, Y, torch) * dt + sig * torch.randn(Y.shape, generator=gen) * np.sqrt(dt)
        if keep_all: out.append(Y)
    if not keep_all: return Y.view(M, K, 2)
    return torch.stack(out, 0).view(n_steps + 1, M, K, 2)

def c8_test(x, y):
    """DECISIONS C7, C8: error regression (error = y - x against x; perfect slope 0, intercept 0) and the t-test between x and
    the best-fit-line values y_hat = m x + c (large p = not statistically different)."""
    from scipy import stats
    m, c0 = np.polyfit(x, y, 1); yhat = m * x + c0; e_slope, e_int = np.polyfit(x, y - x, 1)
    t, pv = stats.ttest_ind(x, yhat, equal_var=False)
    return {'error slope': e_slope, 'error intercept': e_int, 'fit slope m': m, 'fit intercept c': c0, 't': t, 'p-value': pv}

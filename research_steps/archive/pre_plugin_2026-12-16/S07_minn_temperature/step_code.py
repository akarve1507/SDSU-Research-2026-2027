"""S07_minn_temperature: MINN (Math-model Informed Neural Network) for each track's temperature model.
Part A, the professor's 7 Dec loss: model part + start part + lambda * data part (lambda = 0 or 1); the network output is
  the state at t0 + s; it predicts the expected value (docs/09).
Part B, the moment version (10 Dec, SPINODE idea): the network outputs the mean and the variance of the state at t0 + s;
  Method 1 forces the moment equations, Method 2 matches the sample mean and variance of random model paths with dW (docs/11).
Part C, statistics: RMSE against the real data; error regression line (perfect: slope 0, intercept 0; DECISIONS C7);
  t-test of DECISIONS C8 (x = stochastic value, y = MINN, best-fit line y = m x + c, t-test between x and the line values).
State y = (y1, eps_d):  one_wave y1 = A (docs/02 Eq. 4, |sin theta_m| >= sin_limit);  two_waves y1 = X (dX = -r X dt + sigma dW).
Both y1 and eps_d follow linear equations  dy = (a(t) + k(t) y) dt + sigma dW, so the exact mean and variance follow
  dm/dt = a + k m,  dv/dt = 2 k v + sigma^2  (used for Method 1 and as the reference)."""
import os, time
import numpy as np, pandas as pd

STEP = 'S07_minn_temperature'
DEPENDS = ['S01_data', 'S02_temperature_fit']
PER_TRACK = True
OMEGA = 2 * np.pi / 365.0
Z95 = 1.959964

def settings(c):
    if os.environ.get('RESEARCH_QUICK') == '1' and 'RESEARCH_OUT' not in os.environ:
        raise SystemExit('S07: RESEARCH_QUICK=1 is only for notebook check runs. Run "unset RESEARCH_QUICK", then run.py again.')
    return {k: c.get(k) for k in ['temperature_model', 'sin_limit', 'test_year', 'minn']}

def quick(c):
    """Reduced settings for the notebook check (environment RESEARCH_QUICK=1); the saved results use the full settings."""
    m = dict(c['minn'])
    if os.environ.get('RESEARCH_QUICK') == '1':
        m.update(iters=40, runs=2, mc_paths=50, horizons=[1])
    return m

class Track:
    """The track's temperature model written as two linear equations for y = (y1, eps_d)."""
    def __init__(self, p, c):
        self.p, self.one = p, p['temperature_model'] == 'one_wave_amplitude_eq4'
        self.lim = c.get('sin_limit', 0.1)
        self.sig = np.array([p['sigma_m'] if self.one else p['sigma'], p['sigma_d']])
        self.phase = p['phi_m'] if self.one else p['phi_1']
        self.scale1 = 5.0 if self.one else 2.0

    def smooth(self, t):
        p = self.p
        if self.one: return p['T_m'] + 0 * t
        return p['T_m'] + p['eps_1'] * np.sin(OMEGA * (t + p['phi_1'])) + p['eps_2'] * np.sin(2 * OMEGA * (t + p['phi_2']))

    def y1_obs(self, T, t):
        return T - (self.p['T_m'] if self.one else self.smooth(t))

    def ak(self, t, lib):
        """a(t), k(t) of dy1 = (a + k y1) dt + sigma dW; lib = numpy or torch."""
        p = self.p
        if self.one:
            th = OMEGA * (t + p['phi_m']); s, c = lib.sin(th), lib.cos(th)
            if lib is np:
                ss = np.where(np.abs(s) < self.lim, np.where(s >= 0, self.lim, -self.lim), s)
            else:
                ss = lib.where(s.abs() < self.lim, lib.where(s >= 0, lib.full_like(s, self.lim), lib.full_like(s, -self.lim)), s)
            return p['r_m'] * p['eps_m_bar'] * s, OMEGA * c / ss - p['r_m']
        return 0 * t, 0 * t - p['r']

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

def run(c, inputs, out):
    import torch
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.dates as mdates
    torch.set_default_dtype(torch.float64); torch.set_num_threads(max(1, os.cpu_count() or 1))
    mc = quick(c); p = inputs['S02_temperature_fit']['results']['params_all_years']; track = Track(p, c)
    daily = pd.read_csv(inputs['S01_data']['daily_data.csv']); dates = pd.to_datetime(daily['date'])
    T = daily['T_mean'].to_numpy(); OBS = daily[['T_mean', 'T_max', 'T_min']].to_numpy(); n = len(T)
    tt = np.arange(n, dtype=float); Y0 = np.stack([track.y1_obs(T, tt), daily['eps_d_obs'].to_numpy()], 1)
    years = dates.dt.year.to_numpy(); train_days = years != c['test_year']
    Yt = torch.tensor(Y0); sig = track.sig
    def targets(y1, e, t):   # daily mean, max, min
        base = track.smooth(t) if not track.one else track.p['T_m']
        return np.stack([base + y1, base + y1 + e, base + y1 - e], -1)
    rows_A, rows_B, rows_C, curves, PRED = [], [], [], {}, {}
    for h in mc['horizons']:
        idx = np.arange(n - h); t0n = idx.astype(float); t_end = t0n + h; test = years[idx + h] == c['test_year']
        # ---- references: exact moments (mean, variance) and Monte Carlo of the stochastic equations ----
        m1, v1, m2, v2 = track.exact_moments(t0n, Y0[idx], h)
        ref_x = targets(m1, m2, t_end)   # exact mean of the daily mean, max, min
        gen = torch.Generator().manual_seed(7); nmc = 24 * h if h <= 2 else 4 * h; mcm = np.zeros((len(idx), 2))
        for i0 in range(0, len(idx), 100):
            sl = slice(i0, i0 + 100)
            P = paths(torch, track, torch.tensor(t0n[sl]), Yt[idx[sl]], h, nmc, mc['mc_paths'], gen, keep_all=False)
            mcm[sl] = P.mean(1).numpy()
        ref_mc = targets(mcm[:, 0], mcm[:, 1], t_end)
        # ---- Part A: the 7 Dec loss (model + start + lambda * data) ----
        for lam in mc['lambdas']:
            preds = []
            for run_id in range(mc['runs']):
                torch.manual_seed(run_id); rng = np.random.default_rng(run_id); t_s = time.time()
                net = build(torch, track, mc['width'], mc['layers'], 2)
                model = lambda t0, y0, s: y0 + net(features(torch, track, t0, y0, s, h))
                opt = torch.optim.Adam(net.parameters(), lr=mc['lr']); sch = torch.optim.lr_scheduler.MultiStepLR(opt, [int(0.6 * mc['iters'])], 0.1)
                data_days = idx[train_days[idx + h] & train_days[idx]]
                for it in range(mc['iters']):
                    st = idx[rng.integers(0, len(idx), mc['batch'])]
                    t0 = torch.tensor(np.repeat(st, mc['n_col']), dtype=torch.float64); y0 = Yt[np.repeat(st, mc['n_col'])]
                    s = (torch.rand(len(t0)) * h).requires_grad_(True); Y = model(t0, y0, s)
                    d1 = torch.autograd.grad(Y[:, 0].sum(), s, create_graph=True)[0]; d2 = torch.autograd.grad(Y[:, 1].sum(), s, create_graph=True)[0]
                    rhs = track.drift(t0 + s, Y, torch)
                    loss = ((d1 - rhs[:, 0]) ** 2).mean() + ((d2 - rhs[:, 1]) ** 2).mean()
                    ts = torch.tensor(st, dtype=torch.float64)
                    loss = loss + ((model(ts, Yt[st], torch.zeros(len(st))) - Yt[st]) ** 2).sum(1).mean()
                    if lam > 0:
                        jd = data_days[rng.integers(0, len(data_days), mc['batch'])]; td = torch.tensor(jd, dtype=torch.float64)
                        Ye = model(td, Yt[jd], torch.full((len(jd),), float(h))); base = torch.tensor(targets(0 * jd, 0 * jd, jd + h)[:, 0])
                        pe = torch.stack([base + Ye[:, 0], base + Ye[:, 0] + Ye[:, 1], base + Ye[:, 0] - Ye[:, 1]], 1)
                        loss = loss + lam * ((pe - torch.tensor(OBS[jd + h])) ** 2).sum(1).mean()
                    opt.zero_grad(); loss.backward(); opt.step(); sch.step()
                with torch.no_grad():
                    Ye = model(torch.tensor(t0n), Yt[idx], torch.full((len(idx),), float(h))).numpy()
                pr = targets(Ye[:, 0], Ye[:, 1], t_end); preds.append(pr)
                rows_A.append({'horizon (days)': h, 'lambda (data weight)': lam, 'run': run_id, 'seconds': time.time() - t_s,
                               **{f'rel. error vs stochastic eqs, {q} (%)': 100 * np.mean(np.abs(pr[:, j] - ref_mc[:, j]) / np.abs(ref_mc[:, j])) for j, q in enumerate(['mean', 'max', 'min'])},
                               **{f'rel. error vs exact mean, {q} (%)': 100 * np.mean(np.abs(pr[:, j] - ref_x[:, j]) / np.abs(ref_x[:, j])) for j, q in enumerate(['mean', 'max', 'min'])},
                               'largest error vs exact mean, daily mean (C)': float(np.max(np.abs(pr[:, 0] - ref_x[:, 0]))),
                               '95th percentile of error vs exact mean, daily mean (C)': float(np.percentile(np.abs(pr[:, 0] - ref_x[:, 0]), 95)),
                               **{f'RMSE vs data, {q}, all days (C)': np.sqrt(np.mean((pr[:, j] - OBS[idx + h, j]) ** 2)) for j, q in enumerate(['mean', 'max', 'min'])},
                               **{f'RMSE vs data, {q}, {c["test_year"]} (C)': np.sqrt(np.mean((pr[test, j] - OBS[idx + h][test, j]) ** 2)) for j, q in enumerate(['mean', 'max', 'min'])}})
            P = np.mean(preds, 0)
            rows_C.append({'part': 'A', 'horizon (days)': h, 'version': f'lambda = {lam}', 'x': 'exact mean', **c8_test(ref_x[:, 0], P[:, 0])})
            rows_C.append({'part': 'A', 'horizon (days)': h, 'version': f'lambda = {lam}', 'x': 'real data', **c8_test(OBS[idx + h, 0], P[:, 0])})
            curves[('A', h, lam)] = P[:, 0]; PRED[(h, 'A', lam)] = P
        for ref_name, ref in [('stochastic equations (Monte Carlo)', ref_mc), ('exact mean', ref_x)]:
            rows_A.append({'horizon (days)': h, 'lambda (data weight)': ref_name, 'run': '',
                           **{f'rel. error vs exact mean, {q} (%)': 100 * np.mean(np.abs(ref[:, j] - ref_x[:, j]) / np.abs(ref_x[:, j])) for j, q in enumerate(['mean', 'max', 'min'])},
                           **{f'RMSE vs data, {q}, all days (C)': np.sqrt(np.mean((ref[:, j] - OBS[idx + h, j]) ** 2)) for j, q in enumerate(['mean', 'max', 'min'])},
                           **{f'RMSE vs data, {q}, {c["test_year"]} (C)': np.sqrt(np.mean((ref[test, j] - OBS[idx + h][test, j]) ** 2)) for j, q in enumerate(['mean', 'max', 'min'])}})
        PRED[(h, 'ref')] = (idx, test, ref_x, np.sqrt(v1), ref_mc)
        curves[('ref', h)] = (targets(m1, m2, t_end)[:, 0], v1)
        # ---- Part B: moments (Method 1 equation-forcing on the moment equations; Method 2 moment matching) ----
        steps_B = {1: 24, 7: 28}.get(h, 4 * h)
        for method in (1, 2):
            preds = []
            for run_id in range(mc['runs']):
                torch.manual_seed(run_id); gen = torch.Generator().manual_seed(1000 + run_id); t_s = time.time()
                net = build(torch, track, mc['width'], mc['layers'], 4)
                def model(t0, y0, s):
                    o = net(features(torch, track, t0, y0, s, h)); sp = torch.nn.functional.softplus
                    return y0[:, 0] + s * o[:, 0], s * sp(o[:, 2]) * sig[0] ** 2, y0[:, 1] + s * o[:, 1], s * sp(o[:, 3]) * sig[1] ** 2
                opt = torch.optim.Adam(net.parameters(), lr=mc['lr']); sch = torch.optim.lr_scheduler.MultiStepLR(opt, [int(0.6 * mc['iters'])], 0.1)
                for it in range(mc['iters']):
                    st = torch.randint(0, n - h, (mc['batch'],)); t0, y0 = st.double(), Yt[st]
                    if method == 1:
                        t0r = t0.repeat_interleave(mc['n_col']); y0r = y0.repeat_interleave(mc['n_col'], 0)
                        s = (torch.rand(len(t0r)) * h).requires_grad_(True); a1, b1, a2, b2 = model(t0r, y0r, s)
                        d = lambda q: torch.autograd.grad(q.sum(), s, create_graph=True)[0]
                        a, k = track.ak(t0r + s, torch); rd, ed = track.p['r_d'], track.p['eps_d_bar']
                        res = [d(a1) - (a + k * a1), (d(b1) - (2 * k * b1 + sig[0] ** 2)) / sig[0] ** 2,
                               d(a2) - rd * (ed - a2), (d(b2) - (-2 * rd * b2 + sig[1] ** 2)) / sig[1] ** 2]
                        loss = sum((r ** 2).mean() for r in res)
                    else:
                        Pp = paths(torch, track, t0, y0, h, steps_B, mc['k_paths'], gen)[1:]
                        mh, vh = Pp.mean(2), Pp.var(2, unbiased=True)
                        s = (torch.arange(1, steps_B + 1) * h / steps_B).repeat_interleave(len(t0))
                        a1, b1, a2, b2 = model(t0.repeat(steps_B), y0.repeat(steps_B, 1), s)
                        loss = (((a1 - mh[..., 0].reshape(-1)) ** 2).mean() + ((a2 - mh[..., 1].reshape(-1)) ** 2).mean()
                                + (((b1 - vh[..., 0].reshape(-1)) / sig[0] ** 2) ** 2).mean() + (((b2 - vh[..., 1].reshape(-1)) / sig[1] ** 2) ** 2).mean())
                    opt.zero_grad(); loss.backward(); opt.step(); sch.step()
                with torch.no_grad():
                    q = [x.numpy() for x in model(torch.tensor(t0n), Yt[idx], torch.full((len(idx),), float(h)))]
                preds.append(q); mT = targets(q[0], q[2], t_end)[:, 0]; mT_x = targets(m1, m2, t_end)[:, 0]
                inside = np.abs(T[idx + h] - mT) <= Z95 * np.sqrt(q[1])
                rows_B.append({'horizon (days)': h, 'method': method, 'run': run_id, 'seconds': time.time() - t_s,
                               'mean temperature error vs exact (%)': 100 * np.mean(np.abs(mT - mT_x) / mT_x),
                               'spread (sd) of temperature error vs exact (%)': 100 * np.mean(np.abs(np.sqrt(q[1]) - np.sqrt(v1)) / np.sqrt(v1)),
                               'spread (sd) of eps_d error vs exact (%)': 100 * np.mean(np.abs(np.sqrt(q[3]) - np.sqrt(v2)) / np.sqrt(v2)),
                               'real day inside the 95% band, all days (%)': 100 * inside.mean(),
                               f'real day inside the 95% band, {c["test_year"]} (%)': 100 * inside[test].mean(),
                               'RMSE of the mean vs data (C)': np.sqrt(np.mean((mT - T[idx + h]) ** 2))})
            Q = [np.mean([q[j] for q in preds], 0) for j in range(4)]
            QT = targets(Q[0], Q[2], t_end)[:, 0]
            rows_C.append({'part': 'B', 'horizon (days)': h, 'version': f'method {method}', 'x': 'exact mean', **c8_test(ref_x[:, 0], QT)})
            rows_C.append({'part': 'B', 'horizon (days)': h, 'version': f'method {method}', 'x': 'real data', **c8_test(T[idx + h], QT)})
            curves[('B', h, method)] = (QT, Q[1]); PRED[(h, 'B', method)] = (QT, np.sqrt(Q[1]))
        mT_x = targets(m1, m2, t_end)[:, 0]; inside = np.abs(T[idx + h] - mT_x) <= Z95 * np.sqrt(v1)
        rows_B.append({'horizon (days)': h, 'method': 'exact moments', 'run': '', 'real day inside the 95% band, all days (%)': 100 * inside.mean(),
                       f'real day inside the 95% band, {c["test_year"]} (%)': 100 * inside[test].mean(), 'RMSE of the mean vs data (C)': np.sqrt(np.mean((mT_x - T[idx + h]) ** 2))})
    A = pd.DataFrame(rows_A); B = pd.DataFrame(rows_B); C = pd.DataFrame(rows_C)
    A.round(5).to_csv(os.path.join(out, 'partA_runs.csv'), index=False); B.round(5).to_csv(os.path.join(out, 'partB_runs.csv'), index=False)
    C.round(6).to_csv(os.path.join(out, 'partC_regression_ttest.csv'), index=False)
    pred_rows = []
    for h in mc['horizons']:
        idx, test, ref_x, sd_x, ref_mc = PRED[(h, 'ref')]
        df = pd.DataFrame({'target date': dates.iloc[idx + h].dt.strftime('%Y-%m-%d').to_numpy(), 'horizon (days)': h,
                           f'in {c["test_year"]}': test, 'real mean (C)': OBS[idx + h, 0], 'real max (C)': OBS[idx + h, 1], 'real min (C)': OBS[idx + h, 2],
                           'exact mean of daily mean (C)': ref_x[:, 0], 'exact sd of daily mean (C)': sd_x, 'Monte Carlo mean of daily mean (C)': ref_mc[:, 0]})
        for lam in mc['lambdas']:
            P = PRED[(h, 'A', lam)]
            for j, q in enumerate(['mean', 'max', 'min']): df[f'Part A lambda {lam}: {q} (C, average of runs)'] = P[:, j]
        for method in (1, 2):
            QT, QS = PRED[(h, 'B', method)]; df[f'Part B method {method}: mean (C, average of runs)'] = QT; df[f'Part B method {method}: sd (C, average of runs)'] = QS
        pred_rows.append(df)
    pd.concat(pred_rows).round(5).to_csv(os.path.join(out, 'predictions.csv'), index=False)
    # ---- figures (last horizon): test year, real data, predicted mean and 95% band ----
    h = mc['horizons'][-1]; idx = np.arange(n - h); d = dates.iloc[idx + h].to_numpy(); sel = years[idx + h] == c['test_year']
    fig, ax = plt.subplots(figsize=(12, 4.8))
    mB, vB = curves[('B', h, 2)]; mX, vX = curves[('ref', h)]
    ax.fill_between(d[sel], (mB - Z95 * np.sqrt(vB))[sel], (mB + Z95 * np.sqrt(vB))[sel], color='tab:blue', alpha=0.25, lw=0, label='MINN 95% band (moment matching)')
    ax.plot(d[sel], mB[sel], color='tab:blue', lw=1.3, label='MINN predicted mean (moment matching)')
    ax.plot(d[sel], (mX - Z95 * np.sqrt(vX))[sel], color='k', lw=0.8, ls='--', label='Exact 95% band')
    ax.plot(d[sel], (mX + Z95 * np.sqrt(vX))[sel], color='k', lw=0.8, ls='--')
    ax.plot(d[sel], T[idx + h][sel], color='tab:red', lw=0.9, label='Real daily mean')
    ax.set_xlabel(f'Date ({c["test_year"]})'); ax.set_ylabel('Daily mean temperature (°C)'); ax.grid(alpha=0.3)
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%b')); ax.legend(frameon=False, fontsize=9, loc='upper left', bbox_to_anchor=(1.01, 1))
    ax.set_title(f'{h} day{"" if h == 1 else "s"} ahead: MINN mean and 95% band, track {c["track"]}'); fig.tight_layout(); fig.savefig(os.path.join(out, 'moments_band.png'), dpi=200); plt.close(fig)
    fig, axes = plt.subplots(1, len(mc['lambdas']), figsize=(11, 4.2), squeeze=False)
    for ax, lam in zip(axes[0], mc['lambdas']):
        x = curves[('ref', h)][0]; y = curves[('A', h, lam)]; ax.scatter(x, y - x, s=3, alpha=0.4)
        cc = C[(C['part'] == 'A') & (C['horizon (days)'] == h) & (C['version'] == f'lambda = {lam}') & (C['x'] == 'exact mean')].iloc[0]
        xs = np.linspace(x.min(), x.max(), 10); ax.plot(xs, cc['error slope'] * xs + cc['error intercept'], color='k', lw=1.2, label='Best-fit line')
        ax.axhline(0, color='0.5', lw=0.8, ls=':'); ax.set_xlabel('Exact mean of the stochastic equations, daily mean (°C)'); ax.set_ylabel('MINN − exact mean (°C)')
        ax.set_title(f'λ = {lam}'); ax.grid(alpha=0.3); ax.legend(frameon=False, fontsize=9)
    fig.suptitle(f'{h} day{"" if h == 1 else "s"} ahead: error of the MINN (7 Dec loss), track {c["track"]}'); fig.tight_layout(); fig.savefig(os.path.join(out, 'partA_error_regression.png'), dpi=200); plt.close(fig)
    num = A[A['run'] != '']; ty = c['test_year']
    summ = {}
    for h in mc['horizons']:
        for lam in mc['lambdas']:
            g = num[(num['horizon (days)'] == h) & (num['lambda (data weight)'] == lam)]
            summ[f'A, {h} d, lambda {lam}: rel. error vs exact mean, mean (%)'] = round(float(g['rel. error vs exact mean, mean (%)'].mean()), 3)
            summ[f'A, {h} d, lambda {lam}: largest error vs exact mean (C)'] = round(float(g['largest error vs exact mean, daily mean (C)'].mean()), 3)
            summ[f'A, {h} d, lambda {lam}: RMSE vs data, mean, all days / {ty} (C)'] = f"{g['RMSE vs data, mean, all days (C)'].mean():.3f} / {g[f'RMSE vs data, mean, {ty} (C)'].mean():.3f}"
        for ref_name in ['stochastic equations (Monte Carlo)', 'exact mean']:
            ref = A[(A['horizon (days)'] == h) & (A['lambda (data weight)'] == ref_name)].iloc[0]
            if ref_name.startswith('stochastic'):
                summ[f'A, {h} d, {ref_name}: rel. error vs exact mean, mean (%)'] = round(float(ref['rel. error vs exact mean, mean (%)']), 3)
            summ[f'A, {h} d, {ref_name}: RMSE vs data, mean, all days / {ty} (C)'] = f"{ref['RMSE vs data, mean, all days (C)']:.3f} / {ref[f'RMSE vs data, mean, {ty} (C)']:.3f}"
        for method in (1, 2):
            g = B[(B['horizon (days)'] == h) & (B['method'] == method)]
            summ[f'B, {h} d, method {method}: temperature spread (sd) error vs exact (%)'] = round(float(g['spread (sd) of temperature error vs exact (%)'].mean()), 3)
            summ[f'B, {h} d, method {method}: real day inside 95% band, all days / {ty} (%)'] = f"{g['real day inside the 95% band, all days (%)'].mean():.2f} / {g[f'real day inside the 95% band, {ty} (%)'].mean():.2f}"
        ex = B[(B['horizon (days)'] == h) & (B['method'] == 'exact moments')].iloc[0]
        summ[f'B, {h} d, exact: real day inside 95% band, all days / {ty} (%)'] = f"{ex['real day inside the 95% band, all days (%)']:.2f} / {ex[f'real day inside the 95% band, {ty} (%)']:.2f}"
    for _, r in C[C['x'] == 'exact mean'].iterrows():
        summ[f'C, {r["horizon (days)"]} d, part {r["part"]}, {r["version"]}: t-test p-value (x = exact mean)'] = round(float(r['p-value']), 4)
    return {'summary': summ, 'settings_used': mc}

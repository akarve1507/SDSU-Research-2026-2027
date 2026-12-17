"""S08_minn_mosquito: MINN for the combined temperature + mosquito model (step ④c; professor 10 Dec §4: a network trained by
our stochastic model, weather in -> mosquito population out; DECISIONS D1, G3, P18).
The coupled model is nonlinear, so there are no exact moment equations: the network learns the mean and the variance of
the aquatic A and adult M numbers h days ahead by moment matching (SPINODE idea, docs/11 Method 2):
  1. start points: every day t0 of 2022-2024 (minus h), with the real temperature state of that day (y1 from the data,
     eps_d = (T_max - T_min)/2) and a mosquito state (A0, M0) taken from `start_runs` random runs of the S04 model at the end of
     that day; the paths start at the end of that day (t0 = day + 1);
  2. from each start point, `k_paths` random paths of the S04 equations (hourly steps, dW in temperature and in the mosquito
     events) give the sample mean and variance of A and M at the end of each day s = 1..h;
  3. the network (inputs: start day, temperature state, (C - A0)/(0.02 C), M0/(4C), s/h) outputs mean = x0 + s*(...) and
     variance = s*softplus(...)*scale^2 (scale = median sd of the path bank at s = h), so at s = 0 the mean is the start state and the variance is 0;
     loss = ((mean - sample mean)/w_s)^2 + (log variance - log sample variance - 1/(K-1))^2, w_s = median sd of the paths at day s,
     start points whose end day is not in the test year only.
Check: against a large Monte Carlo (`mc_paths` paths) on `check_days` start days per year, including the test year."""
import os, time, importlib.util
import numpy as np, pandas as pd

STEP = 'S08_minn_mosquito'
DEPENDS = ['S01_data', 'S02_temperature_fit', 'S04_mosquito']
PER_TRACK = True
OMEGA = 2 * np.pi / 365.0
Z95 = 1.959964
Z_LEVEL = {95: 1.959964, 90: 1.644854, 85: 1.439531}   # two-sided normal z for the 95/90/85% bands

def settings(c):
    if os.environ.get('RESEARCH_QUICK') == '1' and 'RESEARCH_OUT' not in os.environ:
        raise SystemExit('S08: RESEARCH_QUICK=1 is only for notebook check runs. Run "unset RESEARCH_QUICK", then run.py again.')
    return {k: c.get(k) for k in ['temperature_model', 'sin_limit', 'warmup_days', 'mosquito', 'minn_mosquito', 'test_year']}

def s04():
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'S04_mosquito', 'step_code.py')
    spec = importlib.util.spec_from_file_location('S04_for_S08', path); mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod); return mod

def quick(c):
    m = dict(c['minn_mosquito'])
    if os.environ.get('RESEARCH_QUICK') == '1':
        m.update(iters=40, runs=2, k_paths=8, start_runs=1, mc_paths=50, check_days=5, hidden_layers=[1, 2])
    return m

def paths(torch, S4, p, c, t0, Y0, X0, h, K, gen):
    """K random paths of the S04 equations from (t0, temperature state Y0 = (y1, eps_d), mosquito state X0 = (A, M)),
    hourly steps; returns the end-of-day (A, M) for s = 1..h: shape (h, N, K, 2). Same equations, order and clipping as S04."""
    m = c['mosquito']; k, C = m['k'], m['C']; dt = m['dt_hours'] / 24.0; per_day = int(round(1 / dt)); sq = np.sqrt(dt)
    N = t0.shape[0]; t = t0.repeat_interleave(K); y1 = Y0[:, 0].repeat_interleave(K); ed = Y0[:, 1].repeat_interleave(K)
    A = X0[:, 0].repeat_interleave(K); M = X0[:, 1].repeat_interleave(K); one = p['temperature_model'] == 'one_wave_amplitude_eq4'
    rate = lambda f, T: torch.as_tensor(f(T.numpy()))
    if not one:
        a = np.exp(-p['r'] * dt); sd = p['sigma'] * np.sqrt((1 - a ** 2) / (2 * p['r']))
    out = []
    for n in range(h * per_day):
        tt = t + n * dt; dn = ed * torch.sin(2 * np.pi * (tt + p['phi_d']))
        if one:
            th = OMEGA * (tt + p['phi_m']); s, cs = torch.sin(th), torch.cos(th); T = p['T_m'] + y1 + dn
        else:
            T = p['T_m'] + p['eps_1'] * torch.sin(OMEGA * (tt + p['phi_1'])) + p['eps_2'] * torch.sin(2 * OMEGA * (tt + p['phi_2'])) + y1 + dn
        lam1 = k * rate(S4.delta, T) * torch.clamp(1 - A / C, min=0) * M; lam2 = rate(S4.theta, T) * A
        lam3 = rate(S4.mu_a, T) * A; lam4 = rate(S4.mu_m, T) * M
        dW = torch.randn(4, len(t), generator=gen) * sq
        A = torch.clamp(A + (lam1 - lam2 - lam3) * dt + torch.sqrt(lam1) * dW[0] - torch.sqrt(lam2) * dW[1] - torch.sqrt(lam3) * dW[2], min=0)
        M = torch.clamp(M + (lam2 - lam4) * dt + torch.sqrt(lam2) * dW[1] - torch.sqrt(lam4) * dW[3], min=0)
        if one:
            lim = c['sin_limit']; ss = torch.where(s.abs() < lim, torch.where(s >= 0, torch.full_like(s, lim), torch.full_like(s, -lim)), s)
            y1 = y1 + (p['r_m'] * p['eps_m_bar'] * s - p['r_m'] * y1 + OMEGA * y1 * cs / ss) * dt + p['sigma_m'] * sq * torch.randn(len(t), generator=gen)
        else:
            y1 = a * y1 + sd * torch.randn(len(t), generator=gen)
        ed = ed + p['r_d'] * (p['eps_d_bar'] - ed) * dt + p['sigma_d'] * sq * torch.randn(len(t), generator=gen)
        if (n + 1) % per_day == 0: out.append(torch.stack([A, M], 1).view(N, K, 2))
    return torch.stack(out, 0)

def c8_test(x, y):
    from scipy import stats
    mm, c0 = np.polyfit(x, y, 1); yhat = mm * x + c0; e_slope, e_int = np.polyfit(x, y - x, 1)
    t, pv = stats.ttest_ind(x, yhat, equal_var=False)
    return {'error slope': e_slope, 'error intercept': e_int, 'fit slope m': mm, 'fit intercept c': c0, 't': t, 'p-value': pv}

def run(c, inputs, out):
    import torch
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.dates as mdates, matplotlib.ticker
    torch.set_default_dtype(torch.float64); torch.set_num_threads(max(1, os.cpu_count() or 1))
    S4 = s04(); mc = quick(c); p = inputs['S02_temperature_fit']['results']['params_all_years']; h = mc['horizon']; Cc = c['mosquito']['C']
    one = p['temperature_model'] == 'one_wave_amplitude_eq4'
    daily = pd.read_csv(inputs['S01_data']['daily_data.csv']); dates = pd.to_datetime(daily['date']); n = len(daily)
    tt = np.arange(n, dtype=float); T = daily['T_mean'].to_numpy()
    smooth = (p['T_m'] + 0 * tt) if one else p['T_m'] + p['eps_1'] * np.sin(OMEGA * (tt + p['phi_1'])) + p['eps_2'] * np.sin(2 * OMEGA * (tt + p['phi_2']))
    Y_obs = np.stack([T - smooth, daily['eps_d_obs'].to_numpy()], 1)
    # mosquito start states: `start_runs` random runs of the S04 model (seed = first mosquito seed), end of each day
    A_r, M_r, _ = S4.simulate(p, c, mc['start_runs'], c['mosquito']['seeds'][0])
    # A_r[idx], M_r[idx] are the S04 states at the END of day idx (time idx + 1), so the paths start at t0 = idx + 1
    idx = np.arange(n - h); R = mc['start_runs']
    t0 = np.repeat(idx + 1, R).astype(float); Y0 = np.repeat(Y_obs[idx], R, 0); X0 = np.stack([A_r[idx].reshape(-1), M_r[idx].reshape(-1)], 1)
    years = dates.dt.year.to_numpy(); yr0 = np.repeat(years[idx + h], R); train = yr0 != c['test_year']
    # 1-2. sample moments from k_paths random paths per start point (fixed bank, made once)
    gen = torch.Generator().manual_seed(11); t_b = time.time(); mean_b = []; var_b = []
    for i0 in range(0, len(t0), 500):
        sl = slice(i0, i0 + 500)
        P = paths(torch, S4, p, c, torch.tensor(t0[sl]), torch.tensor(Y0[sl]), torch.tensor(X0[sl]), h, mc['k_paths'], gen)
        mean_b.append(P.mean(2)); var_b.append(P.var(2, unbiased=True))
    mean_b = torch.cat(mean_b, 1); var_b = torch.cat(var_b, 1); bank_s = time.time() - t_b      # (h, Npoints, 2)
    tr_t = torch.tensor(np.where(train)[0])
    scale = var_b[h - 1][tr_t].sqrt().median(0).values.clamp(min=1.0)                 # typical spread (sd) of A and M at s = h (output scale)
    scale_s = var_b[:, tr_t].sqrt().median(1).values.clamp(min=1.0)                   # typical spread at each day s = 1..h (loss weights), shape (h, 2)
    th0 = OMEGA * (torch.tensor(t0) + (p['phi_m'] if one else p['phi_1']))
    feats = torch.stack([torch.tensor(Y0[:, 0]) / (5.0 if one else 2.0), (torch.tensor(Y0[:, 1]) - p['eps_d_bar']) / 1.3,
                         torch.sin(th0), torch.cos(th0), (Cc - torch.tensor(X0[:, 0])) / (0.02 * Cc), torch.tensor(X0[:, 1]) / (4 * Cc)], 1)   # A0 is close to C: the gap C - A0 is the useful input
    X0t = torch.tensor(X0); tr_idx = np.where(train)[0]
    def make(layers=None):
        seq = []; n_in = 7
        for _ in range(layers or mc['layers']): seq += [torch.nn.Linear(n_in, mc['width']), torch.nn.Tanh()]; n_in = mc['width']
        return torch.nn.Sequential(*seq, torch.nn.Linear(n_in, 4))
    def predict(net, ids, s):
        o = net(torch.cat([feats[ids], (s / h).unsqueeze(1)], 1)); sp = torch.nn.functional.softplus
        mean = X0t[ids] + s.unsqueeze(1) * o[:, :2] * scale; var = s.unsqueeze(1) * sp(o[:, 2:]) * scale ** 2
        return mean, var
    def train(run_id, layers=None):
        torch.manual_seed(run_id); net = make(layers); t_s = time.time()
        opt = torch.optim.Adam(net.parameters(), lr=mc['lr']); sch = torch.optim.lr_scheduler.MultiStepLR(opt, [int(0.6 * mc['iters'])], 0.1)
        for it in range(mc['iters']):
            ids = torch.tensor(np.random.default_rng(run_id * 100000 + it).choice(tr_idx, mc['batch']))
            sd = torch.randint(1, h + 1, (mc['batch'],)); s = sd.double()
            mean, var = predict(net, ids, s)
            w = scale_s[sd - 1]                                                         # each day s measured on its own scale
            # mean: error measured in units of the typical spread of that day; spread: log-variance error, with the
            # small-sample correction E[log s^2] = log var - 1/(K-1) (K paths), so the network learns log var itself
            loss = ((((mean - mean_b[sd - 1, ids]) / w) ** 2).mean()
                    + ((torch.log(var) - torch.log(var_b[sd - 1, ids].clamp(min=1e-12)) - 1.0 / (mc['k_paths'] - 1)) ** 2).mean())
            opt.zero_grad(); loss.backward(); opt.step(); sch.step()
        return net, {'run': run_id, 'seconds': time.time() - t_s, 'final loss': loss.item()}
    nets, rows = [], []
    for run_id in range(mc['runs']):
        net, row = train(run_id); nets.append(net); rows.append(row)
    # check against a large Monte Carlo on check days (start state: first start run)
    chk = []
    for y in sorted(set(years[idx + h])):
        days = idx[years[idx + h] == y]; chk += list(days[np.linspace(0, len(days) - 1, mc['check_days']).astype(int)])
    ids = torch.tensor([d * R for d in chk]); gen = torch.Generator().manual_seed(99)
    P = paths(torch, S4, p, c, torch.tensor(t0[ids.numpy()]), torch.tensor(Y0[ids.numpy()]), torch.tensor(X0[ids.numpy()]), h, mc['mc_paths'], gen)
    mc_mean, mc_sd = P.mean(2).numpy(), P.std(2, unbiased=True).numpy()                         # (h, Nchk, 2)
    err_rows = []
    with torch.no_grad():
        for run_id, net in enumerate(nets):
            for sd_ in range(1, h + 1):
                mean, var = predict(net, ids, torch.full((len(ids),), float(sd_)))
                mean, sdv = mean.numpy(), np.sqrt(var.numpy())
                for j, nm in enumerate(['A', 'M']):
                    err_rows.append({'run': run_id, 'days ahead': sd_, 'variable': nm,
                                     'mean error vs Monte Carlo (%)': 100 * np.mean(np.abs(mean[:, j] - mc_mean[sd_ - 1, :, j]) / mc_mean[sd_ - 1, :, j]),
                                     'sd error vs Monte Carlo (%)': 100 * np.mean(np.abs(sdv[:, j] - mc_sd[sd_ - 1, :, j]) / mc_sd[sd_ - 1, :, j]),
                                     'test year days only, sd error (%)': 100 * np.mean((np.abs(sdv[:, j] - mc_sd[sd_ - 1, :, j]) / mc_sd[sd_ - 1, :, j])[years[np.array(chk) + h] == c['test_year']])})
        # all start points: network mean of M at s = h vs the bank's sample mean (k_paths), and C7/C8 statistics
        allids = torch.arange(len(t0)); mean_h, var_h = predict(nets[0], allids, torch.full((len(t0),), float(h)))
    E = pd.DataFrame(err_rows); E.round(4).to_csv(os.path.join(out, 'check_vs_monte_carlo.csv'), index=False)
    # bands (95/90/85%: mean ± z·sd, normal shape) and their coverage: share of the Monte Carlo paths inside each band;
    # RMSE of the predicted mean and sd against the Monte Carlo (in mosquitoes); reference: the Monte Carlo's own normal band
    Pn = P.numpy(); cov_rows, rmse_rows = [], []
    with torch.no_grad():
        for sd_ in range(1, h + 1):
            for j, nm in enumerate(['A', 'M']):
                paths_j = Pn[sd_ - 1, :, :, j]                                             # (Nchk, mc_paths)
                for lv, z in Z_LEVEL.items():
                    inside_mc = np.abs(paths_j - mc_mean[sd_ - 1, :, j][:, None]) <= z * mc_sd[sd_ - 1, :, j][:, None]
                    cov_rows.append({'run': 'Monte Carlo own mean ± z·sd (reference)', 'days ahead': sd_, 'variable': nm, 'band level (%)': lv, 'share of Monte Carlo paths inside (%)': 100 * inside_mc.mean()})
            for run_id, net in enumerate(nets):
                mean, var = predict(net, ids, torch.full((len(ids),), float(sd_))); mean, sdv = mean.numpy(), np.sqrt(var.numpy())
                for j, nm in enumerate(['A', 'M']):
                    paths_j = Pn[sd_ - 1, :, :, j]
                    for lv, z in Z_LEVEL.items():
                        inside = np.abs(paths_j - mean[:, j][:, None]) <= z * sdv[:, j][:, None]
                        cov_rows.append({'run': run_id, 'days ahead': sd_, 'variable': nm, 'band level (%)': lv, 'share of Monte Carlo paths inside (%)': 100 * inside.mean()})
                    rmse_rows.append({'run': run_id, 'days ahead': sd_, 'variable': nm,
                                      'RMSE of predicted mean vs Monte Carlo (mosquitoes)': float(np.sqrt(np.mean((mean[:, j] - mc_mean[sd_ - 1, :, j]) ** 2))),
                                      'RMSE of predicted sd vs Monte Carlo (mosquitoes)': float(np.sqrt(np.mean((sdv[:, j] - mc_sd[sd_ - 1, :, j]) ** 2))),
                                      'Monte Carlo mean, average over check days (mosquitoes)': float(mc_mean[sd_ - 1, :, j].mean()),
                                      'Monte Carlo sd, average over check days (mosquitoes)': float(mc_sd[sd_ - 1, :, j].mean())})
    COV = pd.DataFrame(cov_rows); COV.round(3).to_csv(os.path.join(out, 'band_coverage.csv'), index=False)
    RM = pd.DataFrame(rmse_rows); RM.round(3).to_csv(os.path.join(out, 'rmse_vs_monte_carlo.csv'), index=False)
    # hidden-layer table: one training run (seed 0) per number of hidden layers, same width and settings
    hl_rows = []
    for L in mc['hidden_layers']:
        net, row = (nets[0], rows[0]) if L == mc['layers'] else train(0, L)
        with torch.no_grad():
            mean, var = predict(net, ids, torch.full((len(ids),), float(h))); mean, sdv = mean.numpy(), np.sqrt(var.numpy())
        r = {'hidden layers': L, 'neurons per layer': mc['width'], 'training seconds': row['seconds'], 'final loss': row['final loss']}
        for j, nm in enumerate(['A', 'M']):
            r[f'{nm} at {h} days: mean error vs Monte Carlo (%)'] = 100 * np.mean(np.abs(mean[:, j] - mc_mean[h - 1, :, j]) / mc_mean[h - 1, :, j])
            r[f'{nm} at {h} days: sd error vs Monte Carlo (%)'] = 100 * np.mean(np.abs(sdv[:, j] - mc_sd[h - 1, :, j]) / mc_sd[h - 1, :, j])
        hl_rows.append(r)
    pd.DataFrame(hl_rows).round(4).to_csv(os.path.join(out, 'hidden_layers.csv'), index=False)
    pd.DataFrame(rows).round(4).to_csv(os.path.join(out, 'training_runs.csv'), index=False)
    x = mean_b[h - 1, :, 1].numpy(); y = mean_h[:, 1].numpy(); st = c8_test(x, y)
    pd.DataFrame([{'comparison': f'mean adults M at {h} days, network (run 0) vs sample mean of {mc["k_paths"]} paths, all start points', **st}]).round(6).to_csv(os.path.join(out, 'regression_ttest.csv'), index=False)
    # figure: the test year, first start run: sample mean and 95% band of the bank vs the network
    sel = np.where((yr0 == c['test_year']) & (np.arange(len(t0)) % R == 0))[0]; d = dates.iloc[(t0[sel] + h - 1).astype(int)].to_numpy()   # path day s ends at time t0 + s = end of day t0 + s - 1
    mb, vb = mean_b[h - 1, sel, 1].numpy(), var_b[h - 1, sel, 1].numpy(); mn, vn = mean_h[sel, 1].numpy(), var_h[sel, 1].numpy()
    fig, ax = plt.subplots(figsize=(12, 4.8))
    for lv, al in [(95, 0.15), (90, 0.25), (85, 0.4)]:
        z = Z_LEVEL[lv]; zi = {95: Z_LEVEL[90], 90: Z_LEVEL[85], 85: 0.0}[lv]; sv = np.sqrt(vn)
        ax.fill_between(d, mn + zi * sv, mn + z * sv, color='tab:blue', alpha=al, lw=0, label=f'MINN {lv}% band')
        ax.fill_between(d, mn - z * sv, mn - zi * sv, color='tab:blue', alpha=al, lw=0)
    ax.plot(d, mn, color='tab:blue', lw=1.3, label='MINN predicted mean')
    ax.plot(d, mb - Z95 * np.sqrt(vb), color='k', lw=0.7, ls='--', label=f'Random paths ({mc["k_paths"]}): 95% band')
    ax.plot(d, mb + Z95 * np.sqrt(vb), color='k', lw=0.7, ls='--'); ax.plot(d, mb, color='k', lw=0.9, label=f'Random paths ({mc["k_paths"]}): mean')
    ax.set_xlabel(f'Date ({c["test_year"]})'); ax.set_ylabel('Adult female mosquitoes M'); ax.grid(alpha=0.3)
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f'{v:,.0f}'))
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%b')); ax.legend(frameon=False, fontsize=9, loc='upper left', bbox_to_anchor=(1.01, 1))
    ax.set_title(f'{h} days ahead: MINN for the mosquito model, track {c["track"]}'); fig.tight_layout(); fig.savefig(os.path.join(out, 'minn_mosquito_band.png'), dpi=200); plt.close(fig)
    g = E[E['days ahead'] == h].groupby('variable')
    summary = {'start points (days × start runs)': int(len(t0)), 'seconds to make the path bank': round(bank_s, 1),
               f'M at {h} days: mean error vs Monte Carlo, mean of runs (%)': round(float(g.get_group('M')['mean error vs Monte Carlo (%)'].mean()), 3),
               f'M at {h} days: sd error vs Monte Carlo, mean of runs (%)': round(float(g.get_group('M')['sd error vs Monte Carlo (%)'].mean()), 2),
               f'A at {h} days: mean error vs Monte Carlo, mean of runs (%)': round(float(g.get_group('A')['mean error vs Monte Carlo (%)'].mean()), 3),
               f'A at {h} days: sd error vs Monte Carlo, mean of runs (%)': round(float(g.get_group('A')['sd error vs Monte Carlo (%)'].mean()), 2),
               f'M at {h} days, {c["test_year"]} check days: sd error (%)': round(float(g.get_group('M')['test year days only, sd error (%)'].mean()), 2),
               **{f'M at {h} days: share of Monte Carlo paths inside the {lv}% band, mean of runs (%)': round(float(COV[(COV['run'] != 'Monte Carlo own mean ± z·sd (reference)') & (COV['days ahead'] == h) & (COV['variable'] == 'M') & (COV['band level (%)'] == lv)]['share of Monte Carlo paths inside (%)'].mean()), 2) for lv in (95, 90, 85)},
               f'M at {h} days: RMSE of predicted sd vs Monte Carlo, mean of runs (mosquitoes)': round(float(RM[(RM['days ahead'] == h) & (RM['variable'] == 'M')]['RMSE of predicted sd vs Monte Carlo (mosquitoes)'].mean()), 1),
               'C8 t-test p-value (run 0 vs path bank, M)': round(float(st['p-value']), 4),
               'C7 error slope / intercept (M)': f'{st["error slope"]:.4f} / {st["error intercept"]:.1f}'}
    return {'summary': summary, 'settings_used': mc}

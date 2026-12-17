"""S08_minn_mosquito: MINN for the combined temperature + mosquito model (step ④c; professor 10 Dec §4: a network trained by
our stochastic model, weather in -> mosquito population out; DECISIONS D1, G3, P18).
Model: the mosquito plug-in (torch paths) and the temperature plug-in of the track; network: the learner plug-in chosen in the
settings (now mosquito_moment_matching_minn; DECISIONS P41).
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
import os, sys, time, importlib.util
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from plugins import context as plugin_context
from plugins.temperature.base import temperature_for

STEP = 'S08_minn_mosquito'
DEPENDS = ['S01_data', 'S02_temperature_fit', 'S04_mosquito']
PER_TRACK = True
USES = {'temperature': 'code', 'mosquito': 'run', 'learner_mosquito': 'run'}   # plug-in roles (DECISIONS P41)
MAKES = ['mosquito_start_states', 'path_bank']    # made here, before the learner is called
PROVIDES = {'minn_mosquito_check': 'file:check_vs_monte_carlo.csv'}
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
    """K random paths of the hourly equations (shape (h, N, K, 2)); now the mosquito plug-in's torch_paths
    (plugins/mosquito/vaidya_wang_allen.py, moved unchanged on 16 Dec 2026). S4 is no longer used (kept for the old call)."""
    mos = plugin_context.resolve_role(c, 'mosquito') if 'mosquito' in (c.get('plugins') or {}) else S4
    return mos.torch_paths(torch, p, c, t0, Y0, X0, h, K, gen)

def c8_test(x, y):
    from scipy import stats
    mm, c0 = np.polyfit(x, y, 1); yhat = mm * x + c0; e_slope, e_int = np.polyfit(x, y - x, 1)
    t, pv = stats.ttest_ind(x, yhat, equal_var=False)
    return {'error slope': e_slope, 'error intercept': e_int, 'fit slope m': mm, 'fit intercept c': c0, 't': t, 'p-value': pv}

def run(c, inputs, out):
    import torch
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.dates as mdates, matplotlib.ticker
    torch.set_default_dtype(torch.float64); torch.set_num_threads(max(1, os.cpu_count() or 1))
    ctx = plugin_context.Context(c, inputs, STEP, DEPENDS)
    S4 = plugin_context.resolve_role(c, 'mosquito'); learner = plugin_context.resolve_role(c, 'learner_mosquito')
    mc = quick(c); p = ctx.view(S4)['temperature_params']; h = mc['horizon']; Cc = c['mosquito']['C']
    tm = temperature_for(p, c)
    daily = ctx['daily_data']; dates = pd.to_datetime(daily['date']); n = len(daily)
    tt = np.arange(n, dtype=float); T = daily['T_mean'].to_numpy()
    smooth = tm.minn_base(p, tt)                      # temperature = base + y1 (temperature plug-in)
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
    th0 = OMEGA * (torch.tensor(t0) + tm.minn_phase(p))
    feats = torch.stack([torch.tensor(Y0[:, 0]) / tm.MINN_SCALE1, (torch.tensor(Y0[:, 1]) - p['eps_d_bar']) / 1.3,
                         torch.sin(th0), torch.cos(th0), (Cc - torch.tensor(X0[:, 0])) / (0.02 * Cc), torch.tensor(X0[:, 1]) / (4 * Cc)], 1)   # A0 is close to C: the gap C - A0 is the useful input
    X0t = torch.tensor(X0); tr_idx = np.where(train)[0]
    ctx.add('mosquito_start_states', {'feats': feats, 'X0t': X0t, 'tr_idx': tr_idx, 'h': h})
    ctx.add('path_bank', {'mean_b': mean_b, 'var_b': var_b, 'scale': scale, 'scale_s': scale_s})
    view = ctx.view(learner)                          # the learner plug-in gets only what it REQUIRES
    predict = lambda net, ids, s: learner.predict(view, net, ids, s)
    train = lambda run_id, layers=None: learner.train(view, mc, run_id, layers)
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

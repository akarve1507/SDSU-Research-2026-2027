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
import os, sys, time
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from plugins import context as plugin_context
from plugins.temperature.base import OMEGA
from plugins.learner.base import Track, MinnProblem, build, features, paths, c8_test   # shared MINN pieces (kept names)

STEP = 'S07_minn_temperature'
DEPENDS = ['S01_data', 'S02_temperature_fit']
PER_TRACK = True
Z95 = 1.959964
USES = {'temperature': 'code', 'learner_temperature_part_a': 'run', 'learner_temperature_part_b': 'run'}   # DECISIONS P41
MAKES = ['minn_problem', 'moment_reference']      # made here, before the learners are called
PROVIDES = {'minn_temperature_predictions': 'file:predictions.csv'}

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

def run(c, inputs, out):
    import torch
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.dates as mdates
    torch.set_default_dtype(torch.float64); torch.set_num_threads(max(1, os.cpu_count() or 1))
    ctx = plugin_context.Context(c, inputs, STEP, DEPENDS)
    learner_A = plugin_context.resolve_role(c, 'learner_temperature_part_a')      # Part A learner (expected value)
    learners_B = plugin_context.resolve_role(c, 'learner_temperature_part_b')     # Part B learners (mean and variance), method 1, 2, ...
    mc = quick(c); p = ctx['temperature_params']; track = Track(p, c)
    daily = ctx['daily_data']; dates = pd.to_datetime(daily['date'])
    T = daily['T_mean'].to_numpy(); OBS = daily[['T_mean', 'T_max', 'T_min']].to_numpy(); n = len(T)
    tt = np.arange(n, dtype=float); Y0 = np.stack([track.y1_obs(T, tt), daily['eps_d_obs'].to_numpy()], 1)
    years = dates.dt.year.to_numpy()
    Yt = torch.tensor(Y0)
    rows_A, rows_B, rows_C, curves, PRED = [], [], [], {}, {}
    for h in mc['horizons']:
        prob = MinnProblem(track, Y0, OBS, years, c['test_year'], h); ctx.add('minn_problem', prob); targets = prob.targets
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
                t_s = time.time()
                Ye = learner_A.fit_predict(ctx.view(learner_A), mc, h, lam, run_id)['state']   # (y1, eps_d) at t0 + h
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
        ctx.add('moment_reference', {'exact': (m1, v1, m2, v2), 'monte_carlo_mean': mcm})
        curves[('ref', h)] = (targets(m1, m2, t_end)[:, 0], v1)
        # ---- Part B: moments (Method 1 equation-forcing on the moment equations; Method 2 moment matching) ----
        for method, learner_B in enumerate(learners_B, 1):
            preds = []
            for run_id in range(mc['runs']):
                t_s = time.time()
                res = learner_B.fit_predict(ctx.view(learner_B), mc, h, method, run_id)   # mean and variance of (y1, eps_d) at t0 + h
                q = [np.ascontiguousarray(x) for x in (res['mean'][:, 0], res['var'][:, 0], res['mean'][:, 1], res['var'][:, 1])]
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
        for method in range(1, len(learners_B) + 1):
            QT, QS = PRED[(h, 'B', method)]; df[f'Part B method {method}: mean (C, average of runs)'] = QT; df[f'Part B method {method}: sd (C, average of runs)'] = QS
        pred_rows.append(df)
    pd.concat(pred_rows).round(5).to_csv(os.path.join(out, 'predictions.csv'), index=False)
    # ---- figures (last horizon): test year, real data, predicted mean and 95% band ----
    h = mc['horizons'][-1]; idx = np.arange(n - h); d = dates.iloc[idx + h].to_numpy(); sel = years[idx + h] == c['test_year']
    fig, ax = plt.subplots(figsize=(12, 4.8))
    jB = ([i for i, l in enumerate(learners_B, 1) if l.NAME == 'moment_matching_minn'] or [len(learners_B)])[0]
    mB, vB = curves[('B', h, jB)]; mX, vX = curves[('ref', h)]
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
        for method in range(1, len(learners_B) + 1):
            g = B[(B['horizon (days)'] == h) & (B['method'] == method)]
            summ[f'B, {h} d, method {method}: temperature spread (sd) error vs exact (%)'] = round(float(g['spread (sd) of temperature error vs exact (%)'].mean()), 3)
            summ[f'B, {h} d, method {method}: real day inside 95% band, all days / {ty} (%)'] = f"{g['real day inside the 95% band, all days (%)'].mean():.2f} / {g[f'real day inside the 95% band, {ty} (%)'].mean():.2f}"
        ex = B[(B['horizon (days)'] == h) & (B['method'] == 'exact moments')].iloc[0]
        summ[f'B, {h} d, exact: real day inside 95% band, all days / {ty} (%)'] = f"{ex['real day inside the 95% band, all days (%)']:.2f} / {ex[f'real day inside the 95% band, {ty} (%)']:.2f}"
    for _, r in C[C['x'] == 'exact mean'].iterrows():
        summ[f'C, {r["horizon (days)"]} d, part {r["part"]}, {r["version"]}: t-test p-value (x = exact mean)'] = round(float(r['p-value']), 4)
    return {'summary': summ, 'settings_used': mc}

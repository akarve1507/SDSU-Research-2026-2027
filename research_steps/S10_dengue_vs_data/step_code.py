"""S10_dengue_vs_data: the professor's rough dengue check (10 Dec §2; DECISIONS G2, P15, P16):
  predicted daily dengue cases = alpha * M(t), M = adult female mosquitoes from the S04 model (mean of the random runs),
  alpha = one fixed number, fitted by least squares on the training years (all years except the test year),
  compared with the real Dhaka daily cases, both columns ('Dengue Cases in dhaka' as reported; 'cases_corrected').
The band of the prediction is alpha times the 2.5-97.5% band of M. Reported: alpha, RMSE, correlation and R^2 on the
training years and on the test year, for each column. This check has a known drawback: it assumes cases follow the
mosquito numbers with no delay and no human immunity (the professor asked to state this)."""
import os, sys
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from plugins import context as plugin_context

STEP = 'S10_dengue_vs_data'
DEPENDS = ['S01_data', 'S04_mosquito']
PER_TRACK = True
USES = {}                                          # no plug-in: reads the saved outputs of S01 and S04 (DECISIONS P41)
PROVIDES = {'alpha_check': 'file:alpha_check.csv'}
COLUMNS = {'Dengue Cases in dhaka': 'dengue_cases_dhaka', 'cases_corrected': 'dengue_cases_corrected'}

def settings(c):
    return {k: c.get(k) for k in ['dengue_column', 'test_year']}

def fit_alpha(M, y):
    ok = ~np.isnan(y); return float((M[ok] @ y[ok]) / (M[ok] @ M[ok]))   # least squares through 0: y = alpha * M

def scores(pred, y):
    ok = ~np.isnan(y); p, q = pred[ok], y[ok]
    r = float(np.corrcoef(p, q)[0, 1]) if p.std() > 0 and q.std() > 0 else float('nan')
    return {'days': int(ok.sum()), 'RMSE (cases)': float(np.sqrt(np.mean((p - q) ** 2))), 'correlation': r,
            'R^2': float(1 - np.sum((q - p) ** 2) / np.sum((q - q.mean()) ** 2)), 'real total': float(q.sum()), 'predicted total': float(p.sum())}

def run(c, inputs, out):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.dates as mdates
    ctx = plugin_context.Context(c, inputs, STEP, DEPENDS)
    daily = ctx['daily_data']; dates = pd.to_datetime(daily['date']); years = dates.dt.year.to_numpy()
    mos = ctx['mosquito_daily_adults']
    assert (mos['date'].to_numpy() == daily['date'].to_numpy()).all(), 'S04 and S01 dates differ'
    M = mos['M random mean (seed 1)'].to_numpy(); M_lo = mos['M random 2.5%'].to_numpy(); M_hi = mos['M random 97.5%'].to_numpy()
    train = years != c['test_year']; rows, preds = [], {}
    for name, col in COLUMNS.items():
        y = daily[col].to_numpy(dtype=float); a = fit_alpha(M[train], y[train]); pred = a * M; preds[name] = (a, pred, y)
        for part, mask in [('training years', train), (str(c['test_year']), ~train), ('all years', np.ones_like(train))]:
            rows.append({'dengue column': name, 'alpha (cases per adult mosquito)': a, 'period': part, **scores(pred[mask], y[mask])})
    tab = pd.DataFrame(rows); tab.round(6).to_csv(os.path.join(out, 'alpha_check.csv'), index=False)
    pd.DataFrame({'date': daily['date'], 'M (mean of random runs, seed 1)': M,
                  **{f'predicted cases, {n} (alpha x M)': preds[n][1] for n in COLUMNS},
                  **{f'real cases, {n}': preds[n][2] for n in COLUMNS}}).round(4).to_csv(os.path.join(out, 'predicted_cases.csv'), index=False)
    fig, axes = plt.subplots(len(COLUMNS), 1, figsize=(12, 8), sharex=True)
    for ax, name in zip(axes, COLUMNS):
        a, pred, y = preds[name]
        ax.fill_between(dates, a * M_lo, a * M_hi, color='tab:orange', alpha=0.3, lw=0, label='α × M, 95% band of M')
        ax.plot(dates, pred, color='tab:orange', lw=1.2, label=f'Predicted: α × M (α fitted on all years except {c["test_year"]})')
        ax.plot(dates, y, color='k', lw=0.7, label=f'Real daily cases ({name})')
        ax.set_ylabel('Dengue cases per day'); ax.grid(alpha=0.3); ax.legend(frameon=False, fontsize=9, loc='upper left', bbox_to_anchor=(1.01, 1))
        ax.set_title(f'{name}')
    axes[-1].set_xlabel('Date (2022-2024)'); axes[-1].xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
    fig.suptitle(f'Rough dengue check: cases = α × adult mosquitoes, track {c["track"]}'); fig.tight_layout()
    fig.savefig(os.path.join(out, 'alpha_check.png'), dpi=200); plt.close(fig)
    summary = {}
    for name in COLUMNS:
        g = tab[tab['dengue column'] == name].set_index('period')
        summary[f'{name}: alpha (cases per adult mosquito per day)'] = float(f'{g["alpha (cases per adult mosquito)"].iloc[0]:.6g}')
        for part in ['training years', str(c['test_year'])]:
            summary[f'{name}, {part}: correlation / R^2'] = f'{g.loc[part, "correlation"]:.3f} / {g.loc[part, "R^2"]:.3f}'
            summary[f'{name}, {part}: real / predicted total cases'] = f'{g.loc[part, "real total"]:,.0f} / {g.loc[part, "predicted total"]:,.0f}'
    return {'summary': summary, 'rows': tab.to_dict(orient='records')}

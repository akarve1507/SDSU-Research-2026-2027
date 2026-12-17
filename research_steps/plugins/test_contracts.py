"""Contract tests for every registered plug-in (DECISIONS P41). Plain python, no test framework:
    python research_steps/plugins/test_contracts.py
Checks, for every plug-in: it follows its slot's contract (base class, REQUIRES / PROVIDES / SETTINGS declared, names known),
it returns the right shapes and units on a small input, the settings choose existing plug-ins, every REQUIRES name can be
given to every step, and a missing input stops the run with the expected message (and a preparation plug-in fixes it)."""
import os, sys, copy, time, types
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); STEPS = os.path.dirname(HERE); ROOT = os.path.dirname(STEPS)
sys.path.insert(0, STEPS)
import common, run as runner
from plugins import registry, context
from plugins.data.base import DataAdapter, COLUMNS
from plugins.temperature.base import TemperatureModel
from plugins.mosquito.base import MosquitoModel
from plugins.learner.base import TemperatureLearner, MosquitoLearner, Track, MinnProblem
from plugins.dengue.base import DengueModel
from plugins.prepare.base import Preparation

BASES = {'data': DataAdapter, 'temperature': TemperatureModel, 'mosquito': MosquitoModel,
         'learner': (TemperatureLearner, MosquitoLearner), 'dengue': DengueModel, 'prepare': Preparation}
RESULTS = []

def check(name, cond, detail=''):
    RESULTS.append((name, bool(cond), detail)); print(('PASS ' if cond else 'FAIL ') + name + (f'  ({detail})' if detail and not cond else ''))

def small_cfg(track, warmup=10):
    c = common.track_cfg(common.load_config(), track); c['root'] = ROOT; c['warmup_days'] = warmup; return c

def main():
    import torch
    torch.set_default_dtype(torch.float64)
    cfg = common.load_config(); tracks = list(cfg['tracks'])
    plugs = registry.list_plugins()
    # 1. declarations
    for slot in registry.SLOTS:
        check(f'slot {slot}: at least one plug-in', any(p['slot'] == slot for p in plugs))
    for r in plugs:
        p = registry.get(r['slot'], r['name']); tag = f"{r['slot']} '{r['name']}'"
        check(f'{tag}: follows the {r["slot"]} contract (base class)', isinstance(p, BASES[r['slot']]))
        for a in ('REQUIRES', 'PROVIDES', 'SETTINGS'):
            check(f'{tag}: declares {a} as a list', isinstance(getattr(p, a, None), (list, tuple)))
        unknown = [n for n in list(p.REQUIRES) + list(p.PROVIDES) if n not in context.NAMES]
        check(f'{tag}: REQUIRES and PROVIDES use standard names', not unknown, f'unknown: {unknown}')
        check(f'{tag}: has a description, date added and source', r['what'] and r['added'] and r['source'])
        check(f'{tag}: its files exist', all(os.path.exists(f) for f in registry.files_of(p)) and os.path.exists(p.FILE))
    # 2. settings choose existing plug-ins; their settings sections exist; every REQUIRES can be given
    mods = {s: runner.load_step(s)[0] for s in runner.ORDER}
    for t in tracks + ['common']:
        c = common.track_cfg(cfg, t)
        for role, names in (c.get('plugins') or {}).items():
            for n in (names if isinstance(names, list) else [names]):
                try:
                    p = registry.find(n) if role != 'prepare' else registry.get('prepare', n); ok = True
                except KeyError: ok = False; p = None
                check(f'settings [{t}]: {role} -> {n} is registered', ok)
                if p is not None:
                    miss = [k for k in p.SETTINGS if k not in c and not (k == 'sin_limit' and t == 'common')]
                    if t != 'common': check(f'settings [{t}]: settings sections of {n} exist', not miss, f'missing {miss}')
    for s in runner.ORDER:
        for t in (tracks if mods[s].PER_TRACK else ['common']):
            msgs = context.check_step(s, mods, common.track_cfg(cfg, t), runner.ORDER)
            check(f'{s} [{t}]: every plug-in REQUIRES name is provided', not msgs, '; '.join(msgs))
        for n in getattr(mods[s], 'PROVIDES', {}):
            check(f'{s}: PROVIDES {n} is a standard name', n in context.NAMES)
    # 3. data
    for r in registry.list_plugins('data'):
        daily = registry.get('data', r['name']).load(small_cfg(tracks[0]))
        check(f"data '{r['name']}': returns the standard columns", list(daily.columns[:len(COLUMNS)]) == COLUMNS or set(COLUMNS) <= set(daily.columns))
        check(f"data '{r['name']}': temperatures in °C (between 0 and 45)", daily[['T_mean', 'T_max', 'T_min']].stack().between(0, 45).all())
        check(f"data '{r['name']}': sorted by date, one row per day", pd.to_datetime(daily['date']).diff().dropna().eq(pd.Timedelta(days=1)).all())
    daily = registry.get('data', cfg['common']['plugins']['data']).load(small_cfg(tracks[0]))
    years = pd.to_datetime(daily['date']).dt.year.to_numpy()
    # 4. temperature
    params = {}
    for r in registry.list_plugins('temperature'):
        tm = registry.get('temperature', r['name']); tag = f"temperature '{r['name']}'"
        track = [t for t in tracks if cfg['tracks'][t].get('plugins', {}).get('temperature') == r['name']]
        c = small_cfg(track[0] if track else tracks[0]); c['temperature_model'] = tm.MODEL_ID; c['plugins'] = dict(c['plugins'], temperature=r['name'])
        c.setdefault('sin_limit', 0.1); c.setdefault('temperature_dt_days', 1)
        p = tm.fit(c, daily, np.ones(len(daily), bool)); params[r['name']] = (p, c)
        check(f'{tag}: fit gives numbers and its MODEL_ID', p['temperature_model'] == tm.MODEL_ID and all(np.isfinite(v) for v in p.values() if isinstance(v, float)))
        t = np.arange(30, dtype=float); S = tm.smooth_curve(p, t)
        check(f'{tag}: smooth curve shape and °C', S.shape == (30,) and 10 < S.mean() < 40)
        sim = tm.simulate_daily_mean(p, c, 30, 4, 1)
        check(f'{tag}: simulate_daily_mean shape (days, runs) and °C', sim.shape == (30, 4) and 0 < sim.mean() < 45)
        check(f'{tag}: same seed gives the same runs', np.array_equal(sim, tm.simulate_daily_mean(p, c, 30, 4, 1)))
        st = tm.hourly_start(p, c, 3, 1 / 24); T = tm.hourly_T(p, st, 0.0, True); rng = np.random.default_rng(0)
        tm.hourly_step(p, st, 1 / 24, np.sqrt(1 / 24), rng, 3, True, True)
        check(f'{tag}: hourly model shape and °C', np.shape(T) == (3,) and 0 < np.mean(T) < 45)
        aux = tm.torch_setup(p, c, 1 / 24); tt = torch.zeros(3); y1 = torch.zeros(3)
        Tt = tm.torch_T(p, aux, tt, y1, tm.torch_dn(p, torch.ones(3), tt, torch), torch)
        y1n = tm.torch_y1_step(p, c, aux, y1, 1 / 24, np.sqrt(1 / 24), torch.Generator().manual_seed(0), 3, torch)
        check(f'{tag}: torch hourly model shapes', tuple(Tt.shape) == (3,) and tuple(y1n.shape) == (3,))
        a, k = tm.ak(p, c.get('sin_limit', 0.1), np.arange(5.0), np)
        check(f'{tag}: linear form a(t), k(t) shapes', np.shape(a) == (5,) and np.shape(k) == (5,))
    # 5. mosquito
    for r in registry.list_plugins('mosquito'):
        mos = registry.get('mosquito', r['name']); tag = f"mosquito '{r['name']}'"
        for tname, (p, c) in params.items():
            A, M, T = mos.simulate(p, c, 2, 1, n_days=5)
            check(f'{tag} with {tname}: shapes (days, runs), numbers >= 0, °C', A.shape == M.shape == T.shape == (5, 2) and (A >= 0).all() and (M >= 0).all() and 10 < T.mean() < 45)
            Tg = np.linspace(15, 35, 5)
            check(f'{tag}: rates are positive arrays', all(np.shape(f(Tg)) == (5,) and (f(Tg) > 0).all() for f in (mos.delta, mos.theta, mos.mu_a, mos.mu_m)))
    p, c = params['one_wave']
    a = registry.get('mosquito', 'vaidya_wang_smooth').simulate(p, c, 1, 0, n_days=5)
    b = registry.get('mosquito', 'vaidya_wang_allen').simulate(p, c, 1, 0, False, False, False, n_days=5)
    check("mosquito 'vaidya_wang_smooth' = 'vaidya_wang_allen' with no randomness", all(np.array_equal(x, y) for x, y in zip(a, b)))
    # 6. temperature learners: tiny problem
    mc = dict(cfg['common']['minn']); mc.update(iters=3, batch=8, n_col=2, k_paths=4, width=8, layers=1)
    for tname, (p, c) in params.items():
        track = Track(p, c); n = 40; T = daily['T_mean'].to_numpy()[:n]; tt = np.arange(n, dtype=float)
        Y0 = np.stack([track.y1_obs(T, tt), daily['eps_d_obs'].to_numpy()[:n]], 1); OBS = daily[['T_mean', 'T_max', 'T_min']].to_numpy()[:n]
        ctx = context.Context(c, {}, 'test', []); ctx.add('minn_problem', MinnProblem(track, Y0, OBS, years[:n], 2023, 1))
        for r in registry.list_plugins('learner'):
            L = registry.get('learner', r['name'])
            if not isinstance(L, TemperatureLearner): continue
            out = L.fit_predict(ctx.view(L), mc, 1, 1.0 if L.KIND == 'expected_value' else 1, 0)
            if L.KIND == 'expected_value':
                ok = set(out) == {'state'} and out['state'].shape == (n - 1, 2)
            else:
                ok = set(out) == {'mean', 'var'} and out['mean'].shape == out['var'].shape == (n - 1, 2) and (out['var'] >= 0).all()
            check(f"learner '{r['name']}' with {tname}: output contract ({L.KIND})", ok)
    # 7. mosquito learner: tiny path bank
    for r in registry.list_plugins('learner'):
        L = registry.get('learner', r['name'])
        if not isinstance(L, MosquitoLearner): continue
        N, h = 20, 2; g = torch.Generator().manual_seed(0)
        ctx = context.Context(c, {}, 'test', [])
        ctx.add('mosquito_start_states', {'feats': torch.randn(N, 6, generator=g), 'X0t': 1000 + 10 * torch.rand(N, 2, generator=g), 'tr_idx': np.arange(N), 'h': h})
        ctx.add('path_bank', {'mean_b': 1000 + torch.rand(h, N, 2, generator=g), 'var_b': 1 + torch.rand(h, N, 2, generator=g), 'scale': torch.ones(2), 'scale_s': torch.ones(h, 2)})
        mcm = dict(cfg['common']['minn_mosquito']); mcm.update(iters=3, batch=8, width=8, layers=1)
        net, row = L.train(ctx.view(L), mcm, 0)
        mean, var = L.predict(ctx.view(L), net, torch.arange(5), torch.full((5,), 2.0))
        check(f"learner '{r['name']}': output contract (mean, var of A and M)", tuple(mean.shape) == tuple(var.shape) == (5, 2) and bool((var >= 0).all()) and {'run', 'seconds', 'final loss'} <= set(row))
    # 8. dengue models: small warm-up
    p, c = params['one_wave']
    mos = registry.get('mosquito', cfg['common']['plugins']['mosquito'])
    for r in registry.list_plugins('dengue'):
        dm = registry.get('dengue', r['name']); M = dm.model(c, name=f'test_{r["name"]}') if r['name'] != 'vaidya_wang_table21' else dm.model(c)
        d = dict(cfg['common']['dengue']); d.update(cfg['common'].get('dengue_mordecai', {}))
        t0 = time.time(); x = M.simulate(mos, p, c, d, [10.0, 20.0], [0.5, 0.9])
        check(f"dengue '{r['name']}': simulate shape (days, parameter sets), numbers >= 0", x.shape == (M.N_DAYS, 2) and (x >= 0).all(), f'{time.time() - t0:.0f} s')
    # 9. preparation plug-ins
    for r in registry.list_plugins('prepare'):
        pp = registry.get('prepare', r['name']); ctx = context.Context(c, {}, 'test', [])
        ctx.add('daily_data', daily); ctx.add('temperature_params', p); ctx.add('temperature_model', registry.get('temperature', 'one_wave'))
        c2 = dict(c); c2['band_runs'] = 3
        made = pp.make(ctx.view(pp), c2)
        check(f"prepare '{r['name']}': returns exactly its PROVIDES", set(made) == set(pp.PROVIDES))
    # 10. a plug-in that needs an input nobody provides stops the run with a clear message; a preparation plug-in fixes it
    class NeedsWeekly(TemperatureLearner):
        """test only"""
        KIND = 'moments'; REQUIRES = ['minn_problem', 'weekly_cases']; ADDED = 'test'; SOURCE = 'test'
        def fit_predict(self, view, mc, h, setting, run_id): return {}
    registry.register('learner', 'test_needs_weekly')(NeedsWeekly)
    try:
        c3 = common.track_cfg(cfg, tracks[0]); c3['plugins']['learner_temperature_part_b'] = ['moment_matching_minn', 'test_needs_weekly']
        msgs = context.check_step('S07_minn_temperature', mods, c3, runner.ORDER)
        want = "learner 'test_needs_weekly' needs 'weekly_cases', which no earlier slot provides; add a plug-in or a preparation step that provides 'weekly_cases'"
        check('missing input: the check stops with the expected message', any(want in m for m in msgs), str(msgs))
        c3['plugins']['prepare'] = ['weekly_cases']
        check('missing input: the preparation plug-in weekly_cases fixes it', not context.check_step('S07_minn_temperature', mods, c3, runner.ORDER))
        ctx = context.Context(c3, {}, 'test', []); ctx.add('minn_problem', 'x'); ctx.add('daily_data', daily)
        v = ctx.view(registry.get('learner', 'test_needs_weekly'))
        check('missing input: the context makes weekly_cases when asked', isinstance(v['weekly_cases'], pd.DataFrame))
        try: v['daily_data']; leaked = True
        except KeyError: leaked = False
        check('a plug-in cannot read names it does not list in REQUIRES', not leaked)
    finally:
        registry._PLUGINS['learner'].pop('test_needs_weekly', None)
    # 10b. preparation plug-ins: chosen in the settings, they are given only to the steps that need them (every step, both tracks)
    for prep in (['temperature_paths'], ['weekly_cases'], ['weekly_cases', 'temperature_paths']):
        for t in tracks:
            for s in runner.ORDER:
                tt = t if mods[s].PER_TRACK else 'common'
                c4 = common.track_cfg(cfg, tt); c4['plugins'] = dict(c4.get('plugins') or {}, prepare=prep)
                msgs = context.check_step(s, mods, c4, runner.ORDER)
                check(f'prepare {prep} [{tt}] {s}: the check passes', not msgs, '; '.join(msgs))
                c0 = common.track_cfg(cfg, tt)
                check(f'prepare {prep} [{tt}] {s}: an unused preparation plug-in does not change what the step uses',
                      context.needed_preparations(mods[s], c4) == [] and context.plugin_files(mods[s], c4) == context.plugin_files(mods[s], c0)
                      and context.plugin_names(mods[s], c4) == context.plugin_names(mods[s], c0))
    # 10c. README section 6, worked example 3: a learner that needs temperature_paths, fixed by prepare: [temperature_paths]
    class PathLearner(TemperatureLearner):
        """test only"""
        KIND = 'moments'; REQUIRES = ['minn_problem', 'temperature_paths']; ADDED = 'test'; SOURCE = 'test'
        def fit_predict(self, view, mc, h, setting, run_id): return {}
    registry.register('learner', 'test_path_learner')(PathLearner)
    try:
        for t in tracks:
            c5 = common.track_cfg(cfg, t); c5['plugins']['learner_temperature_part_b'] = ['moment_matching_minn', 'test_path_learner']
            msgs = context.check_step('S07_minn_temperature', mods, c5, runner.ORDER)
            check(f'README example 3 [{t}]: without the preparation plug-in the check stops', any("needs 'temperature_paths'" in m for m in msgs), str(msgs))
            c5['plugins']['prepare'] = ['temperature_paths']
            bad = [m for s in runner.ORDER for m in context.check_step(s, mods, dict(c5) if mods[s].PER_TRACK else dict(common.track_cfg(cfg, 'common'), plugins=dict(cfg['common']['plugins'], prepare=['temperature_paths'])), runner.ORDER)]
            check(f'README example 3 [{t}]: with prepare: [temperature_paths] the check passes for every step', not bad, '; '.join(bad))
            check(f'README example 3 [{t}]: temperature_paths is part of S07 only', [p.NAME for p in context.needed_preparations(mods['S07_minn_temperature'], c5)] == ['temperature_paths']
                  and all(not context.needed_preparations(mods[s], c5) for s in runner.ORDER if s != 'S07_minn_temperature'))
    finally:
        registry._PLUGINS['learner'].pop('test_path_learner', None)
    # 10d. switching a role to another plug-in in the same file changes the step's fingerprint (it reruns)
    s04, s04_path = runner.load_step('S04_mosquito')
    def fp_of(cc):
        return common.fingerprint(s04_path, s04.settings(cc), ['x'], [], context.plugin_files(s04, cc), context.plugin_settings(s04, cc), context.plugin_names(s04, cc))
    ca = common.track_cfg(cfg, tracks[0]); cb = common.track_cfg(cfg, tracks[0]); cb['plugins'] = dict(cb['plugins'], mosquito='vaidya_wang_smooth')
    check('vaidya_wang_allen and vaidya_wang_smooth share one file', registry.get('mosquito', 'vaidya_wang_allen').FILE == registry.get('mosquito', 'vaidya_wang_smooth').FILE)
    check('switching mosquito to another plug-in in the same file changes the S04 fingerprint', fp_of(ca) != fp_of(cb))
    check('the same settings give the same fingerprint', fp_of(ca) == fp_of(common.track_cfg(cfg, tracks[0])))
    # 10e. a misspelt plug-in name gives a clear message, not a Python error
    c6 = common.track_cfg(cfg, tracks[0]); c6['plugins'] = dict(c6['plugins'], mosquito='vaidya_wang_alen')
    try: msgs = context.check_step('S04_mosquito', mods, c6, runner.ORDER); ok = any("vaidya_wang_alen" in m for m in msgs)
    except Exception as e: ok = False; msgs = [repr(e)]
    check('a misspelt plug-in name gives a clear message', ok, str(msgs))
    c6 = common.track_cfg(cfg, tracks[0]); c6['plugins'] = dict(c6['plugins'], prepare=['weekly_case'])
    try: msgs = context.check_step('S04_mosquito', mods, c6, runner.ORDER); ok = any("weekly_case" in m for m in msgs)
    except Exception as e: ok = False; msgs = [repr(e)]
    check('a misspelt preparation plug-in name gives a clear message', ok, str(msgs))
    # 10f. the standard names are outside every fingerprint (adding one reruns nothing)
    nf = os.path.join(HERE, 'names.py')
    check('names.py is in no step fingerprint', all(nf not in context.plugin_files(mods[s], common.track_cfg(cfg, t if mods[s].PER_TRACK else 'common')) for s in runner.ORDER for t in tracks))
    # 11. old names kept for code outside the steps (presentations/2026-12-17-proposal build scripts)
    s03 = runner.load_step('S03_temperature_check')[0]
    p1, c1 = params['one_wave']
    check('S03 simulate_daily_mean / smooth_curve still work with saved-manifest settings (no plugins key)',
          np.array_equal(s03.simulate_daily_mean(p1, {k: v for k, v in c1.items() if k != 'plugins'}, 30, 3, 1), registry.get('temperature', 'one_wave').simulate_daily_mean(p1, c1, 30, 3, 1))
          and np.array_equal(s03.smooth_curve(p1, np.arange(5.0)), registry.get('temperature', 'one_wave').smooth_curve(p1, np.arange(5.0))))
    nf = sum(not ok for _, ok, _ in RESULTS)
    print(f'\n{len(RESULTS) - nf} of {len(RESULTS)} checks PASS' + ('' if not nf else f', {nf} FAIL'))
    return nf == 0

if __name__ == '__main__':
    sys.exit(0 if main() else 1)

"""S02_temperature_fit: fit the temperature model of each track from the daily data.
The model is the temperature plug-in chosen for the track (DECISIONS P41): one_wave = the current model (docs/02, Eq. 9-11);
two_waves = two-sine seasonal curve + OU anomaly X (DECISIONS P7). The day-night part (Eq. 11) is fitted the same way in both
tracks (plugins/temperature/base.py). The fitting code is in plugins/temperature/<name>.py (moved unchanged on 16 Dec 2026;
the old file is in research_steps/archive/pre_plugin_2026-12-16/)."""
import os, sys, json
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from plugins import context as plugin_context
from plugins.temperature.base import OMEGA, temperature_for

STEP = 'S02_temperature_fit'
DEPENDS = ['S01_data']
PER_TRACK = True
USES = {'temperature': 'run'}
PROVIDES = {'temperature_params': 'results:params_all_years', 'temperature_params_train': 'results:params_without_test_year',
            'temperature_model': 'plugin:temperature'}

def settings(c):
    keys = ['temperature_model', 'sin_limit', 'day_night', 'test_year']
    return {k: c.get(k) for k in keys}

# ---- kept for code outside the steps (same names and results as before 16 Dec 2026) ----
def fit_one_wave(T, t, years, mask, sin_limit):
    from plugins import registry
    return registry.get('temperature', 'one_wave').fit_one_wave(T, t, years, mask, sin_limit)

def fit_two_waves(T, t, mask):
    from plugins import registry
    return registry.get('temperature', 'two_waves').fit_two_waves(T, t, mask)

def seasonal_two_waves(p, t):
    from plugins import registry
    return registry.get('temperature', 'two_waves').smooth_curve(p, t)

def seasonal_one_wave(p, t):
    from plugins import registry
    return registry.get('temperature', 'one_wave').smooth_curve(p, t)

def fit_day_night(eps_obs, mask):
    from plugins import registry
    return registry.get('temperature', 'one_wave').fit_day_night(eps_obs, mask)

def fit(c, daily, mask):
    """The track's temperature plug-in: its own part, then the day-night part (Eq. 11)."""
    tm = plugin_context.resolve_role(c, 'temperature') if 'temperature' in (c.get('plugins') or {}) else temperature_for({'temperature_model': c['temperature_model']})
    return tm.fit(c, daily, mask)

def run(c, inputs, out):
    ctx = plugin_context.Context(c, inputs, STEP, DEPENDS)
    daily = ctx.view(plugin_context.resolve_role(c, 'temperature'))['daily_data']   # the plug-in gets only what it REQUIRES
    years = pd.to_datetime(daily['date']).dt.year.to_numpy()
    p_all = fit(c, daily, np.ones(len(daily), bool))
    p_train = fit(c, daily, years != c['test_year'])
    keys = [k for k in p_all if not isinstance(p_all[k], (list, str))]
    summary = {f'{k} (fit on all years)': round(p_all[k], 6) for k in keys}
    summary.update({f'{k} (fit without {c["test_year"]})': round(p_train[k], 6) for k in keys})
    return {'summary': summary, 'params_all_years': p_all, 'params_without_test_year': p_train}


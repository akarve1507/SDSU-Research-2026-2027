"""S01_data: read the data with the data plug-in chosen in the settings (now: dhaka_2022_2024) and write one clean daily
table (track-independent). The table follows the data slot contract (plugins/data/base.py)."""
import os, sys
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from plugins import context as plugin_context

STEP = 'S01_data'
DEPENDS = []
PER_TRACK = False
USES = {'data': 'run'}                                  # plug-in roles (DECISIONS P41): the data source
PROVIDES = {'daily_data': 'file:daily_data.csv'}

def settings(c):
    return {'data_file': c['data_file']}

def load_daily(path):
    """Kept for code outside the steps: the Dhaka file reader, now in plugins/data/dhaka_2022_2024.py."""
    from plugins.data.dhaka_2022_2024 import load_daily as f
    return f(path)

def run(c, inputs, out):
    data = plugin_context.resolve_role(c, 'data')          # the data plug-in chosen in the settings
    daily = data.load(c)
    daily.to_csv(os.path.join(out, 'daily_data.csv'), index=False)
    d = pd.to_datetime(daily['date'])
    summary = {'days': len(daily), 'first day': daily['date'].iloc[0], 'last day': daily['date'].iloc[-1],
               'missing days in the date range': int(len(pd.date_range(d.iloc[0], d.iloc[-1])) - len(daily)),
               'missing temperature values': int(daily[['T_mean', 'T_max', 'T_min']].isna().sum().sum()),
               'mean of daily mean (C)': round(daily['T_mean'].mean(), 6),
               'mean day-night amplitude (C)': round(daily['eps_d_obs'].mean(), 6),
               'days with dengue cases (Dengue Cases in dhaka)': int(daily['dengue_cases_dhaka'].notna().sum()),
               'days with dengue cases (cases_corrected)': int(daily['dengue_cases_corrected'].notna().sum())}
    return {'summary': summary}

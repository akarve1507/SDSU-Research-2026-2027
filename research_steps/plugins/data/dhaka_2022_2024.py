"""Dhaka daily weather and dengue file 2022-2024 (data/dhaka_weather_dengue_2022_2024.xlsx). Code moved unchanged from
research_steps/S01_data/step_code.py (load_daily) on 16 Dec 2026 (DECISIONS P41)."""
import os
import pandas as pd
from plugins.registry import register
from plugins.data.base import DataAdapter

def load_daily(path):
    df = pd.read_excel(path)
    df['datetime'] = pd.to_datetime(df['datetime'])
    df = df.sort_values('datetime').reset_index(drop=True)
    f2c = lambda x: (x - 32) * 5 / 9                       # the file stores temperatures in deg F
    out = pd.DataFrame({'date': df['datetime'].dt.strftime('%Y-%m-%d'),
                        'T_mean': f2c(df['temp']), 'T_max': f2c(df['tempmax']), 'T_min': f2c(df['tempmin'])})
    out['eps_d_obs'] = (out['T_max'] - out['T_min']) / 2  # observed day-night amplitude (docs/02, Eq. 11)
    out['dengue_cases_dhaka'] = df['Dengue Cases in dhaka']
    out['dengue_cases_corrected'] = df['cases_corrected']
    return out

@register('data', 'dhaka_2022_2024')
class Dhaka2022to2024(DataAdapter):
    """Dhaka xlsx (columns datetime, temp, tempmax, tempmin in °F, 'Dengue Cases in dhaka', cases_corrected), °F -> °C."""
    ADDED = '2026-12-13 (S01); plug-in 2026-12-16'
    SOURCE = 'DECISIONS P8, P15 (both dengue columns)'

    def load(self, cfg):
        return load_daily(os.path.join(cfg['root'], cfg['data_file']))

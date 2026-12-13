"""S01_data: read the Dhaka data file and write one clean daily table (track-independent)."""
import os
import numpy as np, pandas as pd

STEP = 'S01_data'
DEPENDS = []
PER_TRACK = False

def settings(c):
    return {'data_file': c['data_file']}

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

def run(c, inputs, out):
    daily = load_daily(os.path.join(c['root'], c['data_file']))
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

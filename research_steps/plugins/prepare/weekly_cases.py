"""Preparation `weekly_cases`: real dengue cases per week (weeks of 7 days from 1 Jan 2022, as S09), both columns, with a
flag for complete weeks (no missing day). Not used by the current steps; ready for a new model that needs weekly cases."""
import numpy as np, pandas as pd
from plugins.registry import register
from plugins.prepare.base import Preparation

@register('prepare', 'weekly_cases')
class WeeklyCases(Preparation):
    """Weekly dengue cases (both columns) from the daily table, with complete-week flags."""
    REQUIRES = ['daily_data']
    PROVIDES = ['weekly_cases']
    ADDED = '2026-12-16'
    SOURCE = 'DECISIONS P41 (example of a preparation plug-in)'

    def make(self, view, c):
        daily = view['daily_data']; week = np.arange(len(daily)) // 7
        out = pd.DataFrame({'week': np.arange(week.max() + 1)})
        out['week ending'] = [daily['date'].iloc[min(7 * w + 6, len(daily) - 1)] for w in out['week']]
        out['days'] = np.bincount(week)
        for col in ['dengue_cases_dhaka', 'dengue_cases_corrected']:
            v = daily[col].to_numpy(float); miss = np.isnan(v)
            out[col] = np.bincount(week, weights=np.where(miss, 0.0, v)); out[col + ' complete'] = (np.bincount(week, weights=miss.astype(float)) == 0) & (out['days'] == 7)
        return {'weekly_cases': out}

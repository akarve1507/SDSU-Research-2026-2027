"""Data slot contract (DECISIONS P41).

A data plug-in reads one data source and RETURNS the standard daily table (a pandas DataFrame), one row per day, sorted by date:
    date (text 'YYYY-MM-DD'), T_mean, T_max, T_min (°C), eps_d_obs = (T_max - T_min) / 2 (°C),
    dengue_cases_dhaka, dengue_cases_corrected (cases per day; empty where missing)
Later steps read only these columns, so a new data source never changes them.
"""
from abc import ABC, abstractmethod

COLUMNS = ['date', 'T_mean', 'T_max', 'T_min', 'eps_d_obs', 'dengue_cases_dhaka', 'dengue_cases_corrected']

class DataAdapter(ABC):
    REQUIRES = []                 # named inputs from the context (a data plug-in starts the chain: none)
    PROVIDES = ['daily_data']
    SETTINGS = ['data_file']      # its settings in config/tracks.yaml
    ADDED = ''; SOURCE = ''

    @abstractmethod
    def load(self, cfg):
        """cfg: the track settings (cfg['root'] = repo folder). Returns the standard daily table."""

"""Preparation `temperature_paths`: random daily mean temperature paths of the track's temperature plug-in
(simulate_daily_mean with the fitted values of all years; `band_runs` runs, seed 1, as S03). Not used by the current steps;
ready for a new learner that trains on simulated paths."""
from plugins.registry import register
from plugins.prepare.base import Preparation

@register('prepare', 'temperature_paths')
class TemperaturePaths(Preparation):
    """Random daily mean temperature paths (°C), shape (days, runs), from the track's temperature model."""
    REQUIRES = ['temperature_params', 'temperature_model', 'daily_data']
    PROVIDES = ['temperature_paths']
    SETTINGS = ['band_runs', 'warmup_days']
    ADDED = '2026-12-16'
    SOURCE = 'DECISIONS P41 (example of a preparation plug-in)'

    def make(self, view, c):
        p = view['temperature_params']; tm = view['temperature_model']; n = len(view['daily_data'])
        return {'temperature_paths': tm.simulate_daily_mean(p, c, n, c['band_runs'], 1)}

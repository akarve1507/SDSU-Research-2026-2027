"""Dengue slot contract (DECISIONS P41).

A dengue plug-in is one version of the full dengue model (Vaidya and Wang Eq. 2.1: A, Ms, Me, Mi; Hs, He, Hi, Hr).
model(c, name=None, **options) RETURNS a model module (a fresh private copy where the version changes code) with
  simulate(MOS, p, c, d, ratio, s0, rng=None, imports=None, adults=False)
      MOS = the mosquito plug-in (rates delta, theta, mu_a, mu_m); p = fitted temperature values; d = dengue settings;
      ratio, s0 = arrays of equal length G (C / N_H and the not-immune share at the start);
      -> daily new infectious humans (He -> Hi plus imports), shape (1096, G); with adults=True also the end-of-day adult
         female mosquitoes per person, shape (1096, G).
  N_DAYS, and the dengue rates gamma_m(T), beta_m(T), beta_h(T).
The fit, the random version, the bands and the tables are made by the S09 step (research_steps/S09_dengue_model/step_code.py),
so a new dengue version never changes them.
"""
import os, importlib.util
from abc import ABC, abstractmethod

class DengueModel(ABC):
    REQUIRES = ['temperature_params_train', 'temperature_model', 'mosquito_model']
    PROVIDES = ['daily_new_infections']
    SETTINGS = ['dengue', 'mosquito', 'warmup_days']
    ADDED = ''; SOURCE = ''

    @abstractmethod
    def model(self, c, name=None, **options): ...

def load_copy(name, rel):
    """A fresh private copy of a plug-in file (relative to research_steps/plugins/), so a version can change its code
    without changing the original."""
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), rel)
    spec = importlib.util.spec_from_file_location(name, path); mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod); return mod

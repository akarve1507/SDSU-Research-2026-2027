"""Mosquito slot contract (DECISIONS P41).

A mosquito plug-in is a model of the aquatic stage A and the adult females M driven by the track's temperature plug-in.
What it must give (the output contract):
  rates delta(T), theta(T), mu_a(T), mu_m(T) (per day; numpy arrays in, arrays out) - also used by the dengue models
  simulate(p, c, n_runs, seed, random_T=True, random_dn=True, random_mosq=True, n_days=1096)
      -> (A, M, T): end-of-day aquatic A, end-of-day adults M and daily mean temperature (°C), each shape (n_days, n_runs),
         days 1 Jan 2022 - 31 Dec 2024 after the warm-up year. All flags False = the smooth run (no randomness).
"""
from abc import ABC, abstractmethod

N_DAYS = 1096                     # 1 Jan 2022 - 31 Dec 2024

class MosquitoModel(ABC):
    REQUIRES = ['temperature_params', 'temperature_model']
    PROVIDES = ['mosquito_daily_adults', 'mosquito_runs']
    SETTINGS = ['mosquito', 'warmup_days']
    ADDED = ''; SOURCE = ''

    @abstractmethod
    def delta(self, T): ...
    @abstractmethod
    def theta(self, T): ...
    @abstractmethod
    def mu_a(self, T): ...
    @abstractmethod
    def mu_m(self, T): ...
    @abstractmethod
    def simulate(self, p, c, n_runs, seed, random_T=True, random_dn=True, random_mosq=True, n_days=N_DAYS): ...

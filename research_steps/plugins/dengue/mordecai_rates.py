"""Dengue model `mordecai_rates` (S09c; Anusha 14 Dec; DECISIONS P27): the S09 model (`vaidya_wang_table21`) with four dengue
rates replaced by the Aedes aegypti thermal responses of Mordecai et al. 2017 (PLoS NTD 11: e0005568), as listed in Table 3
of Nature Communications 12: 1233 (2021). All are Briere curves f(T) = c T (T - T0) sqrt(Tm - T) for T0 < T < Tm, else 0:
    biting rate a(T)                      c = 2.02e-4, T0 = 13.35, Tm = 40.08  (per day)
    infection, human -> mosquito pMI(T)   c = 4.91e-4, T0 = 12.22, Tm = 37.46  (probability, at most 1)
    infectiousness, mosquito -> human b(T) c = 8.49e-4, T0 = 17.05, Tm = 35.83 (probability, at most 1)
    exposed -> infectious mosquito PDR(T) c = 6.65e-5, T0 = 10.68, Tm = 45.90  (per day; Mordecai et al. 2017 supplement Table S2;
                                          the 2021 table prints 6.56e-5, which looks like two swapped digits)
b beta_m(T) -> a(T) pMI(T), b beta_h(T) -> a(T) b(T), gamma_m(T) -> PDR(T). The model copy also records the warm-up year
(LAST_DIAG = new infectious people before 1 Jan 2022, not-immune share on 1 Jan 2022); option imports_from_2022: no imports
before 1 Jan 2022. Code moved unchanged from research_steps/S09c_dengue_mordecai/step_code.py (s09_copy) on 16 Dec 2026."""
import inspect
import numpy as np
from plugins.registry import register, get
from plugins.dengue.base import DengueModel

BRIERE = {'a': (2.02e-4, 13.35, 40.08), 'pMI': (4.91e-4, 12.22, 37.46), 'b': (8.49e-4, 17.05, 35.83), 'PDR': (6.65e-5, 10.68, 45.90)}

def briere(T, key):
    c0, T0, Tm = BRIERE[key]; T = np.asarray(T, float)
    return np.where((T > T0) & (T < Tm), c0 * T * (T - T0) * np.sqrt(np.clip(Tm - T, 0, None)), 0.0)

def s09_copy(name, b0, imports_from_2022=False, extra=()):
    """A private copy of the S09 model with the Mordecai rates; its simulate() also records the warm-up year (LAST_DIAG).
    imports_from_2022: no imports before 1 Jan 2022 (t < 0). extra: more (old, new) text changes of simulate() (used by S09d)."""
    S9 = get('dengue', 'vaidya_wang_table21').model(None, name)          # the S09 model itself is not changed
    S9.beta_m = lambda T: briere(T, 'a') * np.minimum(briere(T, 'pMI'), 1.0) / b0        # so that b beta_m = a pMI
    S9.beta_h = lambda T: briere(T, 'a') * np.minimum(briere(T, 'b'), 1.0) / b0          # so that b beta_h = a b
    S9.gamma_m = lambda T: briere(T, 'PDR')
    src = inspect.getsource(S9.simulate)
    for o, n in [("ad = np.zeros((N_DAYS, G))", "ad = np.zeros((N_DAYS, G)); warm = np.zeros(G); s_at0 = np.full(G, np.nan)"),
                 ("        if t >= -1e-9:\n", "        if t < -1e-9:\n            warm += np.maximum(f[10] + f[16], 0)\n        elif np.isnan(s_at0[0]):\n            s_at0 = Hs / (Hs + He + Hi + Hr)\n        if t >= -1e-9:\n"),
                 ("    return (out, ad) if adults else out", "    global LAST_DIAG; LAST_DIAG = (warm, s_at0)\n    return (out, ad) if adults else out")] + \
                ([("np.full(G, float(imp))])", "np.full(G, float(imp) if t >= 0 else 0.0)])")] if imports_from_2022 else []) + list(extra):
        assert src.count(o) == 1, o; src = src.replace(o, n)
    exec(src, S9.__dict__); return S9

@register('dengue', 'mordecai_rates')
class MordecaiRates(DengueModel):
    """S09 model with the Mordecai et al. 2017 Briere curves for biting, infection, infectiousness and PDR (S09c)."""
    SETTINGS = ['dengue', 'dengue_mordecai', 'mosquito', 'warmup_days']
    EXTRA_FILES = ['dengue/vaidya_wang_table21.py']
    ADDED = '2026-12-14 (S09c); plug-in 2026-12-16'
    SOURCE = 'Anusha 14 Dec; DECISIONS P27; Mordecai et al. 2017'

    def model(self, c, name='S09_for_S09c', imports_from_2022=False, extra=()):
        return s09_copy(name, c['dengue']['bite_rate'], imports_from_2022=imports_from_2022, extra=extra)

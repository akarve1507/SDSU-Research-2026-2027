"""Dengue model `waning_immunity` (S09d, step 5 part b; Anusha 14 Dec; DECISIONS P28): the `mordecai_rates` model with
imports only from 1 Jan 2022 and fading immunity: Hr -> Hs at rate omega Hr, omega = 1 / (365 x mean years immune)
(OMEGA_W, a module value: a number or one value per parameter set; 0 = lifelong immunity). In the random version this is one
more event with its own sqrt(rate) dW. Code moved unchanged from research_steps/S09d_dengue_waning/step_code.py
(waning_copy, omega_of) on 16 Dec 2026 (DECISIONS P41)."""
from plugins.registry import register, get
from plugins.dengue.base import DengueModel

def waning_copy(name, b0, more=()):
    """The mordecai_rates copy of S09 (imports only from 1 Jan 2022) with one more event: Hr -> Hs at rate OMEGA_W Hr.
    more: further text changes (used by S09e)."""
    extra = [("np.full(G, float(imp) if t >= 0 else 0.0)])", "np.full(G, float(imp) if t >= 0 else 0.0), OMEGA_W * Hr])"),
             ("Hs = np.maximum(Hs + f[8] - f[9] - f[12] - f[16], 0)", "Hs = np.maximum(Hs + f[8] - f[9] - f[12] - f[16] + f[17], 0)"),
             ("Hr = np.maximum(Hr + f[11] - f[15], 0)", "Hr = np.maximum(Hr + f[11] - f[15] - f[17], 0)")]
    from plugins.dengue.mordecai_rates import s09_copy
    S9 = s09_copy(name, b0, imports_from_2022=True, extra=extra + list(more))
    S9.OMEGA_W = 0.0
    return S9

def omega_of(years):
    return 0.0 if years is None else 1.0 / (365.0 * float(years))

@register('dengue', 'waning_immunity')
class WaningImmunity(DengueModel):
    """mordecai_rates model, imports from 1 Jan 2022, immunity fading (Hr -> Hs at rate OMEGA_W) (S09d)."""
    SETTINGS = ['dengue', 'dengue_mordecai', 'dengue_waning', 'mosquito', 'warmup_days']
    EXTRA_FILES = ['dengue/vaidya_wang_table21.py', 'dengue/mordecai_rates.py']
    ADDED = '2026-12-14 (S09d); plug-in 2026-12-16'
    SOURCE = 'Anusha 14 Dec; DECISIONS P28; Reich et al. 2013 (cross-protection about 1-3 years)'

    def model(self, c, name='S09_for_S09d', more=()):
        return waning_copy(name, c['dengue']['bite_rate'], more=more)

    def omega_of(self, years):
        return omega_of(years)

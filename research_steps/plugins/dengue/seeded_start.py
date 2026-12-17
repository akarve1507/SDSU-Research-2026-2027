"""Dengue model `seeded_start` (S09e, step 5 part c; Anusha 14 Dec; DECISIONS P29): the `waning_immunity` model with I0 people
moved from Hs to Hi once, at the first step of 1 Jan 2022 (dengue already present at the start of 2022; SEED_I, a module value:
a number or one value per parameter set; 0 = the waning_immunity model). Code moved unchanged from
research_steps/S09e_dengue_seed/step_code.py (seed_copy) on 16 Dec 2026 (DECISIONS P41)."""
from plugins.registry import register
from plugins.dengue.base import DengueModel

def seed_copy(name, b0):
    """The waning_immunity model copy with SEED_I people moved from Hs to Hi once, at the first step of 1 Jan 2022."""
    from plugins.dengue.waning_immunity import waning_copy
    more = [("            s_at0 = Hs / (Hs + He + Hi + Hr)\n",
             "            s_at0 = Hs / (Hs + He + Hi + Hr)\n            Hi = Hi + np.minimum(SEED_I, Hs); Hs = Hs - np.minimum(SEED_I, Hs)\n")]
    S9 = waning_copy(name, b0, more=more)
    S9.SEED_I = 0.0
    return S9

@register('dengue', 'seeded_start')
class SeededStart(DengueModel):
    """waning_immunity model with I0 infectious people on 1 Jan 2022 (S09e)."""
    SETTINGS = ['dengue', 'dengue_mordecai', 'dengue_waning', 'dengue_seed', 'mosquito', 'warmup_days']
    EXTRA_FILES = ['dengue/vaidya_wang_table21.py', 'dengue/mordecai_rates.py', 'dengue/waning_immunity.py']
    ADDED = '2026-12-14 (S09e); plug-in 2026-12-16'
    SOURCE = 'Anusha 14 Dec; DECISIONS P29 (Bangladesh: 28,429 dengue hospitalisations in 2021)'

    def model(self, c, name='S09_for_S09e'):
        return seed_copy(name, c['dengue']['bite_rate'])

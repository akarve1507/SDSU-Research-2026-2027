"""Dengue model `vaidya_wang_table21` (S09; DECISIONS G9, P23, P24): the full dengue model of Vaidya and Wang (Eq. 2.1,
Table 2.1) driven by the track's temperature plug-in. Mosquito rates delta, theta, mu_a, mu_m from the mosquito plug-in;
dengue rates gamma_m(T), beta_m(T), beta_h(T) and the human rates from Table 2.1.
Choices not given in the paper (Claude's choices, tracker Q17): Lambda_h = mu_h N_H; C = ratio x N_H; egg laying uses
max(1 - A/C, 0); `imports_per_day` people per day move from Hs to Hi; start on 1 Jan of the warm-up year: A = Ms = C/2,
no infected people, Hs = s0 N_H, Hr = (1 - s0) N_H.
Code moved unchanged from research_steps/S09_dengue_model/step_code.py (rates and simulate) on 16 Dec 2026 (DECISIONS P41).
The other dengue versions (mordecai_rates, waning_immunity, seeded_start) change a private copy of this file's simulate()
by exact text replacements, so the lines they replace must stay as they are."""
import numpy as np
from plugins.registry import register
from plugins.dengue.base import DengueModel
from plugins.temperature.base import temperature_for

OMEGA = 2 * np.pi / 365.0
N_DAYS = 1096                     # 1 Jan 2022 - 31 Dec 2024

# ---- Dengue rates (Vaidya and Wang, Table 2.1), as in explore_full_model.py ----
def gamma_m(T):                   # exposed -> infectious mosquito
    return np.exp(0.0768 * T) / (5e4 / 3)

def beta_m(T):                    # human -> mosquito transmission probability
    x = np.maximum(T, 0); return 1e-6 + x**7 / (18.9871**7 + x**7)

def beta_h(T):                    # mosquito -> human transmission probability
    ins = (T >= 12.286) & (T <= 32.461)
    return np.where(ins, 1e-6 + 1.044e-3 * T * (T - 12.286) * np.sqrt(np.clip(32.461 - T, 0, None)), 1e-6)

def simulate(MOS, p, c, d, ratio, s0, rng=None, imports=None, adults=False):
    """Hourly full model for parameter sets ratio, s0 (arrays of equal length G). rng None: no randomness (smooth temperature
    with the mean day-night wave); otherwise random temperature (as S04) and one sqrt(rate) dW per event.
    ratio = carrying capacity of the aquatic stage per person (C / N_H). MOS = the mosquito plug-in (its rates).
    Returns daily new infectious humans (He -> Hi plus imports), shape (N_DAYS, G); with adults=True also the end-of-day
    adult female mosquitoes per person (Ms + Me + Mi) / N_H."""
    ratio = np.asarray(ratio, float); s0 = np.asarray(s0, float); G = len(ratio); NH = d['N_H']; C = ratio * NH
    mu_h, b, gh, ah, k = d['mu_h'], d['bite_rate'], d['gamma_h'], d['alpha_h'], c['mosquito']['k']
    imp = d['imports_per_day'] if imports is None else imports; Lam = mu_h * NH
    dt = d['dt_hours'] / 24.0; W = c['warmup_days']; per_day = int(round(1 / dt)); sq = np.sqrt(dt)
    A = C / 2; Ms = C / 2; Me = np.zeros(G); Mi = np.zeros(G)
    Hs = s0 * NH; He = np.zeros(G); Hi = np.zeros(G); Hr = (1 - s0) * NH
    rnd = rng is not None
    TM = temperature_for(p, c); st = TM.hourly_start(p, c, G, dt)     # the track's temperature plug-in (hourly)
    out = np.zeros((N_DAYS, G)); acc = np.zeros(G); ad = np.zeros((N_DAYS, G))
    for n in range(int(round((W + N_DAYS) / dt))):
        t = -W + n * dt
        T = TM.hourly_T(p, st, t, rnd)
        Nh = Hs + He + Hi + Hr; mum = MOS.mu_m(T); bmT = beta_m(T); bhT = beta_h(T); gmT = gamma_m(T)
        ev = np.stack([k * MOS.delta(T) * np.maximum(1 - A / C, 0) * (Ms + Me + Mi),  # 0 eggs -> A
                       MOS.theta(T) * A,                                              # 1 A -> Ms
                       MOS.mu_a(T) * A,                                               # 2 A dies
                       b * bmT * Ms * Hi / Nh,                                        # 3 Ms -> Me (bites infectious human)
                       gmT * Me,                                                      # 4 Me -> Mi
                       mum * Ms, mum * Me, mum * Mi,                                  # 5-7 adult deaths
                       np.full(G, Lam),                                               # 8 births -> Hs
                       b * bhT * Hs * Mi / Nh,                                        # 9 Hs -> He (bitten by infectious mosquito)
                       gh * He,                                                       # 10 He -> Hi
                       ah * Hi,                                                       # 11 Hi -> Hr
                       mu_h * Hs, mu_h * He, mu_h * Hi, mu_h * Hr,                    # 12-15 human deaths
                       np.full(G, float(imp))])                                       # 16 imported infection Hs -> Hi (fixed number per day)
        f = ev * dt
        if rnd:
            f = f + np.sqrt(ev) * rng.standard_normal(ev.shape) * sq
        A = np.maximum(A + f[0] - f[1] - f[2], 0); Ms = np.maximum(Ms + f[1] - f[3] - f[5], 0)
        Me = np.maximum(Me + f[3] - f[4] - f[6], 0); Mi = np.maximum(Mi + f[4] - f[7], 0)
        Hs = np.maximum(Hs + f[8] - f[9] - f[12] - f[16], 0); He = np.maximum(He + f[9] - f[10] - f[13], 0)
        Hi = np.maximum(Hi + f[10] + f[16] - f[11] - f[14], 0); Hr = np.maximum(Hr + f[11] - f[15], 0)
        if rnd:
            TM.hourly_step(p, st, dt, sq, rng, G, True, True)          # random temperature, then random eps_d
        if t >= -1e-9:
            acc += np.maximum(f[10] + f[16], 0)
            if (n + 1) % per_day == 0:
                out[int(round(t + dt)) - 1] = acc; acc[:] = 0; ad[int(round(t + dt)) - 1] = (Ms + Me + Mi) / NH
    return (out, ad) if adults else out

@register('dengue', 'vaidya_wang_table21')
class VaidyaWangTable21(DengueModel):
    """Full dengue model, Vaidya and Wang Eq. 2.1 with the Table 2.1 dengue rates (S09)."""
    ADDED = '2026-12-14 (S09); plug-in 2026-12-16'
    SOURCE = "Anusha's decision 14 Dec (DECISIONS P23, P24); Vaidya and Wang Eq. 2.1, Table 2.1"

    def model(self, c, name=None, **options):
        """The model module itself (unchanged); with a name, a fresh private copy (for versions that change it)."""
        import sys
        from plugins.dengue.base import load_copy
        if name is None: return sys.modules[__name__]
        return load_copy(name, 'dengue/vaidya_wang_table21.py')

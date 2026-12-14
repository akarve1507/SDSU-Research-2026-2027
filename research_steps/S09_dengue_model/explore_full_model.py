"""S09 exploration (not a step box): deterministic full dengue model of Vaidya and Wang (Eq. 2.1, Table 2.1), smooth
two_waves temperature with the mean day-night wave, hourly steps, one warm-up year (2021). Infection starts on 1 Jan 2021
(start of the warm-up year) with Hi = seed x N_H; mosquitoes start at A = Ms = C/2. Our choices (not in the paper):
Lambda_h = mu_h N_H, C = ratio x N_H, max(1 - A/C, 0) in egg laying. Saves the table of new infectious humans per year."""
import os, sys, importlib.util, numpy as np, pandas as pd, datetime as dt0
HERE = os.path.dirname(os.path.abspath(__file__)); STEPS = os.path.dirname(HERE); ROOT = os.path.dirname(STEPS)
sys.path.insert(0, STEPS); import common
sp = importlib.util.spec_from_file_location('s4', os.path.join(STEPS, 'S04_mosquito', 'step_code.py'))
S4 = importlib.util.module_from_spec(sp); sp.loader.exec_module(S4)
p = common.read_results('S02_temperature_fit', 'two_waves')['params_all_years']
NH = 10_278_882.0; mu_h = 4.22e-5; Lam = mu_h * NH; b = 0.1; gh = 0.1; ah = 0.1; k = 0.5
def gm(T): return np.exp(0.0768 * T) / (5e4 / 3)
def bm(T): x = np.maximum(T, 0); return 1e-6 + x**7 / (18.9871**7 + x**7)
def bh(T): ins = (T >= 12.286) & (T <= 32.461); return np.where(ins, 1e-6 + 1.044e-3 * T * (T - 12.286) * np.sqrt(np.clip(32.461 - T, 0, None)), 1e-6)
OM = 2 * np.pi / 365
def Tsmooth(t): return p['T_m'] + p['eps_1'] * np.sin(OM * (t + p['phi_1'])) + p['eps_2'] * np.sin(2 * OM * (t + p['phi_2'])) + p['eps_d_bar'] * np.sin(2 * np.pi * (t + p['phi_d']))
def sim(ratio, hi0_frac, hr0_frac, W=365, ndays=1096):
    ratio = np.atleast_1d(ratio); G = len(ratio); C = ratio * NH
    dt = 1 / 24; A = C / 2; Ms = C / 2; Me = np.zeros(G); Mi = np.zeros(G)
    Hi = np.full(G, hi0_frac * NH); Hr = np.full(G, hr0_frac * NH); He = np.zeros(G); Hs = NH - Hi - Hr
    out = np.zeros((ndays, G)); acc = np.zeros(G)
    for n in range(int((W + ndays) / dt)):
        t = -W + n * dt; T = Tsmooth(t); NM = Ms + Me + Mi; Nh = Hs + He + Hi + Hr
        dA = k * S4.delta(T) * np.maximum(1 - A / C, 0) * NM - (S4.theta(T) + S4.mu_a(T)) * A
        inf_m = b * bm(T) * Ms * Hi / Nh; inf_h = b * bh(T) * Hs * Mi / Nh; mum = S4.mu_m(T)
        dMs = S4.theta(T) * A - inf_m - mum * Ms; dMe = inf_m - (gm(T) + mum) * Me; dMi = gm(T) * Me - mum * Mi
        dHs = Lam - mu_h * Hs - inf_h; dHe = inf_h - (gh + mu_h) * He; newc = gh * He; dHi = newc - (ah + mu_h) * Hi; dHr = ah * Hi - mu_h * Hr
        A += dA * dt; Ms += dMs * dt; Me += dMe * dt; Mi += dMi * dt; Hs += dHs * dt; He += dHe * dt; Hi += dHi * dt; Hr += dHr * dt
        if t >= 0:
            acc += newc * dt
            if (n + 1) % 24 == 0: out[int(round(t + dt)) - 1] = acc; acc[:] = 0
    return out
d0 = dt0.date(2022, 1, 1); YEARS = [(2022, 0, 365), (2023, 365, 730), (2024, 730, 1096)]
RATIOS = [0.5, 1, 2, 4, 8, 10, 11, 12, 13, 14, 16, 18, 20, 24, 28, 32, 48, 64]
rows = []
for seed, hr0, ratios in [(1e-5, 0.0, RATIOS), (1e-5, 0.3, RATIOS), (1e-5, 0.6, RATIOS), (1e-6, 0.0, [12, 14, 16, 20, 32]), (1e-4, 0.0, [12, 14, 16, 20, 32])]:
    o = sim(np.array(ratios, float), seed, hr0)
    for j, r in enumerate(ratios):
        row = {'seed (infected share of N_H)': seed, 'immune at start (share)': hr0, 'mosquitoes per person (C / N_H)': r}
        for Y, a, z in YEARS:
            v = o[a:z, j]; row[f'new infectious humans {Y}'] = round(float(v.sum()), 1)
            row[f'peak day {Y}'] = (d0 + dt0.timedelta(days=int(a + v.argmax()))).isoformat() if v.sum() >= 1 else ''
        rows.append(row)
out_dir = os.path.join(ROOT, 'figures', 'S09_dengue_model_explore'); os.makedirs(out_dir, exist_ok=True)
tab = pd.DataFrame(rows); tab.to_csv(os.path.join(out_dir, 'explore_table.csv'), index=False); print(tab.to_string(index=False))

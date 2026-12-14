# S04_mosquito

## 1. Purpose
Drive the Vaidya–Wang mosquito model (A = aquatic, M = adult females) with each track's temperature model, hour by hour, and compare a smooth run with random runs.

## 2. Why this step is needed
This is box 5 of the flowchart (`docs/00_progress_flowchart.md`). The noise split (S05) and the Paper 1 experiments (S06) use this coupled model.

## 3. Equations
Time t in days, t = 0 is 1 Jan 2022; one step = 1 hour (dt = 1/24 day).

Hourly temperature T = seasonal part + B, with B = ε_d sin(2π(t + φ_d)) and dε_d = r_d(ε̄_d − ε_d)dt + σ_d dW_d (both tracks).
- one_wave: seasonal part T_m + A_temp, θ_m = (2π/365)(t + φ_m),
  dA_temp = [r_m ε̄_m sin θ_m − r_m A_temp + (2π/365) A_temp cos θ_m / sin θ_m] dt + σ_m dW_m (docs/02 Eq. 12), with |sin θ_m| ≥ 0.1 in the division, stepped every hour.
- two_waves: seasonal part T_m + ε_1 sin θ_1 + ε_2 sin θ_2 + X, θ_1 = (2π/365)(t + φ_1), θ_2 = (4π/365)(t + φ_2),
  X(t + dt) = e^{−r dt} X(t) + σ √((1 − e^{−2r dt})/(2r)) ξ, ξ a standard normal number (exact step of dX = −rX dt + σ dW).

Mosquito rates (Vaidya and Wang, unchanged):
- δ(T) = 10⁻⁶ + 9.531 x^7.084 / (22.55^7.084 + x^7.084), x = max(T, 0) (egg laying)
- θ(T) = 10⁻⁶ + 8.044×10⁻⁵ T (T − 11.386) √(40.1461 − T) for 11.386 ≤ T ≤ 40.1461, else 10⁻⁶ (aquatic → adult)
- μ_a(T) = 2.914 − 0.4986 T + 0.03099 T² − 0.0008236 T³ + 7.975×10⁻⁶ T⁴ (aquatic death)
- μ_m(T) = 0.1901 − 0.0134 T + 2.739×10⁻⁴ T² (adult death)

Mosquitoes, A = aquatic, M = adult females, k = 0.5, C = 10,000:
λ1 = k δ(T) max(1 − A/C, 0) M, λ2 = θ(T)A, λ3 = μ_a(T)A, λ4 = μ_m(T)M;
dA = (λ1 − λ2 − λ3)dt + √λ1 dW1 − √λ2 dW2 − √λ3 dW3, dM = (λ2 − λ4)dt + √λ2 dW2 − √λ4 dW4; A, M clipped at 0.
Start A = M = C/2, one warm-up year, values saved at the end of each day. Bands of the adults (DECISIONS A11, D1): 95/90/85% = percentiles 2.5–97.5, 5–95, 7.5–92.5 of the 200 random runs of the first seed, day by day. In the band figure each shade is drawn once: the palest shade is the part of the 95% band outside the 90% band, the middle shade the part of the 90% band outside the 85% band, and the darkest shade the 85% band; the whole 95% band is all three shades together. Smooth run: no randomness anywhere (smooth seasonal curve, ε_d = ε̄_d, no mosquito noise).

## 4. Inputs
S02 (`params_all_years`); settings `temperature_model`, `sin_limit`, `warmup_days`, `mosquito` (k, C, dt_hours, runs, seeds).

## 5. Outputs
`figures/S04_mosquito/<track>/` results.json, runs.csv, daily_adults.csv (with the 2.5/5/7.5/50/92.5/95/97.5% percentiles), adult_bands.csv, adults.png, adults_bands_95_90_85.png.

## 6. Results (filled in automatically by `run.py` from `figures/S04_mosquito/<track>/results.json`)
<!-- RESULTS:START -->
**Track `one_wave`** (run 2026-12-13 21:52, fingerprint `129a68a547abf981`)

| Result | Value |
|---|---|
| smooth run: mean adults M | 35,258 |
| smooth run: mean aquatic A | 9,851 |
| random runs, seed 1: mean adults M | 32,738 |
| random runs, mean of seeds: mean adults M | 32,730 |
| change in M, seed 1 (%) | -7.15 |
| change in M, mean of seeds (%) | -7.17 |
| smooth run: lowest daily M | 30,468 |
| smooth run: highest daily M | 38,685 |
| 95% band of adults, mean width (seed 1) | 11,466 |
| 90% band of adults, mean width (seed 1) | 9,517 |
| 85% band of adults, mean width (seed 1) | 8,277 |

**Track `two_waves`** (run 2026-12-13 21:52, fingerprint `ee848a3d562a9500`)

| Result | Value |
|---|---|
| smooth run: mean adults M | 34,247 |
| smooth run: mean aquatic A | 9,843 |
| random runs, seed 1: mean adults M | 33,012 |
| random runs, mean of seeds: mean adults M | 32,998 |
| change in M, seed 1 (%) | -3.61 |
| change in M, mean of seeds (%) | -3.65 |
| smooth run: lowest daily M | 23,152 |
| smooth run: highest daily M | 38,810 |
| 95% band of adults, mean width (seed 1) | 5,837 |
| 90% band of adults, mean width (seed 1) | 4,927 |
| 85% band of adults, mean width (seed 1) | 4,327 |

<!-- RESULTS:END -->

## 7. Status
Built 2026-12-13. Verifier and supervisor reports: `checks/`.

## 8. Notes
Reference values: one_wave docs/04 §4 (smooth 35,258; random, seed 1, 32,738); two_waves notebook 11 (`figures/two_waves_track/B_mosquito_runs.csv`: smooth 34,247; seeds 1–3: 33,012, 32,967, 33,016).
- S02 fits ε̄_m = 4.542046 where docs/02 uses 4.541995 (DECISIONS P8); the one_wave results are the same at the digits shown.
- In one_wave the smooth run lies above the 95% band of the random runs on 9.7% of days (two_waves 0.0%), because the random temperature lowers the adults by about 7% (S05).
- two_waves differs from notebook 11 only in the 4th decimal (seed 1: 33,012.3881 vs 33,012.3873), because `src/two_waves_model.py` uses the day-night values rounded to 6 decimals.
- The one_wave seasonal part is stepped every hour, as in `src/mosquito_combined_model.py`; S03 checks it with the 1-day step of docs/02 (DECISIONS P11). S04 does not read the setting `temperature_dt_days`; changing it changes S03 only.

## 9. Change log
- 2026-12-13: step created (DECISIONS P8).
- 2026-12-13: README equations written out, figure labels, whole numbers in the results table (verifier and supervisor round 1).
- 2026-12-13: 95/90/85% bands of the adults added (step ③, DECISIONS A11, D1; tracker R-B5); earlier numbers unchanged.
- 2026-12-13: band figure redrawn as rings, one label per shade; docstring wording (verifier round 2, supervisor 48).

## 10. Shown to the professor?
Not yet.

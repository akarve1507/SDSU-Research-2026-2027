# S03_temperature_check

## 1. Purpose
Check how well each track's temperature model matches the real daily mean temperature.

## 2. Why this step is needed
Before driving mosquitoes with the model, its randomness must match real weather.

## 3. Equations
Daily mean T = T_m + seasonal part (the day–night part averages out over a day). one_wave: docs/02 Eq. 12 (daily Euler step, |sin θ_m| ≥ 0.1). two_waves: exact step X_{n+1} = e^{−r}X_n + σ√((1 − e^{−2r})/(2r)) ξ_n. 95% band = 2.5–97.5 percentiles of 200 runs, averaged over 20 seeds; two_waves also exact band S(t) ± 1.96 σ/√(2r).

## 4. Inputs
S01, S02; settings `temperature_model`, `sin_limit`, `temperature_dt_days`, `band_runs`, `band_seeds`, `warmup_days`, `test_year`.

## 5. Outputs
`figures/S03_temperature_check/<track>/` results.json, monthly.csv, band.png.

## 6. Results (filled in automatically by `run.py` from `figures/S03_temperature_check/<track>/results.json`)
<!-- RESULTS:START -->
**Track `one_wave`** (run 2026-12-13 15:04, fingerprint `f66588176edf0954`)

| Result | Value |
|---|---|
| 95% band coverage, all days, mean of seeds (%) | 93.16 |
| SD over seeds (%) | 0.34 |
| 95% band coverage on 2024, model fitted without it, mean of seeds (%) | 87.76 |
| mean band width (C) | 9.367 |
| R^2 of the smooth seasonal curve | 0.649 |
| peak day of the smooth curve (day 1 = 1 Jan) | 189 |
| largest monthly error of the curve (C) | 3.23 |
| mean \|spread ratio - 1\| over months | 0.512 |

**Track `two_waves`** (run 2026-12-13 15:04, fingerprint `36f2855e6f84416c`)

| Result | Value |
|---|---|
| 95% band coverage, all days, mean of seeds (%) | 94.4 |
| SD over seeds (%) | 0.27 |
| 95% band coverage on 2024, model fitted without it, mean of seeds (%) | 86.02 |
| mean band width (C) | 6.199 |
| R^2 of the smooth seasonal curve | 0.836 |
| peak day of the smooth curve (day 1 = 1 Jan) | 130 |
| largest monthly error of the curve (C) | 0.99 |
| mean \|spread ratio - 1\| over months | 0.207 |
| exact 95% band coverage, all days (%) | 95.26 |
| exact 95% band coverage on 2024, fitted without it (%) | 86.61 |
| exact band width (C) | 6.337 |

<!-- RESULTS:END -->

## 7. Status
Built 2026-12-13. Verifier and supervisor reports: `checks/`.

## 8. Notes
Coverage above 95% means the band is too wide; below means too narrow. The test-year coverage is low partly because 2024 was cooler than 2022–2023.

## 9. Change log
- 2026-12-13: step created (DECISIONS P8).

## 10. Shown to the professor?
Not yet.

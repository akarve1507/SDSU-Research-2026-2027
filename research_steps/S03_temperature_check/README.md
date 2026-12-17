# S03_temperature_check

## 1. Purpose
Check how well each track's temperature model matches the real daily mean temperature.

## 2. Why this step is needed
Before driving mosquitoes with the model, its randomness must match real weather.

## 3. Equations
Daily mean T = T_m + seasonal part (the day–night part averages out over a day). one_wave: docs/02 Eq. 12 (daily Euler step, |sin θ_m| ≥ 0.1). two_waves: exact step X_{n+1} = e^{−r}X_n + σ√((1 − e^{−2r})/(2r)) ξ_n. 95% band = 2.5–97.5 percentiles of 200 runs, averaged over 20 seeds; two_waves also exact band S(t) ± 1.96 σ/√(2r).

Also (DECISIONS A11–A13, P13, P17): model bands 95/90/85% = percentiles 2.5–97.5, 5–95, 7.5–92.5 of the 200 runs, coverage averaged over the 20 seeds. In the band figure each shade is drawn once: the palest shade is the part of the 95% band outside the 90% band, the middle shade the part of the 90% band outside the 85% band, and the darkest shade the 85% band; the whole 95% band is all three shades together. The data's own 90% and 95% band = percentiles of the real daily means in a centred 31-day window; in the first and last 15 days the window is cut at the data edge (16–30 values). Two comparisons, both averaged over the 20 seeds: "share covered" = for each day, the part of the data band that lies inside the model band, divided by the data band's width, averaged over days (the docs/02 §5 number); "days wholly inside" = days where the whole data band lies inside the model band. Sample paths: 5 random runs and the mean of the 200 runs. One plot: real data, 95% band, the "mimic" run (the run of the 200, seed 1, with the smallest RMSE to the real daily mean) and the smooth curve; the data-band plots also show the mimic run. Day–night plot: 14 days from `day_night_plot_start`, hourly T = daily part (random run 1, or the smooth curve) + ε_d sin 2π(t + φ_d), with ε_d stepped hourly (DECISIONS A10), and the real daily maximum and minimum as markers.

## 4. Inputs
S01, S02; settings `temperature_model`, `sin_limit`, `temperature_dt_days`, `band_runs`, `band_seeds`, `warmup_days`, `test_year`, `data_band_levels`, `data_band_window_days`, `sample_paths`, `day_night_plot_start`, `day_night_plot_days`.

## 5. Outputs
`figures/S03_temperature_check/<track>/` results.json, monthly.csv, bands.csv, band.png, bands_95_90_85.png, data_band_90.png, data_band_95.png, sample_paths.png, one_plot.png, day_night.png.

## 6. Results (filled in automatically by `run.py` from `figures/S03_temperature_check/<track>/results.json`)
<!-- RESULTS:START -->
**Track `one_wave`** (run 2026-12-16 21:09, fingerprint `61d2faf264824187`)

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
| 95% data band (31-day window) mean width (C) | 5.089 |
| 95% data band: share covered by the 95% model band, mean of seeds (%) | 92.54 |
| 95% data band: days wholly inside the 95% model band, mean of seeds (%) | 65.09 |
| 90% model band coverage, mean of seeds (%) | 88.91 |
| 90% data band (31-day window) mean width (C) | 4.548 |
| 90% data band: share covered by the 90% model band, mean of seeds (%) | 89.26 |
| 90% data band: days wholly inside the 90% model band, mean of seeds (%) | 56.5 |
| 85% model band coverage, mean of seeds (%) | 84.58 |
| "mimic" run: number of the run closest to the real data (of 200, seed 1) | 102 |
| "mimic" run: RMSE to the real daily mean (C) | 2.846 |

**Track `two_waves`** (run 2026-12-16 21:09, fingerprint `4897557859204fa6`)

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
| 95% data band (31-day window) mean width (C) | 5.089 |
| 95% data band: share covered by the 95% model band, mean of seeds (%) | 91.79 |
| 95% data band: days wholly inside the 95% model band, mean of seeds (%) | 45.0 |
| 90% model band coverage, mean of seeds (%) | 90.01 |
| 90% data band (31-day window) mean width (C) | 4.548 |
| 90% data band: share covered by the 90% model band, mean of seeds (%) | 89.28 |
| 90% data band: days wholly inside the 90% model band, mean of seeds (%) | 37.93 |
| 85% model band coverage, mean of seeds (%) | 85.21 |
| "mimic" run: number of the run closest to the real data (of 200, seed 1) | 187 |
| "mimic" run: RMSE to the real daily mean (C) | 1.999 |

<!-- RESULTS:END -->

## 7. Status
Built 2026-12-13. Verifier and supervisor reports: `checks/`.

## 8. Notes
Coverage above 95% means the band is too wide; below means too narrow. The test-year coverage is low partly because 2024 was cooler than 2022–2023. The data band is taken over 31 raw daily means, so in spring and autumn it also contains about a month of seasonal rise or fall; the model band is per day. The two bands are therefore not like for like.

## 9. Change log
- 2026-12-13: step created (DECISIONS P8).
- 2026-12-13: model bands 95/90/85%, the data's own 90% and 95% bands, sample paths and the one-plot figure added (tracker R-A5–R-A7); earlier numbers unchanged.
- 2026-12-13: verifier and supervisor round 1: "share covered" (the docs/02 definition) and "days wholly inside", both as the mean of 20 seeds; mimic run picked by smallest RMSE to the data and drawn on the data-band plots; day–night plot; bands drawn as rings; mean of the runs on the sample-path plot.
- 2026-12-13: one_plot.png now draws the mimic run (the sample-path loop no longer overwrote its number) (verifier round 2, supervisor 48).

## 10. Shown to the professor?
Not yet.

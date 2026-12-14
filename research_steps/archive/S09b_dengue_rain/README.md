# S09b_dengue_rain (archived 2026-12-14, DECISIONS P26)

Removed from the step boxes on Anusha's instruction ("remove the rain part"). Code: here; outputs: `figures/archive/S09b_dengue_rain/`; notebook: `notebooks/archive/S09b_dengue_rain/`; its settings block: `config_dengue_rain_block.yaml`. It no longer runs (it expects to sit in `research_steps/`).

## 1. Purpose
Step ⑤ test (way A, Anusha 14 Dec; DECISIONS P25): does measured rain fix the timing of the full dengue model (S09)? The carrying capacity of the aquatic stage follows the measured daily rain of the data file; everything else is S09 (model, values P24, fit, random version, 2024 test), for both tracks and both dengue columns. S09 itself is not changed.

## 2. Why this step is needed
S09 gives waves late in the year and does not match the Dhaka cases (S09 README §8). Rain makes breeding places, and the Dhaka monsoon (about June–September) comes before the real waves. Box 9 of the flowchart; tracker row R-E4; questions Q19, Q20.

## 3. Equations
1. The S09 model (Vaidya and Wang Eq. 2.1, Table 2.1; S09 README §3), with C replaced by
   C(t) = C0 × max((1 − w) + w × R_L(t) / mean(R_L), 0.01),
   R_L(t) = mean of the measured daily rain (data column `precip`) over the last L days, mean(R_L) over 2022–2024. w = 0 is the S09 model; w = 1: C follows the rain fully. The floor 0.01 keeps C above zero in dry spells.
2. The warm-up year 2021 has no rain data: it uses the rain of 2022. The rain values are used as they are in the data file; only their shape over time matters (R_L / mean). Their unit is probably inches (the file's temperature column is in °F, so the file uses US units; June 2022: 13.46 in total, about 342 mm), not checked.
3. Rain is measured data, not modelled: the random version has random temperature and random events (as S09) but the same measured rain.
4. Fit (no randomness), for each dengue column: C0 / N_H on 25 log-spaced points from 4 to 256, the not-immune share s0 on 9 points from 0.2 to 1.0, w in {0, 0.25, 0.5, 0.75, 1}, L in {14, 28, 42, 56} days; the reported share in closed form (S09 README §3.5); then a 15 × 15 finer grid over C0 / N_H and s0 at the best w and L. Training weeks end in 2022–2023, test weeks in 2024 (S09 README §3.6). Temperature parameters fitted without 2024.
5. Also reported: the best loss for each w (`rain_weight_comparison.csv`), how full the aquatic stage is (A / C), and a temperature check of the Table 2.1 rates: the relative transmission suitability, the shape of R0 at a constant temperature with A = C, R0² ∝ β_h β_m γ_m / (γ_m + μ_m) × θ / μ_m² (`temperature_suitability.csv`, `monthly_suitability.csv`).

## 4. Inputs
S01 (daily_data.csv), the data file (`precip`), S02 (`params_without_test_year`), S04 and S09 (their code: rates and helpers); settings `dengue`, `dengue_rain`, `mosquito`, `warmup_days`, `sin_limit`, `test_year`.

## 5. Outputs
`figures/S09b_dengue_rain/<track>/`: `fitted_values.csv`, `fit_grid.csv`, `rain_weight_comparison.csv`, `scores.csv`, `band_coverage.csv`, `weekly_cases.csv`, `temperature_suitability.csv`, `monthly_suitability.csv`, `cases_bands_95_90_85.png`, `loss_by_rain_weight.png`, `results.json`.

## 6. Results (filled in automatically by `run.py` from `figures/S09b_dengue_rain/<track>/results.json`)
<!-- RESULTS:START -->
**Track `one_wave`** (run 2026-12-14 02:14, fingerprint `2a88e2effacc0668`)

| Result | Value |
|---|---|
| Dengue Cases in dhaka: rain weight w / window L (days) | 0.25 / 14 |
| Dengue Cases in dhaka: carrying capacity per person (C0 / N_H) / not-immune share / reported share | 28.27 / 0.800 / 0.0168 |
| temperature of the highest suitability (C) / mean days exposed -> infectious at 28 C (Table 2.1) | 27.5 / 1,941 |
| Dengue Cases in dhaka: A / C (how full the aquatic stage is), 2022-2024, no randomness: min / mean / max | 0.974 / 0.987 / 1.389 |
| Dengue Cases in dhaka: best training loss without rain (w = 0) / best with rain (coarse grid) | 52,532 / 52,460 |
| Dengue Cases in dhaka, training weeks, no randomness (fitted): correlation / R^2 | 0.451 / 0.141 |
| Dengue Cases in dhaka, training weeks, mean of 200 random runs: correlation / R^2 | 0.315 / -0.221 |
| Dengue Cases in dhaka, training weeks: real / predicted total cases (no randomness) | 148,912 / 96,463 |
| Dengue Cases in dhaka, training weeks: real weeks inside the 95/90/85% bands (%) | 34.3 / 28.4 / 24.5 |
| Dengue Cases in dhaka, 2024 weeks, no randomness (fitted): correlation / R^2 | -0.548 / -1.071 |
| Dengue Cases in dhaka, 2024 weeks, mean of 200 random runs: correlation / R^2 | -0.302 / -0.335 |
| Dengue Cases in dhaka, 2024 weeks: real / predicted total cases (no randomness) | 38,546 / 25,617 |
| Dengue Cases in dhaka, 2024 weeks: real weeks inside the 95/90/85% bands (%) | 46.0 / 36.0 / 26.0 |
| Dengue Cases in dhaka: peak week real / predicted (mean of random runs) | 2022: 2022-11-04 / 2022-12-30 (still rising at the end of the year); 2023: 2023-07-28 / 2023-12-22; 2024: 2024-11-08 / 2024-01-05 |
| cases_corrected: rain weight w / window L (days) | 0 / - (no rain) |
| cases_corrected: carrying capacity per person (C0 / N_H) / not-immune share / reported share | 90.51 / 0.200 / 0.0691 |
| cases_corrected: A / C (how full the aquatic stage is), 2022-2024, no randomness: min / mean / max | 0.983 / 0.985 / 0.987 |
| cases_corrected: best training loss without rain (w = 0) / best with rain (coarse grid) | 55,009 / 55,136 |
| cases_corrected, training weeks, no randomness (fitted): correlation / R^2 | 0.449 / 0.139 |
| cases_corrected, training weeks, mean of 200 random runs: correlation / R^2 | 0.373 / -0.228 |
| cases_corrected, training weeks: real / predicted total cases (no randomness) | 157,091 / 102,082 |
| cases_corrected, training weeks: real weeks inside the 95/90/85% bands (%) | 28.4 / 24.5 / 18.6 |
| cases_corrected, 2024 weeks, no randomness (fitted): correlation / R^2 | -0.651 / -1.233 |
| cases_corrected, 2024 weeks, mean of 200 random runs: correlation / R^2 | -0.458 / -0.373 |
| cases_corrected, 2024 weeks: real / predicted total cases (no randomness) | 41,698 / 39,165 |
| cases_corrected, 2024 weeks: real weeks inside the 95/90/85% bands (%) | 34.0 / 26.0 / 24.0 |
| cases_corrected: peak week real / predicted (mean of random runs) | 2022: 2022-11-04 / 2022-12-30 (still rising at the end of the year); 2023: 2023-07-28 / 2023-12-22; 2024: 2024-11-01 / 2024-04-12 |

**Track `two_waves`** (run 2026-12-14 02:14, fingerprint `37aacf6463767a11`)

| Result | Value |
|---|---|
| Dengue Cases in dhaka: rain weight w / window L (days) | 0.25 / 14 |
| Dengue Cases in dhaka: carrying capacity per person (C0 / N_H) / not-immune share / reported share | 28.27 / 0.900 / 0.0151 |
| temperature of the highest suitability (C) / mean days exposed -> infectious at 28 C (Table 2.1) | 27.5 / 1,941 |
| Dengue Cases in dhaka: A / C (how full the aquatic stage is), 2022-2024, no randomness: min / mean / max | 0.973 / 0.987 / 1.400 |
| Dengue Cases in dhaka: best training loss without rain (w = 0) / best with rain (coarse grid) | 41,677 / 41,646 |
| Dengue Cases in dhaka, training weeks, no randomness (fitted): correlation / R^2 | 0.610 / 0.324 |
| Dengue Cases in dhaka, training weeks, mean of 200 random runs: correlation / R^2 | 0.495 / 0.160 |
| Dengue Cases in dhaka, training weeks: real / predicted total cases (no randomness) | 148,912 / 107,581 |
| Dengue Cases in dhaka, training weeks: real weeks inside the 95/90/85% bands (%) | 18.6 / 14.7 / 11.8 |
| Dengue Cases in dhaka, 2024 weeks, no randomness (fitted): correlation / R^2 | -0.499 / -0.742 |
| Dengue Cases in dhaka, 2024 weeks, mean of 200 random runs: correlation / R^2 | -0.531 / -0.858 |
| Dengue Cases in dhaka, 2024 weeks: real / predicted total cases (no randomness) | 38,546 / 15,366 |
| Dengue Cases in dhaka, 2024 weeks: real weeks inside the 95/90/85% bands (%) | 14.0 / 12.0 / 8.0 |
| Dengue Cases in dhaka: peak week real / predicted (mean of random runs) | 2022: 2022-11-04 / 2022-12-16; 2023: 2023-07-28 / 2023-11-17; 2024: 2024-11-08 / 2024-01-05 |
| cases_corrected: rain weight w / window L (days) | 0.25 / 14 |
| cases_corrected: carrying capacity per person (C0 / N_H) / not-immune share / reported share | 29.71 / 0.857 / 0.0165 |
| cases_corrected: A / C (how full the aquatic stage is), 2022-2024, no randomness: min / mean / max | 0.973 / 0.987 / 1.400 |
| cases_corrected: best training loss without rain (w = 0) / best with rain (coarse grid) | 43,845 / 43,643 |
| cases_corrected, training weeks, no randomness (fitted): correlation / R^2 | 0.607 / 0.319 |
| cases_corrected, training weeks, mean of 200 random runs: correlation / R^2 | 0.494 / 0.160 |
| cases_corrected, training weeks: real / predicted total cases (no randomness) | 157,091 / 113,646 |
| cases_corrected, training weeks: real weeks inside the 95/90/85% bands (%) | 17.6 / 14.7 / 9.8 |
| cases_corrected, 2024 weeks, no randomness (fitted): correlation / R^2 | -0.502 / -0.727 |
| cases_corrected, 2024 weeks, mean of 200 random runs: correlation / R^2 | -0.532 / -0.867 |
| cases_corrected, 2024 weeks: real / predicted total cases (no randomness) | 41,698 / 15,459 |
| cases_corrected, 2024 weeks: real weeks inside the 95/90/85% bands (%) | 10.0 / 10.0 / 4.0 |
| cases_corrected: peak week real / predicted (mean of random runs) | 2022: 2022-11-04 / 2022-12-16; 2023: 2023-07-28 / 2023-11-17; 2024: 2024-11-01 / 2024-01-05 |

<!-- RESULTS:END -->

## 7. Status
Built 2026-12-14 (way A, Anusha's decision).

## 8. Notes
1. Rain hardly changes the fit. On the coarse grid the best rain weight is 0.25 (or 0 for one_wave, cases_corrected), always with the shortest window (14 days; both values at the edge of their grids), and the best training loss with rain is at most 0.5% lower than without rain (one_wave: 52,532 → 52,460; two_waves: 41,677 → 41,646 and 43,845 → 43,643); for one_wave cases_corrected it is 0.2% higher (55,009 → 55,136), so no rain (w = 0) is chosen there. After the finer grid, the fit with rain is about the same as S09's own fit without rain: within 0.3% (slightly lower in two cases, slightly higher in two). Larger rain weights make the fit worse (`loss_by_rain_weight.png`). Rain also moves the 2024 total further from the real one (one_wave, Dhaka column, coarse grid: 36,977 without rain, 24,842 with w = 0.25; real 38,546).
2. The timing does not change: the predicted waves still peak late in the year (2023, mean of the random runs: 17 Nov on two_waves, 22 Dec on one_wave; real 28 Jul), and the correlation in 2024 stays negative on both tracks and both columns.
3. The aquatic stage is almost always full (A / C between 0.97 and 0.99 on most days), so the mosquitoes follow C and rain does change their number, but not the timing of the waves. A likely reason (not tested by a separate run): with the Table 2.1 rates, transmission is most suitable at about 27.5 °C (`temperature_suitability.csv`). From the monthly mean temperatures, March (27.2 °C) is the most suitable month, but few people are infected then; April–September (29.4–30.6 °C) are less suitable (0.77–0.91 of the highest); October and November are again high (0.97 and 0.96). Other possible reasons: only about 1.7% of exposed mosquitoes live to become infectious with the Table 2.1 γ_m (note 4), which makes waves grow slowly; and the model uses hourly temperatures, which are hotter in the afternoon than the daily mean used here.
4. With the Table 2.1 formula γ_m(T) = e^(0.0768 T) / (5 × 10⁴ / 3), the mean time from exposed to infectious mosquito is about 1,941 days at 28 °C; usual estimates are about 1–2 weeks. The model follows the paper as printed; this is a question for the professor (tracker Q19). It may explain why the fit needs many mosquitoes per person.
5. A / C can go above 1 for a short time when C falls quickly after rain (largest about 1.4); then no eggs are laid until A falls below C.
6. The S09 notes on the fit (the valley between C0 / N_H and the not-immune share, imports, clipping) hold here too.

## 9. Change log
- 2026-12-14: step created (way A, DECISIONS P25): rain as measured input to C; temperature check of the dengue rates and A / C added after the first run.

## 10. Shown to the professor?
Not yet.

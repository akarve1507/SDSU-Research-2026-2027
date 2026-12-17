# S09d_dengue_waning

## 1. Purpose
Step ⑤, part b (Anusha 14 Dec; DECISIONS P28): Fix 1a, immunity fades. The S09c model (the full dengue model with the Mordecai et al. 2017 dengue rates), with dengue only from 1 Jan 2022 and one change: recovered people become not immune again after some years. Fitted to the Dhaka weekly cases of 2022–2023 and tested on 2024, without and with randomness, for both tracks and both dengue columns. S09 and S09c are not changed.

## 2. Why this step is needed
With one dengue type and lifelong immunity, the model has no 2024 wave when 2022–2023 are fitted well: after the 2023 wave almost nobody is left who can get dengue (S09c README §8; tracker Q21). In Dhaka four dengue types circulate; after an infection a person is protected against the other types only for a while. Box 9 of the flowchart; tracker row R-E4; questions Q19–Q21.

## 3. Equations
1. The S09c model (S09 README §3; S09c README §3: biting rate a(T), pMI(T), b(T), PDR(T) of Mordecai et al. 2017), with imports only from 1 Jan 2022 (no dengue in the warm-up year 2021), and one more event:
   Hr → Hs at rate ω Hr, ω = 1 / (365 × mean years immune); ω = 0: lifelong immunity (S09c).
   In the random version this event has its own √(rate) dW, as all other events.
2. Mean years immune in the main run: 2, fixed from the literature, not fitted. Reich et al. 2013 (J R Soc Interface 10: 20130414) found, from 38 years of serotyped dengue cases in Bangkok, short-term cross-protection against the other dengue types of about 1–3 years. In their model with an exponential end of cross-protection (the same form as ω Hr) the mean is 1.88 years (95% CI 0.88–4.31). In this one-type model, "immune" means protected against the dengue in circulation, so the time immune is taken as this cross-protection. This differs from Salje et al. 2019 (more than 80% of Dhaka had antibodies to some dengue type, P24): having had one type does not protect against the others for long, so in this model most people count as not immune (note 4).
3. Comparison (`immunity_comparison.csv`, no randomness, coarse grid): for each dengue column and each mean years immune in {0.5, 1, 2, 3, 5, 10, lifelong}, the best fit over C / N_H (49 log-spaced points, 0.02–64) and the not-immune share at the start of the warm-up year (17 points, 0.2–1.0), the reported share in closed form (S09 README §3.5).
4. Main run, at 2 years immune: S09's own fit (coarse grid, then a 15 × 15 finer grid) and random version (200 runs per column, 95/90/85% bands), unchanged. Training weeks end in 2022–2023, test weeks in 2024; temperature parameters fitted without 2024.

## 4. Inputs
S01 (daily_data.csv), S02 (`params_without_test_year`), S04, S09 and S09c (their code); settings `dengue`, `dengue_mordecai`, `dengue_waning`, `mosquito`, `warmup_days`, `sin_limit`, `test_year`.

## 5. Outputs
`figures/S09d_dengue_waning/<track>/`: `immunity_comparison.csv`, `loss_by_years_immune.png`, `start_share_check.csv` (not-immune share at the start of the warm-up year and on 1 Jan 2022, main run) and the S09 outputs of the main run (`fitted_values.csv`, `fit_grid.csv`, `fit_valley.csv`, `import_sensitivity.csv`, `scores.csv`, `band_coverage.csv`, `weekly_cases.csv`, `cases_bands_95_90_85.png`, `fit_loss_map.png`), `results.json`.

## 6. Results (filled in automatically by `run.py` from `figures/S09d_dengue_waning/<track>/results.json`)
<!-- RESULTS:START -->
**Track `one_wave`** (run 2026-12-17 03:21, fingerprint `5f7c8aa4a3407d48`)

| Result | Value |
|---|---|
| mean years immune in the main run (fixed, Reich et al. 2013: about 1-3 years) | 2 |
| Dengue Cases in dhaka: years immune with the lowest training loss (coarse grid; not used, see docstring) | lifelong |
| Dengue Cases in dhaka: training loss, lowest / highest over the years immune (coarse grid) | 27,093 / 32,156 |
| Dengue Cases in dhaka, 0.5 years immune (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.849, 0.697 / 0.400, -1.462 |
| Dengue Cases in dhaka, 1 years immune (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.864, 0.726 / 0.753, 0.400 |
| Dengue Cases in dhaka, 2 years immune (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.865, 0.726 / 0.675, 0.074 |
| Dengue Cases in dhaka, 3 years immune (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.866, 0.728 / -0.171, -0.269 |
| Dengue Cases in dhaka, 5 years immune (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.867, 0.729 / -0.476, -0.427 |
| Dengue Cases in dhaka, 10 years immune (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.867, 0.730 / -0.549, -0.529 |
| Dengue Cases in dhaka, lifelong years immune (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.867, 0.733 / -0.516, -0.586 |
| cases_corrected: years immune with the lowest training loss (coarse grid; not used, see docstring) | lifelong |
| cases_corrected: training loss, lowest / highest over the years immune (coarse grid) | 28,837 / 33,992 |
| cases_corrected, 0.5 years immune (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.847, 0.694 / 0.411, -1.325 |
| cases_corrected, 1 years immune (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.860, 0.716 / 0.763, 0.426 |
| cases_corrected, 2 years immune (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.863, 0.721 / 0.724, 0.021 |
| cases_corrected, 3 years immune (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.860, 0.715 / -0.168, -0.279 |
| cases_corrected, 5 years immune (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.864, 0.723 / -0.527, -0.491 |
| cases_corrected, 10 years immune (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.861, 0.715 / -0.552, -0.536 |
| cases_corrected, lifelong years immune (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.861, 0.721 / -0.520, -0.593 |
| Dengue Cases in dhaka: not-immune share, start of the warm-up year / 1 Jan 2022 (main run) | 0.821 / 0.893 |
| cases_corrected: not-immune share, start of the warm-up year / 1 Jan 2022 (main run) | 0.893 / 0.936 |
| Dengue Cases in dhaka: mean adult female mosquitoes per person, 2022-2024 (no randomness) | 0.4 |
| Dengue Cases in dhaka: carrying capacity per person (C / N_H) / not-immune share / reported share | 0.11 / 0.821 / 0.0131 |
| Dengue Cases in dhaka, training weeks: correlation / R^2 (mean of random runs) | 0.564 / 0.027 |
| Dengue Cases in dhaka, training weeks: real / predicted total cases | 148,912 / 44,263 |
| Dengue Cases in dhaka, training weeks: real weeks inside the 95/90/85% bands (%) | 38.2 / 33.3 / 31.4 |
| Dengue Cases in dhaka, 2024 weeks: correlation / R^2 (mean of random runs) | 0.324 / -0.293 |
| Dengue Cases in dhaka, 2024 weeks: real / predicted total cases | 38,546 / 69,479 |
| Dengue Cases in dhaka, 2024 weeks: real weeks inside the 95/90/85% bands (%) | 48.0 / 46.0 / 42.0 |
| Dengue Cases in dhaka: peak week real / predicted | 2022: 2022-11-04 / 2022-12-02; 2023: 2023-07-28 / 2023-10-13; 2024: 2024-11-08 / 2024-09-20 |
| cases_corrected: mean adult female mosquitoes per person, 2022-2024 (no randomness) | 0.4 |
| cases_corrected: carrying capacity per person (C / N_H) / not-immune share / reported share | 0.10 / 0.893 / 0.0135 |
| cases_corrected, training weeks: correlation / R^2 (mean of random runs) | 0.563 / 0.029 |
| cases_corrected, training weeks: real / predicted total cases | 157,091 / 48,092 |
| cases_corrected, training weeks: real weeks inside the 95/90/85% bands (%) | 37.3 / 33.3 / 31.4 |
| cases_corrected, 2024 weeks: correlation / R^2 (mean of random runs) | 0.458 / -0.038 |
| cases_corrected, 2024 weeks: real / predicted total cases | 41,698 / 68,280 |
| cases_corrected, 2024 weeks: real weeks inside the 95/90/85% bands (%) | 48.0 / 46.0 / 42.0 |
| cases_corrected: peak week real / predicted | 2022: 2022-11-04 / 2022-11-25; 2023: 2023-07-28 / 2023-10-13; 2024: 2024-11-01 / 2024-09-20 |

**Track `two_waves`** (run 2026-12-17 03:23, fingerprint `4476e437c4eac47f`)

| Result | Value |
|---|---|
| mean years immune in the main run (fixed, Reich et al. 2013: about 1-3 years) | 2 |
| Dengue Cases in dhaka: years immune with the lowest training loss (coarse grid; not used, see docstring) | lifelong |
| Dengue Cases in dhaka: training loss, lowest / highest over the years immune (coarse grid) | 22,183 / 27,381 |
| Dengue Cases in dhaka, 0.5 years immune (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.868, 0.736 / 0.563, -1.418 |
| Dengue Cases in dhaka, 1 years immune (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.880, 0.757 / 0.903, 0.697 |
| Dengue Cases in dhaka, 2 years immune (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.882, 0.760 / 0.962, 0.091 |
| Dengue Cases in dhaka, 3 years immune (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.880, 0.754 / 0.655, -0.292 |
| Dengue Cases in dhaka, 5 years immune (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.883, 0.761 / -0.444, -0.508 |
| Dengue Cases in dhaka, 10 years immune (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.881, 0.753 / -0.544, -0.546 |
| Dengue Cases in dhaka, lifelong years immune (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.880, 0.762 / -0.533, -0.586 |
| cases_corrected: years immune with the lowest training loss (coarse grid; not used, see docstring) | lifelong |
| cases_corrected: training loss, lowest / highest over the years immune (coarse grid) | 23,113 / 28,965 |
| cases_corrected, 0.5 years immune (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.866, 0.731 / 0.575, -1.264 |
| cases_corrected, 1 years immune (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.876, 0.747 / 0.913, 0.737 |
| cases_corrected, 2 years immune (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.878, 0.749 / 0.964, 0.076 |
| cases_corrected, 3 years immune (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.878, 0.749 / 0.647, -0.355 |
| cases_corrected, 5 years immune (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.879, 0.749 / -0.446, -0.517 |
| cases_corrected, 10 years immune (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.874, 0.735 / -0.547, -0.554 |
| cases_corrected, lifelong years immune (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.880, 0.760 / -0.538, -0.594 |
| Dengue Cases in dhaka: not-immune share, start of the warm-up year / 1 Jan 2022 (main run) | 0.893 / 0.936 |
| cases_corrected: not-immune share, start of the warm-up year / 1 Jan 2022 (main run) | 0.900 / 0.940 |
| Dengue Cases in dhaka: mean adult female mosquitoes per person, 2022-2024 (no randomness) | 0.4 |
| Dengue Cases in dhaka: carrying capacity per person (C / N_H) / not-immune share / reported share | 0.10 / 0.893 / 0.0126 |
| Dengue Cases in dhaka, training weeks: correlation / R^2 (mean of random runs) | 0.695 / 0.412 |
| Dengue Cases in dhaka, training weeks: real / predicted total cases | 148,912 / 94,647 |
| Dengue Cases in dhaka, training weeks: real weeks inside the 95/90/85% bands (%) | 20.6 / 15.7 / 13.7 |
| Dengue Cases in dhaka, 2024 weeks: correlation / R^2 (mean of random runs) | 0.766 / 0.310 |
| Dengue Cases in dhaka, 2024 weeks: real / predicted total cases | 38,546 / 34,368 |
| Dengue Cases in dhaka, 2024 weeks: real weeks inside the 95/90/85% bands (%) | 20.0 / 18.0 / 16.0 |
| Dengue Cases in dhaka: peak week real / predicted | 2022: 2022-11-04 / 2022-11-25; 2023: 2023-07-28 / 2023-10-13; 2024: 2024-11-08 / 2024-10-18 |
| cases_corrected: mean adult female mosquitoes per person, 2022-2024 (no randomness) | 0.4 |
| cases_corrected: carrying capacity per person (C / N_H) / not-immune share / reported share | 0.10 / 0.900 / 0.0132 |
| cases_corrected, training weeks: correlation / R^2 (mean of random runs) | 0.683 / 0.388 |
| cases_corrected, training weeks: real / predicted total cases | 157,091 / 99,661 |
| cases_corrected, training weeks: real weeks inside the 95/90/85% bands (%) | 21.6 / 18.6 / 14.7 |
| cases_corrected, 2024 weeks: correlation / R^2 (mean of random runs) | 0.790 / 0.305 |
| cases_corrected, 2024 weeks: real / predicted total cases | 41,698 / 35,143 |
| cases_corrected, 2024 weeks: real weeks inside the 95/90/85% bands (%) | 22.0 / 16.0 / 16.0 |
| cases_corrected: peak week real / predicted | 2022: 2022-11-04 / 2022-11-25; 2023: 2023-07-28 / 2023-10-13; 2024: 2024-11-01 / 2024-10-25 |

<!-- RESULTS:END -->

## 7. Status
Built 2026-12-14 (step ⑤ part b, Anusha's decision).

## 8. Notes
1. The 2022–2023 cases do not pin down how long immunity lasts: on the training weeks R² is about the same for every mean years immune (one_wave 0.697–0.733, two_waves 0.736–0.762, Dhaka column, `immunity_comparison.csv`). The training loss is lowest for lifelong immunity (with 2 years it is about 11% higher on one_wave and 15% higher on two_waves), but lifelong immunity gives no 2024 wave. So the years immune are taken from the literature, not from the fit, and not from the 2024 test weeks.
2. With fading immunity the model gives a 2024 wave. In the comparison (no randomness, Dhaka column) the 2024 correlation is 0.753 / 0.675 (one_wave, 1 / 2 years immune) and 0.903 / 0.962 (two_waves), against −0.516 and −0.533 for lifelong immunity; with 3 years or more it falls again.
3. Main run (2 years immune), Dhaka column. two_waves, mean of the random runs: 2024 correlation 0.766, R² 0.310, 34,368 predicted against 38,546 real reported cases; without randomness: correlation 0.957 but R² 0.077 (16,301 predicted: the wave has the right shape but is too small). one_wave is weak: mean of the random runs, training weeks R² 0.027 (44,263 predicted against 148,912 real; without randomness 0.730) and 2024 correlation 0.324, R² −0.293 (69,479 predicted); without randomness 2024 correlation 0.694, R² 0.056.
4. Not fixed: the 2022 wave is far too small (weeks ending in 2022, Dhaka column: two_waves about 1,800 predicted, mean of the random runs, and about 3,900 without randomness; one_wave about 600 and 2,100; real 39,194). In the model dengue starts from a few imported cases in January 2022, with about 89–94% of people not immune on 1 Jan 2022 (`start_share_check.csv`; 82–90% at the start of the warm-up year, raised by fading immunity in 2021), so 2022 is only the build-up to 2023. The 2023 peak is still late (mean of the random runs: 13 Oct on both tracks; real 28 Jul).
5. Early 2024 is too high in the random runs: from January to July 2024 their mean is about 370–820 cases per week on two_waves and 840–1,930 on one_wave, while the real weeks are below 200 (Dhaka column). This is one reason why only about 20% (two_waves) and 37–48% (one_wave) of the real weeks are inside the 95% band.
6. The fitted values change: about 0.37–0.39 adult female mosquitoes per person and a reported share of about 0.013 (about 1 in 80 infections reported); with lifelong immunity (S09c, dengue from 1 Jan 2022) the reported share was about 0.04–0.06. The best fit lies in a narrow valley at C / N_H ≈ 0.1, along which the not-immune share is poorly pinned down; for two_waves, cases_corrected, it is 0.900, the upper edge of the finer grid. In `fit_loss_map.png`, "not-immune share at start" means the start of the warm-up year.
7. The years immune is a fixed choice from one study (Bangkok, a different city). With 1 year immune the 2024 test would look better, with 3 years worse; choosing by the test year would not be fair.
8. The step notebook runs the full settings (about 1–2 minutes per track).

## 9. Change log
- 2026-12-14: step created (step ⑤ part b, DECISIONS P28). First run with the years immune chosen by the training loss (it chose lifelong). Its comparison table already showed the 2024 scores of every years-immune value when the fixed value of 2 years (the Reich et al. 2013 mean) was chosen; 1 year would have given better 2024 scores. This was before the verifier and supervisor checks.
- 2026-12-14 (verifier 65): not-immune share on 1 Jan 2022 saved (`start_share_check.csv`); §3.2 and §8 reworded (training loss, Salje et al., one_wave, early 2024, grid edge). S09d rerun; its other outputs unchanged. S09c's `s09_copy` got an `extra` argument so that S09d can add the waning event (S09c's outputs unchanged, byte for byte).
- 2026-12-14: `waning_copy` got a `more` argument (more text changes of simulate()) for S09e; S09d rerun, outputs unchanged byte for byte.

## 10. Shown to the professor?
Not yet.

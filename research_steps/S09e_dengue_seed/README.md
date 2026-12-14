# S09e_dengue_seed

## 1. Purpose
Step ⑤, part c (Anusha 14 Dec; DECISIONS P29): dengue already present on 1 Jan 2022. The S09d model (the full dengue model with the Mordecai et al. 2017 dengue rates and immunity fading after 2 years) with one change: on 1 Jan 2022 some people are already infectious. Fitted to the Dhaka weekly cases of 2022–2023 and tested on 2024, without and with randomness, for both tracks and both dengue columns. S09, S09c and S09d are not changed.

## 2. Why this step is needed
In S09d dengue starts from a few imported cases in January 2022, so the 2022 wave is far too small and 2022 is only the build-up to 2023 (S09d README §8). Dengue was present in Dhaka at the end of 2021: Bangladesh reported 28,429 dengue hospitalisations in 2021 (Directorate General of Health Services, as reported by The Financial Express, 1 Jan 2022). Box 9 of the flowchart; tracker row R-E4; questions Q19–Q21.

## 3. Equations
1. The S09d model (S09 README §3; S09c README §3; S09d README §3: imports only from 1 Jan 2022, Hr → Hs at rate ω Hr with 2 years immune on average), with one change: at the first step of 1 Jan 2022, I0 people move from Hs to Hi (at most all of Hs). I0 = 0 is S09d.
2. Comparison (`seed_comparison.csv`, no randomness, coarse grid): for each dengue column and each I0 in {0, 10, 30, 100, 300, 1,000, 3,000, 10,000, 30,000, 100,000}, the best fit over C / N_H (49 log-spaced points, 0.02–64) and the not-immune share at the start of the warm-up year (17 points, 0.2–1.0); the reported share in closed form (S09 README §3.5). I0 is a starting value and is fitted on the training weeks, like the other values.
3. Main run, at the I0 with the lowest training loss for the Dhaka column: S09's own fit (coarse grid, then a 15 × 15 finer grid over C / N_H and the not-immune share) and random version (200 runs per column, 95/90/85% bands), unchanged. Training weeks end in 2022–2023, test weeks in 2024; temperature parameters fitted without 2024.
4. The predicted cases are the people becoming infectious (He → Hi) and the imports, times the reported share. The I0 people moved on 1 Jan 2022 are not counted as cases.

## 4. Inputs
S01 (daily_data.csv), S02 (`params_without_test_year`), S04, S09, S09c and S09d (their code); settings `dengue`, `dengue_mordecai`, `dengue_waning`, `dengue_seed`, `mosquito`, `warmup_days`, `sin_limit`, `test_year`.

## 5. Outputs
`figures/S09e_dengue_seed/<track>/`: `seed_comparison.csv`, `loss_by_seed.png`, `start_share_check.csv` and the S09 outputs of the main run (`fitted_values.csv`, `fit_grid.csv`, `fit_valley.csv`, `import_sensitivity.csv`, `scores.csv`, `band_coverage.csv`, `weekly_cases.csv`, `cases_bands_95_90_85.png`, `fit_loss_map.png`), `results.json`.

## 6. Results (filled in automatically by `run.py` from `figures/S09e_dengue_seed/<track>/results.json`)
<!-- RESULTS:START -->
**Track `one_wave`** (run 2026-12-14 14:15, fingerprint `2bb5a990a2819700`)

| Result | Value |
|---|---|
| mean years immune (fixed, as S09d) | 2 |
| infectious people on 1 Jan 2022 in the main run (best for the Dhaka column) | 30,000 |
| Dengue Cases in dhaka: best I0 (coarse grid) | 30,000 |
| Dengue Cases in dhaka, I0 = 0 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.865, 0.726 / 0.675, 0.074 |
| Dengue Cases in dhaka, I0 = 10 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.866, 0.729 / 0.689, 0.067 |
| Dengue Cases in dhaka, I0 = 30 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.866, 0.730 / 0.712, 0.055 |
| Dengue Cases in dhaka, I0 = 100 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.861, 0.722 / 0.688, 0.112 |
| Dengue Cases in dhaka, I0 = 300 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.853, 0.711 / 0.442, 0.011 |
| Dengue Cases in dhaka, I0 = 1,000 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.853, 0.712 / 0.534, 0.051 |
| Dengue Cases in dhaka, I0 = 3,000 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.832, 0.678 / 0.384, 0.090 |
| Dengue Cases in dhaka, I0 = 10,000 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.852, 0.685 / 0.527, 0.126 |
| Dengue Cases in dhaka, I0 = 30,000 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.848, 0.676 / 0.712, 0.318 |
| Dengue Cases in dhaka, I0 = 100,000 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.867, 0.608 / 0.769, 0.398 |
| cases_corrected: best I0 (coarse grid) | 30,000 |
| cases_corrected, I0 = 0 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.863, 0.721 / 0.724, 0.021 |
| cases_corrected, I0 = 10 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.860, 0.716 / 0.696, 0.057 |
| cases_corrected, I0 = 30 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.862, 0.720 / 0.720, 0.045 |
| cases_corrected, I0 = 100 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.861, 0.719 / 0.738, 0.057 |
| cases_corrected, I0 = 300 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.848, 0.700 / 0.449, 0.003 |
| cases_corrected, I0 = 1,000 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.849, 0.705 / 0.542, 0.043 |
| cases_corrected, I0 = 3,000 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.849, 0.705 / 0.629, 0.098 |
| cases_corrected, I0 = 10,000 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.849, 0.686 / 0.536, 0.122 |
| cases_corrected, I0 = 30,000 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.860, 0.682 / 0.744, 0.316 |
| cases_corrected, I0 = 100,000 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.867, 0.616 / 0.778, 0.407 |
| Dengue Cases in dhaka: not-immune share, start of the warm-up year / 1 Jan 2022 (main run) | 0.279 / 0.569 |
| cases_corrected: not-immune share, start of the warm-up year / 1 Jan 2022 (main run) | 0.300 / 0.582 |
| Dengue Cases in dhaka: mean adult female mosquitoes per person, 2022-2024 (no randomness) | 0.3 |
| Dengue Cases in dhaka: carrying capacity per person (C / N_H) / not-immune share / reported share | 0.09 / 0.279 / 0.0197 |
| Dengue Cases in dhaka, training weeks: correlation / R^2 (mean of random runs) | 0.662 / 0.000 |
| Dengue Cases in dhaka, training weeks: real / predicted total cases | 148,912 / 43,553 |
| Dengue Cases in dhaka, training weeks: real weeks inside the 95/90/85% bands (%) | 49.0 / 41.2 / 35.3 |
| Dengue Cases in dhaka, 2024 weeks: correlation / R^2 (mean of random runs) | 0.818 / 0.321 |
| Dengue Cases in dhaka, 2024 weeks: real / predicted total cases | 38,546 / 65,864 |
| Dengue Cases in dhaka, 2024 weeks: real weeks inside the 95/90/85% bands (%) | 50.0 / 48.0 / 44.0 |
| Dengue Cases in dhaka: peak week real / predicted | 2022: 2022-11-04 / 2022-11-04; 2023: 2023-07-28 / 2023-10-13; 2024: 2024-11-08 / 2024-10-11 |
| cases_corrected: mean adult female mosquitoes per person, 2022-2024 (no randomness) | 0.3 |
| cases_corrected: carrying capacity per person (C / N_H) / not-immune share / reported share | 0.09 / 0.300 / 0.0203 |
| cases_corrected, training weeks: correlation / R^2 (mean of random runs) | 0.657 / 0.009 |
| cases_corrected, training weeks: real / predicted total cases | 157,091 / 48,592 |
| cases_corrected, training weeks: real weeks inside the 95/90/85% bands (%) | 51.0 / 38.2 / 31.4 |
| cases_corrected, 2024 weeks: correlation / R^2 (mean of random runs) | 0.845 / 0.430 |
| cases_corrected, 2024 weeks: real / predicted total cases | 41,698 / 64,403 |
| cases_corrected, 2024 weeks: real weeks inside the 95/90/85% bands (%) | 52.0 / 48.0 / 46.0 |
| cases_corrected: peak week real / predicted | 2022: 2022-11-04 / 2022-11-11; 2023: 2023-07-28 / 2023-10-13; 2024: 2024-11-01 / 2024-10-11 |

**Track `two_waves`** (run 2026-12-14 14:17, fingerprint `962840ba7d18f8f0`)

| Result | Value |
|---|---|
| mean years immune (fixed, as S09d) | 2 |
| infectious people on 1 Jan 2022 in the main run (best for the Dhaka column) | 30,000 |
| Dengue Cases in dhaka: best I0 (coarse grid) | 30,000 |
| Dengue Cases in dhaka, I0 = 0 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.882, 0.760 / 0.962, 0.091 |
| Dengue Cases in dhaka, I0 = 10 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.880, 0.754 / 0.958, 0.142 |
| Dengue Cases in dhaka, I0 = 30 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.881, 0.758 / 0.959, 0.134 |
| Dengue Cases in dhaka, I0 = 100 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.882, 0.761 / 0.962, 0.108 |
| Dengue Cases in dhaka, I0 = 300 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.881, 0.761 / 0.959, 0.175 |
| Dengue Cases in dhaka, I0 = 1,000 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.880, 0.765 / 0.929, 0.001 |
| Dengue Cases in dhaka, I0 = 3,000 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.884, 0.769 / 0.936, 0.067 |
| Dengue Cases in dhaka, I0 = 10,000 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.877, 0.745 / 0.889, 0.120 |
| Dengue Cases in dhaka, I0 = 30,000 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.898, 0.769 / 0.957, 0.526 |
| Dengue Cases in dhaka, I0 = 100,000 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.845, 0.665 / 0.931, 0.650 |
| cases_corrected: best I0 (coarse grid) | 30,000 |
| cases_corrected, I0 = 0 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.878, 0.749 / 0.964, 0.076 |
| cases_corrected, I0 = 10 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.878, 0.750 / 0.965, 0.072 |
| cases_corrected, I0 = 30 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.878, 0.750 / 0.966, 0.064 |
| cases_corrected, I0 = 100 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.878, 0.752 / 0.965, 0.094 |
| cases_corrected, I0 = 300 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.877, 0.753 / 0.966, 0.102 |
| cases_corrected, I0 = 1,000 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.877, 0.759 / 0.933, -0.012 |
| cases_corrected, I0 = 3,000 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.882, 0.767 / 0.940, 0.055 |
| cases_corrected, I0 = 10,000 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.873, 0.742 / 0.894, 0.109 |
| cases_corrected, I0 = 30,000 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.896, 0.772 / 0.960, 0.517 |
| cases_corrected, I0 = 100,000 (coarse grid, no randomness): training / 2024 correlation, R^2 | 0.840, 0.664 / 0.935, 0.649 |
| Dengue Cases in dhaka: not-immune share, start of the warm-up year / 1 Jan 2022 (main run) | 0.225 / 0.537 |
| cases_corrected: not-immune share, start of the warm-up year / 1 Jan 2022 (main run) | 0.239 / 0.546 |
| Dengue Cases in dhaka: mean adult female mosquitoes per person, 2022-2024 (no randomness) | 0.4 |
| Dengue Cases in dhaka: carrying capacity per person (C / N_H) / not-immune share / reported share | 0.10 / 0.225 / 0.0173 |
| Dengue Cases in dhaka, training weeks: correlation / R^2 (mean of random runs) | 0.736 / 0.479 |
| Dengue Cases in dhaka, training weeks: real / predicted total cases | 148,912 / 100,486 |
| Dengue Cases in dhaka, training weeks: real weeks inside the 95/90/85% bands (%) | 19.6 / 17.6 / 13.7 |
| Dengue Cases in dhaka, 2024 weeks: correlation / R^2 (mean of random runs) | 0.874 / 0.554 |
| Dengue Cases in dhaka, 2024 weeks: real / predicted total cases | 38,546 / 46,678 |
| Dengue Cases in dhaka, 2024 weeks: real weeks inside the 95/90/85% bands (%) | 26.0 / 20.0 / 14.0 |
| Dengue Cases in dhaka: peak week real / predicted | 2022: 2022-11-04 / 2022-11-18; 2023: 2023-07-28 / 2023-10-20; 2024: 2024-11-08 / 2024-10-25 |
| cases_corrected: mean adult female mosquitoes per person, 2022-2024 (no randomness) | 0.4 |
| cases_corrected: carrying capacity per person (C / N_H) / not-immune share / reported share | 0.10 / 0.239 / 0.0180 |
| cases_corrected, training weeks: correlation / R^2 (mean of random runs) | 0.732 / 0.476 |
| cases_corrected, training weeks: real / predicted total cases | 157,091 / 106,469 |
| cases_corrected, training weeks: real weeks inside the 95/90/85% bands (%) | 21.6 / 18.6 / 15.7 |
| cases_corrected, 2024 weeks: correlation / R^2 (mean of random runs) | 0.888 / 0.561 |
| cases_corrected, 2024 weeks: real / predicted total cases | 41,698 / 47,064 |
| cases_corrected, 2024 weeks: real weeks inside the 95/90/85% bands (%) | 32.0 / 24.0 / 20.0 |
| cases_corrected: peak week real / predicted | 2022: 2022-11-04 / 2022-11-18; 2023: 2023-07-28 / 2023-10-20; 2024: 2024-11-01 / 2024-10-25 |

<!-- RESULTS:END -->

## 7. Status
Built 2026-12-14 (step ⑤ part c, Anusha's decision).

## 8. Notes
1. The training loss is lowest at I0 = 30,000 on both tracks and both columns (`seed_comparison.csv`, `loss_by_seed.png`); it falls from I0 = 0 to 30,000 and rises again at 100,000. The values tried are far apart, so the best I0 is only known to lie between 10,000 and 100,000. The not-immune share of the comparison sits at or near its lower limit for the large I0 values (two_waves 0.20 at I0 = 30,000; one_wave 0.30–0.35 at 30,000 and 0.20 at 100,000), so the choice also depends on that limit.
2. 2022 is larger and the 2022 peak earlier (no randomness, comparison rows, Dhaka column): predicted reported cases in weeks ending in 2022 about 19,800 (one_wave) and 23,400 (two_waves) at I0 = 30,000, against about 2,000 and 4,000 at I0 = 0 (real 39,194); 2022 peak week 4 Nov (one_wave) and 11 Nov (two_waves), real 4 Nov.
3. Main run (I0 = 30,000), Dhaka column. two_waves: without randomness, 2024 correlation 0.954, R² 0.518 (S09d: 0.957, 0.077); mean of the random runs, 2024 correlation 0.874, R² 0.554 (S09d: 0.766, 0.310), training weeks R² 0.479. one_wave: without randomness 2024 correlation 0.730, R² 0.331; mean of the random runs 2024 correlation 0.818, R² 0.321, but training weeks R² 0.000 (43,553 predicted against 148,912 real).
4. Not fixed: the 2023 peak is still late (mean of the random runs: 13 Oct on one_wave, 20 Oct on two_waves; real 28 Jul); the random runs give too few cases in 2022 (weeks ending in 2022: about 7,000 on one_wave and 11,600 on two_waves, against 20,100 and 23,000 without randomness and 39,194 real) and too many in early 2024 (January–July 2024, mean of the random runs about 390–1,100 cases per week on two_waves and 580–1,620 on one_wave; real below 200, Dhaka column); the real weeks inside the 95% band are about 20–32% (two_waves) and about 49–52% (one_wave).
5. The fitted I0 = 30,000 looks large: with a reported share of about 0.017–0.020, it would mean several hundred reported cases among the people already infectious on 1 Jan 2022, while the real Dhaka cases in the first week of 2022 were 21. Cases were falling through December 2021 (about 580 dengue hospitalisations in Dhaka in December, The Financial Express, about 19 a day on average; 7 new cases in Dhaka on 27 December, Dhaka Tribune; 31 patients in hospital in Dhaka on 31 December, The Financial Express; 21 cases in the first week of 2022 in our data). With the model's reported share (about 0.0185) and about 10 days infectious, the late-December and early-January numbers suggest about 1,500–4,000 infectious people at the start of 2022, 8–20 times fewer than 30,000; even the December average gives about 10,000, about 3 times fewer. The seed also puts people only into Hi (no exposed people, no infected mosquitoes), so I0 stands for how much infection there is at the start, not an exact count. The large I0 also changes the other fitted values: the not-immune share is about 0.54–0.58 on 1 Jan 2022 (0.22–0.30 at the start of the warm-up year), against 0.89–0.94 in S09d. So the 2024 gain comes almost entirely from a start that is not realistic. At I0 = 1,000–3,000 the training loss already falls by about two thirds of its full drop (one_wave 29,963 → 23,148, two_waves 25,538 → 18,708; at 30,000: 19,844 and 14,918), but (comparison rows, no randomness, Dhaka column) the 2024 R² is 0.051–0.090 (one_wave) and 0.001–0.067 (two_waves), against 0.074 and 0.091 at I0 = 0 (S09d), and 2022 is about 6,000–9,200 (one_wave) and 8,600–12,800 (two_waves) predicted reported cases against 39,194 real. With a realistic start, 2024 is not better than S09d and 2022 stays far too small.
6. I0 and the not-immune share both act on the size of the first waves, so they can trade off against each other; with only two training years, I0 adds one more fitted value.
7. The step notebook runs the full settings (about 1–2 minutes per track).

## 9. Change log
- 2026-12-14: step created (step ⑤ part c, DECISIONS P29). The first run tried I0 up to 10,000 and put the best value at 10,000, the upper edge; the range was widened to 100,000 before any check.
- 2026-12-14 (verifier 67): §8 and the records now say plainly that the gain over S09d comes from the unrealistically large I0; late-2021 numbers and the grid-edge note added. S09d's `waning_copy` got a `more` argument so that S09e can add the start change (S09d's outputs unchanged, byte for byte).

## 10. Shown to the professor?
Not yet.

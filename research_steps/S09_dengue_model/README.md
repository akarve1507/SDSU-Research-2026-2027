# S09_dengue_model

## 1. Purpose
Step ⑤: the full dengue model of Vaidya and Wang (Eq. 2.1, Table 2.1) driven by each track's temperature model, fitted to the Dhaka weekly dengue cases of 2022–2023 and tested on 2024 (the temperature parameters are also fitted without 2024: S02 `params_without_test_year`), without and with randomness, for both tracks and both dengue columns. Anusha decided on 14 Dec to build it (DECISIONS P23).

## 2. Why this step is needed
The professor (10 Dec §1): the full dengue model (8–9 equations), maybe a second paper. DECISIONS G9 (full dengue model chosen), P15 (both dengue columns), P16 and P23 (checkpoint). Box 9 of the flowchart; tracker rows R-E4, R-E3, questions Q4, Q17.

## 3. Equations
Mosquitoes: A (aquatic), Ms, Me, Mi (adult females: susceptible, exposed, infectious). Humans: Hs, He, Hi, Hr. Temperature T(t) from the track's model (hourly steps).
1. Events and rates (Vaidya and Wang Eq. 2.1, Table 2.1; δ, θ, μ_a, μ_m from S04; γ_m, β_m, β_h from Table 2.1):
   - eggs: k δ(T) max(1 − A/C, 0) (Ms + Me + Mi) → A; A → Ms: θ(T) A; A dies: μ_a(T) A;
   - Ms → Me: b β_m(T) Ms Hi / N_h; Me → Mi: γ_m(T) Me; adult deaths: μ_m(T) Ms, μ_m(T) Me, μ_m(T) Mi;
   - births: Λ_h → Hs; Hs → He: b β_h(T) Hs Mi / N_h; He → Hi: γ_h He; Hi → Hr: α_h Hi; human deaths: μ_h in each human group;
   - imported infections: ι per day (a fixed number), Hs → Hi.
2. Values: N_H = 10,278,882 (Dhaka North 5,979,537 + Dhaka South 4,299,345; BBS Census 2022, preliminary, as reported by Prothom Alo, 27 Jul 2022); μ_h = 4.22 × 10⁻⁵ per day, b = 0.1, γ_h = 0.1, α_h = 0.1 (Table 2.1); k = 0.5 (S04).
3. Claude's choices (not in the paper; tracker Q17, to be checked with the professor): Λ_h = μ_h N_H (the number of people stays the same); C = (carrying capacity per person) × N_H, where C is the carrying capacity of the aquatic stage A (not the number of adults; with the fitted values the adult females are about 3.5 C); ι = 1 imported infection per day; start on 1 Jan 2021 (one warm-up year) with A = Ms = C/2, nobody infected, Hs = s0 N_H and Hr = (1 − s0) N_H (s0 = not-immune share).
4. Predicted reported cases per week = ρ × (people becoming infectious in that week: He → Hi and imports); ρ = reported share.
5. Fit (no randomness: the smooth temperature with the mean day–night wave), separately for each dengue column: carrying capacity per person (C / N_H) on 49 log-spaced points from 4 to 256, s0 on 17 points from 0.2 to 1.0, then a 15 × 15 finer grid around the best point. ρ for each point in closed form: the loss Σ (√(ρ x) − √y)² over the training weeks (x predicted, y real cases per week) is smallest at ρ = (Σ √(x y) / Σ x)² (at most 1). s0 is at least 0.2 because more than 80% of people in Dhaka had antibodies to some dengue type (Salje et al., eLife 2019); the model has one dengue type, so immunity to it is at most that share.
6. Training weeks: complete weeks (7 days) whose last day is in 2022 or 2023; test weeks: complete weeks ending in 2024. A week with a missing day in a dengue column is left out for that column.
7. Random version: each of the 16 events and the imports gets one √(rate) dW term (Allen's method, as S04), with the random temperature of S04 (one_wave: A_temp with |sin θ_m| ≥ 0.1; two_waves: X with the exact OU step; random ε_d); 200 runs per dengue column with the fitted values; bands: 95/90/85% of the runs' weekly reported cases. The bands contain only the model's randomness, not the randomness of reporting.
8. Imports check: ι = 0.1, 1 and 10 per day with the fitted C / N_H and s0 (ρ refitted).
9. Reported for the fitted values: the mean number of adult female mosquitoes per person (Ms + Me + Mi) / N_H over 2022–2024, without randomness.

## 4. Inputs
S01 (daily_data.csv: both dengue columns), S02 (`params_without_test_year`), S04 (the mosquito rates δ, θ, μ_a, μ_m, from its code); settings `dengue` (config/tracks.yaml), `mosquito`, `warmup_days`, `sin_limit`, `test_year`.

## 5. Outputs
`figures/S09_dengue_model/<track>/`: `fitted_values.csv`, `fit_grid.csv`, `fit_valley.csv`, `import_sensitivity.csv`, `scores.csv`, `band_coverage.csv`, `weekly_cases.csv`, `cases_bands_95_90_85.png`, `fit_loss_map.png`, `results.json`.

## 6. Results (filled in automatically by `run.py` from `figures/S09_dengue_model/<track>/results.json`)
<!-- RESULTS:START -->
**Track `one_wave`** (run 2026-12-14 01:22, fingerprint `3c0664865112bdda`)

| Result | Value |
|---|---|
| Dengue Cases in dhaka: mean adult female mosquitoes per person, 2022-2024 (no randomness) | 320.6 |
| Dengue Cases in dhaka: carrying capacity per person (C / N_H) / not-immune share / reported share | 89.40 / 0.200 / 0.0684 |
| Dengue Cases in dhaka, training weeks: correlation / R^2 (mean of random runs) | 0.376 / -0.235 |
| Dengue Cases in dhaka, training weeks: real / predicted total cases | 148,912 / 28,045 |
| Dengue Cases in dhaka, training weeks: real weeks inside the 95/90/85% bands (%) | 27.5 / 21.6 / 19.6 |
| Dengue Cases in dhaka, 2024 weeks: correlation / R^2 (mean of random runs) | -0.191 / -0.295 |
| Dengue Cases in dhaka, 2024 weeks: real / predicted total cases | 38,546 / 61,922 |
| Dengue Cases in dhaka, 2024 weeks: real weeks inside the 95/90/85% bands (%) | 40.0 / 30.0 / 28.0 |
| Dengue Cases in dhaka: peak week real / predicted | 2022: 2022-11-04 / 2022-12-30 (still rising at the end of the year); 2023: 2023-07-28 / 2023-12-22; 2024: 2024-11-08 / 2024-04-12 |
| cases_corrected: mean adult female mosquitoes per person, 2022-2024 (no randomness) | 312.8 |
| cases_corrected: carrying capacity per person (C / N_H) / not-immune share / reported share | 87.21 / 0.207 / 0.0691 |
| cases_corrected, training weeks: correlation / R^2 (mean of random runs) | 0.369 / -0.237 |
| cases_corrected, training weeks: real / predicted total cases | 157,091 / 31,002 |
| cases_corrected, training weeks: real weeks inside the 95/90/85% bands (%) | 27.5 / 23.5 / 19.6 |
| cases_corrected, 2024 weeks: correlation / R^2 (mean of random runs) | -0.360 / -0.338 |
| cases_corrected, 2024 weeks: real / predicted total cases | 41,698 / 65,628 |
| cases_corrected, 2024 weeks: real weeks inside the 95/90/85% bands (%) | 34.0 / 26.0 / 24.0 |
| cases_corrected: peak week real / predicted | 2022: 2022-11-04 / 2022-12-30 (still rising at the end of the year); 2023: 2023-07-28 / 2023-12-29; 2024: 2024-11-01 / 2024-04-12 |

**Track `two_waves`** (run 2026-12-14 01:23, fingerprint `3604709bf58b90b9`)

| Result | Value |
|---|---|
| Dengue Cases in dhaka: mean adult female mosquitoes per person, 2022-2024 (no randomness) | 114.4 |
| Dengue Cases in dhaka: carrying capacity per person (C / N_H) / not-immune share / reported share | 32.80 / 0.736 / 0.0195 |
| Dengue Cases in dhaka, training weeks: correlation / R^2 (mean of random runs) | 0.543 / 0.186 |
| Dengue Cases in dhaka, training weeks: real / predicted total cases | 148,912 / 81,491 |
| Dengue Cases in dhaka, training weeks: real weeks inside the 95/90/85% bands (%) | 16.7 / 13.7 / 13.7 |
| Dengue Cases in dhaka, 2024 weeks: correlation / R^2 (mean of random runs) | -0.633 / -0.837 |
| Dengue Cases in dhaka, 2024 weeks: real / predicted total cases | 38,546 / 35,893 |
| Dengue Cases in dhaka, 2024 weeks: real weeks inside the 95/90/85% bands (%) | 16.0 / 14.0 / 10.0 |
| Dengue Cases in dhaka: peak week real / predicted | 2022: 2022-11-04 / 2022-12-23; 2023: 2023-07-28 / 2023-11-24; 2024: 2024-11-08 / 2024-01-05 |
| cases_corrected: mean adult female mosquitoes per person, 2022-2024 (no randomness) | 209.8 |
| cases_corrected: carrying capacity per person (C / N_H) / not-immune share / reported share | 60.16 / 0.371 / 0.0392 |
| cases_corrected, training weeks: correlation / R^2 (mean of random runs) | 0.530 / 0.172 |
| cases_corrected, training weeks: real / predicted total cases | 157,091 / 86,861 |
| cases_corrected, training weeks: real weeks inside the 95/90/85% bands (%) | 18.6 / 14.7 / 12.7 |
| cases_corrected, 2024 weeks: correlation / R^2 (mean of random runs) | -0.638 / -0.838 |
| cases_corrected, 2024 weeks: real / predicted total cases | 41,698 / 38,934 |
| cases_corrected, 2024 weeks: real weeks inside the 95/90/85% bands (%) | 12.0 / 12.0 / 12.0 |
| cases_corrected: peak week real / predicted | 2022: 2022-11-04 / 2022-12-16; 2023: 2023-07-28 / 2023-11-24; 2024: 2024-11-01 / 2024-01-05 |

<!-- RESULTS:END -->

## 7. Status
Built 2026-12-14 (Anusha's decision to build the full model).

## 8. Notes
1. Two values cannot be told apart: the loss has a long valley (`fit_loss_map.png`, `fit_valley.csv`) where a larger C / N_H goes with a smaller not-immune share. Along the valley (coarse grid) the product C / N_H × not-immune share stays between about 18 and 23 (one_wave) and between about 20 and 26 (two_waves), and the best loss for each not-immune share is within 2% (one_wave) and 4% (two_waves) of the overall best. So the fitted pair is not reliable: on one_wave the best point lies on the lower limit s0 = 0.2 (C / N_H about 87–89, about 313–321 adult females per person), and on two_waves the two dengue columns give very different pairs (C / N_H 32.8 with s0 0.736, and 60.2 with s0 0.371). The reported share ρ also changes along the valley (about 0.01–0.07).
2. The timing is wrong (mean of the random runs). On two_waves the 2023 wave peaks on 24 Nov; the real peak is 28 Jul. On one_wave there is no clear yearly wave after 2023. The cases rise through 2023 and stay at about 1,000–1,500 per week (Dhaka column) and 1,000–1,700 (cases_corrected) from December 2023 to the end of 2024, highest in April 2024. So the one_wave peak weeks of 2023 and 2024 are only the highest weeks of this long plateau. With temperature only, the model cannot give the earlier peak of 2023.
3. 2024 (test year) does not match: the correlation between predicted and real weekly cases is negative on both tracks, for the fit without randomness and for the mean of the random runs. The totals are of the right size on some lines (for example one_wave without randomness about 42,400 against 38,546 real; two_waves random mean about 35,900), but the cases come in the wrong weeks. Real waves also change with the dengue type in circulation and with rain, which the model does not have.
4. The fit is made without randomness. The mean of the random runs is lower in 2022–2023 than the fitted line (one_wave about 28,000 against about 96,000 reported cases; two_waves about 81,500 against about 107,500), because the random temperature changes when and how big the waves are. The real weeks inside the 95% band: about 28% (one_wave) and 17–19% (two_waves) of the training weeks (`band_coverage.csv`). The 2024 coverage on one_wave (40% and 34% in the 95% band) comes from a wide band (about 2,400 cases per week), not from a good match.
5. Imports change the result a lot (`import_sensitivity.csv`): with the same fitted values, 0.1 imports per day gives a much larger 2024 wave and 10 per day a much smaller one. Of the three values, 1 per day fits the training weeks best, but this value has no Dhaka data.
6. Peak weeks marked "still rising at the end of the year" are not real peaks: the wave goes on into the next year.
7. In the random version each compartment is set to 0 if a step makes it negative (as in S04). When the numbers of infected people or mosquitoes are small, this raises the mean of the random runs a little.
8. The last week of 2024 has only 4 days; it is left out of the fit, the scores and the figure.
9. The step notebook runs the full settings (about 50 s per track).

## 9. Change log
- 2026-12-13: exploration only (`explore_full_model.py`; old README in `archive/README_explore_2026-12-13.md`).
- 2026-12-14: step box built (Anusha's decision, DECISIONS P23, P24): fit to the Dhaka weekly cases and random version, both tracks and both columns. The C / N_H grid was widened from 4–64 to 4–256 after the first run put the best point on its upper edge.
- 2026-12-14 (verifier 56): imports changed to a fixed number per day (the code had used ι × Hs / N_h); the label "mosquitoes per person" corrected to "carrying capacity per person (C / N_H)" and the adult females per person added; the temperature parameters fitted without 2024 are used; peak weeks still rising at the end of the year are marked; the 4-day last week is left out of the figure. Both tracks rerun.

## 10. Shown to the professor?
Not yet.

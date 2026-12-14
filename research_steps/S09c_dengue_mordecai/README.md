# S09c_dengue_mordecai

## 1. Purpose
Step ⑤ test (Anusha 14 Dec; DECISIONS P27): do other published temperature curves for the dengue rates fix the timing of the full dengue model? The S09 model, fit and random version run unchanged (S09's own code), with four dengue rates taken from the *Aedes aegypti* thermal responses of Mordecai et al. 2017, for both tracks and both dengue columns. S09 itself is not changed.

## 2. Why this step is needed
S09 gives waves late in the year (S09 README §8). With the Table 2.1 dengue rates transmission is most suitable at about 27.5 °C, and γ_m gives about 1,941 days from exposed to infectious mosquito at 28 °C (tracker Q19, Q20; archived S09b). Mordecai et al. 2017 found that dengue transmission by *Ae. aegypti* peaks at 29.1 °C (95% CI 28.4–29.8 °C). Box 9 of the flowchart; tracker row R-E4; questions Q19, Q20.

## 3. Equations
1. The S09 model (Vaidya and Wang Eq. 2.1; S09 README §3), with these changes:
   - Ms → Me: a(T) pMI(T) Ms Hi / N_h (in S09: b β_m(T) Ms Hi / N_h);
   - Hs → He: a(T) b(T) Hs Mi / N_h (in S09: b β_h(T) Hs Mi / N_h);
   - Me → Mi: PDR(T) Me (in S09: γ_m(T) Me).
2. Each curve is a Brière curve f(T) = c T (T − T0) √(Tm − T) for T0 < T < Tm, otherwise 0 (pMI and b at most 1). Values (Mordecai et al. 2017, PLoS Negl Trop Dis 11: e0005568, as listed in Table 3 of Nature Communications 12: 1233, 2021; the PDR rate constant from the 2017 supplement, Table S2):
   - biting rate a: c = 2.02 × 10⁻⁴, T0 = 13.35, Tm = 40.08 (per day);
   - infection, human → mosquito, pMI: c = 4.91 × 10⁻⁴, T0 = 12.22, Tm = 37.46;
   - infectiousness, mosquito → human, b: c = 8.49 × 10⁻⁴, T0 = 17.05, Tm = 35.83;
   - exposed → infectious mosquito, PDR: c = 6.65 × 10⁻⁵, T0 = 10.68, Tm = 45.90 (per day; value of the Mordecai et al. 2017 supplement, Table S2; the 2021 table prints 6.56 × 10⁻⁵, which looks like two swapped digits).
   b is used for mosquito → human and pMI for human → mosquito, as Mordecai et al. define them. At 28 °C: a = 0.288 per day, pMI = 0.667, b = 0.728, 1 / PDR = 7.3 days.
3. Unchanged: the mosquito life cycle (δ, θ, μ_a, μ_m from S04 / Vaidya and Wang), the human values and Claude's choices (P24), the fit and the random version (S09 README §3), temperature parameters fitted without 2024. Only the grid for C / N_H is changed (`dengue_mordecai`): 49 log-spaced points from 0.02 to 64, because waves start at much lower C / N_H with these rates.
4. Temperature check (as in the archived S09b): the R0 shape at a constant temperature with A = C, R0² ∝ (a pMI)(a b) PDR / (PDR + μ_m) × θ / μ_m² (`temperature_suitability.csv`, `monthly_suitability.csv`). It uses the S04 mosquito life cycle, so its peak is not the same as Mordecai's own R0 peak (29.1 °C).
5. Warm-up check (`warmup_check.csv`): at the fitted values, the new infectious people in the warm-up year 2021 and the not-immune share on 1 Jan 2022.
6. Second fit without randomness (`start_2022_fit.csv`): the same model, but imports start only on 1 Jan 2022, so there is no dengue in the warm-up year. Only the coarse grid is used (no finer grid, no random runs). s0 is the not-immune share at the start of the warm-up year; births in 2021 raise it a little by 1 Jan 2022 (also saved).

## 4. Inputs
S01 (daily_data.csv), S02 (`params_without_test_year`), S04 and S09 (their code); settings `dengue`, `dengue_mordecai`, `mosquito`, `warmup_days`, `sin_limit`, `test_year`.

## 5. Outputs
`figures/S09c_dengue_mordecai/<track>/`: the S09 outputs (`fitted_values.csv`, `fit_grid.csv`, `fit_valley.csv`, `import_sensitivity.csv`, `scores.csv`, `band_coverage.csv`, `weekly_cases.csv`, `cases_bands_95_90_85.png`, `fit_loss_map.png`) and `temperature_suitability.csv`, `monthly_suitability.csv`, `warmup_check.csv`, `start_2022_fit.csv`, `results.json`.

## 6. Results (filled in automatically by `run.py` from `figures/S09c_dengue_mordecai/<track>/results.json`)
<!-- RESULTS:START -->
**Track `one_wave`** (run 2026-12-14 13:16, fingerprint `02416c8194301dc3`)

| Result | Value |
|---|---|
| temperature of the highest suitability (C) / mean days exposed -> infectious at 28 C | 30.0 / 7.3 |
| Dengue Cases in dhaka: warm-up year 2021 (fitted values): new infectious people / not-immune share on 1 Jan 2022 | 10,793 / 0.246 |
| cases_corrected: warm-up year 2021 (fitted values): new infectious people / not-immune share on 1 Jan 2022 | 10,577 / 0.218 |
| Dengue Cases in dhaka, imports only from 1 Jan 2022, no randomness (coarse grid): C / N_H / not-immune share at the start of the warm-up year (on 1 Jan 2022) / reported share | 0.249 / 0.350 (0.360) / 0.0365 |
| Dengue Cases in dhaka, imports only from 1 Jan 2022: training / 2024 correlation, R^2 | 0.867, 0.733 / -0.516, -0.586 |
| Dengue Cases in dhaka, imports only from 1 Jan 2022: 2024 real / predicted total cases | 38,546 / 4,315 |
| cases_corrected, imports only from 1 Jan 2022, no randomness (coarse grid): C / N_H / not-immune share at the start of the warm-up year (on 1 Jan 2022) / reported share | 0.249 / 0.350 (0.360) / 0.0384 |
| cases_corrected, imports only from 1 Jan 2022: training / 2024 correlation, R^2 | 0.861, 0.721 / -0.520, -0.593 |
| cases_corrected, imports only from 1 Jan 2022: 2024 real / predicted total cases | 41,698 / 4,543 |
| Dengue Cases in dhaka: mean adult female mosquitoes per person, 2022-2024 (no randomness) | 0.9 |
| Dengue Cases in dhaka: carrying capacity per person (C / N_H) / not-immune share / reported share | 0.26 / 0.236 / 0.0741 |
| Dengue Cases in dhaka, training weeks: correlation / R^2 (mean of random runs) | 0.607 / -0.232 |
| Dengue Cases in dhaka, training weeks: real / predicted total cases | 148,912 / 21,410 |
| Dengue Cases in dhaka, training weeks: real weeks inside the 95/90/85% bands (%) | 47.1 / 41.2 / 37.3 |
| Dengue Cases in dhaka, 2024 weeks: correlation / R^2 (mean of random runs) | 0.911 / 0.579 |
| Dengue Cases in dhaka, 2024 weeks: real / predicted total cases | 38,546 / 38,463 |
| Dengue Cases in dhaka, 2024 weeks: real weeks inside the 95/90/85% bands (%) | 96.0 / 90.0 / 74.0 |
| Dengue Cases in dhaka: peak week real / predicted | 2022: 2022-11-04 / 2022-11-11; 2023: 2023-07-28 / 2023-10-20; 2024: 2024-11-08 / 2024-10-11 |
| cases_corrected: mean adult female mosquitoes per person, 2022-2024 (no randomness) | 1.1 |
| cases_corrected: carrying capacity per person (C / N_H) / not-immune share / reported share | 0.29 / 0.207 / 0.0850 |
| cases_corrected, training weeks: correlation / R^2 (mean of random runs) | 0.599 / -0.222 |
| cases_corrected, training weeks: real / predicted total cases | 157,091 / 24,891 |
| cases_corrected, training weeks: real weeks inside the 95/90/85% bands (%) | 47.1 / 43.1 / 40.2 |
| cases_corrected, 2024 weeks: correlation / R^2 (mean of random runs) | 0.909 / 0.603 |
| cases_corrected, 2024 weeks: real / predicted total cases | 41,698 / 45,590 |
| cases_corrected, 2024 weeks: real weeks inside the 95/90/85% bands (%) | 60.0 / 54.0 / 52.0 |
| cases_corrected: peak week real / predicted | 2022: 2022-11-04 / 2022-11-04; 2023: 2023-07-28 / 2023-11-03; 2024: 2024-11-01 / 2024-10-11 |

**Track `two_waves`** (run 2026-12-14 13:17, fingerprint `8b6c94eea9dcd991`)

| Result | Value |
|---|---|
| temperature of the highest suitability (C) / mean days exposed -> infectious at 28 C | 30.0 / 7.3 |
| Dengue Cases in dhaka: warm-up year 2021 (fitted values): new infectious people / not-immune share on 1 Jan 2022 | 2,167,051 / 0.003 |
| cases_corrected: warm-up year 2021 (fitted values): new infectious people / not-immune share on 1 Jan 2022 | 2,167,083 / 0.003 |
| Dengue Cases in dhaka, imports only from 1 Jan 2022, no randomness (coarse grid): C / N_H / not-immune share at the start of the warm-up year (on 1 Jan 2022) / reported share | 0.413 / 0.200 (0.212) / 0.0568 |
| Dengue Cases in dhaka, imports only from 1 Jan 2022: training / 2024 correlation, R^2 | 0.880, 0.762 / -0.533, -0.586 |
| Dengue Cases in dhaka, imports only from 1 Jan 2022: 2024 real / predicted total cases | 38,546 / 1,396 |
| cases_corrected, imports only from 1 Jan 2022, no randomness (coarse grid): C / N_H / not-immune share at the start of the warm-up year (on 1 Jan 2022) / reported share | 0.413 / 0.200 (0.212) / 0.0600 |
| cases_corrected, imports only from 1 Jan 2022: training / 2024 correlation, R^2 | 0.880, 0.760 / -0.538, -0.594 |
| cases_corrected, imports only from 1 Jan 2022: 2024 real / predicted total cases | 41,698 / 1,476 |
| Dengue Cases in dhaka: mean adult female mosquitoes per person, 2022-2024 (no randomness) | 14.1 |
| Dengue Cases in dhaka: carrying capacity per person (C / N_H) / not-immune share / reported share | 4.04 / 0.200 / 0.4506 |
| Dengue Cases in dhaka, training weeks: correlation / R^2 (mean of random runs) | 0.792 / 0.612 |
| Dengue Cases in dhaka, training weeks: real / predicted total cases | 148,912 / 127,039 |
| Dengue Cases in dhaka, training weeks: real weeks inside the 95/90/85% bands (%) | 21.6 / 20.6 / 18.6 |
| Dengue Cases in dhaka, 2024 weeks: correlation / R^2 (mean of random runs) | 0.948 / 0.667 |
| Dengue Cases in dhaka, 2024 weeks: real / predicted total cases | 38,546 / 44,272 |
| Dengue Cases in dhaka, 2024 weeks: real weeks inside the 95/90/85% bands (%) | 30.0 / 26.0 / 18.0 |
| Dengue Cases in dhaka: peak week real / predicted | 2022: 2022-11-04 / 2022-11-11; 2023: 2023-07-28 / 2023-10-06; 2024: 2024-11-08 / 2024-11-01 |
| cases_corrected: mean adult female mosquitoes per person, 2022-2024 (no randomness) | 14.4 |
| cases_corrected: carrying capacity per person (C / N_H) / not-immune share / reported share | 4.14 / 0.200 / 0.4748 |
| cases_corrected, training weeks: correlation / R^2 (mean of random runs) | 0.810 / 0.642 |
| cases_corrected, training weeks: real / predicted total cases | 157,091 / 137,121 |
| cases_corrected, training weeks: real weeks inside the 95/90/85% bands (%) | 29.4 / 20.6 / 16.7 |
| cases_corrected, 2024 weeks: correlation / R^2 (mean of random runs) | 0.967 / 0.650 |
| cases_corrected, 2024 weeks: real / predicted total cases | 41,698 / 41,770 |
| cases_corrected, 2024 weeks: real weeks inside the 95/90/85% bands (%) | 24.0 / 18.0 / 16.0 |
| cases_corrected: peak week real / predicted | 2022: 2022-11-04 / 2022-11-11; 2023: 2023-07-28 / 2023-09-29; 2024: 2024-11-01 / 2024-11-01 |

<!-- RESULTS:END -->

## 7. Status
Built 2026-12-14 (test, Anusha's decision).

## 8. Notes
1. With these rates the most suitable temperature is about 30 °C (`temperature_suitability.csv`), and the Dhaka months April–September (29.4–30.6 °C) are all near the highest suitability (0.99–1.00 of the highest; October 0.96). An exposed mosquito becomes infectious after about 7.3 days at 28 °C (S09: about 1,941 days).
2. The timing of 2022–2023 is much better when dengue starts only on 1 Jan 2022 (`start_2022_fit.csv`, no randomness, coarse grid; the not-immune share is 0.350 at the start of the warm-up year on one_wave and 0.200, the lower limit, on two_waves; 0.360 and 0.212 on 1 Jan 2022): training weeks correlation / R² 0.867 / 0.733 (one_wave) and 0.880 / 0.762 (two_waves), Dhaka column; peak weeks 2022: 25 Nov and 18 Nov (real 4 Nov), 2023: 8 Sep and 25 Aug (real 28 Jul). But 2024 fails: after the 2023 wave almost nobody is left who can get dengue, and the model predicts 4,315 (one_wave) and 1,396 (two_waves) reported cases in the 2024 test weeks against 38,546 real (correlation −0.52 and −0.53).
3. The main fit (dengue from the start of the warm-up year, as in S09) looks better on two_waves only because of a large epidemic in the warm-up year: about 2.17 million new infectious people in 2021, and only 0.3% of people not immune on 1 Jan 2022 (`warmup_check.csv`). Dhaka had no epidemic of this size in 2021: Bangladesh as a whole reported 28,429 dengue hospitalisations in 2021 (Directorate General of Health Services, as reported by The Financial Express, 1 Jan 2022). After it, the model runs on births and imports, the fitted not-immune share (0.200, the lower limit) does not describe 2022, and the reported share becomes about 0.45–0.47, which is too high for dengue. So its two_waves scores (2024, mean of the random runs: correlation 0.948, R² 0.667, Dhaka column; peak weeks 11 Nov 2022 and 1 Nov 2024) do not show that the model works. one_wave has no such epidemic (about 10,800 in 2021; not-immune share 0.25 on 1 Jan 2022), but its random runs mostly miss 2022–2023 (about 21,400 predicted against 148,912 real reported cases in the training weeks) and its 2024 depends strongly on imports (`import_sensitivity.csv`, no randomness: 137,238, 16,372 and 3,533 predicted reported cases in 2024 for 0.1, 1 and 10 imports per day; Dhaka column).
4. Other weak points of the main fit: the 2023 wave peaks late (two_waves: 6 Oct and 29 Sep; real 28 Jul); the 2022 wave is too small (mean of the random runs, weeks ending in 2022: about 13,200 on two_waves and 2,900 on one_wave, against 39,194 real); and the off-season is too high on two_waves (weeks ending January–June 2024: about 12,900 predicted against 1,332 real).
5. What this means: the Mordecai rates fix most of the timing problem of S09, but with one dengue type and lifelong immunity the model, with the fitted values, cannot give a wave every year when 2022–2023 are fitted well. Real Dhaka waves also come from new dengue types and from fading immunity; the model needs a way for people to become not immune again (tracker Q21).
6. The loss valley (`fit_valley.csv`) is flat: for each not-immune share the best loss is within 5% of the overall best (coarse grid; largest 4.5%, one_wave cases_corrected).
7. These rates come from a different study than the mosquito life cycle (S04, Vaidya and Wang), so the model mixes two sources. They were chosen after S09 failed on 2024, so 2024 is not a fully blind test for this choice. Three values are fitted from two training years.
8. The step notebook runs the full settings (about 3 minutes per track).

## 9. Change log
- 2026-12-14: step created (test, DECISIONS P27).
- 2026-12-14 (verifier 62): PDR rate constant corrected to 6.65 × 10⁻⁵ (Mordecai et al. 2017 supplement); warm-up check and the fit with imports only from 1 Jan 2022 added; §8 rewritten (the two_waves main fit rests on a warm-up epidemic). Both tracks rerun.
- 2026-12-14 (verifier 63): not-immune share in the 2022-start fit saved both at the start of the warm-up year and on 1 Jan 2022; wording fixes. Both tracks rerun.
- 2026-12-14: `s09_copy` got an `extra` argument (more text changes of simulate()) for S09d; S09c rerun, outputs unchanged byte for byte.

## 10. Shown to the professor?
Not yet.

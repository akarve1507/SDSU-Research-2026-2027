# S10_dengue_vs_data

## 1. Purpose
Step ⑤: the professor's rough dengue check (10 Dec §2; DECISIONS G2, P15), for both tracks and both dengue columns. Whether it replaces the full model (S09) in the proposal is the 15 Dec checkpoint decision (P16), written as a proposal in P23 for Anusha.

## 2. Why this step is needed
The professor (10 Dec §2; DECISIONS G2): Dhaka has no mosquito counts, so our model predicts the mosquito numbers; to compare with real data, assume dengue cases = α × M (a fixed fraction of the adult mosquitoes) and match this with the Dhaka daily dengue cases; it is not exact, and this must be stated as a drawback. Box 10 of the flowchart; tracker row R-E2.

## 3. Equations
predicted cases(t) = α × M(t), M(t) = mean adult female mosquitoes of the 200 random runs (seed 1) of S04 on day t.
α = Σ M(t) y(t) / Σ M(t)² over the training years (least squares through zero; days with a missing count are left out), y = real daily cases.
Band: α × (2.5% and 97.5% of M over the 200 runs).
Scores for the training years, the test year and all years: RMSE, correlation, R² = 1 − Σ(y − pred)² / Σ(y − ȳ)², real and predicted totals.
Dengue columns (DECISIONS P15): "Dengue Cases in dhaka" (as reported) and "cases_corrected" (each Friday replaced by the average of Thursday and Saturday, rounded up).

## 4. Inputs
S01 (daily_data.csv), S04 (daily_adults.csv); settings `dengue_column`, `test_year`. Both columns are always used (P15); the `dengue_column` setting is recorded but not used.

## 5. Outputs
`figures/S10_dengue_vs_data/<track>/` results.json, alpha_check.csv, predicted_cases.csv, alpha_check.png.

## 6. Results (filled in automatically by `run.py` from `figures/S10_dengue_vs_data/<track>/results.json`)
<!-- RESULTS:START -->
**Track `one_wave`** (run 2026-12-16 23:27, fingerprint `5c69dd5ef6822961`)

| Result | Value |
|---|---|
| Dengue Cases in dhaka: alpha (cases per adult mosquito per day) | 0.00640813 |
| Dengue Cases in dhaka, training years: correlation / R^2 | 0.321 / 0.027 |
| Dengue Cases in dhaka, training years: real / predicted total cases | 149,054 / 152,987 |
| Dengue Cases in dhaka, 2024: correlation / R^2 | 0.574 / -0.373 |
| Dengue Cases in dhaka, 2024: real / predicted total cases | 39,133 / 75,359 |
| cases_corrected: alpha (cases per adult mosquito per day) | 0.0067645 |
| cases_corrected, training years: correlation / R^2 | 0.325 / 0.028 |
| cases_corrected, training years: real / predicted total cases | 157,235 / 161,299 |
| cases_corrected, 2024: correlation / R^2 | 0.591 / -0.352 |
| cases_corrected, 2024: real / predicted total cases | 42,374 / 79,550 |

**Track `two_waves`** (run 2026-12-16 23:27, fingerprint `7d7d8e26a9233d68`)

| Result | Value |
|---|---|
| Dengue Cases in dhaka: alpha (cases per adult mosquito per day) | 0.00666724 |
| Dengue Cases in dhaka, training years: correlation / R^2 | 0.477 / 0.084 |
| Dengue Cases in dhaka, training years: real / predicted total cases | 149,054 / 160,430 |
| Dengue Cases in dhaka, 2024: correlation / R^2 | 0.509 / -0.398 |
| Dengue Cases in dhaka, 2024: real / predicted total cases | 39,133 / 79,028 |
| cases_corrected: alpha (cases per adult mosquito per day) | 0.00703527 |
| cases_corrected, training years: correlation / R^2 | 0.487 / 0.088 |
| cases_corrected, training years: real / predicted total cases | 157,235 / 169,120 |
| cases_corrected, 2024: correlation / R^2 | 0.529 / -0.370 |
| cases_corrected, 2024: real / predicted total cases | 42,374 / 83,391 |

<!-- RESULTS:END -->

## 7. Status
Built 2026-12-13 (under Anusha's autopilot instruction). Verifier and supervisor reports: `checks/` (verifier 51, supervisor 52).

## 8. Notes
**Plain conclusion.** The rough check does not match the data. On 2022–2023 it explains less than 10% of the day-to-day change in cases (R² 0.03–0.09), and for 2024 it predicts about twice the real number of cases (75,359 and 79,028 predicted vs 39,133 reported); its 2024 R² (−0.35 to −0.40) is worse than using the 2024 average. The 2024 correlation (0.51–0.59) is higher only because the 2024 cases rise in Oct–Nov, when M is also high.

**Why it does not match (drawbacks, as the professor asked):**
1. The predicted mosquito numbers change little over the year: M is 28,439–36,845 (one_wave) and 22,310–37,483 (two_waves). So α × M stays at about 150–265 cases a day all year, while the real cases are only about 2–10 a day in Jan–May and up to 1,327 a day at the peak.
2. M is almost the same every year (yearly averages differ by less than 1%), but the real cases are not: 39,220 in 2022, 109,834 in 2023, 39,133 in 2024. α is fitted on 2022–2023, which includes the large 2023 epidemic, so 2024 is predicted about twice too high.
3. The timing differs: M peaks every year around 8–10 Oct (one_wave) and 7–9 Nov (two_waves); the real cases peaked on 30 Oct 2022, 26 Jul 2023 and 5 Nov 2024.
4. A delay does not help: shifting M later by up to 60 days does not raise the correlation by more than 0.002 (reported column: one_wave 0.356 with no delay, 0.277 with 30 days; two_waves 0.460 with no delay, 0.461 with 7 days, 0.434 with 30 days).
5. The check has no human immunity and no build-up of infection from one year to the next, and it assumes a fixed reporting fraction. These are what the full model (S09) adds.
6. α has no meaning by itself: M grows with the chosen carrying capacity C = 10,000 (DECISIONS G7), so "cases per adult mosquito" is only a relative number.
Whether α needs its own randomness is still open (tracker Q2).

## 9. Change log
- 2026-12-13: step created under Anusha's autopilot instruction (step ⑤; DECISIONS P16, P23 proposal); §8 conclusion and reasons added (verifier 51, supervisor 52).

## 10. Shown to the professor?
Not yet.

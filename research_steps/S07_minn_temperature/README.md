# S07_minn_temperature

## 1. Purpose
Step ② of Anusha's plan: the MINN (Math-model Informed Neural Network) for each track's temperature model, in the two forms the professor asked for, with the statistics he asked for.

## 2. Why this step is needed
- 7 Dec: "loss = model + data", training the network by forcing the differential equation (notes/meetings/2026-12-07…).
- 10 Dec: with randomness there is no single solution, so also learn the mean and the spread (moment matching, SPINODE) and try equation-forcing with randomness (DECISIONS G3).
- DECISIONS C7, C8: error regression line and t-test. G5: write down where the equation and dW are used.
- Box 4 of the flowchart; tracker rows R-D2, R-D3, R-D5, R-D6.

## 3. Equations
State y = (y1, ε_d), both following linear equations dy = (a(t) + k(t) y) dt + σ dW:
- one_wave: y1 = A, a = r_m ε̄_m sin θ_m, k = (2π/365) cos θ_m / sin θ_m − r_m (|sin θ_m| ≥ 0.1), σ = σ_m; daily mean T = T_m + A.
- two_waves: y1 = X, a = 0, k = −r, σ = σ; daily mean T = S(t) + X, S(t) = T_m + ε_1 sin θ_1 + ε_2 sin θ_2, θ_1 = (2π/365)(t + φ_1), θ_2 = (4π/365)(t + φ_2).
- ε_d (both): a = r_d ε̄_d, k = −r_d, σ = σ_d; daily max and min = T ± ε_d.

Exact mean m and variance v: dm/dt = a + k m, dv/dt = 2 k v + σ², m(0) = y(0), v(0) = 0 (RK4, step 1/240 day).

**Part A (7 Dec loss).** The network gives the state y_θ(t0, y0, s) = y0 + net(features) for 0 ≤ s ≤ h.
Loss = Σ (dy_θ/ds − (a + k y_θ))² [model part, at 8 random s per start day] + (y_θ(t0, y0, 0) − y0)² [start part] + λ (g(y_θ(t0, y0, h)) − data(t0 + h))² [data part, g = (mean, max, min), only days whose start day and target day are both outside the test year], λ = 0 or 1.
Where the equation is used: in the model part. Where dW is used: nowhere in the loss; dW is used only in the Monte Carlo reference. Because the equations are linear, the expected value follows the equation without the noise, so with λ = 0 this network predicts the expected temperature; with λ = 1 the data part pulls it away from the expected value toward the 2022–2023 data. Accuracy is measured against the exact mean; the 2000-path Monte Carlo reference is kept, and its own difference from the exact mean is in its row.

**Part B (moments).** The network gives m and v of y1 and ε_d at t0 + s; m = y0 + s·(…), v = s·softplus(…)·σ², so m(0) = y0, v(0) = 0.
- Method 1 (equation-forcing on the moments): loss = (dm/ds − (a + k m))² + ((dv/ds − (2 k v + σ²))/σ²)² for both variables. The equation is used in the loss; dW enters through the σ² term (Itô).
- Method 2 (moment matching, SPINODE): simulate 64 random paths per start day with dW (Euler–Maruyama), take their sample mean and variance at each path step, loss = (m − sample mean)² + ((v − sample variance)/σ²)². The equation and dW are used to make the paths.
- 95% band = mean ± 1.96 √v.

**Part C (statistics).** For each version: RMSE against the real data (Part A: all days and target days in 2024; Part B: all days); error regression (error = MINN − x against x; perfect: slope 0, intercept 0; DECISIONS C7); t-test of DECISIONS C8 (best-fit line y = m x + c with y = the MINN value; Welch two-sample t-test between x and the line values ŷ; p > 0.05 = not statistically different). x is the exact mean of the stochastic equations (both parts), and in a second row the real data. With a least-squares line, the average of ŷ equals the average of y, so this t-test only asks whether the average MINN value equals the average of x. A large p-value means that no average shift was found, not that every day is close; the relative errors and the largest error show that. The test treats the ~1095 days as independent; nearby days are alike, so the true p-values are larger than shown.

Network: 5 inputs (y1/scale, (ε_d0 − ε̄_d)/1.3, sin θ(t0), cos θ(t0), s/h; scale 5 for one_wave, 2 for two_waves; θ uses φ_m or φ_1) → 3 × 32 tanh → 2 (Part A) or 4 (Part B); Adam lr 0.01 → 0.001 after 60% of 3000 steps; 256 start days per step; 5 runs; float64. Reference for Part A: exact mean (RK4); also 2000 Monte Carlo paths per day. Seeds: runs 0–4 (network and start days); Method 2 paths: seed 1000 + run; Monte Carlo reference: seed 7. Method 2 path steps: 24 for 1 day, 28 for 7 days; Monte Carlo reference: 24 steps a day at 1 day, 4 a day at 7 days.

## 4. Inputs
S01 (daily_data.csv), S02 (params_all_years). The temperature parameters are fitted on all three years, 2024 included; only the data part of Part A leaves 2024 out. Fully out-of-sample parameters (`params_without_test_year`) are not used here. Settings `temperature_model`, `sin_limit`, `test_year`, `minn`.

## 5. Outputs
`figures/S07_minn_temperature/<track>/` results.json, partA_runs.csv, partB_runs.csv, partC_regression_ttest.csv, predictions.csv, moments_band.png, partA_error_regression.png.

## 6. Results (filled in automatically by `run.py` from `figures/S07_minn_temperature/<track>/results.json`)
<!-- RESULTS:START -->
**Track `one_wave`** (run 2026-12-16 22:37, fingerprint `1ad4c7afbb99ecc9`)

| Result | Value |
|---|---|
| A, 1 d, lambda 0.0: rel. error vs exact mean, mean (%) | 0.032 |
| A, 1 d, lambda 0.0: largest error vs exact mean (C) | 0.274 |
| A, 1 d, lambda 0.0: RMSE vs data, mean, all days / 2024 (C) | 1.031 / 1.177 |
| A, 1 d, lambda 1.0: rel. error vs exact mean, mean (%) | 1.67 |
| A, 1 d, lambda 1.0: largest error vs exact mean (C) | 4.659 |
| A, 1 d, lambda 1.0: RMSE vs data, mean, all days / 2024 (C) | 0.863 / 1.209 |
| A, 1 d, stochastic equations (Monte Carlo): rel. error vs exact mean, mean (%) | 0.068 |
| A, 1 d, stochastic equations (Monte Carlo): RMSE vs data, mean, all days / 2024 (C) | 1.031 / 1.174 |
| A, 1 d, exact mean: RMSE vs data, mean, all days / 2024 (C) | 1.031 / 1.177 |
| B, 1 d, method 1: temperature spread (sd) error vs exact (%) | 0.196 |
| B, 1 d, method 1: real day inside 95% band, all days / 2024 (%) | 93.86 / 90.11 |
| B, 1 d, method 2: temperature spread (sd) error vs exact (%) | 0.775 |
| B, 1 d, method 2: real day inside 95% band, all days / 2024 (%) | 94.01 / 90.22 |
| B, 1 d, exact: real day inside 95% band, all days / 2024 (%) | 93.88 / 90.16 |
| A, 7 d, lambda 0.0: rel. error vs exact mean, mean (%) | 0.502 |
| A, 7 d, lambda 0.0: largest error vs exact mean (C) | 3.092 |
| A, 7 d, lambda 0.0: RMSE vs data, mean, all days / 2024 (C) | 1.890 / 2.070 |
| A, 7 d, lambda 1.0: rel. error vs exact mean, mean (%) | 4.69 |
| A, 7 d, lambda 1.0: largest error vs exact mean (C) | 5.043 |
| A, 7 d, lambda 1.0: RMSE vs data, mean, all days / 2024 (C) | 1.409 / 2.139 |
| A, 7 d, stochastic equations (Monte Carlo): rel. error vs exact mean, mean (%) | 0.149 |
| A, 7 d, stochastic equations (Monte Carlo): RMSE vs data, mean, all days / 2024 (C) | 1.897 / 2.054 |
| A, 7 d, exact mean: RMSE vs data, mean, all days / 2024 (C) | 1.891 / 2.045 |
| B, 7 d, method 1: temperature spread (sd) error vs exact (%) | 0.441 |
| B, 7 d, method 1: real day inside 95% band, all days / 2024 (%) | 94.34 / 92.08 |
| B, 7 d, method 2: temperature spread (sd) error vs exact (%) | 1.723 |
| B, 7 d, method 2: real day inside 95% band, all days / 2024 (%) | 94.69 / 92.40 |
| B, 7 d, exact: real day inside 95% band, all days / 2024 (%) | 94.31 / 92.08 |
| C, 1 d, part A, lambda = 0.0: t-test p-value (x = exact mean) | 0.9975 |
| C, 1 d, part A, lambda = 1.0: t-test p-value (x = exact mean) | 0.3463 |
| C, 1 d, part B, method 1: t-test p-value (x = exact mean) | 0.9948 |
| C, 1 d, part B, method 2: t-test p-value (x = exact mean) | 0.9921 |
| C, 7 d, part A, lambda = 0.0: t-test p-value (x = exact mean) | 0.7905 |
| C, 7 d, part A, lambda = 1.0: t-test p-value (x = exact mean) | 0.083 |
| C, 7 d, part B, method 1: t-test p-value (x = exact mean) | 0.9946 |
| C, 7 d, part B, method 2: t-test p-value (x = exact mean) | 0.9982 |

**Track `two_waves`** (run 2026-12-16 23:07, fingerprint `baf658ff01c61e34`)

| Result | Value |
|---|---|
| A, 1 d, lambda 0.0: rel. error vs exact mean, mean (%) | 0.005 |
| A, 1 d, lambda 0.0: largest error vs exact mean (C) | 0.021 |
| A, 1 d, lambda 0.0: RMSE vs data, mean, all days / 2024 (C) | 0.994 / 1.140 |
| A, 1 d, lambda 1.0: rel. error vs exact mean, mean (%) | 1.655 |
| A, 1 d, lambda 1.0: largest error vs exact mean (C) | 4.745 |
| A, 1 d, lambda 1.0: RMSE vs data, mean, all days / 2024 (C) | 0.833 / 1.208 |
| A, 1 d, stochastic equations (Monte Carlo): rel. error vs exact mean, mean (%) | 0.069 |
| A, 1 d, stochastic equations (Monte Carlo): RMSE vs data, mean, all days / 2024 (C) | 0.993 / 1.137 |
| A, 1 d, exact mean: RMSE vs data, mean, all days / 2024 (C) | 0.994 / 1.140 |
| B, 1 d, method 1: temperature spread (sd) error vs exact (%) | 0.024 |
| B, 1 d, method 1: real day inside 95% band, all days / 2024 (%) | 95.07 / 92.90 |
| B, 1 d, method 2: temperature spread (sd) error vs exact (%) | 0.466 |
| B, 1 d, method 2: real day inside 95% band, all days / 2024 (%) | 95.03 / 92.79 |
| B, 1 d, exact: real day inside 95% band, all days / 2024 (%) | 95.07 / 92.90 |
| A, 7 d, lambda 0.0: rel. error vs exact mean, mean (%) | 0.046 |
| A, 7 d, lambda 0.0: largest error vs exact mean (C) | 0.433 |
| A, 7 d, lambda 0.0: RMSE vs data, mean, all days / 2024 (C) | 1.571 / 1.733 |
| A, 7 d, lambda 1.0: rel. error vs exact mean, mean (%) | 3.816 |
| A, 7 d, lambda 1.0: largest error vs exact mean (C) | 4.287 |
| A, 7 d, lambda 1.0: RMSE vs data, mean, all days / 2024 (C) | 1.340 / 2.111 |
| A, 7 d, stochastic equations (Monte Carlo): rel. error vs exact mean, mean (%) | 0.118 |
| A, 7 d, stochastic equations (Monte Carlo): RMSE vs data, mean, all days / 2024 (C) | 1.573 / 1.738 |
| A, 7 d, exact mean: RMSE vs data, mean, all days / 2024 (C) | 1.571 / 1.734 |
| B, 7 d, method 1: temperature spread (sd) error vs exact (%) | 0.064 |
| B, 7 d, method 1: real day inside 95% band, all days / 2024 (%) | 95.13 / 92.90 |
| B, 7 d, method 2: temperature spread (sd) error vs exact (%) | 1.824 |
| B, 7 d, method 2: real day inside 95% band, all days / 2024 (%) | 95.57 / 93.66 |
| B, 7 d, exact: real day inside 95% band, all days / 2024 (%) | 95.13 / 92.90 |
| C, 1 d, part A, lambda = 0.0: t-test p-value (x = exact mean) | 0.9988 |
| C, 1 d, part A, lambda = 1.0: t-test p-value (x = exact mean) | 0.3084 |
| C, 1 d, part B, method 1: t-test p-value (x = exact mean) | 0.9994 |
| C, 1 d, part B, method 2: t-test p-value (x = exact mean) | 0.9909 |
| C, 7 d, part A, lambda = 0.0: t-test p-value (x = exact mean) | 0.9969 |
| C, 7 d, part A, lambda = 1.0: t-test p-value (x = exact mean) | 0.0399 |
| C, 7 d, part B, method 1: t-test p-value (x = exact mean) | 0.9969 |
| C, 7 d, part B, method 2: t-test p-value (x = exact mean) | 0.9732 |

<!-- RESULTS:END -->

## 7. Status
Built 2026-12-13. Verifier and supervisor reports: `checks/`.

## 8. Notes
Same network, loss parts, training settings and seeds as notebook 05 / docs/09 (Part A) and notebook 07 / docs/11 (Part B), now for both tracks and with Part C. Seven differences (DECISIONS P20), so old tables and these results do not match digit for digit:
1. ε̄_m = 4.542046 (S02 fit) instead of 4.541995 (DECISIONS P8 note); Method 1 values change in the 3rd–4th digit.
2. Data part: only days whose start day **and** target day are both outside the test year. Notebook 05 checked only the start day, so the first 1 (1 day ahead) or 7 (7 days ahead) target days of 2024 entered its data part.
3. 2024 columns: target day in 2024 (366 days), as in notebook 07. Notebook 05 used start day in 2024 (365 days at 1 day, 359 at 7 days).
4. Monte Carlo reference: a new random generator (seed 7) for each horizon. Notebook 05 used one generator for both horizons, so its 7-day reference is a different random sample (the 1-day reference is the same).
5. Method 2 random numbers are drawn as randn(M·K, 2) (as in notebook 05), not randn(2, M·K) (notebook 07), so the random paths differ; Method 2 values differ within their run-to-run spread.
6. The band figure and Part C use the average of the 5 runs (notebook 07's figure used run 0).
7. Part A accuracy is measured against the exact mean (RK4 on the mean equation). The 2000-path Monte Carlo reference of notebook 05 is kept; its own difference from the exact mean (sampling noise plus the Euler step of 1/24 day at 1 day and 1/4 day at 7 days) is in its row.

The per-run times in the CSV files were measured while other runs shared the computer; they are not the method's speed.
By the C8 rule, every version is not statistically different from the exact mean of the stochastic equations except Part A with λ = 1 at 7 days on the two_waves track (p = 0.0399; one_wave: p = 0.083). There the data part moves the 7-day prediction on average 0.32 °C above the equations' average (one_wave: 0.25 °C); d = mean(MINN) − mean(exact mean) from `predictions.csv`.
Against the real data, the same version (Part A, λ = 1, 7 days) is also statistically different on both tracks (one_wave p = 0.0208, two_waves p = 0.0491; on average 0.37 and 0.32 °C above the data); all other versions have p > 0.29.
Part A and Part B values in the results table are averages over the 5 runs (for the largest error: the average of each run's largest error).
one_wave, 7 days, λ = 0: 95% of days are within 0.52 °C of the exact mean, but a few hot days (exact mean 29.8–32.8 °C) are off by up to about 3 °C.
The 2024 RMSE of the daily max and min does not improve the same way: from λ = 0 to λ = 1 the daily min improves on one_wave (1 and 7 days) and on two_waves at 1 day, but is worse on two_waves at 7 days (1.936 → 2.015); the daily max is about the same on one_wave and worse on two_waves (7 days 2.330 → 2.601).
When λ = 0 and λ = 1 are compared, look at the 2024 RMSE as well as the all-days RMSE: the data part is trained on 2022–2023, so the all-days RMSE flatters λ = 1.
Open questions for the professor: Q3 and Q12 (Part B), Q10 (the loss uses ε_d, not B), Q13 (horizons), Q14 (regression line and t-test for the new networks).
The step notebook's saved outputs come from a check run with reduced settings (RESEARCH_QUICK=1: 40 steps, 2 runs, 50 Monte Carlo paths, 1-day horizon only); the full results are the files above.

## 9. Change log
- 2026-12-13: step created (DECISIONS P8, P19).
- 2026-12-13: verifier 44 / supervisor 45 fixes: Part A against the exact mean, largest and 95th-percentile error, 2024 RMSE for mean/max/min, Part C also against the real data, predictions saved, RESEARCH_QUICK guard; rerun.
- 2026-12-13: summary keys: 2024 RMSE and 2024 coverage are shown as 'all days / 2024' text; the per-λ Monte Carlo key is not in the summary (it stays in partA_runs.csv) (verifier 49, accepted by supervisor 52).

## 10. Shown to the professor?
Not yet.

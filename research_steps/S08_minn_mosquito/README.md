# S08_minn_mosquito

## 1. Purpose
Step ④c: a MINN for the combined temperature + mosquito model, for both tracks. The network takes a start state and gives the mean and the spread of the mosquito numbers (aquatic A and adults M) 1 to 7 days later. The start state is the date, that day's temperature state (y1 and ε_d from the data) and the mosquito numbers at the end of that day (A0, M0). Dhaka has no mosquito counts, so A0 and M0 come from random runs of the S04 model. The weather after the start day is not an input: the model's own random temperature takes its place.

## 2. Why this step is needed
The professor (10 Dec §4): first "solve" — a network trained by our stochastic model; once trained, any weather input gives the output (mosquito population). DECISIONS D1 (repeat everything for mosquitoes, network included), G3 (learn the moments; moment matching), P18 (kept as the last part of step 4). Box 8 of the flowchart; tracker rows R-B5, R-D3, R-D4, R-D5, R-D6.

## 3. Equations
The S04 equations, unchanged (temperature: one_wave A_temp with |sin θ_m| ≥ 0.1, two_waves X with the exact OU step; ε_d; mosquitoes with one √λ dW term per event; hourly steps; A, M clipped at 0). The coupled model is nonlinear, so there are no exact moment equations; the network learns the moments by **moment matching** (SPINODE idea, docs/11 Method 2).

1. Start points: the end of every day of 2022–2024 (except the last 7). Each start point has that day's real temperature state (y1 from the data; ε_d = (T_max − T_min)/2) and a mosquito state (A0, M0) from each of 4 random runs of the S04 model at the end of that day. The paths start at that moment (t0 = day + 1).
2. From each start point, 64 random paths of the S04 equations (dW in temperature and in the mosquito events) give the sample mean and variance of A and M at the end of each day s = 1…7.
3. Network: inputs (y1/5 for one_wave or y1/2 for two_waves, (ε_d0 − ε̄_d)/1.3, sin θ(t0), cos θ(t0), (C − A0)/(0.02 C), M0/(4C), s/7) → 3 × 32 tanh → 4 numbers. Mean = start state + s·(…)·scale, variance = s·softplus(…)·scale². Here scale = median sd of the paths at s = 7 (training points, at least 1). At s = 0 the mean is the start state and the variance is 0. A0 is always close to C (A0/C is almost always between 0.97 and 0.99), so the network is given the gap C − A0 and not A0/C; with A0/C it did not learn the mean of A (§9).
4. Loss = ((mean − sample mean)/w_s)² + (log variance − log sample variance − 1/(K − 1))². Here w_s = median sd of the paths at day s (training points) and K = 64 paths. The 1/(K − 1) term corrects the small-sample bias E[log s²] ≈ log σ² − 1/(K − 1), which holds for normally distributed paths. M at 7 days is a little skewed, so the predicted spread can be up to about 1% too low. Training uses only start points whose end day is not in the test year. 10,000 training steps.
5. Where the equation and dW are used (DECISIONS G5): the S04 equations with dW are used in three places. (1) They make the mosquito start states (4 random S04 runs). (2) They make the 64 random paths from each start point; the network learns the sample mean and variance of these paths. (3) They make the 2000 paths of the check. The loss has no equation term: the network sees the equations only through the mean and variance of the paths. It never sees real mosquito numbers (there are none).

Check: a large Monte Carlo (2000 paths) from 10 start days for each end year 2022, 2023 and 2024 (30 days, first start run). It gives the error of the predicted mean and sd. 20 of the 30 check days are training start points. Only the 2024 days are unseen by the network, and the table shows these separately only for the sd of M. The temperature parameters are `params_all_years`, fitted with 2024 included. Statistics (DECISIONS C7, C8): error regression and t-test between the network's mean of M at 7 days (run 0) and the sample mean of the 64 paths, at all start points (about 75% of them are training points).

## 4. Inputs
S01 (daily_data.csv), S02 (params_all_years), S04 (its code); settings `temperature_model`, `sin_limit`, `warmup_days`, `mosquito`, `minn_mosquito`, `test_year`.

## 5. Outputs
`figures/S08_minn_mosquito/<track>/` results.json, training_runs.csv, check_vs_monte_carlo.csv, band_coverage.csv, rmse_vs_monte_carlo.csv, hidden_layers.csv, regression_ttest.csv, minn_mosquito_band.png (95/90/85% bands).

## 6. Results (filled in automatically by `run.py` from `figures/S08_minn_mosquito/<track>/results.json`)
<!-- RESULTS:START -->
**Track `one_wave`** (run 2026-12-16 23:14, fingerprint `66b00c74b575be64`)

| Result | Value |
|---|---|
| start points (days × start runs) | 4,356 |
| seconds to make the path bank | 12.0 |
| M at 7 days: mean error vs Monte Carlo, mean of runs (%) | 0.219 |
| M at 7 days: sd error vs Monte Carlo, mean of runs (%) | 6.77 |
| A at 7 days: mean error vs Monte Carlo, mean of runs (%) | 0.013 |
| A at 7 days: sd error vs Monte Carlo, mean of runs (%) | 4.11 |
| M at 7 days, 2024 check days: sd error (%) | 6.4 |
| M at 7 days: share of Monte Carlo paths inside the 95% band, mean of runs (%) | 94.37 |
| M at 7 days: share of Monte Carlo paths inside the 90% band, mean of runs (%) | 90.8 |
| M at 7 days: share of Monte Carlo paths inside the 85% band, mean of runs (%) | 86.78 |
| M at 7 days: RMSE of predicted sd vs Monte Carlo, mean of runs (mosquitoes) | 98.3 |
| C8 t-test p-value (run 0 vs path bank, M) | 0.8452 |
| C7 error slope / intercept (M) | -0.0051 / 184.3 |

**Track `two_waves`** (run 2026-12-16 23:16, fingerprint `c7d3000f9a6cf12b`)

| Result | Value |
|---|---|
| start points (days × start runs) | 4,356 |
| seconds to make the path bank | 11.1 |
| M at 7 days: mean error vs Monte Carlo, mean of runs (%) | 0.097 |
| M at 7 days: sd error vs Monte Carlo, mean of runs (%) | 2.67 |
| A at 7 days: mean error vs Monte Carlo, mean of runs (%) | 0.011 |
| A at 7 days: sd error vs Monte Carlo, mean of runs (%) | 2.7 |
| M at 7 days, 2024 check days: sd error (%) | 2.98 |
| M at 7 days: share of Monte Carlo paths inside the 95% band, mean of runs (%) | 95.14 |
| M at 7 days: share of Monte Carlo paths inside the 90% band, mean of runs (%) | 91.21 |
| M at 7 days: share of Monte Carlo paths inside the 85% band, mean of runs (%) | 86.9 |
| M at 7 days: RMSE of predicted sd vs Monte Carlo, mean of runs (mosquitoes) | 19.5 |
| C8 t-test p-value (run 0 vs path bank, M) | 0.8406 |
| C7 error slope / intercept (M) | 0.0046 / -133.1 |

<!-- RESULTS:END -->

## 7. Status
Built 2026-12-13. Checked by verifier 50 and supervisor 53; input and start-time fix and rerun on 2026-12-13; reports in `checks/`.

## 8. Notes
1. The mosquito start states come from the model itself, because Dhaka has no mosquito counts.
2. S08 is a 1–7-day "solve" from a given start state. It does not take a weather series (for example the 2024 Dhaka temperatures) and give a mosquito series, and its predictions are not chained past 7 days.
3. The figure shows the 7-day-ahead mean along the start states of one random S04 run, from network run 0. Its ups and downs come mostly from that run's mosquito numbers, not from the 2024 weather.
4. The network was trained with one observed temperature state per date. When the start temperature is raised by 2 °C, the predicted mean and spread of M follow a 1000-path Monte Carlo well on two_waves. On one_wave, on a spring day near the sin θ_m crossing, the predicted drop in mean adults is too small and the predicted spread changes too little (verifier test, 6 check days of 2024).
5. C7 and C8 give a p-value close to 1 whenever the means agree, even for a network whose spread is much worse (old loss: 35% sd error of M, p = 0.97). They do not show that the spread is right; the sd check against the Monte Carlo does.
6. Bands and their check (added 2026-12-14): the network's 95/90/85% bands are mean ± z·sd (normal shape; z = 1.960, 1.645, 1.440). `band_coverage.csv` gives the share of the 2000 Monte Carlo paths inside each band, for each network run and, as a reference, for the Monte Carlo's own mean ± z·sd. `rmse_vs_monte_carlo.csv` gives the RMSE of the predicted mean and sd against the Monte Carlo (in mosquitoes). `hidden_layers.csv`: one training run (seed 0) with 1, 2, 3 and 4 hidden layers of 32 neurons (3 = the main runs); with one run per row, single rows can be off (for example 2 layers on one_wave), so it shows the trend only.
7. In the figure, the network's bands on one_wave are narrower than the 64-path bands in some stretches; the 64-path sd itself has a sampling error of about 9% (one sd), and the check against the 2000-path Monte Carlo is the measure used.
8. The step notebook's saved outputs come from a reduced-settings check run (RESEARCH_QUICK=1); the full results are the files above.

## 9. Change log
- 2026-12-13: step created (DECISIONS P8, P18, P19).
- 2026-12-13, development tests before the saved run (one_wave, check against 2000 paths, sd error of M at 1 / 7 days): loss on the variance with one scale: 274% / 35%; log-variance loss: 8% / 6% (3,000 steps), 5% / 6% (10,000 steps); these three were repeated by verifier 50. Also tried and not saved: a scale per day (44% / 51%), 20,000 steps or 64 neurons (no fix), 256 paths per start point (no further gain). Chosen: log-variance loss, 10,000 steps, 64 paths.
- 2026-12-13: RESEARCH_QUICK guard in settings() (supervisor 45 §4); rerun together with the P21 loss change.
- 2026-12-13 (verifier 50, supervisor 53): the input A0/C is replaced by (C − A0)/(0.02 C). A0 is always close to C, and with A0/C the network did not learn the mean of A: its mean error at 7 days was about as large as predicting "no change". The paths now start at the end of the start day (t0 = day + 1), where the S04 mosquito state is saved; the figure dates are moved back one day to match. Both tracks rerun. At 7 days: mean error of A 0.113% → 0.013% (one_wave), 0.104% → 0.011% (two_waves); sd error of M 5.76% → 6.77% (one_wave), 3.22% → 2.67% (two_waves).
- 2026-12-14: 95/90/85% bands, band coverage check, RMSE table and hidden-layer table added (R-B5); figure shows the three bands. The main results are unchanged (same seeds).

## 10. Shown to the professor?
Not yet.

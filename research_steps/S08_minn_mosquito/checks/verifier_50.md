# Verifier report 50: S08_minn_mosquito (step ④c), 2026-12-13

Scope: `research_steps/S08_minn_mosquito/step_code.py`, `README.md`, the `minn_mosquito` block in `research_steps/config/tracks.yaml`, and `figures/S08_minn_mosquito/{one_wave,two_waves}/`. Also DECISIONS P18 and P21, the 10 Dec meeting §4, D1, G3–G5, C7, C8 and tracker rows R-B5, R-D3–R-D6.
I changed nothing in the repo. All tests ran on copies in `/tmp/s08copy` (`RESEARCH_OUT` was set) and the scripts are in `/tmp/s08tests/`.

## A. What was checked and found correct

1. **`paths()` is the S04 model, path by path.** I fed the same normal random numbers, in S04's order, into S04 `simulate()` (warm-up 0, 300 runs, 7 days) and into `paths()` started from S04's starting state. The maximum relative difference in end-of-day A and M was 1.2e-15 to 3.2e-15 on both tracks (`t1_identity.py`). This confirms that the equations, the order of updates (mosquitoes first, then A_temp or X, then ε_d), clipping at 0, the |sin| ≥ 0.1 limit, the exact OU step, the ε_d step, hourly steps, end-of-day saving and the rates are all identical to S04.
2. **The saved results reproduce exactly.** A full rerun of one_wave with the unchanged code gave `check_vs_monte_carlo.csv` and `regression_ttest.csv` byte-identical to the repo files, the same final losses and the same summary.
3. **The summary numbers match the CSVs.** The M and A errors at 7 days (mean of 5 runs) and the 2024 sd error agree with `check_vs_monte_carlo.csv` for both tracks. `regression_ttest.csv` agrees with the C7/C8 summary line.
4. **The 1/(K−1) correction has the right sign and size for normal data.** E[log s²] = log σ² + ψ((K−1)/2) − log((K−1)/2) ≈ log σ² − 1/(K−1). The residual (log v − log s² − 1/(K−1)) therefore has its optimum at log v ≈ log σ².
5. **Train/test split.** Training uses only start points whose end day (idx + h) is not in 2024. `scale` and `scale_s` come from training points only. The bank (seed 11) and the Monte Carlo (seed 99) use different random numbers. Batches are drawn with replacement using a seed per step. The network seeds are 0–4.
6. **Development test in README §9 reproduced.** With the old loss form (variance error on one scale), 3,000 steps, run 0: the sd error of M at 1 / 7 days was 277% / 34.9% (README: 274% / 35%). The C7/C8 values of that run (0.1028 / −3393.7, p = 0.9709) are identical to the archived run `archive/2026-12-13_214738_one_wave_6f8ce9cc355225a4`.
   With the log-variance loss, 3,000 steps: 8.6% / 5.3% (README: 8% / 6%). With 10,000 steps the saved CSV gives 4.9% / 5.8% (README: 5% / 6%).
   Not reproduced: "a scale per day: 44% / 51%", "20,000 steps or 64 neurons", "256 paths".
7. **Rules.** No "[old method name]" and no "guessed" in S08 or the yaml. `nn` appears only as `torch.nn`, never as a variable name. The temperature terms are in sin/cos form. The yaml comment "about 15 s per run" matches `training_runs.csv` (15.4–17.8 s).

## B. Problem list (ordered by severity)

### 1. HIGH (claim and scope): S08 only partly does "weather in → mosquito population out" (10 Dec §4, G4, R-D4). The limits are not stated.
- **What S08 is:** a 1–7-day emulator of the conditional mean and variance of the stochastic model, starting from a given state. The state is the date, the temperature state of that one start day (y1, ε_d) **and the mosquito state (A0, M0)**.
  - Future weather is not an input: the model's own random temperature replaces it.
  - (A0, M0) is a required input that does not exist for Dhaka. S08 takes it from 4 random S04 runs.
  - The network cannot take a weather series (for example 2024 Dhaka temperatures) and return a mosquito series. Predictions are not chained beyond 7 days.
- **The figure** shows 7-day-ahead means along the start states of one random S04 run. Its ups and downs come mostly from that run's mosquito states, not from the 2024 weather.
- **"Not forecasting":** the horizon of 1–7 days ahead is a forecast-type setup, which is what G4 and Q13 ask about.
- **README §1** says "the network takes the weather on a start day and gives …". It leaves out the mosquito-state and date inputs.
- **Evidence:** `step_code.py`, the features in `feats` and `predict()`.
- **Do numbers change?** No. The README, the tracker (R-D4 should not be marked ✅ on the strength of S08) and the professor questions (Q13 plus a new one: "is a 1–7-day emulator from a given state what you meant by 'solve'?") must say this honestly.

### 2. MEDIUM-HIGH: the network has not learned the mean of A. The reported "A mean error 0.11%" hides this.
- The relative error looks small only because A stays close to its level. Its 7-day change is about 0.55 sd.
- **Test:** 1 run, final settings, 2,000-path Monte Carlo, 30 check days (`diag_new10000.log`, `diag_tw_new10000.log`). Mean error of A in %:

  | | network | "no change" (mean = A0) | raw 64-path bank |
  |---|---|---|---|
  | one_wave, s = 1 | 0.111 | 0.137 | 0.013 |
  | one_wave, s = 7 | 0.113 | 0.162 | 0.019 |
  | two_waves, s = 1 | 0.107 | 0.107 (identical) | 0.014 |
  | two_waves, s = 7 | 0.102 | 0.141 | 0.021 |

- **Loss terms** over all training points:
  - The mean term is 0.63 (one_wave) and 0.59 (two_waves), against a sampling-noise floor of about 0.02. Almost all of it comes from A.
  - For A the mean-term mean square is about 1.0–2.0, so the root-mean-square error is about 1 day-s sd. The worst point is 35 sd at s = 1.
  - This also explains the saved "final loss" of 0.53–0.79.
- **Consequence:** the A mean, and with it any A band, is off by about one sd of A. This is my rough estimate: no band-coverage test exists in S08, see problem 8. For M the mean is learned: network 0.18% against no-change 3.4% at s = 7.
- **Likely cause:** the input A0/C ≈ 0.99… varies only in the 3rd–4th digit, while the output scale for A is about 15.
- **Do numbers change?** Yes, if fixed. For example, feed (A0 − C·something)/sd or A0 minus its quasi-equilibrium. Errors should also be reported in sd units and next to the no-change baseline.

### 3. MEDIUM: the "weather in" response is not checked, and it is partly wrong for one_wave.
- **Training design:** there is exactly one observed temperature state per date (× 3 years), so y1 and ε_d are almost tied to the season. The check uses only the same observed states.
- **Test:** on the first 6 check days of 2024 I raised y1 by +2 °C and compared with a 1,000-path Monte Carlo (final settings, 1 run).
  - **two_waves:** the network follows the change well. M mean changes are within about 100–400 adults, and the sd follows.
  - **one_wave, 4th day (spring, near the sin θ_m crossing):** the Monte Carlo mean of M goes from 34,390 to 32,362 (−2,028). The network goes from 34,339 to 33,770 (−569). The Monte Carlo sd goes from 1,612 to 2,124; the network sd stays at 1,386 → 1,386.
- **Do numbers change?** New check needed. If "any weather input" is the claim, train with start temperature states sampled from the model (for example S04 A_temp/X and ε_d) as well as the observed ones.

### 4. MEDIUM: the start time does not match the start state.
- **The mismatch:**
  - (A0, M0) = `A_r[idx]`, `M_r[idx]` is S04's end-of-day state, which is time idx + 1. The paths, however, start at t0 = idx.
  - y1 is the daily mean of day idx, centred about idx + 0.5.
  - The bank's "day s" therefore ends at time idx + s, which is the end of day idx + s − 1. The figure labels it date idx + h, one day late.
- **Test:** same state, start at t0 = d against d + 1, 4,000 paths, 10 days of 2023 (`t_offset.py`).
  - one_wave: mean M differs by ≤ 1%. **sd of M differs by up to 31% and 19%** on days near the sin θ_m crossings (5 Apr and 2 Oct 2023).
  - two_waves: ≤ 0.35% (mean) and ≤ 2.6% (sd).
- **Do numbers change?** Yes, if fixed. Use t0 = idx + 1, or the state from day idx − 1, and fix the figure date. The check against the Monte Carlo stays internally consistent because it uses the same convention. The physical meaning of "start day" and the figure dates are what is off.

### 5. MEDIUM (G5 / R-D5): README §3.5, "where the equation and dW are used", is incomplete.
- It says "only in making the random paths (step 2)". The S04 equations with dW are also used in step 1 (the start states come from 4 random S04 runs) and in the check (the 2,000-path Monte Carlo).
- It should also say plainly that the loss has no equation term: the network sees the equations only through the path statistics.
- No step-by-step explanation document exists yet for S08 (R-D5 asks for one for every new network, as in docs/10).
- **Do numbers change?** No.

### 6. LOW: the 1/(K−1) correction assumes normal paths. M at 7 days is skewed.
- The 2,000-path Monte Carlo for M at s = 7 has median skew −1.09 (one_wave) and −0.84 (two_waves), and median excess kurtosis 1.73 and 1.11.
- The measured bias E[log s²] − log σ² for M at s = 7 and K = 64 is −0.032 (one_wave) and −0.027 (two_waves). The correction assumes −0.016.
- What is left over is about 0.5–0.8% too low in sd. Removing the correction entirely changed the sd error only within run noise: 5.5% against 5.3% at s = 7 with 3,000 steps (`diag_nocorr3000.log`).
- README §3.4 and P21 should say "for normally distributed paths".
- **Do numbers change?** Negligibly.

### 7. LOW-MEDIUM: C7/C8 as computed cannot tell a good network from a bad one, and they pool training points.
- C8 (t-test between x and the line values) gives p ≈ 1 whenever the means agree. The old-loss network, with 35% sd error and 2% mean error, also gave p = 0.97 and C7 slope 0.10.
- C7/C8 use all start points, 75% of which are training points, and only run 0. x is a noisy 64-path mean.
- Test-year-only values (my 1-run reproduction) are p = 0.97 (one_wave) and 0.95 (two_waves), so the conclusion holds. They should still be reported and the limit stated.
- This matches the professor's specification (C8), so it is not an error, but the claims must not go beyond it.
- **Do numbers change?** Only if test-year-only rows are added.

### 8. LOW-MEDIUM (R-B5 / R-D6 completeness): parts of R-B5 are missing.
- For the mosquito network, S08 has no 95/90/85% bands, no band-coverage check against the Monte Carlo (S07 has one), no table of hidden layers or widths, and no RMSE table.
- The README §2 tracker list leaves out R-D5 and R-D6.
- **Do numbers change?** New work only.

### 9. LOW (bookkeeping): several claims and files are out of date.
- README §8 says "The step notebook's saved outputs come from a reduced-settings check run". `notebooks/S08_minn_mosquito/` does not exist yet, so `tools/build_step_notebooks.py` has not been run.
- These files still show S08 as not done:
  - tracker R-B5, R-D3 (⬜ mosquitoes), R-D4 ("Mosquito 'solve' network ⬜"), R-D5 and R-D6;
  - flowchart row 8–10;
  - the `research_steps/README.md` table ("to build");
  - PROGRESS.
- `checks/` is empty, and README §7 points to it.

### 10. LOW (README wording)
- §3.3 "y1/scale": the code divides by 5 (one_wave) or 2 (two_waves). The word "scale" is also used for the output scale.
- The output scale is clamped at ≥ 1 (not stated).
- "10 start days per year" means per year of the **end** day, 30 days in total. 20 of the 30 check days are training start points. Only the "2024 check days" column is out-of-sample, and only for the sd of M.
- The figure uses run 0 only, which is not labelled. S07 used the 5-run average (P20).
- The temperature parameters are `params_all_years`, fitted with 2024 included. 2024 is unseen by the network, but not by the parameter fit, as in S07. State this.
- **Do numbers change?** No.

## C. Context numbers (for honest wording)

- The network's sd of M at 7 days (5.7% one_wave, 3.5% two_waves; 1 run) is about twice as accurate as a raw 64-path estimate (11.3% and 11.5%).
- The network's mean of M is about as accurate as the raw 64-path mean: 0.18% against 0.19% (one_wave) and 0.16% against 0.17% (two_waves).
- A 2,000-path Monte Carlo sd has a relative standard error of about 1.6%, so the sd errors have a floor of roughly 1–2%.

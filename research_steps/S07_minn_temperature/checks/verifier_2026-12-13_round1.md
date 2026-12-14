# 44. Verifier report: S07_minn_temperature (fresh context, 2026-12-13)

Scope: `research_steps/S07_minn_temperature/` (step_code.py, README.md), `minn` block of `research_steps/config/tracks.yaml`,
`figures/S07_minn_temperature/one_wave/`, `tools/build_step_notebooks.py`, `tools/verify_notebooks.py`.
Nothing in the repo was edited. All checks ran on copies in `/tmp/audit/s07work/` (scripts in `/tmp/audit/s07scripts/`).

## What was checked and found correct

- **Part A = 7 Dec loss.** Model part (dy/ds − (a + k y))² at 8 random s per start day, start part (y(t0,y0,0) − y0)²,
  λ × data part on g = (mean, max, min) at s = h; λ ∈ {0, 1}. Same as notebook 05 cell 6 (R-D2, F2).
- **Part B.** Method 1 forces dm = a + k m, dv = 2 k v + σ² (variance terms divided by σ²); Method 2 matches the sample mean
  and variance of 64 Euler–Maruyama paths with dW at every path step (24 steps for 1 day, 28 for 7 days). Hard start
  conditions m(0) = y0, v(0) = 0. Same as notebook 07 cell 4 (R-D3, G3).
- **Part C.** RMSE vs data (Parts A and B), error regression (error = MINN − x against x; C7), Welch t-test between x and
  ŷ = m x + c (C8). `c8_test` checked on synthetic data: error slope = m − 1 and error intercept = c (to 1e-15),
  Welch t matches a hand formula, and mean(ŷ) = mean(y) (difference 7e-15), so the README sentence on this is correct.
- **Equations.** one_wave: a = r_m ε̄_m sin θ_m, k = ω cos θ_m / sin θ_m − r_m with |sin θ_m| ≥ 0.1 only in the denominator
  (same as notebooks 05/07, sin/cos form). two_waves: y1 = X = T − S(t), a = 0, k = −r, σ = σ; S(t) matches
  `S02 seasonal_two_waves` and `src/two_waves_model.py`. ε_d: a = r_d ε̄_d, k = −r_d for both tracks.
- **Exact moments (RK4, dt = 1/240).** two_waves X and ε_d agree with the closed-form OU mean and variance to ≤ 1e-13
  (1 and 7 days). one_wave: halving the step 4× changes m by ≤ 3e-4 °C and v by ≤ 1e-4 relative (the kink at |sin θ| = 0.1).
- **Monte Carlo reference** reproduced independently with the same seed: RMSE vs data 1.03097 / 1.65696 / 1.20684, 2024
  1.17401 (1 day); 1.89748 / 2.46962 / 2.04220, 2024 2.05401 (7 days) — exactly the CSV values.
- **Exact band coverage and RMSE** reproduced: 93.88128 / 90.16393 / 1.03147 (1 day), 94.30670 / 92.07650 / 1.89092 (7 days).
  two_waves (my own computation, for checking the coming results): 95.06849 / 92.89617 / 0.99384 (1 day),
  95.13315 / 92.89617 / 1.57096 (7 days).
- **Summary keys vs CSVs:** all 28 keys of `results.json` recomputed from the three CSVs: 0 mismatches.
- **Data part (both tracks):** `data_days = idx[train_days[idx+h] & train_days[idx]]`, so both the start day and the target
  day are outside 2024; the test set is "target day in 2024" (366 days), so data days and test days never overlap.
  Data file: 1096 consecutive days 2022-01-01 … 2024-12-31; eps_d_obs = (T_max − T_min)/2 exactly.
- **two_waves code path** runs end to end (quick mode, both tracks, in /tmp): no errors; exact coverage 95.07 % matches my value.
- **Rules:** no "the old method name", no "guessed" in the step, config or tools; no variable called `nn` (only the module attribute `torch.nn`,
  which is not a variable name: fine under the rule's intent); network variable is `net`.
- **Tools:** `build_step_notebooks.py` sets RESEARCH_QUICK=1 only for HEAVY notebooks and adds a sentence saying so;
  `verify_notebooks.py` sets RESEARCH_QUICK=1 in fast mode only. Quick mode of S07 (40 steps, 2 runs, 50 MC paths, 1-day only)
  took 231 s (one_wave) and 185 s (two_waves) on a busy 2-core machine: well inside the 3000 s cell timeout.

## two_waves results (finished 19:50, fingerprint fa599ac35de1209e, S02 input fdfd8615980a2087 = current S02)

- All 28 summary keys recomputed from the two_waves CSVs: 0 mismatches.
- Exact rows match my own computation exactly: coverage 95.06849 / 92.89617, RMSE 0.99384 (1 day); 95.13315 / 92.89617,
  RMSE 1.57096 (7 days).
- Monte Carlo rows reproduced exactly: RMSE 0.99349 / 1.62226 / 1.19582, 2024 1.13733 (1 day); 1.57322 / 2.22039 / 1.79902,
  2024 1.73841 (7 days).
- Figures checked by eye: axes labelled, band and exact band agree; λ = 0 errors within about ±0.1 °C except a few days
  (down to −0.43 °C).
- README results block now filled for both tracks.

## Problems (numbered; severity; evidence; do numbers change?)

1. **MEDIUM — README §8 says "Same method and settings as notebook 05 / docs/09 and notebook 07 / docs/11", but there are
   six differences, and they change numbers in docs/09 and docs/11 tables.** None is a bug; each must be written down
   (README §8 and a DECISIONS entry) so the old tables and the new results can be matched:
   a. ε̄_m = 4.542046 (S02 fit) instead of 4.541995 (DECISIONS P8 note). Effect: tiny (Method 1 per-run values differ in the
      3rd–4th digit, e.g. 1-day sd-of-ε_d run 1: 0.07769 vs 0.078790).
   b. **Data part is stricter:** notebook 05 used start day ≤ 2023 (`starts[train_mask[:len(starts)]]`), so 1 (h = 1) or 7 (h = 7)
      target days in 2024 entered the data part (a small leak of the test year). S07 requires start and target both outside 2024.
      Effect: λ = 1 results change, e.g. RMSE all days 1 day 0.869 → 0.863, 7 days 1.389 → 1.409; 7-day rel. error 4.676 → 4.704.
      docs/09 §2–3 ("start days in 2022–2023 only", "2024 never used in training") is therefore slightly wrong for the old run.
   c. **"2024" columns use a different day set:** notebook 05 = start day in 2024 (365 / 359 days); S07 = target day in 2024
      (366 days, as notebook 07 did). Effect on Table 9.2: stoch. eqs 2024 1.175 → 1.174 (1 day), 1.999 → 2.054 (7 days; also item d);
      MINN model only 7 days 2024 2.025 → 2.070; model + data 2024 1.224 → 1.208 (1 day), 2.120 → 2.139 (7 days).
   d. Monte Carlo generator re-seeded (seed 7) for every horizon; notebook 05 used one generator for both horizons, so the
      7-day reference is a different random sample. Effect: stoch. eqs RMSE 7 days 1.893 → 1.897 (all days); 7-day λ = 0
      rel. error 0.536 → 0.545. 1-day reference identical (1.030969 both).
   e. Method 2 noise is drawn as `randn(M·K, 2)` (S07, like notebook 05) instead of `randn(2, M·K)` (notebook 07), so different
      random paths. Effect: Table 11.1 Method 2: sd of ε_d 1 day 0.58 ± 0.21 → 0.70 ± 0.15, 7 days 2.22 ± 0.12 → 2.42 ± 0.29;
      sd of T 7 days 1.84 ± 0.32 → 1.72 ± 0.22. Table 11.2 Method 2: 2024 1 day 90.4 → 90.2, all days 7 days 94.8 → 94.7,
      2024 7 days 92.8 → 92.4.
   f. Band figure uses the average of the 5 runs (notebook 07 figure used run 0); Part C uses the 5-run average prediction.
   Everything else (seeds 0–4, Part B generator 1000 + run, layers, lr schedule at step 1800, batch, n_col, k_paths,
   path steps, features, scaling) matches. Method 1 and λ = 0 reproduce the old tables to the digits shown (0.081, 0.20, 0.09,
   0.44, 0.20; coverage 93.9 / 90.1 / 94.3 / 92.1). Per-run times are higher (≈ 40 s and ≈ 150–310 s vs 25 s and 116–132 s):
   the two-track run shared the CPU; do not quote them as method speed.

2. **MEDIUM — Part A accuracy is measured against a noisy Monte Carlo reference although the exact mean is already computed
   in the same function (`m1, m2`).** Independent recomputation: the 2000-path MC mean itself differs from the exact mean by
   0.068 % (daily mean, 1 day), 0.075 % (max), 0.102 % (min), and by 0.149 % / 0.152 % / 0.203 % at 7 days. So at 1 day most of the
   reported 0.081 % "error vs stochastic equations" is sampling noise of the reference, not network error (same in docs/09).
   **two_waves shows it clearly:** the MC noise alone is 0.069 / 0.075 / 0.103 % (1 day) and 0.118 / 0.129 / 0.172 % (7 days);
   the reported λ = 0 errors are 0.069 / 0.076 / 0.103 % (SD over runs 0.000) and 0.130 / 0.145 / 0.192 %. Almost all of the
   reported two_waves λ = 0 "error" is the reference's noise; it must not be read as the network's accuracy.
   Suggest: also report Part A error vs the exact mean (base + m1, ± m2), and use it as x in the Part A error regression and
   t-test (Part B already does). Numbers would change (Part A rel. errors smaller, especially at 1 day). Needs a rerun or saving
   the predictions.

3. **LOW–MEDIUM — the average relative error hides large single-day errors.** `partA_error_regression.png` (7 days, λ = 0) shows
   days with MINN − stochastic down to about −3 °C (≈ 10 %), clustered at 28–33 °C (the days near sin θ_m ≈ 0, where k is large),
   while the reported mean is 0.545 %. Suggest adding the largest error (or 95th percentile) to the table so the professor's
   "how do you know it is correct" question (G5) is answered honestly. Numbers in the existing columns do not change.

4. **LOW–MEDIUM — the C8 t-test (Welch, two independent samples) ignores that x and ŷ are the same days, and, because
   mean(ŷ) = mean(y), it can only detect an average bias.** On synthetic data with a 0.15 °C bias, Welch p = 0.23 while a paired
   test gives p ≈ 1e-284. This is the test the professor wrote (C8) and the README explains the mean property, so it is not a bug,
   but notebook 02 reported both Welch and paired; S07 reports only Welch. Day-to-day autocorrelation also makes n = 1095 days
   not independent. Suggest: keep Welch as the professor's test, add the paired p-value as a second column (or one sentence in the
   doc), and do not describe p ≈ 0.99 as strong evidence of accuracy. Numbers: new column only.
   Also report honestly: **two_waves, 7 days, λ = 1 has p = 0.0397 (< 0.05: statistically different by C8)**; one_wave 7 days
   λ = 1 has p = 0.082. Any text saying "all versions are not statistically different" would be wrong.

5. **LOW — "test year" is not fully out of sample.** S07 uses `params_all_years` from S02 (r_m, σ_m, T_m, ε̄_m, two-wave curve
   fitted with 2024 included); S02 also saves `params_without_test_year`. The data part correctly excludes 2024, and the README
   only claims "training years only" for the data part, so the README is accurate; but any text saying "2024 was never used"
   must be qualified (same issue in docs/09 §4 point 3: "fair comparisons must use the 2024 columns"). Numbers change only if
   the doer chooses to switch parameter sets.

6. **LOW — README content gaps (G5 "write down exactly what the network does"):**
   a. θ_1, θ_2 of S(t) are not defined (θ_1 = (2π/365)(t + φ_1), θ_2 = (4π/365)(t + φ_2)).
   b. The data-part rule should say exactly "start day and target day both outside the test year"; the 2024 columns should say
      "target day in 2024".
   c. Part B's reference is the exact moments; Part C uses the average of the 5 runs; for Part B, x in Part C is the exact mean,
      not a Monte Carlo "stochastic value" (README Part C says "x = stochastic value" for every version).
   d. Seeds are not stated (runs 0–4; Part B paths 1000 + run; MC seed 7).
   e. Method 2 path steps (24 for 1 day, 28 for 7 days) are not stated.
   f. Part A with λ = 1: the sentence "this network predicts the expected temperature" holds for λ = 0 only; with λ = 1 the data
      part pulls it away from the expected value (rel. error 1.7 % / 4.7 %).
   g. Open questions Q3 (moment matching uses simulated runs, not the one data series) and Q12 (Method 1 = what he meant by
      "equation-forcing with randomness"?) apply to Part B and should be named beside Q13 in §8.
   No number changes.

7. **LOW — status items not yet true / not yet done:** (README §6 RESULTS block was empty during the check; it is now filled for
   both tracks); `notebooks/S07_minn_temperature/` does not exist yet, so README §8's sentence about the step notebook's saved quick
   outputs is not yet true; `checks/` is empty; the README quick-mode sentence does not give the reduced settings (S05/S06 READMEs
   do: here 40 steps, 2 runs, 50 Monte Carlo paths, 1-day horizon only). PROGRESS.md, DECISIONS.md, the tracker (R-D2, R-D3, R-D5,
   R-D6) and the flowchart (box 4: "S07 for both tracks ⬜") are not yet updated; items 1b, 1c need DECISIONS entries.

8. **LOW — quick mode is invisible to the fingerprint.** `settings()` does not include RESEARCH_QUICK. If `run.py` is ever run with
   RESEARCH_QUICK=1 in the environment (e.g. from a shell where it was exported), reduced results would be written to
   `figures/S07_minn_temperature/` with the full-settings fingerprint and later runs would report "up to date". Only
   `results.json → settings_used` would show it. Suggest run.py refuse to run (or add the flag to the fingerprint) when
   RESEARCH_QUICK is set. Same for S05, S06, S08. No current numbers affected (one_wave `settings_used` shows full settings).

9. **COSMETIC.** (a) Figure titles say "1 days ahead" when h = 1 (quick-mode notebook only). (b) In `partA_runs.csv` and
   `partB_runs.csv` the `run` column is written as 0.0, 1.0, … because the reference rows use ''. (c) Summary key
   "B, … spread (sd) error vs exact (%)" is the temperature spread only; the CSV column name says so, the key does not.

No problems found with: the professor's three loss parts, both Part B methods, the moment equations, RMSE, coverage, error
regression, the t-test formula, the summary numbers, the rules (the old method name / guessed / nn), or H2 (the README "Note:" sentence in
Part C explains the test and is needed; no extra remarks in figures or files).

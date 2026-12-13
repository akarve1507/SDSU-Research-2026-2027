# Audit 02: neural-network work (MMNN / MINN)

Auditor: independent verifier. Nothing in the repo was edited. Light checks only: I read the saved outputs and ran short scripts (scripts in /tmp/audit/work/). I did not retrain anything.

## Problems found

### 1. CRITICAL: the 7-day mosquito results use an unstable 6-hour Euler step
- **Where:** `notebooks/04_mmnn_mosquito/MMNN_mosquito.ipynb` Step 5 and Step 7 (`N = 24*h if h <= 2 else 4*h`); the same code is in `src/mmnn_mosquito.py` lines 172 and 238. Affects docs/05 Table 1 (7-day rows), Table 2 (7-day rows) and the 7-day regression/t-test.
- **What is wrong:** for h = 7 the combined model is stepped with dt = 0.25 day. The aquatic equation is stiff. ∂(dA_aq/dt)/∂A_aq ≈ −kδM_s/C − θ − μ_a ≈ −15 per day when M_s ≈ 33,000 and C = 10,000, so explicit Euler with dt = 0.25 overshoots (amplification factor ≈ 1 − 15×0.25 < −1). Six-hour steps also sample the day–night sine at only 4 phases, so the mosquito rates see the diurnal cycle at ±0.71 ε_d instead of the full cycle. Everywhere else in the project the mosquito model is stepped hourly (DECISIONS D4).
- **Evidence (my script `/tmp/audit/work/mosq.py`, run with the noise turned off, from all 1,089 start days, over 7 days):**
  - With 1-hour steps the largest A_aq on any path is 9,877, and no day ends above C.
  - With 6-hour steps the largest A_aq is 11,294, and **40.4% of days end with A_aq > C = 10,000**.
  - At the end of 7 days, the 6-hour A_aq differs from the 1-hour A_aq by RMSE 512.5 (mean 3.7%). For M_s the difference is RMSE 106.7 (0.25%).
  - Against the "driven by actual temperature" reference, noise-free A_aq has RMSE 37.3 with 1-hour steps and 513.4 with 6-hour steps. This explains the strange Table 2 row where the 7-day aquatic error is 258.1 for the stochastic equations and 255.9 for MMNN, compared with 58.6 for the smooth deterministic run. That gap is mostly a time-step artefact, not an effect of randomness.
- **Fix:** use hourly steps for h = 7 (N = 168), or an implicit or exact step for the aquatic equation. Then rerun the 7-day Monte Carlo reference, MMNN training and Tables 1–2. Until then, mark the 7-day mosquito numbers as provisional. (The temperature-only notebooks are not affected in the same way. Their drift is not stiff, although 6-hour steps still bias the variance; see item 3.)

### 2. CRITICAL / MAJOR: residual MINN "2024 = test year, never used in training" is false
- **Where:** docs/09 §3 heading ("2024 = test year, never used in training"), docs/09 §2 ("start days in 2022–2023 only"), the notebook 05 header ("so 2024 is a fair test"), PROGRESS item 15, DECISIONS E11 ("2024 held out") and E24 ("no real temperatures in its loss").
- **What is wrong:**
  1. In **both** versions, the model part and the start part are trained on start days drawn from **all** days, 2024 included (`starts = np.arange(n_days - h)`). The start part is `(X(s=0) − x_start)²`, where x_start is the **real 2024 observed state** (A_obs, ε_obs). So real 2024 temperatures are in the loss, and the 2024 test inputs are exactly the training inputs.
  2. The data part takes start days ≤ 31 Dec 2023, but its targets are `OBS[jd + h]`. These include **1 Jan 2024 (h = 1) and 1–7 Jan 2024 (h = 7)**. These target days do not overlap the scored test targets (which start at 2 Jan or 8 Jan), so the effect is small, but the sentence "2022–2023 only" is not exact.
- **Severity note:** the model-only results cannot be leaking labels, because no future observation is used. The problem is the wording "never used in training". For the model + data version, the 2024 comparison is mostly fair, apart from the January days.
- **Fix:** say "the data part uses targets up to 7 Jan 2024; 2024 start states are used as inputs and in the start/model parts". Or restrict the data targets to `jd + h ≤ last day of 2023` and take the model/start start days from 2022–2023 only.

### 3. MAJOR: method 2 (moment matching): its extra error is mostly Euler time-step bias, not "64 paths"
- **Where:** docs/11 §4 ("Its small extra error comes from using 64 paths per start day"), research_steps/03 topic.md.
- **Evidence (`/tmp/audit/work/mom.py`):** I propagated the exact mean and variance of the *Euler-discretised* paths that method 2 uses (STEPS = 24 for h = 1, 28 for h = 7) and compared them with the RK4 exact moments. The bias in the training targets alone is:
  - sd of ε_d: 0.51% at 1 day and **1.92% at 7 days**. Method 2 reports 0.58% and 2.22%.
  - sd of A: 0.23% at 1 day and **1.05% at 7 days**. Method 2 reports 0.80% and 1.84%.
  - Mean: 0.002% and 0.048%.
  Sampling noise is small by comparison. Each start day is drawn about 700 times × 64 paths over training.
- **Fix:** correct the explanation, or rerun method 2 with finer path steps (for example 15 min) to show the real network error. Also: "Method 1 is more accurate" partly reflects this target bias.

### 4. MAJOR: the 1-day residual-MINN "0.08%" is at the noise floor of the Monte Carlo reference
- **Where:** docs/09 Table 9.1, docs/09 §4 point 1 ("closer than the old network"), docs/10 Network 3, docs/07 item 31, DECISIONS E11 (0.08% headline).
- **Evidence:** the reference is the average of 2,000 Euler paths. With the exact end-of-horizon sd (A: 0.983 °C; A ± ε_d combined about 1.25 °C at 1 day), a *perfect* network would still show an expected mean relative error vs the reference of **0.066% (mean), 0.073% (max), 0.100% (min) at 1 day** and 0.13 / 0.13 / 0.18% at 7 days (my calculation). The reported MINN values of 0.081 / 0.086 / 0.116% at 1 day are almost entirely reference noise, and the min > mean > max pattern matches the noise floor exactly.
- **Fix:** score the residual MINN against the exact mean (the RK4 moment equations already exist in notebook 07). Or state the noise floor next to the table. The old network's 0.25–0.35% at 1 day is clearly above the floor, so the ranking stays the same; but "0.08%" cannot be quoted as the network's accuracy.

### 5. MAJOR: "relative error" in % of °C overstates accuracy
- **Where:** all temperature tables (docs/03 Table 1, docs/09 Table 9.1, docs/11 "mean temperature" column, docs/10, research_steps/03).
- **What is wrong:** the error is divided by the temperature in °C (about 27). The zero of the Celsius scale is arbitrary, so "0.03%" or "0.14%" sounds tiny. In absolute terms, 0.14% ≈ 0.04 °C and 0.5% ≈ 0.14 °C. Measured against the part the model actually predicts (A, which varies by ±5 °C), the errors are about 5–10 times larger as fractions.
- **Fix:** report the absolute error in °C (MAE/RMSE vs reference) next to the %, or say "relative to the temperature in °C" in each table caption. (The spread errors in docs/11 are relative to the sd, which is meaningful.)

### 6. MAJOR: the t-test on the best-fit line cannot show agreement
- **Where:** docs/03 t-test table and its text "not statistically different"; docs/05 t-test (p = 0.9990, 0.9874); notebooks 02 Step 8D and 04 Step 10; START_HERE "all p > 0.05".
- **What is wrong:** an OLS line passes through (x̄, ȳ), so the mean of ŷ always equals the mean of the network output. The Welch two-sample test of x vs ŷ therefore just compares the 3-year average of x with the 3-year average of the predictions. The seasonal spread of temperature (sd about 4 °C) or of mosquitoes acts as the "noise", and the pairing is ignored. Almost any predictor with the right overall average passes. Example: "vs actual data, 7 days" has slope 0.762, yet p = 0.39. A large p is absence of evidence, not evidence of equality. The paired test, which the notebook also computes, rejects strongly (p from 1e-44 to 1e-4).
- **Fix:** keep the test if the professor wants it, but word it as "the averages do not differ detectably", not "not statistically different / same". Better: add an equivalence test or the RMSE/MAE.

### 7. MAJOR: unfair comparison "smooth curve is about 13% off for adults"
- **Where:** docs/05 Table 2 and the sentence below it; notebook 04 Step 8.
- **What is wrong:** the "Deterministic (smooth T)" row is one free-running 3-year trajectory (`mosquitoes_from_temperature(actual=False)`). The "Stochastic eqs" and "MMNN" rows are restarted **every day from the reference state itself** and run only 1 or 7 days. The 13% vs 0.04% gap mostly measures re-initialisation from the truth, not the value of real temperature.
- **Fix:** restart the deterministic smooth-T model from X_start each day as well, or remove the claim.

### 8. MAJOR / MINOR: the error-regression reading "too warm on cold days, too cold on hot days" is built in
- **Where:** docs/03, the error-regression paragraph ("Bottom row …, more so at 7 days").
- **What is wrong:** regressing (prediction − observed) on the *observed* value always gives a negative slope for any conditional-mean forecast (regression to the mean). The slopes −0.07 and −0.24 are what any good forecast would show, not a model bias. Also, the 95% CIs assume independent days, but consecutive 7-day forecasts overlap, so the CIs are too narrow.
- **Fix:** add that sentence, or regress the error on the predicted value instead.

### 9. MINOR: docs/10 says the 7% gap is "exactly" what dropping dW would miss
- **Where:** docs/10 "Why this will not work for the mosquito model", research_steps/02.
- **What is wrong:** the −7.07% comes from long 3-year runs (noise split). Over a 1–7 day horizon the gap between the mean and the noise-free path is much smaller. The idea is right, but "exactly the 7%" overstates it for the network's horizons.
- **Fix:** say "the same effect (Jensen gap); over 3 years it adds up to about 7%".

### 10. MINOR: the results CSV comes from a different run than the notebook, and the notebook does not save it
- **Where:** `figures/minn_temperature/minn_residual_temperature_results.csv` and `minn_residual_rmse_2024.png`; notebook 05 has no `to_csv`/`savefig`.
- **Evidence:** the CSV `sec_per_run` is 17.8 / **50.2** / 17.7 / 20.1 s. The notebook prints 19 / 20 / 20 / 22 s, and docs/09 says "about 18–22 s (both versions)". The error and RMSE numbers are identical (fixed seeds).
- **Fix:** add the saving cell to notebook 05, and give the timing as a range that matches, or drop it.

### 11. MINOR: the two docs use different Monte Carlo reference values
- docs/03 Table 2 (notebook 02, seed 11) vs docs/09 Table 9.2 (notebook 05, seed 7):
  - 1-day mean: 1.030 vs 1.031
  - 7-day mean: 1.897 vs 1.893
  - 7-day max: 2.469 vs 2.464
  - 7-day min: 2.042 vs 2.038
- docs/09 §4 compares the new MINN with the old network's Table 1, which was scored against a *different* Monte Carlo sample.
- **Fix:** add a note "MC seed differs; differences ≤ 0.005 °C are sampling noise", or share one reference.

### 12. MINOR: inconsistent SD and RMSE conventions
- Notebooks 02 and 04 use `np.std` (ddof = 0) for the run-to-run SD. Notebooks 05 and 07 use ddof = 1.
- Notebook 02/04 Table 2 gives the RMSE of the 5-run *average* prediction. Notebook 05 gives the *average of the per-run* RMSEs.
- docs/09 lines these numbers up side by side without saying so.
- **Fix:** use one convention, or state it in each caption.

### 13. MINOR: claims that the saved outputs do not support
- DECISIONS D7: "about 16× more accurate" (learning the change). Not in any saved output. Notebook 04 shows 0.29% → about 0.04% at 1 day (about 7–10×) and 2.46% → about 0.19% at 7 days (about 13×). The hidden-layer table gives about 14×.
- docs/03: "Training-time final error 0.29% ± 0.04% / 0.40% ± 0.05%" appears only in a plot title (not in the text output). It is consistent with the Table 1 averages (0.291%, 0.395%), so it is probably right.
- docs/11 §2: the 0.76% Monte Carlo check used only **50 start days** and 15-minute steps; the doc does not say this.
- docs/03 Eq. 17 defines R², but R² is never computed or reported.

### 14. MINOR (rules)
- **"guess":** docs/10 line 26: "The network makes its own guess along the same path." The rule says "predicted", never "guessed". Suggest: "makes its own prediction".
- **"the old method name" outside rule lines and outside `archive/` folders:** `presentations/latex/archive_summary_paper_style.tex` (many times) and `presentations/latex/archive_handout_v1.tex`. These have "archive_" in the file name but are not inside an `archive/` folder. Also `notes/chat_excerpts/c80dcd66.txt`. Matches in notebooks 01–04 are base64 image noise (false positives). docs/03 line 3 and docs/06 line 15 are rule lines (allowed).
- **Naming:** after F1 (rename to MINN), docs/03, docs/05, docs/06, notebooks 02/04, `src/mmnn_mosquito.py` and the CLAUDE.md rule line still say "MMNN prediction" (PROGRESS lists the rename as still to do).
- **`nn` variable:** none found. `import torch.nn as nn` is the module alias, which is allowed. `nn_mean` is a separate name.

### 15. Note: the paper has no network sections
- `paper/latest/Research_under_professor_vaidya_18.tex` has no MINN/MMNN, Han–Jentzen–E or network section (grep for MINN, MMNN, network, Jentzen and neural: no hits). There was nothing to check. PROGRESS "Next steps" item 2 still points to Sections 6/7 and the name "MMNN".

## Checked and correct
- **Han–Jentzen–E network (notebooks 02, 04):**
  - Y_{n+1} = Y_n + Z_n ΔW_n uses the *same* ΔW as the forward Euler–Maruyama path.
  - Loss = mean |Y_N − g(X_N)|².
  - Y_0 = `u0` network evaluated at the real start states.
  - The Feynman–Kac / expected-value explanation in docs/03 and docs/10 is correct.
  - Starting from "today + change" (D7) is done as described.
- **Residual MINN math:** the A-drift is linear in A with a coefficient that depends only on t: (2π/365)·cos θ_m / sin θ_m, clipped to |sin θ_m| ≥ 0.1. The ε_d drift is linear. The noise is additive (σ_m dW_m, docs/01 Eq. 4). So E[X] solves the noise-free ODE with the same clipped coefficient, and leaving out σ dW is valid for the mean. The clipping depends only on t, so it does not break linearity. The derivative is taken with respect to s, and the drift is evaluated at t0 + s: correct.
- **Moment equations (notebook 07):** dm_A/dt = a(t) + (b(t) − r_m)m_A, dv_A/dt = 2(b(t) − r_m)v_A + σ_m², and the OU moments for ε_d are correct for this additive-noise linear SDE. RK4 with dt = 1/240 day is good. The built-in start conditions m(0) = x0 and v(0) = 0 hold. The sample variance is unbiased.
- **Band coverage** in Table 11.2 is computed correctly (target day t0 + h, real daily mean, ±1.96 sd).
- **Numbers that match the outputs exactly** (allowing for rounding):
  - docs/03 Tables 1–3, error regression and t-test table
  - docs/05 adult min/mean/max (15,313 / 33,590 / 39,935, which I reproduced from the repo xlsx), Tables 1–3, regression and t-test
  - docs/09 Tables 9.1 and 9.2 and the §4 numbers
  - docs/10 ranges (0.25–0.49%, 0.08–0.12%, 0.50–0.64%)
  - docs/11 Tables 11.1 and 11.2, which match `figures/minn_moments/*.csv`
  - research_steps/03 table
- **Code:**
  - `src/mmnn_mosquito.py` is identical to the notebook 04 code, apart from the data loading.
  - `starts[idx] == idx`, so the indexing is right.
  - Day index vs time t is consistent.
  - Seeds are separate for the Monte Carlo reference (11 / 7) and for training (1000 + seed).
  - °F→°C conversion is correct.
  - The repo xlsx reproduces the notebook outputs, although the notebook was run on "corrected_dengue_full_data (3).xlsx".
- **Figures:** `01_minn_moments_band_2024_h7.png` and `minn_residual_rmse_2024.png` have labelled axes and match the docs' descriptions.

## Summary
The temperature networks are mathematically sound. The end-value network, the residual MINN (the "no σ dW" shortcut is valid for the mean, because the clipped drift is linear with a coefficient that depends only on t) and the moment equations are all correct, and almost every number in docs/03, 05, 09, 10, 11 and the topic sheets matches the saved outputs. The main problems are:
- **(1) CRITICAL:** the 7-day mosquito results use a 6-hour Euler step that is unstable for the stiff aquatic equation. In 40% of start days A_aq overshoots C, and this, not randomness, drives the 7-day aquatic errors.
- **(2)** The residual MINN's "2024 never used in training" is false: real 2024 start states are in the start/model loss, and the data part uses 1–7 Jan 2024 targets.
- **(3)** Method 2's extra spread error is mostly Euler time-step bias (1.9% of its 2.2% for ε_d at 7 days), not "64 paths".
- **(4)** The 1-day "0.08%" residual-MINN accuracy is at the noise floor of the 2,000-path reference (0.07–0.10%).
- **(5–8)** Misleading presentation:
  - % errors relative to °C
  - a best-fit-line t-test that cannot show agreement
  - an unfair smooth-T vs daily-restart comparison
  - a regression-to-the-mean slope read as model bias

The rest is minor: run/seed/convention inconsistencies, one "guess", "the old method name" in two presentation .tex files outside `archive/` folders, the pending MMNN→MINN rename, and no network section yet in paper v18.

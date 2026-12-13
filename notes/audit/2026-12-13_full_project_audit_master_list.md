# Supervisor master list: audit of the graduation research repo (2026-12-13)

Scope: I checked the four verifier reports (01 temperature, 02 networks, 03 mosquito, 04 documents) against the repo. Nothing in the repo was edited, moved or committed.

How I checked:
- I re-read every cited file and line.
- I re-ran the verifiers' light scripts: `/tmp/audit/work/t5.py`, `mosq.py` and `mom.py`.
- I wrote three short scripts of my own in `/tmp/sup/`:
  - `cov.py`: exact band coverage. The seasonal part A is a linear SDE with additive noise, so its daily mean is exactly Gaussian. Its mean and variance can be carried forward exactly, so this needs no Monte Carlo at all.
  - `seas.py`: the seasonal fit, ε̄_m and the residuals.
  - `oos.py`: refit on 2022–2023, then the exact coverage on 2024.
- No simulation used more than 20 runs. No whole notebook was run.

Report and item references: T = 01_temperature, N = 02_networks, M = 03_mosquito, D = 04_documents (for example T1 = report 01 item 1).

---

## Answer first: is the submitted S3 abstract still accurate?

**Yes. Every factual statement in it is still true.** One of them has no saved code in the repo.

| Statement in the submitted abstract | Verdict | Evidence |
|---|---|---|
| "321,179 people in Bangladesh were hospitalized with dengue" (2023) | True | Matches DGHS figures as reported by [bdnews24](https://bdnews24.com/health/gjfl73481e) and [TBS News](https://www.tbsnews.net/node/767546) (321,179 cases, 1,705 deaths in 2023). |
| "We estimated eight of its nine parameters … The time of the daily peak was assumed" | True | Estimated: T_m, ε̄_m, φ_m, r_m, σ_m, ε̄_d, r_d, σ_d. Assumed: φ_d. τ_m = 365 and τ_d = 1 are fixed constants, not fitted. All 8 reproduce from the data file. |
| "On the data used for fitting, about 93% of real days fell inside the model's 95% band" | True, but no saved code | My exact calculation gives **92.79%**, the value you would get with infinitely many runs (`/tmp/sup/cov.py`). The written 92.97% (200 runs) is consistent with that. The abstract also correctly says "on the data used for fitting". The weakness: no notebook in the repo computes the number (see B1). |
| Model description, mosquito model "in progress", MINN "aims to reproduce both the average and the spread" | True | The mosquito coupling is in fact already done (notebooks 03/06/08). The abstract's "we are now linking … we will measure" undersells it, but that was decision S1, and it is not a false statement. |

Two caveats Anusha should know about. Neither makes the abstract false:
- The overall 93% hides big seasonal swings: January 68%, May and November 100% (see B2).
- On a year that was not used for fitting (2024, with the model fitted on 2022–2023), coverage is 87%.

If she is asked about the 93% at S3, she should call it an in-sample check.

## Is the lab-talk deck (HTML + PPTX) still accurate?

Mostly yes. The temperature numbers on slides 2–3 match docs/02. Three statements are wrong or out of date:
1. **Slide 4, "no real temperatures in its loss": false as worded.** The loss on the same slide contains "(start − real start)²", and that start term uses the real observed A and ε_d of each start day.
2. **Slide 4, "2024 kept for testing; not used in step 5": not exactly true.** The data part uses targets up to 7 Jan 2024. Real 2024 start states are also used in the start and model parts.
3. **Slide 5, "All its numbers come from 3 years of real temperatures": not true for every number.** φ_d is assumed. This line is in **both the HTML and the PPTX**; D14 mentioned only the PPTX.

In addition, slides 4–5 present the residual-loss MINN that makes 1-day and 7-day forecasts as "Done". The 10 Dec meeting revised this (G3, G4). The repo does not record whether the talk has been given.

---

## Section A: CRITICAL

### A1. The temperature SDEs are singular where sin θ = 0. The analytical solution and E[T] = T_det only hold up to the first zero, and the paper's explanation of the April/October widening is backwards.
- **Verdict:** CONFIRMED, plus an extra finding the verifiers did not state. One small correction to T1 (below).
- **Sources:** T1, T11; M2; D4 ("further concern"); paper l.1574.
- **Evidence:**
  - The drift contains ω A cos θ / sin θ. Near a zero t0 this behaves like A/(t − t0).
  - **Before the zero** it pulls A to 0, the way a Brownian bridge is pulled to its end point. I computed the exact variance of the paper's own solution (Eq. A_solution): Var A = 4.27 at t = 50, 2.36 at t = 90, 1.04 at t = 95, 0.10 at t = 96.5. It goes to 0 at the zero, t = 96.6 (about 7 April 2022).
  - **After the zero** the solution is not unique, and ∫ dW / sin θ diverges.
  - So the paper's formulas with ∫₀ᵗ are valid only for t < 96.6 for A. For B they are valid only until **t = 0.375 (09:00 on 1 Jan 2022)**. T1 said 0.875; the zeros of sin 2π(t + 0.625) are at 09:00 and 21:00.
  - **Extra finding (missed by the verifiers):** paper l.679 says the variability is "amplified" near the zeros. Paper l.1924 says the 1/sin θ factor "amplifies the seasonal noise". For the equation as written, the opposite is true: the variability shrinks to zero there.
  - The April/October bulges in the simulations (band up to 17.5 °C wide, `cov.py`) come from the ±0.1 clip. With the clip, the cot term reaches ω/0.1 = 0.17 per day, which is larger than r_m = 0.111, so the clipped drift pushes A away for several days.
  - The clipped model is therefore a different model:
    - its mean departs from T_det by up to 0.54 °C (my exact mean, daily step);
    - with σ = 0 the "random" path already differs from the smooth one by 0.53 °C, and mean adults change by +0.19% (M2, t2.py).
  - Paper l.1574 calls the collapse of the direct dB simulation "accumulated numerical error". It is a property of the equation (B is pinned to 0 twice a day).
- **Affects:**
  - Paper §3.7 (Eq. A_solution, B_solution, T_det and the l.657 claim), §6 (numerics, l.1571 "affects a small number of time steps"), §7.1 (l.1924).
  - docs/01 §3 (Eq. 6–8, "or after a long time"), docs/02 §4.
  - DECISIONS A5, A9, A10.
  - Every temperature simulation, and so every mosquito result.
- **Changes a headline result?** Possibly. The 93% coverage, the band width and the mosquito 7% are all computed with the clipped model. Rewriting A through its amplitude ε_m (as already done for B) removes the singularity, but changes the April/October behaviour, so coverage and the 7% would need recomputing. The size of the change is unknown until rerun.
- **Suggested fix:**
  1. Say that the dA and dB equations define the process only between zeros, and that the zeros are a true singularity, not a numerical problem.
  2. Correct l.679 and l.1924.
  3. State that the simulated model is the clipped one, and show a sensitivity check (clip 0.05 / 0.2).
  4. Better: model the seasonal amplitude ε_m as the OU process and set A = ε_m sin θ_m. This needs the professor, because the boxed equations (A2) are his.
- **Effort:** text only: small. Reformulating and rerunning: large (temperature bands, mosquito notebooks 03/06/08, MINN notebooks).

### A2. The paper's dB equation and its variance formula do not describe the model that was fitted and simulated.
- **Verdict:** CONFIRMED.
- **Sources:** T2, D3.
- **Evidence:**
  - σ_d is estimated from the ε_d series (notebook 01 cell 8).
  - B is simulated as ε_d sin θ_d with the noise on ε_d (cell 12; `src/mosquito_combined_model.py` l.114–115; `src/mmnn_mosquito.py` step()).
  - By the product rule, the simulated B has noise **σ_d sin θ_d dW_d**. Paper Eq. final_B (l.486–508) and docs/01 Eq. 5 have **σ_d dW_d**.
  - Eq. temperature_variance (l.512–520), Var[dT] = (σ_m² + σ_d²) dt, is therefore wrong for the model used. The correct value is (σ_m² + σ_d² sin² θ_d) dt.
  - A and B are also treated differently: for A the noise is added to the A equation itself, not to ε_m.
  - l.1603 admits the noise "enters through the diurnal amplitude", but the equations were not changed to match.
- **Affects:** paper §3 (Eq. final_B, Eq. temperature_variance), docs/01 Eq. 5 and 7, docs/02 Eq. 12, the professor's boxed equations (A2).
- **Changes a headline result?** No. The simulations already use the amplitude form. Only the written equations change.
- **Suggested fix:** write the B equation that was actually used (or define B through dε_d), correct the variance, and add one sentence on why A and B are treated differently. Ask the professor first.
- **Effort:** small (text). Needs the professor's agreement.

### A3. The 7-day mosquito network results use an unstable 6-hour Euler step.
- **Verdict:** CONFIRMED. I re-ran `mosq.py` and got identical numbers.
- **Sources:** N1.
- **Evidence:**
  - `src/mmnn_mosquito.py` l.172, 238, 437: `N = 24*h if h <= 2 else 4*h`, so h = 7 uses dt = 0.25 day.
  - The aquatic equation is stiff: ∂/∂A_aq ≈ −kδM/C ≈ −12 to −15 per day.
  - Noise-free, from all 1,089 start days:
    - 1-hour steps: max A_aq 9,877; 0% of days end above C.
    - 6-hour steps: max A_aq 11,294; **40.4% of days end with A_aq > C**.
  - Difference between 6-hour and 1-hour A_aq at day 7: RMSE 512.5 (3.7%).
  - Against the reference (mosquitoes driven by the actual temperature): RMSE 37.3 with 1-hour steps vs 513.4 with 6-hour steps.
  - Adults are only slightly affected: 0.25%, RMSE 106.7.
- **Affects:**
  - docs/05 Table 1 and Table 2 (7-day rows, for example aquatic 258.1 / 255.9 against 58.6), the 7-day regression and t-test.
  - Speaking-notes PDFs `MMNN_Mosquito_Plots_Tables_and_Speaking_Notes.pdf` and `MMNN_Temperature_and_Mosquito_*.pdf`.
  - Not in the S3 abstract, not in the current deck (E14), not in Paper 1 (P1 has no MINN).
- **Changes a headline result?** Yes, for the 7-day mosquito network error tables (mainly the aquatic column). The 1-day results and the 7% drop (notebooks 03/06/08 use hourly steps) are not affected.
- **Suggested fix:** use N = 168 (hourly) for h = 7, or an implicit step for A_aq. Rerun the 7-day Monte Carlo reference, the training and Tables 1–2. Until then, mark the 7-day mosquito numbers "provisional".
- **Effort:** medium (one-line change; a long Colab rerun).

---

## Section B: MAJOR

### B1. The band-coverage, band-width, overlap, R² and diurnal-percentile numbers have no code or saved output in the repo.
- **Verdict:** PARTLY CONFIRMED. The numbers really cannot be traced. They are **not** shown to be wrong, so this is downgraded from CRITICAL (D1).
- **Sources:** T4, D1, D2 (3.309 part), D21 (notebooks/README).
- **Evidence:**
  - No notebook has a rolling, percentile or coverage cell for temperature. I searched every .ipynb.
  - 92.97 / 88.78 / 84.12 / 9.372 / 92.78 appear only in docs/02, the S3 drafts and the archived HTML decks.
  - `notebooks/README.md` claims notebook 01 makes the "200-run bands, data band". It does not.
  - **My exact (infinite-run) values:** 92.79 / 88.78 / 84.31%, mean band width 9.32 °C. The written values sit well within the sampling noise of a 200-run percentile band.
  - T4's lower rerun (91.9–92.4%) is most likely the known effect of 200-sample percentiles (they come out slightly too narrow), so I do not count it as evidence that the numbers are wrong.
  - Verifier 1 reproduced 3.309 / R² 0.312 and the diurnal percentiles (seed 42), and 5.089 °C exactly.
- **Affects:** paper abstract l.126, Table tab:band_coverage, l.1910; docs/02 §5; S3 abstract; DECISIONS A10 (1.58 °C), E10.
- **Changes a headline result?** No. The 93% holds (92.8% exact).
- **Suggested fix:** add one cell to notebook 01 (fixed seed, 200 runs) that computes the bands, coverage, data band, R², the diurnal statistics and the 1.58 °C collapse. Save a CSV in `figures/temperature/`. Update the digits to match (they will move by about ±0.2). Correct notebooks/README.
- **Effort:** small–medium.

### B2. "Consistent with the observed variability" is overstated: the check is in-sample, and it hides big monthly misfit. The paper's reason for the wide model band is also wrong.
- **Verdict:** CONFIRMED. I re-checked the main parts exactly.
- **Sources:** T5, T6, D4, D11 (part).
- **Evidence:**
  - **Coverage by month (exact):** Jan 67.7%, Mar 84.9%, Apr 82.2%, May 100%, Nov 100%, Jul/Aug 98.9%.
  - **Out of sample (my exact refit on 2022–2023):** 2024 coverage 87.4 / 82.8 / 77.9%, against 92.1 / 86.8 / 81.6% in-sample. T5 got 86.6 / 80.9 / 76.2% by Monte Carlo, the same picture.
  - **Band width:** model 9.32 °C against data 5.09 °C (about 1.8×). Away from the zeros (|sin θ_m| > 0.5) the model band is already 8.80 °C, close to the OU value 2·1.96·σ_m/√(2r_m) = 8.62 °C. Near the zeros it is 10.23 °C.
  - So paper l.1924 ("wider … mainly because it widens markedly … around April and October") is wrong. The main reason is the stationary spread. A1 explains why the bulges themselves are a clip artefact.
  - The 31-day rolling data band measures something different (spread within one path, over a window of strongly correlated days), so the comparison is not like for like.
- **Affects:** paper l.1896, l.1910–1924, abstract; docs/02 §5 and l.128; DECISIONS E10.
- **Changes a headline result?** No change to the 93% number. It changes how the 93% may be interpreted.
- **Suggested fix:** call it in-sample, add the held-out-year check and a by-month table, and rewrite or drop the data-band paragraph.
- **Effort:** small–medium.

### B3. One seasonal sine wave misfits the data systematically, but the paper says it "reproduces the timing" with "no systematic bias".
- **Verdict:** CONFIRMED (`/tmp/sup/seas.py`).
- **Sources:** T7.
- **Evidence:**
  - The hottest month in the data is **April** (30.65 °C). The fitted curve peaks on day 188 (about 7 July).
  - Monthly mean residuals: Jan −3.23, Mar +1.74, Apr +2.90, Jun −1.41, Oct +2.11, Nov +1.65 °C.
  - Lag-1 autocorrelation of the residuals: 0.90.
  - One harmonic: R² 0.649, RMSE 2.364. Two harmonics: R² 0.836, RMSE 1.614.
  - This misfit goes into A_obs, so σ_m and r_m partly describe misfit, not weather. That is the root cause of B4 and of the January under-coverage.
  - The paper is an internal draft, which is why this is MAJOR and not CRITICAL. The sentences at l.1735 and l.1833 are false as written.
- **Affects:** paper l.1735, l.1833; docs/02 l.116; indirectly σ_m and so the coverage and the 7%.
- **Changes a headline result?** Yes, if the mean curve is changed: a 2-harmonic mean lowers σ_m, so the bands, the coverage and the mosquito drop all change. Just rewording changes nothing.
- **Suggested fix:** correct the two sentences now and show the monthly residuals. Discuss a 2-harmonic mean with the professor (it changes the model, so it is his decision).
- **Effort:** wording small; model change large.

### B4. The "about 7% fewer adult mosquitoes" is probably overstated, because the random temperature is noisier than real Dhaka weather in most months.
- **Verdict:** CONFIRMED. I re-ran t5.py; the root cause is confirmed by B3 and A1.
- **Sources:** M1.
- **Evidence:** SD of the daily mean around the smooth curve, data against model (20 runs):

  | Month | Data SD (°C) | Model SD (°C) |
  |---|---|---|
  | Apr | 1.65 | 3.75 |
  | May | 1.75 | 2.58 |
  | Jul | 1.17 | 2.16 |
  | Oct | 1.22 | 2.96 |
  | Nov | 1.14 | 2.65 |

  - The overall SDs agree (2.36 against 2.43) only because the data's figure includes the seasonal misfit.
  - The drop grows faster than σ_m (notebook 08 CSV): σ_m × 0.5 gives −2.34%; × 1 gives −7.15%.
  - So a too-large effective noise inflates the drop.
- **Affects:** docs/04 §4, docs/12 §4, research_steps/01 and 04, DECISIONS E12, and the planned Paper 1 central result. **Not** in the S3 abstract (S1 kept mosquito results out).
- **Changes a headline result?** **Yes, the 7%.** The real value is likely smaller. The σ_m sweep suggests it could be several points lower if the noise matched the data month by month, but the size is unknown until rerun.
- **Suggested fix:** state the limitation now. Rerun with a temperature noise whose spread matches the data by month (after fixing B3 and/or A1), and report the drop as depending on the noise model.
- **Effort:** medium–large (depends on B3/A1).

### B5. The day–night (ε_d) parameters are daily discrete-step estimates used as continuous hourly rates, so the simulated day–night spread is too small.
- **Verdict:** CONFIRMED (`cov.py`).
- **Sources:** T3.
- **Evidence:**
  - Data ε_d: SD 1.278, daily lag-1 correlation 0.7225.
  - The hourly OU with r_d = 0.2777 and σ_d = 0.884 gives SD 1.186 and lag-1 0.7575.
  - Hence the paper's diurnal table: simulated SD 1.10 against observed 1.28, 5th percentile 2.16 against 1.85, 95th percentile 5.73 against 6.00.
  - The converted continuous-time values would be r_d ≈ 0.325 and σ_d ≈ 1.03.
- **Affects:** paper Table tab:diurnal_comparison, Eq. rd_sigmad_est and epsd_EM; docs/02 Eq. 11–12; mosquito runs (σ_d contributes about 0.8 points of the 7.15%, from the σ_d sweep: σ_d = 0 gives −6.33%).
- **Changes a headline result?** Slightly: the 7% would change a little, the coverage hardly at all.
- **Suggested fix:** convert to continuous time, or step ε_d daily. Rerun.
- **Effort:** small code change; reruns ride along with B4.

### B6. The docs/02 "Model" column and the paper abstract's "reproduces the observed mean …" rest on one simulation (seed 42).
- **Verdict:** CONFIRMED.
- **Sources:** T8, D11.
- **Evidence:**
  - Notebook 01 cell 18: one path, 27.46 against 27.11 °C (0.35 °C high). The ensemble mean is about 27.12 °C (T8).
  - The diurnal SD is 1.10 against 1.28 (B5).
  - The data's mean midpoint (Tmax + Tmin)/2 is 27.42 °C but its mean daily mean is 27.11 °C. A sine-shaped B cannot match both (T12).
- **Affects:** docs/02 §5 table, paper Table tab:temperature_summary and abstract.
- **Changes a headline result?** No.
- **Suggested fix:** label the column "one simulation (seed 42)", or report ensemble means ± spread. Soften "reproduces".
- **Effort:** small.

### B7. Residual MINN: "2024 = test year, never used in training" and "no real temperatures in its loss" are false as worded.
- **Verdict:** PARTLY CONFIRMED.
  - The wording is false.
  - There is no label leakage into the scored 2024 targets, so this is not CRITICAL (N2 offered CRITICAL/MAJOR).
- **Sources:** N2; D12 (part); my check of the lab-talk HTML.
- **Evidence:**
  - Notebook 05 l.154: `starts = np.arange(n_days - h)`, so the start and model parts use all days, 2024 included. The start part compares against the **real** 2024 A_obs and ε_obs (x_start).
  - The data part uses start days up to 2023 but targets `OBS[jd + h]`, which reach 1–7 Jan 2024. These are not among the scored test targets (scored targets start 2 Jan / 8 Jan 2024).
  - Lab-talk slide 4 says "no real temperatures in its loss" while showing "(start − real start)²" on the same slide.
- **Affects:** docs/09 §2–3, notebook 05 header, PROGRESS item 15, DECISIONS E11 and E24, lab-talk slide 4 (HTML + PPTX).
- **Changes a headline result?** No. The 2024 RMSE comparison is essentially fair.
- **Suggested fix:** reword ("2024 start states are inputs; no 2024 outcomes are in the loss, except the data part's targets 1–7 Jan 2024"), or cap the data targets at 31 Dec 2023.
- **Effort:** small.

### B8. The 1-day residual-MINN "0.08%" is at the noise floor of its Monte Carlo reference.
- **Verdict:** CONFIRMED (re-ran `mom.py`).
- **Sources:** N4.
- **Evidence:**
  - A perfect network scored against a 2,000-path mean would show an error of about 0.066 / 0.073 / 0.100% (mean / max / min) at 1 day.
  - The reported values are 0.081 / 0.086 / 0.116%, the same pattern.
  - At 7 days the floor is 0.13% against the reported 0.50–0.64%, so the 7-day numbers are real network error.
- **Affects:** docs/09 Table 9.1, docs/10, docs/07 item 31, DECISIONS E11/E13 (old deck).
- **Changes a headline result?** Yes, the "0.08%" cannot be quoted as the network's accuracy. The ranking against the old network (0.25–0.35%) stays.
- **Suggested fix:** score against the exact mean (the RK4 moment equations already exist in notebook 07), or print the noise floor beside the table.
- **Effort:** small.

### B9. Method 2 (moment matching): its extra error is mostly time-step bias in its training targets, not "64 paths".
- **Verdict:** CONFIRMED (re-ran `mom.py`).
- **Sources:** N3.
- **Evidence:**
  - The training targets themselves are biased: sd of ε_d by 0.51% at 1 day and 1.92% at 7 days. Method 2 reports 0.58% and 2.22%.
  - sd of A: 0.23% and 1.05%, against the reported 0.80% and 1.84%.
- **Affects:** docs/11 §4 l.48, research_steps/03, the claim "method 1 is more accurate".
- **Changes a headline result?** It changes the interpretation of the docs/11 table, not its numbers.
- **Suggested fix:** correct the sentence, or rerun method 2 with finer path steps.
- **Effort:** small (text) / medium (rerun).

### B10. The t-test on the best-fit line cannot show agreement.
- **Verdict:** CONFIRMED.
- **Sources:** N6.
- **Evidence:**
  - An OLS line passes through the means, so mean(ŷ) = mean(network output). For example, docs/05: mean x 33,587.7 against mean ŷ 33,588.0, p = 0.999.
  - The Welch test only compares the two 3-year averages. It passes even with slope 0.762 ("vs actual data, 7 days", p = 0.39).
  - The paired test rejects strongly.
  - docs/03 l.107's explanation ("paired p tiny because ~1095 days detect a 0.01 °C difference") does not hold for the actual-data rows.
- **Affects:** docs/03, docs/05, START_HERE ("all p > 0.05"), notebooks 02/04, the speaking-notes PDFs on the t-test.
- **Changes a headline result?** No numbers change. "Not statistically different" must not be read as "the same".
- **Suggested fix:** this is the professor's requested test (C8), so keep it. Word it as "the averages do not differ detectably", and add RMSE/MAE or an equivalence test.
- **Effort:** small.

### B11. Unfair comparison in docs/05: "smooth curve is about 13% off for adults".
- **Verdict:** CONFIRMED.
- **Sources:** N7.
- **Evidence:** the smooth-T row has the same error at 1 and 7 days (12.93% / 12.98%), because it is one free-running 3-year path. The other rows restart every day from the reference state.
- **Affects:** docs/05 Table 2 and l.48.
- **Changes a headline result?** That sentence goes. Nothing else changes.
- **Suggested fix:** restart the smooth-T model daily from the same start state, or delete the claim.
- **Effort:** small.

### B12. Noise split: the "three more seeds" have no saved output, and "99.9%" claims more precision than the simulation allows.
- **Verdict:** CONFIRMED.
- **Sources:** M3, M4.
- **Evidence:**
  - Notebook 06 runs only seeds 1, 2 and 3 (cells l.151–153). A grep finds no seed 21–23 anywhere, though commit 4113414's message says "checked with extra seeds".
  - 99.9% = −7.07% / −7.08%, computed from different seeds and different temperature paths. The Monte Carlo uncertainty is about ±0.3 points on each number.
- **Affects:** docs/04 l.80–82, research_steps/01, PROGRESS l.105.
- **Changes a headline result?** No. The conclusion "essentially all of the drop comes from temperature randomness" stands.
- **Suggested fix:** add and save the extra-seed cell (or delete those numbers), say "essentially all (within simulation error)", and use separate random streams for the temperature noise and the mosquito noise.
- **Effort:** small.

### B13. docs/12: "The wave sizes barely matter … the drop comes from the randomness" is misleading.
- **Verdict:** CONFIRMED (CSV).
- **Sources:** M5.
- **Evidence:** ε̄_m × 0.5 gives a smooth mean of 38,606; × 1.5 gives 30,557 (−21%). Only the percentage drop (−6.89 to −7.45%) is insensitive.
- **Affects:** docs/12 §4 l.39, research_steps/04. This matters for result G8 (the effect of the amplitudes).
- **Changes a headline result?** No.
- **Suggested fix:** "the wave sizes change the mosquito numbers a lot, but barely change the percentage drop caused by randomness".
- **Effort:** small.

### B14. Temperature errors are given as % of a °C value, which makes them look smaller than they are.
- **Verdict:** CONFIRMED (the convention is visible in docs/03 Eq. 17 and the tables).
- **Sources:** N5.
- **Evidence:** the errors are divided by about 27 °C, and the zero of the Celsius scale is arbitrary. For scale, 0.14% ≈ 0.04 °C.
- **Affects:** docs/03, 09, 10, 11; research_steps/03.
- **Changes a headline result?** No.
- **Suggested fix:** add the absolute error in °C, or state "relative to the temperature in °C" in every caption.
- **Effort:** small.

### B15. The paper does not compile from the repo, and its Results figures are placeholders.
- **Verdict:** CONFIRMED.
- **Sources:** D5, D31.
- **Evidence:**
  - `environmental_temperature_model.png` (l.949) is nowhere in the repo, and the trial build fails.
  - Six "Caption to be added." placeholders (l.1743–1918).
  - The committed PDF is from 26 Oct.
  - PROGRESS says "results 7.1 filled".
- **Affects:** paper/latest.
- **Changes a headline result?** No.
- **Suggested fix:** add the PNG, insert the existing `figures/temperature/` plots, rebuild.
- **Effort:** small–medium.

### B16. The paper title claims "insights from dengue outbreaks in Bangladesh", but the paper has no dengue data.
- **Verdict:** CONFIRMED (l.89–91).
- **Sources:** D6.
- **Evidence:** B1 removed dengue. The title differs from the official title E16, the P1 plan and the S3 title. B4 says the title is pending.
- **Affects:** the paper.
- **Changes a headline result?** No.
- **Suggested fix:** use a neutral working title marked as pending.
- **Effort:** small.

### B17. The bibliography has only two entries, and there is no source for the weather data.
- **Verdict:** CONFIRMED (l.1954, l.1960).
- **Sources:** D7.
- **Evidence:** only Allen 2017 and Vaidya–Wang 2021 are listed. Background claims at l.142 and l.1389 have no citation. The Data section names no data provider.
- **Affects:** the paper.
- **Changes a headline result?** No.
- **Suggested fix:** add the data source and the background citations. Check each reference exists before adding it.
- **Effort:** medium.

### B18. Lab-talk slides 4–5 are out of date or partly inaccurate.
- **Verdict:** CONFIRMED. The wording problems are listed in the lab-talk section at the top.
- **Sources:** D12, D14, plus my extraction of the slide text.
- **Evidence:**
  - "Done: built and trained", "predicted temperature 1 and 7 days ahead": the 10 Dec meeting changed this (G3: residual loss doubtful; G4: "solve" first, not forecast).
  - "no real temperatures in its loss" (B7).
  - "All its numbers come from 3 years of real temperatures" is in both the HTML and the PPTX (φ_d is assumed).
- **Affects:** `presentations/2026-12-dimo-lab-talk/index.html`, the PPTX, the artifact link.
- **Changes a headline result?** No.
- **Suggested fix:** record whether the talk has been given. If not yet, fix the three phrases and change slide 4's status to "first version; next: learn the spread".
- **Effort:** small.

### B19. Rule H1 broken: a meeting transcript is still tracked in git.
- **Verdict:** CONFIRMED.
- **Sources:** D28.
- **Evidence:**
  - `git ls-files` lists `notes/meetings/2026-12-07_meeting_transcript.txt`, and `2026-12-07_professor_meeting_MINN.md` links to it.
  - The 10 Dec transcripts are still in the history (42333b0, removed in b469aec).
- **Affects:** the repo and GitHub.
- **Changes a headline result?** No.
- **Suggested fix:** remove the file and the link. Rewriting the history is Anusha's decision.
- **Effort:** small (history rewrite: medium).

### B20. Rule broken: "the old method name" appears outside the rule lines and outside `archive/` folders.
- **Verdict:** CONFIRMED.
- **Sources:** T18, N14, D29 (merged).
- **Evidence:**
  - `presentations/latex/archive_summary_paper_style.tex` and `archive_handout_v1.tex`: "archive_" is in the file name, but they are not inside an archive/ folder.
  - `presentations/2026-11-handout/v1_paper_style_summary_REJECTED.pdf` (20 hits) and `v2_handout_before_MMNN_rename.pdf` (9 hits).
  - `notes/chat_excerpts/c80dcd66.txt` (an instruction line).
  - Allowed: the rule lines in CLAUDE.md, START_HERE, DECISIONS, docs/03 and docs/06. The notebook hits are base64 noise.
- **Affects:** the presentations folders (the professor's instruction C6).
- **Changes a headline result?** No.
- **Suggested fix:** move the 4 files into `archive/` subfolders.
- **Effort:** small.

### B21. The MMNN → MINN rename (F1) was never carried out, and the rule lines contradict F1.
- **Verdict:** CONFIRMED.
- **Sources:** D18, N14.
- **Evidence:** "MMNN" counts per file: README 5, START_HERE 6, CLAUDE.md 1, PROGRESS 12, FILE_INDEX 9, docs/03 11, docs/05 10, docs/06 2, docs/07 5, docs/08 2, src/mmnn_mosquito.py 20, notebooks/README 5. Also the `mmnn_*` folder names. CLAUDE.md still says "the method is 'MMNN prediction'".
- **Affects:** all bookkeeping and the docs; makes the CLAUDE.md "old method name" check ambiguous.
- **Changes a headline result?** No.
- **Suggested fix:** do the rename (archive the old files), or record a decision to keep MMNN for the end-value network. Update the rule lines either way. **The rule lines in CLAUDE.md need Anusha's own approval to change.**
- **Effort:** medium.

### B22. The bookkeeping files are badly stale: START_HERE, PROGRESS, FILE_INDEX, docs/08 and the folder READMEs.
- **Verdict:** CONFIRMED (spot-checked).
- **Sources:** D17, D19, D20, D21, D22.
- **Evidence:**
  - START_HERE: "as of 2026-12-07", "3 reference papers"; open question C is still listed (answered by G7); next step 2 contradicts P1.
  - PROGRESS: "Last updated 2026-12-11"; it points to a moved file (`2026-12-11_full_project_timeline.md`, now in archive); S3 entry "v2 after review".
  - FILE_INDEX: missing docs/10–12, notebooks/06, research_steps and notes/s3, among others.
  - docs/08 covers notebooks 01–04 only.
  - notes/README says meetings/ holds "transcripts".
- **Affects:** resuming the project in a new chat; the CLAUDE.md workflow.
- **Changes a headline result?** No.
- **Suggested fix:** one bookkeeping pass after the content fixes.
- **Effort:** medium.

### B23. The proposal date is contradictory.
- **Verdict:** CONFIRMED.
- **Sources:** D16.
- **Evidence:** DECISIONS P2 and PROGRESS l.48 say the proposal is written 15–16 Dec and presented on **17 Dec 2026**. DECISIONS P4 and the 2026-12-13 timeline say "16–18 Jan: write the COMP 797 proposal last".
- **Affects:** planning; the presentation is four days away if 17 Dec still stands.
- **Changes a headline result?** No.
- **Suggested fix:** Anusha confirms the real dates, then one decision line records them.
- **Effort:** small.

---

## Section C: MINOR

1. **ε̄_m in the code (4.541995) does not match the data (4.5420456).** T10. CONFIRMED (`seas.py`). The effect is negligible. Fix the docs/02 "exact values" table or the hard-coded constant.
2. **"Single stochastic realization" is used for two different RMSEs.** T9, D2. CONFIRMED, but MINOR, not CRITICAL: 3.345 is T_m + A only; 3.309 / R² 0.312 is the full-model daily mean (both reproduced by verifier 1). Label them.
3. **The 0.1 clip is a modelling choice, not only a safeguard.** T11. Merged into A1. The r_m regression is robust to it (0.108–0.111).
4. **Hidden diurnal assumptions.** T12. CONFIRMED.
   - ε_d = half the daily range.
   - A sine B forces mean = midpoint; the data have 27.42 against 27.11 °C.
   - φ_d puts the minimum at 03:00.
   - T_mid is defined in the paper but never used.
5. **The simulated ε_d can go negative** (0.10% of hours). T13. Accepted from the verifier; not re-run.
6. **W_m and W_d share the same random numbers in the seed-42 run.** T14. CONFIRMED: cells 10 and 12 both call `np.random.seed(42)`.
7. **σ_m is constant although the spread changes by month; ε̄_m varies by year** (4.26–5.06). T15. A limitation to state.
8. **Drift terms described as two mechanisms (paper l.405).** T16, D11. CONFIRMED. Together they are one mean-reversion term.
9. **cot is written in docs/01 l.37** (rule A2). T17. CONFIRMED.
10. **Old notebook `Temperature_code.ipynb` sits unlabelled next to the current one; both notebooks load a Colab upload, not the repo path.** T19. CONFIRMED.
11. **docs/10 says the gap is "exactly the 7%".** N9. CONFIRMED (l.61). The 7% is a 3-year figure, not a 1–7 day one.
12. **The results CSV comes from a different run than the notebook output (50.2 s/run).** N10. CONFIRMED.
13. **docs/03 and docs/09 use different Monte Carlo references** (seeds 11 and 7, differences ≤ 0.005 °C). N11. Accepted.
14. **Mixed SD and RMSE conventions** (ddof 0 against 1; RMSE of the average against the average RMSE). N12. Accepted.
15. **Claims without a saved output.**
    - D7 "16× more accurate" (the outputs show about 7–14×).
    - The docs/11 0.76% check used only 50 start days, which the doc does not say.
    - R² is defined in docs/03 Eq. 17 but never computed.
    - Source: N13.
16. **The error-regression slope is read as model bias (docs/03 l.96).** N8. CONFIRMED in principle. Regressing on the observed value builds in a negative slope (regression to the mean), and the CIs ignore overlapping forecasts. Add a sentence.
17. **"guess" in docs/10 l.26.** N14, D30. CONFIRMED. Change to "prediction".
18. **The paper has no network section, and PROGRESS still points network work to Sections 6/7.** N15. True, and consistent with P1 (Paper 1 has no MINN). Only the pointer is stale.
19. **"C only scales the numbers because of A/C" is exact only without the mosquito-event noise.** M6. CONFIRMED by the CSV ratios. The conclusion holds.
20. **"Cold days hurt more than warm days help" is only partly right.** M8. Accepted. M*(T) peaks near 27–28 °C, so warm swings also hurt in summer.
21. **"Roughly with its square".** M9. CONFIRMED from the CSV. Roughly quadratic below the fitted σ_m, slower above.
22. **Timing wording in docs/04 §4** (the deterministic adult minimum is on 2 Feb; Jun–Jul are the hottest months; "e.g. Jan 2024" is meaningless for random temperature). M10. Accepted.
23. **The paper's numerics section does not match the code** (A is stepped hourly in the mosquito code; the paper does not give Δt, the warm-up, the initial values, C, the clipping at 0, or N_M = M_s). M11, D8. CONFIRMED.
24. **Notation:** b_δ against δ_h; C used for both the carrying capacity and the covariance; the code comment cites the wrong table. M12, D9. CONFIRMED.
25. **Logistic recruitment is treated as one event.** M13. A valid modelling choice; mention it.
26. **Two "both random" numbers (32,738 seed 1 against 32,762 seed 3); notebook 06 mislabels case 4 as "the 200-run result in docs/04".** M7, D26. CONFIRMED.
27. **`paper/sections/` is stale; sec5 is misnamed.** D10. Accepted.
28. **Lab-talk README and PPTX are out of step with the HTML** (wording; a "35,258" check that refers to the archived deck). D13. Accepted.
29. **The repo does not record that the S3 abstract was submitted.** D15. CONFIRMED. Add one line (PROGRESS, DECISIONS S1).
30. **DECISIONS.md order and stale "ask" items; uncommitted changes in CLAUDE.md and DECISIONS.md.** D23. CONFIRMED (git diff: H3 and the three-roles section are uncommitted).
31. **docs/07 has items out of order and claims a TOC was added (v18 has no `\tableofcontents`).** D24. CONFIRMED.
32. **docs/06 glossary lacks the new terms.** D25. **references/README lacks some authors.** D27. Both accepted.
33. **Heavy repo; screenshots not reviewed for personal data.** D32. Accepted. Anusha should look through `notes/screenshots/` once.

---

## Section D: reported but NOT CONFIRMED, or corrected

1. **D1 as CRITICAL ("headline numbers wrong").** Not confirmed as wrong. The exact infinite-run coverage is 92.79 / 88.78 / 84.31% and the width 9.32 °C, so the written 92.97 / 88.78 / 84.12% and 9.372 °C are plausible. Downgraded to MAJOR (unreproducible), see B1.
2. **T4's lower rerun as evidence of a problem.** Not confirmed. 91.9–92.4% is what 200-sample percentile bands typically give, because they come out slightly too narrow.
3. **D2 as CRITICAL.** Not confirmed as critical. 3.309 and 0.312 are reproducible (seed 42, full model); only the labelling is ambiguous (C2).
4. **N2 as possibly CRITICAL.** Not confirmed as critical. There is no leakage of future outcomes into the scored 2024 targets; the wording is wrong (B7).
5. **T1 detail.** The first zero of sin θ_d is at t = 0.375 (09:00 on 1 Jan 2022), not 0.875. This does not change the conclusion.
6. **Report 03's "No CRITICAL errors were found".** Partly not confirmed. The mosquito transcription is correct, but the mosquito results inherit A1 (the clip artefact) and B3/B4 (the noise is too large).
7. **D14 ("PPTX slide 5" only).** Corrected: the same sentence is also in the HTML deck.
8. **D4's point that "coverage is below nominal in all three bands".** True (93.0 < 95, and so on), but by about 1–2 points this is not a separate problem. The real issues are in B2.

## Section E: things confirmed CORRECT

- **Data:** 1,096 days, no gaps; the °F→°C conversion is correct.
- **All 8 estimated parameters reproduce from the data file:** T_m 27.114659, φ_m 268.3952, r_m 0.111365, σ_m 1.037413 (1,026 days used, 69 excluded), ε̄_d 3.858957, r_d 0.277695, σ_d 0.883995, and the yearly amplitudes 4.3132 / 4.2577 / 5.0552. The only exception is the tiny ε̄_m rounding (C1).
- **T_det fit:** R² 0.649, RMSE 2.364; seed-42 summary and diurnal tables reproduce.
- **Derivations:** the product-rule derivation and the integrating factor are algebraically correct **between zeros**.
- **Exact coverage:** 92.79% (95% band) on the fitting data. **The S3 abstract's "about 93%" and "eight of nine parameters" are true.** The 321,179 figure matches DGHS as reported in the press.
- **Mosquito model:** equations, all Vaidya–Wang Table 2.1 coefficients, the rate formulas, the Allen diffusion approximation (shared maturation noise) and the warm-up are correct. The docs/04 and docs/12 tables and the noise-split CSV match the notebook outputs; the docs/12 CIs are computed correctly.
- **Networks:** the Han–Jentzen–E network, the residual-MINN mean shortcut (the clipped drift is linear with a coefficient that depends only on t) and the notebook-07 moment equations are mathematically correct. Almost every number in docs/03, 05, 09, 10, 11 and research_steps matches the saved outputs.
- **Current deliverables:** no `nn` variable outside archive; no the old method name in the current paper, decks or S3 PDF. The S3 md matches its PDF and is within the limits.

## Section F: recommended fix order and dependencies

1. **Decisions first (no compute).**
   - Confirm the proposal dates (B23) and whether the lab talk has been given (B18).
   - Record the S3 submission (C29).
   - Decide MMNN against MINN (B21; the CLAUDE.md rule line needs Anusha's approval).
2. **Quick rule and wording fixes (small, independent):** B19, B20, C17, C9, B7 wording, B10–B14 wording, B12 (seeds and 99.9%), C11, C19–C22, C26.
3. **Make the temperature numbers reproducible (B1):** add the band/coverage/R²/diurnal cell to notebook 01, then fix the digits in docs/02 and the paper. This does not touch the S3 abstract (the 93% holds).
4. **Paper text fixes that need no rerun:** A2 (dB noise and the variance formula; ask the professor), A1 text part (between-zeros statement; l.679 and l.1924), B2, B3 wording, B6, B15–B17, C2, C8, C23, C24.
5. **Model decisions with the professor (A1 reformulation, B3 two-harmonic mean, B5 ε_d conversion).** These change σ_m, the band shape and the noise level. **Everything below depends on them.**
6. **Reruns, in this order once step 5 is decided:**
   - temperature bands and coverage (notebook 01);
   - mosquito notebooks 03 → 06 → 08 (the 7% and the sweeps, B4);
   - MINN notebooks 05 and 07 (they use the same drift and clip).
   - A3 (6-hour step) can be fixed and rerun in notebook 04 at any time. It is independent of step 5, but if step 5 changes the temperature model, notebook 04 must be rerun again anyway, so it is cheapest to do it once, after step 5.
7. **Bookkeeping pass last (B22, C27–C33):** after the content settles, so it is done once. Then follow the CLAUDE.md two-round verify before any push.

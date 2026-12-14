# Supervisor report 53: S08_minn_mosquito (step ④c), 2026-12-13

Read: CLAUDE.md, START_HERE §2, DECISIONS P18, P19, P21, G4, G9, C7, C8, tracker rows R-B5, R-D3–R-D6 and Q3, Q13, Q14, the S08 code, README and yaml block, verifier report 50 and its logs. I changed nothing in the repo.
My own tests are in `/tmp/s53/work/` (logs `F_one.log`, `F_two.log`, `FT_one_wave.log`, `FT_two_waves.log`, `full_one_wave.log`, `full_two_waves.log`; full outputs in `/tmp/s53/work/full/<track>/`). The proposed code patch is in `/tmp/s53/patch/` (`S08_fix.patch`, patched `step_code.py`, `step_code_original.py`).
The `/tmp/s08copy` code is the same as the repo code (checked with diff), so the verifier's tests and mine run the repo's S08.

## 1. Each problem: real or not, and its rank

| # | Problem | Real? | How I checked | Rank |
|---|---|---|---|---|
| 1 | S08 is a 1–7-day "solve" from a given start state (date, that day's temperature state, A0, M0); later weather is not an input; no weather series in → mosquito series out; README §1 leaves out the date and mosquito inputs | Yes | Read `feats` and `predict()`: 6 start-state inputs + s/7. README §1 says only "the weather on a start day". The tracker row R-D4 is already 🔄 (not ✅), so that part of the verifier's point is already met | **Must fix before commit** (text only) |
| 2 | The mean of A is not learned | Yes | The verifier's log shows the mean loss term 0.63 against a noise floor of 0.02, almost all from A. Start states: C − A0 is 114–279 (1st–99th percentile) out of C = 10,000, so A0/C only varies between about 0.97 and 0.99. I changed only this input to (C − A0)/(0.02 C): the mean term fell from 0.63 to 0.10. The mean error of A at 7 days fell from 0.113% to 0.019%, the same as the 64-path sample mean (0.019%). Predicting "no change" gives 0.162% (`F_one.log`). So the cause is confirmed and the fix works | **Must fix before commit** (code + rerun) |
| 3 | The response to a changed start temperature is not checked, and it is partly wrong for one_wave | Yes, and still partly there after the fix | Verifier's log: +2 °C on the 4th 2024 check day of one_wave. The Monte Carlo mean of M changes by −2,028 and the network by −569; the network's sd does not move. After the full patch (`FT_one_wave.log`): Monte Carlo −2,001, network −730; sd 1,595 → 2,100 against network 1,661 → 1,848. On two_waves it follows well | **Can wait**; record it as a limit in README §8 (the limit text is a must) |
| 4 | Start time is one day off: (A0, M0) is S04's state at time idx + 1, but the paths start at t0 = idx; the figure dates are one day late | Yes | S04 `simulate()`: step n runs from t = −W + n·dt; the state is saved after the 24th step of day d, that is at time d + 1. S08 starts the paths at t0 = idx with that state. Path day s ends at time idx + s = the end of day idx + s − 1, but the figure labels it date idx + h. The check against the Monte Carlo is still consistent with itself | **Should fix**; fix it now together with 2 (same rerun, no extra cost) |
| 5 | README §3.5 is incomplete: dW is also used for the start states and in the check; the loss has no equation term; no step-by-step document for S08 (R-D5) | Yes | Code: `S4.simulate` (start states), `paths()` (bank and check) | **Must fix before commit** (text); the step-by-step document **can wait** (tracker: open) |
| 6 | The 1/(K−1) correction assumes normal paths; M at 7 days is skewed | Yes, small | Verifier log: E[log s²] − log σ² = −0.032 against −0.016 assumed, so the sd is about 0.8% too low. With no correction: 5.5% against 5.3% (one run, noise) | **Should fix** (one phrase in README §3 item 4 and P21) |
| 7 | C7/C8 give p ≈ 1 whenever the means agree; they pool training points; run 0 only | Yes | The old-loss run (35% sd error) gave p = 0.97 (archived run). Test-year only: p = 0.97 / 0.95 (old code); 0.99 / 0.92 after the patch (1 run, `FT_*.log`) | **Should fix** (state the limit; no new rows needed) |
| 8 | R-B5 not complete for S08: no 90/85% bands, no band coverage check, no RMSE table, no hidden-layer table; README §2 leaves out R-D5, R-D6 | Yes | The figure has only a 95% band; no such tables in the outputs | **Can wait** (record as open in R-B5); README §2 list **should fix** |
| 9 | Bookkeeping out of date | Partly out of date itself | Since the report: `notebooks/S08_minn_mosquito/` now exists (built 22:29), the flowchart says "being checked", `research_steps/README.md` says "built". Still true: `checks/` is empty although §7 points to it; the notebook must be rebuilt after the rerun; PROGRESS/tracker need the texts below | **Must fix before commit** |
| 10 | README wording (y1 divisor, scale ≥ 1, check days per end year and 20 of 30 are training points, figure is run 0, parameters fitted with 2024) | Yes | Code lines `feats`, `scale`, `chk`, figure, `params_all_years` | **Should fix** (text) |

## 2. Decision on problems 2 and 4: fix the code now

- **Necessary:** yes for 2. The mean of A is one of the two things S08 claims to give. As it stands, it is no better than predicting "no change", and any band for A would be off by about one sd. For 4, the fix is a one-line change in the same rerun. It makes the start state, the start time and the figure dates agree.
- **Feasible:** yes, easily. The full S08 run (5 runs, 2,000-path check) took **139 s for one_wave and 131 s for two_waves** on this machine (2 cores), not 10–20 min. Rerun + notebook rebuild + round-2 checks fit well before 17 Dec.
- **Patch** (`/tmp/s53/patch/S08_fix.patch`, 4 code lines + docstring):
  1. input `A0/C` → `(C − A0)/(0.02 C)` (values about 0.5–1.5);
  2. `t0 = idx` → `t0 = idx + 1` (start at the end of the start day, where the S04 state is saved). y1 and ε_d stay those of day idx, the day that has just ended, so no later weather is used;
  3. figure dates `dates[t0 + h]` → `dates[t0 + h − 1]` (path day h ends at the end of day t0 + h − 1, the same day as before: idx + h);
  4. docstring lines 1 and 3 changed to match.
- **Results of the patched code, full settings** (`/tmp/s53/work/full/<track>/`, same harness the verifier used to reproduce the repo files byte for byte):

  | | one_wave old → new | two_waves old → new |
  |---|---|---|
  | M at 7 days, mean error (%) | 0.238 → 0.219 | 0.151 → 0.097 |
  | M at 7 days, sd error (%) | 5.76 → 6.77 | 3.22 → 2.67 |
  | A at 7 days, mean error (%) | 0.113 → 0.013 | 0.104 → 0.011 |
  | A at 7 days, sd error (%) | 3.98 → 4.11 | 3.8 → 2.7 |
  | M at 7 days, 2024 check days, sd error (%) | 6.16 → 6.4 | 3.8 → 2.98 |
  | C8 p-value | 0.9529 → 0.8452 | 0.9257 → 0.8406 |
  | C7 error slope / intercept | −0.0030 / 102.2 → −0.0051 / 184.3 | −0.0038 / 134.5 → 0.0046 / −133.1 |
  | seconds per training run | 15.5–17.8 → 20.3–27.7 | → 19.6–25.2 |

  On one_wave the sd error of M goes up by about 1 point. A one-run test with only the input fix gave 5.04% (`F_one.log`), so this comes from the time fix: the problem itself changes, because the start day moves by one day, near the stiff sin θ_m crossing. The Monte Carlo floor is about 1.6%. This is an honest result, not a reason to keep the wrong start time.
- **How to test:**
  1. Copy `/tmp/s53/patch/step_code.py` over `research_steps/S08_minn_mosquito/step_code.py` (or `patch -p0` with `S08_fix.patch` after renaming the paths).
  2. In the yaml comment, change `about 15 s per run` to `about 20–25 s per run`.
  3. Run `python research_steps/run.py`. S08 reruns for both tracks; RESEARCH_QUICK must not be set.
  4. Check that `figures/S08_minn_mosquito/<track>/results.json` matches the table above. Small differences in the last digit are possible if the thread count differs. Larger ones mean something else changed: stop and report.
  5. Look at `minn_mosquito_band.png` for both tracks. The dates should end on 31 Dec 2024.
  6. Run `python tools/build_step_notebooks.py`, then `python tools/verify_notebooks.py`.
  7. Round-2 verifier on the changed lines and the new numbers.
- **If the rerun fails for any reason:** keep the old code. Paste the fallback lines in §3.8 below instead of the "fixed" texts.

## 3. Exact replacement texts (for the patched, rerun version)

Numbers below are those expected from the rerun (table in §2). The doer must check each one against the new `results.json` before pasting.

### 3.1 README §1 Purpose (replace the paragraph)

Step ④c: a MINN for the combined temperature + mosquito model, for both tracks. The network takes a start state and gives the mean and the spread of the mosquito numbers (aquatic A and adults M) 1 to 7 days later. The start state is the date, that day's temperature state (y1 and ε_d from the data) and the mosquito numbers at the end of that day (A0, M0). Dhaka has no mosquito counts, so A0 and M0 come from random runs of the S04 model. The weather after the start day is not an input: the model's own random temperature takes its place.

### 3.2 README §2, last sentence (replace)

Box 8 of the flowchart; tracker rows R-B5, R-D3, R-D4, R-D5, R-D6.

### 3.3 README §3 items 1, 3, 4, 5 and the "Check" paragraph (replace these; item 2 stays)

1. Start points: the end of every day of 2022–2024 (except the last 7). Each start point has that day's real temperature state (y1 from the data; ε_d = (T_max − T_min)/2) and a mosquito state (A0, M0) from each of 4 random runs of the S04 model at the end of that day. The paths start at that moment (t0 = day + 1).

3. Network: inputs (y1/5 for one_wave or y1/2 for two_waves, (ε_d0 − ε̄_d)/1.3, sin θ(t0), cos θ(t0), (C − A0)/(0.02 C), M0/(4C), s/7) → 3 × 32 tanh → 4 numbers. Mean = start state + s·(…)·scale, variance = s·softplus(…)·scale². Here scale = median sd of the paths at s = 7 (training points, at least 1). At s = 0 the mean is the start state and the variance is 0. A0 is always close to C (A0/C is almost always between 0.97 and 0.99), so the network is given the gap C − A0 and not A0/C; with A0/C it did not learn the mean of A (§9).

4. Loss = ((mean − sample mean)/w_s)² + (log variance − log sample variance − 1/(K − 1))². Here w_s = median sd of the paths at day s (training points) and K = 64 paths. The 1/(K − 1) term corrects the small-sample bias E[log s²] ≈ log σ² − 1/(K − 1), which holds for normally distributed paths. M at 7 days is a little skewed, so the predicted spread can be up to about 1% too low. Training uses only start points whose end day is not in the test year. 10,000 training steps.

5. Where the equation and dW are used (DECISIONS G5): the S04 equations with dW are used in three places. (1) They make the mosquito start states (4 random S04 runs). (2) They make the 64 random paths from each start point; the network learns the sample mean and variance of these paths. (3) They make the 2000 paths of the check. The loss has no equation term: the network sees the equations only through the mean and variance of the paths. It never sees real mosquito numbers (there are none).

Check: a large Monte Carlo (2000 paths) from 10 start days for each end year 2022, 2023 and 2024 (30 days, first start run). It gives the error of the predicted mean and sd. 20 of the 30 check days are training start points. Only the 2024 days are unseen by the network, and the table shows these separately only for the sd of M. The temperature parameters are `params_all_years`, fitted with 2024 included. Statistics (DECISIONS C7, C8): error regression and t-test between the network's mean of M at 7 days (run 0) and the sample mean of the 64 paths, at all start points (about 75% of them are training points).

### 3.4 README §7 Status (replace)

Built 2026-12-13. Checked by verifier 50 and supervisor 53; input and start-time fix and rerun on 2026-12-13; reports in `checks/`.

(Doer: copy `/tmp/audit/50_verify_S08.md` and `/tmp/audit/53_supervise_S08.md` and the round-2 reports into `research_steps/S08_minn_mosquito/checks/`, as done for S07.)

### 3.5 README §8 Notes (replace the whole section)

1. The mosquito start states come from the model itself, because Dhaka has no mosquito counts.
2. S08 is a 1–7-day "solve" from a given start state. It does not take a weather series (for example the 2024 Dhaka temperatures) and give a mosquito series, and its predictions are not chained past 7 days.
3. The figure shows the 7-day-ahead mean along the start states of one random S04 run, from network run 0. Its ups and downs come mostly from that run's mosquito numbers, not from the 2024 weather.
4. The network was trained with one observed temperature state per date. When the start temperature is raised by 2 °C, the predicted mean and spread of M follow a 1000-path Monte Carlo well on two_waves. On one_wave, on a spring day near the sin θ_m crossing, the predicted drop in mean adults is too small and the predicted spread changes too little (verifier test, 6 check days of 2024).
5. C7 and C8 give a p-value close to 1 whenever the means agree, even for a network whose spread is much worse (old loss: 35% sd error of M, p = 0.97). They do not show that the spread is right; the sd check against the Monte Carlo does.
6. Not done yet for the mosquito network (R-B5): 90% and 85% bands, a band coverage check, an RMSE table and a hidden-layer table.
7. The step notebook's saved outputs come from a reduced-settings check run (RESEARCH_QUICK=1); the full results are the files above.

### 3.6 README §9 Change log

Replace the second line (development tests) with:

- 2026-12-13, development tests before the saved run (one_wave, check against 2000 paths, sd error of M at 1 / 7 days): loss on the variance with one scale: 274% / 35%; log-variance loss: 8% / 6% (3,000 steps), 5% / 6% (10,000 steps); these three were repeated by verifier 50. Also tried and not saved: a scale per day (44% / 51%), 20,000 steps or 64 neurons (no fix), 256 paths per start point (no further gain). Chosen: log-variance loss, 10,000 steps, 64 paths.

Add at the end:

- 2026-12-13 (verifier 50, supervisor 53): the input A0/C is replaced by (C − A0)/(0.02 C). A0 is always close to C, and with A0/C the network did not learn the mean of A: its mean error at 7 days was about as large as predicting "no change". The paths now start at the end of the start day (t0 = day + 1), where the S04 mosquito state is saved; the figure dates are moved back one day to match. Both tracks rerun. At 7 days: mean error of A 0.113% → 0.013% (one_wave), 0.104% → 0.011% (two_waves); sd error of M 5.76% → 6.77% (one_wave), 3.22% → 2.67% (two_waves).

### 3.7 yaml comment (`minn_mosquito.iters`)

`# training is cheap here (about 20–25 s per run); 10,000 steps chosen in the development tests`

### 3.8 Fallback only if the code is NOT fixed (paste in README §8 in place of nothing else)

- The network has not learned the mean of A: its mean error of A at 7 days (about 0.1%) is about as large as predicting "no change", because A stays close to C and the input A0/C hardly changes. The predicted mean and spread of M are not affected by this.
- The mosquito start state (A0, M0) is S04's state at the end of the start day, but the paths start at the beginning of that day. The figure dates are therefore one day late. On one_wave near the sin θ_m crossings this changes the spread of M at 7 days by up to about 30% (verifier test); the check against the Monte Carlo uses the same convention.

### 3.9 Tracker rows (replace the whole rows)

| R-B5 | Repeat for mosquitoes everything done for temperature: simulation, bands, network, tables, regression, t-test, hidden layers (DEC D1) | 🔄 | simulation: S04 ✅ both. Bands: S04 ✅ both, 95/90/85% bands of the adults (`adult_bands.csv`, `adults_bands_95_90_85.png`; mean widths one_wave 11,466 / 9,517 / 8,277, two_waves 5,837 / 4,927 / 4,327 adults). Old mosquito network: 1-day results stand, 7-day results withdrawn (docs/05, DEC P6). New mosquito network: S08 ✅ both tracks: mean and spread of A and M 1–7 days after a given start state, learned by moment matching on random paths of our model. Regression and t-test: S08 ✅ (against the paths' sample mean). Still to do for S08: 90/85% bands and a band coverage check, an RMSE table, a hidden-layer table |

| R-D4 | First "solve" (network trained by the model, weather in → mosquitoes out), not forecasting (DEC G4, 10 Dec §4) | 🔄 | S07 (temperature) and S08 (temperature + mosquitoes) are trained by the model only, both tracks. S08 input: the date, that day's temperature state and the mosquito numbers at the end of that day (from model runs, because Dhaka has none); output: mean and spread of A and M 1–7 days later. Not done: a weather series in → a mosquito series out (S08 does not take later weather and is not chained past 7 days): Q18. S07 and S08 use 1–7 day horizons: Q13. Forecasting ⏸ later section |

| R-D5 | No black box: write down where the network uses the equation and dW, and explain it to him step by step (DEC G5, 10 Dec §4) | 🔄 | written down in docs/10 (old networks) and in the S07 and S08 READMEs (S08 §3 item 5: the equations with dW make the start states, the training paths and the check paths; the loss has no equation term). A step-by-step explanation for S08 like docs/10 is not written yet; not yet shown to him |

| R-D6 | Regression line (perfect: predicted vs actual slope 1, intercept 0; same as error slope 0, intercept 0) and t-test (DEC C7, C8; handwritten notes 30 Nov) | ✅ temperature network, both tracks · ✅ mosquito network (S08), both tracks | S07: against the exact mean and the real data; exceptions: Part A λ = 1 at 7 days, p = 0.0399 vs the exact mean on two_waves, and p = 0.0208 / 0.0491 vs the data on one_wave / two_waves. S08: mean of adults at 7 days against the 64-path sample mean, all start points (about 75% training points), network run 0; p is close to 1 whenever the means agree, so this test does not check the spread. Q14 |

New question, after Q17:

Q18. S08 "solve" for mosquitoes: the network starts from a given state (the date, that day's temperature, mosquito numbers from model runs) and gives the mean and spread 1–7 days later; it does not take a weather series. Is this what he meant by "weather in → mosquito population out", or does he want a weather series in → a mosquito series out? (R-D4)

(Also change the PROGRESS "tracker" row "questions for him (Q1–Q15)" only if the doer's rules require it; the tracker list itself already goes to Q17.)

### 3.10 PROGRESS "Done" row for S08 (replace)

| 8 (S08, 2026-12-13) | MINN for the temperature + mosquito model, both tracks: from a start state (the date, that day's temperature, mosquito numbers from model runs) it gives the mean and spread of A and M 1–7 days later, learned by moment matching on random paths (log-variance loss). Against a 2000-path Monte Carlo at 7 days: spread of adults within about 7% (one_wave) and 3% (two_waves), mean of adults within about 0.2% and 0.1% | `research_steps/S08_minn_mosquito` |

Check of the current row: "spread of adults 7 days ahead within about 3–6%, mean within about 0.2%" is correct for the OLD outputs (sd 5.76% / 3.22%, mean 0.238% / 0.151%). But it does not say it is the adults' mean, and it does not say the input is a start state. After the rerun the numbers change (above).

### 3.11 DECISIONS P21 (add at the end of the "what" cell)

The 1/(K − 1) correction holds for normally distributed paths. The network's input for A is the gap C − A0, not A0/C (verifier 50, supervisor 53), and the paths start at the end of the start day.

## 4. Verifying the verifier

Correct and well supported: problems 1–8 and 10 and all of section A. I re-read the S04 save time (problem 4), confirmed the cause of problem 2 by fixing it, and re-checked problem 3 after the fix.

What the verifier got wrong or missed:
1. **Problem 9 is partly out of date:** the S08 notebook now exists, and the flowchart and `research_steps/README.md` were updated after the report. Still open: `checks/` is empty; the notebook must be rebuilt after the rerun.
2. **R-D4 is already 🔄, not ✅.** The point "should not be marked ✅" is already met. The wording of the row still needs the fix above.
3. **No fix was tested** for problems 2 and 4. Both are cheap: the input fix alone makes the mean of A as good as the 64-path sample mean, and a full rerun takes about 2.3 min per track (not 10–20 min).
4. **Problem 3 stays partly open after the fix** (one_wave spring day: network −730 against Monte Carlo −2,001). The README must record it as a limit, not as something fixed.
5. **The time fix makes the one_wave spread of M about 1 point worse** (5.76% → 6.77%). The verifier's report implied the fix would not change the Monte Carlo check; it does, because the start day changes. It is still the right fix.
6. **Not flagged:**
   - the yaml comment "about 15 s per run" (it becomes 20–25 s after the fix);
   - DECISIONS P21 needs the "normal paths" phrase and the new input;
   - the README §9 tests that were not reproduced should be marked as "not saved", not left as if checked;
   - the PROGRESS row reports only adults and does not say the input is a start state.
7. Minor, no action: the 4 start runs use S04 seed 1 with 4 runs, so they are not the same runs as S04's saved 200-run outputs. This is harmless, because they only need to be typical model states.

## 5. Ordered fix list (doer)

1. Apply `/tmp/s53/patch/step_code.py` to `research_steps/S08_minn_mosquito/step_code.py` (problems 2 and 4); change the yaml comment (§3.7).
2. Run `python research_steps/run.py` (both tracks; old outputs archived, never deleted). Check `results.json` against the table in §2. Look at both figures.
3. Paste README texts §3.1–§3.6 (problems 1, 3, 5, 6, 7, 8, 10). README §6 is filled in by run.py.
4. Run `python tools/build_step_notebooks.py`, then `python tools/verify_notebooks.py`.
5. Replace tracker rows R-B5, R-D4, R-D5, R-D6 and add Q18 (§3.9). Replace the PROGRESS S08 row (§3.10). Add the P21 sentence (§3.11). Update the flowchart box 8 and row 8–10 from "being checked" to done once round 2 passes.
6. Copy reports 50, 53 and the round-2 reports into `research_steps/S08_minn_mosquito/checks/`.
7. Search the changed files for the old method name and for the forbidden word that "predicted" replaces.
8. Round-2 verifier on: the 4 changed code lines, the new numbers in README §6/§9, the tracker, PROGRESS and P21. Then this supervisor confirms before commit.
9. Open after commit (can wait): S08 90/85% bands + band coverage, RMSE table, hidden-layer table (R-B5); step-by-step S08 explanation (R-D5); training with sampled start temperatures, if a "weather in" claim is wanted (problem 3); a weather-series-in version, if the professor says yes to Q18.

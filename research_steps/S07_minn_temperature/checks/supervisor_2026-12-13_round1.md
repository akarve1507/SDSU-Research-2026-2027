# 45. Supervisor report: S07_minn_temperature (fresh context, 2026-12-13)

Checks the verifier report `/tmp/audit/44_verify_S07.md`, the verifier's scripts (`/tmp/audit/s07scripts/`), `research_steps/S07_minn_temperature/{step_code.py, README.md}`, `figures/S07_minn_temperature/{one_wave,two_waves}/`, `research_steps/run.py`, `research_steps/common.py`, `tools/build_step_notebooks.py`, `tools/verify_notebooks.py`, notebooks 02/05/07 and DECISIONS C9.
Nothing in the repo was edited. My own scripts are in `/tmp/audit/s07sup/`.

## 0. Two facts every fix depends on (the verifier did not mention them)

**0.1 What an edit reruns.** `common.fingerprint` hashes the step's `step_code.py`, **`common.py` and `run.py` (all lines except `ORDER`)**, the step's settings and its inputs. So:
- an edit to `research_steps/S07_minn_temperature/step_code.py` reruns **only S07** (no step uses S07: S05/S06 use S02+S04 and S08 uses S01+S02+S04);
- an edit to `run.py`, `common.py` or `config/tracks.yaml` reruns **every step for both tracks** (S01 to S08, hours of work);
- edits to README.md, DECISIONS.md, docs and START_HERE.md rerun nothing.

The verifier's item 8 suggestion "run.py refuses to run" would therefore rerun everything. Do not put any fix in `run.py` or `common.py`.

**0.2 A run is in progress.** `python3 research_steps/run.py` (PID 1856, started 19:56, log `/tmp/run2.log`) has passed S07 (both tracks "up to date") and is running S05/S06/S08. `common.fingerprint` reads the step file when it reaches that step, so **do not edit S05, S06 or S08 code until it has finished**, and do not start a second `run.py` while it runs (two processes would write the same README blocks and manifests). Editing S07 files now cannot change that run, but its rerun must wait.

## 1. Verdict on each verifier item

| # | Real? | My check | Rank |
|---|---|---|---|
| 1 | Yes | Checked against the notebooks: (b) nb05 cell 6 `data_days = starts[train_mask[:len(starts)]]` (start day ≤ 2023 only); (c) nb05 cell 7 `test = ~train_mask[:n_days - h]` (start day in 2024: 365 / 359 days); (d) nb05 cell 4 makes one `Generator().manual_seed(7)` before the horizon loop; (e) nb07 cell 3 `torch.randn(2, M * K, ...)`; (f) nb07 cell 7 title says "method 2, run 0". (a) row "1 d, method 1, run 1, eps_d 0.07769" is in `partB_runs.csv`. The verifier's number comparisons with docs/09 and docs/11 were not redone line by line. | Must fix (text only) |
| 2 | Yes, and worse than reported | See §2. The Monte Carlo reference is off from the exact mean by sampling noise **and** by Euler step bias. | Must fix (code + one S07 rerun) |
| 3 | Yes | `one_wave/partA_error_regression.png` (7 d, λ = 0): points go down to about −3.05 °C, all at 28–33 °C; mean rel. error 0.545 %. | Should fix (in the same code change) |
| 4 | Yes on Welch and the wording; **its paired-test proposal is wrong** | See §3. The paired test of notebook 02 (x against the line values ŷ) is a broken test. | Must fix the wording; do not add that paired test |
| 5 | Yes | S02 `results.json` has both `params_all_years` and `params_without_test_year`; S07 uses all years. The README is accurate as written. | Should fix (one sentence) |
| 6 | Yes (a–g) | θ_1 = (2π/365)(t + φ_1), θ_2 = (4π/365)(t + φ_2) is what `Track.smooth` computes. (g): Q10 (loss uses ε_d, not B) and Q14 (regression line and t-test for the new networks) also apply, beside Q3, Q12, Q13. | Should fix (text only) |
| 7 | Yes | `checks/` is empty; there is no `notebooks/S07_minn_temperature/`; the flowchart says "S07 for both tracks ⬜". | Must fix before commit (normal finishing steps) |
| 8 | Real, but the proposed fix is unsafe | See §4. | Should fix (S07 now; S05/S06/S08 the next time their code is edited) |
| 9a | Yes ("1 days ahead" when the last horizon is 1, quick mode only) | | Optional (same code change) |
| 9b | **No: the verifier was wrong** | The CSV files contain `0`, `1`, … (`head partA_runs.csv`). `0.0` appears only after `pd.read_csv`, because the reference row's empty cell turns the column into floats. | No fix |
| 9c | Yes | | Optional (same code change; README key changes) |

## 2. Item 2: the Part A reference (also covers items 3 and the new items N1, N2)

**My own check.**
- The expected sampling error of a 2000-path mean is sqrt(2/π)·sd/√2000. For two_waves (r = 0.2376, σ = 1.1145, r_d = 0.2777, σ_d = 0.884) this gives a mean relative error of 0.067 / 0.073 / 0.100 % at 1 day (mean / max / min), close to the verifier's measured 0.069 / 0.075 / 0.103 %.
- At 7 days the formula gives 0.107 / 0.114 / 0.156 %, but the verifier measured 0.118 / 0.129 / 0.172 %. The gap is **Euler step bias**: the reference uses 4 steps a day at 7 days (dt = 0.25 day). The Euler mean alone (no noise; the drift is linear, so it is the expected value of the paths) differs from the exact mean by:

| Track, horizon | Euler bias, mean relative error (mean / max / min) | Largest bias on one day |
|---|---|---|
| two_waves, 1 d | 0.0046 / 0.0063 / 0.0071 % | 0.006 °C |
| two_waves, 7 d | 0.046 / 0.056 / 0.062 % | 0.061 °C |
| one_wave, 1 d | 0.0024 / 0.0052 / 0.0066 % | 0.029 °C |
| one_wave, 7 d | 0.048 / 0.060 / 0.069 % | **0.30 °C** (days near the sin θ_m limit) |

So "rel. error vs stochastic eqs" mixes three things: network error, reference noise and reference step bias. For two_waves λ = 0 almost all of it is the reference (verifier's numbers are confirmed: reported 0.069 / 0.076 / 0.103 % against reference noise 0.069 / 0.075 / 0.103 % at 1 day).

**New item N1 (missed, real bug in the figure).** In `partA_error_regression.png` the points are `MINN − exact mean` plotted against the exact mean (`curves[('ref', h)]` = `targets(m1, m2, t_end)`), but the best-fit line drawn on them comes from `c8_test(ref_mc[:, 0], P[:, 0])`, i.e. a regression against the **Monte Carlo** reference. Points and line use different references. The x-axis label "Stochastic equations" fits neither exactly.

**New item N2 (missed, important for honesty).** The README summary shows only the "all days" RMSE. For λ = 1 the all-days RMSE is mostly in-sample (the data part trained on 2022–2023). The 2024 column, already in `partA_runs.csv`, reverses the picture:

| | one_wave 1 d | one_wave 7 d | two_waves 1 d | two_waves 7 d |
|---|---|---|---|---|
| Daily mean RMSE, all days: λ = 0 / λ = 1 | 1.031 / 0.863 | 1.890 / 1.409 | 0.994 / 0.833 | 1.571 / 1.340 |
| Daily mean RMSE, **2024**: λ = 0 / λ = 1 | 1.177 / **1.209** | 2.070 / **2.139** | 1.140 / **1.208** | 1.733 / **2.111** |

(5-run means from the CSVs.) On the test year the data part makes the daily mean **worse** on both tracks (two_waves 7 d: 1.733 → 2.111 °C). docs/09 §4 already says "fair comparisons must use the 2024 columns", and docs/09 found that the daily **min** improved in 2024. S07 computes the 2024 RMSE for the daily mean only, so that finding cannot be checked in S07 for either track. The summary as it stands invites the wrong reading "model + data is better".

**New item N3 (missed).** Part C compares the MINN with the stochastic equations only. Notebook 02 / docs/03 (DECISIONS C7, C8; tracker R-D6: "predicted vs actual") also gave the regression and t-test **against the real data**. S07 has no "vs data" row, so the new networks cannot be compared with docs/03.

**Decision on item 2: a code change plus one S07 rerun is warranted. Reporting both from saved predictions is not possible, because no predictions are saved.**
- Without the predictions, the network's error against the exact mean cannot be computed. The triangle inequality gives only an upper bound (for example ≤ 0.081 + 0.068 % at 1 day), which is not an answer.
- Recreating the predictions with a separate script in /tmp (Part A only, ~15 min per track) would put results outside the step box with a second copy of the code (against DECISIONS P8). Rejected.
- Any code change reruns S07 anyway (§0.1), and items 3, 8, 9, N1, N2, N3 all need code changes. **One bundled edit, one rerun.** Cost: about 45 min per track; run.py runs the tracks one after the other (manifests: 2824 s and 2682 s, measured while sharing the CPU), so about 1.5 h. Only S07 reruns, and the old outputs are archived automatically. This fits before the 17 Dec proposal; S07 has not been shown to the professor (README §10).
- Saving the predictions now means later statistics changes (new tests, new tables) need no retraining.
- If the rerun cannot be done in time, the minimum fallback is the text only: in README §8 give the reference's own error (0.069 / 0.075 / 0.103 % at 1 day and 0.118 / 0.129 / 0.172 % at 7 days for two_waves; 0.068 / 0.075 / 0.102 % and 0.149 / 0.152 / 0.203 % for one_wave, from the verifier's recomputation) and say that the Part A relative errors cannot be read as network accuracy below that level. Do not present the Part A error as network accuracy.

**Exact code change in `step_code.py` (one edit; nothing that draws random numbers changes order, so the old columns should reproduce):**
1. Right after `m1, v1, m2, v2 = track.exact_moments(t0n, Y0[idx], h)` add
   `ref_x = targets(m1, m2, t_end)   # exact mean of the daily mean, max, min`
2. In each Part A `rows_A.append({...})` (per run) add:
   ```python
   **{f'rel. error vs exact mean, {q} (%)': 100 * np.mean(np.abs(pr[:, j] - ref_x[:, j]) / np.abs(ref_x[:, j])) for j, q in enumerate(['mean', 'max', 'min'])},
   'largest error vs exact mean, daily mean (C)': float(np.max(np.abs(pr[:, 0] - ref_x[:, 0]))),
   '95th percentile of error vs exact mean, daily mean (C)': float(np.percentile(np.abs(pr[:, 0] - ref_x[:, 0]), 95)),
   ```
   and replace the single 2024 entry with all three quantities (the daily-mean column keeps its old name):
   ```python
   **{f'RMSE vs data, {q}, {c["test_year"]} (C)': np.sqrt(np.mean((pr[test, j] - OBS[idx + h][test, j]) ** 2)) for j, q in enumerate(['mean', 'max', 'min'])},
   ```
3. In the Monte Carlo reference row add the same `rel. error vs exact mean, {q} (%)` columns computed for `ref_mc` (this is the reference's own noise plus step bias), and the three 2024 RMSE columns. Add one more reference row `'exact mean'` with its RMSE vs data (all days and 2024, mean/max/min).
4. Part C, Part A: `c8_test(ref_x[:, 0], P[:, 0])` instead of `ref_mc[:, 0]`. This fixes N1: figure points and line then both use the exact mean. Add a column `'x'` to every Part C row: `'exact mean'` or `'real data'`. For every version also add a row against the data (N3):
   `rows_C.append({'part': 'A', 'horizon (days)': h, 'version': f'lambda = {lam}', 'x': 'real data', **c8_test(OBS[idx + h, 0], P[:, 0])})` (and the same for Part B with `T[idx + h]` and the mean of `Q`).
5. Save the predictions as `predictions.csv` (one row per start day and horizon): target date, horizon, in test year (yes/no), real daily mean/max/min, exact mean and sd of the daily mean, Monte Carlo mean, the 5-run average Part A daily mean/max/min for each λ, and the 5-run average Part B mean and sd for each method.
6. Summary: headline key `A, {h} d, lambda {lam}: rel. error vs exact mean, mean (%)`; keep the Monte Carlo key under its own name; add `A, {h} d, stochastic equations (Monte Carlo): rel. error vs exact mean, mean (%)`; add `A, {h} d, lambda {lam}: largest error vs exact mean (C)`; add `RMSE vs data, mean, 2024 (C)` for λ = 0, λ = 1 and the exact mean; add `B, {h} d, method {m}: real day inside 95% band, 2024 (%)`; rename 9c to `B, {h} d, method {m}: temperature spread (sd) error vs exact (%)`.
7. Figure titles: `f'{h} day{"" if h == 1 else "s"} ahead: …'` (9a).
8. The `settings()` guard of §4.

**After the rerun:** compare the unchanged columns of the new `partA_runs.csv` and `partB_runs.csv` with the archived ones in `figures/S07_minn_temperature/archive/…`. They should agree (same seeds, same order of random draws); `torch.set_num_threads(cpu_count)` may cause differences in the last digits. Report the largest difference; any difference above 1e-3 must be explained before anything is committed.

## 3. Item 4: t-test wording and the paired test

**Paired test: do not add the notebook 02 version.** Notebook 02 cell 20 runs `stats.ttest_rel(x, y_line)`, a paired test between x and the line values ŷ = m x + c. The daily differences are x − ŷ = (1 − m)x − c, so their spread is |1 − m|·sd(x), which is almost zero when m ≈ 1. The test then gives p ≈ 0 even when there is no real difference. My synthetic check (`/tmp/audit/s07sup/paired.py`, n = 1095, y = x + bias + noise):

| bias, noise | m | mean(x − ŷ) | Welch p | paired (x, ŷ) p | paired (x, y) p |
|---|---|---|---|---|---|
| 0, 0.05 | 1.00006 | −0.0019 | 0.988 | **0** | 0.195 |
| 0.01, 0.05 | 0.99998 | −0.0092 | 0.942 | **0** | 4.5e-9 |
| 0.15, 0.3 | 0.99597 | −0.138 | 0.278 | **0** | 1.7e-48 |

With no bias at all, paired (x, ŷ) still gives p = 0. The verifier's p ≈ 1e-284 is this effect, not evidence of sensitivity. The explanation in DECISIONS C9, docs/03 line 107 and docs/06 line 29 ("tiny only because ~1095 days detect a 0.01 °C difference") is therefore incomplete; the main reason is that the test is broken. A meaningful paired test would compare x with the MINN values y themselves (a one-sample t-test on the daily errors). It is extremely sensitive and ignores that nearby days are alike. If it is wanted at all, put it as a CSV column only (`paired p (x vs MINN)`), not in the README summary (C9: mention only if asked). Rank: optional.

**Exact README text, Part C paragraph (replace the current paragraph after the rerun):**

> **Part C (statistics).** For each version: RMSE against the real data, for all days and for target days in 2024; error regression (error = MINN − x against x; perfect: slope 0, intercept 0; DECISIONS C7); t-test of DECISIONS C8 (best-fit line y = m x + c with y = the MINN value; Welch two-sample t-test between x and the line values ŷ; p > 0.05 = not statistically different). x is the exact mean of the stochastic equations (both parts), and in a second row the real data. With a least-squares line, the average of ŷ equals the average of y, so this t-test only asks whether the average MINN value equals the average of x. A large p-value means that no average shift was found, not that every day is close; the relative errors and the largest error show that. The test treats the ~1095 days as independent; nearby days are alike, so the true p-values are larger than shown.

**Exact results sentence (README §8 or docs; fill the numbers from the new `partC_regression_ttest.csv`, because x changes from the Monte Carlo reference to the exact mean and the p-values will change slightly):**

> By the C8 rule, every version is not statistically different from the stochastic equations except Part A with λ = 1 at 7 days on the two_waves track (p = [new value; 0.0397 in the run of 13 Dec 19:50]; one_wave: p = [new value; 0.082]). There the data part moves the 7-day prediction on average [d] °C above the equations' average, d = mean(MINN) − mean(x) from `predictions.csv`.

(From the current CSV: error slope −0.028771, intercept 1.097308, so d ≈ 1.0973 − 0.02877 × 27.16 ≈ 0.32 °C, with the data mean standing in for x̄. Use the exact value from the rerun. Welch t = −2.06 < 0, so the MINN average is above x.) Nowhere may the text say "all versions are not statistically different", or describe p ≈ 0.99 as proof of accuracy.

## 4. Item 8: safe fix for RESEARCH_QUICK

Notebooks (built or verified) always set `RESEARCH_OUT` in their data cell before any step runs, and they never call `settings()`. `run.py` calls `settings()` for the fingerprint **before** `archive_outputs` moves the old results. A check inside `quick()` or `run()` would fire after the old outputs are already archived, leaving an empty results folder. The check must be in `settings()`:

```python
def settings(c):
    if os.environ.get('RESEARCH_QUICK') == '1' and 'RESEARCH_OUT' not in os.environ:
        raise SystemExit('S07: RESEARCH_QUICK=1 is only for notebook check runs. Run "unset RESEARCH_QUICK", then run.py again.')
    return {k: c.get(k) for k in ['temperature_model', 'sin_limit', 'test_year', 'minn']}
```
- The returned settings stay the same, so the manifest keeps the same settings block.
- This touches S07 only, which reruns anyway (§2). Do not touch run.py or common.py (§0.1).
- If run.py is started with RESEARCH_QUICK=1, it stops at S07 before anything of S07 is archived. S01 to S04 run normally, because they have no quick mode.
- S05, S06 and S08 have the same weakness. Add the same three lines the next time their code is changed for another reason (an edit now reruns them, and the run in progress must finish first). Until then, add one line to START_HERE.md §2 (reruns nothing): "Never export RESEARCH_QUICK in a shell that runs research_steps/run.py; it is set only by the notebook tools."
- Check after the change: `RESEARCH_QUICK=1 python research_steps/run.py --track one_wave` on a **copy** of the repo in /tmp must stop at S07 with the message, and `figures/S07_minn_temperature/one_wave/` must be unchanged.

## 5. Item 1: exact text

**README §8, replace the first sentence with:**

> Same network, loss parts, training settings and seeds as notebook 05 / docs/09 (Part A) and notebook 07 / docs/11 (Part B), now for both tracks and with Part C. Six differences (DECISIONS P20), so old tables and these results do not match digit for digit:
> 1. ε̄_m = 4.542046 (S02 fit) instead of 4.541995 (DECISIONS P8 note); Method 1 values change in the 3rd–4th digit.
> 2. Data part: only days whose start day **and** target day are both outside the test year. Notebook 05 checked only the start day, so the first 1 (1 day ahead) or 7 (7 days ahead) target days of 2024 entered its data part.
> 3. 2024 columns: target day in 2024 (366 days), as in notebook 07. Notebook 05 used start day in 2024 (365 days at 1 day, 359 at 7 days).
> 4. Monte Carlo reference: a new random generator (seed 7) for each horizon. Notebook 05 used one generator for both horizons, so its 7-day reference is a different random sample (the 1-day reference is the same).
> 5. Method 2 random numbers are drawn as randn(M·K, 2) (as in notebook 05), not randn(2, M·K) (notebook 07), so the random paths differ; Method 2 values differ within their run-to-run spread.
> 6. The band figure and Part C use the average of the 5 runs (notebook 07's figure used run 0).
> 7. Part A accuracy is measured against the exact mean (RK4 on the mean equation). The 2000-path Monte Carlo reference of notebook 05 is kept; its own difference from the exact mean (sampling noise plus the Euler step of 1/24 day at 1 day and 1/4 day at 7 days) is in its row.
>
> The per-run times in the CSV files were measured while other runs shared the computer; they are not the method's speed.

(Point 7 only after the code change of §2.)

**DECISIONS.md, new row in section P:**

> | P20 | **S07 (MINN for temperature, both tracks) replaces the tables of docs/09 and docs/11 for the proposal; it differs from notebooks 05/07 in the seven ways listed in S07 README §8** (ε̄_m from S02; data part with start and target day both outside 2024; 2024 columns = target day in 2024; Monte Carlo reference reseeded for each horizon; Method 2 random-number layout of notebook 05; figure and Part C use the 5-run average; Part A measured against the exact mean). docs/09 and docs/11 stay as the record of the old notebooks; docs/09 §3 "2024 never used in training" is corrected: notebook 05's data part used the first 1 or 7 target days of 2024. | Verifier 44 and supervisor 45 (2026-12-13). | Claude (verifier/supervisor); to be approved by Anusha |

Also add one sentence under C9 (append; delete nothing):

> Correction (2026-12-13, supervisor 45): notebook 02's paired test compares x with the line values ŷ = m x + c. Their daily differences (1 − m)x − c hardly vary when m ≈ 1, so its p-value is near 0 even with no real difference. It is not a usable test; a paired test would have to compare x with the MINN values themselves. The two-sample (Welch) test stays the reported test.

Make the same correction in docs/03 line 107 and docs/06 line 29. In docs/09 §3, change the heading "(… 2024 = test year, never used in training)" to "(… 2024 = test year; the data part used 2022–2023 start days, so the first 1 or 7 days of 2024 entered it, see DECISIONS P20)".

## 6. Other items, exact text (no rerun)

- **Item 5 (README §4, after "S02 (params_all_years)"):** "The temperature parameters are fitted on all three years, 2024 included; only the data part of Part A leaves 2024 out. Fully out-of-sample parameters (`params_without_test_year`) are not used here."
- **Item 6 (README §3):**
  - (a) after S(t): ", θ_1 = (2π/365)(t + φ_1), θ_2 = (4π/365)(t + φ_2)".
  - (b) data part: "[data part, g = (mean, max, min), only days whose start day and target day are both outside the test year]".
  - (c) covered by the new Part C text.
  - (d) "Seeds: runs 0–4 (network and start days); Method 2 paths: seed 1000 + run; Monte Carlo reference: seed 7."
  - (e) "Method 2 path steps: 24 for 1 day, 28 for 7 days; Monte Carlo reference: 24 steps a day at 1 day, 4 a day at 7 days."
  - (f) change the last sentence of Part A to "…so with λ = 0 this network predicts the expected temperature; with λ = 1 the data part pulls it away from the expected value toward the 2022–2023 data."
  - (g) README §8: "Open questions for the professor: Q3 and Q12 (Part B), Q10 (the loss uses ε_d, not B), Q13 (horizons), Q14 (regression line and t-test for the new networks)."
- **Item 7:** README §8 quick-mode sentence: "…check run with reduced settings (RESEARCH_QUICK=1: 40 steps, 2 runs, 50 Monte Carlo paths, 1-day horizon only)…". Build `notebooks/S07_minn_temperature/` with `python tools/build_step_notebooks.py` **after** the run in progress has finished; it runs every step notebook, which is heavy. Then save 44, 45 and the round-2 reports in `checks/`. Update PROGRESS.md, the tracker (R-D2, R-D3, R-D5, R-D6: S07 done for both tracks; R-D6: regression and t-test now against the exact mean and the data), the flowchart (box 4: S07 ✅ both tracks) and docs/07 timeline.

## 7. Where the verifier was right, wrong or incomplete

- **Right:** items 1, 2, 3, 4 (Welch), 5, 6, 7, 8 (the weakness), 9a, 9c; the 28-key reproduction; the exact-moment checks.
- **Wrong:** 9b (the CSV holds integers). The paired-test suggestion in item 4 (that test is broken, §3). The item 8 fix (run.py would rerun every step, §0.1; a check in `run()` would fire after archiving, §4).
- **Incomplete:**
  - item 2: the reference also has Euler step bias, up to 0.30 °C on one day for one_wave at 7 days;
  - N1: figure points and line use different references;
  - N2: the README summary hides that λ = 1 is worse on 2024, and the 2024 RMSE of the daily max and min is not computed;
  - N3: no comparison against the real data in Part C;
  - the DECISIONS C9 / docs/03 / docs/06 explanation of the paired test;
  - it did not say which edits rerun which steps, or warn about the run in progress.

## 8. Ordered fix list

Must fix:
1. Wait until the run in progress (`run.py`, PID 1856, log `/tmp/run2.log`) has finished. Until then edit no step code, `run.py`, `common.py` or `tracks.yaml`, and start no second `run.py`.
2. Make the one bundled edit to `S07_minn_temperature/step_code.py` in §2 (items 2, 3, N1, N2, N3, 9a, 9c, saved predictions) and add the `settings()` guard of §4 (item 8). Do not touch `run.py` or `common.py`.
3. Test the edit in a /tmp copy: quick mode for both tracks without errors; the guard stops `run.py` when RESEARCH_QUICK=1; Part C x is the exact mean; `predictions.csv` is written.
4. Rerun S07 in the repo: `python research_steps/run.py` (only S07 reruns, about 1.5 h). Compare the unchanged columns with the archived CSVs (§2, end).
5. Replace the README Part C paragraph and add the results sentence of §3, with the p-values and the shift d from the new CSVs (item 4). Nowhere "all versions are not statistically different".
6. Replace the first sentence of README §8 with the seven-point difference list, and add DECISIONS P20 (item 1, §5).
7. Show the 2024 RMSE beside the all-days RMSE in every text that compares λ = 0 with λ = 1 (N2). The summary keys do this automatically after step 2.

Should fix:
8. Add the C9 correction to DECISIONS, and the same fix to docs/03 line 107, docs/06 line 29 and the docs/09 §3 heading (§3, §5).
9. Make the item 5 and item 6 a–g README additions (§6).
10. Add the RESEARCH_QUICK line to START_HERE.md §2. Put the same `settings()` guard into S05, S06 and S08 the next time their code changes (§4).

Before commit (normal finishing steps):
11. Item 7: build the step notebook after the run, save the reports in `checks/`, update PROGRESS, tracker, flowchart and timeline. Then do verification round 2 (a fresh verifier on the rerun outputs and the new text) and supervisor confirmation before any push (H3).

Optional:
12. If wanted, add a CSV-only column with a paired test of x against the MINN values y (never against ŷ), with the note that nearby days are not independent.

# 49. Verifier round 2: S07_minn_temperature (fresh context, 2026-12-13, about 22:05)

Checked against: supervisor fix list `/tmp/audit/45_supervise_S07.md` §8 (exact texts §2–§6), verifier 44, `/tmp/s07_v1.py`.
Nothing in the repo was edited or run. Work copy: `/tmp/v49repo` (no .git, no notebooks). Scripts: `/tmp/v49_fp.py` (fingerprints), `/tmp/v49_cmp.py` (new vs archived CSVs), `/tmp/v49_num.py` (summary keys, Part C recomputed from predictions.csv).
While I checked, `tools/build_step_notebooks.py` was still running in the real repo (started 22:00, log `/tmp/nbbuild.log`).

## A. What passed (fix list items 1–10)

| Fix | Result |
|---|---|
| 1 Wait for run in progress | PASS. run2 (`/tmp/run2.log`) ended 20:01. The S07 edit was made at 20:10, and the S07 rerun (`/tmp/run3.log`) started about 20:11. No run.py is running now. |
| 2 Bundled code edit | PASS, with two small differences in the summary keys (problem 5). Diff vs `/tmp/s07_v1.py`: `ref_x = targets(m1, m2, t_end)` added; per-run columns rel. error vs exact mean (mean/max/min), largest error, 95th percentile, and 2024 RMSE for mean/max/min added; Monte Carlo row plus new `exact mean` row; Part C `x` column with an `exact mean` row and a `real data` row for every version (Part A and B); `predictions.csv`; plural fix in titles; 9c rename; settings() guard. The old `rel. error vs stochastic eqs` columns are kept. `run.py` and `common.py` were not touched for this fix. |
| 3 Test in /tmp | PASS (my own test). `RESEARCH_QUICK=1 python research_steps/run.py --track one_wave` on `/tmp/v49repo`: S01–S04 up to date, then it stops with "S07: RESEARCH_QUICK=1 is only for notebook check runs…" (exit 1). `figures/S07_minn_temperature/one_wave/` is unchanged (md5) and nothing new is archived. settings() of S05, S06, S07 and S08: QUICK=1 without RESEARCH_OUT stops; QUICK=1 with RESEARCH_OUT, or no QUICK, returns the same settings keys as before. `build_step_notebooks.py` sets RESEARCH_OUT in the notebook data cell, so the notebooks are not blocked. |
| 4 Rerun and compare | PASS. All fingerprints computed on the copy match the manifests (S07 one_wave `c28ed46042f7d70f`, two_waves `c6f8fa1d67a8178a`; every step up to date). **Largest difference in the unchanged columns vs the archived run: 0 (exactly equal)** in partA_runs.csv and partB_runs.csv for both tracks (the `seconds` column is excluded). All 22 old rows are matched. The Part B rows of Part C are identical. `moments_band.png` is byte-identical to the archived file for both tracks. The Part A `exact mean` p-values changed slightly, as expected (two_waves 7 d λ = 1: 0.0397 → 0.0399; one_wave: 0.082 → 0.083). |
| 5 Part C paragraph and results sentence | Paragraph is word-for-word the supervisor's text (but see problem 1). Results sentence checked: p = 0.0399 (two_waves) and 0.083 (one_wave) match the CSV. d = mean(MINN) − mean(exact mean) from predictions.csv: 0.3157 → "0.32 °C" and 0.2523 → "0.25 °C", both correct. Only that one row has p < 0.05 among the `exact mean` rows. "All versions are not statistically different" appears nowhere except in the audit/check files that warn against it. |
| 6 README §8 list and DECISIONS P20 | PASS. The seven points match §5. The doer correctly wrote "Seven differences", where the supervisor's own text said "Six" but listed seven. P20 matches the supervisor text; only the "who" column wording differs. |
| 7 2024 RMSE beside all-days RMSE | PASS for the daily mean (summary keys "all days / 2024") plus the README §8 sentence. The values match the supervisor's N2 table: one_wave 1.031/1.177, 0.863/1.209, 1.890/2.070, 1.409/2.139; two_waves 0.994/1.140, 0.833/1.208, 1.571/1.733, 1.340/2.111. |
| 8 C9 correction; docs/03, docs/06, docs/09 heading | Done. C9 text is the supervisor's text. The docs/09 §3 heading is exactly the supervisor's text. docs/03 and docs/06 are corrected, but see problem 3. |
| 9 Items 5 and 6 a–g README additions | PASS. All present, word-for-word: §4 sentence; θ_1, θ_2; data-part wording; seeds; path steps; Part A last sentence; open questions Q3, Q10, Q12, Q13, Q14; quick-mode sentence. |
| 10 START_HERE line | PASS (§2 item 9). Its claim that "the S05–S08 steps stop" is true: all four have the guard. |

**Summary keys vs CSVs:** 36 keys per track, recomputed from the CSVs: **0 mismatches** on both tracks.
**Figures:** `partA_error_regression.png` (both tracks): the points are MINN − exact mean against the exact mean, and the line is from the `x = exact mean` row of Part C (one_wave λ = 0: 0.4711 − 0.0187x, which matches the plot). The axis labels say "exact mean". The title is "7 days ahead". `moments_band.png` was already using the exact moments, so it did not change. N1 is fixed.
**predictions.csv (both tracks):** 2184 rows = 1095 (1 d, target days 2022-01-02 … 2024-12-31) + 1089 (7 d, 2022-01-08 … 2024-12-31); 366 target days in 2024 for each horizon; no empty cells; no duplicate dates; 19 columns as specified. Recomputing all 16 Part C rows from it (5-decimal rounding) gives the same p-values, slopes and intercepts to 4 decimals. The exact-mean RMSE and the exact 95% band coverage recomputed from it match partA and partB.
**Rules:** no "[old method name]", no "guessed", no `nn` variable in the S07 step, the README, the changed docs or the S05–S08 code. The only matches are in rule lines and in the audit/check files. The copy of verifier 44 saved in `checks/` has the old name replaced by "the old method name" (lines 32 and 138); everything else is identical to 44. Supervisor 45 in `checks/` is identical. H2: nothing extra was added.
**Nothing else regressed in S07.** The README results block was filled from the current results.json.

## B. Problems found (numbered; rank in brackets)

1. **[Should fix, text only] README §3 Part C paragraph overstates Part B.** It says "For each version: RMSE against the real data, for all days and for target days in 2024". Part B has only an all-days RMSE (`RMSE of the mean vs data (C)` in partB_runs.csv); there is no 2024 RMSE for Part B. This came from the supervisor's exact text. Fix without a rerun: "RMSE against the real data (Part A: all days and target days in 2024; Part B: all days)". Do not change the code: that would rerun S07 (about 1.5 h).

2. **[Should fix, text only] The "against the real data" Part C rows (new, N3) are not reported in any text.** The summary and the results sentence show only `x = exact mean`. Against the real data, Part A λ = 1 at 7 days is also below 0.05 on **both** tracks: one_wave p = 0.0208, two_waves p = 0.0491. Every other real-data row has p > 0.29. The average shift above the real data is d = 0.369 °C (one_wave) and 0.317 °C (two_waves). Tracker R-D6 is "predicted vs actual", so add one sentence to README §8. Suggested: "Against the real data, the same version (Part A, λ = 1, 7 days) is also statistically different on both tracks (one_wave p = 0.0208, two_waves p = 0.0491; on average 0.37 and 0.32 °C above the data); all other versions have p > 0.29."

3. **[Should fix, text only] docs/03 line 107 now contradicts itself.** It still says "Paired p-values are tiny **only because** ~1095 days detect a 0.01 °C difference", and then "Correction … It is not a usable test". "Only because" is now false. In DECISIONS C9 an appended correction is acceptable (the supervisor asked to delete nothing there). docs/03 is an explanation page, so reword the old sentence, for example: "Paired p-values are tiny; the main reason is that this paired test is not usable (correction below)". Also add the supervisor's last clause, which docs/03 and docs/06 leave out: "a paired test would have to compare x with the MINN values themselves".

4. **[Optional, text only] docs/06 line 30 (glossary "Stochastic equations vs actual data")** still defines the stochastic equations as "Monte Carlo average". S07 now compares with the exact mean. Suggested addition: "(in S07: the exact mean, computed from the mean equation)".

5. **[Minor; accept and record, do not rerun] Summary keys differ from supervisor §2 step 6 in two ways.**
   (a) The 2024 RMSE and the 2024 band coverage are written as one text value "all days / 2024" instead of separate numeric keys. results.json now holds strings for these 9 keys per track. No other code reads these keys (grep), so this is harmless.
   (b) The per-λ Monte Carlo key `A, h d, lambda …: rel. error vs stochastic eqs, mean (%)` was dropped from the summary. The supervisor said to "keep the Monte Carlo key under its own name". The column is still in partA_runs.csv, so nothing is lost.
   Changing either one means a code edit and a 1.5 h rerun, so I recommend the supervisor accepts both as they are.

6. **[Optional, text only] Summary values are averages over the 5 runs, but nothing says so.** This matters most for "largest error vs exact mean (C)". It is the average of each run's largest error, not the largest error of the averaged prediction. Example: one_wave 7 d λ = 0 gives 3.092 in the summary, while the averaged prediction gives 3.045. Add to README §6 or §8: "Part A and B values in the table are averages over the 5 runs."

7. **[Note only; do not fix now] The step_code.py docstring, line 7,** still says "x = stochastic value". Any edit to step_code.py reruns S07, so leave it until the next real code change.

8. **[Should fix, text only] The guards in S05, S06 and S08 were added now.** The supervisor (§4, fix 10) had said to add them "the next time their code changes". Adding them now made S05, S06 and S08 rerun. I checked what this did, with the same input fingerprints:
   - S05 and S06: the guard-only rerun (run3, archives `…214337/214407` vs `…215250/215321` for S05, and `…214436/214559` vs `…215350/215502` for S06) gave **byte-identical** outputs. There was no effect on the results.
   - S08: the outputs differ (for example regression intercept up to 3496), with the same inputs. This comes from the separate S08 loss change made between 20:01 and 20:10 (`/tmp/s08_v2.py` → current file; DECISIONS P21). It does not come from the guard. That change belongs to the S08 workstream and needs its own verification.
   - The change logs of the S05, S06 and S08 READMEs (§9) do not mention the guard. Add one line to each, e.g. "2026-12-13: RESEARCH_QUICK guard in settings() (supervisor 45 §4); rerun, outputs unchanged" (for S08: "rerun together with the P21 loss change"). README edits rerun nothing.

9. **[Optional, text only] The new 2024 RMSE of the daily max and min (N2) is computed but not mentioned anywhere.** The supervisor said docs/09 found that the daily min improves in 2024. In S07 that holds only in part (5-run means, λ = 0 → λ = 1, 2024):
   - min: one_wave 1 d 1.302 → 1.231 and 7 d 2.177 → 1.999 (better); two_waves 1 d 1.291 → 1.269 (better), but 7 d 1.936 → 2.015 (worse).
   - max: one_wave 1.865 → 1.855 and 2.614 → 2.560 (slightly better); two_waves 1.825 → 1.855 and 2.330 → 2.601 (worse).
   One sentence in README §8 would stop anyone repeating the docs/09 claim unchecked.

10. **[Optional, text only] Large one_wave errors are not explained in the README.** For one_wave λ = 0 at 7 d, the largest error is 3.09 °C, while the 95th percentile is only 0.52 °C. The large errors all lie at 28–33 °C (the figure; verifier 44 item 3). Suggested README §8 sentence: "one_wave, 7 days, λ = 0: 95% of days are within 0.52 °C of the exact mean, but a few hot days (28–33 °C) are off by up to about 3 °C."

11. **[Must do before commit] Records not done yet.** Exactly what each needs:
    - **PROGRESS.md**:
      - Done: S07 MINN temperature for both tracks (run 13 Dec, 20:53 one_wave / 21:43 two_waves). Include the main results: Part A λ = 0 within 0.005 % (two_waves) / 0.032 % (one_wave) of the exact mean at 1 day; λ = 1 better on all days but worse on 2024 for the daily mean; Part B coverage; the single C8 exception.
      - Also record the guard and the S05/S06/S08 reruns of problem 8.
      - Next steps: remove S07 from "to do".
      - The S07 line in "Order of the work" (line 55/81) needs updating.
    - **docs/00_professor_requests_tracker.md**:
      - R-D2: temperature ✅ for both tracks (S07 Part A, λ = 0 and 1); Q10 (ε_d not B) still ⚠.
      - R-D3: temperature ✅ for both tracks (S07 Part B, Methods 1 and 2); mosquitoes stay S08.
      - R-D4: S07 trained by the model (λ = 0) for both tracks; Q13 still open.
      - R-D5: S07 README §3 writes where the equation and dW are used; still 🔄 (not shown to him).
      - R-D6: temperature networks redone in S07 for both tracks, against the exact mean **and** the real data. Record the exceptions: λ = 1 at 7 d, p = 0.0399 vs the exact mean (two_waves); 0.0208 / 0.0491 vs the data. Q14 still open.
    - **docs/00_progress_flowchart.md**:
      - box 4 node: "S07 for both tracks ✅";
      - table row 4: "Done for both tracks (S07)";
      - "Last updated" line.
    - **docs/07_project_timeline.md**: a 13 Dec entry for S07 done (both tracks), the verifier 44 / supervisor 45 fixes, and the rerun.
    - **research_steps/README.md line 29**: the S07 status still says "to build".
    - **FILE_INDEX.md**: has no S07 entry (add `figures/S07_minn_temperature/<track>/predictions.csv` etc. if FILE_INDEX lists step outputs).
    - **checks/**: round 1 is saved (`verifier_2026-12-13_round1.md`, `supervisor_2026-12-13_round1.md`). Still to add: this report as `verifier_2026-12-13_round2.md` and the supervisor round-2 report. Then update README §7 if needed.
    - **Notebook**: `notebooks/S07_minn_temperature/S07_minn_temperature.ipynb` was rebuilt at 22:01 from the current code (it contains the exact-mean code, predictions.csv and the guard; no error outputs; quick-mode summary shown). `build_step_notebooks.py` was still running (S05, S06, S08 notebooks) when I checked. After it finishes, run `python tools/verify_notebooks.py` and check that it passes for all step notebooks.
    - **Before push**: supervisor round 2 must confirm (H3). Do the old-name grep over the whole repo again after the records are written.

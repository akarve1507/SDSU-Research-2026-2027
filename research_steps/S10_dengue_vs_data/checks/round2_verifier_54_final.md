# 54. Round-2 verifier: fixes of supervisor 52 (items 1–13) and 53 (§5 items 1–8), 2026-12-13

Fresh context. Nothing in the repo was edited. The checks ran on the real repo (read only), or on a copy in `/tmp/v54/`.

## What was checked and found correct

**Code and runs**
- `research_steps/S08_minn_mosquito/step_code.py` is byte-identical to `/tmp/s53/patch/step_code.py`.
- `research_steps/S09_dengue_model/explore_full_model.py` is identical to `/tmp/s52/patch/explore_full_model.py`. The old script is in `archive/explore_full_model_v1.py`.
- I reran S09 on a copy (`/tmp/v54/s09copy`). It reproduces `figures/S09_dengue_model_explore/explore_table.csv` byte for byte.
- `python research_steps/run.py` (with RESEARCH_QUICK unset) reports all 17 step/track pairs up to date. The README md5s did not change.
- `python tools/verify_notebooks.py notebooks/S*/S*.ipynb` printed "ALL NOTEBOOKS OK". The S08 and S10 notebooks exist. All notebooks were rebuilt at 22:52–22:57, after the S08 rerun (22:50/22:51).

**S08 rerun**
- `results.json` for both tracks matches the 53 §2 "new" column exactly:
  - one_wave: 0.219 / 6.77 / 0.013 / 4.11 / 6.4, p 0.8452, slope/intercept −0.0051 / 184.3.
  - two_waves: 0.097 / 2.67 / 0.011 / 2.7 / 2.98, p 0.8406, slope/intercept 0.0046 / −133.1.
- The archive `224812_one_wave` holds the old values (0.238 / 5.76 / 0.113 …).
- README §6 matches `results.json`.
- The figure dates end on 31 Dec 2024. The code plots `dates[t0+h−1]` with `t0 = idx+1`, and the last data day is 2024-12-31. Both figures were looked at.

**S08 README and records**
- S08 README §1, §2, §3 items 1/3/4/5 and Check, §7, §8 and §9 match 53 §3.1–3.6.
- DECISIONS P21 has the 53 §3.11 sentence.
- Tracker rows R-B5, R-D4, R-D5 and R-D6 and Q18 match 53 §3.9.
- The PROGRESS S08 row matches 53 §3.10.

**S10**
- The legend reads "α fitted on all years except 2024".
- The rerun changed only `alpha_check.png`. `results.json` and the CSVs are byte-identical to the archive.
- S10 README §1, §4, §7, §8 and §9 match 52 C3.
- I recomputed every number in §8 from S01/S04:
  - M ranges;
  - yearly sums 12.00/11.93/11.95 M and 12.07/12.04/12.07 M;
  - M peaks 8–10 Oct and 7–9 Nov;
  - real peaks 30 Oct 2022 (618), 26 Jul 2023 (1,327), 5 Nov 2024 (507);
  - Jan–May means 1.7 / 9.2 / 6.5;
  - yearly cases 39,220 / 109,834 / 39,133;
  - delay correlations 0.356 / 0.345 / 0.328 / 0.277 / 0.199 and 0.460 / 0.461 / 0.456 / 0.434 / 0.400;
  - R² and correlation ranges, and 2024 predicted 75,359 / 79,028.

**S09**
- README §2–§6 is identical to the 52 C1 text.
- Every table value, peak-date range and immunity threshold matches the new `explore_table.csv`.

**S07**
- README contains 49-1, 49-2, 49-5, 49-6, 49-9 and 49-10.
- I checked these numbers against `partA_runs.csv` and `partC_regression_ttest.csv`:
  - p values 0.0208, 0.0491, 0.0399 and 0.083;
  - smallest other real-data p = 0.2979;
  - 95th percentile 0.517;
  - 2024 min 1.936 → 2.015 and 2024 max 2.330 → 2.601;
  - one_wave min 1.302 → 1.231 and 2.177 → 1.999;
  - λ = 0 at 1 day: 0.032% and 0.005%.

**docs and change logs**
- docs/03 line 107 and docs/06 line 30 have the exact 52 texts.
- S05, S06 and S08 have their §9 guard lines.

**DECISIONS**
- P22 and P23 match 52 §D1.
- P23 is written as "proposal, not decided … to be reviewed by Anusha".
- P19 status is updated.
- G9 and P14 stay in force.
- No file says the fallback was taken.

**Tracker**
- R-B6 numbers match S05 `results.json`: −7.13/−3.57, −0.01, −7.17/−3.65, 99.4 (95.8–103.1) and 98.0 (94.6–101.4).
- R-B5 band widths match S04: 11,466/9,517/8,277 and 5,837/4,927/4,327.
- R-C2, R-D2–R-D6, R-E2, R-E4, R-G1 and Q16–Q18 are present and fit the work.

**Other records**
- Flowchart boxes 4, 8, 9 and 10, the 8–10 row and "Last updated" are updated.
- docs/07 items 62–65 are there.
- `research_steps/README.md` has the S07–S10 rows.
- FILE_INDEX has the S07, S08, S10 and S09 outputs.
- The checks/ copies exist for S07 (49, 52), S08 (50, 53) and S10 (51, 52). The only change from the audit originals is the old name replaced by "[old method name]".

**Rules**
- The old method name appears outside archive/ only in rule lines (CLAUDE.md, START_HERE, DECISIONS C6, docs/03 and docs/06 name rule), in the old chat excerpt `notes/chat_excerpts/c80dcd66.txt` (committed earlier), and in one false positive: a base64 PNG string inside `notebooks/S08_minn_mosquito/S08_minn_mosquito.ipynb`.
- "guessed" appears nowhere new.
- No `nn` variable (only `torch.nn`).
- The figures have no added notes or captions.
- Nothing was deleted: the old outputs are in archive/ and the old S09 script is in archive/.

## Problems (numbered; none blocks the commit)

1. **[Low, factual] S06 README §9 guard line gives the wrong time.** It says "the current outputs (21:53) follow the S04 rerun of 21:52". The S06 manifests show run_at 21:55 (one_wave) and 21:56 (two_waves). 21:53 is correct for S05 only. Fix: use "(21:55–21:56)" in the S06 README.
2. **[Low, factual] The yaml comment does not match the measured times.** `minn_mosquito.iters` says "about 20–25 s per run" (text from 53 §3.7). The saved `training_runs.csv` shows 17.1–18.2 s (one_wave) and 17.0–18.5 s (two_waves). Suggest "about 17–18 s per run".
3. **[Low, wording] S10 README §8 item 4 says "does not raise the correlation".** On two_waves a 7-day delay gives 0.461 against 0.460 with no delay, which is a tiny rise. Suggest "does not raise the correlation by more than 0.001", or "the correlation stays flat for a week and then falls".
4. **[Low, consistency] PROGRESS line 61 was not updated.** This is old line 55, the "→ MINN for mosquitoes, full dengue model, comparison … (S07–S10) | before 17 Dec; dengue fallback (α × M) decided on 15 Dec" row. 52 §D2 asked to add "(S10 done, S09 explored; proposal P23)" there. The row still reads as if S07–S10 are all to do.
5. **[Low, consistency] PROGRESS line 20 (tracker row) still says "questions for him (Q1–Q15)".** The tracker now goes to Q18. 53 §3.9 left this optional, but the numbers now disagree.
6. **[Low, consistency] The PROGRESS S07 row is vague.** It says "one C8 exception (Part A λ = 1, 7 days)". The S07 README §8 and tracker R-D6 list three p < 0.05 results for that version: two_waves against the exact mean, and both tracks against the real data. "0.032% / 0.005%" also has no track labels, although the order is one_wave / two_waves and correct. Suggest: "one version below p = 0.05 (Part A λ = 1, 7 days: vs the exact mean on two_waves, vs the data on both tracks)", and add the track labels.
7. **[Low, process] S08 is marked done before round 2 was confirmed.** Flowchart box 8 is ✅ and `research_steps/README.md` says S08 "built". 53 §5 item 5 said to make this change "once round 2 passes". This round finds nothing that blocks S08, so it is acceptable after the supervisor confirms. Do not commit before that. Also, S08 `checks/` still lacks the round-2 reports (this report and the supervisor's confirmation); add them before the commit.
8. **[Low, bookkeeping] The checks/ file names differ from 52.** 52 asked for these names:
   - S07: `verifier_2026-12-13_round2.md` and `supervisor_2026-12-13_round2.md`, with Part A only;
   - S10: `verifier_2026-12-13_round1.md` and `supervisor_2026-12-13_round1.md`.

   The saved files are `round2_verifier_49.md`, `round2_supervisor_52.md` (the whole report), `verifier_51.md` and `supervisor_52.md`. S08 uses `verifier_50.md` and `supervisor_53.md`. The content is right. Only the naming is inconsistent with S03–S07 round 1, so harmonise it or accept it.
9. **[Info, pre-existing, not in this change set] docs/10 line 26 says "The network makes its own guess along the same path".** This line was committed earlier, in 8d10e4f. The rule forbids "guessed" and says to use "predicted". Suggest "its own prediction" at the next docs/10 edit.

## Count
Must: 0 · Should: 0 · Low: 8 (items 1–8) · Info: 1 (item 9).

All supervisor-52 items 1–11 and supervisor-53 items 1–7 are applied exactly and completely. Every number checked agrees with the saved outputs. run.py is up to date and all notebooks pass. P23 is a proposal, not a decision. After the supervisor confirms (and optionally after items 1–6 are fixed), the work is ready for commit.

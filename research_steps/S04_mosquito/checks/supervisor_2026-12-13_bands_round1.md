# 48 — Supervisor: verifier reports 46 (S03 + S04 round 2) and 47 (S05 + S06)

Supervisor, fresh context, 2026-12-13. Nothing in the repo was edited, committed or run. All tests ran on copies:
- `/tmp/s48/repo` is a copy of `research_steps/` and `src/` taken at 21:10, after the doer's fixes.
- `/tmp/s48/out` holds copies of the S01–S06 outputs. S03 and S04 were rerun there, for both tracks.
- `/tmp/s48/repo_p` and `/tmp/s48/outp` hold the patched S05 and S06, rerun for both tracks.
- Patches: `/tmp/audit/48_S05_patch.diff` and `/tmp/audit/48_S06_patch.diff`.

The run in progress (`/tmp/run3.log`) started at 20:11. At 21:20 it was still running S07 two_waves.

---

## Part A — the doer's code fixes since report 46 (tested)

### A1. S03 `one_plot.png` mimic (46 problem 1): fix CORRECT
- Line 158 now reads `for i_run in range(k)`. Nothing between line 113 (`j = argmin`) and line 165 assigns `j` again.
- I reran S03 in the copy for both tracks and recorded the y-data of every line labelled "mimic". All three mimic lines (data_band_90, data_band_95, one_plot) are:
  - one_wave: run 102 (RMSE 2.846; argmin = run 102);
  - two_waves: run 187 (RMSE 1.999; argmin = run 187).
- Compared with the saved outputs:
  - only `one_plot.png` changes;
  - every other PNG is pixel-identical;
  - bands.csv and monthly.csv are byte-identical;
  - results.json is equal.
  The verifier's prediction was right.
- I looked at the new one_plot.png (one_wave). The blue mimic line no longer has the Oct 2022 spike to about 37.5 °C.

### A2. S04 `adults_bands_95_90_85.png` (46 problem 2): fix CORRECT
- The old saved PNG confirms the verifier's finding. It has a full 95% fill under everything, labels that are one level off, and an extra legend entry, "inside the 85% band".
- The new code draws each shade once:
  - 95% = 2.5–5 and 95–97.5;
  - 90% = 5–7.5 and 92.5–95;
  - 85% = 7.5–92.5.
  The legend has three entries, and they match the shades. Viewed for both tracks.
- After rerunning S04 in the copy:
  - only that PNG changes;
  - runs.csv, daily_adults.csv and adult_bands.csv are byte-identical;
  - adults.png is pixel-identical;
  - results.json is equal.

### A3. S04 README §3 band definition (46 problem 6): CORRECT, but incomplete
- The percentiles are right.
- Missing: what the shades in the figure mean (see S04-b below).
- Missing: a change-log line for the round-2 fixes.

### A4. NEW, must know: the run in progress is NOT the final run (report 47 problem 8 is wrong here)
- The run started at 20:11. It marked S03 and S04 "up to date" using the code from before the fixes. The S03 and S04 `step_code.py` were then edited at 20:21.
- So when this run ends:
  - S03 and S04 still have the old figures (the wrong one_plot.png and the wrong ring figure);
  - S05, S06 and S08 from this run are labelled with the old S04 fingerprint.
- **One more `python research_steps/run.py` is needed after this run.** It reruns:
  - S03 and S04 (new code);
  - S05, S06, S08 and S10, because S04's fingerprint changes.
  This takes a few minutes: S05 about 30 s, S06 about 85 s and S08 about 40 s per track.
- S07 will not rerun. I recomputed its fingerprint now: one_wave `c28ed46042f7d70f` equals its manifest. The non-ORDER part of run.py is unchanged: S01's fingerprint `3e76095f5d2645ba` equals its manifest.
- Then run `run.py` a third time. It must print "up to date" for every step and track before anything is committed.
- Commit only that state, not the outputs of the 20:11 run.

---

## Part B — report 46 (S03 + S04), item by item

| # | Verifier claim | Supervisor finding | Rank |
|---|---|---|---|
| 1 | one_plot draws run 5 | **Real.** Code fixed (A1); the rerun (A4) is still needed | must fix (rerun) |
| 2 | S04 ring legend is one level off | **Real** (old PNG viewed). Code fixed (A2) | must fix (rerun) |
| 3 | S03 and S04 notebooks are stale (18:06) | **Real** (notebook files are 18:06; the code is 20:21). S05 and S06 notebooks do not exist | must fix (records pass) |
| 4 | S04 adult bands not recorded (tracker R-B5, PROGRESS, flowchart, docs/07, P19) | **Real** (R-B5 still says "S04 has the 95% band only") | must fix (records pass) |
| 5 | PROGRESS only partly updated (row 14 stale, "S03 extras" still to do) | **Real** (PROGRESS lines 14 and 80 checked) | must fix (records pass) |
| 6 | S04 README §3 band definition missing | Fixed (A3); the shade meaning is still missing | should fix |
| 7 | FILE_INDEX handwritten pages entry lists no sizes | Real, cosmetic | optional |
| 8 | two_waves data_band_90 y-ticks have decimals | Real, cosmetic | optional |
| 9 | day–night plot half-day offset (< 0.05 °C); `day_night_plot_days` has no comment | Real. My bound: ε̄_m·ω·0.5 ≈ 0.04 °C. Info only | optional |

**The verifier missed these (S03/S04):**
- **S04-a (must, process):** the run in progress is not final (A4).
- **S04-b (should).** The ring figure is correct, but a reader can misread it: the "95% band" swatch is only the outer ring. Add this sentence to the S04 README §3 (and the same one to S03 §3): "In the band figure each shade is drawn once: the palest shade is the part of the 95% band outside the 90% band, the middle shade the part of the 90% band outside the 85% band, and the darkest shade the 85% band; the whole 95% band is all three shades together."
- **S04-c (should).** In one_wave, the smooth run lies **above** the 95% band of the random runs on 9.7% of days. It lies above the 90% band on 18.0% of days and above the 85% band on 24.6%. In two_waves the figures are 0.0%, 0.6% and 9.5%. It is never below any band. This is correct (randomness lowers M by about 7%), but the professor will see it. Add to S04 README §8: "In one_wave the smooth run lies above the 95% band of the random runs on 9.7% of days (two_waves 0.0%), because the random temperature lowers the adults by about 7% (S05)." Values recomputed from daily_adults.csv in the S04 rerun of the copy.
- **S04-d (should).** S04 README §9 needs a line: "2026-12-13: band figure redrawn as rings, one label per shade (verifier round 2)." S03 README §9 needs a line: "2026-12-13: one_plot.png now draws the mimic run (the sample-path loop no longer overwrote its number) (verifier round 2)." The S04 change-log lines are also out of order: the bands line sits above the round-1 line. Put the lines in date and round order.
- **S04-e (optional).** The S04 `simulate()` docstring calls `random_T` "random seasonal part". For two_waves it is the OU part X of the daily mean (see S05 item 3). Suggested wording: "random_T: random part of the daily mean temperature (one_wave: A_temp of Eq. 12; two_waves: X)". The docstring sits in the S04 file, so changing it changes S04's fingerprint. Do it in the same edit as the rerun in A4, or skip it.

---

## Part C — report 47 (S05 + S06), item by item

I reran S05 and S06 for both tracks, current code and patched code. All numbers are identical to `figures/`.

| # | Verifier claim | Supervisor re-derivation | Rank |
|---|---|---|---|
| 1 | The "share" (99.4 / 98.0) is a ratio of two independent Monte Carlo estimates, about ±3.5 pp; tracker says 99.9% | **Real.** Per-seed CI half-widths are 0.30–0.34 (one_wave) and 0.15–0.16 (two_waves). Delta method on the mean of 3 seeds gives **99.4 (95% interval 95.8 to 103.1)** and **98.0 (94.6 to 101.4)**. The verifier's "±3.5 for both" is slightly low for one_wave (±3.7). The same 99.9% also appears in **docs/04 line 80**, which the verifier did not list | should fix (before showing the professor) |
| 2 | Rounding differences vs docs/04 and docs/12 | **Real, explained.** I reproduced it: S04 `simulate` with the `src/mosquito_combined_model.py` 6-decimal values gives 32,761.51 → 32,762 (docs/04). docs/12's −22.76 vs −22.77, 70,516 vs 70,515 and 176,289 vs 176,288 come from the same cause | should fix (one note in docs/12 and docs/04) |
| 3 | two_waves "seasonal part only" is really the OU part X (1/r = 4.2 days), not seasonal | **Real** (r = 0.2376/day from S02) | should fix |
| 4 | one_wave σ_m = 0 still has a +0.19% offset | **Real.** Recomputed: 35,325.02 vs 35,257.70 = +0.191%, largest daily T difference 0.528 °C | should fix (one README line) |
| 5 | Smooth line hidden under "mosquito events only" | **Real** (two_waves PNG viewed) | should fix (patch tested) |
| 6 | S06 figure has no C or dt panel | Real; acceptable | optional |
| 7 | Notebooks, checks/ and records not done | **Real** (S05/S06 notebooks missing, checks/ folders empty, R-B6/R-C2/R-G1 stale) | must fix (records pass) |
| 8 | Stale fingerprints; "commit from the run in progress" | The staleness is real, but the **advice is wrong**: the run in progress is not final (A4) | must fix (A4) |
| 9a | READMEs say "S04 (its code and outputs)" | Real: the outputs are not read; only S04's fingerprint enters | should fix |
| 9b | S05 §3 does not define the summary items | Real | should fix |
| 9c | S06 §3 hard-codes 200 / √200 | Real but harmless. Also missing: "random runs" = **all** randomness on (temperature and mosquito events), as docs/12 line 3 says | should fix (wording) |
| 9d, 9e | Extra reproduction notes | Real, useful | optional |
| 10 | Quick-mode manifest edge case | Real, only in a temp folder | optional |
| 11 | S06 summary assumes ascending factors | Real (patch sorts) | optional (in patch) |
| 12 | S05 "−6.5" loses its trailing zero | Real (patch formats to 2 decimals) | optional (in patch) |

The verifier's "Not problems" section is correct:
- P19 order: run.py ORDER puts S07 before S05.
- T_m, r_m/r and r_d are not swept: optional.

**The verifier missed these (S05/S06):**
- **S06-a (should, professor request).** The 10 Dec §7 note says "change the temperature parameters … and show **how much the mosquito population changes**". S06 reports only random vs smooth at each setting, so the wave-size panel looks flat. But the population itself changes a lot. Mean adults of the random runs vs the fitted setting:
  - one_wave: ε̄_m ×0.5 / ×1.5 = **+9.14% / −13.09%**; ε̄_d ×0.5 / ×1.5 = +6.72% / −10.25%; σ_m ×0 / ×2 = +7.00% / −16.82%.
  - two_waves: ε_1 ×0.5 / ×1.5 = +8.85% / −12.39%.
  The numbers are already in experiments.csv. The patch adds two columns and one summary line per parameter, and no old number changes. Add tracker question Q16: "10 Dec §7: does he want the random-vs-smooth change (S06 figure), the change in mean adults vs the fitted values, or both?"
- **S05-a (optional).** The parts do not add up:
  - one_wave: daily mean part only (−6.50) + day-night only (−0.84) = −7.34, but temperature only = −7.13;
  - two_waves: −3.67 vs −3.57.
  So there is no exact share for each part. One line in README §8: "The two temperature parts do not add up exactly (−6.50 − 0.84 = −7.34 vs −7.13 together; two_waves −3.67 vs −3.57), because the rates are nonlinear; so we give the change for each case, not a share for each part."
- **S05-b (info, no fix).** "Day-night size only" seeds 1 and 2 are almost equal, and seed 3 is about 0.07 pp different. The same pattern shows in both tracks. This is expected: that case uses only ε_d random numbers, and ε_d has the same parameters in both tracks, so the two tracks see the same draws. It is not an independent coincidence.

---

## Part D — tested patches for S05 and S06 (numbers unchanged)

Files: `/tmp/audit/48_S05_patch.diff` and `/tmp/audit/48_S06_patch.diff`. I applied them in `/tmp/s48/repo_p` and ran both tracks:
- noise_split.csv: every number is identical; only the case name changes.
- experiments.csv: every old column is identical; two columns are added.

S05 patch:
- case `seasonal part only` renamed to `daily mean temperature only`;
- share given with its 95% interval (output: `99.4 (95% interval 95.8 to 103.1)` and `98.0 (94.6 to 101.4)`);
- 2-decimal strings;
- smooth line dashed and drawn on top (PNG checked: visible).

S06 patch:
- columns `smooth mean adults vs fitted (%)` and `random mean adults vs fitted (%)`;
- one summary line per parameter, for example `ε̄m, seasonal wave size: mean adults (random runs) at × 0.5 / × 1.5, vs fitted values (%) | +9.14 / -13.09`;
- factors sorted, and keys printed as `× 0 / × 2`.

README text to go with the patches:
- **S05 §3**, replace the "seasonal part" bullet with: "daily mean part: one_wave A_temp (the random size of the seasonal wave, docs/02 Eq. 12); two_waves X (the random part of the daily mean, exact OU step; it lasts about 1/r ≈ 4 days)". Rename the case in the "Cases:" line the same way.
- **S05 §3**, add: "Summary: 'mean of seeds' = plain mean of the three per-seed changes. 'Share' = 100 × (temperature only) / (everything random). The two cases use different random numbers, so the share has a 95% interval (delta method, from each seed's CI); it can be above 100%."
- **S05 and S06 §4:** "S02 (params_all_years); S04's code (`simulate`). S04's output files are not read, but S04's fingerprint is an input, so this step reruns when S04 changes."
- **S06 §3:** "random runs = everything random, as in S04 (random temperature and random mosquito events); `mosquito.runs` runs, seed = first of `mosquito.seeds`; 95% CI = mean of the per-run changes ± 1.96 × SD / √runs. Also reported: mean adults of the random runs at each setting vs the fitted setting."
- **S06 §8**, add:
  - "one_wave σ_m × 0 still keeps Eq. 12 (with the |sin| ≥ 0.1 limit): its temperature differs from the smooth curve by up to 0.53 °C and gives +0.19% adults, so σ_m × 0 (−0.65%) is not the same as S05 'day-night size only' (−0.84%)."
  - "docs/12 used the 6-decimal values of src/; S06 uses the full S02 values, so three docs/12 numbers differ in the last digit (σ_m × 2: −22.76 → −22.77; C = 20,000 smooth 70,516 → 70,515; C = 50,000 smooth 176,289 → 176,288)."
  - "two_waves: the σ_d sweep equals notebook 11C (≤ 6e-6 pp); the ε̄_d sweep is new."
- **S05 §8**, add: "With the same seeds, the earlier one-seed cases are reproduced: 32,764 / 35,257 / 32,761 (docs/04: 32,762, rounding of the src/ values)."

---

## Part E — what each record needs (for the doer's final records pass)

**S03**
- PROGRESS:
  - add a Done row: "S03 extras: day–night plot, share covered and days wholly inside (mean of 20 seeds), mimic = smallest-RMSE run (one_wave run 102, two_waves run 187), rings, one_plot fixed";
  - mark row 14 "to rebuild in S03" as done;
  - remove "S03 extras" from Next steps item 3;
  - add a meeting-log or work-log line.
- docs/07 item 61: add the round-1 and round-2 fixes.
- checks/: copy 42, 43, 46 and 48 as verifier/supervisor round-1 and round-2 files.
- Notebook rebuilt after the final run.
- Flowchart box 1 is already updated.
- Commit `notes/handwritten_anusha/` (untracked).

**S04**
- Tracker R-B5, new text: "simulation: S04 ✅ both. Bands: S04 ✅ both, 95/90/85% bands of the adults (`adult_bands.csv`, `adults_bands_95_90_85.png`; mean widths one_wave 11,466 / 9,517 / 8,277, two_waves 5,837 / 4,927 / 4,327 adults). Old mosquito network: …(unchanged)… Tables, regression, t-test, hidden layers: redo with the new network (S08)". Status stays 🔄.
- Flowchart:
  - box 5 and table row 5: add "95/90/85% bands of the adults".
  - box 5 can become ✅ only if S08 is counted as box 8 (it is), so: box 5 ✅.
- PROGRESS row 13: add the bands.
- docs/07: new item.
- DECISIONS P19: mark the "S04 mosquito bands" task done, or note it in the log.
- checks/: 46 and 48.
- README items S04-b, c, d.
- Notebook rebuilt.

**S05**
- Tracker R-B6: "✅ both | S05, both tracks (3 seeds × 200 runs): change in mean adults vs smooth — temperature only −7.13% / −3.57%, mosquito events only −0.01% / −0.01% (CI includes 0), everything random −7.17% / −3.65% (one_wave / two_waves); temperature randomness explains about all of the drop (99.4%, 95% interval 95.8–103.1; two_waves 98.0%, 94.6–101.4). Earlier: docs/04, notebook 06 (one_wave, one seed per case)."
- docs/04 line 80: keep the old text and add "S05 (3 seeds, both tracks): 99.4% and 98.0%, both within Monte Carlo noise of 100%."
- Flowchart: box 6 and row 6.
- PROGRESS: Done row, line 54 and Next-steps item 1.
- R-G1 (3): S05 ✅.
- docs/07: new item.
- checks/: 47 and 48.
- Notebook `notebooks/S05_noise_split/` (quick run).
- DECISIONS: new **P22**, "S05 and S06 (full-precision S02 values, both tracks) replace the docs/04 noise split and the docs/12 tables for the proposal; the 'share' is given with its 95% interval; the case that switches only A_temp / X is called 'daily mean temperature only'."

**S06**
- Tracker R-C2: "✅ both | S06, both tracks: noise sizes × 0–2, wave sizes × 0.5–1.5, C 10,000–50,000, time step 1 h / 30 min; one_wave equals docs/12 up to rounding of the src/ values; two_waves equals notebook 11C; new: two_waves ε̄_d sweep and mean adults vs the fitted values."
- Tracker: add Q16 (S06-a).
- R-G1 (3): S06 ✅.
- docs/12: one-line note pointing to S06 and the three rounding differences.
- Flowchart:
  - box 6 → "6. Paper 1 experiments ✅<br/>S05–S06 for both tracks";
  - row 6 → "S05 noise split and S06 experiments for both tracks" | research_steps/S05, S06.
- PROGRESS and docs/07: as for S05.
- checks/: 47 and 48.
- Notebook `notebooks/S06_experiments/` (quick run).

**All:**
- After the final run:
  - `python tools/build_step_notebooks.py`;
  - `python tools/verify_notebooks.py`;
  - search for the old method name and "guessed".
- The README result tables are refilled automatically; check that the fingerprints in them equal the manifests.

---

## Ordered fix list

1. **Must.** Wait for the run in progress to end. Then apply the S05 and S06 patches (`/tmp/audit/48_S05_patch.diff`, `48_S06_patch.diff`) and, if wanted, the S04 docstring (S04-e), **before** the next run.
2. **Must.** Run `python research_steps/run.py` again. It reruns S03, S04, S05, S06, S08 and S10. Then run it once more and confirm that every step is "up to date". Check:
   - `one_plot.png` (mimic run 102 / 187);
   - `adults_bands_95_90_85.png` (3 shades, 3 labels);
   - `noise_split.png` (dashed smooth line visible).
   Do not commit outputs from the 20:11 run.
3. **Should.** README texts:
   - S05: §3 case naming, summary definitions, share interval; §4; §8 notes;
   - S06: §3, §4, §8 notes (σ_m × 0 offset, rounding, 11C);
   - S04: §3 shade sentence, §8 smooth-above-band note, §9 lines;
   - S03: §3 shade sentence, §9 line.
4. **Should.** docs/04 line 80 and docs/12: one-line pointers to S05/S06 (share with interval; three rounding differences).
5. **Must (records pass).**
   - Tracker: R-B5, R-B6, R-C2, R-G1; Q16.
   - Flowchart: boxes and rows 5 and 6.
   - PROGRESS: Done rows, row 14, lines 54/78/80, log.
   - docs/07: items.
   - DECISIONS: P22, and P19 marked done.
6. **Must (records pass).** Copy the reports into checks/:
   - S03: 42, 43, 46, 48;
   - S04: 46, 48;
   - S05 and S06: 47, 48.
7. **Must.** Run `python tools/build_step_notebooks.py` (creates the S05/S06 notebooks, rebuilds S03/S04), then `python tools/verify_notebooks.py`, then the rule searches. Add `notes/handwritten_anusha/` to the commit.
8. **Optional.**
   - FILE_INDEX sizes for the handwritten pages;
   - two_waves data_band_90 integer y-ticks;
   - `day_night_plot_days` comment in tracks.yaml;
   - S06 C/dt panel;
   - S05 non-additivity line (S05-a).
9. Supervisor re-check of items 1–7 before the push.

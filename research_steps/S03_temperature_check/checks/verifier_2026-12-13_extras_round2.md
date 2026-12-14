# Verifier round 2: S03 fixes (step 1) and S04 adult bands (step 3)

Date: 2026-12-13. Fresh context. No repo files edited. The S01–S04 check run was done in a copy (`/tmp/v46/repo`, ORDER cut to S01–S04). S03 was rerun by importing the step code into `/tmp/v46` (`s.py`, `r.py`).

## What was checked and found correct

- **Fix 1 (patch).** Every hunk of `/tmp/audit/43_S03_patch.diff` is in `research_steps/S03_temperature_check/step_code.py`. The working copy also has the optional "mean of the 200 runs" line on sample_paths.
- **Outputs are current.** `run.py` in the copy says "up to date" for S01–S04, both tracks (S03 `d6b129becce6e8b2` / `d2fc1ecc368bcb6c`; S04 `5011d25f6bed2096` / `014234e2fe6c2946`; same as the READMEs). Rerunning S03 gives:
  - every PNG pixel-identical (max difference 0);
  - bands.csv and monthly.csv byte-identical;
  - the results.json summary and the bands list identical.
- **S03 numbers.** Share covered is 92.54 / 89.26 (one_wave) and 91.79 / 89.28 (two_waves). Days wholly inside is 65.09 / 56.5 and 45.0 / 37.93. Mimic is run 102 (RMSE 2.846) for one_wave and run 187 (RMSE 1.999) for two_waves. I recomputed all of these independently and they match.
  - The docs/02 seed range 92.01–93.01% is correct (my recomputation: 92.01–93.01). For two_waves the range is 91.42–92.15.
  - No day has a zero-width data band, so there is no division by zero.
- **Old S03 summary keys.** All 8 one_wave keys and all 11 two_waves keys are unchanged compared with git HEAD. band.png and monthly.csv are not in `git diff`, so they are unchanged.
- **Fix 2 (tracks.yaml).** `day_night_plot_start: '2023-05-01'` and `day_night_plot_days: 14` were added, and the `band_runs` comment was changed.
- **Fix 3 (S03 README).**
  - §3 text is as specified. "16–30 values" is correct: `min_periods = 16`, so the first and last 15 days use a cut window.
  - §4 and §5 are updated, and the §8 note and §9 log are added.
- **Fix 4 (docs/02 §5).** The note was added with the correct numbers.
- **Fix 5 (tracker).** R-A5, R-A7 and R-A8 are reworded as specified, and Q7 was added.
- **Fix 6 (DECISIONS).** P17 has the mimic rule, the page 10 box and the "share covered" definition. The p10 citation matches the page: "stoch → mimic → real data", and the box reads "actual data band plot: 95% band, stochastic, deterministic".
- **Fix 7 (records).**
  - FILE_INDEX.md and notes/README.md list `notes/handwritten_anusha/`. The folder has 12 pages, but it is untracked: it must be added in the commit.
  - Flowchart box 1 and table row 1 now mention the day–night plot.
- **day_night.png (both tracks).**
  - The model peak falls at 15:00 and the trough at 03:00 (φ_d = 0.625), lined up with the real max/min markers at 15:00 and 03:00.
  - Axes, labels and legend are correct, and the 14 days run from 1 to 15 May 2023.
- **Other PNGs.**
  - bands_95_90_85 (rings) has a legend that matches the shades.
  - The data_band_90 and data_band_95 plots draw the true mimic (runs 102 and 187, checked from the line data).
- **S04.**
  - runs.csv and adults.png are unchanged compared with HEAD.
  - The six old daily_adults.csv columns are identical to HEAD. Four columns were added (5, 95, 7.5 and 92.5%), and on every day the percentiles are ordered 2.5 ≤ 5 ≤ 7.5 ≤ median ≤ 92.5 ≤ 95 ≤ 97.5.
  - All old summary keys and `runs` are unchanged.
  - Band widths recomputed from daily_adults.csv match adult_bands.csv and the summary exactly. one_wave: 11,465.92 / 9,517.00 / 8,277.10. two_waves: 5,836.69 / 4,927.30 / 4,326.72. The lowest and highest band edges also match.
- **Rules.**
  - "the old method name": not found in any changed file (only in the rule lines).
  - "guessed": appears only in checks/ reports that quote the rule.
  - No `nn` variable in S03 or S04 code or notebooks.

## Problems (numbered, most serious first)

1. **[Major, bug] one_plot.png does not show the mimic run.**
   - In `bands_and_paths()`, section 3 (sample paths) reuses the name `j` as its loop variable: `for j in range(k): ax.plot(dates, sim1[:, j], ...)`. This overwrites the mimic index. Section 4 then draws `sim1[:, j]` with j = 4, i.e. **random run 5**.
   - one_plot.png labels this line "Random run closest to the data ("mimic")". Checked from the plotted line data, it is run 5 in both tracks:
     - one_wave: RMSE 3.233 vs the mimic's 2.846;
     - two_waves: RMSE 2.277 vs 1.999.
   - The PNGs show it too: the one_wave one_plot line has the Oct 2022 spike to about 37.5 °C seen on "Random run 5" in sample_paths.png, which the data-band plots' mimic does not have.
   - The data-band plots are correct because they are drawn before section 3.
   - The README §3, tracker R-A7 and DECISIONS P17 claims about one_plot are therefore false for the saved figure.
   - Fix: rename the loop variable (e.g. `for i in range(k)`), then rerun S03. The numbers and results.json summary will not change; only one_plot.png and the fingerprint will.
   - The supervisor's patch did not touch section 3, so the patch test in /tmp did not catch this.

2. **[Major] S04 `adults_bands_95_90_85.png`: the legend does not match the shading. The rings are drawn on top of a full 95% fill and are labelled one level off.**
   - The code first fills the whole 2.5–97.5 band (alpha 0.18, labelled "95% band"). It then fills 2.5–5 / 95–97.5 labelled "90% band", then 5–7.5 / 92.5–95 labelled "85% band", then 7.5–92.5 labelled "inside the 85% band".
   - So the outermost ring (part of the 95% band outside the 90% band) is labelled "90% band", and the ring between 90 and 85 is labelled "85% band".
   - Every region is double-covered, so no part of the plot has the pale "95% band" legend shade.
   - Both tracks are affected (confirmed by eye).
   - Fix: draw it like S03's rings, where each shade is drawn once and labelled with its own level: 95% ring = 2.5–5 and 95–97.5; 90% ring = 5–7.5 and 92.5–95; 85% band = 7.5–92.5. Drop the extra "inside the 85% band" entry, or make it the 85% label.

3. **[Major, process] The S03 and S04 step notebooks are stale.**
   - `notebooks/S03_temperature_check/S03_temperature_check.ipynb` and `notebooks/S04_mosquito/S04_mosquito.ipynb` were built at 18:06. The fixes are from 18:27.
   - Their `%%writefile` copies of `S03/step_code.py`, `S04/step_code.py` and `tracks.yaml` differ from the repo files: the S03 copy has no day_night, mimic or share-covered code, and the S04 copy has no adult bands.
   - Fix 2's `python tools/build_step_notebooks.py` and `python tools/verify_notebooks.py` have not been run since. Do this after fixing problems 1–2, once the S07 run has finished.

4. **[Medium] The S04 adult bands are not recorded anywhere outside the S04 README.**
   - Tracker R-B5 still says "Bands: S04 has the 95% band only … add 90% and 85% to S04".
   - PROGRESS.md, docs/07 and the flowchart (box 5 and table row 5) do not mention the S04 95/90/85% bands.
   - DECISIONS P19 lists "S04 mosquito bands" as a task, but nothing marks it done.

5. **[Medium] PROGRESS.md is only partly updated (fix 7).**
   - Only a meeting-log row was added.
   - The "Done" table has no row for the S03 extras. Row 14 still says "Found: the docs/02 §5 bands … have no code in the repo; to rebuild in S03", which is now stale.
   - "Next steps" item 3 still lists "S03 extras" as to do.
   - The new log row and docs/07 item 61 do not mention the round-1 fixes: day–night plot, share covered / days wholly inside, mimic by smallest RMSE.

6. **[Minor] The S04 README §3 does not say how the new bands are made.**
   - The bands are percentiles 2.5–97.5, 5–95 and 7.5–92.5 of the 200 random runs of seed 1. This is stated only in the outputs line and in adult_bands.csv.
   - The S03 README states it for temperature, so S04 should too, for the same level of explanation.

7. **[Minor] FILE_INDEX.md entry for `notes/handwritten_anusha/`.** It gives a range ("p01 … p12") with no sizes. Every other entry lists each file with its size, as the file header says.

8. **[Minor / optional, not done] two_waves `data_band_90.png` y-ticks still have decimals** (17.5, 20.0, …). This was optional fix 8, cosmetic.

9. **[Info] day_night_plot timing.**
   - The daily values S[i] = smooth_curve(t = i) and sim1[i] are placed at day i + 0.5, half a day later than the time used in S, when they are joined to hourly values. The effect is below 0.05 °C. No change is needed, but the README could say "joined linearly between day centres" (the docstring already says so).
   - `day_night_plot_days: 14` has no comment in tracks.yaml, unlike the other settings (cosmetic).

## Summary

S03 fixes 2–8 are applied correctly. All S03 numbers, the old keys and the S04 numbers are confirmed. Two figure bugs must be fixed before commit:
- one_plot.png draws run 5 as the "mimic" (problem 1);
- the S04 band legend is offset by one level (problem 2).

After those, rerun S03 and S04 (once S07 has finished), rebuild and verify the notebooks (problem 3), and update the records (problems 4–5).

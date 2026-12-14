# Supervisor report 43: S03 extras (checks verifier report 42)

I checked this on a copy (/tmp/sup43). I did not edit anything in the repo and did not run run.py.
- Independent check script: /tmp/audit/s43_check.py
- Day-night prototype: /tmp/audit/s43_daynight_proto.py
- Full proposed patch, tested end to end on the copy: /tmp/audit/43_S03_patch.diff
- Test of the patch: /tmp/audit/s43_test_patch.py
- Patched outputs: /tmp/sup43/out_patch/<track>/

## A. Checking the verifier's "what passed" section

I confirmed all of it.
- The old S03 summary keys are identical to HEAD in both tracks: 8 of 8 keys in one_wave and 11 of 11 in two_waves. monthly.csv and band.png are unchanged.
- The data band from `data_band()` equals my own explicit loop with `np.percentile` and truncated edge windows.
  - Widths: 5.0888 (95%) and 4.5475 (90%).
  - Interior-only widths: 5.126 and 4.583.
  - `min_periods=16` gives windows of 16 days at the two ends, so there are 0 NaNs. That means `ok` does nothing, as the verifier said.
- The rule checks pass. Page 11 of Anusha's notes does have a partly written old abbreviation. It is crossed through, with an arrow to "MINN prediction". No action is needed.

## B. Item by item

### 1. Overlap definition (verifier: MAJOR) — real; the verifier was right but used only one seed
- docs/02 §5 says 92.78%. The handout (l.283) and paper v18 (l.1910) say "covers on average 92.8% of the observed band".
- No code for this number exists anywhere in the repo or in its git history. I grepped every commit for overlap, data band and rolling code. Only the S03 step box and notebooks 09/10/11 have such code, and none of them computes this number.
- I re-derived the candidate definitions over all 20 seeds, not just seed 1 (one_wave, 95%):

| Definition | Seed 1 | Mean of 20 seeds | SD | Range over seeds |
|---|---|---|---|---|
| Mean over days of (overlap length ÷ data-band width) | 93.01 | **92.54** | 0.25 | 92.01–93.01 |
| Overlap area ÷ data-band area | 92.01 | 91.36 | 0.28 | 90.76–92.01 |
| Whole data band inside (S03's current number) | 65.60 | 65.09 | 1.21 | 62.32–67.15 |
| Centre of the data band inside | 97.54 | 97.27 | 0.32 | 96.72–97.72 |

- Only the "mean over days of overlap ÷ data-band width" definition contains 92.78 in its seed range. The area definition never goes above 92.01, so it is ruled out. "Covers on average" in the paper also matches this definition.
- The definition is therefore confirmed. 92.78 against 92.54 is just seed noise (about 1 SD).
- What the verifier missed: seed 1 happens to be the **highest** of the 20 seeds (93.01). Reporting seed 1 would be unrepresentative. Report the mean of the 20 seeds, as the coverage numbers already do.
- New values from the patched code, mean of 20 seeds:
  - one_wave: 92.54 (95%), 89.26 (90%)
  - two_waves: 91.79 (95%), 89.28 (90%)
- Ranking: **must fix**. S03 currently prints a number (65.6) under a name that sounds like docs/02's 92.78, and nothing explains the difference.

### 2. Tracker R-A5 says the docs/02 §5 numbers are "replaced" — real
- docs/02 §5 (l.65) says "older single-run numbers, kept as the record". The tracker contradicts it.
- **Must fix** (it is a false record). The text fix is in fix list item 5.

### 3. Day–night (hourly) plot missing from the step boxes — real; more important than the verifier said
- The professor's drawing has three parts:
  - Panel 1 is a band with "90%" circled.
  - Panel 2 is a zoomed T(t) with "B(t)" labelled.
  - Panel 3 is a seasonal curve with the day–night zig-zag on it.
- DECISIONS A10 exists because "Prof had said the day–night graph was too close to the average". So he expects to see this graph again.
- S04 does simulate ε_d hourly for both tracks, so the *model* fix in R-A8 is in the step boxes. The *graph* is not: only the old one_wave `figures/temperature/fig_diurnal.png` exists, and no code in the repo makes it. "✅ both" on R-A8 is therefore overstated.
- **Should fix** before 17 Dec. I prototyped and tested `day_night_plot()` (in the patch). It shows 14 days from 1 May 2023:
  - one random run, hourly: daily part = random run 1, joined linearly between day centres, plus B = ε_d sin 2π(t+φ_d) with ε_d stepped hourly (A10)
  - the smooth model, hourly
  - the real daily max (at 15:00) and min (at 03:00) as markers, since there is no hourly data (eps_d_obs = (max−min)/2)
- Both PNGs look right: about 7.7 °C swing for the smooth model, and the peaks are at 15:00.

### 4. "mimic" / "stochastic" folded together; Q7 should stay open — partly wrong
- Anusha's page 10 says "stoch → mimic → real data". So the stochastic run *is* what mimics the data, and treating them as one run is her reading, not an error.
- Q7 was answered by Anusha (P17). Re-opening it is optional. At most, add one line to the list of things to confirm with the professor.
- What the verifier missed: page 10's box reads "actual data band plot: 95% band, stochastic, deterministic". The data-band plots have the band and the deterministic curve but **no stochastic run**. The direct fix is to add the mimic run to `data_band_90/95.png`. That is better than the verifier's idea of adding the data band to one_plot.
- **Should fix**.

### 5. "mimic" run not chosen to look like the data — real, and worse than the verifier said
- The code uses `sim1[:, 0]`. I ranked all 200 seed-1 runs by RMSE to the real daily mean:
  - one_wave: run 1 has RMSE 3.81 °C and ranks **181st of 200**. 180 runs are closer to the data; the median is 3.47 and the best is run 102 at 2.85.
  - two_waves: run 1 ranks 56th (2.24 °C against a best of 2.00).
- In one_plot.png (one_wave), run 1 drops to about 17 °C in Apr 2023 and about 18 °C in Oct–Dec 2024. It visibly does *not* look like the data, which contradicts P17.
- **Must fix**. Choose by a stated rule: the run with the smallest RMSE to the real daily mean. That is run 102 (one_wave, 2.846 °C) and run 187 (two_waves, 1.999 °C). Label it honestly: "Random run closest to the data ("mimic")".

### 6. Data-band edges not described — real, minor
- **Should fix** (text only, plus deleting the dead `ok` line; the patch does this).

### 7. Data band and model band measure different things — real (also noted in the earlier audit)
- **Should fix** (one sentence in README §8).

### 8. Seed-1 "inside" numbers against 20-seed coverage — real
- Seed 1 is representative for the strict metric (65.60 against a mean of 65.09; 44.98 against 45.00).
- It is still uneven. The patch moves it to the mean of seeds.
- **Should fix** (comes with item 1).

### 9. Duplicate 95% key — real
- **Optional**. The patch drops the duplicate new 95% key and keeps the old key unchanged.

### 10. Legend shades do not match the stacked bands — real
- I confirmed the visible shades: 1−0.82·0.72 = 0.41 and 1−0.82·0.72·0.60 = 0.65.
- **Optional**. The patch draws the bands as rings with alpha 0.18/0.41/0.65. I checked the picture and the legend now matches.

### 11. Y ticks 15.0, 17.5 … on two_waves data_band_90 — real
- The one_wave bands_95_90_85 figure has whole numbers. It is cosmetic.
- **Optional**: no fix.
- The end-of-run drop is real: it comes from the seed-1 draws, as the verifier said. It disappears from one_plot once fix item 5 is applied.

### 12. Mean of the runs in sample_paths — optional
- This is only a style suggestion. No fix needed.

### 13. Records — real
- `notes/handwritten_anusha/` is listed in neither FILE_INDEX.md nor notes/README.md.
- The tracks.yaml comment "runs per 95% band" is out of date.
- **Should fix**.

### 14. Old abbreviation on page 11 — confirmed (crossed out, Anusha's own note)
- No action.

### 15. Flowchart box 1 ✅
- After the fixes, ✅ is accurate. Until then, "✅ (day–night plot to add)".
- **Optional**.

### Also checked, no problem
- docs/02 §5's "model band bulges near April/October" is visible in the S03 one_wave figures.
- Model band width 9.367 agrees with docs/02's 9.372 and the paper's 9.37.

## C. Ordered fix list (for the doer)

1. **step_code.py: apply /tmp/audit/43_S03_patch.diff** (tested on the copy; every old summary key is unchanged). It does the following:
   - Computes the data bands once.
   - For each of the 20 seeds, records the share of the data band covered by the model band (mean over days) and the days with the whole data band inside. Reports the mean of the seeds.
   - Removes the dead `ok` line and the `lo_m/hi_m` seed-1 variables.
   - Picks the "mimic" run as `j = argmin RMSE(sim1[:, j], T)` and uses it in one_plot and both data-band plots, labelled `Random run closest to the data ("mimic")`. Records the run number and its RMSE.
   - Draws the 95/90/85 bands as rings so the legend matches.
   - Drops the duplicate new 95% coverage key.
   - Adds `day_night_plot()` → `day_night.png`, called from `run()`.
   - Adds `day_night_plot_start` and `day_night_plot_days` to `settings()`.

   New summary keys and values (mean of 20 seeds):
   - one_wave:
     - share covered: 92.54 (95%), 89.26 (90%)
     - days wholly inside: 65.09 (95%), 56.5 (90%)
     - mimic: run 102, RMSE 2.846
   - two_waves:
     - share covered: 91.79 (95%), 89.28 (90%)
     - days wholly inside: 45.0 (95%), 37.93 (90%)
     - mimic: run 187, RMSE 1.999

2. **tracks.yaml (common)**: add
   ```yaml
     day_night_plot_start: '2023-05-01'  # first day of the 14-day day-night zoom in S03 (DECISIONS A10, tracker R-A8)
     day_night_plot_days: 14
   ```
   and change the comment to `band_runs: 200   # runs per band (95/90/85%)`.
   Then run `python research_steps/run.py` (only after the S07 run has finished, or with S07 excluded), then `python tools/build_step_notebooks.py` and `python tools/verify_notebooks.py`.

3. **S03 README §3**: replace the "Also (DECISIONS A11–A13, P13): …" sentence with:
   > Also (DECISIONS A11–A13, P13, P17): model bands 95/90/85% = percentiles 2.5–97.5, 5–95, 7.5–92.5 of the 200 runs, coverage averaged over the 20 seeds. The data's own 90% and 95% band = percentiles of the real daily means in a centred 31-day window; in the first and last 15 days the window is cut at the data edge (16–30 values). Two comparisons, both averaged over the 20 seeds: "share covered" = for each day, the part of the data band that lies inside the model band, divided by the data band's width, averaged over days (the docs/02 §5 number); "days wholly inside" = days where the whole data band lies inside the model band. Sample paths: 5 random runs. One plot: real data, 95% band, the "mimic" run (the run of the 200, seed 1, with the smallest RMSE to the real daily mean) and the smooth curve; the data-band plots also show the mimic run. Day–night plot: 14 days from `day_night_plot_start`, hourly T = daily part (random run 1, or the smooth curve) + ε_d sin 2π(t + φ_d), with ε_d stepped hourly (DECISIONS A10), and the real daily maximum and minimum as markers.

   - §5 outputs: add `day_night.png`.
   - §8: add "The data band is taken over 31 raw daily means, so in spring and autumn it also contains about a month of seasonal rise or fall; the model band is per day. The two bands are therefore not like for like."
   - §9 change log: add a line for these fixes.

4. **docs/02 §5**: after the "Data band vs model band" sentence, add:
   > "Covers" = for each day, the part of the data band inside the model band ÷ the data band's width, averaged over days. S03 now computes it from code: 92.54% (one_wave, mean of 20 seeds; seed range 92.01–93.01%), so the 92.78% above is within seed noise. two_waves: 91.79%.

5. **Tracker**:
   - R-A5: replace "the old docs/02 §5 numbers are replaced by the S03 output" with "S03 output is now the source; the old docs/02 §5 single-run numbers are kept there as the record, with the S03 values next to them".
   - R-A7: add "mimic = the random run closest to the data (smallest RMSE), also drawn on the data-band plots (Anusha's p10 box)".
   - R-A8: "S03 `day_night.png`, both tracks" (until fix 1 is applied: "✅ model · ⚠ graph not yet in step boxes").

6. **DECISIONS**:
   - Extend P17 (or add P18): "the mimic run is picked by a rule: the run (of 200, seed 1) with the smallest RMSE to the real daily mean; it is also drawn on the data-band plots (page 10 box: 95% band, stochastic, deterministic)."
   - Add "Data-band comparison: 'share covered' is the docs/02 definition (mean over days of overlap ÷ data-band width), averaged over 20 seeds".

7. **Records**:
   - Add `notes/handwritten_anusha/` to FILE_INDEX.md and notes/README.md ("Anusha's own handwritten notes, 2026-12-13, 12 pages").
   - Update PROGRESS.md, docs/07 and the flowchart box 1 text (add "day–night plot").

8. **Optional**:
   - Add one line to the list of things to confirm with the professor: "mimic = the random run closest to the data?" (Q7).
   - Make the y-ticks whole numbers in two_waves data_band_90 (cosmetic).
   - Add the mean of the 200 runs to sample_paths (Allen style).

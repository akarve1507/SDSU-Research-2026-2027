# Verifier report 42: S03 extras (bands 95/90/85, data bands, sample paths, one plot)

Checked on a copy (/tmp/v42). Nothing was edited in the repo. Recompute script: /tmp/audit/v42_check.py.

## What passed
- **Old S03 numbers have not changed.** Every key in HEAD's results.json is identical in both tracks. monthly.csv is byte-identical. band.png is unchanged.
- **Seed 1 is reused correctly.** `sim1` is the same draw as seed 1 (same rng, same order of calls). The new key "95% model band coverage, mean of seeds" equals the old "95% band coverage, all days, mean of seeds" exactly (93.16 one_wave, 94.40 two_waves). So the new loop uses the same 20 simulations as the earlier coverage.
- **I recomputed every new number independently and all of them match.** The data band was rebuilt with an explicit loop and np.quantile.
  - Model coverage, mean of 20 seeds:
    - one_wave: 95/90/85 = 93.16 / 88.91 / 84.58
    - two_waves: 95/90/85 = 94.40 / 90.01 / 85.21
  - Data band width: 5.0888 (95%) and 4.5475 (90%). The 95% width equals docs/02 §5's 5.089, so the data-band method is the one docs/02 used.
  - "Inside" (strict containment, seed 1): one_wave 65.60 / 56.66, two_waves 44.98 / 37.23.
- **Single run vs 20 seeds.** docs/02's single-run 92.97 / 88.78 / 84.12 compares with S03's 93.16 / 88.91 / 84.58 (one_wave). S03's seed-1-only values are 94.07 / 89.87 / 85.22. Both are close, and the differences are seed noise.
- **Notebooks and run.py.** `tools/verify_notebooks.py` on the copy gives ALL NOTEBOOKS OK. `run.py` reports every step up to date, with fingerprints that match the manifests. In the S01/S02/S04 notebooks only the cell ids, timestamps and the embedded tracks.yaml changed. The S03 notebook has the new results.
- **Rules.**
  - "the old method name" and "guessed" appear 0 times in the changed text files and in the S03 notebook source.
  - There is no `nn` variable.
  - The figures carry no captions or footers beyond the title, axes and legend, in the same style as band.png.

## Problems (numbered; severity; evidence; whether numbers change)

1. **MAJOR: the "data band inside model band" number does not match docs/02's number, and nothing explains why.**
   - S03 counts a day only if the whole data band lies inside the model band. This gives 65.6% (one_wave, 95%).
   - docs/02 §5 says "the model band covers 92.78% of the data band". The same number is in the paper handout `presentations/latex/handout_temperature_mmnn.tex` as 92.8%.
   - My recompute (seed 1, one_wave, 95%) tried other definitions:
     - mean over days of (overlap length / data-band width) = 93.01%
     - overlap area / data-band area = 92.01%
     - days where the centre of the data band is inside the model band = 97.54%
   - So docs/02 almost surely used the overlap fraction, not containment. S03 now reports a very different number (65.6) under a similar-sounding name. The README, docs/02 and the tracker never say the two definitions differ.
   - Fix: say the definition in plain words in the README §3 and the docs/02 note. Also add the overlap-fraction number to `bands.csv`/results (one_wave 93.01 / 89.88, two_waves 92.15 / 89.53 for 95/90, seed 1), so the old 92.78 / 92.8 claim can be replaced by a number from code.
   - Numbers change: no existing number changes. One new number is added and one claim in docs/02 and the handout needs replacing.

2. **MAJOR: the tracker says something that is not true.** R-A5 says "the old docs/02 §5 numbers are replaced by the S03 output". In fact docs/02 §5 still shows 92.97 / 88.78 / 84.12, 9.372 and 92.78, with a note saying they are kept as the record. Either replace them in docs/02 §5 (with the S03 20-seed values and widths: one_wave 9.367 / 7.923 / 6.953 °C), or reword R-A5.
   - Numbers change: only if docs/02 is updated.

3. **MEDIUM: one thing the professor asked for may still be missing: a day–night (hourly) plot in the step boxes.**
   - All S03 figures show the daily mean only.
   - The professor's drawing (`notes/professor_handwritten/professor_drawing_95_band.jpeg`, second panel) shows a zoomed T(t) with "B(t)", which looks like the day–night part.
   - R-A8 (day–night graph) is marked ✅ both, but it exists only as the old figure `figures/temperature/fig_diurnal`. No step box makes it, for either track.
   - The 10 Dec notes list "Temperature: seasonal and daily parts" as result 1.
   - Suggest: add an hourly zoom (a few days or weeks; model hourly T with B, plus the real daily max/min as markers, since there is no hourly data) to S03 or S04, for both tracks, or mark R-A8 for two_waves as not yet in the step boxes.
   - Numbers change: no.

4. **MEDIUM: DEC A13 lists four items, and the one-plot figure folds two of them together.**
   - A13 is "data, stochastic, deterministic and mimic on one plot". Anusha's page 10 also has a box "actual data band plot: 95% band, stochastic, deterministic".
   - one_plot.png shows the data, the 95% model band, one run labelled "mimic", and the smooth curve. So "stochastic" and "mimic" have become the same run, and the data's own band (page 10 box) is not in the one plot.
   - P17 records Anusha's reading. But Q7 is now marked answered only by Anusha, not by the professor.
   - Suggest: keep Q7 open for the professor to confirm. Possibly add the data band to one_plot.
   - Numbers change: no.

5. **MINOR: the "mimic" run was not chosen to look like the data.** P17 says "one random run of the model that looks like the real data". The code simply takes column 0 of seed 1 (`sim1[:, 0]`), which is also "Random run 1" in sample_paths.png.
   - Either say it is just the first random run, or pick a run by a stated rule (for example, the smallest RMSE to the data).
   - Numbers change: no.

6. **MINOR: the edges of the data band are not described.**
   - `min_periods = window//2 + 1 = 16` means the first and last 15 days use one-sided windows of 16–30 values. You can see this as flat bands in early Jan 2022 and late Dec 2024.
   - With these settings `ok = ~np.isnan(dlo)` is always all True, so that filter does nothing.
   - The interior-only width (dropping 15 days at each end) is 5.126 / 4.583, against 5.089 / 4.548 for all days.
   - Write the edge rule in README §3.
   - Numbers change: no (or slightly, if the edges are dropped).

7. **MINOR (method, for the record): the data band and the model band measure different things.**
   - The data band is percentiles of raw daily means over 31 days. In spring and autumn it therefore includes about a month of seasonal rise or fall, which makes it wider there. The model band is pointwise.
   - The 2.5/97.5 percentiles of 31 values sit next to the smallest and largest value. That explains the step-shaped edges and why the 90% and 95% data bands are so alike (4.55 vs 5.09).
   - This is the same method as docs/02 (the width matches exactly), so it is consistent. It should still be said in plain words, because the strict "inside" number in problem 1 is pulled down by it.
   - Numbers change: no.

8. **MINOR: two numbers use different seeds.** The "inside" numbers use seed 1 only, while coverage uses the mean of 20 seeds. The labels say so, but it is uneven. Consider the mean over seeds for these too.
   - Numbers change: the "inside" numbers would change slightly.

9. **MINOR: the same value is stored twice in results.json.** "95% model band coverage, mean of seeds (%)" repeats "95% band coverage, all days, mean of seeds (%)", and both appear in the README table. Drop one, or say they are the same.
   - Numbers change: no.

10. **MINOR (figure): in bands_95_90_85.png the legend colours do not match the plot.** The three bands are drawn on top of each other (alpha 0.18 / 0.28 / 0.40), so the visible shades are about 0.18 / 0.41 / 0.65, but the legend shows the single-layer shades. The 90% and 85% areas are hard to tell apart.
    - Draw the bands as rings (between levels) or as outlines, so the legend matches.
    - Numbers change: no.

11. **MINOR (figure): two_waves/data_band_90.png has y-axis ticks at 15.0, 17.5, … while every other figure has whole numbers.** This is cosmetic.
    - All 10 PNGs were viewed: axis labels, units, legends, titles and dates are present and readable, and the content matches the code.
    - The sharp drop at the end of run 1 (to about 14–16 °C on the last days) shows in both tracks. It is real: both tracks use the same seed-1 normal draws, and the last draws for run 1 are −1.3, −1.6, −3.0, −1.4, −2.2, −1.2. It is not a bug.

12. **MINOR: "Allen-style" is not fully matched.** Allen's sample-path figures usually also show the mean of the stochastic runs next to the deterministic curve. sample_paths.png has 5 runs and the smooth curve only. Optional: add the mean of the 200 runs.
    - Numbers change: no.

13. **MINOR (records): small gaps.**
    - `notes/handwritten_anusha/` is not listed in FILE_INDEX.md or notes/README.md. `professor_handwritten` is listed.
    - The tracks.yaml comment "band_runs: 200 # runs per 95% band" is now out of date (it applies to all three levels).
    - The code comment "# 3. sample paths (Allen style)" is fine.
    - Numbers change: no.

14. **INFO: the method-name rule and the handwritten pages.** Page 11 of the handwritten notes (an image) contains a partly written old-method abbreviation next to "MINN prediction / informed". A text search cannot catch it. It is Anusha's own note and not a deliverable, so I flag it only for awareness. No action needed unless the page is shown publicly.

15. **INFO: flowchart box 1 is marked ✅.** If problems 1 to 4 are open, "✅ (wording and hourly plot to settle)" would be more accurate. It is a judgement call.

## Summary
- The code is correct, and every new number reproduces exactly. The old S03 numbers are unchanged.
- The notebooks pass, and run.py is up to date. No rule violations were found.
- Main issues:
  - (1) The "inside" metric is defined differently from docs/02's 92.78% / the handout's 92.8%, and this is not stated anywhere.
  - (2) The tracker says the docs/02 §5 numbers were replaced, but they were not.
  - (3) There is no day–night (hourly) plot in the step boxes, although the professor's drawing and R-A8 suggest one.
  - (4) "mimic" and "stochastic" are combined, so Q7 should stay open for the professor.

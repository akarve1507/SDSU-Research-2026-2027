# 47 — Verifier report: S05_noise_split and S06_experiments (both tracks)

Verifier: fresh context, 2026-12-13. Nothing in the repo was edited, committed or run. All reruns were done on copies in `/tmp/s56/`.

## What was checked and how

- I read `research_steps/S05_noise_split/{step_code.py,README.md}`, `research_steps/S06_experiments/{step_code.py,README.md}`, `research_steps/S04_mosquito/step_code.py` (with its `git diff`), `common.py`, `run.py`, `config/tracks.yaml`, the tracker (R-B6, R-C2, R-G1), the 10 Dec notes (§1, §6, §7, §8), DECISIONS G7, G8 and P19, docs/04 (noise split), docs/12, `figures/paper1_experiments/*.csv`, `figures/two_waves_track/C_*.csv`, notebook 06's code, `src/mosquito_combined_model.py` and `src/two_waves_model.py`.
- **Full rerun of the current code** (S05 and S06, both tracks, full settings, `RESEARCH_QUICK` unset) in `/tmp/s56/out/`. All four `noise_split.csv`/`experiments.csv` files are **byte-identical** to `figures/`, and all four `results.json` are **equal**. So the later changes (the RESEARCH_QUICK guard in `settings()`, the quick block in `run()`, and the S04 change) **do not change any number**. The S04 diff only touches `run()` (extra percentile columns, the band figure and `adult_bands.csv`). `simulate()` is unchanged, and `np.percentile` uses no random numbers.
- Independent rerun of docs/04's noise split with S04 `simulate()` and the rounded `src` parameters (6 decimals). This reproduces docs/04 exactly.
- Independent check of `σm = 0` against the smooth run, and of the CI and mean formula (mean of the per-run changes = pooled change: −8.038131640 for both).

## Results of the checks (passed)

1. **Case switches are correct** against S04 `simulate()`:
   - smooth = (F,F,F);
   - temperature only = (T,T,F), the same as notebook 06 case 2;
   - seasonal part only = (T,F,F): ε_d stays at ε̄_d;
   - day-night only = (F,T,F): the seasonal part uses the smooth `eps_m_bar·sin`, and `Atemp`/X are not stepped;
   - mosquito events only = (F,F,T);
   - everything = (T,T,T).
   
   The random-number draw order (mosquito dW, then Atemp/X, then ε_d) matches notebook 06. The smooth case is run once and gets CI = 0.
2. **CI formula** = mean of per-run % changes ± 1.959964·SD(ddof=1)/√runs. This matches both READMEs, and the mean of the per-run changes equals the reported change (the days are equal in number). For S06 it matches docs/12's CIs to 2 decimals in every row.
3. **S05 "everything random"** rows = `figures/S04_mosquito/<track>/runs.csv`, exactly (seeds 1–3, both tracks). **S06 "fitted"** = the S04 seed-1 run.
4. **S06 sweeps:**
   - Parameters per track are correct: one_wave σ_m, σ_d, ε̄_m, ε̄_d; two_waves σ (X), σ_d, ε_1, ε_2, ε̄_d.
   - `p = dict(p0)` is enough because the parameters are flat floats.
   - Factor 1 (`1.0 == 1`), `C == 10000` and `dt == 1` correctly reuse the fitted run.
   - C and dt use `copy.deepcopy(c)`, so the original `c` is unchanged.
   - The time step really changes: `simulate()` reads `m['dt_hours']`, giving `per_day = 48` and `n_steps` doubled. The smooth mean moves from 35,257.697 to 35,257.794 (one_wave), and the OU step `a`/`sd` uses that dt.
   - C scales the smooth mean exactly ×2 and ×5.
   - ε sweeps change the smooth curve, the Atemp start value and the Eq. 12 drift (one_wave); `smooth_curve` (two_waves); and the ε_d start value and mean (ε̄_d).
5. **Arithmetic of the summaries** (by hand from the CSVs):
   - one_wave temperature only −7.1286 → −7.13; everything −7.1695 → −7.17; share 99.43 → 99.4.
   - two_waves −3.5733 → −3.57, −3.6464 → −3.65, 97.99 → 98.0.
   - S06 summaries match the CSV rows.
6. **Reproduction of docs/04 (one_wave, S05 seeds 1/2/3):**
   - temperature only, seed 1: M 32,763.58 → **32,764, −7.07%** ✓; A 9,837 ✓
   - mosquito events only, seed 2: M 35,256.88 → **35,257, −0.00%** ✓; A 9,851 ✓
   - everything random, seed 3: M 32,761.41 → **32,761** (docs/04: 32,762), −7.08% ✓; A 9,837 ✓. See problem 2.
   - smooth: 35,258 / 9,851 ✓
7. **Reproduction of two_waves (`C_sweeps.csv`, `C_capacity_and_step.csv`):**
   - All 20 matching sweep rows agree to ≤ 6e-6 percentage points (change) and ≤ 1.4e-5 (CI ends). Smooth means agree to ≤ 0.0003 adults, random means to ≤ 0.0022.
   - The C and dt rows agree; the only difference is in the 4th decimal (C = 20,000: −3.6044 vs −3.6045, from rounding of the old CSV).
   - **σ_d sweep:** the "global setting" method of notebook 11C gave the same numbers as passing σ_d with the parameters (differences ≤ 6e-6 pp). There is no real difference.
   - New in S06, with no earlier reference: the two_waves ε̄_d sweep (11C could not sweep it, because `EPS_D_BAR` is a module constant), and the `value` column.
8. **Professor's requests:**
   - R-B6 / 10 Dec §1: both sources (temperature, mosquito events) are switched separately, and temperature is also split into seasonal part and day-night size ✓.
   - R-C2 / 10 Dec §7 / G8 (3): the seasonal and daily wave sizes and the noise sizes are moved away from the fitted values, one at a time, and the change in adults is shown with a 95% CI ✓.
   - G7: C = 10,000, 20,000, 50,000 (all ≥ 10,000) ✓.
   - Both tracks ✓.
   - P19: S04 bands come before S05 → S06 in `run.py` ORDER (S04, S07, S05, S06, S08) ✓.
9. **Rules:**
   - No "the old method name", no "guess…", and no `nn` variable in either step box (grep).
   - The figures have only a title, axes and legend: no captions or footers (H2) ✓.

## Problems (numbered; severity; evidence; do numbers change?)

**1. Medium: the S05 "share" (99.4% one_wave, 98.0% two_waves) is shown with more precision than it has, and it conflicts with the tracker's 99.9%.**
- **Evidence:** Each case draws its own random numbers. In "everything random" the mosquito dW draws are mixed into the same random stream, so the temperature paths differ from "temperature only" even for the same seed. The share is therefore a ratio of two independent Monte Carlo estimates.
  - Per seed, the CI half-width is about 0.32 pp (one_wave) and about 0.15 pp (two_waves). For a mean of 3 seeds that is about 0.18 pp and 0.09 pp.
  - So the share has an uncertainty of roughly ±3.5 percentage points (one_wave) and ±3.5 pp (two_waves, the same relative size). It could be above 100%.
  - The seed-by-seed values show this: temperature only −7.07/−7.17/−7.14 vs everything −7.15/−7.28/−7.08. For seed 3, temperature only is −7.14 while everything is −7.08.
  - Tracker R-B6 says "temperature explains about 99.9%". That is docs/04's −7.0739/−7.0801 from different seeds, the same kind of ratio. S05 now says 99.4 and 98.0.
- **Numbers change?** No; the interpretation does. Report the share as "about all (≈ 98–100%, within Monte Carlo noise)", or rely on the direct result (mosquito events only: −0.01%, CI includes 0). Or add an uncertainty, or use separate random generators for temperature and mosquito events (common random numbers) if a precise split is wanted. Update the 99.9% text in tracker R-B6 to match whatever S05 reports.

**2. Low (explained): small differences between S05/S06 and docs/04 and docs/12 at the shown precision.**

| Item | Old (docs) | S05/S06 | Exact values |
|---|---|---|---|
| docs/04 "both random" (seed 3), mean adults | 32,762 | 32,761 | 32,761.51 (src params) vs 32,761.41 (S02 params) |
| docs/12 σ_m × 2 | −22.76% | −22.77% (S06 README summary) | −22.764961 vs −22.76505 |
| docs/12 table 3, C = 20,000, smooth mean | 70,516 | 70,515 | 70,515.579 vs 70,515.395 |
| docs/12 table 3, C = 50,000, smooth mean | 176,289 | 176,288 | 176,288.948 vs 176,288.486 |

- **Cause (verified):** the old notebooks used the parameters rounded to 6 decimals in `src/mosquito_combined_model.py` (e.g. ε̄_m 4.541995 vs S02 4.5420456). Rerunning S04 `simulate()` with those rounded values gives 32,761.51 → 32,762, reproducing docs/04 exactly.
- Across all docs/12 sweep rows the largest difference is 8.9e-5 pp. Every other docs/12 value (changes, CIs, random means, 30-minute row) agrees at the shown precision.
- **Numbers change?** No; this is rounding only. If docs/12 or docs/04 are quoted next to S05/S06, say that the step boxes use the full-precision S02 values, or update the three docs/12 figures to S06's.

**3. Low–medium: two_waves naming of X is wrong or inconsistent.**
- **Evidence:** S05 labels the `random_T` case "seasonal part only" for both tracks: in the CSV, the legend of `two_waves/noise_split.png`, and the README summary ("seasonal part only: −2.84"). For two_waves, `random_T` switches the OU random part X of the daily mean temperature (`src/two_waves_model.py` line 8: "random part"; r ≈ 0.24/day, so it lasts about 4 days). That is not seasonal.
- S06 calls the same thing "σ, daily temperature noise (X)". S05 README §3 explains the mapping, but the figure and table do not.
- **Numbers change?** No. Use a track-specific label (for example "random part X only" for two_waves), or a neutral label such as "daily-mean temperature noise only".

**4. Low (note): in one_wave, "seasonal part" randomness and σ_m = 0 carry a small deterministic offset.**
- **Evidence:** With σ_m = 0 and `random_T=True`, the Eq. 12 path (with the |sin| ≥ 0.1 limit) is not the smooth sine. Its daily temperature differs by up to 0.53 °C, and mean adults are +0.19% above the smooth run (35,325.0 vs 35,257.7; checked).
- This explains why S06 σ_m × 0 (−0.65%) is less negative than S05 "day-night size only" (−0.87%), and it means "seasonal part only" (−6.50%) includes this +0.19% offset. two_waves has no such offset (σ = 0 means X = 0; σ × 0 −0.83% ≈ day-night only −0.85%).
- **Numbers change?** No. It is worth one line in the README or the paper text so the professor is not puzzled by "σ_m × 0 ≠ day-night only".

**5. Low: S05 figure readability.**
- **Evidence:** In both `noise_split.png`, the black "smooth" line is completely hidden under the blue "mosquito events only" line (they differ by about 0.01%). The legend lists a line that cannot be seen.
- Everything else is fine: axes "Date (2022-2024)" / "Adult female mosquitoes M", thousands separators, legend outside the plot, and seeds stated.
- **Numbers change?** No. For example, draw the smooth line last as a dashed line, or make it thicker underneath.

**6. Low: S06 figure shows only the noise and wave sweeps.**
- **Evidence:** The C and time-step results are only in the CSV and the summary, not in `experiments.png`. The two panels share the y axis (intended), so the wave-size panel looks flat; it is readable. Labels, legend, the dotted line at factor 1 and the error bars are all fine.
- **Numbers change?** No. This is acceptable as it is; add a panel only if Anusha wants C and dt in the figure.

**7. Medium (process, must be done before commit): records and notebooks not finished.**
- **Evidence:**
  - `notebooks/S05_noise_split/` and `notebooks/S06_experiments/` do not exist yet, but both READMEs §8 describe "the step notebook's saved outputs".
  - `research_steps/S05_noise_split/checks/` and `S06_experiments/checks/` are empty, although README §7 points to them.
  - Tracker R-B6 (⬜ two_waves; 99.9% text), R-C2 ("⬜ step boxes"; "one_wave to rerun after the audit fixes") and R-G1 ("(3) S05–S06 ⬜") are not updated. The flowchart box 6, PROGRESS.md (lines 54, 78) and DECISIONS have nothing yet about S05/S06 being done.
- **Numbers change?** No.

**8. Low (process): the saved outputs have stale fingerprints.**
- **Evidence:** The outputs were run 19:56–20:00. `S05/S06 step_code.py` were changed at 20:10 and `S04 step_code.py` at 20:21. The fingerprint hashes the step code, and S05/S06 also take S04's fingerprint as input. So the next `run.py` will rerun S04, S05 and S06 for both tracks, archive the current folders, and rewrite the README result headers (new time and fingerprint).
- My full rerun of the current code shows the numbers will be identical.
- **Numbers change?** No. Commit the outputs and README tables from the final `run.py` run (the one in progress), not the 19:56–20:00 set.

**9. Low: README inaccuracies and gaps.**
- (a) Both READMEs §4 say "S04 (its code and outputs)". Only S04's code (`simulate`) is used; S04's outputs are not read. They only enter through the fingerprint.
- (b) S05 README §3 does not define the two summary items that appear in §6: "mean of seeds" (the plain mean of the three per-seed % changes) and "temperature only, as a share of the change with everything random" (= 100 × mean temperature-only change / mean everything-random change). See also problem 1.
- (c) S06 README §3 writes "200 random runs (seed 1)" and "√200" as fixed numbers, while the code takes them from `mosquito.runs` / `seeds[0]`. That is correct now, but it will go stale if the config changes.
- (d) S05 README §8 could add that seeds 1/2/3 of the three cases reproduce docs/04 (32,764 / 35,257 / 32,761 vs 32,762, the last explained in problem 2).
- (e) S06 README §8 could say that the two_waves σ_d sweep gives the same numbers as 11C (≤ 6e-6 pp), and that the two_waves ε̄_d sweep is new.
- **Numbers change?** No.

**10. Low: quick-mode side effects (notebook check runs only).**
- **Evidence:** In quick mode `run()` uses 10 runs and 1 seed, but `run.py` writes `manifest.json` with `mod.settings(c)` from the unreduced config (runs 200, seeds [1,2,3]) and the full fingerprint. The S05 summary still says "mean of seeds" with one seed.
- This only affects the temporary notebook output folder: `build_step_notebooks.py` sets `RESEARCH_ROOT`/`RESEARCH_OUT` to a temp folder, so `fill_readme` writes the temp README. The guard in `settings()` stops a quick run when no `RESEARCH_OUT` is set (it applies to every S05–S08 step, even ones that are up to date, because `settings()` is called for the fingerprint).
- Remaining edge case: someone who sets `RESEARCH_OUT` to the real `figures/` together with `RESEARCH_QUICK=1` would save reduced results under a full-settings fingerprint, and the next run would treat them as up to date. This is unlikely; START_HERE rule 9 covers it.
- **Numbers change?** No (not in `figures/`).

**11. Low (robustness): S06 summary labels assume the factors are in ascending order.**
- **Evidence:** The keys say `× {min} / × {max}`, but the values are `g.iloc[0]` / `g.iloc[-1]` (config order). They are correct with the current config.
- **Numbers change?** No.

**12. Low (cosmetic): S05 summary values lose trailing zeros.**
- **Evidence:** `round(x, 2)` gives "−6.5" (one_wave seasonal part only) where the other rows show 2 decimals.
- **Numbers change?** No.

## Not problems (for the record)

- **P19 order:** the S07 outputs are dated after S05/S06 (archives at 20:11 and 20:53). P19 is a task order with no dates, and `run.py` ORDER places S07 before S05/S06, so this is fine.
- **Professor's "…" in 10 Dec §7:** T_m, r_m/r and r_d are not swept. The request names the seasonal and daily amplitudes, which are covered. Sweeping more is optional.

**Overall:** the code is correct, every saved number reproduces exactly with the current code, and the differences from the earlier notebooks are all explained by parameter rounding (problem 2), with no real difference for the two_waves σ_d sweep. No problem changes any number. Before commit: problem 7 (notebooks, checks and records) and problem 8 (commit the final run's outputs). Problems 1 and 3 should be fixed in wording before anything is shown to the professor.

# S05_noise_split

## 1. Purpose
Step ④a: find which randomness changes the mosquito numbers, for both tracks.

## 2. Why this step is needed
The professor (10 Dec §1) said the mosquitoes get randomness from two sources: from temperature and from the mosquito events themselves. This step measures each one. Box 6 of the flowchart; tracker row R-B6.

## 3. Equations
The coupled temperature + mosquito model of S04, unchanged (the S04 code is loaded from its box). Each source is switched on or off:
- daily mean part: one_wave A_temp (the random size of the seasonal wave, docs/02 Eq. 12); two_waves X (the random part of the daily mean, exact OU step; it lasts about 1/r ≈ 4 days);
- day-night size ε_d (dε_d = r_d(ε̄_d − ε_d)dt + σ_d dW_d);
- mosquito events (√λ dW terms).

Cases: smooth (nothing random) · temperature only (daily mean part + day-night size) · daily mean temperature only · day-night size only · mosquito events only · everything random.
For each case and seed: change in mean adults M (all days 2022–2024, all runs) vs the smooth run; 95% confidence interval = mean of the per-run changes ± 1.96 × SD / √runs.
Summary: 'mean of seeds' = plain mean of the three per-seed changes. 'Share' = 100 × (temperature only) / (everything random). The two cases use different random numbers, so the share has a 95% interval (delta method, from each seed's CI); it can be above 100%.

## 4. Inputs
S02 (params_all_years); S04's code (`simulate`). S04's output files are not read, but S04's fingerprint is an input, so this step reruns when S04 changes. Settings `temperature_model`, `sin_limit`, `warmup_days`, `mosquito`.

## 5. Outputs
`figures/S05_noise_split/<track>/` results.json, noise_split.csv, noise_split.png.

## 6. Results (filled in automatically by `run.py` from `figures/S05_noise_split/<track>/results.json`)
<!-- RESULTS:START -->
**Track `one_wave`** (run 2026-12-13 21:53, fingerprint `b97d59f2a5d3ceee`)

| Result | Value |
|---|---|
| smooth run: mean adults M | 35,258 |
| temperature only: change in M, mean of seeds (%) | -7.13 |
| daily mean temperature only: change in M, mean of seeds (%) | -6.50 |
| day-night size only: change in M, mean of seeds (%) | -0.84 |
| mosquito events only: change in M, mean of seeds (%) | -0.01 |
| everything random: change in M, mean of seeds (%) | -7.17 |
| temperature only, as a share of the change with everything random (%) | 99.4 (95% interval 95.8 to 103.1) |

**Track `two_waves`** (run 2026-12-13 21:53, fingerprint `e81d0a783e310bb4`)

| Result | Value |
|---|---|
| smooth run: mean adults M | 34,247 |
| temperature only: change in M, mean of seeds (%) | -3.57 |
| daily mean temperature only: change in M, mean of seeds (%) | -2.84 |
| day-night size only: change in M, mean of seeds (%) | -0.83 |
| mosquito events only: change in M, mean of seeds (%) | -0.01 |
| everything random: change in M, mean of seeds (%) | -3.65 |
| temperature only, as a share of the change with everything random (%) | 98.0 (95% interval 94.6 to 101.4) |

<!-- RESULTS:END -->

## 7. Status
Built 2026-12-13. Verifier and supervisor reports: `checks/`.

## 8. Notes
Earlier one_wave result (notebook 06, docs/04, one seed per case): temperature only −7.07% (seed 1), mosquito events only −0.00% (seed 2), everything random −7.08% (seed 3). Here every random case uses seeds 1, 2 and 3. With the same seeds, the earlier one-seed cases are reproduced: 32,764 / 35,257 / 32,761 (docs/04: 32,762, rounding of the src/ values).

The step notebook's saved outputs come from a reduced-settings check run (RESEARCH_QUICK=1: 10 runs, one seed); the full results are in `figures/`.

## 9. Change log
- 2026-12-13: step created (DECISIONS P8, P19); moved here from topic sheet `research_steps/01_noise_split`.
- 2026-12-13: case renamed 'daily mean temperature only'; share with its 95% interval; smooth line dashed (verifier 47, supervisor 48).
- 2026-12-13: RESEARCH_QUICK guard in settings() (supervisor 45 §4); the guard-only rerun (21:43) gave byte-identical outputs; the current outputs (21:53) follow the S04 rerun of 21:52.

## 10. Shown to the professor?
Not yet.

# S06_experiments

## 1. Purpose
Step ④b: show how much the mosquito population changes when the temperature values are moved away from the fitted ones, for both tracks.

## 2. Why this step is needed
The professor (10 Dec §7; DECISIONS G8): "change the temperature parameters (seasonal amplitude, daily amplitude, …) from the fitted values and show how much the mosquito population changes". Also: C = 10,000 or more (G7), and a check of the time step. Box 6 of the flowchart; tracker row R-C2.

## 3. Equations
The coupled model of S04, unchanged (the S04 code is loaded from its box). For each setting: one smooth run and the random runs with that setting; random runs = everything random, as in S04 (random temperature and random mosquito events); `mosquito.runs` runs, seed = first of `mosquito.seeds`.
Change = 100 × (mean adults of the random runs / mean adults of the smooth run − 1), all days 2022–2024; 95% CI = mean of the per-run changes ± 1.96 × SD / √runs. Also reported: mean adults of the random runs (and of the smooth run) at each setting vs the fitted setting.
Sweeps (one at a time, all others fitted):
- noise sizes × 0, 0.5, 1, 1.5, 2: one_wave σ_m, σ_d; two_waves σ (random part X), σ_d;
- wave sizes × 0.5, 0.75, 1, 1.25, 1.5: one_wave ε̄_m, ε̄_d; two_waves ε_1, ε_2, ε̄_d;
- C = 10,000, 20,000, 50,000; time step 1 hour and 30 minutes.

## 4. Inputs
S02 (params_all_years); S04's code (`simulate`). S04's output files are not read, but S04's fingerprint is an input, so this step reruns when S04 changes. Settings `temperature_model`, `sin_limit`, `warmup_days`, `mosquito`, `experiments`.

## 5. Outputs
`figures/S06_experiments/<track>/` results.json, experiments.csv, experiments.png.

## 6. Results (filled in automatically by `run.py` from `figures/S06_experiments/<track>/results.json`)
<!-- RESULTS:START -->
**Track `one_wave`** (run 2026-12-17 03:09, fingerprint `bd10291940d0326f`)

| Result | Value |
|---|---|
| fitted values: change in adults (%) | -7.15 |
| σm, seasonal noise: change at × 0 / × 2 (%) | -0.65 / -22.77 |
| σm, seasonal noise: mean adults (random runs) at × 0 / × 2, vs fitted values (%) | +7.00 / -16.82 |
| σd, day-night noise: change at × 0 / × 2 (%) | -6.33 / -9.49 |
| σd, day-night noise: mean adults (random runs) at × 0 / × 2, vs fitted values (%) | +0.88 / -2.52 |
| ε̄m, seasonal wave size: change at × 0.5 / × 1.5 (%) | -7.44 / -6.89 |
| ε̄m, seasonal wave size: mean adults (random runs) at × 0.5 / × 1.5, vs fitted values (%) | +9.14 / -13.09 |
| ε̄d, day-night wave size: change at × 0.5 / × 1.5 (%) | -7.05 / -7.45 |
| ε̄d, day-night wave size: mean adults (random runs) at × 0.5 / × 1.5, vs fitted values (%) | +6.72 / -10.25 |
| carrying capacity: change over 10000, 20000, 50000 (%) | -7.15 / -7.14 / -7.14 |
| time step: change over 1, 0.5 (%) | -7.15 / -7.06 |

**Track `two_waves`** (run 2026-12-17 03:10, fingerprint `cdcc21a5869b9e2a`)

| Result | Value |
|---|---|
| fitted values: change in adults (%) | -3.61 |
| σ, daily temperature noise (X): change at × 0 / × 2 (%) | -0.83 / -11.72 |
| σ, daily temperature noise (X): mean adults (random runs) at × 0 / × 2, vs fitted values (%) | +2.88 / -8.41 |
| σd, day-night noise: change at × 0 / × 2 (%) | -2.79 / -6.03 |
| σd, day-night noise: mean adults (random runs) at × 0 / × 2, vs fitted values (%) | +0.85 / -2.52 |
| ε1, yearly wave size: change at × 0.5 / × 1.5 (%) | -3.68 / -3.64 |
| ε1, yearly wave size: mean adults (random runs) at × 0.5 / × 1.5, vs fitted values (%) | +8.85 / -12.39 |
| ε2, half-year wave size: change at × 0.5 / × 1.5 (%) | -3.68 / -3.56 |
| ε2, half-year wave size: mean adults (random runs) at × 0.5 / × 1.5, vs fitted values (%) | +2.13 / -3.46 |
| ε̄d, day-night wave size: change at × 0.5 / × 1.5 (%) | -3.56 / -3.84 |
| ε̄d, day-night wave size: mean adults (random runs) at × 0.5 / × 1.5, vs fitted values (%) | +6.55 / -10.05 |
| carrying capacity: change over 10000, 20000, 50000 (%) | -3.61 / -3.60 / -3.60 |
| time step: change over 1, 0.5 (%) | -3.61 / -3.59 |

<!-- RESULTS:END -->

## 7. Status
Built 2026-12-13. Verifier and supervisor reports: `checks/`.

## 8. Notes
Earlier results: one_wave notebook 08 / docs/12; two_waves notebook 11C (its σ_d sweep used a global setting; here σ_d is passed with the parameters).
- one_wave σ_m × 0 still keeps Eq. 12 (with the |sin| ≥ 0.1 limit): its temperature differs from the smooth curve by up to 0.53 °C and gives +0.19% adults, so σ_m × 0 (−0.65%) is not the same as S05 'day-night size only' (−0.84%).
- docs/12 used the 6-decimal values of src/; S06 uses the full S02 values, so three docs/12 numbers differ in the last digit (σ_m × 2: −22.76 → −22.77; C = 20,000 smooth 70,516 → 70,515; C = 50,000 smooth 176,289 → 176,288).
- two_waves: the σ_d sweep equals notebook 11C (≤ 6e-6 percentage points); the ε̄_d sweep is new.
- Open question for the professor: Q16 (random-vs-smooth change, change in mean adults vs the fitted values, or both).

The step notebook's saved outputs come from a reduced-settings check run (RESEARCH_QUICK=1: 10 runs, one seed); the full results are in `figures/`.

## 9. Change log
- 2026-12-13: step created (DECISIONS P8, P19); moved here from topic sheet `research_steps/04_paper1_experiments`.
- 2026-12-13: mean adults vs the fitted values added (verifier 47, supervisor 48).
- 2026-12-13: RESEARCH_QUICK guard in settings() (supervisor 45 §4); the guard-only rerun (21:43) gave byte-identical outputs; the current outputs (21:55 and 21:56) follow the S04 rerun of 21:52.

## 10. Shown to the professor?
Not yet.

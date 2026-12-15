# Verifier report: slide 4, Software methodology (build/slides_v2/04_software.html)

Checked 2026-12-15 against research_steps/ (S01, S02, S03, S04, S07 step_code.py and READMEs), research_steps/run.py, research_steps/config/tracks.yaml, requirements.txt, tools/build_step_notebooks.py, docs/02, docs/04, data/README.md, notes/proposal/content_map.md.

## Confirmed true
- pandas reads the data: S01 `pd.read_excel` (openpyxl in requirements.txt).
- 1,096 days, 1 Jan 2022 to 31 Dec 2024; mean, maximum, minimum temperature: S01 results.json and code (`temp`, `tempmax`, `tempmin`).
- Least squares: S02 `np.linalg.lstsq` for the seasonal sine; r_m, sigma_m, r_d, sigma_d also by least-squares regression.
- Euler–Maruyama: docs/02 Eq. 12; S03 `simulate_daily_mean` (daily Euler step with noise); S04 hourly.
- 95% band from 200 random runs: tracks.yaml `band_runs: 200`; S03 percentiles 2.5/97.5.
- Network 3 hidden layers × 32 units: tracks.yaml `minn: width 32, layers 3`; S07 `build()` (Linear + Tanh per layer).
- "Trained to follow the temperature model and the data": S07 loss = model part + start part + lambda × data part.
- Error plots and t-tests: S07 `partA_error_regression.png` and `c8_test` (`scipy.stats.ttest_ind`). So the SciPy chip on Step 2 is correct.
- Mosquito model: S04 aquatic A and adult M, random births (egg laying), growth (aquatic to adult) and deaths, temperature-dependent rates δ, θ, μ_a, μ_m, `dt_hours: 1`.
- Step 4: S04 runs a smooth run and random runs; output adult mosquito numbers; content_map row 20 (predict the mosquito population).
- NumPy for Steps 1, 3, 4: S02/S03/S04 use only NumPy (plus pandas for tables). Correct.
- PyTorch for Step 2: S07 `import torch`. Matplotlib for figures: every step saves figures with Matplotlib.
- One Jupyter notebook per research step for Colab: tools/build_step_notebooks.py (`google.colab` upload cell), notebooks/S01..S10.
- Old results kept, never deleted: run.py `archive_outputs` moves old outputs to figures/<step>/archive/.
- Steps run in order automatically; one settings file: run.py ORDER and dependency check; config/tracks.yaml.
- Git and GitHub: repo on GitHub (START_HERE.md).
- No "BSDE", no "guessed"; "predicted" used correctly. No internal file names or labels (no "track", "S02", "step box", "old equation").

## Problems

1. Panel "Overview", line "Each stage has its own code and saved results". Problem: not exactly true. Step 3 (mosquito model) and Step 4 (models combined) are the same code step (S04_mosquito, which already drives the mosquito model with random and smooth temperature). Step 1 is two code steps (S02 fit + S03 check). "Results" is not a code stage. Evidence: S04 step_code.py docstring ("One smooth run ... and random runs"); run.py ORDER. Suggested: "The code is split into steps; each saves its own results". Severity: should-fix.

2. Panel "Step 2", line "Checked with error plots and t-tests" (and "Trained to follow ..."). Problem: reads as a finished result, but in the proposal Step 2 is planned work (content_map row 16: "Method only ... how it will be checked (best-fit line, t-test)"); only first trial runs exist (S07). A committee may take it as done. Suggested: "To be checked with error plots and t-tests" (and "Trained to follow" -> "Will be trained to follow", or a "Planned" tag on Steps 2–4). Same point, weaker, for Step 4 lines "Mosquito model run with random temperature / Run again with smooth temperature" (content_map row 20: method only, no result). Severity: should-fix.

3. Overview "Six stages, in order" and the arrows Data -> Step 1 -> Step 2 (MINN) -> Step 3 -> Step 4. Problem: in the code, the MINN step (S07) runs after the mosquito step (S04) and neither needs the other (S07 DEPENDS = S01, S02; S04 DEPENDS = S02). The slide order is the proposal's order, not a run order. Harmless unless asked; avoid saying the MINN output feeds the mosquito model. Severity: minor.

4. Card "Step 2: MINN" and panel heading "MINN". Problem: the acronym is not spelled out on this slide. Fine if it is defined on an earlier slide; otherwise the committee will not know it. Suggested: "MINN (neural network)" or define earlier. Severity: minor.

5. Panel "Data", line "Dengue hospital admissions". Problem: the data file column is "Dengue Cases in dhaka" and data/README.md says "dengue cases"; "hospital admissions" is the usual meaning of DGHS daily counts and is already used on slide 3 (content_map row 3), but the repo does not record the source as admissions. Keep consistent with slide 3; be ready to say where the counts come from. Severity: minor.

6. Card "Results / Figures" vs panel "Results / Figures and notebooks". Problem: small mismatch of names between card and panel. Severity: minor.

7. Panel "Results", line "One Jupyter notebook per step, runs in Google Colab". Problem: notebooks are per code step (13 of them, S01–S10), not per slide stage (six). "per step" is loose but not false. Severity: minor.

8. Panel "Step 1", line "Simulated with the Euler–Maruyama method". Problem: true for the one-wave version (docs/02 Eq. 12, S03). The two-wave version uses an exact step for its random part (S03 `simulate_daily_mean`, S04). If both versions are shown in the talk (content_map row 14), this line covers only one. Severity: minor.

Grammar and spelling: no errors found. ("Mean, maximum and minimum temperature" is acceptable; "temperatures" is also fine.)

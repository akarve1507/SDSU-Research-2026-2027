# Verifier report: S04_mosquito (new step box), 2026-12-13

Scope: the uncommitted work in `git status`. I edited nothing in the repo. All tests ran on copies in `/tmp/v04/`.

## What I checked and found correct (no problem)

- **Equations, one_wave.** I ran `src/mosquito_combined_model.py` cells M1–M3 on a copy. Then I gave S04 `simulate()` the same rounded parameters as src. Daily M and A matched exactly for the smooth run (max difference 0.0). For 200 random runs with seed 1, they matched to 1.5e-11, and the daily T also matched (0.0). So these are all the same as the reference:
  - the rates, the four λ's and the shared dW2 (Allen);
  - clipping at 0, the |sin| ≥ 0.1 rule and the hourly Eq. 12 step for A;
  - the ε_d step, the A start value at −W, the warm-up and the start A = M = C/2;
  - end-of-day saving and the order of the random-number draws.
- **Equations, two_waves.** I ran `src/two_waves_model.simulate_mosquito` against S04 with the same P. When I gave S04 the rounded day-night constants that src uses (3.858957, 0.277695, 0.883995), the smooth run matched exactly. Seeds 1–3 matched to ≤3.6e-10. The exact OU step, the save-day rule and the draw order are the same (`round(t+dt)-1` equals `floor(t)` at the save steps).
- **Smooth run definition.** In both tracks: no mosquito noise, ε_d = ε̄_d, smooth seasonal curve. This is the same as both references.
- **Numbers.**
  - one_wave: smooth M 35,257.70 → 35,258; A 9,851; daily min/max 30,468 / 38,685; seed 1: M 32,738, A 9,837. All match docs/04 §4.
  - two_waves: smooth 34,247.2113; seeds 33,012.3881, 32,967.0388, 33,015.8206. These match `B_mosquito_runs.csv` to ≤0.0008 (see problem 3).
  - results.json, runs.csv, daily_adults.csv (column means, min/max, 1096 rows, 2022-01-01 to 2024-12-31), the README auto-table and the notebook outputs all agree.
- **Framework.**
  - `run.py` on a copy: everything is "up to date", and nothing in research_steps/ changes.
  - C 10000 → 12000: only S04 (both tracks) reruns.
  - A comment added to S02 step_code: S02, S03 and S04 rerun. The new S04 results.json are identical to the old ones, so the step is reproducible.
- **Archives.** All 12 new archive folders (S01–S04, 1640*/1641*) are byte-identical to the current outputs (manifest.json aside). Archive note 2 is correct.
- **Notebook.**
  - The %%writefile cells are readable, and each one matches its repo file exactly. This holds for S01–S04.
  - `tools/verify_notebooks.py notebooks/S0*/S0*.ipynb` on a copy: ALL NOTEBOOKS OK (S04 took 18 s). The run starts from an empty temporary folder, and both figures are shown.
- **Rules.**
  - No "the old method name", "guessed" or `nn` variable appears in the new or changed files.
  - src/, docs/ and notebooks 01–11 are unchanged.
  - The temperature equations are in sin form.
  - `__pycache__` is git-ignored.

## Problems

1. **README §2 points to the wrong flowchart box (minor; no scientific number changes).** `research_steps/S04_mosquito/README.md:7` says "This is box 2 of the flowchart". In `docs/00_progress_flowchart.md:10,28`, box 2 is "Fit parameters to data", and the mosquito model is **box 5**.

2. **The one_wave mosquito step does not use the daily step that S03 checked, and no DECISIONS entry or README line says why (minor; no number changes).**
   - `tracks.yaml:25` sets `temperature_dt_days: 1` ("Eq. 12 daily step for A"). S03 checks the temperature model with that daily step.
   - S04 steps A every hour (`step_code.py:69-71`), as in src/mosquito_combined_model.py, and it does not read `temperature_dt_days`.
   - This is correct for reproducing docs/04. But the temperature process that drives the mosquitoes is not exactly the one whose 95% band S03 checked.
   - README §3 says only "at the hourly step". One sentence (README §8 or a DECISIONS line) should say this on purpose, so that a reader who changes `temperature_dt_days` does not expect S04 to change.

3. **README §8 does not explain the small two_waves difference (minor; affects only the 4th decimal).**
   - S04 gives a smooth run of 34,247.2113, and the reference gives 34,247.2111. For seed 1, S04 gives 33,012.3881 and the reference gives 33,012.3873. Seeds 2 and 3 show the same kind of gap.
   - Cause (I confirmed it): `src/two_waves_model.py:21` uses the rounded day-night constants (EPS_D_BAR = 3.858957, R_D = 0.277695, SIGMA_D = 0.883995). S04 uses S02's full-precision fit (3.8589568…, 0.2776953…, 0.8839946…).
   - With the rounded constants, S04 matches the reference exactly. README §8 explains only the one_wave ε̄_m difference.

4. **README equations are not complete enough to stand alone (minor).**
   - §3 lists the λ's, but it does not give the four rate formulas δ(T), θ(T), μ_a(T) and μ_m(T).
   - §3 does not write out the A equation (docs/02 Eq. 12) or the OU step formula. It only names them.
   - The S03 README writes out its exact OU step, so S04 should do the same. Also, k = 0.5 and C = 10,000 are not stated in §3 (they are in §4 as setting names only).

5. **Results table formatting is mixed (minor, cosmetic).**
   - The README auto-table and results.json show `35258.0`, `9851.0`, `32738.0` (no thousands separator, with ".0").
   - In the same table, the last row is `30,468 / 38,685`. docs/04 writes 35,258.
   - The cause is `step_code.py:101-106` (`round(x, 0)` gives a float).

6. **Figure: small clarity points (minor).**
   - In `adults.png` (both tracks), only the band label says "seed 1". The "Average of random runs" line is also seed 1 only (`step_code.py:109`), so its label should say so too.
   - The y-axis has no thousands separators (37500, 35000, …).
   - Otherwise the figure is readable: axes are labelled, the legend is clear, and it matches daily_adults.csv.
   - Note: in one_wave, the smooth curve lies above the 97.5% line on 106 days. This is real (the random runs are shifted down by about 7%) and is not an error.

7. **The ORDER-line exclusion is safe for "add a step at the end", but run.py does not check ORDER against DEPENDS (minor; latent; nothing affected now).** I tested this on copies:
   - **Reordering** is not detected (correct, because ORDER does not change any step's outputs). But if ORDER is not in dependency order, one run leaves stale results that are labelled "up to date". Test: ORDER = S01, S04, S02, S03, then edit S02. In run 1, S04 printed "up to date" and S02/S03 reran. Only run 2 reran S04.
     - Before this change, the same order problem existed. Editing ORDER simply reran everything.
     - Suggested fix: one check in `main()` that each step's DEPENDS appear earlier in ORDER.
   - **Removing** a step that a later step depends on gives a raw `KeyError: 'S02_temperature_fit'` (`run.py:236`), not a clear message.
   - **Format.** The exclusion matches only a single line that starts with `ORDER =` (`common.py:173`). If ORDER is split over several lines or written `ORDER=[`, it is no longer excluded, and every step reruns. That is safe, but surprising.
   - Also, any code placed on the ORDER line would be invisible to change detection.
   - It would help to add one line to research_steps/README: "keep ORDER on one line, in dependency order".

8. **The S04 notebook output shows a temporary path (nit).** `notebooks/S04_mosquito/S04_mosquito.ipynb`, figure cell: it prints `/tmp/stepnb_45lxvj8k/outputs/...`. S03 already did this before this change.

9. **N_DAYS and the start date are hard-coded (minor; latent).** `step_code.py:12,86`: N_DAYS = 1096 and the dates start on 2022-01-01. S04 does not depend on S01, so if the data file's date range ever changed, S04 would not notice. Also, `per_day`/`floor` saving assumes that `dt_hours` divides 24. Neither is wrong now.

10. **Note for S05 (noise split) (minor; latent).**
    - In src one_wave, `stochastic_temp` switches A **and** ε_d on and off together.
    - S04 has separate `random_T` and `random_dn`.
    - To reproduce notebook 06 / docs/04 case 2 ("random temperature only", −7.07%), S05 must call `random_T=True, random_dn=True, random_mosq=False`.
    - The `simulate` docstring should say this.

## Pending records (not yet done; must be done before commit)

11. `research_steps/S04_mosquito/checks/` is empty, but README §7 points to it. The verifier report (this file) and the supervisor report must be added. An empty folder is not tracked by git.
12. `PROGRESS.md` still lists S04 as "next" (line 75), and the meeting log has no 2026-12-13 S04 entry.
13. `docs/00_progress_flowchart.md` box 5 ("built; rerun after fix") and table row 5 ("Next: box S04") need updating.
14. `docs/07_project_timeline.md` has no S04 entry.
15. `DECISIONS.md` needs entries for:
    - the fingerprint change (run.py hashed without its ORDER line);
    - possibly problem 2 (hourly A step in S04).

    P8 should also mention the two_waves day-night rounding (problem 3).

Overall verdict: the code is correct. S04 reproduces both references exactly when given the same parameter values, and none of the problems above changes a scientific number. Fix the documentation items (1–4) and the pending records (11–15) before commit.

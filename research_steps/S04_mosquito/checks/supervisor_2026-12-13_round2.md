# Supervisor round 2: S04_mosquito, 2026-12-13

Scope: my round-1 fix list (`/tmp/audit/21_supervise_S04.md`, "Ordered fix list" 1–8, all approved by Anusha, plus the professor point) against the uncommitted work. I changed nothing in the repo. All tests ran on a fresh copy in `/tmp/sup22/repo`.

## What I ran

- **run.py on the copy:** every step is "up to date" (S01 `58bd01b8…`, S02 `c55948e7…`/`c7b4f445…`, S03 `6a8a7122…`/`df1ef404…`, S04 `cecd2258…`/`887606ee…`). Nothing changed.
- **S01–S03 vs HEAD:** every tracked output file other than manifest.json (results.json, CSVs, PNGs) is byte-identical to HEAD. The only changes are the manifests, the README tables (commas only) and the notebooks (the new common.py/run.py code).
- **Archive folders 1657\*:**
  - S01–S03: identical to the current outputs.
  - S04: runs.csv, daily_adults.csv and the `runs` list in results.json are identical. Only the summary format (float → int, min/max split) and adults.png (labels) differ, as expected.
- **`tools/verify_notebooks.py notebooks/S0*/S0*.ipynb` on the copy:** ALL NOTEBOOKS OK (S04 17 s). In S01–S04, every `%%writefile` cell is identical to its repo file.
- **README tables S01–S04:** I regenerated the expected table from each results.json with the new comma rule. All 88 rows match. Each fingerprint matches its manifest. Commas appear only on real counts (1,096; 1,088; 1,087; 1,026; 1,095; and the S04 counts). No year or other value is affected.
- **check_order on copies:**
  - S04 before S02 → "S04_mosquito uses S02_temperature_fit, so S02_temperature_fit must come before S04_mosquito in ORDER".
  - S02 removed → "S03_temperature_check uses S02_temperature_fit, which is not in ORDER".
  - Step listed twice → "a step is listed twice in ORDER: […]".
  - ORDER split over 2 lines → "ORDER must be written on one line".
  - Unchanged → up to date.
  - All messages are clear, and each stops before anything runs.
- **Recomputed (seed 1, 200 runs):**

  | Quantity | Track | S04 (hourly, full random runs) | S03 (daily step) |
  |---|---|---|---|
  | Mean 95% width of the daily-mean temperature band | one_wave | **8.909 °C** | **9.435 °C** |
  | Mean 95% width of the daily-mean temperature band | two_waves | **5.961 °C** | **6.206 °C** |
  | Highest / lowest daily mean temperature | one_wave | **40.604 / 12.854 °C** | – |
  | Mean adults M, seed 1 | one_wave | 32,738.1142 | – |
  | Mean adults M, seed 1 | two_waves | 33,012.3881 | – |

  - The doer's 8.91 / 9.44 and 5.96 / 6.21 °C are correct. My round-1 value of 8.98 was computed without mosquito noise, which changes the random draws. 8.91 is the right number for the real S04 runs.
  - The doer's 40.6 °C is correct.
  - The two_waves gap: 5.961 / 6.206 = 0.961, so "4%" is right.
  - Mean adults M matches runs.csv.
- **Figures:** I looked at both adults.png files.
  - The labels read "95% band (200 random runs, seed 1)", "Average of random runs (seed 1)" and "Smooth run".
  - The y-axis has thousands commas.
  - Axes are labelled and the title matches S03's style. No extra notes.
- **Rules:**
  - "the old method name" in changed or new files: only in the DECISIONS C6 rule line, plus a chance match inside base64 PNG data in the S04 notebook (not text). In the checks/ copies it is replaced with "the old method name", and they are otherwise identical to the round-1 reports.
  - "guessed": only where the banned-word rule is quoted in the checks/ reports.
  - `nn` variable: none.
  - `__pycache__` is git-ignored.
- **Protected files:** src/ and notebooks 01–11 are unchanged. In docs/01–12, the only change is the one appended line 58 in docs/07, which the save workflow requires. docs/00 is the flowchart.

## Each approved fix

| Fix | Status | Notes |
|---|---|---|
| 1. Code: item 7 check_order | Done, correct | Tested above. See nit N1. |
| 1. Code: item 6 figure | Done, correct | |
| 1. Code: item 5 ints + min/max split | Done, correct | Also shown with commas through `common.fill_readme`. |
| 1. Code: item 10 docstring | **Not done** | The `simulate` docstring still lacks the note for S05 (see R1). |
| 2. README §2 "box 5" | Done | |
| 3. A_temp vs A in README §3 | Done | §1 keeps A = aquatic. |
| 4. README §3 equations | Done, with one gap | δ(T) is written with T, but the code uses x = max(T, 0) (see R4). Everything else matches step_code.py exactly: θ, μ_a, μ_m, the λ's, the shared dW2, clipping, the Eq. 12 hourly step with the signed ±0.1 limit, the exact OU step, ε_d, B, θ_1/θ_2, k, C, Δt, start values and saving. |
| 5a. README §8 two_waves rounding line | Done, correct | |
| 5b. README §8 hourly line | Done, partly | It does not say that S04 ignores `temperature_dt_days`. That was the verifier's actual point (see R2). |
| 5c. DECISIONS P11 | Done, accurate | The numbers check out. The A9 scope is stated correctly, and docs/02 §4 does say "Δt = 1 day for A". |
| 5d. P8 clause (notebook 11 rounded day-night values) | **Not done** | P8 is unchanged (see R3). |
| 6. DECISIONS P12 + archive note | Done, with small wording issues | See R5 and N1. |
| 7. Records | Done | checks/ copies, PROGRESS Done row, next steps and the professor point, flowchart box 5 and row 5, timeline 58. All numbers are correct: −7.15% = 32,738.11/35,257.70 − 1; −3.65% = mean(33,012.39; 32,967.04; 33,015.82)/34,247.21 − 1. 7 April / 7 October are the zero crossings t = 96.6 and 279. |
| 8. Relative figure path in notebooks | **Not done** | S03 and S04 notebooks still print `/tmp/stepnb_…/outputs/…` (see R6). |
| Professor point | Done (PROGRESS next steps item 2) | Accurate. |

## Remaining items (exact)

- **R1. step_code.py `simulate` docstring:**
  - Add: "src one_wave `stochastic_temp=True` = `random_T=True, random_dn=True` here; notebook 06 case 2 ('random temperature only') = `random_T=True, random_dn=True, random_mosq=False`."
  - Optionally, also change "A of Eq. 4" to "A_temp" in the same docstring.
- **R2. README §8 hourly line:** add "S04 does not read `temperature_dt_days`, so changing that setting changes S03 only." Add the same clause to P11.
- **R3. DECISIONS P8:** append one clause, for example: "notebook 11 / `src/two_waves_model.py` use the day-night values rounded to 6 decimals; S04 uses S02's full values, so two_waves differs from notebook 11 only in the 4th decimal."
- **R4. README §3 δ(T):** write "δ(T) = 10⁻⁶ + 9.531 x^7.084 / (22.55^7.084 + x^7.084), x = max(T, 0)".
- **R5. Archive note 3 and research_steps/README:**
  - Archive note 3 says the 1657\* results are "identical to the current ones". For S04, change this to: "same numbers; the S04 folders have the old figure labels and number format".
  - Add the requested half-sentence under "How it works": "keep `ORDER` on one line and in dependency order (run.py stops with a message otherwise)".
- **R6. `tools/build_step_notebooks.py`:** in the figure cell, print `os.path.relpath(f, common.OUT_BASE)` instead of `f`. Then rebuild the notebooks and rerun verify_notebooks.

R1 changes step_code.py, so S04 reruns once (both tracks). Expect new S04 archive folders, which need one more archive-note line (identical results). R2–R6 are text and tooling only. None changes a scientific number.

**Nits (optional; do them only together with R1 to limit reruns):**
- **N1.** check_order looks for lines starting with `'ORDER'`, but the fingerprint leaves out lines starting with `b'ORDER ='`. Tested: a one-line `ORDER=[...]` passes the check but is not left out of the fingerprint, so S04 reran. That is safe, but it contradicts P12 ("adding a step does not rerun"). Fix: in check_order, require `l.startswith('ORDER = [')`. This edits run.py outside the ORDER line, so every step reruns once.
- **N2.** Flowchart box 5 and row 5 say "checks in progress". After the supervisor's sign-off, change them to "checked".
- **N3.** P11 and P12 "Who decided": "Claude (verifier/supervisor round 1)". Anusha approved these fixes, so "Claude (round-1 checks), approved by Anusha" would be more accurate.
- After the fixes, copy this report into `research_steps/S04_mosquito/checks/supervisor_2026-12-13_round2.md`, with the banned word replaced as in round 1.

## Verdict

The work done is correct. I confirmed every number independently, the S01–S03 outputs are unchanged, run.py is up to date, and the notebooks pass. However, three approved fixes are missing (R1, R3, R6), and three are incomplete (R2, R4, R5).

**NOT READY.** Remaining: R1, R2, R3, R4, R5, R6 (above). After them: rerun `python research_steps/run.py` (S04 only reruns for R1), `python tools/build_step_notebooks.py`, `python tools/verify_notebooks.py notebooks/S0*/S0*.ipynb`, and confirm that the S04 runs.csv/daily_adults.csv are byte-identical. Then a short supervisor confirmation, then commit.

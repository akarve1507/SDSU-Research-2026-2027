# Supervisor report: S04_mosquito (new step box), 2026-12-13

Scope: verifier report `/tmp/audit/20_verify_S04.md` and the uncommitted work (`git status`). I edited nothing in the repo; all tests ran on copies in `/tmp/sup21/`.

## My own checks

- **Code.** I read `research_steps/S04_mosquito/step_code.py` line by line against `src/mosquito_combined_model.py` (cells M1–M2) and `src/two_waves_model.py` (`simulate_mosquito`). The following are the same as the references:
  - the four rate formulas and their constants;
  - the λ's, the shared dW2, clipping at 0;
  - the Eq. 12 hourly step with the |sin| ≥ 0.1 rule, and the draw order (A_temp, then ε_d);
  - the exact OU step for X, the start values, the warm-up, and end-of-day saving.
- **No NaN risk.** μ_a(T) has no real roots (minimum 0.0132 on −10…50 °C) and μ_m(T) > 0 for every T, so √λ3 and √λ4 are always defined. For 200 runs with seed 1, no NaN appears, and min M is 11,003 (one_wave) and 14,972 (two_waves).
- **Numbers.** I reran S04 seed 1 independently: M = 32,738.114 (one_wave) and 33,012.388 (two_waves). These are the same as runs.csv. runs.csv / README agree with docs/04 §4 (35,258; 9,851; 30,468 / 38,685; 32,738) and with `figures/two_waves_track/B_mosquito_runs.csv` to the 4th decimal (see item 3).
- **Framework.** I applied the item-7 fix (below) to a copy and ran `run.py` with `RESEARCH_ROOT` set to the copy.
  - Every step reran once, because run.py changed. All results.json, runs.csv and daily_adults.csv files are byte-identical to the repo.
  - On the second run, everything was up to date.
  - The new check stops, with a clear message, on these three cases: a wrong order, a missing dependency, and a step listed twice.
- **Rules.**
  - No "the old method name", "guessed" or `nn =` appears in any changed or new file, notebooks and archives included.
  - The figure titles follow S03's style ("…, track X"), so they are not extra notes under H2. README §8 "Notes" is a standard box section.

## Verdict on each verifier item

| # | Real? | Rank | Changes a scientific number? |
|---|---|---|---|
| 1 | Yes | Must fix before commit | No |
| 2 | Yes, and it also conflicts with DECISIONS A9 as written ("1-day step") | Must fix before commit (record only) | No |
| 3 | Yes (I confirmed the constants in `src/two_waves_model.py:21`) | Should fix | No (4th decimal, already explained) |
| 4 | Yes | Should fix | No |
| 5 | Yes | Optional (cosmetic) | No (results.json changes from float to int) |
| 6 | Yes | Should fix (label is misleading) | No |
| 7 | Yes (latent) | Should fix; do it now, with the other code fixes, so there is only one full rerun | No (tested: outputs identical) |
| 8 | Yes (cosmetic; was there before, in S03) | Optional | No |
| 9 | Yes (latent) | Optional | No |
| 10 | Yes | Should fix (docstring only) | No |
| 11–15 | Yes; all still pending (PROGRESS.md "Next steps" item 1 "commit and push S01–S03" is also already done: commit 942186d) | Must fix before commit | No |

### Details and exact fixes

**1. Flowchart box number.** `research_steps/S04_mosquito/README.md` §2: replace "This is box 2 of the flowchart" with "This is box 5 of the flowchart". In `docs/00_progress_flowchart.md`, box 5 is "Mosquito model". The S01–S03 READMEs do not give a box number, so there is nothing else to align.

**2. Hourly step for A in one_wave.**
- Add one line to README §8: "one_wave: S04 steps A_temp (Eq. 12) every hour, as `src/mosquito_combined_model.py` does; it does not read `temperature_dt_days` (S03's daily step), so changing that setting does not change S04."
- Add DECISIONS **P11**: "S04 couples temperature and mosquitoes at the hourly step (`mosquito.dt_hours`). For one_wave, Eq. 12 for A_temp is also stepped hourly, as in `src/mosquito_combined_model.py` and docs/04 §3. A9's 1-day step applies to the temperature check (S03) only. | Reason: reproduce docs/04 exactly; the coupled model needs hourly temperature."
- Supervisor's extra check (for information; not to be quoted unless the doer recomputes it): the mean 95% width of the daily-mean temperature band, seed 1, 200 runs, without mosquito noise, is:
  - one_wave: 8.98 °C (S04, hourly) vs 9.44 °C (S03, daily);
  - two_waves: 5.96 vs 6.21 °C.

  Both tracks narrow by about 4–5%, and two_waves has no Eq. 12. So the gap comes mostly from averaging 24 hourly values, not from the step size. The S03 check still describes the process S04 uses well.

**3. two_waves 4th-decimal gap.** Add to README §8: "two_waves uses S02's full-precision day-night values; notebook 11 (`src/two_waves_model.py`) used them rounded (3.858957, 0.277695, 0.883995). With the rounded values S04 matches notebook 11 exactly; with the fitted values the means differ only in the 4th decimal (smooth 34,247.2113 vs 34,247.2111)." Add the same point in one clause to the P8 note in DECISIONS.

**4. README equations.** Write out in §3, next to the existing lines:
- δ(T) = 1e-6 + 9.531 x^7.084 / (22.55^7.084 + x^7.084), with x = max(T, 0);
- θ(T) = 1e-6 + 8.044e-5 T (T − 11.386) √(40.1461 − T) for 11.386 ≤ T ≤ 40.1461, and 1e-6 outside;
- μ_a(T) = 2.914 − 0.4986T + 0.03099T² − 8.236e-4 T³ + 7.975e-6 T⁴;
- μ_m(T) = 0.1901 − 0.0134T + 2.739e-4 T²;
- k = 0.5, C = 10,000 (settings), Δt = 1 hour;
- one_wave Eq. 12 step: A_temp ← A_temp + [r_m ε̄_m sin θ_m − r_m A_temp + ω A_temp cos θ_m / s] Δt + σ_m √Δt ξ, where s = sin θ_m with |s| raised to at least 0.1;
- two_waves: X ← e^{−rΔt} X + σ √((1 − e^{−2rΔt})/(2r)) ξ;
- ε_d ← ε_d + r_d(ε̄_d − ε_d)Δt + σ_d √Δt ξ.

**New item A (missed by the verifier; should fix, README only).** README §3 uses the letter **A** for two different things: the one_wave temperature part ("seasonal part T_m + A, A from docs/02 Eq. 12") and the aquatic mosquitoes ("λ2 = θ(T)A"). The code keeps them apart (`Atemp` vs `A`), and docs/04 uses A_temp / A_aq. Fix: write **A_temp** for the temperature part everywhere in §3 (and in §1 keep "A = aquatic").

**5. Number format.** Simplest fix in `step_code.py` `summary`:
- use `int(round(x))` for the five counts, instead of `round(x, 0)`;
- split the last row into two int entries: `'smooth run: lowest daily M'` and `'smooth run: highest daily M'`.

The README then shows 35258, not 35258.0. That is consistent, but it has no separator; adding separators would need a change in `common.fill_readme` and is not worth it.

**6. Figure labels.** In `step_code.py`:
- change the line label to `f'Average of {m["runs"]} random runs (seed 1)'`;
- add `ax.yaxis.set_major_formatter(matplotlib.ticker.StrMethodFormatter('{x:,.0f}'))`, with `import matplotlib.ticker` placed with the other imports in `run()`.

**7. ORDER checks.** Add this to `research_steps/run.py`, before `main()`. I tested it on a copy.

```python
def check_order(mods):
    """ORDER must list each step once, after every step it DEPENDS on, and stay on one line (see common.fingerprint)."""
    lines = [l for l in open(os.path.abspath(__file__)) if l.startswith('ORDER =')]
    if len(lines) != 1 or not lines[0].rstrip().endswith(']'): sys.exit('run.py: keep ORDER on one line, as ORDER = [...]')
    if len(set(ORDER)) != len(ORDER): sys.exit(f'run.py: a step is listed twice in ORDER: {ORDER}')
    for i, s in enumerate(ORDER):
        for d in mods[s].DEPENDS:
            if d not in ORDER: sys.exit(f'run.py: {s} needs {d}, which is not in ORDER; add {d} before {s}')
            if ORDER.index(d) > i: sys.exit(f'run.py: {s} needs {d}, so {d} must come before {s} in ORDER')
```

Then, in `main()`, directly after `for s in ORDER: mods[s], paths[s] = load_step(s)`, add `check_order(mods)`.

- Add to `research_steps/README.md` under "How it works": "Keep `ORDER` in `run.py` on one line and in dependency order (run.py stops with a message otherwise)."
- Side effect: run.py changes, so every step reruns once. I tested this: results are identical. Make all code fixes (5, 6, 7, 10) together, then run `run.py` once. Extend "Archive note 2" to name the third set of archive folders this creates (never delete them).

**8. Temporary path in notebook output.** In `tools/build_step_notebooks.py`, the figure cell should print the path relative to the output base, e.g. `print(os.path.relpath(f, common.OUT_BASE))`. This is optional and affects S03 and S04.

**9. Hard-coded N_DAYS and start date.** This is optional. The simplest guard is two asserts at the start of `simulate`:
- `assert 24 % m['dt_hours'] == 0`;
- `assert float(W).is_integer()`, because the end-of-day save needs both.

Leave N_DAYS as it is, since S01 shows 1,096 days from 2022-01-01.

**10. Docstring.** Add to the `simulate` docstring: "src one_wave `stochastic_temp=True` = `random_T=True, random_dn=True` here; notebook 06 case 2 ('random temperature only') = `random_T=True, random_dn=True, random_mosq=False`."

**11–15. Records.**
- Copy `/tmp/audit/20_verify_S04.md` and this file into `research_steps/S04_mosquito/checks/` as `verifier_2026-12-13_S04_round1.md` and `supervisor_2026-12-13_S04_round1.md`, matching S03's naming.
- PROGRESS.md "Next steps": mark item 1 (S01–S03 commit) as done and S04 as done; S05 and S06 come next. Add a 2026-12-13 meeting-log/progress line for S04.
- docs/00_progress_flowchart.md: box 5 should read "S04 built for both tracks", and table row 5 should read "S04 built (both tracks); research_steps/S04_mosquito". Keep it 🔄 until S05–S06.
- docs/07_project_timeline.md: add entry 58 for S04.
- DECISIONS: add P11 (item 2), and the fingerprint change (P12: "run.py is fingerprinted without its ORDER line; run.py checks ORDER against DEPENDS"). Add the item 3 clause to P8.

## New item B (missed by the verifier; information, no code change)

The one_wave figure shows the known sin θ_m = 0 problem (audit A1, DECISIONS A8/A9/P7) clearly:
- The lower edge of the 95% band drops sharply right after early April and early October. Those are the zero crossings of sin θ_m, at t ≈ 96.6 and 279 with φ_m = 268.4.
- The daily mean temperature in the 200 runs (seed 1) reaches 40.6 °C (lowest 12.9 °C). This is above θ's upper limit of 40.15 °C.

The two_waves track has neither feature. S04 copies src exactly, so this is not a code error. But it affects how S05 and S06 compare the tracks. Recommend one line in PROGRESS.md, under items to show the professor, and **not** in README §8 (H2). Nothing to fix now.

## Ordered fix list

1. Code fixes together in one edit, then one run:
   - **item 7:** `check_order` in run.py, plus the research_steps/README line;
   - **item 6:** figure labels and y-axis separators;
   - **item 5:** int summary values and min/max split;
   - **item 10:** docstring;
   - **(optional) item 9:** asserts.

   Then `python research_steps/run.py` (all steps rerun; outputs must stay identical), `python tools/build_step_notebooks.py`, and `python tools/verify_notebooks.py`. Check that runs.csv / daily_adults.csv are byte-identical to the current ones. (Must fix: 7 and 6; should fix: 5, 10.)
2. **Item 1:** README §2 "box 5". Must fix.
3. **New item A:** A_temp vs A in README §3. Should fix.
4. **Item 4:** write the rate formulas, the Eq. 12 step, the OU step, k, C and Δt in README §3. Should fix.
5. **Items 2 and 3:** README §8 lines. DECISIONS P11 (hourly step; A9 refers to S03 only) and the P8 clause (rounded day-night constants in notebook 11). Must fix.
6. **Item 7 record:** DECISIONS P12 (ORDER line out of the fingerprint, ORDER checked against DEPENDS). Extend Archive note 2 to cover the third rerun. Must fix.
7. **Items 11–15:** checks/ files, PROGRESS.md (including marking the S01–S03 commit done and new item B as a point for the professor), flowchart box 5 and row 5, docs/07 entry 58. Must fix.
8. **(Optional) item 8:** relative figure path in `tools/build_step_notebooks.py`. Rebuild the notebooks.
9. Round-2 verification:
   - verify_notebooks;
   - numbers in the README vs results.json vs docs/04 §4;
   - search for the old method name, "guessed" and `nn`;
   - look at both adults.png files.

   Then the supervisor confirms, and then commit and push.

No fix changes any scientific number. The S04 code is scientifically correct and reproduces both references.

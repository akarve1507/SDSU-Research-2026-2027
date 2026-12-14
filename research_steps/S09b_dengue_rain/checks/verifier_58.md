# Verifier 58: S09b_dengue_rain (rain test, way A), uncommitted work on top of d71f7c2

Verifier only; nothing was changed in the repo.

## What was checked
- `git diff d71f7c2 -- research_steps/S09_dengue_model figures/S09_dengue_model` is empty: S09 is unchanged. Nothing was deleted (no `D` in git status). Earlier S09b runs are in `figures/S09b_dengue_rain/archive/`.
- `python research_steps/run.py` (RESEARCH_QUICK not set): all 21 step/track items are up to date, including S09b one_wave `1219c06854179c52` and two_waves `f962bd1bd29f0ebc`.
- `python tools/verify_notebooks.py notebooks/S09b_dengue_rain/S09b_dengue_rain.ipynb`: ALL NOTEBOOKS OK (2 min 8 s, fast mode).
- Both figures for both tracks were looked at.
- Rules: no "[old method name]" and no "guess" in the new files or the diff; no `nn` variable; the figures carry no extra captions or notes.

## 1. simulate(): S09b compared with S09
Read line by line, the two are the same except for C(t). That covers the 17 events, the sqrt(rate) dW terms, clipping, imports, the one-wave and two-wave temperature, eps_d and the warm-up. The other differences are intended:
- The start state is A = Ms = C0·fac(day −W)/2 (S09: C/2). This matches the C used on that first day.
- A/C is also recorded (`fill`).

Numerical check: the S09b coarse-grid losses at w = 0 equal the S09 coarse-grid losses at the same (C/N_H, s0) points exactly (relative difference 0.0, 1,800 rows per track). At w = 0, L has no effect (one unique loss per point).

Rain window, checked numerically:
- R_L on 1 Jan 2022 equals the mean of 19–31 Dec (2022 values standing in for 2021) plus 1 Jan 2022.
- Day 500 and warm-up day −1 also match.
- Normalisation is over 2022–2024 (`rl[W:]`).
- The floor is 0.01.
- At hour n the day index is n // 24, which is row (day −W + n//24) of RL. This is correct.

## 2. Fit logic
The fit logic is correct:
- Coarse grid: 25 × 9 × 5 × 4.
- Best-per-w table: taken from the coarse grid, minimum over C0/N_H, s0 and L.
- Refine: 15 × 15 over C0/N_H and s0, one coarse step on each side, at the best w and L.
- ρ: S09's closed form (at most 1).
- Training weeks: full weeks whose last day is in 2022–2023, minus weeks with a missing day. The 2024 weeks are not in the fit.
- Temperature: `params_without_test_year`.

## 3. Temperature check
- **R0 shape.** The paper's constant-T R0 (p. 13–14) is
  R0² = D·E·γm·γh / [μm(γm+μm)(γh+μh)(αh+μh)], with D = bβm·Ms*/H*, Ms* = θ·A*/μm, A* = C(1 − 1/RM) and E = bβh.
  With A* = C this gives R0² ∝ βh·βm·γm/(γm+μm)·θ/μm². So the formula is a fair shape.
  I recomputed it with the factor (1 − 1/RM), where RM = kδθ/(μm(θ+μa)). That factor is 0.94–0.99 over 18–34 °C. The shape changes by at most 0.003, and the peak stays at 27.5 °C.
- **γ_m.** Eq. 2.6 is γm = (1/a0γm)·e^(a1γm·T). Table 2.1 gives a0γm = 5×10⁴/3 and a1γm = 0.0768. At 28 °C this gives 1/γm = 1,940.6 days, so "about 1,941 days" is a correct literal reading. The question in Q19 is reasonable.

## 4. Numbers
All checked against results.json and the CSVs:
- README §6 table: auto-filled and matches.
- §8 notes 1–5: correct. This includes:
  - 52,532 → 52,460, 41,677 → 41,646 and 43,845 → 43,643 (the largest drop is 0.46%);
  - w = 0.25 and L = 14 everywhere except one_wave cases_corrected (w = 0);
  - the 2023 peaks: 17 Nov (two_waves) and 22 Dec (one_wave);
  - 2024 correlation negative everywhere;
  - A/C min/mean/max. Re-simulated for one_wave Dhaka: 96.4% of days are in [0.97, 0.99] and 0.9% are above 1;
  - the A/C maximum of about 1.4;
  - 29.4–30.6 °C in April–September, with suitability 0.77–0.91;
  - October 28.5 °C (0.97);
  - 27.5 °C and 1,941 days.
- S01 T_mean equals (temp − 32)·5/9, and the monthly means match `monthly_suitability.csv`.
- P25, Q19, Q20, PROGRESS row 9b and docs/07 item 68 are consistent with these values.
- **Rain units.** "Probably inches" is reasonable. The data file's `temp` column is in °F (mean 80.8, maximum 92.8), so the file is in US units. Yearly rain is 57.7 / 66.5 / 74.6, which is 1,465–1,895 mm if in inches; that is plausible for Dhaka, while the same numbers in mm are not.

## Findings

### Must
None.

### Should
S1. **The cause of the late waves is stated as fact, and the monthly table does not fully support it.**
- Where: README §8.3 ("the timing is set by the temperature curves ... So the model spreads dengue best in October–November, whatever the rain"), PROGRESS 9b ("Reason: ..."), Q20 ("because ...") and docs/07 item 68.
- Problem 1: `monthly_suitability.csv` gives March 27.2 °C a suitability of **1.00**, the highest of all months. November is 0.96 and October 0.97. So by this measure March is as suitable as October–November, yet the model makes no March wave. The "best in October–November" sentence leaves out March.
- Problem 2: the peak time also depends on how slowly the epidemic grows. Only about 1.7% of exposed mosquitoes live to become infectious (γm/(γm+μm) ≈ 0.017; `temperature_suitability.csv`), and depletion of not-immune people plays a part too. No test separates these effects (for example, no run with the rates held at a constant temperature).
- Problem 3: the suitability is worked out at the daily mean temperature. The model uses hourly temperature, and on hot afternoons the temperature goes above the 32.46 °C cut-off of βh.
- Suggestion: call it a "likely reason" / "one possible reason", mention March, and keep Q20 as a question.

S2. **The "with rain vs without rain" loss comparison is coarse-grid only, and against S09's own finer fit rain gives no gain.**
- The 0.5% figure compares the coarse best at w = 0 with the coarse best at w > 0. Only the chosen w is then refined.
- Refined S09b losses compared with the S09 fits (no rain, finer 49 × 17 grid plus refine):

  | Track, column | S09b (refined) | S09 |
  |---|---|---|
  | one_wave Dhaka | 52,449 | 52,458 |
  | one_wave corrected | 55,009 | 54,987 |
  | two_waves Dhaka | 41,331 | 41,372 |
  | two_waves corrected | 43,445 | 43,347 |

- In two of the four cases the S09b fit (with rain) has a **higher** training loss than S09 without rain. This supports "rain hardly changes the fit", but the "at most 0.5% lower" wording should say "coarse grid", or quote the S09 comparison.
- The choice of w = 0.25 over w = 0 is within the grid resolution. Both w = 0.25 and L = 14 sit at the edges of the grids (smallest non-zero w, shortest window).

### Low
L1. When w = 0 the window L has no effect, but `rain_weight_comparison.csv`, `fitted_values.csv`, results.json ("0 / 14") and the one_wave cases_corrected figure title ("w = 0, window L = 14 days") still show L = 14. Use "–" or "not used".

L2. README §3.2 says "June 2022: 13 in total, about 330 mm". The real value is 13.456, which is about 342 mm. Write "about 13.5 in, about 340 mm".

L3. In tracker R-E4, the appended text "Q4, Q17 Rain test S09b ..." has no full stop between "Q17" and "Rain".

L4. P25 says "w and L fitted with the S09 values". "Fitted together with C0/N_H, s0 and ρ, as in S09" would be clearer.

L5. In README §8.3, "so rain does change the number of mosquitoes" is correct but reads oddly after "almost always full". Suggested wording: "so the mosquitoes follow C, and rain does change their number".

L6. The 2024 predicted total moves further from the real total with rain. For one_wave Dhaka the coarse best is 36,977 at w = 0 and 24,842 at w = 0.25 (real 38,546). This is not mentioned; it would support the honest conclusion.

## Verdict
The code, the split, the S09 identity and every quoted number are correct, and the rules are met. Two Should items are about wording: S1 (the cause of the late waves is overstated and leaves out March) and S2 (the loss comparison is coarse-grid only; against S09's finer fit, rain gives no gain).

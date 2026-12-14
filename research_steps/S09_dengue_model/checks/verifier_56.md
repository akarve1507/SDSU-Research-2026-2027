# Verifier 56: S08 extras and S09 full dengue model (work since b56ed6f)

Verifier only; nothing was changed in the repo. The run.py and notebook checks ran on a copy (/tmp/vrepo) with RESEARCH_QUICK and RESEARCH_OUT unset.

## Checks that passed
- **S09 equations against Vaidya & Wang Eq. 2.1 and Table 2.1** (references/VaidyaWang_2021_PeriodicDengueModel_DCDSB.pdf):
  - All 16 flows match the paper, with the right signs and the right compartment losing or gaining: eggs kδ(1−A/C)N_M; θA; μ_aA; bβ_m Ms Hi/N_H; γ_m Me; μ_m on Ms, Me, Mi; Λ_h; bβ_h Hs Mi/N_H; γ_h He; α_h Hi; μ_h on each human group.
  - N_H is the current Hs+He+Hi+Hr, as in Eq. 3.1.
  - Rate formulas match: γ_m = e^{0.0768T}/(5×10⁴/3); β_m = 10⁻⁶ + T⁷/(18.9871⁷+T⁷), with a_βm = 0 so max(T,0) is right; β_h = 10⁻⁶ + 1.044×10⁻³ T(T−12.286)√(32.461−T) on [12.286, 32.461], otherwise 10⁻⁶.
  - Values match Table 2.1: b = 0.1, γ_h = 1/10 = 0.1, α_h = 0.1, μ_h = 4.22×10⁻⁵, k = 0.5.
  - max(1−A/C, 0) and Λ_h = μ_h N_H are declared as Claude's choices.
  - μ_a and μ_m stay positive for all T (minimum 0.013 and 0.026), so √rate is never NaN.
- **Random version:** each of the 17 events (16 + imports) gets one N(0,1)·√dt draw. The same f[k] is subtracted from the compartment it leaves and added to the one it enters. Births and deaths each touch one compartment. This is correct and consistent with S04. The temperature noise is identical to S04.
- **Closed-form ρ:** the loss is L = ρΣx − 2√ρΣ√(xy) + Σy. It is convex in √ρ, so √ρ* = Σ√(xy)/Σx and clipping √ρ at 1 is the correct constrained optimum.
- **Weeks and train/test split:**
  - Missing days: dhaka has 8, corrected has 9 (2023-01-11, 2023-02-16(+17), 2024-07-18..23). Weeks containing them are dropped.
  - 102 training and 50 test weeks per column.
  - Week 156 (4 days) is excluded from the fit and the scores.
  - No 2024 dengue data enters the fit; the week ending 5 Jan 2024 goes to the test set.
  - I recomputed the real totals 148,912 / 38,546 and 157,091 / 41,698 and the real peak weeks; all match.
- **Grid and refine:** 49×17 coarse grid, then 15×15 between the neighbours of the best coarse point, with edge-safe indexing. Archive runs confirm the 4–64 → 4–256 widening (the earlier run's best was 63.37 near the 64 edge). An earlier archived run with ρ = nan is correctly archived.
- **S08:**
  - Main results are unchanged. Against both the archived run and `git show b56ed6f`, every summary key is identical except "seconds to make the path bank" (timing only). `training_runs.csv` final losses, `check_vs_monte_carlo.csv` and `regression_ttest.csv` are byte-identical.
  - The new numbers (94.37/90.8/86.78, 98.3; 95.14/91.21/86.9, 19.5) match `results.json`.
  - z values are correct. The hidden-layer table reuses run 0 for 3 layers, as stated.
- **Numbers in S09 README §6/§8, PROGRESS, tracker, DECISIONS and docs/07:**
  - All checked against fitted_values, scores, band_coverage, import_sensitivity and fit_valley.
  - §8.2 peaks (17 Nov, 22 Dec, 28 Jul) match.
  - §8.3 "about 13,000 / 24,000 / 38,500" matches scores (12,823 / 24,217 / 38,546).
  - §8.5 import direction matches, and 1/day has the lowest training loss on both tracks and both columns.
  - "Within about 6%": the maximum loss / best loss is 1.040 on one_wave and 1.058 on two_waves.
  - N_H arithmetic is correct: 5,979,537 + 4,299,345 = 10,278,882.
- **Pipeline and notebooks:**
  - `python research_steps/run.py` reports every step "up to date" for both tracks.
  - `python tools/verify_notebooks.py notebooks/S*/S*.ipynb` gives ALL NOTEBOOKS OK (5 min 46 s).
- **Rules:**
  - "[old method name]" appears only in the DECISIONS C6 rule line; a notebook hit was a false match inside base64 image data.
  - No "guess", no `nn` variable, no cot form.
  - Nothing was deleted: the old README was renamed into `archive/`, and `explore_full_model.py` was kept.
  - Figures have only axes, titles and legends.

## Problems

### Must
1. **The imports value is wrong in the text.**
   - The code's import event is `imp * Hs / Nh` (step_code.py, event 16). With ι = 1, the real number of imports per day is 1 × (not-immune share). That is 0.20/day at the start on one_wave (s0 = 0.200) and 0.38/day on two_waves (s0 = 0.379), and lower after each wave.
   - These places all say "1 imported infection per day": README §3.3 ("ι = 1 imported infection per day"), README §3.8, DECISIONS P24 ("1 imported infection per day (0.1 and 10 checked)"), config comment, and `import_sensitivity.csv` column "imported infections per day".
   - The docstring contradicts itself: "`imports_per_day` people per day … (rate imports x Hs/N_H)".
   - Fix: either change the rate to ι (capped by Hs) or reword everywhere as "ι × Hs/N_H per day (ι = 1, about 0.2–0.4 per day)".
2. **"Mosquitoes per person (C / N_H)" is a mislabel.**
   - C is the aquatic carrying capacity (paper: "carrying capacity of the mosquito aquatic population"), not adult mosquitoes.
   - In this model adult females are about 3.5 × C (S04 smooth run: mean M 35,258 for C = 10,000; the model is linear in C). So the fitted 108.98 (one_wave) and 68.09 (two_waves) mean about 380 and 240 adult female mosquitoes per person.
   - The label appears in the README, the figure axis (`fit_loss_map.png`), CSV headers, P24, the tracker and PROGRESS.
   - The professor will read "109 mosquitoes per person" as adults. The real adult numbers are very high compared with usual field values, and that should be said rather than hidden by the label.
   - Fix: rename to "aquatic carrying capacity per person (C / N_H)" and report the resulting adult females per person.

### Should
3. **"Only the product … is fitted" is too strong** (PROGRESS item 9, tracker R-E4, Q17 "only the product … can be fitted").
   - The fit gives three values. ρ is well determined. Along the valley, the product C/N_H × s0 varies 21.5–24.0 (one_wave) and 24.7–27.2 (two_waves), not exactly constant.
   - README §8.1's wording ("only a combination of two values") is fine. Its "about 22–24" should be "about 21.5–24" (s0 = 0.2 row: 21.53).
   - The valley table and the 6% figure use the coarse grid only (ratio steps of about 9%), so part of the loss bumps (e.g. 1.040 at s0 = 0.75) is grid resolution. Say "coarse grid".
4. **The 2024 statement leaves out the random runs.**
   - README §8.3, tracker R-E4 ("2024 is predicted too small without randomness") and PROGRESS say 2024 is predicted too small.
   - That holds only without randomness. The mean of the random runs predicts 62,251 (dhaka) and 66,261 (corrected) on one_wave, which is larger than the real 38,546 and 41,698. two_waves gives 30,117 and 31,302.
   - The 2024 correlation is negative on both tracks (−0.13 to −0.58). This should be stated next to the coverage numbers.
   - one_wave's 48% coverage in 2024 comes from a very wide, almost flat band (see figure), not from a good prediction.
5. **The 2024 test is not fully out of sample.**
   - S09 uses `params_all_years`, so the temperature parameters were fitted including 2024. This is consistent with S04–S08, but S02 also provides `params_without_test_year`.
   - Either use those for S09, or add one sentence (README §3.6) that only the dengue values are fitted without 2024.
6. **Peak-week dates at year ends are not real peaks.**
   - The predicted 2022 peak (2022-12-30, both columns, one_wave) and 2023 one_wave (2023-12-22) fall in the last weeks of the calendar year. The yearly arg-max picks the rising edge of a wave that crosses into the next year.
   - README §8.2 ("peak late in the year") is still correct in spirit. But "22 Dec" should be described as "still rising at the end of the year", or the peak should be taken over a wave window.
7. **DECISIONS P23 "Who" column is stale.** It still says "Claude, under Anusha's autopilot instruction; to be reviewed by Anusha", although the row now says "decided by Anusha on 14 Dec". Update it to show Anusha's decision.

### Low
8. **Hourly clipping bias.** `acc += max(f[10] + f[16], 0)` clips each hourly increment, and `max(…, 0)` on compartments creates mass when a noisy outflow exceeds the stock. When He is small (troughs), the clipped hourly increments are biased upward, so the random-run mean in low weeks is slightly inflated. The effect is small at Dhaka's population size, but it could be mentioned in §3.7 or clipped only at the daily total.
9. **The last plotted week is partial.** In `cases_bands_95_90_85.png`, the last point (week ending 2024-12-31, 4 days) is plotted for both the real and the predicted lines, which gives a false drop at the right edge. Drop it from the plot or mark it.
10. **S09 README has no notebook note.** S08 README §8.7 says the step notebook's saved outputs come from a RESEARCH_QUICK run. S09 README has no such note, but its notebook was also built with the reduced grid and 4 runs. Add the same note.
11. **S08 one_wave figure.** In several stretches (Apr–Jun, Dec) the MINN 95% band is visibly narrower than the 64-path band. Band coverage is checked only on the 10 check days per year (94.4% for M), so it does not test those stretches. This is already partly covered by S08 §8.4; it could be noted next to the new coverage numbers.
12. **Small README §8.4 wording issue.** "The random runs cover only a small share of the real weeks": one_wave training coverage is 43% at 95%, so it is "less than half" rather than small. two_waves (22%) is small.
13. **The hidden-layer table is a single seed.** The 2-layer one_wave run has final loss 1.079 against 0.14–0.21 for the others, an outlier from one seed. The README says "one training run (seed 0)", which is fine; no conclusion about the best depth should be drawn from it.

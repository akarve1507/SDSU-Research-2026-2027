# Verifier 65: S09d (step 5 part b, fading immunity), vs commit 82ac716

Verifier only. Nothing was fixed.

## What passed

- **Code.** The patch adds event index 17 = `OMEGA_W * Hr` to `ev`. Hs gets `+ f[17]` and Hr gets `- f[17]`. The random version gets its own sqrt(rate) dW automatically, because noise is added for every row of `ev`. Each patch string is checked by `assert count == 1`. There is no other change to simulate(). `OMEGA_W` is looked up through the exec'd module dict, so it works both as an array of length G (the comparison grid) and as a scalar (the main run). A smoke run with the fitted values, with and without randomness, gave finite output. Warm-up-year infections were 0 for all fitted sets, so imports really start only at t ≥ 0.
- **Lifelong row = S09c 2022-start fit.** The lifelong row of `immunity_comparison.csv` matches `figures/S09c_dengue_mordecai/<track>/start_2022_fit.csv` exactly for both tracks and both columns: C/N_H, s0, reported share, loss (27,093.158 / 28,836.803 / 22,182.724 / 23,112.524), correlations, R² and totals.
- **S09c and S09 unchanged.** `diff -rq` of the S09c outputs against the archived previous runs shows only `manifest.json` differing (fingerprint, time, archive path). `git diff 82ac716` shows only the two S09c manifests changed. S09 code, figures and notebook are unchanged. Nothing was deleted (`git status` shows no D). The first S09d run is kept in `figures/S09d_dengue_waning/archive/`.
- **Pipeline.** `python research_steps/run.py` (RESEARCH_QUICK unset) reports every step up to date, including S09d (2e605d5c7a670f2c / 3a30fd2925e8fe6c).
- **Notebooks.** Both were rebuilt, and `verify_notebooks` (fast mode) gives S09c OK (143 s), S09d OK (190 s), "ALL NOTEBOOKS OK". There are no error outputs.
- **Rules.** There is no old four-letter method name, no "guess" and no `nn =` in the new code, notebooks, figures folder or added diff lines.
- **Reich et al. 2013** (J R Soc Interface 10:20130414, PMC3730691) is confirmed. The abstract says "substantial short-term cross-protection against other serotypes (approx. 1–3 years)", from a 38-year series of 12,197 serotyped infections at a Bangkok hospital. The results give a mean of 2.00 years (95% CI 0.75–3.10) for the fixed-duration model and **1.88 years (95% CI 0.88–4.31) for the exponential model**. The exponential model is the same form as ω·Hr, so 2 years is well supported.
- **Numbers.** These all match the CSV/JSON files:
  - README §6 auto table.
  - §8.1 training R² ranges: 0.697–0.733 and 0.736–0.762.
  - §8.2: 0.753 / 0.675, 0.903 / 0.962, −0.516 / −0.533.
  - §8.3: 0.766, 0.310, 34,368 vs 38,546; no randomness 0.957 / 0.077 / 16,301; one_wave 0.324 / −0.293 / 69,479 and 0.694 / 0.056.
  - §8.4: 2022 totals ≈1,756 / 3,928 (two_waves) and 613 / 2,138 (one_wave) vs real 39,194; 2023 peak 13 Oct vs 28 Jul.
  - §8.5: reported share 0.0126–0.0135; S09c lifelong 0.036–0.060.
  - §8.6: 95% coverage 20.6 / 20.0 / 21.6 / 22.0 and 37.3–48.0; random runs lower in 2023 and higher in 2024.
  - P28, R-E4, Q21, PROGRESS 9d, docs/07 item 71, flowchart.

## Problems

### Must

1. **README §8.4 gives the not-immune share at the wrong time.** It says "dengue starts … in January 2022 with about 82–90% of people not immune". The values 0.821–0.900 are the share at the *start of the warm-up year (1 Jan 2021)*. With 2 years immune, about 39% of the immune people become not immune during 2021. I re-simulated the fitted sets (LAST_DIAG):
   - one_wave: 0.821 → **0.893** and 0.893 → **0.936** on 1 Jan 2022.
   - two_waves: 0.893 → **0.936** and 0.900 → **0.940** on 1 Jan 2022.

   The correct statement is "about 89–94% not immune on 1 Jan 2022". S09c reported "not-immune share on 1 Jan 2022" in `start_2022_fit.csv`, but S09d does not save it in `fitted_values.csv` or `immunity_comparison.csv`. Because of this, the comparison column "not-immune share at the start of the warm-up year" cannot be compared across years immune. For example, 0.5 years with s0 = 0.2 also gives about 0.89 on 1 Jan 2022, since 1 − 0.8·e^(−2) ≈ 0.89. Suggest: save and report the 1 Jan 2022 share.

### Should

2. **"The cases cannot tell it" / "training loss almost the same" is overstated.** This wording is in the step docstring, README §8.1, P28 and the PROGRESS row. Training R² is nearly flat, but the loss is not. In `loss_by_years_immune.png` (two_waves, Dhaka) lifelong is 22,183 against 25,538 at 2 years (+15%) and 27,381 at 0.5 years. one_wave is 27,093 vs 29,963 (+11%). The fit itself prefers lifelong immunity clearly; it is the 2024 behaviour, not the training fit, that rules lifelong out. Suggest wording such as: "the training fit prefers lifelong immunity (lower loss) but R² hardly changes; lifelong gives no 2024 wave, so the value is taken from the literature."
3. **"Before any check" (README §9) is not quite right.** The archived first run (`archive/2026-12-14_13253x/13264x_*`, settings without `immunity_years_main`, run at 13:19/13:20) already contained `immunity_comparison.csv` with the **2024 scores for every years-immune value**. Those numbers are the same as now. The 2-year value was therefore chosen after the 2024 table existed. 2 years is the Reich mean (and 1.88 in their exponential model), and it is *not* the best 2024 R² (1 year is better on both tracks), so the choice is defensible. The README should still say plainly that the 2024 comparison had been computed before the switch, rather than "before any check". The archived first run's main result (lifelong; two_waves 2024 random correlation −0.451, R² −0.349) could also be mentioned.
4. **The weakness of the one_wave random version is under-reported.** Training weeks, mean of the random runs: R² 0.027 / 0.029, with 44,263 predicted vs 148,912 real (no randomness: R² 0.730, 119,001). The one_wave figure shows the 2023 random mean peaking near 2,300/week against a real peak of about 8,000, and very wide 2024 bands (0 to about 4,500). §8.3 mentions only the 2024 numbers. The same random-vs-no-randomness gap exists on two_waves, but it is smaller there (training R² 0.41 vs 0.76).
5. **Tracker R-E4 and Q21 give only the two_waves success.** They do not say that one_wave is weak (2024 R² −0.293) or that the no-randomness 2024 R² is only about 0.08 on both tracks (right shape, wave too small: 16,301 vs 38,546). PROGRESS row 9d does mention one_wave.
6. **A not-immune share near 0.9 conflicts with Salje et al. 2019.** P24 cites Salje (>80% of Dhaka seropositive) as the reason for the lower bound of 0.2. The S09d fit implies about 90–94% "not immune" on 1 Jan 2022. README §3.2 reinterprets "immune" as "protected against the dengue in circulation", which reconciles the two. The tension is still worth saying explicitly for the professor (Q17/Q21).
7. **No randomness, 2024 off-season.** In the figure (both tracks) the random mean stays at about 400–1,000 cases/week from January to July 2024, while the real weeks are near zero. This is why 2024 95% band coverage is only 20% on two_waves. It is not mentioned in §8.

### Low

8. **Fine-grid edge.** two_waves cases_corrected s0 = 0.900 sits at the upper edge of the 15×15 fine grid (0.80–0.90). The coarse grid at 0.90 had a higher loss at the coarse C/N_H, so the effect is likely small. The other three fits are inside the fine grid. In the comparison table, 0.5 years has s0 = 0.2 at the lower edge of the coarse grid on both tracks and both columns.
9. **The loss surface is rough.** The fitted C/N_H is the same coarse point (0.1075) for 0.5–5 years, and the fit_valley loss is not smooth (it jumps between 0.60 and 0.65). The fit sits in one narrow vertical valley at C/N_H ≈ 0.1 (`fit_loss_map.png`), and s0 is barely identified along it. This is consistent with S09's valley; one sentence would cover it.
10. **Figure label.** The y-axis label of `fit_loss_map.png`, "Not-immune share at start", should say "at the start of the warm-up year (1 Jan 2021)" to avoid the confusion in item 1.
11. **Mosquito wording.** "About 0.4 adult female mosquitoes per person": the values are 0.366–0.385. That is fine as rounded, but "about 0.37–0.39" would be more exact.

## Overfitting / fairness

- The years immune is not fitted, and 2024 is not used for the main run. That is fair (but see item 3 on the wording).
- The fitted values (C/N_H, s0, ρ) use 2022–2023 only.
- The temperature parameters come from `params_without_test_year`.

## Figures viewed

- `cases_bands_95_90_85.png` (both tracks)
- `loss_by_years_immune.png` (two_waves)
- `fit_loss_map.png` (one_wave)

All are readable and have axis labels.

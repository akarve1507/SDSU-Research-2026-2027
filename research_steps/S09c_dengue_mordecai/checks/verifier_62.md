# Verifier 62: S09c_dengue_mordecai (fresh context; nothing fixed)

Checked: S09c step_code.py and README, the tracks.yaml and run.py diffs, all records diffs (DECISIONS P27, tracker R-E4/Q20, PROGRESS, flowchart, docs/07 item 70, research_steps/README, FILE_INDEX), figures/S09c and figures/S09 outputs (both tracks), both S09c case figures, run.py, the notebook build/verify log, the rules. Sources reached by web: Nat Commun 12:1233 Table 3 (PMC7902664/table/Tab3); Mordecai et al. 2017 text (par.nsf.gov/servlets/purl/10057084); Mordecai et al. supplement Table S2, three bioRxiv versions (biorxiv 063735, filestreams 17613, 27149, 37445).

## Must

M1. Not reported anywhere: on two_waves the fitted run has a huge epidemic in the warm-up year. I traced the run with no randomness at the fitted values (C/N_H 4.04, not-immune share 0.200; script /tmp/v62/warm.py). Hs/N_H drops from 0.200 to a lowest value of 0.0001 during the warm-up. At the peak about 531,000 people are infectious at the same time, so about 2 million infections happen in the made-up 2021 year. On 1 Jan 2022 only 0.32% of people are not immune. In 2022–2024 that share stays at about 0.4–1.6%, refilled by births (mu_h N_H ≈ 434 per day ≈ 158,000 per year) and by imports.
  What this means for the claims:
  (a) the fitted "not-immune share at start" (0.200, lower limit) is not the share on 1 Jan 2022. The warm-up epidemic sets that share, which is why the two_waves valley has the same best C/N_H (4.343) for every not-immune share and a nearly flat loss;
  (b) the "reported share 0.45–0.48 looks too high" comes from this regime: yearly infections are limited by births, so a large reported share is needed to reach ~110,000 cases in 2023;
  (c) the "much better" two_waves fit is a fit of an endemic regime driven by births and imports, started by an epidemic in the warm-up year that did not happen.
  one_wave (C/N_H 0.29) has no warm-up epidemic: Hs/N_H goes 0.207 → 0.218 on 1 Jan 2022 → 0.082 at the end of 2024.
  This must be stated in S09c README §8, and in P27/R-E4/Q20 wherever "much better" is claimed. It is worth checking whether S09 (two_waves, C/N_H 32.8) has the same warm-up effect; I did not check that.

## Should

S1. PDR rate constant. Code, README and docstring use c = 6.56e-5, copied from Nat Commun 2021 Table 3. Mordecai et al.'s own supplement Table S2 (all three bioRxiv versions) gives 6.65E-05 (95% HPD 3.60E-05–1.09E-04), with T0 10.68 and Tm 45.90. So the value attributed to "Mordecai et al. 2017" is not the one in Mordecai's own table; the 2021 table looks like it swapped two digits. Effect: 1/PDR at 28 °C is 7.33 days with 6.65e-5 against 7.43 days with 6.56e-5 (the "7.4 days" becomes "7.3"). The results would change very little. Either use 6.65e-5, or say clearly that the value is taken from the 2021 table and differs from the original. I could not open the published PLoS NTD S1 Text itself, only the bioRxiv supplements.
S2. Valley claim (README §8.6): "best loss is within 3.4% (both tracks, coarse grid)" is wrong. one_wave cases_corrected reaches 1.049 (4.9%): 1.048 at share 0.20 and 1.049 at 0.35. The 3.4% holds only for one_wave Dhaka (1.034); two_waves is 1.033 / 1.029. The one_wave "jumps to about 3.7 for 0.35 and above" is true for the Dhaka column only; cases_corrected has 0.150 at 0.45 and 0.107 at 0.65.
S3. Overclaims of "much better" (honesty):
  - flowchart box 9 says "test S09c, Mordecai dengue rates: much better (P27)" without "on two_waves". one_wave training R² (mean of random runs) is −0.216 / −0.229, and its 2024 fitted line has correlation −0.590;
  - Q20 says "the timing and the 2024 test are much better on two_waves". The 2023 peak is still about 10 weeks late (6 Oct against 28 Jul);
  - Q20 still says "A likely reason, not tested by a separate run". S09c now is that test, so the sentence is out of date.
S4. one_wave: the 2024 random-run mean (correlation 0.907, 95% band covering 96% of weeks) should not be read as a success. The random runs mostly miss the 2022–2023 epidemic: 22,800 predicted against 148,912 real in the training weeks, while the fitted line gives 128,955. So not-immune people are left for 2024, and the bands are very wide. Imports also matter a lot here: the predicted 2024 reported cases are 124,788, 15,521 and 3,533 for 0.1, 1 and 10 imports per day (import_sensitivity.csv). two_waves is much less sensitive. README §8.4 says "less stable"; it should also say that the one_wave 2024 score is not reliable, and give the import numbers.
S5. Missing caveats (honesty):
  (a) two_waves over-predicts the off-season a lot. From 15 Jan to 30 Jun 2024: real 1,039 cases, mean of random runs 11,855, no randomness 7,457. From Feb to May 2023: real 776, predicted 5,364. This is visible in the figure but not stated;
  (b) the 2024 test is not fully blind any more. S09c was built after seeing S09's 2024 failure, so choosing the rate set used information from the test year;
  (c) 3 fitted values on 2 training years (about 100 weeks, 2 waves), and the not-immune share sits at the lower limit, so there is a risk of overfitting;
  (d) the 2023 real peak (8,059 per week) is missed in height and timing by the mean of the random runs (6,070, about 10 weeks late).
  README §8.3 says "the 2022 wave is too small". It is about 3 times too small in total: 13,073 predicted (mean of random runs) against 39,194 real in 2022.

## Low

L1. R-E4 text: "... Q19, Q20 Test S09c ..." is missing a full stop or separator.
L2. PROGRESS row 9c: "the 2022 and 2024 peaks within about a week" is true for two_waves only (one_wave 2024: 11 Oct against 8 Nov). The sentence context implies two_waves; adding "(two_waves)" would make it clear.
L3. README §8.4: "about 22,800 against 129,000 reported cases" — the 129,000 is the predicted total of the line with no randomness, not real cases (real: 148,912). The wording could be misread.
L4. Fast-mode notebook check (RESEARCH_QUICK=1): S09.quick() replaces the S09c ratio_grid with [6, 40, 5], which does not include the one_wave best value (0.29). This is acceptable for a smoke test, but the fast-mode S09c numbers mean nothing. The saved notebook itself ran the full settings, and its outputs match figures/S09c.
L5. The suitability peak of 30.0 °C is on a 0.5 °C grid and is "about 30" (29.5: 0.997, 30.5: 0.993). It is not the same R0 as Mordecai's: they use exp(−μ/PDR) and their own life-history curves, and get 29.1 °C. The README presents both correctly, but could say this in one clause.

## Confirmed correct

- Parameters a, b, pMI: c, T0 and Tm match both Nat Commun Table 3 and Mordecai Table S2. Brière form c T (T−T0) √(Tm−T) is right (Mordecai text). The values are Ae. aegypti; b, c(pMI) and PDR are DENV data (Mordecai: no suitable CHIKV/ZIKV data, so DENV values were used).
- Direction is right. Mordecai: b = mosquito → human (infectious, virus in salivary glands); c (= pMI) = human → mosquito (infected after an infected blood meal). The code uses pMI → beta_m (Ms→Me) and b → beta_h (Hs→He).
- Monkeypatch: S09.simulate looks up beta_m, beta_h and gamma_m as module globals at call time. The private copy's functions are replaced before S9.run, and all simulate calls (coarse and fine grid, adults, imports, random runs) go through simulate. No other S09 function uses them. b0 = bite_rate (0.1), so b·beta = a·prob exactly. The caps at 1 never bind (max pMI 0.728, max b 0.807). Outside (T0, Tm) the curves give 0.
- S09 unchanged: `git diff ba65f5f` of research_steps/S09_dengue_model, figures/S09_dengue_model and notebooks/S09_dengue_model is empty, and git status is clean for them. Nothing was deleted.
- Suitability formula: R0² ∝ (a pMI)(a b) · PDR/(PDR+μ_m) · θ/μ_m² with A = C. This is consistent with the S09 model structure. At 28 °C: a = 0.288, pMI = 0.667, b = 0.728, 1/PDR = 7.43 days. Peak at 30.0 °C. Months April–September 29.4–30.6 °C, suitability 0.987–0.999 (rounds to 0.99–1.00); October 0.962. The S09 γ_m gives 1,941 days at 28 °C. Mordecai's 29.1 °C (95% CI 28.4–29.8) is confirmed.
- Every number in README §6 (auto table) and §8 items 2–5, P27, R-E4, Q20, PROGRESS 9c and docs/07 item 70 matches figures/S09c/*/scores.csv, fitted_values.csv and results.json. The only exceptions are S2 and L3. S09 comparison numbers (0.543/0.186, −0.633/−0.837) match figures/S09/two_waves/scores.csv.
- `python research_steps/run.py` (RESEARCH_QUICK unset): all steps "up to date" for both tracks, S09c included. The S09c fingerprint depends on S04 and S09 (DEPENDS).
- Notebook: built with full settings; /tmp/nb9c.log ends with "ALL NOTEBOOKS OK", DONE.
- Figures (both tracks) look correct and readable; axes are labelled.
- Rules: no old four-letter method name, no "guessed" and no `nn =` in the new files or in the added diff lines; nothing deleted.

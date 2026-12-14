# Verifier 51: step 5 (S10 alpha x M check, S09 full-model exploration), 2026-12-13

Scope: research_steps/S10_dengue_vs_data/{step_code.py,README.md}, figures/S10_dengue_vs_data/{one_wave,two_waves}/, research_steps/S09_dengue_model/{README.md,explore_full_model.py}, references/VaidyaWang_2021 (pdftotext), DECISIONS, tracker, notes/meetings/2026-12-10 §2. Nothing in the repo was edited. Reruns were done on /tmp copies only.

## What checks out

- S10 math: alpha = sum(M y) / sum(M^2) over training days (2022-2023) with missing days left out is correct least squares through 0; it matches np.linalg.lstsq. Days: 728 (reported column) and 727 (corrected), and 360 in 2024. There are 8 and 9 missing days.
- I recomputed every number in alpha_check.csv and in the README table (both tracks, both columns, all three periods) from daily_data.csv and daily_adults.csv. Alpha, RMSE, correlation, R^2, real totals and predicted totals all match to the shown digits.
- The band is alpha times the 2.5% and 97.5% values of M, as stated. Both dengue columns are used, as P15 asks.
- S10's input fingerprints match the current S01 and S04 manifests, so the outputs are up to date.
- S09 equations agree with Eq. 2.1 and Table 2.1:
  - gamma_m = exp(0.0768 T)/(5e4/3).
  - beta_m = 1e-6 + T^7/(18.9871^7 + T^7), with a_beta_m = 0.
  - beta_h = 1e-6 + 1.044e-3 T (T - 12.286) sqrt(32.461 - T) on [12.286, 32.461], and 1e-6 outside it.
  - b = 0.1, gamma_h = 1/10, alpha_h = 0.1, mu_h = 4.22e-5, k = 0.5.
  - Infection terms are b beta_m Ms Hi / N_H and b beta_h Hs Mi / N_H. Egg laying uses N_M = Ms + Me + Mi.
  - delta, theta, mu_a and mu_m, taken from S04, match Eqs. 2.2-2.5. The 16 events count is correct.
- Population: 5,979,537 + 4,299,345 = 10,278,882. This matches Prothom Alo (27 Jul 2022), which cites the BBS Population and Housing Census 2022.
- Rerun of explore_full_model.py on a /tmp copy (5 s): it reproduces the README. Totals are 0 for ratios 0.5-8 at Hr0 = 0, 0.3 and 0.6. Ratio 16 gives 32.5k at Hr0 = 0 (peak on day 1064, i.e. 30 Nov 2024) and 0.2k at Hr0 = 0.3.
- Rules: no "[old method name]" and no "guess" anywhere in S09, S10 or their outputs. No `nn` variable. The predictions are labelled "Predicted". No unrequested notes on the figure.

## Problems

1. **S09 README overclaims and misdescribes the ratio-16 result (major).** It says "one outbreak late in 2024 (32,500 people)" and concludes "either dies out or makes one large outbreak; it cannot give one outbreak every year". That conclusion does not follow from what was run. I reran the same code on /tmp with more ratios (seed 1e-5 N_H, Hr0 = 0) and counted new infectious humans per year:
   - Ratio 16 gives 1.08k in 2022, 5.31k in 2023 and 26.1k in 2024. There is a seasonal wave every year, peaking in Nov-Dec, and each wave is bigger than the last. It is not a single outbreak.
   - Ratio 14 gives 0.34k / 0.87k / 2.21k, again with yearly Nov-Dec waves.
   - Ratio 20 gives 8.7k / 137k / 1,657k.
   - Ratio 24 gives 57k / 1,943k / 5,639k.
   - Ratio 32 gives 1,285k / 7,981k / 346k.
   - Ratio 64 gives 9,820k / 15k / 0. This is the one-big-outbreak case.

   At Hr0 = 0.3 the ratios 20-32 also give yearly waves that grow. A correct summary is:
   - Below a threshold (ratio about 12 with no immunity), the infection fades.
   - Near the threshold (about 14-24), there are yearly waves that grow from year to year and peak in Nov-Dec. The data peak in Oct 2022, Jul-Aug 2023 and Oct-Nov 2024.
   - Well above the threshold (32 and up), one or two huge epidemics infect most of the city.

   So the model can give yearly waves. What it cannot do without extra choices is give waves of the right, stable size and timing. Sections 2, 3 and 5 should be reworded, and the ratio grid should be widened (at least 12-32) before Anusha sees it.

2. **The infection start is not stated and biases toward "dies out" (moderate).**
   - The infected humans (1e-5 N_H, about 103 people) are seeded at t = -365, i.e. 1 Jan 2021, at the start of the warm-up year. At the same moment the mosquitoes start from A = Ms = C/2, so they are not yet at their seasonal state.
   - The README only says "one warm-up year" and "start: infected humans 1e-5 N_H". It should say that the infection starts at the beginning of the warm-up year, while the mosquitoes are still settling.
   - The results depend on this choice and on the seed size, and neither was varied.

3. **Model choices not in the paper should be stated as our choices (minor).**
   - Lambda_h = mu_h N_H (constant population) and C = ratio x N_H: Table 2.1 gives values for neither Lambda_h nor C.
   - max(1 - A/C, 0) in egg laying: Eq. 2.1 has no max.
   - Only the two_waves track and a smooth deterministic run were used. Yet section 5 applies the conclusion to both tracks.
   - explore_full_model.py has hard-coded absolute paths and an unused variable y. It saves no output, so the README numbers can only be traced to printed text. If it stays as evidence, the script should save its table.

4. **Population source is incomplete (minor).** "as reported by Prothom Alo" has no date or link. Add Prothom Alo, 27 Jul 2022, "Over 10.2m people live in Dhaka city: BBS", https://en.prothomalo.com/bangladesh/city/fzkq4hv4k7. Also note that the July 2022 BBS release was the census's preliminary report, so the final figures may differ slightly.

5. **S10 drawbacks are incomplete; the main reasons the check fails are not stated (major for honesty, since the professor asked for the drawbacks).** The README lists only "no delay, no immunity, fixed reporting fraction". The data show bigger problems:
   - (a) M changes little over the year: one_wave 28,439-36,845, two_waves 22,310-37,483. So alpha x M stays at about 150-260 cases/day all year and never comes near the about 0 cases of Jan-May. The figure shows an almost flat line.
   - (b) M is almost the same every year: yearly sums within about 2% (one_wave 12.00M, 11.87M, 11.76M). So alpha x M cannot show the year-to-year change in cases: 39,220 in 2022, 109,834 in 2023, 39,133 in 2024. Alpha is fitted on 2022-2023, which includes the large 2023 epidemic, so 2024 is predicted at about 2x the real total (75,359 vs 39,133 for one_wave; 79,028 vs 39,133 for two_waves).
   - (c) The timing differs. M peaks around 9-10 Oct (one_wave) and around 8-9 Nov (two_waves) every year. Cases peaked on 30 Oct 2022, 26 Jul 2023 and 5 Nov 2024.
   - (d) Adding a delay does not help. The correlation of the reported column with M shifted by L days falls as L grows: one_wave 0.356 at L = 0 and 0.277 at L = 30; two_waves 0.460 and 0.434.
   - (e) Alpha's size has no meaning by itself, because M scales with the chosen carrying capacity C = 10,000 (G7). "Cases per adult mosquito" is a relative number only.

6. **S10 README gives numbers but no plain conclusion (moderate).** The training R^2 is 0.027-0.088, and in 2024 R^2 is -0.35 to -0.40, worse than predicting the 2024 average. One plain sentence is needed, for example: "the rough check does not match the data: it explains under 10% of the day-to-day variation in 2022-2023 and predicts about twice the real 2024 cases". This is in keeping with the CLAUDE.md rule to explain simply. Without it, the table could be read as a working validation.

7. **Cross-references point to things that do not exist (moderate).**
   - Both READMEs cite DECISIONS P23, but DECISIONS.md ends at P21.
   - S09 README cites tracker Q16, but the tracker's questions end at Q15.
   - These must be added, or the references fixed.
   - R-E2 is still ⬜ in the tracker. R-E4 has no note about the S09 exploration.
   - The flowchart and PROGRESS still say "fallback decided 15 Dec".
   - research_steps/S10_dengue_vs_data/checks/ is empty, yet the README says the verifier and supervisor reports are there.

8. **Applying P16 now is a decision taken under autopilot that conflicts with the written decisions. It must be shown to Anusha (major, process).**
   - P16 sets the checkpoint at 15 Dec: "if the full dengue model is not working by then". Today is 13 Dec, so the fallback was taken 2 days early.
   - G9 records that Anusha chose "Full dengue model" over "mosquitoes + alpha x M".
   - P14 lists the "full dengue model" among the research to finish before 17 Dec.
   - P19's order puts S08, then the checkpoint, then S09/S10. Running S10 alongside S08 is acceptable only if the checkpoint itself is left to Anusha.
   - The exploration was one deterministic sweep with fixed seeding (problems 1-2), so "not working" has not been fully established.
   - In tracker terms:
     - R-E2 (alpha x M) is legitimately done by S10, and the professor asked for it anyway. So S10 itself is fine to keep.
     - R-E4 (full model) is not resolved, and "use S10 instead of S09" should not be marked as decided.
     - Q2 (does alpha need its own randomness) is still open and correctly left open.
   - Recommendation: record the fallback as "proposed under autopilot, for Anusha to confirm at the 15 Dec checkpoint", with the "Claude, under Anusha's autopilot instruction; to be reviewed by Anusha" attribution used for P20/P21. Show Anusha problems 1-2 and the choices list (S09 README §4) before calling the full model "not working".

9. **Small code and wording points (minor).**
   - settings() reads `dengue_column`, but run() ignores it and always uses both columns. This works because the config says "both", but the setting has no effect.
   - The legend "alpha fitted on years before {test_year}" is only right because the test year is the last one. The code fits on "all years except the test year".
   - The README says "mean adult female mosquitoes of the 200 random runs (seed 1)". The column used is 'M random mean (seed 1)', which is consistent, but tie it to band_runs: 200 in tracks.yaml.

10. **Notebooks and workflow are not finished (process).**
    - No notebooks/S10_dengue_vs_data (or S08) exists yet. Run `python tools/build_step_notebooks.py` and `tools/verify_notebooks.py` before commit.
    - S09 has no step box in run.py ORDER. That is consistent with "explored, not built", but it should be stated in PROGRESS.

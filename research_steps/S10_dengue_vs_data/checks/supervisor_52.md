# 52. Supervisor: S07 round 2 (verifier 49) and step ⑤ S09/S10 (verifier 51), 2026-12-13

Fresh context (CLAUDE.md H3). Nothing in the repo was edited, run or committed. All reruns were on copies:
- `/tmp/s52/repo` (copy of `research_steps/`, `figures/S01_data`, `S02_temperature_fit`, `S04_mosquito`, `S10_dengue_vs_data`);
- `/tmp/s52/ex.py`, `/tmp/s52/ex2.py` (S09 exploration with more ratios, seed sizes and no warm-up);
- `/tmp/s52/patch/explore_full_model.py` (proposed replacement S09 script; tested on the copy in 7 s; table saved to `/tmp/s52/repo/figures/S09_dengue_model_explore/explore_table.csv`).
Read-only checks on the real repo: S07 `partA_runs.csv`, `partB_runs.csv`, `partC_regression_ttest.csv`, `predictions.csv`; S05/S06 archive md5; S04/S10 manifests; Vaidya–Wang 2021 text (`/tmp/audit/txt/`); the Prothom Alo page.

---

## Part A. Verifier 49 (S07 round 2)

### A0. Checking verifier 49's own work
I recomputed independently:
- **Part C p-values from `predictions.csv`** (Welch test between x and the fit-line values, the `c8_test` rule): one_wave 7 d λ = 1 vs exact mean p = 0.0830, d = 0.252; vs real data p = 0.0208, d = 0.369. two_waves 7 d λ = 1 vs exact mean p = 0.0399, d = 0.316; vs real data p = 0.0491, d = 0.317. 1 d λ = 1: 0.346 / 0.298 (one_wave), 0.308 / 0.310 (two_waves). All other rows in `partC_regression_ttest.csv` have p > 0.44. Row counts: 1095 (1 d) and 1089 (7 d); no missing real values. **All verifier 49 numbers are right**; "every other real-data row has p > 0.29" is right (smallest is 0.2979).
- **5-run means from `partA_runs.csv`**: largest error one_wave 7 d λ = 0 = 3.092, 95th percentile 0.517; the averaged prediction's largest error = 3.045 (at an exact mean of 31.8 °C; all 19 days with error > 1.5 °C have an exact mean of 29.8–32.8 °C). 2024 RMSE of max/min (problem 9) all match to 3 decimals.
- **Part B columns**: `partB_runs.csv` has only `RMSE of the mean vs data (C)` (all days). Problem 1 is real.
- **Guards**: present in S05, S06, S07, S08 `step_code.py`. S05 and S06: archive pairs `214337/215250` (S05 one_wave), `214407/215321` (S05 two_waves), `214436/215350` (S06 one_wave): every output file byte-identical (md5). Verifier 49's claim holds.
- **Extra finding the verifier did not state:** the *current* S05/S06 outputs (run 21:53) differ from both archives. Their manifests show a new S04 input fingerprint (`5011d25f…` → `129a68a5…` one_wave), because S04 was rerun at 21:52 (supervisor 48 work). So the S05/S06 change-log line must not say "current outputs unchanged" without that qualifier (fix text below). The S08 difference is from P21, as verifier 49 says.
- docs/03 line 107 and docs/06 line 29/30 read as the verifier says; DECISIONS C9 already contains the clause "a paired test would have to compare x with the MINN values themselves" (so only docs/03 needs it; docs/06 already says "not usable" and is acceptable).

Verifier 49's report is accurate. No item is wrong; one omission (above).

### A1. Ranked items, with exact fix text

| # | Real? | Rank | Fix (exact text) |
|---|---|---|---|
| 49-11 | Real | **Must (before commit)** | Records: see §D (PROGRESS, tracker R-D2…R-D6, flowchart box 4, timeline, `research_steps/README.md` line 29, FILE_INDEX, checks/, notebooks). Exact lines in §D2. |
| 49-1 | Real | Should | README §3 Part C, replace "For each version: RMSE against the real data, for all days and for target days in 2024;" with: **"For each version: RMSE against the real data (Part A: all days and target days in 2024; Part B: all days);"** No code change. |
| 49-2 | Real, numbers confirmed | Should | README §8, after the C8 sentence add: **"Against the real data, the same version (Part A, λ = 1, 7 days) is also statistically different on both tracks (one_wave p = 0.0208, two_waves p = 0.0491; on average 0.37 and 0.32 °C above the data); all other versions have p > 0.29."** |
| 49-3 | Real | Should | docs/03 line 107: replace "Paired p-values are tiny only because ~1095 days detect a 0.01 °C difference (report the two-sample test; mention paired only if asked)." with **"Paired p-values are tiny because this paired test is not usable (correction below); report only the two-sample test."** and at the end of the Correction sentence add **"A paired test would have to compare x with the MINN values themselves."** docs/06: no change needed (already says "not usable"). |
| 49-8 | Real (and see A0 extra) | Should | Add to §9 Change log of S05 and S06: **"- 2026-12-13: RESEARCH_QUICK guard in settings() (supervisor 45 §4); the guard-only rerun (21:43) gave byte-identical outputs; the current outputs (21:53) follow the S04 rerun of 21:52."** S08: **"- 2026-12-13: RESEARCH_QUICK guard in settings() (supervisor 45 §4); rerun together with the P21 loss change."** Accept that the guards were added earlier than supervisor 45 asked: no effect on results. |
| 49-6 | Real | Should (cheap, prevents misreading) | README §8, add: **"Part A and Part B values in the results table are averages over the 5 runs (for the largest error: the average of each run's largest error)."** |
| 49-10 | Real | Optional | README §8, add: **"one_wave, 7 days, λ = 0: 95% of days are within 0.52 °C of the exact mean, but a few hot days (exact mean 29.8–32.8 °C) are off by up to about 3 °C."** (my range from predictions.csv replaces the verifier's "28–33 °C"). |
| 49-9 | Real | Optional | README §8, add: **"The 2024 RMSE of the daily max and min does not improve the same way: from λ = 0 to λ = 1 the daily min improves on one_wave (1 and 7 days) and on two_waves at 1 day, but is worse on two_waves at 7 days (1.936 → 2.015); the daily max is about the same on one_wave and worse on two_waves (7 days 2.330 → 2.601)."** |
| 49-4 | Real | Optional | docs/06 line 30: after "(Monte Carlo average)" add **"; in S07, the exact mean computed from the mean equation"**. |
| 49-5 | Real, harmless | Accept, record | No rerun. Add to S07 README §9: **"- 2026-12-13: summary keys: 2024 RMSE and 2024 coverage are shown as 'all days / 2024' text; the per-λ Monte Carlo key is not in the summary (it stays in partA_runs.csv) (verifier 49, accepted by supervisor 52)."** |
| 49-7 | Real | Leave | Docstring line 7 "x = stochastic value": change only at the next real code change (any edit reruns S07, ~1.5 h). Put it on the PROGRESS "next code change" list. |

S07 round 2 verdict: the code, outputs and numbers are correct. After 49-11 (records) and 49-1/2/3/6/8, S07 is ready for commit.

---

## Part B. Verifier 51 (step ⑤: S10 α × M, S09 exploration)

### B0. Checking verifier 51's own work

**B1 (S09 ratio results) — confirmed, with two refinements.** My rerun (`/tmp/s52/ex.py`, same code, more ratios), new infectious humans per year, seed 10⁻⁵ N_H, 0% immune:

| ratio (C/N_H) | 2022 | 2023 | 2024 | peak days |
|---|---|---|---|---|
| 8 | 7 | 1 | 0 | — (fading) |
| 10 | 28 | 15 | 8 | fading |
| 11 | 54 | 43 | 35 | 21–22 Nov, slowly fading |
| 12 | 102 | 123 | 150 | 23–24 Nov, slowly growing |
| 13 | 189 | 334 | 592 | 25–26 Nov |
| 14 | 345 | 870 | 2,208 | 27–28 Nov |
| 16 | 1,081 | 5,313 | 26,138 | 30 Nov–1 Dec |
| 18 | 3,170 | 28,586 | 249,414 | 3–4 Dec |
| 20 | 8,745 | 136,697 | 1,657,406 | 30 Nov–7 Dec |
| 24 | 56,596 | 1,942,976 | 5,639,357 | Dec, Dec, 2 Aug 2024 |
| 28 | 300,777 | 7,143,176 | 1,591,882 | huge 2023, then falls |
| 32 | 1,285,154 | 7,981,437 | 345,654 | huge 2023 (peak 22 Jul), then falls |
| 48 | 9,976,634 | 195,435 | 99 | one huge epidemic 2022 |
| 64 | 9,820,301 | 15,486 | 13 | one huge epidemic 2022 |

- Verifier's ratio 14/16/20/24/32/64 numbers: all correct. "Yearly Nov–Dec waves at ratio 16": correct (peaks 1 Dec 2022, 1 Dec 2023, 30 Nov 2024; each year about 5× the last).
- "Fades below ~12": correct (11 fades slowly, 12 grows slowly; the threshold is between 11 and 12).
- **Refinement 1:** "grows 14–24" → growing yearly waves from **12 to about 20**; at 24 the 2024 wave already peaks early (2 Aug) because many people are immune. **Refinement 2:** "huge epidemics ≥ 32" → **from about 28**: 28 already infects 7.1 million in 2023.
- With 30% immune at the start, the threshold moves to about 16 (16: 64/60/58, nearly flat; 18–32 growing); with 60% immune, to about 28. The threshold is roughly ratio × (share not immune) ≈ 11–12.
- Original README result "ratio 16: 32,500, peak 30 Nov 2024" reproduced (total 32,532; it is three growing yearly waves, not one outbreak).

**B2 (seeding) — confirmed and quantified** (`/tmp/s52/ex2.py`): in the growing range the yearly numbers scale about in proportion to the seed (ratio 16: seed 10⁻⁶ → 108 / 532 / 2,633; 10⁻⁵ → 1,081 / 5,313 / 26,138; 10⁻⁴ → 10,776 / 52,357 / 243,759). The threshold (~12) does not depend on the seed. Starting the infection on 1 Jan 2022 with no warm-up shifts everything by about one year (ratio 16: 213 / 1,081 / 5,343). So the size of the predicted cases is set by an unmeasured choice; only the threshold and the timing are model results.

**B3, B4 — confirmed.** Table 2.1 gives no Λ_h and no C; Eq. 2.1 has no max(…, 0); γ_m, β_m, β_h constants match the paper text (lines 486–514, Eqs. 2.6–2.8). Prothom Alo page: headline "Over 10.2m people live in Dhaka city: BBS", 27 Jul 2022, DNCC 5,979,537 and DSCC 4,299,345. The page itself does not say "preliminary"; the July 2022 BBS census release was the preliminary report (the final report came later with adjusted totals), so the wording "preliminary report" is right but is our addition, not the article's.

**B5 (S10 "why it fails") — mostly confirmed; two numbers in the verifier's report are wrong.** Recomputed from `daily_data.csv`, S04 `daily_adults.csv` (`M random mean (seed 1)`) and `alpha_check.csv`:
- (a) M range: one_wave 28,439–36,845, two_waves 22,310–37,483 ✓. α × M range: one_wave 182–236 (as reported) / 192–249 (corrected); two_waves 149–250 / 157–264 cases a day. **Correction:** the verifier's "about 0 cases of Jan–May" is imprecise: the real Jan–May average is 1.7 (2022), 9.2 (2023), 6.5 (2024) cases a day (as reported), while α × M gives about 200 a day in Jan–May.
- (b) **Correction:** yearly sums of M are one_wave **12.00 M, 11.93 M, 11.95 M** (not 11.87 M, 11.76 M), two_waves 12.07 M, 12.04 M, 12.07 M; the yearly averages differ by less than 1% (one_wave 32,650–32,880; two_waves 32,980–33,080). Real yearly cases 39,220 / 109,834 / 39,133 ✓. 2024 predicted 75,359 and 79,028 vs 39,133 ✓.
- (c) M peaks 8–10 Oct (one_wave) and 7–9 Nov (two_waves) each year ✓; real peaks 30 Oct 2022 (618), 26 Jul 2023 (1,327), 5 Nov 2024 (507) ✓.
- (d) Delay: one_wave correlation 0.356 (L = 0), 0.345 (7), 0.328 (14), 0.277 (30), 0.199 (60) ✓; two_waves 0.460, 0.461 (7), 0.456 (14), 0.434 (30), 0.400 (60): flat to a week, then falls. "Adding a delay does not help" ✓.
- (e) α scales with C ✓ (logic).
- Also: training R² 0.027–0.088 ✓, 2024 R² −0.352 to −0.398 ✓, all-years R² 0.014–0.066.

**B6–B10 — confirmed** (P23 and Q16/Q17 do not exist; R-E2 ⬜; `checks/` empty; legend wording; `dengue_column` unused; no S08/S10 notebooks; S09 not in ORDER). S10 inputs match the current S04 manifests (`129a68a5…`, `ee848a3d…`), so S10 is up to date after the 21:52 S04 rerun.

Verifier 51 is right on every conclusion; two numbers (B5b one_wave sums, B5a "about 0") and two range edges in B1 need the corrections above. The fix texts below use my numbers.

### B1. Ranked items

| # | Real? | Rank |
|---|---|---|
| 51-8 checkpoint taken early under autopilot | Real | **Must** (process; record as proposal P23, not decided) |
| 51-1 S09 README misdescribes ratio 16 / wrong conclusion | Real | **Must** |
| 51-5 S10 reasons for failing not stated | Real | **Must** (professor asked for drawbacks) |
| 51-7 non-existent P23 / Q16; R-E2, R-E4, flowchart, PROGRESS, empty checks/ | Real | **Must** |
| 51-6 no plain S10 conclusion | Real | **Must** (CLAUDE.md "simple words"; otherwise the table reads as a validation) |
| 51-2 infection start not stated, not varied | Real | Should (now varied in my rerun; put in README) |
| 51-3 our model choices; script paths; script saves nothing | Real | Should (replacement script ready) |
| 51-10 notebooks / workflow | Real | Should (before commit) |
| 51-4 population source | Real | Should (exact text in §C1) |
| 51-9 small code/wording | Real | Optional (legend fix is cheap: S10 runs in seconds) |

---

## Part C. Exact corrected texts

### C1. S09 README §2–§5 (replace the current §2–§5 completely)

```
## 2. What was tried (2026-12-13, under Anusha's autopilot instruction)
`explore_full_model.py` runs the model without randomness: smooth two_waves temperature with the mean day–night wave, hourly steps. Only the two_waves track was tried.
- Humans: N_H = 10,278,882 people in Dhaka city (Dhaka North 5,979,537 + Dhaka South 4,299,345; Population and Housing Census 2022, Bangladesh Bureau of Statistics, preliminary report of July 2022, as reported by Prothom Alo, 27 Jul 2022, "Over 10.2m people live in Dhaka city: BBS", https://en.prothomalo.com/bangladesh/city/fzkq4hv4k7). μ_h = 4.22 × 10⁻⁵ per day (Table 2.1).
- Our choices (not given in the paper): Λ_h = μ_h N_H, so the number of people stays the same; carrying capacity C = ratio × N_H, where the ratio is the number of mosquitoes per person (Dhaka has no measured value, so it was varied); egg laying uses max(1 − A/C, 0).
- Start: the infection starts on 1 Jan 2021, the first day of the one warm-up year, with infected humans = 10⁻⁵ N_H (about 103 people). At that moment the mosquitoes start at A = Ms = C/2 and are still settling. Already-immune (recovered) humans at the start: 0, 30% or 60%.
- Mosquitoes per person: 0.5, 1, 2, 4, 8, 10, 11, 12, 13, 14, 16, 18, 20, 24, 28, 32, 48, 64. Starting infected humans 10⁻⁶ and 10⁻⁴ N_H were also tried for 12, 14, 16, 20 and 32.
- Output: `figures/S09_dengue_model_explore/explore_table.csv` (new infectious humans per year and the peak day of each year).

## 3. Results
New infectious humans per year (nobody immune at the start, infected at the start 10⁻⁵ N_H):

| Mosquitoes per person | 2022 | 2023 | 2024 | What happens |
|---|---|---|---|---|
| 0.5–11 | at most 54 | at most 43 | at most 35 | the infection fades out |
| 12 | 102 | 123 | 150 | a small wave every year, slowly growing |
| 14 | 345 | 870 | 2,208 | a wave every year, growing |
| 16 | 1,081 | 5,313 | 26,138 | a wave every year, about 5 times bigger each year |
| 20 | 8,745 | 136,697 | 1,657,406 | a wave every year, growing very fast |
| 28 | 300,777 | 7,143,176 | 1,591,882 | a huge epidemic in 2023, then it falls |
| 64 | 9,820,301 | 15,486 | 13 | one huge epidemic in 2022, then almost nothing |

- From 12 to about 20 mosquitoes per person, the predicted waves peak every year between 23 Nov and 7 Dec. The real Dhaka cases peaked on 30 Oct 2022, 26 Jul 2023 and 5 Nov 2024.
- With 30% of people immune at the start, the waves appear only from about 16 mosquitoes per person; with 60% immune, from about 28.
- The size of the waves follows the number infected at the start: 10 times more infected people at the start gives about 10 times more cases (16 mosquitoes per person: 1,081 / 5,313 / 26,138 with 10⁻⁵ N_H; 10,776 / 52,357 / 243,759 with 10⁻⁴ N_H). The point where waves start (about 12 mosquitoes per person) does not change.
- Real Dhaka cases (as reported): 39,220 in 2022, 109,834 in 2023, 39,133 in 2024.

## 4. What this means
The full model can give a dengue wave every year, late in the year. But with one fixed number of mosquitoes per person and one start of infection, the waves either fade, or grow every year, or become one huge epidemic. It does not give waves of a steady size like the real data, and the size of the predicted cases depends on values Dhaka has no data for. So the model is not wrong; it is not yet fitted.

## 5. Choices needed (for Anusha, then the professor; tracker Q17)
To make the full model usable, at least:
(a) the number of mosquitoes per person (C / N_H), or a way to fit it to the Dhaka cases;
(b) how new infections come in: imported cases each year, or a fixed number of infected people each year;
(c) the share of real infections that are reported as cases;
(d) the share of people already immune at the start.
Also open: running both tracks and the random version (16 events). Each choice changes the results, so none was chosen without Anusha.

## 6. Checkpoint (DECISIONS P16; proposal P23, to be reviewed by Anusha)
Step ⑤ was done under Anusha's autopilot instruction. S10 (α × M, both tracks, both dengue columns) was built because the professor asked for it (tracker R-E2). Whether the dengue part of the proposal uses S10 instead of the full model is the 15 Dec checkpoint decision (P16). It is written as a proposal (P23), not decided; G9 (full dengue model chosen) still stands.
```

(The old §5 heading "Checkpoint decision taken under autopilot (DECISIONS P16, P23)" is replaced by §6 above; renumber the remaining sections if the README has more. Title line stays: "# S09_dengue_model (explored, not built yet; decision for Anusha at the checkpoint)".)

All numbers in this text are from my rerun table (`/tmp/s52/repo/figures/S09_dengue_model_explore/explore_table.csv`); the doer must regenerate them with the replacement script in the repo and check them against the new `explore_table.csv` before saving.

### C2. Replacement script
Replace `research_steps/S09_dengue_model/explore_full_model.py` with `/tmp/s52/patch/explore_full_model.py` (tested): same model code; relative paths; unused `y` removed; docstring states the start and our choices; wider grid; saves `figures/S09_dengue_model_explore/explore_table.csv`. Run time about 7 s. The old script goes to `research_steps/S09_dengue_model/archive/` (never delete).

### C3. S10 README

§1, replace with:
```
Step ⑤: the professor's rough dengue check (10 Dec §2; DECISIONS G2, P15), for both tracks and both dengue columns. Whether it replaces the full model (S09) in the proposal is the 15 Dec checkpoint decision (P16), written as a proposal in P23 for Anusha.
```
§4, add: "Both columns are always used (P15); the `dengue_column` setting is recorded but not used."

§7, replace with: "Built 2026-12-13 (under Anusha's autopilot instruction). Verifier and supervisor reports: `checks/` (verifier 51, supervisor 52)." — and copy `/tmp/audit/51_verify_S09_S10.md` → `research_steps/S10_dengue_vs_data/checks/verifier_2026-12-13_round1.md`, this report → `supervisor_2026-12-13_round1.md` (old-name grep first).

§8, replace completely with:
```
## 8. Notes
**Plain conclusion.** The rough check does not match the data. On 2022–2023 it explains less than 10% of the day-to-day change in cases (R² 0.03–0.09), and for 2024 it predicts about twice the real number of cases (75,359 and 79,028 predicted vs 39,133 reported); its 2024 R² (−0.35 to −0.40) is worse than using the 2024 average. The 2024 correlation (0.51–0.59) is higher only because the 2024 cases rise in Oct–Nov, when M is also high.

**Why it does not match (drawbacks, as the professor asked):**
1. The predicted mosquito numbers change little over the year: M is 28,439–36,845 (one_wave) and 22,310–37,483 (two_waves). So α × M stays at about 150–265 cases a day all year, while the real cases are only about 2–10 a day in Jan–May and up to 1,327 a day at the peak.
2. M is almost the same every year (yearly averages differ by less than 1%), but the real cases are not: 39,220 in 2022, 109,834 in 2023, 39,133 in 2024. α is fitted on 2022–2023, which includes the large 2023 epidemic, so 2024 is predicted about twice too high.
3. The timing differs: M peaks every year around 8–10 Oct (one_wave) and 7–9 Nov (two_waves); the real cases peaked on 30 Oct 2022, 26 Jul 2023 and 5 Nov 2024.
4. A delay does not help: shifting M later by up to 60 days does not raise the correlation (reported column: one_wave 0.356 with no delay, 0.277 with 30 days; two_waves 0.460 and 0.434).
5. The check has no human immunity and no build-up of infection from one year to the next, and it assumes a fixed reporting fraction. These are what the full model (S09) adds.
6. α has no meaning by itself: M grows with the chosen carrying capacity C = 10,000 (DECISIONS G7), so "cases per adult mosquito" is only a relative number.
Whether α needs its own randomness is still open (tracker Q2).
```
§9, replace the line with: "- 2026-12-13: step created under Anusha's autopilot instruction (step ⑤; DECISIONS P16, P23 proposal); §8 conclusion and reasons added (verifier 51, supervisor 52)."

Optional code fix (51-9; S10 reruns in seconds): legend `f'Predicted: α × M (α fitted on years before {c["test_year"]})'` → `f'Predicted: α × M (α fitted on all years except {c["test_year"]})'`. If done, rerun S10, check the README results block is unchanged except run time/fingerprint.

---

## Part D. Numbering and records

### D1. Decision on numbering (final)
- **P22** = S05/S06 replace the docs/04 noise split and the docs/12 tables (supervisor 48 text, unchanged). Already cited by docs/12 line 43, so it must be added now.
- **P23** = step-⑤ checkpoint **proposal** under autopilot, to be reviewed by Anusha. The S09 and S10 READMEs already cite P23 for this, so the number stays.
- **Q16** = S06: which change the professor wants (supervisor 48 text; already cited by S06 README line 69).
- **Q17** = full-model choices (S09). Change the S09 README citation Q16 → Q17 (done in C1).

DECISIONS rows (append after P21, table columns: id | decision | why | who):
```
| P22 | **S05 and S06 (full-precision S02 values, both tracks) replace the docs/04 noise split and the docs/12 tables for the proposal;** the 'share' is given with its 95% interval; the case that switches only A_temp / X is called 'daily mean temperature only'. | Verifier 47, supervisor 48 (2026-12-13). | Claude (verifier/supervisor), under Anusha's autopilot instruction; to be reviewed by Anusha |
| P23 | **Step ⑤ checkpoint: proposal, not decided.** Done under Anusha's autopilot instruction ("do it till step 5"): S10 (dengue cases = α × M, both tracks, both dengue columns) built and run; S09 (full dengue model) explored without randomness, not built. Proposal for the 15 Dec checkpoint (P16): the proposal presentation shows S10 as the professor's rough check, with its reasons for not matching (S10 README §8), and the full model as the plan, because it needs four values Dhaka has no data for (mosquitoes per person, how new infections come in, reported share, starting immunity; tracker Q17). G9 (full dengue model chosen) and P14 stay in force until Anusha decides. | P16 sets the checkpoint on 15 Dec; this was done 2 days early. The S09 exploration shows yearly waves are possible (S09 README §3), so "not working" is not established. Verifier 51, supervisor 52. | Claude, under Anusha's autopilot instruction; to be reviewed by Anusha |
```
Also: P1 says "Fallback (G9) decided on 15 Dec (P16)": leave (still true as a plan).

### D2. Tracker, flowchart, PROGRESS (exact lines)

Tracker questions (append after Q15):
```
Q16. 10 Dec §7: does he want the random-vs-smooth change (S06 figure), the change in mean adults vs the fitted values, or both? (R-C2)
Q17. Full dengue model (S09): it needs four values Dhaka has no data for: the number of mosquitoes per person (C / N_H), how new infections come in (imported cases or a yearly number of infected people), the share of infections reported as cases, and the share of people already immune. May we fit some of them to the Dhaka cases, or does he have values? (R-E4)
```
Tracker rows:
```
| R-E2 | … (unchanged first column text) | ✅ both (rough check done) | S10, both tracks, both columns (P15): α fitted on 2022–2023, tested on 2024. Does not match: R² 0.03–0.09 on 2022–2023, 2024 predicted about twice the real cases; reasons in S10 README §8. Not shown to him yet |
| R-E4 | … | 🔄 explored | S09 explored without randomness (two_waves only): yearly waves late in the year above about 12 mosquitoes per person, but their size grows each year and depends on values with no data; not built. Checkpoint 15 Dec (P16; proposal P23, for Anusha): Q4, Q17 |
```
S07 rows R-D2…R-D6: use verifier 49 item 11 texts, with R-D6 reading: "✅ temperature network, both tracks (S07: against the exact mean and the real data; exceptions: Part A λ = 1 at 7 days, p = 0.0399 vs the exact mean on two_waves, and p = 0.0208 / 0.0491 vs the data on one_wave / two_waves) · 🔄 mosquito network (S08); Q14".

Flowchart (`docs/00_progress_flowchart.md`):
```
  S8 --> S9["9. Full dengue model 🔄 explored, not built (S09); checkpoint 15 Dec for Anusha (P16, P23)"]
  S9 --> S10["10. Compare with Dhaka dengue cases (α × M), both columns ✅ both tracks (S10): does not match the data"]
```
Table row 8–10: "MINN for mosquitoes (S08, in progress); full dengue model explored, not built (S09; checkpoint 15 Dec, P16, proposal P23); α × M check done for both tracks and both columns, does not match the data (S10)". Box 4: "S07 for both tracks ✅". Update "Last updated".

PROGRESS.md, Done (add):
```
- 2026-12-13: S07 MINN for temperature, both tracks (verifier 44/49, supervisor 45/52): λ = 0 within 0.005% (two_waves) / 0.032% (one_wave) of the exact mean at 1 day; λ = 1 better on all days but worse on 2024 for the daily mean; one C8 exception (Part A λ = 1, 7 days). RESEARCH_QUICK guard added to S05–S08 (S05/S06 outputs unchanged by it).
- 2026-12-13 (autopilot, step ⑤): S10 α × M check built and run for both tracks and both columns; it does not match the data (R² 0.03–0.09 on 2022–2023; 2024 predicted about twice the real cases; reasons in S10 README §8). S09 full model explored without randomness (two_waves; `figures/S09_dengue_model_explore/explore_table.csv`): yearly late-year waves above about 12 mosquitoes per person, but not of a steady size; not built (not in run.py ORDER). Checkpoint left to Anusha on 15 Dec (P23 proposal).
```
Next steps (add): "Anusha: decide the 15 Dec checkpoint (P23) and the S09 choices (Q17). Next S07 code change: docstring line 7 'x = stochastic value' → 'x = exact mean of the stochastic equations or the real data'." Lines 15, 44, 55, 81: keep "decided on 15 Dec", add "(S10 done, S09 explored; proposal P23)" on line 55 and 81.

docs/07_project_timeline.md: 13 Dec entries for S07 (verifier 44/49, supervisor 45/52, rerun) and step ⑤ (S10 built, S09 explored, P23 proposal).
`research_steps/README.md` line 29: S07 status "built 2026-12-13 (both tracks)"; add S10 "built 2026-12-13" and S09 "explored, not built (no step box)".
FILE_INDEX.md: add S07 `predictions.csv`, S10 outputs and `figures/S09_dengue_model_explore/explore_table.csv` if step outputs are listed there.
S07 checks/: save verifier 49 as `verifier_2026-12-13_round2.md` and this report's Part A as `supervisor_2026-12-13_round2.md`.

---

## Ordered fix list

1. **Must.** DECISIONS: add P22 (S05/S06) and P23 (step-⑤ checkpoint *proposal*, Claude under autopilot, to be reviewed by Anusha), exact rows in §D1. Do not write anywhere that the fallback is decided.
2. **Must.** Tracker: add Q16 and Q17; update R-E2 (✅ rough check, does not match) and R-E4 (🔄 explored; P23; Q4, Q17); update R-D2…R-D6 for S07 (§D2).
3. **Must.** Replace `explore_full_model.py` with `/tmp/s52/patch/explore_full_model.py` (old one to `archive/`), run it, and check the new `explore_table.csv` against the numbers in C1.
4. **Must.** S09 README §2–§6: exact text C1 (Q16 → Q17; P23 = proposal).
5. **Must.** S10 README §1, §4, §7, §8, §9: exact texts C3 (plain conclusion and the six reasons; use 12.00/11.93/11.95 M and "about 2–10 a day in Jan–May", not the verifier's numbers).
6. **Must.** S07 README: 49-1 (§3 Part C RMSE wording), 49-2 (real-data sentence), 49-6 (5-run averages), 49-5 (§9 accepted-keys line).
7. **Should.** docs/03 line 107 (49-3). S05/S06/S08 §9 guard lines (49-8, with the 21:53/S04 qualifier).
8. **Optional.** 49-9, 49-10 (use 29.8–32.8 °C), 49-4 sentences; S10 legend fix (rerun S10, seconds).
9. **Must.** Records: PROGRESS, flowchart (boxes 4, 9, 10, table, last updated), docs/07 timeline, `research_steps/README.md`, FILE_INDEX (§D2).
10. **Must.** checks/: S07 round 2 (verifier 49, supervisor 52 Part A); S10 (verifier 51, supervisor 52); grep the old method name in them first.
11. **Must.** Wait for `build_step_notebooks.py` to finish; build S08/S10 notebooks; run `python tools/verify_notebooks.py`; all must pass.
12. **Must.** Round-2 check of fixes 1–11 by a verifier, then supervisor confirmation (H3), then the whole-repo old-name grep, then commit/push.
13. **For Anusha (not a fix):** show her S09 README §3–§5 and S10 README §8 and ask for the 15 Dec checkpoint decision (P23) before the proposal is written.

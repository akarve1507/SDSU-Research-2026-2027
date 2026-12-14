# Supervisor 64: S09c_dengue_mordecai (verifier reports 62 and 63; nothing changed in the repo)

## Verdict
CONFIRMED for commit. No blocking fixes. Two optional Low points at the end.

## (a) Verifier problems: agree? fixed?

### Report 62
| Item | Real? | Fix confirmed |
|---|---|---|
| M1 warm-up epidemic (two_waves) | Yes, real and the most important | Yes. warmup_check.csv (two_waves 2,167,051 / 2,167,083 new infectious in 2021; share 0.0031 on 1 Jan 2022; one_wave 10,793 / 0.246). README §8.3, P27, R-E4, flowchart, docs/07 item 70 and PROGRESS 9c all say the better two_waves main fit rests on a warm-up epidemic. A second fit with imports only from 2022 (start_2022_fit.csv) was added. |
| S1 PDR 6.65e-5 | Yes | Yes. BRIERE dict, docstring and README §3.2 use 6.65e-5; 1/PDR at 28 °C = 7.329 days, written 7.3 everywhere (README, PROGRESS, Q20). |
| S2 valley 3.4% | Yes | Yes. §8.6 now says "within 5% ... largest 4.5%, one_wave cases_corrected" (fit_valley.csv 1.0449). The wrong "jumps to 3.7" sentence is gone. |
| S3 "much better" overclaims; outdated "not tested" | Yes | Yes. Flowchart now "timing much better; no 2024 wave when 2022–2023 fit well". Timing gain is real on both tracks (2023 peak: S09 22–29 Dec / 24 Nov; S09c 2022-start fit 8 Sep / 25 Aug). Q20 "not tested by a separate run" removed. |
| S4 one_wave 2024 not reliable | Yes | Mostly. §8.3 says one_wave random runs miss 2022–2023 (21,400 vs 148,912) and that 2024 depends strongly on imports (import_sensitivity.csv). Import numbers not written in the text (see Low A). |
| S5 caveats | Yes | Yes. (a) off-season §8.4 (12,900 vs 1,332); (b) not a blind test §8.7; (c) three values from two years §8.7, lower limit §8.2/§8.3; (d) 2023 peak late §8.4; 2022 too small §8.4 (13,200 / 2,900 vs 39,194). |
| L1 R-E4 separator | Yes | Yes ("Q19, Q20. Test S09c"). |
| L2 PROGRESS peaks | Yes | Yes (sentence replaced by the 2022-start numbers). |
| L3 129,000 wording | Yes | Yes (§8.3 "predicted against 148,912 real reported cases"). |
| L4 fast-mode grid | Yes, harmless | No fix needed. |
| L5 30 °C vs 29.1 °C | Yes | Yes (§3.4 says the peak is not Mordecai's own R0 peak). |

### Report 63
| Item | Real? | Fix confirmed |
|---|---|---|
| S1 Q20 names no fit | Yes | Yes. Q20: "when dengue starts only on 1 Jan 2022 (2023 peak still about 4–6 weeks late; that fit has no 2024 wave, Q21)". 4–6 weeks = 8 Sep / 25 Aug vs 28 Jul. Correct. |
| S2 "no 2024 wave unless warm-up epidemic" too absolute | Yes | Yes. "when 2022–2023 are fitted well" in R-E4, P27, flowchart, docs/07, PROGRESS; §8.5 "with the fitted values". |
| L1 1 Jan 2022 share label | Yes | Yes. start_2022_fit.csv now has both columns: 0.350 → 0.360 (one_wave), 0.200 → 0.212 (two_waves; matches verifier's 0.2122). README §3.6/§6/§8.2 use both. Code records Hs/(Hs+He+Hi+Hr) at the first step with t ≥ 0. |
| L2 coarse grid, no random runs, lower limit | Yes | Yes (§3.6, §8.2). |
| L3 PDR source in P27 / §3.2 | Yes | Yes. |
| L4 FILE_INDEX | Yes | Yes (warmup_check.csv, start_2022_fit.csv listed). |
| L5 2021 source | Yes | Yes. Web check: The Financial Express, 1 Jan 2022, "BD sees 105 dengue deaths in 2021": "a total of 28,429 people were also hospitalised", per DGHS. Wording "Bangladesh as a whole" and "no epidemic of this size" is correct. |
| L6 fast check time | Harmless | No fix needed. |

## (b) Numbers checked against figures/S09c_dengue_mordecai/<track>/ and figures/S09_dengue_model/<track>/
All match:
- §1–§3: Brière values; at 28 °C a pMI 0.1922, a b 0.2098 (a 0.288, pMI 0.667, b 0.728), 1/PDR 7.33; suitability peak 30.0 °C; months Apr–Sep 29.4–30.6 °C, 0.987–0.999; Oct 0.962 (monthly_suitability.csv).
- §6 auto table equals results.json of both tracks (fingerprints f48ea89d1c5af1db / 0691edb5882af29e).
- §8.2: 0.867/0.733, 0.880/0.762; peaks 25 Nov / 18 Nov 2022, 8 Sep / 25 Aug 2023; 4,315 / 1,396 vs 38,546; correlations −0.516 / −0.533 (start_2022_fit.csv).
- §8.3: 2.17 million, 0.3%; reported share 0.4506 / 0.4748 (0.45–0.47); two_waves 0.948 / 0.667, peaks 11 Nov 2022, 1 Nov 2024; one_wave 10,793 / 0.246; 21,410 vs 148,912.
- §8.4: 2023 peaks 6 Oct / 29 Sep; 2022 mean of random runs 13,171 (two_waves) and 2,878 (one_wave) vs 39,194; Jan–Jun 2024 12,926 vs 1,332 (weekly_cases.csv, my own sums).
- §8.6: largest valley ratio 1.0449.
- P27, R-E4, Q20, Q21, PROGRESS row 9c and log, flowchart box 9, docs/07 item 70, FILE_INDEX, research_steps/README.md row: consistent with the above. S09 comparison peaks/scores read from figures/S09_dengue_model.

## (c) Integrity and rules
- `git diff ba65f5f` and `git status` for research_steps/, figures/ and notebooks/S09_dengue_model: empty. No deleted files in git. Earlier S09c outputs moved to figures/S09c_dengue_mordecai/archive/ (4 folders).
- run.py on a copy (/tmp/sup64/repo), RESEARCH_QUICK unset: every step "up to date", S09c both tracks included.
- Notebook rebuilt 04:13 after the 04:02 run; contains "0.200 (0.212)" and the warm-up rows; no error outputs; /tmp/nb9c3.log ends "ALL NOTEBOOKS OK" / "DONE".
- No old four-letter method name and no "guess" in the new folders or added diff lines; no `nn =`.

## Low, optional (not blocking)
A. README §8.3 could give the one_wave import numbers (predicted 2024 reported cases 137,238 / 16,372 / 3,533 for 0.1 / 1 / 10 imports per day, Dhaka column) instead of only "depends strongly on imports".
B. The "timing much better" comparison sets a no-randomness fit (S09c, imports from 2022) against S09 peaks from the mean of random runs. The claim holds either way (late Nov/Dec → Aug/Sep), so this is only a wording point.

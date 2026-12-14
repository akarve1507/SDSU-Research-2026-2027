# Supervisor 68: S09e_dengue_seed (step 5 part c), changes since a53742a

Nothing in the repo was changed. A copy for the run.py check is in /tmp/sup68.

## Verdict: NOT YET CONFIRMED. Three small wording fixes are needed (listed below). No rerun is needed.

## (a) The verifier's problems and the doer's fixes

| # | Verifier problem | Do I agree? | Is the fix correct and complete? |
|---|---|---|---|
| Must 1 | The headline gain holds only at an unrealistic I0 | Yes, for 2024 | **Partly.** The 2024 part is right. But "no gain at 1,000–3,000" and "the gain comes almost entirely from the large I0" go too far for 2022 and for the training fit. See blocking fix B1. |
| Should 2 | The grid edge of the not-immune share, and the coarse I0 grid | Yes | **Mostly.** "Between 10,000 and 100,000" is correct. But one example in the lower-limit sentence does not fit "at the best I0". See blocking fix B3. |
| Should 3 | Late-2021 numbers | Yes | **Mostly.** Both sources check out (see b). But the 580-in-December figure does not give 1,500–4,000. See blocking fix B2. |
| Low 4 | Seed only in Hi | Yes | Done (§8.5). |
| Low 5 | P29 should say the seeded people are not counted as cases | Yes | Done. |
| Low 6, 7 | Notes only | Yes | Nothing needed. |

## (b) Number checks

- **README §6** is filled in by run.py. run.py says it is up to date, and the README did not change in the copy.
- **README §8.1.**
  - The loss goes down at every I0 from 0 to 30,000 and goes up at 100,000. This holds on both tracks and both columns.
  - The not-immune share is 0.20 on two_waves at I0 = 30,000. On one_wave it is 0.20 at 100,000, **but 0.30–0.35 at the best I0 (30,000)**. See B3.
- **README §8.2.**
  - 2022 sums: 19,776 / 23,396 / 2,025 / 4,017, against 39,194 real.
  - 2022 peaks: 4 Nov and 11 Nov.
- **README §8.3** (from scores.csv):
  - two_waves: 0.954 / 0.518 and 0.874 / 0.554, training 0.479.
  - one_wave: 0.730 / 0.331, 0.818 / 0.321, training R² 0.000, 43,553 / 148,912.
  - S09d (from its scores.csv): 0.957 / 0.077 and 0.766 / 0.310.
- **README §8.4:**
  - random 2022 sums 7,021 and 11,577; no-randomness 20,135 and 22,968;
  - Jan–Jul 2024 means 578–1,622 (one_wave) and 385–1,098 (two_waves), real maximum 194;
  - 2023 peaks 13 Oct and 20 Oct, real 28 Jul;
  - 95% band: 19.6–32% and 49–52%.
- **README §8.5:**
  - 30,000 × 0.017–0.020 = 510–610 ("several hundred");
  - first week of 2022: 21 real cases;
  - not-immune shares 0.537–0.582 and 0.225–0.300; S09d 0.893–0.940;
  - at I0 = 1,000–3,000: 2024 R² 0.051 / 0.090 (one_wave) and 0.001 / 0.067 (two_waves), against 0.074 / 0.091 at I0 = 0;
  - 2022 at I0 = 1,000–3,000: 5,972–9,226 and 8,616–12,824.
- **Web check of the news numbers:**
  - The Financial Express, 1 Jan 2022: 28,429 hospitalisations in 2021; 31 of 59 new patients were in Dhaka on 31 Dec.
  - The Financial Express, around 31 Dec 2021: 580 of the 1,172 December patients were from Dhaka.
  - Dhaka Tribune, 27 Dec 2021: 11 new patients, 7 of them in Dhaka; 51 being treated in Dhaka.
  - All confirmed.
- **Records:** P29, R-E4, Q21, PROGRESS row 9e and the log, the flowchart, docs/07 item 72, research_steps/README.md, FILE_INDEX and the S09d README change log all match the files above, apart from the wording problem B1.

## (c) Integrity

- **S09 and S09c:** no difference from a53742a (code, figures, notebooks).
- **S09d outputs:** byte-identical to the archived 14:04 and 14:05 runs and to a53742a. Only manifest.json differs (the fingerprint, the time and the archive path).
- **The S09d code change:** only the `more=()` argument, passed on to `extra`.
- **Nothing deleted:** no D/R entries against a53742a.
- **run.py** (on the copy, RESEARCH_QUICK unset): every step is up to date, including S09e (2bb5a990a2819700 and 962840ba7d18f8f0). The copy is identical to the repo afterwards.
- **Rules:** no old four-letter method name, no "guess" and no `nn` variable in the new or changed files or notebooks. The only hits are rule-mention lines in old check files.
- **The notebook log** ends with ALL NOTEBOOKS OK / DONE.

## (d) Blocking fixes (wording only, no rerun)

**B1. "No gain" and "almost entirely" are too strong.**
- What the saved data show: at I0 = 1,000–3,000 the training loss already drops by about two-thirds of its total drop (from I0 = 0 to 30,000):
  - one_wave: from 29,963 to 23,148, against 19,844 at 30,000;
  - two_waves: from 25,538 to 18,708, against 14,918.
- The predicted 2022 cases also roughly double or triple at I0 = 1,000–3,000 (6,000–12,800 against 2,000–4,000). Only the 2024 gain is absent.
- What to say instead: "at a realistic 1,000–3,000, 2024 is not better than S09d and 2022 stays far too small (about 6,000–12,800 against 39,194)". Also, "the 2024 gain comes almost entirely from the large I0".
- Where to change it:
  - README §8.5 last two sentences ("the better fit comes almost entirely…" → "the better 2024 fit comes almost entirely…");
  - P29;
  - R-E4;
  - PROGRESS row 9e;
  - docs/07 item 72.

**B2. The 580 figure does not support 1,500–4,000.**
- In README §8.5, 580 hospitalisations in December is about 19 a day on average. With the same method (×10 days / 0.0185) that gives about 10,000 infectious people, not 1,500–4,000.
- The 1,500–4,000 range comes from the end-of-December and early-January numbers: 7 a day on 27 Dec, 21 cases in the first week of 2022, and 31 people in hospital on 31 Dec.
- Fix: say that cases were falling through December (580 in the month, about 7 a day by 27 December). Base the 1,500–4,000 on the late-December and early-January numbers. Keep "8–20 times" tied to those numbers. You may add that even the December average (about 10,000) is about 3 times smaller than 30,000.

**B3. README §8.1: one example does not fit "at the best I0".**
- The sentence says the share is at or near its lower limit at the best I0, but its one_wave example is at I0 = 100,000.
- Fix: write "two_waves 0.20 at I0 = 30,000; one_wave 0.30–0.35 at 30,000 and 0.20 at 100,000".

After these three edits, no rerun or notebook rebuild is needed: they touch only §8 text and the records, and run.py does not write those lines. A quick recheck of the edited lines is then enough to confirm the commit.

## Confirmation after fixes

I rechecked the edited lines and ran run.py again on a fresh copy (/tmp/sup68b, RESEARCH_QUICK unset). Every step is up to date, and the copy is identical to the repo afterwards.

- **B1: confirmed.**
  - README §8.5 now says "2024 gain". The training-loss numbers (29,963 → 23,148; 25,538 → 18,708; 19,844 and 14,918), the 2024 R² values and the 2022 ranges all match `seed_comparison.csv`.
  - P29, R-E4, PROGRESS row 9e and docs/07 item 72 now say "2024 not better than S09d, 2022 far too small". That is correct.
  - Q21 ("improves 2022 and 2024 only with an unrealistically large number") is acceptable, because the 2022 improvement is still far too small.
- **B3: confirmed.** The README §8.1 values (0.20; 0.30–0.35; 0.20) match.
- **B2: one remaining error (blocking).**
  - README §8.5 says "31 new patients in Dhaka on 31 December, The Financial Express". In that article (1 Jan 2022), 59 patients were *currently in hospital* nationwide on 31 Dec 2021, 31 of them in Dhaka city. Only 4 were new admissions in 24 hours (nationwide).
  - So the 31 are people in hospital, not new cases. The 1,500–4,000 estimate used 31 as people in hospital (31 / 0.0185 ≈ 1,700), so the range, "8–20 times" and "December average about 10,000, about 3 times" stay right. Only the wording is wrong.
  - **Fix:** "31 patients in hospital in Dhaka on 31 December, The Financial Express".
  - The rest of B2 is right: 580 in December ≈ 19 a day; 7 new in Dhaka on 27 Dec (Dhaka Tribune); 21 in the first week of 2022.
- **Correction to my section (b) above:** "31 of 59 new patients" should read "31 of 59 patients currently in hospital (4 new admissions nationwide in 24 hours)".

**Verdict:** CONFIRMED for commit once that one wording change is made in README §8.5. No other changes are needed, and no rerun is needed.

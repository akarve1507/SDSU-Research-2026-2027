# Supervisor 57: S08 extras and S09 full dengue model (after the doer's fixes to verifier 56)

Supervisor only; nothing in the repo was changed. run.py ran on a copy (/tmp/suprepo) with RESEARCH_QUICK and RESEARCH_OUT unset.

## Verdict: NOT CONFIRMED. 4 blocking fixes (B1–B4) below. After them: rerun S09, rebuild notebooks, verify, then commit.

## (a) Verifier 56 problems: real? fix correct and complete?

| # | Problem | Real? (rank) | Doer's fix |
|---|---|---|---|
| Must 1 | Imports were ι·Hs/N_H, text said ι per day | Agree, Must | Correct. Event 16 = np.full(G, imp), Hs→Hi. Docstring, README §3.1/§3.3, P24 and config agree. |
| Must 2 | "Mosquitoes per person" was really C/N_H | Agree, Must | Correct in code, CSV, figure, README, P24, R-E4 and PROGRESS. Adult females per person are reported (320.6/312.8/114.4/209.8), and adults/C = 3.49–3.59 ("about 3.5" is right). **Incomplete:** tracker Q17 still says "the number of mosquitoes per person (C / N_H)". Blocking fix **B3**. |
| Should 3 | "Only the product is fitted" too strong; valley ranges | Agree, Should | Correct for the wording ("cannot tell apart", "(coarse grid)"). Product ranges 18.1–22.6 and 19.7–25.6 match, and so does loss within 2% / 4% (max 1.0195 / 1.0397). **One number is wrong:** in §8.1, ρ along the valley is 0.0137–0.0735, not "about 0.02–0.07". Blocking fix **B4**. |
| Should 4 | 2024 statement left out the random runs | Agree, Should | Correct. §8.3 now says the correlation is negative for both kinds of fit (all 8 values are negative), and the tracker and PROGRESS no longer say "too small". |
| Should 5 | Not fully out of sample | Agree, Should | Correct in code (`params_without_test_year`), README §1 and P24. **Incomplete:** README §4 still says "S02 (`params_all_years`)". Blocking fix **B2**. |
| Should 6 | Year-end "peaks" are not peaks | Agree, Should | **The fix is wrong in 3 of 5 flagged cases.** See B1 below. |
| Should 7 | P23 "Who" column stale | Agree, Low/Should | Correct. |
| Low 8 | Clipping bias | Agree, Low | Correct (§8.7). |
| Low 9 | Partial last week plotted | Agree, Low | Correct. The figure uses only full weeks, and the line ends at 27 Dec 2024. |
| Low 10 | Notebook note | Agree, Low | Correct (§8.9). S09 is not in HEAVY. The notebook outputs equal the full results.json values (checked), and the archive timestamps give about 50 s per run. |
| Low 11 | S08 band narrower than 64-path band | Agree, Low | Correct (S08 note 7). 1/√(2·63) = 8.9%, so "about 9%" is right. |
| Low 12 | Coverage wording | Agree, Low | Correct. The new §8.4 gives the numbers (about 28%, 17–19%). |
| Low 13 | Hidden-layer table is a single seed | Agree, Low | Correct (S08 note 6). |

## (b) Number check against saved outputs
All of these match the CSVs and results.json:
- S09 README §6: auto-filled and identical to results.json.
- S09 README §3.2: N_H 10,278,882.
- §8.1: C/N_H 87–89 and adults 313–321 (87.21/89.40 and 312.8/320.6); two_waves 32.8/0.736 and 60.2/0.371.
- §8.3: 42,397 ("about 42,400") vs 38,546; 35,893.
- §8.4: 28,045 vs 96,454; 81,491 vs 107,540; band coverage 27.5/27.5 and 16.7/18.6.
- §8.5: 0.1/day gives a larger 2024 wave and 10/day a smaller one, and 1/day has the lowest loss in all 4 cases.
- P24, R-E4, R-B5, R-G1, PROGRESS rows, docs/07 items 66–67 and the flowchart.
- S08 additions: 94.37/90.8/86.78, 98.3; 95.14/91.21/86.9, 19.5; z = 1.960/1.645/1.440.

Wrong or stale:
- §4: `params_all_years` (B2).
- §8.1: ρ range (B4).
- §6 and §8.2 peak labels (B1).
- Q17 label (B3).

## (c) Code against the README
These are right:
- Imports are constant, with noise √ι·dW in the random version. This is consistent with Allen's method.
- Adults: (Ms+Me+Mi)/N_H at the end of each day, averaged over 2022–2024, without randomness.
- params_without_test_year is used.
- DEPENDS includes S04.
- The figures are correct: only axes, titles and legends, and no partial week.

**The peak logic is wrong.** `jp >= nfull - 2` marks the last two weeks of a year as "still rising" without checking whether the series rises. Mean of the random runs, from weekly_cases.csv:
- one_wave 2022, both columns: still rising into Jan 2023 (136.6 → 140.9; 153.3 → 156.4). The label is **correct**.
- one_wave 2023, Dhaka: the max is 22 Dec (1139.0), then 1137.2 and 1134.1. It is not rising. The label is **wrong**.
- one_wave 2023, corrected: the max is 29 Dec (1266.35), then 1262.8. The label is **wrong**.
- two_waves 2022, Dhaka: the max is 23 Dec (421.01), then 414.3. The label is **wrong**.

Also, on one_wave the mean does not make a yearly wave after late 2023. It stays at 985–1,539 (Dhaka) and 1,014–1,671 (corrected) per week from Dec 2023 to the end of 2024, highest on 12 Apr 2024. So §8.2's "on one_wave still rising at the end of December" misdescribes it.

## (d) Pipeline and rules
- run.py: every step is "up to date" for both tracks, S09 included (fac6f593f36857d8 and 86570f9faaf80736).
- Old method name: only in rule lines (CLAUDE, START_HERE, DECISIONS C6, docs/03 rule line) and one pre-existing chat excerpt from the first commit. Nothing new.
- No "guess" in the new text. No `nn` variable (only torch.nn).
- Nothing deleted: the old S09 README was renamed into archive/, and the older runs are in figures/*/archive.

## Blocking fixes

**B1 (Must): peak "still rising" logic and text.**

In `research_steps/S09_dengue_model/step_code.py`, replace

```
            mf = np.where(full[m], Wk.mean(1)[m], -np.inf); jp = int(np.argmax(mf)); nfull = int(full[m].sum())
            peaks[Y] = (str(pd.Timestamp(wk_end[m][np.nanargmax(yy[m])]).date()),
                        str(pd.Timestamp(wk_end[m][jp]).date()) + (' (still rising at the end of the year)' if jp >= nfull - 2 else ''))
```

with

```
            mw = Wk.mean(1); mf = np.where(full[m], mw[m], -np.inf); jp = int(np.argmax(mf)); gj = int(np.flatnonzero(m)[jp])
            rising = gj + 1 < nw and bool(full[gj + 1]) and mw[gj + 1] > mw[gj]   # next week (in the next year) is higher
            peaks[Y] = (str(pd.Timestamp(wk_end[m][np.nanargmax(yy[m])]).date()),
                        str(pd.Timestamp(wk_end[m][jp]).date()) + (' (still rising at the end of the year)' if rising else ''))
```

Expected result: only one_wave 2022 (both columns) is marked. The other numbers do not change (same seed).

Replace README §8.2 with:

"2. The timing is wrong (mean of the random runs). On two_waves the 2023 wave peaks on 24 Nov; the real peak is 28 Jul. On one_wave there is no clear yearly wave after 2023. The cases rise through 2023 and stay at about 1,000–1,500 per week (Dhaka column) and 1,000–1,700 (cases_corrected) from December 2023 to the end of 2024, highest in April 2024. So the one_wave peak weeks of 2023 and 2024 are only the highest weeks of this long plateau. With temperature only, the model cannot give the earlier peak of 2023."

Keep §8.6. Then:
1. `python research_steps/run.py --force S09_dengue_model`
2. `python tools/build_step_notebooks.py`
3. verify_notebooks on S09

**B2 (Should, stale text):** README §4: replace "S02 (`params_all_years`)" with "S02 (`params_without_test_year`)".

**B3 (Must 2 incomplete):** tracker Q17: replace "the number of mosquitoes per person (C / N_H)" with "the carrying capacity of the aquatic stage per person (C / N_H)".

**B4 (number):** README §8.1: replace "The reported share ρ also changes along the valley (about 0.02–0.07)." with "The reported share ρ also changes along the valley (about 0.01–0.07)."

## Not blocking (recommended)
- PROGRESS line 19 (13 Dec history row) and P23's quoted earlier text still say "mosquitoes per person" for C/N_H. These are dated records. Optionally add "(C / N_H, the carrying capacity per person)" to PROGRESS line 19.
- §8.4 could add that one_wave's 2024 coverage (40%/34%) comes from a band about 2,400 cases wide (band_coverage.csv), not from a good match.

## Confirmation after fixes

CONFIRMED for commit. Each fix was checked:
- **B1:** The code now uses the next-week test (`rising = gj + 1 < nw and full[gj + 1] and mw[gj + 1] > mw[gj]`). README §6 marks only one_wave 2022 (both columns) as still rising, which matches weekly_cases.csv. The new §8.2 text is as given, and its numbers match (985–1,539 / 1,014–1,671 per week, highest on 12 Apr 2024).
- **B2:** README §4 now names `params_without_test_year`.
- **B3:** Q17 now says "carrying capacity of the aquatic stage per person (C / N_H)".
- **B4:** §8.1 now says "about 0.01–0.07".
- **Optional §8.4 sentence:** correct. The one_wave 2024 95% band is 40.0% / 34.0% and its mean width is 2,415 / 2,444 cases per week, so "about 2,400" holds.

Pipeline and rules:
- All 7 CSVs per track are byte-identical to archive 2026-12-14_012156_one_wave_fac6f593f36857d8 and 2026-12-14_012257_two_waves_86570f9faaf80736 (cmp).
- run.py on a fresh copy (RESEARCH_QUICK unset): every step is up to date.
- The S09 notebook has the new labels.
- The check copies contain no old method name.
- No files were deleted.

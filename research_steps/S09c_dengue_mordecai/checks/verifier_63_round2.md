# Verifier 63 (round 2): S09c fixes after report 62 (fresh check; nothing fixed)

## Must
None.

## Should
S1. Q20 (tracker) says "the 2022–2023 fit and timing are much better (2023 peak still about 4–6 weeks late); may we use them?" The 4–6 weeks comes from the fit with imports only from 1 Jan 2022 (start_2022_fit.csv: 8 Sep one_wave, 25 Aug two_waves, against real 28 Jul). That fit fails in 2024, and Q20 does not say which fit it means. In the main fit the 2023 peak is 9–10 weeks late (6 Oct / 29 Sep two_waves; 20 Oct / 3 Nov one_wave). Name the fit in Q20, and say in the same sentence that 2024 fails (Q21).
S2. "No 2024 wave unless there is a (made-up) warm-up epidemic" (R-E4; the same idea in P27, the flowchart and docs/07) is a little too absolute. The one_wave main fit has no warm-up epidemic (10,793 infections in 2021, not-immune share 0.246 on 1 Jan 2022), yet its random-run mean has a 2024 wave (38,463 against 38,546). That happens only because the random runs mostly miss 2022–2023 (21,410 against 148,912). Suggested wording: "no 2024 wave when 2022–2023 are fitted well, without a warm-up epidemic". README §8.5 "the model cannot give a wave every year" should likewise say "with the fitted values".

## Low
L1. Label in start_2022_fit.csv, results.json and README §3.6: "not-immune share on 1 Jan 2022" is the share at the start of the warm-up year (s0). Births and deaths during 2021 raise it. In my own run with imports only from 2022 (two_waves, C/N_H 4.04 and 0.4125, s0 0.2), the share on 1 Jan 2022 was 0.2122, not 0.200. Either record the true 1 Jan 2022 share, or say "at the start of the warm-up year (about +0.012 by 1 Jan 2022)".
L2. The second fit (start_2022_fit.csv) is coarse grid only: C/N_H 49 log points, s0 step 0.05, no finer grid, no random runs. On two_waves s0 is again at the lower limit (0.200). README §3.6 / §8.2 do not mention any of this.
L3. P27 still says "values as listed in Nat. Commun. 12: 1233"; the PDR constant now comes from the Mordecai supplement Table S2 (6.65e-5). The README §3.2 lead sentence says the same, although its PDR bullet explains the change. Add "(PDR from the 2017 supplement)".
L4. FILE_INDEX.md line 293 lists only `temperature_suitability.csv` and `monthly_suitability.csv` beside the S09 outputs; `warmup_check.csv` and `start_2022_fit.csv` are missing.
L5. README §8.3 "Dhaka had no such epidemic in 2021" has no source. 2021 had a moderate dengue season in Dhaka, but nothing near 2.17 million infections. Say "no epidemic of this size" and give a source, or soften the wording.
L6. Fast-mode notebook check (as in report 62, L4): S09.quick() reduces only the main grid. The warm-up check and the start-2022 fit use the full grid (833 runs), so the fast check took 370 s. That is acceptable.

## Confirmed
- Source patch (s09_copy): the three replacements are each asserted unique. The patched simulate (imports_from_2022=False) gives exactly the same daily output as S09.simulate with only the rate functions replaced (np.array_equal True, two parameter sets, two_waves). With imports_from_2022=True there are 0 infections in the warm-up and 1 per day from 1 Jan 2022. The warm-up count includes imports (365). The share on 1 Jan 2022 is recorded after the first hour of 2022 (negligible). S9.run uses the patched simulate as a global. Script: /tmp/v62/patch.py.
- warmup_check.csv agrees with my independent trace in report 62 (/tmp/v62/warm.py): two_waves 2,167,051 new infectious in 2021, share 0.0031 on 1 Jan 2022.
- PDR = 6.65e-5 in code, docstring and README; 1/PDR at 28 °C = 7.33 days, written as "7.3" (README, Q20, PROGRESS).
- S09 unchanged: `git diff ba65f5f` of research_steps/S09_dengue_model, figures/S09_dengue_model and notebooks/S09_dengue_model is empty. The old S09c outputs were moved to figures/S09c_dengue_mordecai/archive/ (not deleted). Nothing deleted in git.
- README §6 table: every results.json summary row of both tracks is present, word for word.
- Every number in README §8 (items 1–4, 6), P27, R-E4, Q20, Q21, PROGRESS row 9c and docs/07 item 70 matches results.json, start_2022_fit.csv, warmup_check.csv, scores.csv, weekly_cases.csv and fit_valley.csv. Checked values:
  - 0.867/0.733 and 0.880/0.762;
  - peaks 25 Nov / 18 Nov 2022 and 8 Sep / 25 Aug 2023;
  - 4,315 and 1,396 against 38,546; correlations −0.52 and −0.53;
  - 2.17 million and 0.3%; reported share 0.45–0.47;
  - 0.948 / 0.667; 10,800 and 0.25; 21,400;
  - 2022 totals 13,200 and 2,900 against 39,194;
  - January–June 2024: 12,900 against 1,332;
  - valley largest 4.5% (one_wave cases_corrected 1.0449).
- run.py with RESEARCH_QUICK unset: all steps up to date.
- Notebook rebuilt; outputs contain the new rows, with no error outputs. /tmp/nb9c2.log: "ALL NOTEBOOKS OK", DONE (370 s).
- Rules: no old method name, no "guessed", no `nn =` in the new files or added lines.

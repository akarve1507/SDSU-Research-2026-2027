# Supervisor 61: removal of the rain step S09b (nothing changed in the repo)

Base: commit e5cf6af; work checked: staged index (`git diff --cached -M`). Verifier report: 60.

## Verdict: CONFIRMED for commit. No blocking fixes.

## (a) Verifier problems: real, and fixed correctly
| # | Real? | Fix checked |
|---|---|---|
| S1 Q20 "so ... October–December" | Real (S09 README rows 45/54/68/77, §8 point 2: no October peaks; one_wave no clear wave after 2023; cause stated as fact) | Fixed: no "so"; "November–December, or no clear wave on one_wave after 2023; S09 README §8"; "A likely reason, not tested by a separate run". Matches S09 table (two_waves 2023 peak 24 Nov, 2022 16/23 Dec; one_wave 2022 still rising 30 Dec, 2023 22/29 Dec). |
| S2 only 10 notebooks run | Real (CLAUDE.md asks for the no-argument run) | Fixed: /tmp/vnb_all.log has 24 "--> OK", "ALL NOTEBOOKS OK", "DONE"; 24 = number of .ipynb outside archive. |
| S3 Q20 numbers with no source | Real | Fixed: points to `figures/archive/S09b_dengue_rain/<track>/temperature_suitability.csv` and `monthly_suitability.csv`. |
| S4 P25 not closed | Real | Fixed: P25 "Replaced by P26"; P26 "Way B (rain model) is not planned now". |
| L1 P26 citation | Real | Fixed: "27.5 °C (Q20)", "γ_m ... (Q19)". |
| L2 full stop | Real | Fixed ("(Q19, Q20). Removed ..."). |
| L3 trailing blank line | Real | Fixed: file ends "(P26). |\n". |
| L4 14 Dec log row | Real (acceptable as history) | Row now notes Q20 was reworded. |
| L5 untracked config copy | Real | Fixed: staged as `A`. |

## (b) Nothing deleted, nothing else changed
- All 117 S09b paths of e5cf6af exist under research_steps/archive/, notebooks/archive/, figures/archive/ (0 missing). 116 are R100; the README is R097 (only the archived header and pointers added).
- Config copy equals the removed tracks.yaml lines, plus one header comment. tracks.yaml diff: only the 8 `dengue_rain` lines removed. run.py: only S09b removed from ORDER.
- `python research_steps/run.py` (RESEARCH_QUICK unset) on a copy (/tmp/sup61): every step and track S01–S10 "up to date"; no file changed.
- S09 code, figures, notebook: no diff against e5cf6af.
- No unstaged or untracked changes left.

## (c) Records: accurate and consistent
Numbers checked against figures/archive/S09b_dengue_rain/{one_wave,two_waves}/ (same in both tracks):
- Highest relative suitability at 27.5 °C (grid of 0.5 °C) -> "about 27.5 °C" correct.
- March mean 27.17 °C, suitability 0.9996 (highest month) -> "March, 27.2 °C, most suitable month" correct.
- April–September means 29.4–30.6 °C -> "hotter from April to September" correct.
- 1 / γ_m at 28 °C = 1,940.6 days -> "about 1,941 days" correct (also e^(0.0768·28)/(5e4/3)).
Q20, P25, P26, R-E4, PROGRESS (row 9b, 2 log rows), flowchart (header and box 9), research_steps/README.md (row S09b), FILE_INDEX (S09b line), docs/07 item 69: all say S09b is removed and archived under P26 and agree with each other. No live path points to the old S09b folders.

## (d) Rules
Added lines: no old four-letter B method name, no "guess"/"guessed". Old-name hits elsewhere are pre-existing and not in this change set.

## Notes (not blocking, optional at the next edit)
1. Q20 says "figures in ... .csv"; these are tables, not figures ("tables in" would be more exact).
2. October (28.5 °C) is also above 27.5 °C; "hotter from April to September" is still true but not the whole list.

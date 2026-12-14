# Supervisor 59: S09b_dengue_rain (rain test, way A), uncommitted on top of d71f7c2

Supervisor only; nothing in the repo was changed. run.py was run on a copy (/tmp/sup59/repo).

## Verdict
NOT YET CONFIRMED: 1 small blocking fix (B1). Everything else is correct. After B1, a re-check of the one new number is enough.

## (a) Verifier 58 problems and the doer's fixes

| Item | Agree? | Fix correct and complete? |
|---|---|---|
| S1 cause stated as fact, March left out | Agree (real) | README §8.3: yes. It says "A likely reason (not tested by a separate run)" and mentions March 27.2 °C as the most suitable month (0.9996), the 1.7% share and hourly vs daily temperatures. PROGRESS row 9b, Q20 and docs/07 item 68 are softened ("likely reason"). Q20 and PROGRESS do not mention March. That is acceptable because they are labelled "likely" and do not claim October–November is best. Recommended text in N1. |
| S2 loss comparison is coarse-grid only | Agree (real; numbers re-checked) | Yes. §8.1 says "on the coarse grid" and gives the refined comparison "within 0.3% (slightly lower in two cases, slightly higher in two)". Checked: one_wave Dhaka 52,449 vs 52,458 (−0.02%), one_wave corrected 55,009 vs 54,987 (+0.04%), two_waves Dhaka 41,331 vs 41,372 (−0.10%), two_waves corrected 43,445 vs 43,347 (+0.23%). |
| L1 L shown when w = 0 | Agree | Yes. The summary shows "0 / - (no rain)", the CSVs have an empty L, and the figure title says "w = 0, no rain". But see B1, a related label problem the verifier missed. |
| L2 June 2022 rain | Agree | Yes. Recomputed from the data file: 13.456 in = 341.8 mm, and the README says "13.46 in, about 342 mm". |
| L3 R-E4 full stop | Agree | Yes. |
| L4 P25 wording | Agree | Yes ("fitted together with the S09 fitted values (C / N_H, not-immune share, reported share)"). |
| L5 §8.3 "so rain does change..." | Agree | Not done: the sentence is unchanged. Non-blocking; text in N2. |
| L6 2024 total | Agree | Yes. §8.1 says 36,977 without rain and 24,842 with w = 0.25 (coarse grid), real 38,546, which matches rain_weight_comparison.csv. |

## B1 (blocking): "best with rain" row shows the no-rain loss for one_wave cases_corrected
- Where: `research_steps/S09b_dengue_rain/step_code.py` line 221 takes `g["loss (training weeks)"].min()` over **all** w, w = 0 included.
- Effect: for one_wave cases_corrected, README §6 / results.json show "55,009 / 55,009". But every rain run (w > 0) is worse there. The best with rain is w = 0.25, with loss 55,136 (`rain_weight_comparison.csv`). So the row labelled "best with rain" holds a no-rain number. The fast-mode notebook check shows the same problem in all four cases.
- Fix (code), line 221:
  ```python
  summary[f'{name}: best training loss without rain (w = 0) / best with rain (coarse grid)'] = f'{g.loc[0.0, "loss (training weeks)"]:,.0f} / {g.loc[g.index > 0, "loss (training weeks)"].min():,.0f}'
  ```
  Then run `python research_steps/run.py` (S09b, both tracks) and rebuild the S09b notebook.
- Expected new values:
  - one_wave cases_corrected: "55,009 / 55,136".
  - The other three are unchanged: 52,532 / 52,460; 41,677 / 41,646; 43,845 / 43,643.
- README §8.1: replace
  "and the best training loss with rain is at most 0.5% lower than without rain (one_wave: 52,532 → 52,460; two_waves: 41,677 → 41,646 and 43,845 → 43,643)."
  with
  "and the best training loss with rain is at most 0.5% lower than without rain (one_wave: 52,532 → 52,460; two_waves: 41,677 → 41,646 and 43,845 → 43,643); for one_wave cases_corrected it is 0.2% higher (55,009 → 55,136), so no rain (w = 0) is chosen there."
  (Check: 55,135.68 / 55,009.16 = 1.0023.)

## Non-blocking (recommended)
- N1. Add March to Q20 and PROGRESS row 9b. After "Dhaka is hotter from April to September", add: "(March, 27.2 °C, is the most suitable month, but has few cases)".
- N2. README §8.3, first sentence (L5): "The aquatic stage is almost always full (A / C between 0.97 and 0.99 on most days), so the mosquitoes follow C and rain does change their number, but not the timing of the waves."
- N3. `fitted_values.csv`: L is written "14.0" on one_wave (a NaN in the column makes it a float) and "14" on two_waves. This is cosmetic.
- N4. PROGRESS: the header still says "Last updated: 2026-12-13", and there is an extra blank line after the last meeting-log row.

## (b) Numbers checked against the saved outputs
All of these match `figures/S09b_dengue_rain/<track>/` (results.json, fitted_values.csv, rain_weight_comparison.csv, monthly_suitability.csv, temperature_suitability.csv) and `figures/S09_dengue_model/<track>/fitted_values.csv`.

**README §3:**
- grids 25 × 9 × 5 × 4;
- refine 15 × 15;
- the June 2022 rain value.

**README §6:** auto-filled, the same as results.json.

**README §8, note 1:**
- 52,532 → 52,460, 41,677 → 41,646 and 43,845 → 43,643 (largest drop 0.46%);
- w = 0.25 and L = 14 (w = 0 for one_wave corrected);
- refined vs S09 within 0.3%, two lower and two higher;
- 36,977 / 24,842 / 38,546.

**README §8, note 2:**
- 2023 peaks 17 Nov (two_waves) and 22 Dec (one_wave); real 28 Jul;
- 2024 correlation negative in all four cases.

**README §8, note 3:**
- A / C 0.97–0.99;
- March 27.2 °C, suitability 1.00;
- April–September 29.4–30.6 °C, 0.77–0.91;
- October 0.97, November 0.96;
- 27.5 °C;
- the surviving share is about 0.016–0.017 at 26–30 °C, so "about 1.7%" holds;
- few real cases in March (about 16 a week).

**README §8, notes 4–5:**
- 1 / γ_m at 28 °C = 16,666.7 / e^2.1504 = 1,940.6 days;
- A / C maximum 1.389 / 1.400.

**DECISIONS, tracker, PROGRESS, docs/07:** DECISIONS P25, tracker R-E4, Q19 and Q20, PROGRESS row 9b and docs/07 item 68 are all consistent with the values above.

## (c) Code, runs and rules
- `git diff d71f7c2 -- research_steps/S09_dengue_model figures/S09_dengue_model` is empty, and there are no untracked files there. S09 is unchanged.
- run.py (RESEARCH_QUICK unset, on a copy): all 21 items are up to date, including S09b one_wave `3fb6f7e3a5895493` and two_waves `67be466627f1bd22`.
- /tmp/nb9b.log ends with "ALL NOTEBOOKS OK" and "DONE". The saved notebook holds the full-run outputs (200 random runs).
- Nothing was deleted. Earlier S09b runs are kept in `figures/S09b_dengue_rain/archive/`.
- Rules:
  - The old method name and "guess" do not appear in the new files, the diff or the CSVs. The only hits are inside base64 image data in the notebook, which are false matches.
  - No `nn` variable.
  - The figures have no extra notes or captions.
  - The verifier copy in `checks/` has the old name replaced by "[old method name]".
- Both figures were looked at for both tracks. The titles show "no rain" when w = 0.

## Confirmation after fixes
- **B1: done correctly.** Line 221 now uses `g.loc[g.index > 0, "loss (training weeks)"].min()`. The README §6 rows read:
  - one_wave: 52,532 / 52,460 and 55,009 / 55,136;
  - two_waves: 41,677 / 41,646 and 43,845 / 43,643.

  These are the expected values.
- **Only the summary changed.** I compared the new outputs with the previous run in the archive (one_wave `021311_..._3fb6f7e3a5895493`, two_waves `021405_..._67be466627f1bd22`). Every CSV and PNG is byte-identical on both tracks. Only `manifest.json` differs. In `results.json`, one_wave differs in that one row only; two_waves is identical.
- **§8.1:** the replacement text is in as given (0.2% higher, 55,009 → 55,136, so w = 0 is chosen there).
- **N1:** the March clause is added to Q20 and PROGRESS row 9b.
- **N2:** the §8.3 first sentence is replaced as given.
- **N4:** the PROGRESS header now says 2026-12-14, and the extra blank lines are removed.
- **N3:** left as is. It is cosmetic and does not block.
- **Notebook:** /tmp/nb9b2.log ends with "ALL NOTEBOOKS OK" and "DONE".
- **run.py** (RESEARCH_QUICK unset, on a fresh copy): every item is up to date.
- **S09:** code and outputs are still unchanged vs d71f7c2.
- **Rules:** the old method name and "guess" do not appear in the diff or in the S09b README and code. Nothing was deleted.

**Verdict: CONFIRMED for commit.**

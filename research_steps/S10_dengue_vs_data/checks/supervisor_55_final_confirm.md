# 55. Supervisor: final confirmation before commit, 2026-12-13

Fresh context. Nothing in the repo was changed. run.py and verify_notebooks.py were run on a full copy (`/tmp/s55/repo`); after the run the copy was identical to the repo (`diff -rq`, no differences).

## (a) The doer's fixes for round-2 report 54

| # | Fix | Checked against | Result |
|---|---|---|---|
| 1 | S06 README §9: "(21:55 and 21:56)" | `figures/S06_experiments/one_wave/manifest.json` run_at 21:55 (fingerprint b14845b060f0343f), `two_waves` 21:56 (87561293b7b85e76); README §6 headers say the same | Correct |
| 2 | tracks.yaml S08 comment "about 17–28 s per run" | `training_runs.csv`: one_wave 17.06–18.21 s, two_waves 17.00–18.48 s; supervisor 53 §2: patched runs 20.3–27.7 s | Correct (covers both) |
| 3 | S10 README §8 item 4 "by more than 0.001", two_waves 0.461 at 7 days | Recomputed from S01 `daily_data.csv` and S04 `daily_adults.csv` (column "M random mean (seed 1)", reported column, 8 missing days dropped): one_wave 0.356 / 0.345 / 0.328 / 0.277 / 0.199 at 0 / 7 / 14 / 30 / 60 days (highest at 0 days); two_waves 0.460 / 0.461 / 0.456 / 0.434 / 0.400 | Correct at 3 decimals. See note A |
| 4 | PROGRESS plan row "(S07, S08, S10 done; S09 explored; proposal P23)" | PROGRESS line 61 | Correct |
| 5 | PROGRESS tracker row Q1–Q18 | The tracker has Q15–Q18; Q18 is the last | Correct |
| 6 | PROGRESS S07 row: track labels and the C8 exceptions | `partC_regression_ttest.csv`: Part A λ = 1, 7 days: two_waves vs exact mean p = 0.039866; vs data one_wave p = 0.020797, two_waves p = 0.049116; every other p ≥ 0.083. `results.json`: λ = 0, 1 day: 0.032% (one_wave) and 0.005% (two_waves) | Correct, in the right order |
| Info | docs/10 line 26 "its own prediction" | docs/10 has no "guess" left | Correct |
| Low 7 | S08 marked done | Accepted: this report confirms S08 | Resolved |
| Low 8 | checks/ names | Report 54 is in the checks/ of S07, S08 and S10. All three copies equal the audit file, with only the old name replaced | Accepted |

## (b) Spot-checks of what verifier 54 said had passed

1. **S08 README §6 vs `results.json`.** All 9 values for both tracks are identical, including 0.219 / 6.77 / 0.013 / 4.11 / 6.4, p 0.8452, −0.0051 / 184.3 and 0.097 / 2.67 / 0.011 / 2.7 / 2.98, p 0.8406, 0.0046 / −133.1. The README fingerprints (6695339affcf85d0, b8b48e56621745ca) match the ones run.py reports.
2. **S09 README table vs `explore_table.csv`** (seed 1e-05, immunity 0). Rows 12, 14, 16, 20, 28 and 64 match (102/123/150 … 9,820,301/15,486/13). The 0.5–11 row maxima 54 / 43 / 35 match the 11-per-person row (53.6 / 43.4 / 35.3).
3. **S10.** Yearly cases are 39,220 / 109,834 / 39,133. M ranges are 28,439–36,845 and 22,310–37,483. The 2024 predicted totals are 75,359 / 79,028 (`results.json`). The 2024 R² is −0.373 / −0.398, inside "−0.35 to −0.40". The 2024 correlation is 0.574 / 0.509, inside "0.51–0.59".
4. **S07.** The smallest other real-data p is 0.2979 (one_wave, A, 1 day, λ = 1). That matches.
5. **P23** is written as "proposal, not decided … to be reviewed by Anusha". P19 calls it "P23 proposal". G9 and P14 stay in force.
6. **Old method name.** Outside archive/, it appears only in the rule lines (CLAUDE.md, START_HERE, DECISIONS, docs/03, docs/06) and in the earlier audit and chat files. Nothing new.

## (c) Runs

- `python research_steps/run.py` with RESEARCH_QUICK unset: all 17 step/track pairs are "up to date", S01 to S10, and nothing was rerun.
- `python tools/verify_notebooks.py notebooks/S*/S*.ipynb`: "ALL NOTEBOOKS OK".

## Notes (do not block the commit)

A. **[Low] S10 README §8 item 4, "by more than 0.001".**
- At full precision, the largest rise for two_waves is 0.0015 at 4 days (0.45998 → 0.46145).
- At the 3 decimals the README uses, this reads 0.460 → 0.461, a rise of 0.001, so the sentence holds as written.
- An exact wording would be "by more than 0.002" or "(largest rise 0.0015, at 4 days)".
- Optional. It changes nothing else, because §8 is not in the notebooks or the fingerprints.

B. **[Low] The notebooks carry the old yaml comment.**
- Every notebook has a `%%writefile research_steps/config/tracks.yaml` cell. In all 9 notebooks, built at 22:56–22:57, that cell still says "about 20–25 s per run".
- This is the only line that differs between the notebook file cells and the repo files. Every other copied file matches exactly.
- It is a comment only: the fingerprints and run behaviour do not change, and all notebooks pass.
- Fix it at the next notebook rebuild, or accept it.

## Verdict

**CONFIRMED for commit.** All fixes for Low 1–6 and the Info item are correct and complete, and the spot-checked numbers match the saved outputs. run.py is up to date, the notebooks pass, and P23 is a proposal. Notes A and B are optional and do not block the commit.

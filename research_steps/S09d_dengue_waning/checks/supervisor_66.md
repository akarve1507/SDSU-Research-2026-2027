# Supervisor 66: S09d (step 5 part b, fading immunity), vs commit 82ac716

Supervisor only. Nothing was changed in the repo. (run.py was run on a copy, /tmp/sup66.)

## (a) Verifier 65 problems: real? fixed?

| # | Real? | Fix correct and complete? |
|---|---|---|
| Must 1 (not-immune share at the wrong time) | Yes. | Yes. The code re-simulates each fitted set of the main run with scalar OMEGA_W and saves `LAST_DIAG[1]` in `start_share_check.csv`. It also adds a results.json row. The values are one_wave 0.821→0.893 and 0.893→0.936; two_waves 0.893→0.936 and 0.900→0.940. These match the verifier's own re-simulation. §8.4 now says "about 89–94% … on 1 Jan 2022" with "82–90% at the start of the warm-up year". Both ranges are correct. The notebook shows the new rows. One gap: `FILE_INDEX.md` does not list the new file (see (d)). |
| Should 2 (training loss overstated) | Yes. | Yes. The docstring, README §8.1, P28 and PROGRESS now say "do not pin down (well)". The loss is lowest for lifelong, which gives no 2024 wave. The +11% / +15% figures are correct: 29,963/27,093 = 1.106 and 25,538/22,183 = 1.151 (Dhaka column, coarse grid). |
| Should 3 ("before any check") | Yes. | Yes. §9 says the 2024 table already existed when 2 years was chosen, and that 1 year would score better. The table confirms 1 year has the higher 2024 R² on both tracks and both columns. The verifier's optional point about the first run's main result was not added. That is fine. |
| Should 4 (one_wave random weakness) | Yes. | Yes. §8.3 gives training R² 0.027, 44,263 vs 148,912, no-randomness 0.730, 2024 0.324 / −0.293 / 69,479, and no-randomness 0.694 / 0.056. All match scores.csv. |
| Should 5 (tracker gives only the success) | Yes. | Yes. R-E4 adds no-randomness R² 0.077 and "one_wave weak". Q21 adds "too small without randomness, one_wave weak". PROGRESS 9d has 0.324 / −0.293 and 0.077. |
| Should 6 (Salje et al.) | Yes. | Yes. §3.2 states the difference and the reason (cross-protection, not lifelong homotypic immunity). |
| Should 7 (early 2024 too high) | Yes. | Yes. §8.5: two_waves 370–820 per week, one_wave 840–1,930, real below 200. Recomputed from weekly_cases.csv for Jan–Jul 2024 weeks, Dhaka column: random mean 365–823 and 841–1,931, real max 194. Correct. |
| Low 8 (grid edge) | Yes. | Yes. §8.6 says two_waves cases_corrected 0.900 is the upper edge of the finer grid. |
| Low 9 (narrow valley) | Yes. | Yes. §8.6 has one sentence. |
| Low 10 (figure label) | Yes. | Handled in the text (§8.6 explains the label). The figure itself is not relabelled. Acceptable. |
| Low 11 (mosquitoes) | Yes. | Yes. The text says 0.37–0.39; the files give 0.366–0.385. |

## (b) Numbers checked against the files

- **§3 grids** (tracks.yaml): 49 log points 0.02–64; 17 points 0.2–1.0; 15 × 15 refine; 200 runs. Correct.
- **§6** is the auto table, the same as results.json.
- **§8.1**: R² 0.697–0.733 and 0.736–0.762. Correct.
- **§8.2**: 0.753 / 0.675, 0.903 / 0.962, −0.516 / −0.533. Correct.
- **§8.3**: 0.766, 0.310, 34,368 / 38,546; 0.957, 0.077, 16,301. Correct.
- **§8.4** (weekly_cases.csv):
  - 2022 totals: two_waves 1,756 random / 3,928 no randomness; one_wave 613 / 2,138; real 39,194.
  - 2023 peak: random mean 13 Oct on both tracks; real 28 Jul.
  - All correct.
- **§8.5**:
  - Early-2024 values: see Should 7 above.
  - 95% band coverage: two_waves 20.0–22.0% (2024) and 20.6–21.6% (training); one_wave 37.3–48.0%. Correct.
- **§8.6**:
  - Reported share 0.0126–0.0135, which is about 1 in 77–79 infections ("about 1 in 80").
  - S09c lifelong reported share (`start_2022_fit.csv`): 0.036 / 0.038 (one_wave) and 0.057 / 0.060 (two_waves), so "0.04–0.06" is correct.
- **The S09d lifelong row matches the S09c `start_2022_fit.csv` exactly**: C/N_H, s0, reported share, loss, correlation, R² and totals.
- **Other docs**: P28, R-E4, Q21, PROGRESS row 9d and log, flowchart, docs/07 item 71 and research_steps/README.md are all consistent with the files.
- **Reich et al. 2013** (J R Soc Interface, doi 10.1098/rsif.2013.0414, PMC3730691), checked by web fetch:
  - Data: 38 years (1973–2010), 12,197 serotyped infections, Queen Sirikit National Institute of Child Health, Bangkok.
  - Abstract: cross-protection "approximately 1–3 years".
  - Exponential-waning model: mean 1.88 years (95% CI 0.88–4.31).
  - Fixed-duration model: 2.00 years (0.75–3.10).
  - All of these claims are correct.

## (c) Unchanged / pipeline / rules

- **S09:** code, figures and notebook have no diff against 82ac716.
- **S09c outputs:** `diff -rq` against `archive/2026-12-14_131514_one_wave_*` and `archive/2026-12-14_131631_two_waves_*` shows only manifest.json differing. `git diff 82ac716 -- figures/` shows only the two S09c manifests (fingerprint, time, archive path). Every CSV and PNG is byte-identical. The S09c notebook diff is only cell ids, timestamps and the printed tracks.yaml.
- **S09c code change:** `extra=()` is appended after the existing patches, and each patch is still checked by `assert count == 1`. The default call behaves as before.
- **S09d rerun:** compared with archive `134539` / `134653`, only manifest.json and results.json differ (new rows), plus the new start_share_check.csv. The other CSVs and PNGs are byte-identical.
- **Nothing deleted:** git status shows no D entries. All archives are kept.
- **run.py** on a copy, with RESEARCH_QUICK unset: every step is up to date, including S09c (02416c81 / 8b6c94ee) and S09d (26c498f8 / 25c0134c). No files changed.
- **Notebooks:** /tmp/nb9d2.log ends with "ALL NOTEBOOKS OK / DONE". The S09d notebook has 0 error outputs.
- **Rules:** none of these appear in the new or changed files outside archive and rule lines: the old four-letter method name, "guess", or an `nn` variable.

## (d) Verdict

**CONFIRMED for commit, after one small blocking fix:**

1. `FILE_INDEX.md`, S09d line: add `start_share_check.csv` (the new output of the Must 1 fix). For example: "`immunity_comparison.csv`, `loss_by_years_immune.png`, `start_share_check.csv` and the S09 outputs (...)".

Optional, not blocking:
- In §8.5, add "(Dhaka column)" after the early-2024 numbers. For cases_corrected the real weeks reach 232, not below 200.
- In the §6 auto-table row "carrying capacity per person / not-immune share / reported share", the not-immune share is the one at the start of the warm-up year. §8.6 already explains this.

After fix 1, no further supervisor round is needed. A text diff of FILE_INDEX is enough.

# Progress flowchart to the end goal (kept up to date after every step; DECISIONS H4)

Last updated: 2026-12-13 (evening). New work now runs in the step boxes `research_steps/S01…S13` for two parallel tracks (one_wave, two_waves); see `research_steps/README.md`. Status: ✅ done · 🔄 in progress or rerun needed · ⬜ to do.

```mermaid
flowchart TD
  S1["1. Temperature model 🔄<br/>S01–S03 built and checked for both tracks; 90/85% bands, data band, sample paths still to add (tracker R-A5–R-A7)"] --> S2["2. Fit parameters to data ✅"]
  S2 --> S3["3. MINN, average only ✅"]
  S3 --> S4["4. MINN, mean and spread ✅ (temperature, one_wave); S07 for both tracks ⬜ (before 17 Dec)"]
  S4 --> S5["5. Mosquito model 🔄<br/>S04 built and checked for both tracks"]
  S5 --> S6["6. Paper 1 experiments 🔄<br/>done; rerun after fix"]
  S6 --> S7["7. Audit and fixes 🔄 (now)"]
  S7 --> S8["8. MINN for mosquito model ⬜ (before 17 Dec)"]
  S8 --> S9["9. Full dengue model ⬜ (before 17 Dec; fallback α × M decided on 15 Dec)"]
  S9 --> S10["10. Compare with Dhaka dengue cases, both columns ⬜ (before 17 Dec)"]
  S10 --> S11["11. Proposal presentation, 17 Dec ⬜"]
  S11 --> S12["12. Paper 1, ready to send by 25 Dec ⬜"]
  S11 --> S13["13. Paper 2, ready to send by 25 Dec ⬜"]
  S12 --> G["End goal: dengue risk ⬜"]
  S13 --> G
```

| Step | Status | Where |
|---|---|---|
| 1 Temperature model | S01–S03 built and checked for both tracks; still to add: 90/85% bands, data band, sample paths (tracker R-A5–R-A7); two_waves removes the sin θ = 0 problem (P7); one_wave keeps the 0.1 limit | research_steps/S01–S03 |
| 2 Fit parameters | Done | docs/02 |
| 3 MINN, average only | Done | docs/03, 09, 10 |
| 4 MINN, mean and spread | Done (temperature, one_wave); S07 for both tracks to do before 17 Dec | docs/11, research_steps/03, S07 |
| 5 Mosquito model | S04 built and checked for both tracks; reproduces docs/04 and notebook 11 | research_steps/S04_mosquito |
| 6 Paper 1 experiments | Then: boxes S05–S06 for both tracks | docs/12, notebook 11C |
| 7 Audit and fixes | Now | notes/audit/ |
| 8–10 | To do before the proposal: MINN for mosquitoes, full dengue model (fallback decided 15 Dec, P16), compare with Dhaka cases (both columns, P15) | research_steps S08–S10 |
| 11 Proposal | 17 Dec | notes/proposal/ |
| 12–13 Papers | Paper 1 and Paper 2 ready to send by 25 Dec; drafting steps pending (DECISIONS P14) | notes/plans/2026-12-13_timeline_v2_proposal_then_papers.md |

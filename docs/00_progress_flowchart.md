# Progress flowchart to the end goal (kept up to date after every step; DECISIONS H4)

Last updated: 2026-12-13 (evening). New work now runs in the step boxes `research_steps/S01…S13` for two parallel tracks (one_wave, two_waves); see `research_steps/README.md`. Status: ✅ done · 🔄 in progress or rerun needed · ⬜ to do.

```mermaid
flowchart TD
  S1["1. Temperature model 🔄<br/>S01–S03 built and checked for both tracks; 90/85% bands, data band, sample paths still to add (tracker R-A5–R-A7)"] --> S2["2. Fit parameters to data ✅"]
  S2 --> S3["3. MINN, average only ✅"]
  S3 --> S4["4. MINN, mean and spread ✅ (temperature)"]
  S4 --> S5["5. Mosquito model 🔄<br/>S04 built and checked for both tracks"]
  S5 --> S6["6. Paper 1 experiments 🔄<br/>done; rerun after fix"]
  S6 --> S7["7. Audit and fixes 🔄 (now)"]
  S7 --> S8["8. Write Paper 1 ⬜"]
  S8 --> S9["9. MINN for mosquito model ⬜ (new model)"]
  S9 --> S10["10. Full dengue model ⬜ (checkpoint 10 Jan)"]
  S10 --> S11["11. Compare with Dhaka dengue cases ⬜"]
  S11 --> S12["12. Write Paper 2 ⬜"]
  S12 --> S13["13. Proposal, written last ⬜"]
  S13 --> G["End goal: dengue risk ⬜ (before Spring, 19 Jan 2027)"]
```

| Step | Status | Where |
|---|---|---|
| 1 Temperature model | S01–S03 built and checked for both tracks; still to add: 90/85% bands, data band, sample paths (tracker R-A5–R-A7); two_waves removes the sin θ = 0 problem (P7); one_wave keeps the 0.1 limit | research_steps/S01–S03 |
| 2 Fit parameters | Done | docs/02 |
| 3 MINN, average only | Done | docs/03, 09, 10 |
| 4 MINN, mean and spread | Done (temperature) | docs/11, research_steps/03 |
| 5 Mosquito model | S04 built and checked for both tracks; reproduces docs/04 and notebook 11 | research_steps/S04_mosquito |
| 6 Paper 1 experiments | Then: boxes S05–S06 for both tracks | docs/12, notebook 11C |
| 7 Audit and fixes | Now | notes/audit/ |
| 8–13 | To do | notes/plans/2026-12-13_timeline_finish_before_spring.md |

# Progress flowchart to the end goal (kept up to date after every step; DECISIONS H4)

Last updated: 2026-12-17 (plug-in fixes after checks 87/88: switching plug-ins reruns the step, each step gets only the preparation plug-ins it needs; full rerun). Before: 2026-12-16 (plug-in architecture for the step boxes, P41: every model version is a registered plug-in, results identical, nothing removed; docs/14). Before: 2026-12-15 (proposal deck v2 built, 24 pages, with speaker notes and a speaking script; written proposal synced to the deck, DECISIONS P35–P38; S08 bands and tables; S09 full dengue model built for both tracks; S09b rain test archived, P26; S09c test with the Mordecai dengue rates, P27; step ⑤ part b S09d, fading immunity, P28; step ⑤ part c S09e, dengue present on 1 Jan 2022, P29). New work now runs in the step boxes `research_steps/S01…S13` for two parallel tracks (one_wave, two_waves); see `research_steps/README.md`. Status: ✅ done · 🔄 in progress or rerun needed · ⬜ to do.

```mermaid
flowchart TD
  S1["1. Temperature model ✅<br/>S01–S03 for both tracks, with 95/90/85% bands, data bands, sample paths, day–night plot"] --> S2["2. Fit parameters to data ✅"]
  S2 --> S3["3. MINN, average only ✅"]
  S3 --> S4["4. MINN for temperature ✅<br/>S07 for both tracks (7 Dec loss; mean and spread)"]
  S4 --> S5["5. Mosquito model ✅<br/>S04 for both tracks, with 95/90/85% bands"]
  S5 --> S6["6. Paper 1 experiments ✅<br/>S05–S06 for both tracks"]
  S6 --> S7["7. Audit and fixes 🔄 (now)"]
  S7 --> S8["8. MINN for mosquito model ✅<br/>S08 for both tracks (start state in; mean and spread 1–7 days)"]
  S8 --> S9["9. Full dengue model ✅ S09, both tracks<br/>fitted to 2022–2023, tested on 2024 (P23, P24)<br/>rain test S09b: no help, archived (P25, P26)<br/>test S09c, Mordecai dengue rates: timing much better; no 2024 wave when 2022–2023 fit well (P27, Q21)<br/>step ⑤ part b, S09d: immunity fades after 2 years, a 2024 wave (P28)<br/>step ⑤ part c, S09e: dengue present on 1 Jan 2022, better only with an unrealistic start (P29)"]
  S9 --> S10["10. Compare with Dhaka dengue cases (α × M), both columns ✅ both tracks (S10): does not match the data"]
  S10 --> S11["11. Proposal presentation, 17 Dec 🔄<br/>final deck (24 slides, professor's review applied), notes; formal written proposal in review; script to cut to 30 min"]
  S11 --> S12["12. Paper 1, ready to send by 25 Dec ⬜"]
  S11 --> S13["13. Paper 2, ready to send by 25 Dec ⬜"]
  S12 --> G["End goal: dengue risk ⬜"]
  S13 --> G
```

| Step | Status | Where |
|---|---|---|
| 1 Temperature model | S01–S03 for both tracks, with 95/90/85% bands, data bands (90%, 95%), sample paths, one-plot figure, day–night plot; two_waves removes the sin θ = 0 problem (P7); one_wave keeps the 0.1 limit | research_steps/S01–S03 |
| 2 Fit parameters | Done | docs/02 |
| 3 MINN, average only | Done | docs/03, 09, 10 |
| 4 MINN for temperature | S07 for both tracks: 7 Dec loss (model + data) and mean and spread (moment equations, moment matching), with RMSE, regression and t-test | research_steps/S07_minn_temperature |
| 5 Mosquito model | S04 for both tracks, with 95/90/85% bands of the adults; reproduces docs/04 and notebook 11 | research_steps/S04_mosquito |
| 6 Paper 1 experiments | S05 noise split and S06 experiments for both tracks | research_steps/S05, S06 |
| 7 Audit and fixes | Now; 16 Dec: plug-in architecture (P41), so new model versions from the professor are added as plug-ins without changing the steps (results identical); 17 Dec: two bugs found by the checks fixed, full rerun done (results identical), merged into main ✅ | notes/audit/, research_steps/plugins/, docs/14 |
| 8–10 | MINN for mosquitoes (S08, both tracks: from a start state, mean and spread 1–7 days later; weather series in: Q18); full dengue model built for both tracks (S09; Anusha's decision P23, choices P24: fitted to 2022–2023, tested on 2024; does not match well); α × M check done for both tracks and both columns, does not match the data (S10) | research_steps/S08, S09, S10 |
| 11 Proposal | Deck v2 built and reviewed with Anusha (24 pages, one-wave temperature model as the preliminary result), speaker notes, speaking script, written proposal synced (P35–P38); final checks, then commit after supervisor and Anusha approve | presentations/2026-12-17-proposal/ |
| 12–13 Papers | Paper 1 and Paper 2 ready to send by 25 Dec; drafting steps pending (DECISIONS P14) | notes/plans/2026-12-13_timeline_v2_proposal_then_papers.md |

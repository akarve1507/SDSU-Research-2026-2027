# Progress, open questions and next steps

Last updated: **2026-12-17**

## Done ✅

| Stage | What | Where |
|---|---|---|
| step boxes (2026-12-16, night) | **Plug-in architecture** (DECISIONS P41, branch `plugin-architecture`, not merged): every model version is a registered plug-in (data, temperature, mosquito, learner, dengue, prepare) chosen in `research_steps/config/tracks.yaml` (`plugins:`); each plug-in declares what it needs and gives, checked before a run; contract tests; nothing removed (old step code archived); full rerun gives identical results. 17 Dec: verifier (check 87) and supervisor (check 88) found two must-fix bugs, both fixed: switching to another plug-in in the same file now reruns the step (plug-in names in the fingerprint), and each step gets only the preparation plug-ins it needs; also a clear message for a misspelt name and the standard names moved to `plugins/names.py`; full rerun again | `research_steps/plugins/` (README, regression reports), `docs/14_plugin_architecture.md` |
| proposal (2026-12-16, evening) | **Final copies:** deck `presentations/2026-12-17-proposal/sample/deck.html` and `deck.pdf` (24 slides); speaking script `script/speaking_script.pdf` (about 45 min, matches the final deck, checked: checks/85); index in `presentations/2026-12-17-proposal/README.md` | `presentations/2026-12-17-proposal/` |
| proposal (2026-12-16) | **Professor's deck review applied; final deck 24 slides** (DECISIONS P39); meeting notes `notes/meetings/2026-12-16_professor_deck_review.md`; review tracker `presentations/2026-12-17-proposal/prof_review_tracker.md`; **written proposal redrafted as a formal document** (P40, draft, review section by section in progress) | `presentations/2026-12-17-proposal/` |
| proposal (2026-12-15) | **Proposal deck v2 built and reviewed slide by slide with Anusha (24 pages), final**; speaker notes for every page (DECISIONS P35–P38). Speaking script and the written proposal (new formatted outline with the SDSU title page) still in progress | `presentations/2026-12-17-proposal/build/slides_v2/`, `sample/deck.html` · https://claude.ai/artifact/XqvShATJYsYfQbBBGEz5uD |
| 1 | Temperature model equations (sin/cos form), analytical solution, mean | `docs/01_temperature_model.md`, paper §3 |
| 2 | Parameter estimation from Dhaka data (2022–2024) | `docs/02_parameter_estimation_and_simulation.md`, paper §6 |
| 3 | Simulation: seasonal, diurnal, complete T(t); 200-run bands (95/90/85%); data 95% band | `notebooks/01_temperature/`, `figures/temperature/` |
| 1–3 (step boxes, 2026-12-13) | S01 data, S02 temperature fit, S03 temperature check, built for both tracks (one_wave, two_waves) with automatic change detection; one_wave 95% band coverage 93.16% (20 seeds), two_waves 94.40% (exact band 95.26%, 2024 test year 86.61%) | `research_steps/S01–S03`, `notebooks/S01–S03`, `figures/S01–S03` |
| 5 (step box S04, 2026-12-13) | Mosquito model for both tracks: one_wave smooth 35,258 vs random 32,738 adults (seed 1, −7.15%), reproduces docs/04; two_waves smooth 34,247 vs random 32,998 (mean of seeds 1–3, −3.65%), reproduces notebook 11 | `research_steps/S04_mosquito`, `notebooks/S04_mosquito`, `figures/S04_mosquito` |
| 1 (S03 extras, 2026-12-13) | Model bands 95/90/85%, the data's own 90% and 95% bands, sample paths, day–night plot, one-plot figure with the "mimic" run (closest to the data: one_wave run 102, two_waves run 187), both tracks; "share covered" 92.54% / 91.79% (the docs/02 measure, mean of 20 seeds) | `research_steps/S03_temperature_check` |
| 4 (S07, 2026-12-13) | MINN for temperature, both tracks: 7 Dec loss (λ = 0 within 0.032% (one_wave) / 0.005% (two_waves) of the exact mean at 1 day; λ = 1 better on all days but worse on 2024 for the daily mean) and mean and spread (moment equations, moment matching); C8 (t-test) exceptions only for Part A λ = 1 at 7 days: vs the exact mean on two_waves (p = 0.0399) and vs the real data on both tracks (p = 0.0208 / 0.0491). RESEARCH_QUICK guard in S05–S08 | `research_steps/S07_minn_temperature` |
| 5 (S04 bands, 2026-12-13) | 95/90/85% bands of the adults, both tracks | `research_steps/S04_mosquito` |
| 6 (S05, S06, 2026-12-13) | Noise split: temperature randomness explains about all of the drop in adults (99.4% / 98.0%, with 95% intervals); experiments: noise sizes, wave sizes, C, time step, both tracks (one_wave equals docs/12, two_waves equals notebook 11C) | `research_steps/S05_noise_split`, `research_steps/S06_experiments` |
| 8 (S08, 2026-12-13) | MINN for the temperature + mosquito model, both tracks: from a start state (the date, that day's temperature, mosquito numbers from model runs) it gives the mean and spread of A and M 1–7 days later, learned by moment matching on random paths (log-variance loss). Against a 2000-path Monte Carlo at 7 days: spread of adults within about 7% (one_wave) and 3% (two_waves), mean of adults within about 0.2% and 0.1% | `research_steps/S08_minn_mosquito` |
| 9–10 (autopilot, step ⑤, 2026-12-13) | S10 α × M check, both tracks and both columns: does not match the data (R² 0.03–0.09 on 2022–2023; 2024 predicted about twice the real cases; reasons in S10 README §8). S09 full model explored without randomness: yearly late-year waves above about 12 mosquitoes per person, but not of a steady size; not built. Checkpoint left to Anusha (P23 proposal) | `research_steps/S09_dengue_model`, `research_steps/S10_dengue_vs_data` |
| 8 (S08 extras, 2026-12-14) | 95/90/85% bands of the mosquito network with a band coverage check against the Monte Carlo, an RMSE table and a hidden-layer table (1–4 layers), both tracks | `research_steps/S08_minn_mosquito` |
| 9 (S09, 2026-12-14) | Full dengue model built for both tracks and both dengue columns (Anusha's decision P23; choices P24): fitted without randomness to the 2022–2023 weekly cases, 200 random runs with 95/90/85% bands, tested on 2024. The cases cannot tell apart the carrying capacity per person and the not-immune share; waves come late in the year; in 2024 the cases come in the wrong weeks; it does not match the data well (S09 README §8) | `research_steps/S09_dengue_model` |
| 9b (S09b, 2026-12-14) | Rain test (way A, P25), both tracks and both columns: the carrying capacity follows the measured rain. The fit hardly changes (training loss at most 0.5% lower on the coarse grid, about the same as S09 after the finer grid), the waves stay late, 2024 still does not match. Likely reason (not tested separately): the Table 2.1 dengue rates are most suitable at about 27.5 °C, and Dhaka is hotter from April to September (March, 27.2 °C, is the most suitable month, but has few cases); also γ_m gives about 1,941 days to infectious at 28 °C (Q19, Q20). Removed and archived on Anusha's instruction (P26) | `research_steps/archive/S09b_dengue_rain` |
| 9c (S09c, 2026-12-14) | Test (P27), both tracks and both columns: S09 with the Mordecai et al. 2017 dengue rates (most suitable at about 30 °C; 7.3 days to infectious at 28 °C). With dengue only from 1 Jan 2022 the 2022–2023 fit is much better (training R² 0.733 one_wave, 0.762 two_waves; 2023 peak 8 Sep and 25 Aug, real 28 Jul), but there is no 2024 wave (4,315 and 1,396 against 38,546). The better two_waves main fit rests on a warm-up epidemic in 2021 that did not happen. Next: a way for people to become not immune again (Q21; S09c README §8) | `research_steps/S09c_dengue_mordecai` |
| 9d (S09d, step ⑤ part b, 2026-12-14) | Immunity fades (P28), both tracks and both columns: S09c with dengue from 1 Jan 2022 and recovered people not immune again after 2 years on average (fixed from Reich et al. 2013, not fitted: the 2022–2023 cases do not pin it down well). The model now gives a 2024 wave: two_waves, mean of the random runs, 2024 correlation 0.766, R² 0.310 (Dhaka column); one_wave weak (0.324, −0.293); without randomness the 2024 wave has the right shape but is too small (two_waves R² 0.077). Not fixed: 2022 far too small, 2023 peak still late (S09d README §8) | `research_steps/S09d_dengue_waning` |
| 9e (S09e, step ⑤ part c, 2026-12-14) | Dengue already present on 1 Jan 2022 (P29), both tracks and both columns: S09d with I0 infectious people at the start of 2022, fitted (best 30,000). two_waves, mean of the random runs, 2024 correlation 0.874, R² 0.554 (S09d: 0.766, 0.310); 2022 larger, 2022 peak close; one_wave weak on the training weeks. But the 2024 gain comes almost entirely from the unrealistically large I0 (late-2021 reports suggest about 1,500–4,000; at 1,000–3,000, 2024 is not better than S09d and 2022 stays far too small); the 2023 peak is still late (S09e README §8) | `research_steps/S09e_dengue_seed` |
| tracker (2026-12-13) | Professor's requests tracker (`docs/00_professor_requests_tracker.md`, DECISIONS H6): every request with its status for both tracks; questions for him (Q1–Q18). Lenz, Gan, Wang & Vaidya 2026 (MINN for R0) saved with a reading note. Found: the docs/02 §5 bands (90/85%, data band) and sample-path figures have no code in the repo; to rebuild in S03 (P13) | `docs/00_professor_requests_tracker.md`, `references/`, `notes/reading/` |
| order (2026-12-13) | Anusha set the order: all research (including MINN for mosquitoes, full dengue model, comparison with Dhaka cases) before the 17 Dec proposal, then Paper 1 and Paper 2 ready to send by 25 Dec; drafting steps pending (P14). Dengue cases: both columns compared (P15). Dengue fallback decided on 15 Dec (P16); proposal written 15–16 Dec. | DECISIONS P14–P16, `notes/plans/2026-12-13_timeline_v2_proposal_then_papers.md` |
| 1 (two_waves track, 2026-12-13) | Two-wave temperature model (DECISIONS P7): R² 0.649 → 0.836, largest monthly error 3.23 → 0.99 °C | `notebooks/09–11`, `src/two_waves_model.py` |
| 4 | Paper draft v18 (temperature section complete, results 7.1 filled) | `paper/latest/` |
| 5 | MMNN prediction for temperature (1 & 7 days, mean/max/min), Tables 1–3 | `notebooks/02_mmnn_temperature/`, `docs/03_mmnn_temperature.md` |
| 6 | Error regression line (perfect = slope 0) + t-test for temperature | same notebook, Steps 8C–8D |
| 7 | Rename the method everywhere to "MMNN prediction" (old name kept only in archive files) | `DECISIONS.md` C6 |
| 8 | Handout PDF for the Professor's talk (17 → 18 equations, all plots) | `presentations/2026-11-handout/` |
| 9 | Mosquito rate functions over Dhaka temperatures | `figures/mosquito/01_mosquito_rates_vs_temperature.png`, `docs/04_mosquito_model.md` |
| 10 | Combined temperature + mosquito model (deterministic + 200 stochastic runs) | `notebooks/03_mosquito_combined/` |
| 11 | MMNN prediction for mosquitoes, regression, t-test, hidden layers | `notebooks/04_mmnn_mosquito/`, `docs/05_mmnn_mosquito.md` |
| 12 | Plots PDF + plain speaking notes (temperature regression/t-test + whole mosquito section) | `presentations/2026-12-speaking-notes/` |
| 13 | Interactive DiMo Lab talk: **5-slide temperature-only research update (work in progress)**, no mosquito part and no result numbers (DECISIONS E14; older versions in `archive/`) | `presentations/2026-12-dimo-lab-talk/` · https://claude.ai/artifact/SGobVw6huB9RruXXAywiai |
| 14 | Meeting video 2026-12-07 analysed: professor's MINN (residual + data loss) | `notes/meetings/` |
| 15 | **MINN prediction for temperature with the professor's residual loss** (model only; model + data), 1 & 7 days, 5 runs, 2024 as test year | `notebooks/05_minn_residual_temperature/`, `docs/09_minn_residual_temperature.md`, `figures/minn_temperature/` |

## Project end goal and plan 🎯 (DECISIONS G9, 2026-12-11)

> Predict dengue risk in Dhaka by linking a stochastic temperature model to temperature-driven mosquito and dengue transmission models, using a Math-model Informed Neural Network, and show how much the randomness in temperature changes the mosquito population and dengue cases.

1. Temperature model fitted to Dhaka 2022–2024 ✅
2. MINN for temperature **with randomness** (moment matching and/or equation-forcing)
3. Stochastic mosquito model (A + M, one random term per event, C = 10,000), always coupled with temperature
4. MINN for the combined temperature + mosquito model
5. Effect of randomness: change the seasonal and daily amplitudes, show the change in mosquito population
6. First dengue check: dengue cases = α × mosquitoes vs real Dhaka cases (both dengue columns, P15)
7. Full dengue model: infected humans and infected mosquitoes (Vaidya–Wang with the β term), coupled with temperature, with randomness
8. Compare the full model with real Dhaka dengue cases 2022–2024 (both columns)
9. Paper 1 and Paper 2 finished and ready to send by 25 Dec (4–5 results); how the papers are built and the drafting steps are still to be decided (pending)

Steps 1–8 come before the 17 Dec proposal; step 9 after it (P14). Fallback (decided on 15 Dec, P16): if the full dengue model (step 7) is not working, the dengue part uses the first check (step 6, cases = α × M), and steps 7–8 become future work.

## Order of the work (DECISIONS P2, P14) ⏩

All research before the proposal on 17 Dec; then Paper 1 and Paper 2, finished and ready to send by 25 Dec.

| Order | What | Status |
|---|---|---|
| Start | Temperature model ✅, mean-only MINN ✅, mosquito model built ✅ | done |
| → | Professor approves the mosquito model and the two-paper split | before 17 Dec |
| → | Experiments: random vs smooth, noise levels and wave sizes, C sensitivity (S05, S06) | before 17 Dec |
| → | MINN for mosquitoes, full dengue model, comparison with Dhaka cases, both columns (S07–S10) (S07–S10 done; S09 built 14 Dec, P23, P24) | before 17 Dec; dengue fallback (α × M) decided on 15 Dec |
| → | COMP 797 proposal: written 15–16 Dec from the finished work, **presented 17 Dec 2026** | date set |
| → | Paper 1: temperature + mosquito model + effect of randomness | ready to send by 25 Dec |
| → | Paper 2: full dengue model + MINN that learns randomness + Dhaka cases | ready to send by 25 Dec |
| End | Final project report, graduation Spring 2027 | deadline to confirm |

## Open questions for Professor Vaidya ❓

- **2026-12-10 meeting answered the outline questions** (DECISIONS G1–G8; `notes/meetings/2026-12-10_professor_meeting_in_person.md`). Still open: does the dengue link α × M need its own randomness? (the professor will reply).

- **2026-12-08:** questions sent/being sent to the professor as a PDF (`notes/professor/2026-12-08_Questions_for_Prof_Vaidya_final_outline.pdf`) asking for the final outline and goal before winter break.

0. **Decided 2026-12-07 (see DECISIONS F1–F3):** rename to MINN; build the residual-loss MINN (temperature, then mosquitoes) and keep the current network; make the 5-slide talk after that. Still to ask the professor: is the D_M ΔM movement term wanted for our mosquito model?

1. **Carrying capacity C** for Dhaka (currently 10,000). If it changes, edit `C = 10_000` in `notebooks/03_mosquito_combined` (cell M1) and `notebooks/04_mmnn_mosquito` (Step 1), then rerun.
2. **Paper title.**
3. Any **real mosquito count data** for Dhaka?
4. MSC codes (60H10, 65C30, 92D25, 92D30): confirm.
5. Should the mosquito MMNN report only adults, or adults + aquatic?

## Next steps ▶️

**From 2026-12-17 (written proposal):** ✅ final written proposal ready for submission (`presentations/2026-12-17-proposal/document/COMP797_Proposal_Karve.pdf`, 23 pages; DECISIONS P42; checks 91–92 approved). Open: Prof. Vaidya to confirm the MINN plan (Q-a).

**From 2026-12-17 (plug-in architecture, branch `plugin-architecture`):**
1. ✅ Fixes from checks 87/88 done; full rerun: 25 of 25 identical, 50 figures byte for byte; step notebooks rebuilt, all 27 notebooks OK.
2. ✅ Verifier round 2 (check 89), supervisor approved (check 90); merged into `main` and pushed (with the change register, commit `a5d2cfa`).
3. Open for Anusha: MINN order (Anusha thinks step 2 temperature, extended in step 4, as the professor said; to confirm); data source given by Anusha on 17 Dec as the Dhaka official website; the written proposal keeps it general ("daily weather records for Dhaka, 2022–2024"), Anusha's choice.

**From 2026-12-15 (proposal deck v2):**
1. Deck v2 final (Anusha, 15 Dec); round-1 review fixes applied, round 2 automated check passed.
2. Written proposal: redraft section by section in the new formatted outline (SDSU seal title page), then check every page.
3. Speaking script done (about 45 min, Anusha's choice); if the professor holds the talk to 30 min, cut the references, the step-folder paragraph, background detail and one model run.
4. Open: weather data provider still to be confirmed (cited as "historical weather records for Dhaka"); MINN order (step 2 temperature, extended to the mosquito model in step 4) to confirm with the professor. The 2024 test is in the written proposal (Figure 5), not in the deck.
5. Commit and push only after the supervisor and Anusha approve.

**From 2026-12-13 (step boxes, both tracks; DECISIONS P8–P10):**
1. **For Anusha:** review the S09 results (S09 README §8) and the choices in P24 (tracker Q17); review the decisions taken under autopilot (P20–P22). Steps 1–5 are built for both tracks (checkpoint decided 14 Dec: full model, P23).
2. Point for the professor: the one_wave mosquito runs show the sin θ_m = 0 problem (audit critical 1, DECISIONS A8/A9/P7): the band drops sharply around 7 April and 7 October, and the daily mean temperature in the random runs reaches 40.6 °C, above the 40.15 °C where θ(T) stops (adults no longer mature). two_waves has neither (`figures/S04_mosquito/`).
3. All research (S03 extras ✅, S05–S08 ✅, S10 ✅, S09 explored) before the proposal; proposal written 15–16 Dec, presented **17 Dec** (P9); then Paper 1 and Paper 2, ready to send by **25 Dec** (P14).
4. Done before the proposal: S07 MINN temperature, S08 MINN mosquito, S10 dengue vs data; S09 explored (proposal P23); dengue fallback decided on **15 Dec** (P16). Next S07 code change: docstring line 7 "x = stochastic value" → "x = exact mean of the stochastic equations or the real data".
5. Dengue cases: both columns compared in S10 (P15).

**After the 2026-12-10 meeting (these come first):**
1. Show the professor docs/10 (what each network does; G5).
2. Read the posted references (moment matching, stochastic neural ODE) and the reproduction-number paper.
3. Temperature MINN with randomness: try (a) equation-forcing with randomness and (b) moment matching (G3).
4. Stochastic mosquito model: Vaidya–Wang A and M, one Wiener process per event, coupled with temperature, C ≥ 10,000 (G6, G7).
5. Later: dengue cases = α × M validation (G2); paper draft in January with 4–5 results (G8; dates replaced by P14).

Older list:

0. **MINN follow-ups (DECISIONS F1–F3):** (a) residual-loss MINN for the mosquito model; (b) rename "MMNN" → "MINN" in all notebooks, plots, docs and the paper (old files stay in `archive/`); (c) ~~cut the talk to 5 slides~~ done 2026-12-07: 5-chapter scroll story.
1. Ask the professor the questions above (C first).
2. Paper: add the MMNN method (equations 13–18 of the handout) to Section 6, and the MMNN results (tables, regression, t-test, plots) to Section 7.1, using **only the name "MMNN prediction"**.
3. Paper: add the mosquito model results to Section 7.2 (combined model plots, bands, MMNN mosquito tables).
4. Discussion and conclusion (when the professor says so).
5. Optional: a handout PDF for the mosquito part in the same style as the temperature handout.

## Meeting / email log

| Date | Event |
|---|---|
| 2026-11-10 | Meeting: showed the MMNN results (before the rename), the tables and the hidden-layer plot. |
| 2026-11-15 | Prof's presentation talk (Wednesday after): Anusha sent the equations + plots handout PDF. |
| ~2026-11-24 | Prof email: "Next week is Thanksgiving week, so we don't have a meeting. I will see you in 2 weeks. **Keep working on combining mosquito population model and temperature model.**" |
| 2026-11-30 | Meeting notes (handwritten): regression line with slope & intercept; t-test between x and best-fit y (large p means not different); rename to MMNN prediction; repeat everything for the mosquito part. |
| 2026-12-01 | Mosquito combined model + mosquito MMNN completed; plots and speaking notes PDFs made. |
| 2026-12-07 | GitHub repo created and organized; everything verified (all notebooks run from the repo); save-and-verify rule added. |
| 2026-12-07 | Interactive presentation for the informal DiMo Lab meeting built (outline from the lab template). |
| 2026-12-07 | Meeting video analysed: professor presented MINN (residual + data loss); asked to verify our network does this; also asked to shorten the talk to 5 slides (Anusha). Notes: `notes/meetings/`. |
| 2026-12-10 | In-person meeting with the professor: goal = stochastic dengue risk; dengue out for now; moment matching for the stochastic MINN; first solve, not forecast; mosquito A + M with one Wiener process per event; C ≥ 10,000; paper with 4–5 results. Notes: `notes/meetings/2026-12-10_professor_meeting_in_person.md`. |
| 2026-12-11 | S3 2027 abstract drafted for the professor's review (due 11:59 pm today on Whova): `notes/s3/2027_S3_abstract_draft.md` (v2 after review; v1 in `notes/s3/archive/`). |
| 2026-12-11 | S3 abstract final (v6) as a one-page PDF for the professor: `presentations/2026-12-s3-abstract/S3_2027_abstract_Karve.pdf` (built by `tools/make_s3_abstract_pdf.py`). |
| 2026-12-11 | Two-paper plan and progress tracker saved (`notes/plans/`; DECISIONS P1, proposed). This week: COMP 798 report or thesis + SDSU deadline (ask the graduate advisor too); save and verify the noise-split check and literature review; show the professor the mosquito model before 17 Dec. |
| 2026-12-11 | Working-backwards plan (P2); proposal in our own style (P3); 7 new MINN/SDE references added to `references/`; CSRC proposal template in `notes/proposal/`; tracker: committee and proposal rows. |
| 2026-12-11 | Full project timeline to the dengue model: `notes/plans/archive/2026-12-11_full_project_timeline_v1_spring.md`. |
| 2026-12-11 | Noise split done and checked: temperature randomness explains 99.9% of the 7% drop in adults; mosquito event randomness about 0% (`notebooks/06_noise_split/`, docs/04). |
| 2026-12-12 | Written explanation of what our three networks do, where the equation and dW are used (`docs/10_what_our_networks_do.md`, DECISIONS G5). Key point: all three learn the average, none learns the spread. |
| 2026-12-13 | New goal: finish everything before Spring starts (19 Jan); compressed timeline in `notes/plans/` (DECISIONS P4). |
| 2026-12-13 | MINN that learns mean and spread (temperature) done: moment equations and moment matching, both within about 2% of the exact spread, 5 runs each (`notebooks/07_minn_moments_temperature/`, docs/11). New folder `research_steps/` with one topic sheet per step, in order. |
| 2026-12-13 | Paper 1 experiments done (notebook 08, docs/12): σm controls the drop (0.65% → 22.76%), σd less, wave sizes barely, C only scales numbers, step size fine. |
| 2026-12-13 | Audit of the whole project (notes/audit/; 3 critical, 23 major, 33 minor). Temperature options tested (notebooks 09–10); two-wave version built as a parallel track (notebook 11, src/two_waves_model.py, DECISIONS P7). Step-box structure built (research_steps/, DECISIONS P8): S01–S03 for both tracks; one_wave reproduces the docs/02 parameters; its 95% band coverage, 93.16%, matches notebook 10's 20-seed average (docs/02's single run was 92.97%); two_waves: 95.26% exact coverage, R² 0.836. Rules H3–H5 (three roles, check before doing, verify answers). |
| 2026-12-13 | Anusha set the order and dates: all research (temperature, mosquitoes, experiments, MINN for mosquitoes, full dengue model, comparison with Dhaka cases) before the 17 Dec proposal (written 15–16 Dec); then Paper 1 and Paper 2 ready to send by 25 Dec, drafting steps pending (P14); both dengue columns compared (P15); dengue fallback decided on 15 Dec (P16). |
| 2026-12-13 | Anusha's 12 handwritten pages reviewed (mosquito model = S04; temperature derivation = docs/01; t-test = C8); steps 1–4 first, then dengue (P19); "mimic" = one random run that looks like the data (P17); MINN for mosquitoes kept (P18). S03 now has the 95/90/85% bands, the data's own 90% and 95% bands, sample paths and the one-plot figure for both tracks. |
| 2026-12-13 | Autopilot (Anusha away): steps 1–4 built and checked for both tracks (S03 extras, S07, S04 bands, S05, S06, S08), each with verifier and supervisor; step ⑤: S10 α × M built (does not match the data), S09 full model explored (not built); decisions P20–P23 written as proposals for Anusha to review. |
| 2026-12-14 | Anusha decided to build the full dengue model (P23) and asked to finish the S08 leftovers: S08 bands, band check, RMSE and hidden-layer tables done; S09 built for both tracks with Claude's choices (P24, Q17). |
| 2026-12-14 | Anusha asked how to get step 5 right and chose way A (measured rain, own folder): S09b built; rain does not fix the timing; new questions Q19 (γ_m formula) and Q20 (rain model or temperature curves; reworded after the removal to the temperature curves only). |
| 2026-12-14 | Anusha: "remove the rain part": S09b archived (code, outputs, notebook), its settings removed from tracks.yaml (P26). |
| 2026-12-14 | Anusha: test other dengue rates in a separate folder: S09c built with the Mordecai et al. 2017 rates (P27). |
| 2026-12-14 | Anusha: start fixing as step ⑤ part b, own folder: S09d built (fading immunity, 2 years from the literature, P28). |
| 2026-12-14 | Anusha: "start fixes": step ⑤ part c, S09e built (dengue already present on 1 Jan 2022, P29). |

| 2026-12-15 | Deck v2 reviewed slide by slide with Anusha (24 pages); pushed to GitHub (P35–P38). |
| 2026-12-16 | Meeting with Prof. Vaidya: review of the deck (notes `notes/meetings/2026-12-16_professor_deck_review.md`); all changes applied, deck finalized at 24 slides (P39); written proposal redrafted as a formal document (P40). |
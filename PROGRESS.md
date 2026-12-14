# Progress, open questions and next steps

Last updated: **2026-12-13**

## Done ✅

| Stage | What | Where |
|---|---|---|
| 1 | Temperature model equations (sin/cos form), analytical solution, mean | `docs/01_temperature_model.md`, paper §3 |
| 2 | Parameter estimation from Dhaka data (2022–2024) | `docs/02_parameter_estimation_and_simulation.md`, paper §6 |
| 3 | Simulation: seasonal, diurnal, complete T(t); 200-run bands (95/90/85%); data 95% band | `notebooks/01_temperature/`, `figures/temperature/` |
| 1–3 (step boxes, 2026-12-13) | S01 data, S02 temperature fit, S03 temperature check, built for both tracks (one_wave, two_waves) with automatic change detection; one_wave 95% band coverage 93.16% (20 seeds), two_waves 94.40% (exact band 95.26%, 2024 test year 86.61%) | `research_steps/S01–S03`, `notebooks/S01–S03`, `figures/S01–S03` |
| 5 (step box S04, 2026-12-13) | Mosquito model for both tracks: one_wave smooth 35,258 vs random 32,738 adults (seed 1, −7.15%), reproduces docs/04; two_waves smooth 34,247 vs random 32,998 (mean of seeds 1–3, −3.65%), reproduces notebook 11 | `research_steps/S04_mosquito`, `notebooks/S04_mosquito`, `figures/S04_mosquito` |
| tracker (2026-12-13) | Professor's requests tracker (`docs/00_professor_requests_tracker.md`, DECISIONS H6): every request with its status for both tracks; questions for him (Q1–Q15). Lenz, Gan, Wang & Vaidya 2026 (MINN for R0) saved with a reading note. Found: the docs/02 §5 bands (90/85%, data band) and sample-path figures have no code in the repo; to rebuild in S03 (P13) | `docs/00_professor_requests_tracker.md`, `references/`, `notes/reading/` |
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
| → | MINN for mosquitoes, full dengue model, comparison with Dhaka cases, both columns (S07–S10) | before 17 Dec; dengue fallback (α × M) decided on 15 Dec |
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

**From 2026-12-13 (step boxes, both tracks; DECISIONS P8–P10):**
1. S05 noise split, S06 Paper 1 experiments — both tracks.
2. Point for the professor: the one_wave mosquito runs show the sin θ_m = 0 problem (audit critical 1, DECISIONS A8/A9/P7): the band drops sharply around 7 April and 7 October, and the daily mean temperature in the random runs reaches 40.6 °C, above the 40.15 °C where θ(T) stops (adults no longer mature). two_waves has neither (`figures/S04_mosquito/`).
3. All research (S03 extras, S05–S10) before the proposal; proposal written 15–16 Dec, presented **17 Dec** (P9); then Paper 1 and Paper 2, ready to send by **25 Dec** (P14).
4. Also before the proposal: S07 MINN temperature, S08 MINN mosquito, S09 dengue model, S10 dengue vs data; dengue fallback decided on **15 Dec** (P16).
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

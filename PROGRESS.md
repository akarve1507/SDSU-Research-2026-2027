# Progress, open questions and next steps

Last updated: **2026-12-07**

## Done ✅

| Stage | What | Where |
|---|---|---|
| 1 | Temperature model equations (sin/cos form), analytical solution, mean | `docs/01_temperature_model.md`, paper §3 |
| 2 | Parameter estimation from Dhaka data (2022–2024) | `docs/02_parameter_estimation_and_simulation.md`, paper §6 |
| 3 | Simulation: seasonal, diurnal, complete T(t); 200-run bands (95/90/85%); data 95% band | `notebooks/01_temperature/`, `figures/temperature/` |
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

## Open questions for Professor Vaidya ❓

- **2026-12-08:** questions sent/being sent to the professor as a PDF (`notes/professor/2026-12-08_Questions_for_Prof_Vaidya_final_outline.pdf`) asking for the final outline and goal before winter break.

0. **Decided 2026-12-07 (see DECISIONS F1–F3):** rename to MINN; build the residual-loss MINN (temperature, then mosquitoes) and keep the current network; make the 5-slide talk after that. Still to ask the professor: is the D_M ΔM movement term wanted for our mosquito model?

1. **Carrying capacity C** for Dhaka (currently 10,000). If it changes, edit `C = 10_000` in `notebooks/03_mosquito_combined` (cell M1) and `notebooks/04_mmnn_mosquito` (Step 1), then rerun.
2. **Paper title.**
3. Any **real mosquito count data** for Dhaka?
4. MSC codes (60H10, 65C30, 92D25, 92D30): confirm.
5. Should the mosquito MMNN report only adults, or adults + aquatic?

## Next steps ▶️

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

# Professor's requests tracker

Every request, decision and question from Prof. Vaidya, and whether our work does it, for both tracks (one_wave, two_waves).
Sources: meeting notes in `notes/meetings/`, his handwritten notes in `notes/professor_handwritten/`, DECISIONS rows marked "Prof". Row numbers start with "R-"; "DEC A11" means row A11 of DECISIONS.md. Updated after every step and every meeting (DEC H6); every verifier checks new work against this list.

Status: ✅ done · 🔄 in progress · ⬜ not started · ⏸ later (he said so) · ❓ open question (Q number below) · ⚠ we changed something he decided, needs his OK

## A. Temperature model

| # | What he asked (source) | Status | Where / what is left |
|---|---|---|---|
| R-A1 | T = T_m + A + B, A = ε_m sin θ_m, B = ε_d sin θ_d (DEC A1) | ✅ one_wave · ⚠ two_waves | one_wave: docs/01–02, S02. two_waves replaces A by two sine waves + random part X (DEC P7, to fix the sin θ_m = 0 problem): Q1 |
| R-A2 | Equations in sin/cos form (DEC A2) | ✅ both | boxed equations: docs/01 Eq. 4–5, S04 README §3 |
| R-A3 | Keep the names A(t), B(t) (DEC A3) | ✅ | code uses `A_temp` and `A_aq` to tell them apart |
| R-A4 | Mean-reverting amplitudes, noise σ dW (DEC A4) | ✅ one_wave · ⚠ two_waves | two_waves: seasonal sizes fixed, randomness in X (DEC P7); day–night part unchanged in both: Q1 |
| R-A5 | Bands from 200 runs: 95/90/85% (DEC A11) | 🔄 one_wave · 🔄 two_waves | 95% band: S03, both tracks. 90% and 85%: one_wave figure and numbers only in docs/02 §5 and `figures/temperature/fig_bands.png`; the code is not in the repo and a rerun did not give the same numbers (audit verifier_01 item 4). Add 90% and 85% to S03 for both tracks and replace the docs/02 numbers with the S03 output |
| R-A6 | Data's own band, 31-day window, vs model band (DEC A12; his drawing has "90%" circled) | 🔄 one_wave · ⬜ two_waves | one_wave: figure and numbers only in docs/02 §5 and `figures/temperature/fig_databand.png`, `data_band_95.png`; no code in the repo. Add to S03 for both tracks, as both a 90% and a 95% band (Anusha, 2026-12-13, DEC P13) |
| R-A7 | Data, random and smooth on one plot; Allen-style sample paths; "mimic" curve (DEC A13) | 🔄 one_wave · ⬜ two_waves | one_wave: figures only (`figures/temperature/fig_complete.png`, `fig_paths.png`), no code in the repo. Add to S03 for both tracks. "mimic": no plot shows it and its meaning is not written anywhere: Q7 |
| R-A8 | Day–night graph was too close to the average (DEC A10) | ✅ both · ⚠ | fixed by simulating the size ε_d and then B = ε_d sin θ_d, instead of the dB equation (DEC A10): Q10 |

## B. Mosquito model

| # | What he asked (source) | Status | Where / what is left |
|---|---|---|---|
| R-B1 | Vaidya–Wang A and M equations only, always coupled with temperature, no mosquito-only section (DEC G6, 10 Dec §5) | ✅ both | S04 |
| R-B2 | One Wiener process per event, like the stochastic malaria model in the references (DEC G6, 10 Dec §5) | ✅ both · ❓ | S04: four events, √(rate) dW each (Allen 2017, DEC D5), maturation shares dW2 between A and M. No malaria-model paper is in `references/`: Q11 |
| R-B3 | C = 10,000 or more (DEC G7) | ✅ | `tracks.yaml` C = 10,000; docs/04 line 26 and DEC D3 updated (2026-12-13) |
| R-B4 | No dengue term in the equations for now (DEC B1, G2) | ✅ | S04 |
| R-B5 | Repeat for mosquitoes everything done for temperature: simulation, bands, network, tables, regression, t-test, hidden layers (DEC D1) | 🔄 | simulation: S04 ✅ both. Bands: S04 has the 95% band only; 95/90/85% only in the old one_wave code (`src/mosquito_combined_model.py`, notebook 03): add 90% and 85% to S04. Old mosquito network: 1-day results stand, 7-day results withdrawn (docs/05, DEC P6). Tables, regression, t-test, hidden layers: redo with the new network (S08) |
| R-B6 | Randomness from two sources: temperature and the mosquito events (10 Dec §1) | ✅ one_wave · ⬜ two_waves | noise split: docs/04, notebook 06 (temperature explains about 99.9% of the drop in adults); S05 for both tracks |

## C. Effect of randomness (main result)

| # | What he asked (source) | Status | Where / what is left |
|---|---|---|---|
| R-C1 | Predict the mosquito population (10 Dec §7) | ✅ both | S04 |
| R-C2 | Change the temperature values (seasonal size, daily size, …) away from the fitted ones and show how much mosquitoes change (DEC G8, 10 Dec §7) | ✅ one_wave · ✅ two_waves trial · ⬜ step boxes | one_wave: docs/12, notebook 08. two_waves: notebook 11C. Step boxes S05 (noise split) and S06 (experiments) for both tracks; one_wave to rerun after the audit fixes |
| R-C3 | Graphs or an interactive picture, both fine (10 Dec §7) | ✅ graphs | interactive picture optional |

## D. Neural network (MINN)

| # | What he asked (source) | Status | Where / what is left |
|---|---|---|---|
| R-D1 | Method name: never the old name; MINN = Math-model Informed Neural Network (DEC C6, F1, 7 Dec) | ✅ | grep check in every verification; the two old .tex files with the old name moved to `presentations/latex/archive/` (2026-12-13) |
| R-D2 | Loss = equation part + data part, "training the machine by forcing the differential equation"; make sure we did it (7 Dec) | ✅ temperature · ⚠ | docs/09: loss = model + start + λ·data, λ = 0 or 1. Day–night part uses the size ε_d, not B as on his slide (DEC E26): Q10. Replaced by R-D3 for random equations |
| R-D3 | For random equations: try moment matching (SPINODE) **and** equation-forcing with randomness (DEC G3, 10 Dec §3) | ✅ temperature · ⬜ mosquitoes | docs/11 (Method 1 = equation-forcing on the moment equations: Q12; Method 2 = moment matching). S07, S08. His concern "we have only one data series": docs/11 matches simulated runs, not the real data: Q3 |
| R-D4 | First "solve" (network trained by the model, weather in → mosquitoes out), not forecasting (DEC G4, 10 Dec §4) | 🔄 | temperature networks trained by the model only: docs/09, docs/11. Mosquito "solve" network ⬜ (S08). docs/09 and docs/11 use 1-day and 7-day horizons: Q13. Forecasting ⏸ later section |
| R-D5 | No black box: write down where the network uses the equation and dW, and explain it to him step by step (DEC G5, 10 Dec §4) | 🔄 | written for the three old networks (docs/10); not yet shown to him. Every new network (S07, S08) needs the same explanation |
| R-D6 | Regression line (perfect: predicted vs actual slope 1, intercept 0; same as error slope 0, intercept 0) and t-test (DEC C7, C8; handwritten notes 30 Nov) | ✅ temperature network (docs/03) · 🔄 mosquito network | old mosquito network: 1-day results stand, 7-day withdrawn (docs/05, DEC P6). Redo for the new networks in S07, S08; Q14 |
| R-D7 | Use the Han–Jentzen–E network on our temperature model and the real data only (DEC C1, Prof/Anusha) | ✅ replaced | docs/03; replaced by the residual-loss MINN (7 Dec, DEC F2) and the moment methods (DEC G3) |

## E. Dengue

| # | What he asked (source) | Status | Where / what is left |
|---|---|---|---|
| R-E1 | Goal = stochastic dengue risk; one paper may stop after mosquitoes; the paper can call it "indirect risk" (more dengue-carrying mosquitoes = more risk) (DEC G1, 10 Dec §1) | ✅ plan | flowchart `docs/00_progress_flowchart.md`; full-dengue plan before graduation (DEC G9): Q5 |
| R-E2 | Later check: dengue cases = α × M vs Dhaka daily cases; say it is rough; only after the mosquito model works (DEC G2, 10 Dec §2) | ⬜ | S10, before the 17 Dec proposal; both dengue columns compared (DEC P15) |
| R-E3 | Does α need its own randomness? (DEC G2) | ❓ | he said he will get back to us: Q2 |
| R-E4 | Full dengue model (8–9 equations), maybe a second paper (10 Dec §1) | ⬜ | S09; two-paper split: Q4 |

## F. Reading

| # | What he asked (source) | Status | Where / what is left |
|---|---|---|---|
| R-F1 | Read the posted references: moment matching, stochastic neural ODEs (10 Dec §3) | 🔄 | 6 papers + 1 web overview listed in `references/README.md` (5 papers stored; the npj 2025 paper is too large, open it from the DOI); no reading notes saved yet |
| R-F2 | Read his former student's paper: MINN for the reproduction number (10 Dec §4) | ✅ | Lenz, Gan, Wang & Vaidya 2026, J. Comput. Appl. Math., doi:10.1016/j.cam.2026.118135, confirmed by Anusha: `references/LenzGanWangVaidya_MINN_R0_JCAM2026.pdf`; reading note `notes/reading/2026-12-13_Lenz2026_MINN_reproduction_number.md` |
| R-F3 | A random reproduction number for mosquitoes (how many mosquitoes one mosquito produces): "another point" (10 Dec §4) | ⏸ | later; would use the R-F2 method on our A, M model |

## G. Paper

| # | What he asked (source) | Status | Where / what is left |
|---|---|---|---|
| R-G1 | Clear story, 4–5 results: (1) temperature, (2) mosquito dynamics, (3) effect of randomness, (4) link to dengue risk, maybe (5) prediction (DEC G8, 10 Dec §8) | 🔄 | (1) S03 🔄 (R-A5–R-A7 to add), (2) S04 ✅, (3) S05–S06 ⬜, (4) S10 ⬜, (5) ⏸ |
| R-G2 | Discussion and conclusion empty for now; title his decision (DEC B3, B4) | ⏸ | title: Q6 |
| R-G3 | Journal format later; write now (10 Dec §8) | ⏸ | |
| R-G4 | MSC codes 60H10, 65C30, 92D25, 92D30 to be confirmed by him (DEC B6) | ❓ | Q15 |

## Questions to take to him

Q1. Two-wave temperature track (R-A1, R-A4): may we use it? Show the one_wave problem near sin θ_m = 0: the mosquito band drops around 7 April and 7 October, and the random daily mean reaches 40.6 °C, above the 40.15 °C where maturation stops (PROGRESS, `figures/S04_mosquito/`).
Q2. Does α need its own randomness? (R-E3)
Q3. Moment matching with one data series: is matching the model's simulated runs acceptable? (R-D3)
Q4. Two-paper split (DEC P1, proposed): Paper 1 temperature + mosquitoes + effect of randomness; Paper 2 full dengue model + MINN + Dhaka cases. (R-E4)
Q5. Plan to reach the full dengue model before graduation (DEC G9). (R-E1)
Q6. Paper title (R-G2).
Q7. "mimic" on the one-plot figure (DEC A13): what curve did he mean? (Anusha does not remember.) (R-A7)
Q8. (Answered by Anusha, 2026-12-13: show the data's own band as both 90% and 95%; R-A6.)
Q9. Show him what he has not seen: the coupled temperature–mosquito model (S04), the noise split (R-B6) and the Paper 1 experiments (R-C2) (DEC E14, S1).
Q10. Two changes to his forms: B is simulated through its size ε_d (DEC A10), and the MINN loss uses ε_d instead of B (DEC E26). Is this OK? (R-A8, R-D2)
Q11. Which "stochastic malaria model" paper did he mean? We followed Allen 2017. (R-B2)
Q12. "Equation-forcing with randomness" was done as equation-forcing on the moment equations (docs/11 Method 1): is this what he meant? (R-D3)
Q13. docs/09 and docs/11 test the networks 1 day and 7 days ahead; he said no 1-day / 7-day forecasting for now: are these horizons acceptable for the "solve" step? (R-D4)
Q14. Does he still want the regression line and t-test for the new networks? (Question 4.2 of the 8 Dec outline was not answered on 10 Dec.) (R-D6)
Q15. MSC codes (R-G4).

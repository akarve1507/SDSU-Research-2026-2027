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
| R-A5 | Bands from 200 runs: 95/90/85% (DEC A11) | ✅ both | S03, both tracks: 95/90/85% bands (`bands.csv`, `bands_95_90_85.png`); S03 output is now the source; the old docs/02 §5 single-run numbers are kept there as the record, with the S03 values next to them |
| R-A6 | Data's own band, 31-day window, vs model band (DEC A12; his drawing has "90%" circled) | ✅ both | S03, both tracks: 90% and 95% data bands, centred 31-day window (`data_band_90.png`, `data_band_95.png`; DEC P13) |
| R-A7 | Data, random and smooth on one plot; Allen-style sample paths; "mimic" curve (DEC A13) | ✅ both | S03, both tracks: `sample_paths.png`, `one_plot.png` (data, 95% band, mimic = the random run closest to the data (smallest RMSE), also drawn on the data-band plots (Anusha's p10 box); DEC P17) |
| R-A8 | Day–night graph was too close to the average (DEC A10) | ✅ both · ⚠ | fixed by simulating the size ε_d and then B = ε_d sin θ_d, instead of the dB equation (DEC A10); graph: S03 `day_night.png`, both tracks: Q10 |

## B. Mosquito model

| # | What he asked (source) | Status | Where / what is left |
|---|---|---|---|
| R-B1 | Vaidya–Wang A and M equations only, always coupled with temperature, no mosquito-only section (DEC G6, 10 Dec §5) | ✅ both | S04 |
| R-B2 | One Wiener process per event, like the stochastic malaria model in the references (DEC G6, 10 Dec §5) | ✅ both · ❓ | S04: four events, √(rate) dW each (Allen 2017, DEC D5), maturation shares dW2 between A and M. No malaria-model paper is in `references/`: Q11 |
| R-B3 | C = 10,000 or more (DEC G7) | ✅ | `tracks.yaml` C = 10,000; docs/04 line 26 and DEC D3 updated (2026-12-13) |
| R-B4 | No dengue term in the equations for now (DEC B1, G2) | ✅ | S04 |
| R-B5 | Repeat for mosquitoes everything done for temperature: simulation, bands, network, tables, regression, t-test, hidden layers (DEC D1) | ✅ both | simulation: S04 ✅ both. Bands: S04 ✅ both, 95/90/85% bands of the adults (`adult_bands.csv`, `adults_bands_95_90_85.png`; mean widths one_wave 11,466 / 9,517 / 8,277, two_waves 5,837 / 4,927 / 4,327 adults). Old mosquito network: 1-day results stand, 7-day results withdrawn (docs/05, DEC P6). New mosquito network: S08 ✅ both tracks: mean and spread of A and M 1–7 days after a given start state, learned by moment matching on random paths of our model. Regression and t-test: S08 ✅ (against the paths' sample mean). Also done for S08 (14 Dec): 95/90/85% bands with a band coverage check against the Monte Carlo, an RMSE table, a hidden-layer table (1–4 layers) |
| R-B6 | Randomness from two sources: temperature and the mosquito events (10 Dec §1) | ✅ both | S05, both tracks (3 seeds × 200 runs): change in mean adults vs smooth — temperature only −7.13% / −3.57%, mosquito events only −0.01% / −0.01% (CI includes 0), everything random −7.17% / −3.65% (one_wave / two_waves); temperature randomness explains about all of the drop (99.4%, 95% interval 95.8–103.1; two_waves 98.0%, 94.6–101.4). Earlier: docs/04, notebook 06 (one_wave, one seed per case) |

## C. Effect of randomness (main result)

| # | What he asked (source) | Status | Where / what is left |
|---|---|---|---|
| R-C1 | Predict the mosquito population (10 Dec §7) | ✅ both | S04 |
| R-C2 | Change the temperature values (seasonal size, daily size, …) away from the fitted ones and show how much mosquitoes change (DEC G8, 10 Dec §7) | ✅ both | S06, both tracks: noise sizes × 0–2, wave sizes × 0.5–1.5, C 10,000–50,000, time step 1 h / 30 min; one_wave equals docs/12 up to rounding of the src/ values; two_waves equals notebook 11C; new: two_waves ε̄_d sweep and mean adults vs the fitted values: Q16 |
| R-C3 | Graphs or an interactive picture, both fine (10 Dec §7) | ✅ graphs | interactive picture optional |

## D. Neural network (MINN)

| # | What he asked (source) | Status | Where / what is left |
|---|---|---|---|
| R-D1 | Method name: never the old name; MINN = Math-model Informed Neural Network (DEC C6, F1, 7 Dec) | ✅ | grep check in every verification; the two old .tex files with the old name moved to `presentations/latex/archive/` (2026-12-13) |
| R-D2 | Loss = equation part + data part, "training the machine by forcing the differential equation"; make sure we did it (7 Dec) | ✅ temperature, both tracks · ⚠ | S07 Part A (7 Dec loss = model + start + λ·data, λ = 0 or 1), both tracks; earlier docs/09. Day–night part uses ε_d, not B as on his slide: Q10. Replaced by R-D3 for random equations |
| R-D3 | For random equations: try moment matching (SPINODE) **and** equation-forcing with randomness (DEC G3, 10 Dec §3) | ✅ temperature, both tracks · ✅ mosquitoes (moment matching), both tracks | S07 Part B (Method 1 = equation-forcing on the moment equations: Q12; Method 2 = moment matching), S08 (moment matching for the temperature + mosquito model). His concern "we have only one data series": both match runs of our own model, not the real data: Q3 |
| R-D4 | First "solve" (network trained by the model, weather in → mosquitoes out), not forecasting (DEC G4, 10 Dec §4) | 🔄 | S07 (temperature) and S08 (temperature + mosquitoes) are trained by the model only, both tracks. S08 input: the date, that day's temperature state and the mosquito numbers at the end of that day (from model runs, because Dhaka has none); output: mean and spread of A and M 1–7 days later. Not done: a weather series in → a mosquito series out (S08 does not take later weather and is not chained past 7 days): Q18. S07 and S08 use 1–7 day horizons: Q13. Forecasting ⏸ later section |
| R-D5 | No black box: write down where the network uses the equation and dW, and explain it to him step by step (DEC G5, 10 Dec §4) | 🔄 | written down in docs/10 (old networks) and in the S07 and S08 READMEs (S08 §3 item 5: the equations with dW make the start states, the training paths and the check paths; the loss has no equation term). A step-by-step explanation for S08 like docs/10 is not written yet; not yet shown to him |
| R-D6 | Regression line (perfect: predicted vs actual slope 1, intercept 0; same as error slope 0, intercept 0) and t-test (DEC C7, C8; handwritten notes 30 Nov) | ✅ temperature network, both tracks · ✅ mosquito network (S08), both tracks | S07: against the exact mean and the real data; exceptions: Part A λ = 1 at 7 days, p = 0.0399 vs the exact mean on two_waves, and p = 0.0208 / 0.0491 vs the data on one_wave / two_waves. S08: mean of adults at 7 days against the 64-path sample mean, all start points (about 75% training points), network run 0; p is close to 1 whenever the means agree, so this test does not check the spread. Q14 |
| R-D7 | Use the Han–Jentzen–E network on our temperature model and the real data only (DEC C1, Prof/Anusha) | ✅ replaced | docs/03; replaced by the residual-loss MINN (7 Dec, DEC F2) and the moment methods (DEC G3) |

## E. Dengue

| # | What he asked (source) | Status | Where / what is left |
|---|---|---|---|
| R-E1 | Goal = stochastic dengue risk; one paper may stop after mosquitoes; the paper can call it "indirect risk" (more dengue-carrying mosquitoes = more risk) (DEC G1, 10 Dec §1) | ✅ plan | flowchart `docs/00_progress_flowchart.md`; full-dengue plan before graduation (DEC G9): Q5 |
| R-E2 | Later check: dengue cases = α × M vs Dhaka daily cases; say it is rough; only after the mosquito model works (DEC G2, 10 Dec §2) | ✅ both (rough check done) | S10, both tracks, both columns (P15): α fitted on 2022–2023, tested on 2024. Does not match: R² 0.03–0.09 on 2022–2023, 2024 predicted about twice the real cases; reasons in S10 README §8. Not shown to him yet |
| R-E3 | Does α need its own randomness? (DEC G2) | ❓ | he said he will get back to us: Q2 |
| R-E4 | Full dengue model (8–9 equations), maybe a second paper (10 Dec §1) | ✅ built, both tracks (does not match well) | S09 (14 Dec, Anusha's decision P23; choices P24): fitted without randomness to the 2022–2023 weekly cases of both columns, random version with 95/90/85% bands, 2024 as test. The cases cannot tell apart the carrying capacity per person and the not-immune share (a long valley in the loss); waves come late in the year; in 2024 the predicted cases come in the wrong weeks (S09 README §8). Q4, Q17. Rain test S09b (14 Dec, P25): measured rain in C hardly changes the fit or the timing; removed and archived (P26). Q19, Q20. Test S09c (14 Dec, P27): with the Mordecai et al. 2017 dengue rates the timing of 2022–2023 is much better, but when 2022–2023 are fitted well (dengue only from 1 Jan 2022) the model has no 2024 wave; the better two_waves main fit rests on a warm-up epidemic that did not happen; it needs a way for people to become not immune again (S09c README §8; Q21). Step ⑤ part b, S09d (14 Dec, P28): with immunity fading after 2 years the model gives a 2024 wave (two_waves, mean of random runs: correlation 0.766, R² 0.310; without randomness the right shape but too small, R² 0.077; one_wave weak); 2022 far too small, 2023 peak still late (S09d README §8). Step ⑤ part c, S09e (14 Dec, P29): with dengue already present on 1 Jan 2022 (I0 fitted, 30,000) 2022 is larger and 2024 fits better (two_waves, mean of random runs: correlation 0.874, R² 0.554), but the 2024 gain comes almost entirely from the unrealistically large I0; at a realistic 1,000–3,000, 2024 is not better than S09d and 2022 stays far too small; the 2023 peak is still late, one_wave weak (S09e README §8). |

## F. Reading

| # | What he asked (source) | Status | Where / what is left |
|---|---|---|---|
| R-F1 | Read the posted references: moment matching, stochastic neural ODEs (10 Dec §3) | 🔄 | 6 papers + 1 web overview listed in `references/README.md` (5 papers stored; the npj 2025 paper is too large, open it from the DOI); no reading notes saved yet |
| R-F2 | Read his former student's paper: MINN for the reproduction number (10 Dec §4) | ✅ | Lenz, Gan, Wang & Vaidya 2026, J. Comput. Appl. Math., doi:10.1016/j.cam.2026.118135, confirmed by Anusha: `references/LenzGanWangVaidya_MINN_R0_JCAM2026.pdf`; reading note `notes/reading/2026-12-13_Lenz2026_MINN_reproduction_number.md` |
| R-F3 | A random reproduction number for mosquitoes (how many mosquitoes one mosquito produces): "another point" (10 Dec §4) | ⏸ | later; would use the R-F2 method on our A, M model |

## G. Paper

| # | What he asked (source) | Status | Where / what is left |
|---|---|---|---|
| R-G1 | Clear story, 4–5 results: (1) temperature, (2) mosquito dynamics, (3) effect of randomness, (4) link to dengue risk, maybe (5) prediction (DEC G8, 10 Dec §8) | 🔄 | (1) S03 ✅, (2) S04 ✅, (3) S05–S06 ✅, (4) S10 ✅ rough check (does not match the data), full model S09 ✅ built (fit to 2022–2023, test 2024; does not match well), (5) ⏸ |
| R-G2 | Discussion and conclusion empty for now; title his decision (DEC B3, B4) | ⏸ | title: Q6 |
| R-G3 | Journal format later; write now (10 Dec §8) | ⏸ | |
| R-G4 | MSC codes 60H10, 65C30, 92D25, 92D30 to be confirmed by him (DEC B6) | ❓ | Q15 |

## H. Proposal deck review (16 Dec 2026)

Full list, row by row: `presentations/2026-12-17-proposal/prof_review_tracker.md` (meeting notes: `notes/meetings/2026-12-16_professor_deck_review.md`). Deck finalized at 24 slides (DECISIONS P39).

| # | What he asked (source) | Status | Where / what is left |
|---|---|---|---|
| R-H1 | Committee members on the title slide; no abstract slide; "cases" not "admissions" (16 Dec §2–3) | ✅ final deck | slides 1, 2, 6, 11, 13, 20 |
| R-H2 | No "combined models"; the mosquito model already contains the temperature randomness plus its own (16 Dec §4–5) | ✅ final deck | problem, objectives, background, software, time budget |
| R-H3 | Neural network trained by the temperature + mosquito model; moment-matching slide from SPINODE (16 Dec §4, §8) | ✅ / ✂ · ❓ | solution chain and objective 2 in the deck; the moment-matching slide was made and then removed at Anusha's request, method kept in the written proposal §5.5.1; MINN order to confirm |
| R-H4 | Dengue risk in the solution, proportional to the mosquito population; full dengue model only if time allows (16 Dec §4) | ✅ final deck | slides 8, 9, 13 |
| R-H5 | Model-versus-observed graph (16 Dec §7) | ✅ final deck | slide 18: complete model vs observed daily range, averages within 0.5 °C; the 2024 test is in the written proposal only (Figure 5) |
| R-H6 | Remove the limited-time risk; mention a paper in the time budget (16 Dec §9) | ✅ final deck | slides 20, 21 |
| R-H7 | 30 min talk + 30 min questions; send him the deck (16 Dec §1) | ✅ / 🔄 | speaking script rewritten for the final deck at about 45 min (Anusha's choice; cut list ready for 30 min); deck PDF ready to send |

## Questions to take to him

Q1. Two-wave temperature track (R-A1, R-A4): may we use it? Show the one_wave problem near sin θ_m = 0: the mosquito band drops around 7 April and 7 October, and the random daily mean reaches 40.6 °C, above the 40.15 °C where maturation stops (PROGRESS, `figures/S04_mosquito/`).
Q2. Does α need its own randomness? (R-E3)
Q3. Moment matching with one data series: is matching the model's simulated runs acceptable? (R-D3)
Q4. Two-paper split (DEC P1, proposed): Paper 1 temperature + mosquitoes + effect of randomness; Paper 2 full dengue model + MINN + Dhaka cases. (R-E4)
Q5. Plan to reach the full dengue model before graduation (DEC G9). (R-E1)
Q6. Paper title (R-G2).
Q7. "mimic" (DEC A13): Anusha (2026-12-13) = one random run of the model that looks like the real data; S03 uses the run closest to the data (smallest RMSE). Is this what he meant? (R-A7)
Q8. (Answered by Anusha, 2026-12-13: show the data's own band as both 90% and 95%; R-A6.)
Q9. Show him what he has not seen: the coupled temperature–mosquito model (S04), the noise split (R-B6) and the Paper 1 experiments (R-C2) (DEC E14, S1).
Q10. Two changes to his forms: B is simulated through its size ε_d (DEC A10), and the MINN loss uses ε_d instead of B (DEC E26). Is this OK? (R-A8, R-D2)
Q11. Which "stochastic malaria model" paper did he mean? We followed Allen 2017. (R-B2)
Q12. "Equation-forcing with randomness" was done as equation-forcing on the moment equations (docs/11 Method 1): is this what he meant? (R-D3)
Q13. docs/09 and docs/11 test the networks 1 day and 7 days ahead; he said no 1-day / 7-day forecasting for now: are these horizons acceptable for the "solve" step? (R-D4)
Q14. Does he still want the regression line and t-test for the new networks? (Question 4.2 of the 8 Dec outline was not answered on 10 Dec.) (R-D6)
Q15. MSC codes (R-G4).
Q16. 10 Dec §7: does he want the random-vs-smooth change (S06 figure), the change in mean adults vs the fitted values, or both? (R-C2)
Q17. Full dengue model (S09): it needs four values Dhaka has no data for: the carrying capacity of the aquatic stage per person (C / N_H), how new infections come in (imported cases or a yearly number of infected people), the share of infections reported as cases, and the share of people already immune. May we fit some of them to the Dhaka cases, or does he have values? (R-E4) Claude's choices for now (14 Dec): DECISIONS P24; the fit shows the cases cannot tell apart the carrying capacity per person (C / N_H) and the not-immune share (S09 README §8).
Q18. S08 "solve" for mosquitoes: the network starts from a given state (the date, that day's temperature, mosquito numbers from model runs) and gives the mean and spread 1–7 days later; it does not take a weather series. Is this what he meant by "weather in → mosquito population out", or does he want a weather series in → a mosquito series out? (R-D4)
Q19. Table 2.1 γ_m(T) = e^(0.0768 T) / (5 × 10⁴ / 3) gives about 1,941 days from exposed to infectious mosquito at 28 °C (usual estimates: about 1–2 weeks). Is the formula or its unit (days, hours) as intended? (R-E4; archived S09b README §8, `research_steps/archive/S09b_dengue_rain/`)
Q20. Timing of the dengue waves: with the Table 2.1 dengue rates, transmission is most suitable at about 27.5 °C, and Dhaka is hotter from April to September (March, 27.2 °C, is the most suitable month, but has few cases); the full model's waves come late in the year (November–December, or no clear wave on one_wave after 2023; S09 README §8). A likely reason: these temperature curves (tables in `figures/archive/S09b_dengue_rain/<track>/temperature_suitability.csv` and `monthly_suitability.csv`). Are these temperature curves right for Dhaka? (A test with measured rain did not change the timing; it was removed, DECISIONS P26.) (R-E4) Test S09c (P27): with the Mordecai et al. 2017 rates (most suitable at about 30 °C, 7.3 days to infectious at 28 °C) the 2022–2023 fit and timing are much better when dengue starts only on 1 Jan 2022 (2023 peak still about 4–6 weeks late; that fit has no 2024 wave, Q21); may we use them? (S09c README §8)
Q21. Yearly waves: with one dengue type and lifelong immunity, the model gives no 2024 wave after the large 2023 wave (S09c). Should we add a way for people to become not immune again (a new dengue type each year, or fading immunity), or a model with more than one dengue type? (R-E4) Step ⑤ part b (S09d, P28): fading immunity, 2 years from Reich et al. 2013, gives a 2024 wave (good shape on two_waves, too small without randomness, one_wave weak); is this acceptable, or should we model more than one dengue type? Step ⑤ part c (S09e, P29): starting 2022 with dengue already present improves 2022 and 2024 only with an unrealistically large number of infectious people (30,000; late-2021 reports suggest about 1,500–4,000); is there a better way to set the start of 2022?

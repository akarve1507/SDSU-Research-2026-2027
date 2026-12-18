# 07. Project timeline (what happened in the chat, in order)

A condensed history of the work done with Claude, so nothing is lost.

## Phase 1: temperature model (Oct–early Nov 2026)
1. Anusha shared the reference papers (Vaidya–Wang, Allen), the Dhaka dataset, draft papers and notes.
2. The professor fixed the temperature equations in **sin/cos form** (not cot). The final boxed equations are in `notes/professor_handwritten/final_boxed_temperature_equations.png`. Claude initially re-derived instead of using the given equations, and was corrected: use the final equations as given.
3. Claude explained the analytical solution (integrating factor) and how to simulate.
4. Problem: the day–night graph was too close to the average. Simulating dB directly collapsed the swing (1.58 °C). **Fix:** simulate the amplitude ε_d hourly, then B = ε_d sin θ_d.
5. New Colab notebook built cell by cell (`notebooks/01_temperature/Temperature_code_with_new_method.ipynb`). Explanations covered: excluded points (|sin θ_m| < 0.1), why φ_d is assumed, "diurnal amplitude" (half swing), curves instead of dots.
6. Plots requested by the professor: data vs stochastic vs deterministic vs mimic on one plot; 95/90/85% bands from 200 runs (97.5/95/92.5 percentiles); Allen-style sample paths; the data's own 95% band.

## Phase 2: paper draft (Nov 2026)
7. Paper rebuilt in Vaidya–Wang format (spacing, font, run-in headings), boxes removed, dengue data removed, index/TOC added. Versions 5 → 18 in `paper/`. MSC codes suggested.

## Phase 3: neural network for temperature (Nov 2026)
8. The Han, Jentzen & E paper was explained in simple words.
9. First notebook used mosquito-based targets; Anusha said: only the stochastic temperature equation + the actual data. Rebuilt with targets daily mean/max/min, 1 and 7 days ahead, from each real day.
10. Colab NameErrors (session resets) were fixed with self-contained cells and the rule "rerun Steps 1–5, skip old Step 6".
11. Tables vs stochastic equations and vs actual data; hidden-layer test (Han Table 1 style); error-during-training plot (Step 8B).
12. 2026-11-10 meeting: speaking scripts were made (rule: say "predicted", don't compare with the paper).
13. 2026-11-15: the professor's Wednesday talk. A handout PDF was made (first paper style, **rejected**; then a simple handout with each equation and plot labelled), extended to 17 equations (full solution with A(0), estimation equations, Euler–Maruyama, Feynman–Kac PDE, error formulas).

## Phase 4: regression, t-test, rename (2026-11-30 to 12-01)
14. The professor's notes: regression line with slope & intercept ("1 & 0 → perfect, if not then deviate"). Anusha's version: **0 means perfect**, so the error-regression plot was made (error vs true; perfect = slope 0, intercept 0). The professor said "if not perfect, it is better for us".
15. The professor's note: rename to **MMNN prediction**, best-fit line y = mx + c, t-test between x and the line values, large p means not statistically different.
16. Everything renamed (notebook, plots, handout). A bug was fixed: Step 8C used `nn` as a variable and overwrote `torch.nn` (fix: `import torch.nn as nn`, rename the variable to `mmnn`).
17. t-test results: p = 0.946, 0.928 (vs stochastic eqs), 0.856, 0.391 (vs actual data).

## Phase 5: mosquito part (2026-12-01)
18. The professor's email: keep working on combining the mosquito and temperature models; do for the mosquitoes what was done for temperature (simulation, MMNN, tables, regression, t-test).
19. Mosquito rate graphs + speaking notes. C is not given anywhere, so C = 10,000 for now (ask the professor).
20. Combined model notebook: deterministic + 200 stochastic runs. Finding: random temperature lowers the adult average by about 7%.
21. Mosquito MMNN notebook (tested here at full length before sending). The network learns "today + change". Results: 0.03% / 0.2% error, p = 0.999 / 0.987, the hidden-layer test shows at least 1 layer is needed.
22. Final PDFs: plots-only PDF (temperature regression → temperature t-test → whole mosquito section) + plain speaking notes with x/y axes for each plot.
23. Code walkthrough Q&A: where the loss is, what Y_end is, where the model is defined (Step 5 `class MMNN`, `forward`) and called (Step 6 NEW). See `03_mmnn_temperature.md` §3.

## Phase 6: repo (2026-12-07)
24. Everything was organized into this GitHub repo.
25. Verified before the first push (two rounds): all 5 notebooks run from the repo files (`tools/verify_notebooks.py`); every number in `docs/` checked against the notebook outputs; all PDFs, images and the zip open; reference titles checked against the PDFs. Fixed: the `nn` variable in Step 8C of the temperature MMNN notebook (now `mmnn`).
26. Standing rule added: save every conversation's work to the repo, but verify twice before committing (`CLAUDE.md`).

## Phase 7: DiMo Lab presentation (2026-12-07)
27. The lab sent a PowerPoint template (outline: background, methods, results, conclusions). Anusha chose the title and navy + heat colours, then asked for something smart and interactive that does not look AI-made, not limited to PowerPoint.
28. Built a 12-slide interactive HTML presentation with live simulations of the real model, audience votes and speaker notes (`presentations/2026-12-dimo-lab-talk/`). Tested on laptop and phone sizes with `tools/test_presentation.js`. (An empty Slides-type deck was also created during this step and left unused.)
29. 2026-12-07 meeting video transcribed (Whisper small, run locally) and analysed: the professor's MINN = loss (equation residual)² + (model − data)²; our network uses a different loss → needs a decision. Anusha also asked to cut the talk to 5 slides.
30. Decisions F1–F3: rename to MINN; build the professor's residual-loss MINN and keep the old network; 5-slide talk after the MINN results.
31. Residual-loss MINN for temperature built and run (`notebooks/05_minn_residual_temperature/`, `docs/09`). Model only: 0.08–0.12 % from the stochastic equations at 1 day, 0.50–0.64 % at 7 days. Model + data: better on the training years, not clearly better on the 2024 test year (only daily min improves).
32. Talk rebuilt as a one-page 5-chapter interactive scroll story (not a PPT, not slide-by-slide), starting from the problem (dengue 2023 in Bangladesh) and returning to the question at the end; uses MINN and the new results. Same link; 12-slide version archived.
33. Anusha did not like scrolling: rebuilt as a 5-slide interactive deck (one slide at a time), with short, professional, persuasive copy in pitch order. Scroll version archived.
34. Slide-by-slide review with Anusha (DECISIONS E9–E13): professional titles (project title + Motivation; The Stochastic Temperature Model; Math-Model Informed Neural Network (MINN); Effect on Mosquito Populations; Conclusions and Future Work), no empty space on any slide, current font kept.
35. Anusha: the professor has not seen the mosquito work yet, so the lab talk must cover only the temperature section, as work in progress, with no results. Deck rebuilt (DECISIONS E14): motivation, the model, fitting to Dhaka data, MINN, work in progress and future work.
38. Talk made clicker-only (Portronics SlideMate): build steps on Forward, F5 full screen, blackout; speaker-notes button and top bar removed; cinematic motion added; slide 1 revised (DECISIONS E17–E18).
39. Slide 2 checked and corrected: "200 simulated years" was wrong (each run covers 2022–2024) → "200 runs", band = 95% of runs, figure = daily mean (Tm + A); °C on all axes and years on the seasonal panel; step 3 shows only the too-high / too-low examples (duplicate blue line removed) with labels and a key; consistent εm / εd labels; caption no longer quotes start values that differ between panels.
40. Slide 3 rebuilt: 5 fitting steps with real-data figures; values recomputed from the data file and from the data inside the page (rm 0.1113, σm 1.037, n = 1,026, ε̄d 3.859) and checked against docs/02.
41. Slide 4 rebuilt: MINN shown on the temperature model, status done, 5 clicker steps, plus MINN's real 2024 predictions (7 days ahead, model-only, mean of 5 runs) as a picture; predictions checked against docs/09.
42. Bug found by Anusha: after reaching slide 4 step 5 and going back, the 2024 chart stayed on top of the diagram (hide rule existed only for slide 2 charts). Fixed; new test tools/test_presentation_back_steps.js.
43. Slide 5 rebuilt as a roadmap (3 done → mosquito model → both together → dengue risk). All 5 slides now reviewed in plain words (DECISIONS E21–E25).
44. Slide 4 step 4: loss corrected to match docs/09 — the day–night term (dεd/ds − rd(ε̄d − εd))² was missing; added on the list, the diagram box and the caption.
45. Full audit of the 5-slide talk (every build step, laptop + small laptop): nothing cut off, no errors, clicker forward and back OK, all numbers match docs/02 and docs/09; one mismatch fixed (slide 2 said 27.1 °C, now 27.11 °C as on slide 3). New test tools/test_presentation_full_audit.js.
46. Slide 4 point 4 rewritten in plain words: "mistake score" (high if the prediction breaks the equation; training makes it small), the formula, and a clear note that the data part is optional, uses 2022–2023 only with 2024 kept for testing, and is not used in the step 5 example. Speaking notes kept as text in chat (not on slides, no file), at Anusha's request.
47. PowerPoint version of the 5-slide talk (presentations/2026-12-dimo-lab-talk/Dhaka_temperature_talk.pptx) for sharing on Google Drive: same text, native charts; checked (file validation passed, every slide rendered and inspected; fit values recomputed: 1,026 days, rm 0.111, σm 1.037, ε̄d 3.86).
48. Questions PDF for Prof. Vaidya asking for the final outline of the research (goal, sections, mosquito model choice, C, real data, MINN version, combined section, paper format and timeline): notes/professor/2026-12-08_Questions_for_Prof_Vaidya_final_outline.pdf. Worded so it does not reveal the mosquito work already done.
37. Official project title (project form): "Data-Driven Stochastic Mosquito Dynamic Model for Predicting Dengue Risk"; used on slide 1 of the lab talk (DECISIONS E16).
36. Note for the next meeting with the professor: show him the coupled temperature–mosquito work (docs/04, docs/05) before it appears in any talk or the paper.
49. 2026-12-10 in-person meeting with Prof. Vaidya: outline and goal answered (DECISIONS G1–G8). Main changes: the stochastic MINN should try moment matching; first solve, not forecast; mosquito model = A + M with one Wiener process per event, always with temperature; C ≥ 10,000; dengue only later (cases = α × M for validation). Notes in notes/meetings/.
50. 2026-12-11: project end goal decided (DECISIONS G9): full dengue model before graduation, 9-step plan in PROGRESS.md; fallback = paper stops after the mosquito step.
51. 2026-12-11: S3 abstract finalized (v6, PDF for the professor; DECISIONS S1). Two-paper plan and progress tracker saved in notes/plans/ (DECISIONS P1, proposed, waiting for the professor).
52. 2026-12-11: plan to finish the whole project first and write the COMP 797 proposal backwards (DECISIONS P2, P3); committee to be picked now; 7 new references (SPINODE, neural SDE papers).
53. 2026-12-11: noise split (temperature randomness vs mosquito randomness) run, checked with extra seeds, and saved (notebooks/06_noise_split, docs/04).
54. 2026-12-12: docs/10 written for the professor: what each network does, where the equation and dW enter; all three learn the expected value only.
55. 2026-12-13: MINN for mean and spread of temperature (notebook 07, docs/11); research_steps/ folder created for step-by-step topics; timeline to finish before Spring (DECISIONS P4).
56. 2026-12-13: Paper 1 experiments (noise levels, wave sizes, C = 10,000/20,000/50,000, step size) run and saved (notebook 08, docs/12, research_steps/04).
57. 2026-12-13: whole-project audit (notes/audit/); temperature options tested (notebooks 09–10); two-wave parallel track (notebook 11, DECISIONS P7); step-box structure with S01–S03 for both tracks (research_steps/, DECISIONS P8); rules H3–H5.
58. 2026-12-13: step box S04 (mosquito model) for both tracks; reproduces docs/04 (one_wave) and notebook 11 (two_waves); run.py checks the step list (DECISIONS P11, P12).
59. 2026-12-13: professor's requests tracker added (docs/00_professor_requests_tracker.md, DECISIONS H6); Lenz, Gan, Wang & Vaidya 2026 (MINN for R0) saved with a reading note; 7 Dec transcript removed from the repo (H1); data band as 90% and 95% (P13).
60. 2026-12-13: order and dates set by Anusha: all research (through the comparison with Dhaka cases) before the 17 Dec proposal, then Paper 1 and Paper 2 ready to send by 25 Dec (DECISIONS P14); both dengue columns compared (P15); dengue fallback decided on 15 Dec (P16); proposal written 15–16 Dec; timeline v2 in notes/plans/.
61. 2026-12-13: Anusha's handwritten notes reviewed and saved (notes/handwritten_anusha/); steps 1–4 first, then dengue (P19); "mimic" defined (P17); MINN for mosquitoes kept (P18); S03: 95/90/85% bands, data's own 90% and 95% bands, sample paths, one-plot figure, both tracks.
62. 2026-12-13 (autopilot): S03 extras fixed after two rounds of checks (share covered, mimic run, day–night plot); S04 bands of the adults; S05 noise split and S06 experiments for both tracks (P22).
63. 2026-12-13 (autopilot): S07 MINN for temperature for both tracks (verifier 44/49, supervisor 45/52; rerun with the exact-mean reference; P20); S08 MINN for the temperature + mosquito model (log-variance loss, P21).
64. 2026-12-13 (autopilot, step ⑤): S10 α × M check (does not match the data) and S09 full-model exploration; checkpoint written as proposal P23 for Anusha.
65. 2026-12-13 (autopilot): S08 checked (verifier 50, supervisor 53); input for A changed to the gap C − A0 and paths now start at the end of the start day; both tracks rerun (mean error of A at 7 days 0.013% / 0.011%; sd error of M 6.77% / 2.67%).
66. 2026-12-14: S08 95/90/85% bands, band coverage check, RMSE table and hidden-layer table (R-B5).
67. 2026-12-14: Anusha decided to build the full dengue model (P23); S09 built for both tracks with Claude's choices (P24): fitted to the 2022–2023 weekly cases, random version with bands, tested on 2024.
68. 2026-12-14: rain test S09b (way A, P25): measured rain in the carrying capacity hardly changes the fit or the timing; a likely reason is that the Table 2.1 dengue rates are most suitable at about 27.5 °C (Q19, Q20).
69. 2026-12-14: rain part removed on Anusha's instruction: S09b archived, its settings removed from tracks.yaml (P26).
70. 2026-12-14: test S09c (P27): S09 with the Mordecai et al. 2017 dengue rates; the 2022–2023 timing is much better, but when 2022–2023 are fitted well (dengue only from 1 Jan 2022) there is no 2024 wave; the better two_waves fit rested on a warm-up epidemic (verifier 62; Q21).
71. 2026-12-14: step ⑤ part b, S09d (P28): immunity fades after 2 years (Reich et al. 2013); the model gives a 2024 wave; 2022 far too small, 2023 peak still late.
72. 2026-12-14: step ⑤ part c, S09e (P29): dengue already present on 1 Jan 2022 (I0 fitted, 30,000); 2022 larger and 2024 better on two_waves, but the 2024 gain comes almost entirely from the unrealistically large I0 (at a realistic 1,000–3,000, 2024 is not better than S09d and 2022 stays far too small); the 2023 peak still late.
73. 2026-12-15: proposal deck v2 built and reviewed slide by slide with Anusha (24 pages; one-wave temperature model as the preliminary result; plain fade transitions); speaker notes for every page, speaking script, written proposal synced to the deck (P35–P38).
74. 2026-12-16: professor reviewed the deck (meeting notes); all changes applied (P39); deck finalized at 24 slides (MINN moment-matching slide and 2024 test slide made, then removed at Anusha's request, archived); written proposal redrafted as a formal 19-page document with figures, boxes and numbered equations (P40), checked by three independent verifiers (checks 81–83).
75. 2026-12-16 (evening): speaking script rewritten for the final 24-slide deck (formal, spoken, about 45 min, click cues matched to the deck, checked in checks/85); final copies listed in presentations/2026-12-17-proposal/README.md.
76. 2026-12-16 (night): plug-in architecture for the step boxes (P41, branch `plugin-architecture`): every model version is a registered plug-in (data, temperature, mosquito, learner, dengue, prepare) chosen in `config/tracks.yaml`; inputs checked before a run; nothing removed; full rerun gives identical results (`research_steps/plugins/regression_report_2026-12-16.md`).
77. 2026-12-17 (night): plug-in fixes after the independent checks (checks 87, 88): switching to another plug-in, even one in the same file, now reruns the step; each step gets only the preparation plug-ins it needs; a misspelt plug-in name gives a clear message; standard names moved to `plugins/names.py`; full rerun, results identical (`research_steps/plugins/regression_report_2026-12-17.md`).
78. 2026-12-17 (evening): final written proposal for submission (P42): Introduction and Section 2 reviewed with Anusha section by section; Sections 3–7 rewritten; new framework figure; formal layout; independent verifier and supervisor checks (checks 91–92).

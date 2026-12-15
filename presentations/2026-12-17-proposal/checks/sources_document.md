# Sources for the written proposal (document/proposal.md, 15 Dec 2026; v2 one_wave)

v2 (15 Dec, after verifier report 71): the proposal uses only the one_wave (current) temperature model (Anusha, 15 Dec 00:10: "in the proposal we are going to use the old equation"). v1 (two waves) archived in document/archive/v1_two_waves/.

Every factual sentence or number in the document, its source in the repository (or the paper), and whether it was checked true. "lit" = notes/proposal/literature_review.md (entries checked against publisher/PMC records on 14 Dec); "web 15 Dec" = re-checked by the doer on 15 Dec.

## Title block

| Text | Source | True? |
|---|---|---|
| Title "Data-Driven Stochastic Mosquito Dynamic Model for Predicting Dengue Risk" | DECISIONS E16; START_HERE §1 | yes |
| Anusha A. Karve; Advisor: Prof. Naveen K. Vaidya | START_HERE §1 | yes |
| Computational Science Research Center, San Diego State University | CSRC template header (notes/proposal/CSRC_thesis_proposal_template.pdf); START_HERE §1 says "master's, computational science / data science" | to confirm with Anusha (exact program line) |
| COMP 797 project proposal; 17 December 2026 | DECISIONS P9, P30; Comp_797_Proposal_Outline.doc | yes |

## Abstract

| Text | Source | True? |
|---|---|---|
| Mosquito models usually use a smooth seasonal temperature curve; day-to-day randomness left out; "we found no study of its effect" | lit group D and "Previous approaches" item 3; Vaidya & Wang 2022 (references/); worded as "we found no study" (one literature search, 14 Dec, not systematic; verifier 71 item 7) | yes (as stated in the literature review) |
| Steps 1–4 and step 5 conditional | DECISIONS P34; PROPOSAL_RULES B4 | yes |
| MINN = Math-model Informed Neural Network; loss combines model and data | DECISIONS F1, P34; S07 README §3 Part A | yes |
| Step 1 fitted to daily temperatures 1 Jan 2022 – 31 Dec 2024 | S01 README §6 (first day 2022-01-01, last 2024-12-31); S02 | yes |
| Real daily mean temperature inside the model's 95% band on 93.2% of the days | figures/S03_temperature_check/one_wave/results.json, "95% band coverage, all days, mean of seeds (%)": 93.16 (93.1615) | yes (definition in Problem background) |
| "shows with models" (not "measure") | instruction: no mosquito counts (data/README.md) | yes |

## 1 Introduction

| Text | Source | True? |
|---|---|---|
| Dengue spread mainly by *Aedes aegypti* (Mordecai et al., 2017) | lit C1 (Aedes thermal responses, Zika/dengue/chikungunya) | yes |
| Across Bangladesh, dengue reported every year from 2000 to 2022, rising trend (Hasan et al., 2024) | lit A5 (national cases 2000–2022); PubMed PMID 38253990 (mean yearly cases 8 times higher in 2011–2022 than 2000–2010; verifier 71 item 11) | yes (national, not Dhaka only) |
| 2023 largest outbreak; 321,179 cases, 1,705 deaths (Hasan et al., 2025) | lit B2; web 15 Dec: PMC11704938 abstract (321,179 cases, 1,705 deaths; 1.3 times the previous 23 years' total) | yes |
| Daily DGHS press releases add up to 188,187 dengue hospital admissions (Dhaka, 2022–2024); our sum, 8 days without a value (stated in Data) | figures/S01_data/common/daily_data.csv, sum of dengue_cases_dhaka = 188,187 (recomputed 15 Dec; also asserted in build/build_opening.py line 46); source wording DECISIONS P31 | yes (Dhaka city vs wider area still open, DECISIONS P31) |
| Largest wave 2023; peak 8,059 admissions in one 7-day period (22–28 July 2023) | daily_data.csv: yearly sums 39,220 / 109,834 / 39,133; largest 7-day block (blocks from 1 Jan 2022) = 8,059, 22–28 Jul 2023 (recomputed 15 Dec) | yes |
| Temperature changes egg laying, development, survival, biting (Mordecai 2017; Vaidya & Wang 2022) | lit C1, D1; docs/04 §1 (rates δ, θ, μ_a, μ_m); content_map slide 4 | yes |
| Daily mean ranged 14.1 °C (January 2024) to 33.8 °C (April 2024) | daily_data.csv: min 14.06 °C on 2024-01-22, max 33.78 °C on 2024-04-29 (recomputed 15 Dec); docs/02 §5 (Jan 2024: 14.1 °C) | yes |
| Adult mosquito lives only a few weeks at Dhaka temperatures | docs/04 §2: adult life 1/μ_m = 17.8–38.0 days for 14–33 °C | yes |

## 2 Problem statement and proposed solution

| Text | Source | True? |
|---|---|---|
| Models use constant, seasonal mean or smooth periodic temperature (Mordecai 2017; Vaidya & Wang 2022) | lit C1 ("uses mean temperature only"), D1 ("smooth cycles; no random day-to-day part") | yes |
| Statistical Dhaka studies link weather to cases, no mosquito life-cycle model (Sharmin 2015; Islam 2021) | lit A1 ("statistical, not mechanistic"), A4 ("statistical") | yes |
| "Therefore, we found no study that shows …" | lit "Previous approaches"; one literature search (verifier 71 item 7) | yes (worded as our search) |
| Research question | content_map slide 6; DECISIONS P31 (question wording, "mosquito population" form as in SLIDE_GUIDE slide 6) | yes |
| Pipeline description (temperature paths → MINN → mosquito model → combined, comparison with smooth curve, dengue if time) | DECISIONS P34; S04/S05 design (smooth run vs random runs) | yes (plan) |

## 3 Objectives

| Text | Source | True? |
|---|---|---|
| General objective (temperature model + MINN for the temperature model; the temperature model drives the mosquito model that predicts the population) | content_map slide 8; DECISIONS G9 (shortened to steps 1–4), P34 (MINN only for the temperature model, step 2; not "MINN predicts both"; verifier 71 item 8) | yes |
| Specific objectives 1–5 | DECISIONS P34 (Anusha's notes), S07 README §3 (moment version, SPINODE), docs/04 §1 (A, M, four events), DECISIONS P15/S10 (dengue admissions) | yes |

## 4 Justification and importance

| Text | Source | True? |
|---|---|---|
| Traits change with temperature along curves, not straight lines; average result under varying temperature ≠ result at average temperature | docs/04 §1–2 (nonlinear rate functions); mathematical fact (Jensen's inequality); no result number used | yes |
| Fluctuations change infection, survival, development of *Ae. aegypti* at the same mean (Lambrechts 2011; Carrington 2013) | lit C2, C3; web 15 Dec: PMC3088608 abstract (large fluctuations reduce vector survival through EIP) | yes |
| Daily temperature data widely recorded; framework can be applied to other cities | content_map slide 11 ("a method that can be reused for other cities"); code reads one data file (research_steps/config/tracks.yaml `data_file`) | yes (as a prospect) |

## 5 Problem background

| Text | Source | True? |
|---|---|---|
| Sharmin et al. 2015: mean temperature × daily fluctuation influences dengue in Dhaka | lit A1 (title of the paper) | yes |
| Monthly temperature, rainfall, humidity related to cases/admissions (Islam 2018; Rahman 2020; Hasan 2024) | lit A2, A3, A5 | yes |
| Climate → mosquito indices → cases (Islam 2021) | lit A4 | yes |
| Transmission of dengue, Zika and chikungunya by *Aedes* ~18–34 °C, peak 26–29 °C (Mordecai 2017) | lit C1; PubMed PMID 28448507 abstract (verifier 71 item 12; a correction exists, PLoS NTD 2022 e0010514, not affecting this claim) | yes |
| Fluctuations change traits (Lambrechts 2011; Carrington 2013) | lit C2, C3 | yes |
| Smooth seasonal and day–night cycle (Vaidya & Wang 2022); space (Vaidya et al. 2019) | lit D1, D2; years as Crossref print records (verifier 71 items 17–18) | yes |
| Stage-structured models compared with abundance data (El Moustaid & Johnson 2019) | lit D3 | yes |
| Seasonal mean + mean-reverting random part (Alaton 2002; Benth & Šaltytė-Benth 2005) | lit E1, E2 | yes |
| Randomness usually in population events (Allen 2017) | lit E3 | yes |
| PINN: equations in the loss (Raissi 2019; Lu 2021) | lit F1, F2; references/LuKarniadakis (abstract) | yes |
| MINN of our group (Lenz et al. 2027) | lit F3; references/LenzGanWangVaidya (PDF header "493 (2027) 118135"; Crossref issued March 2027) | yes |
| SPINODE learns SDEs through moments (O'Leary et al. 2022) | references/LearyMesbah_SPINODE (abstract: moments) | yes |
| PINN on mosquito model with simulated data (Viet Cuong 2024) | lit F4 | yes |
| Previous approaches paragraph; "In my literature search I found no study that used a random temperature model to drive a mosquito model"; "that I found" | lit "Previous approaches and what we do differently" items 1–5 (search by Anusha, so "I") | yes ("measure" wording of the lit review not used) |
| Two data sources, 1 Jan 2022–31 Dec 2024, 1,096 days | S01 README §6; DECISIONS P31 (source wording) | yes |
| Daily mean, max, min temperature | data/README.md; S01 outputs | yes |
| No missing temperature days; 8 days without a dengue value | S01 README §6 (missing temperature values 0; 1,088 days with dengue values); daily_data.csv: missing 2023-01-11, 2023-02-16, 2024-07-18…23 | yes |
| No mosquito counts | data/README.md; docs/02 §1 | yes |
| Steps 1–4 use only temperatures; dengue only in step 5 | DECISIONS P34, B1, G2 | yes |
| "The year 2024 will be kept as a test year in the later steps" (no held-out result given; not approved by Anusha) | tracks.yaml `test_year: 2024`; S07 README §3 Part A (data part outside the test year); S09/S10 | yes (plan) |
| t in days, t = 0 on 1 Jan 2022 | docs/01 (top); S02/S04 READMEs | yes |
| T = T_m + A + B; A = ε_m sin θ_m; B = ε_d sin θ_d; θ_m = 2π/365 (t+φ_m), θ_d = 2π(t+φ_d) | docs/01 §1, Eqs 1–2; DECISIONS A1 | yes |
| Extending the temperature profile of Vaidya and Wang (2022) | docs/01 Eq. 8 ("the smooth Vaidya–Wang profile") | yes |
| Sizes random and pulled back to their averages | docs/01 Eq. 3 (+ noise, "How 4 and 5 were obtained") | yes |
| dA equation (sin/cos form) | docs/01 Eq. 4 (τ_m = 365); DECISIONS A1, A2, A4 | yes |
| Day–night simulated through its size: dε_d = r_d(ε̄_d − ε_d)dt + σ_d dW_d, B = ε_d sin θ_d | docs/02 Eq. 12; DECISIONS A10 | yes |
| Independent Wiener processes W_m, W_d | code: separate standard normal draws (S03/S04 step_code.py) | yes |
| T_m = average daily mean; yearly sine fits by least squares; ε̄_m = average of yearly sizes 4.31, 4.26, 5.06 °C; φ_m from the all-years fit | docs/02 Eq. 9; S02 step_code.py lines 17–26; S02 one_wave results.json yearly_amplitudes 4.3132, 4.2577, 5.0552 | yes |
| r_m, σ_m regression: A_i = T_i − T_m, Y_i, X_i, r_m = ΣXY/ΣX², σ_m = SD(Y − r_m X), one-day steps | docs/02 Eq. 10 (Δt = 1 day); S02 README §3 | yes |
| Days with \|sin θ_m\| < 0.1 left out, near early April and early October; 1,026 of 1,095 pairs | docs/02 Eq. 10 ("69 excluded near April/October"); DECISIONS A8; S02 one_wave results.json pairs_used 1026, pairs_total 1095; sin θ_m = 0 at t ≈ 96.6 (7 Apr) and 279.1 (6–7 Oct) | yes |
| ε_d,i = (max − min)/2; ε̄_d its average; r_d, σ_d same regression; φ_d = 0.625 assumed, 3 PM | docs/02 Eq. 11; DECISIONS A6, A7 | yes |
| Table values: 27.11, 4.54, 268.4, 0.111, 1.04, 3.86, 0.278, 0.884, 0.625 | figures/S02_temperature_fit/one_wave/results.json params_all_years (27.114659, 4.542046, 268.395175, 0.111365, 1.037413, 3.858957, 0.277695, 0.883995, 0.625); docs/02 §3 (ε̄_m 4.541995, rounds to the same 4.54) | yes |
| Check: 200 paths of T_m + A, Euler–Maruyama, one-day step, warm-up year, \|sin θ_m\| ≥ 0.1 in the division; 2.5th–97.5th percentiles per day; 20 seeds | S03 README §3 (one_wave: docs/02 Eq. 12, daily step, \|sin θ_m\| ≥ 0.1); DECISIONS A9, P11; tracks.yaml band_runs 200, band_seeds 20, warmup_days 365, sin_limit 0.1, temperature_dt_days 1 | yes |
| 93.2% of 1,096 days inside the band, SD 0.34 percentage points | figures/S03_temperature_check/one_wave/results.json (93.16149635; SD 0.33943; 20 seeds, per-seed 92.61–94.07) | yes |
| Limit: band wide, bulges near early April and early October where sin θ_m ≈ 0 | docs/02 §5 ("The model band bulges near April/October (sin θ_m ≈ 0)"); tracker Q1; PROPOSAL_RULES C4; no new number | yes |
| Daily mean only; day–night part averages out | S03 README §3 | yes |
| "First trial versions of steps 2–4 exist in the repository" | research_steps/S04–S07 (built 13 Dec, PROGRESS.md); wording kept neutral as asked (tracker Q9 open: not yet shown to the professor) | yes |
| Step 2 network inputs/outputs (state A and ε_d), model + start + λ·data loss, λ = 0 / 1, data days outside the test year | S07 README §3 Part A; meeting 7 Dec (DECISIONS E26) | yes (method) |
| Moment version: dm/ds = a + km, dv/ds = 2kv + σ²; A: a = r_m ε̄_m sin θ_m, k = (2π/365) cos θ_m/sin θ_m − r_m; moment matching with dW paths (SPINODE); band m ± 1.96√v | S07 README §3 Part B; DECISIONS G3 | yes (method) |
| Every network step written down (advisor's request) | DECISIONS G5 | yes |
| Checks: RMSE, error best-fit line (slope 0, intercept 0), two-sample t-test | S07 README §3 Part C; DECISIONS C7, C8, C9 | yes (method) |
| Step 3: Vaidya–Wang (2022) mosquito part, A (eggs, larvae, pupae; note that A here is a number of mosquitoes) and M, no dengue; λ1–λ4; k = 0.5; C = 10,000 (advisor); Allen-type noise | docs/04 §1; S04 README §3; DECISIONS D2, D5, G6, G7 | yes |
| Euler–Maruyama, one-hour step | DECISIONS D4; tracks.yaml mosquito.dt_hours 1 | yes |
| Step 4: hourly temperature → rates → A, M; 200 runs ("I will run"); 95/90/85% bands; smooth comparison; noise switches; one-at-a-time changes; smaller time step | S04 README §3; S05 README §3; S06 README §3 | yes (method; no results given) |
| Research fields | content_map slide 22; SLIDE_GUIDE slide 20 | yes |

## 6 Software methodology

| Text | Source | True? |
|---|---|---|
| Python; NumPy, pandas (data, fitting), SciPy (statistical tests), PyTorch, Matplotlib | requirements.txt; S02 step_code (np.linalg.lstsq); S07 step_code (scipy.stats) | yes |
| Step boxes, one config file, run script reruns changed steps and later steps, archive never deleted | research_steps/README.md; DECISIONS P8, P12 | yes |
| Notebooks built automatically, run in Google Colab | research_steps/README.md (tools/build_step_notebooks.py, "full code cells for Colab"); docs/08 | yes |
| Git and GitHub | START_HERE §5; CLAUDE.md | yes |
| Verifier and supervisor; requests tracker (past tense for done work, "will" for remaining work) | DECISIONS H3, H6 | yes |

## 7 Feasibility

| Text | Source | True? |
|---|---|---|
| Data in hand | data/ | yes |
| CPU, laptop or Colab | docs/08 ("free CPU is enough") | yes |
| Earlier temperature network: about 20 s per run | docs/09 line 62 ("about 18–22 s on a CPU") | yes |
| Step 1 fitted and checked; remaining work: complete, check and document steps 2–4 | PROGRESS.md (S02–S07 built 13 Dec); research_steps/README.md | yes |
| "We will meet regularly" (plan) | notes/meetings/ (7 Dec, 10 Dec) | yes (plan) |
| Temperature provider to be confirmed | DECISIONS P31 (audit B17); lit "Gaps still open" | yes |
| Dengue data are hospital admissions | DECISIONS P31 | yes |
| No mosquito counts → model comparisons | data/README.md; S05/S06 design | yes |
| Stop after step 4 if short of time | DECISIONS P30, G9 fallback; PROPOSAL_RULES B4 | yes |
| Time budget (weeks, hours) and Gantt (Jan–May 2027); numbers unchanged in v2, step names aligned with slides 24–26; sentence "It is a plan, to be agreed with the advisor" removed (H2, verifier 71 item 26) | PLAN ONLY, written by the doer (about 9 h per week, Spring 2027 from 19 Jan, DECISIONS P4); content_map "to be agreed" | plan, to be agreed with Anusha and the professor |
| Development stage completion criteria (stage 1 no longer mentions choosing a version) | DECISIONS P31 (provider), S03 (test year), S07 Part C, S05, S10/S09 (2024 test year) | yes (plan) |

## References

All entries from notes/proposal/literature_review.md or references/. Titles and authors checked in the PDFs for Allen 2017, Lenz et al. 2027 (JCAM 493 (2027) 118135), Lu et al. 2021, O'Leary et al. 2022, Vaidya & Wang 2022. DOIs re-checked on 15 Dec: Alaton et al. 2002 (RePEc), Lambrechts et al. 2011 (PMC3088608), Hasan et al. 2025 (PMC11704938). Checked on Crossref by the doer on 15 Dec (v2): Benth & Šaltytė-Benth 2005, Appl. Math. Finance 12(1), 53–85, doi:10.1080/1350486042000271638 (added); O'Leary, Paulson & Mesbah 2022, J. Comput. Phys. 468, 111466, doi:10.1016/j.jcp.2022.111466 (replaces arXiv:2109.01621); Vaidya, Li & Wang, DCDS-B 24(1), 321–349, issued 2019 (was cited 2018); Vaidya & Wang, DCDS-B 27(1), 393–420, issued 2022 (was cited 2021; DOI keeps "2021"); Lenz et al., JCAM 493, 118135, issued March 2027 (was cited 2026); Raissi et al. 2019, J. Comput. Phys. 378, 686–707. Viet Cuong et al. 2024 (PLOS ONE 19(12), e0315762) checked on Crossref by verifier 71 (item 14). In-text years changed to match. Not cited because the literature review marks them "check": Liu-Helmersson 2014, Taghikhani & Gumel 2018, Sharif et al. 2024. Data sources (DGHS, weather data) are named in the Data paragraph only; not in References (provider still to be confirmed).

## Rule checks

| Rule | Result |
|---|---|
| Template headings and order (A1) | Title and Abstract; 1–7 with 5.1, 7.1–7.3 ("Gantt Chart" capital C); References: exact |
| One paragraph per required section (COMP 797 sheet) | Abstract, Introduction, Problem statement, Objectives, Justification, Problem background, Research fields, Software methodology: each has at least one paragraph |
| Old method name, "guessed", "measure", filler words, "two waves", 94.4, 86.0 | none found (grep, v2) |
| Temperature equations in sin/cos form | yes (no cot) |
| Only one result (step 1, one_wave, all days 93.2%) | yes; held-out 2024 number removed; no two-waves values or comparison; steps 2–4 method only |
| No captions or extra notes (H2) | table caption removed; no headers/footers beyond page numbers |
| Spell check (pyspellchecker) | only names and hyphenated terms flagged; American spelling used |

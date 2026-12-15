# Sources for slides 12–20 (doer's check, 15 Dec 2026)

Every line of text shown on slides 12–20 and every number, with its source. "True?" = checked by the doer against the file named; still to be checked by the verifier and the supervisor (H3).
Paths are from the repo root. LR = notes/proposal/literature_review.md.

## Slide 12 — What is known (build/slides/12_known.html)

| Text on the slide | Source | True? |
|---|---|---|
| What is known (title) | SLIDE_GUIDE slide 12 | yes |
| Weather and dengue in Dhaka | LR section A | yes |
| Temperature and rain are linked to dengue cases | LR A1 (mean temperature and fluctuation), A2 (monthly mean temperature, rainfall, humidity), A5 (temperature and rainfall) | yes |
| Sharmin et al. 2015; Islam et al. 2018; Hasan et al. 2024 | LR A1, A2, A5 | yes |
| Temperature-driven mosquito models | LR section D | yes |
| Egg laying, development and death depend on temperature | LR D1, D3; docs/04 §1 (δ(T), θ(T), μ_a(T), μ_m(T)) | yes |
| Vaidya and Wang 2021; El Moustaid and Johnson 2019 | LR D1, D3 | yes |
| Random daily temperature | LR section E | yes |
| A seasonal curve plus a random part pulled back to it | LR E1 ("seasonal mean + mean-reverting Ornstein–Uhlenbeck noise"), E2 | yes |
| Alaton et al. 2002; Benth and Šaltytė-Benth 2005 | LR E1, E2 | yes |
| Neural networks guided by equations | LR section F | yes |
| The loss contains the model equations | LR F1 ("the loss includes the equations"), F3; notes/reading/2026-12-13_Lenz2026… §1 | yes |
| Raissi et al. 2019; Lenz et al. 2026; O'Leary et al. 2022 | LR F1, F3, F5; references/README.md (SPINODE authors O'Leary, Paulson & Mesbah 2022) | yes (LR F5 writes "Leary and Mesbah"; the paper and references/README.md say O'Leary, Paulson and Mesbah) |

## Slide 13 — Previous approaches and ours (13_previous.html)

| Text on the slide | Source | True? |
|---|---|---|
| Previous approaches and ours (title) | SLIDE_GUIDE slide 13; DECISIONS P33 | yes |
| Previous work / What they do / What is missing (headers) | layout | – |
| Climate and dengue in Dhaka · Statistics on case counts · No mosquitoes | LR "Previous approaches" 1: "link weather to dengue counts by regression or ARIMA; no mosquito mechanism" | yes |
| Temperature and mosquito biology · Fluctuations change traits · Models mostly use the mean | LR item 2: "fluctuations change mosquito traits in the lab and in trait models; mostly constant or mean temperature in models" | yes |
| Temperature-driven models · Smooth seasonal curve · No day-to-day randomness | LR item 3: "temperature enters as a smooth seasonal (and diurnal) cycle; no random day-to-day part" | yes |
| Stochastic temperature models · Random daily temperature · Not linked to mosquitoes | LR item 4: "random daily temperature for finance and weather; not used to drive a mosquito model" | yes |
| Neural networks with equations · PINN, MINN · Mosquitoes: smooth inputs only | LR item 5: "PINN/MINN methods, applied to mosquitoes only with deterministic inputs" | yes |
| Ours · Random daily temperature drives a mosquito model; MINN for the temperature model | LR "Ours" first half; DECISIONS P34 (MINN only for the temperature model; LR's "a MINN predicts temperature and mosquitoes" is older than P34 and was not used) | yes |

## Slide 14 — Data (14_data.html)

| Text / number | Source | True? |
|---|---|---|
| Data (title) | SLIDE_GUIDE slide 14 | yes |
| Daily temperature (°C) | data/README.md (temp, tempmax, tempmin, in °F, converted to °C in the code); research_steps/S01_data/README §3 | yes |
| mean, maximum, minimum | data/README.md; figures/S01_data/common/daily_data.csv columns T_mean, T_max, T_min | yes |
| historical weather data for Dhaka | DECISIONS P31 (Anusha's wording) | yes |
| Full black bar (no gaps) | figures/S01_data/common/results.json: missing temperature values 0, missing days in the date range 0 | yes |
| Daily dengue hospital admissions / reported for Dhaka | DECISIONS P31 (worded as dengue hospital admissions reported in Dhaka); daily_data.csv column dengue_cases_dhaka | yes |
| DGHS dengue press releases | DECISIONS P31 (Anusha's wording) | yes |
| 8 days missing; gaps at 11 Jan 2023, 16 Feb 2023, 18–23 Jul 2024 | daily_data.csv (dengue_cases_dhaka empty on exactly these 8 dates); results.json: 1,088 of 1,096 days have values; build_opening.py assert missing == 8 | yes |
| Mosquito counts · none | data/README.md ("There are no mosquito counts"); docs/02 §1; notes/meetings/2026-12-10 §2 | yes |
| 2024: test year | research_steps/config/tracks.yaml (test_year: 2024); content_map row 13 | yes |
| Axis 2022, 2023, 2024 (1 Jan 2022 – 31 Dec 2024) | results.json first day 2022-01-01, last day 2024-12-31, 1,096 days | yes |

## Slide 15 — Step 1: the stochastic temperature model (15_step1_model.html)

| Text / number | Source | True? |
|---|---|---|
| Step 1: the stochastic temperature model (title) | SLIDE_GUIDE slide 15; DECISIONS P34 | yes |
| T(t) = T_m + ε_1 sin(2π/365 (t+φ_1)) + ε_2 sin(4π/365 (t+φ_2)) + X(t) | research_steps/S02_temperature_fit/step_code.py, seasonal_two_waves: T_m + eps_1 sin(Ω(t+φ_1)) + eps_2 sin(2Ω(t+φ_2)), Ω = 2π/365; S02 README §3; S03 code: daily mean = smooth curve + X | yes (sin form, rule D2) |
| dX = −r X dt + σ dW | S04 README §3 ("exact step of dX = −rX dt + σ dW"); S02 fit_two_waves (r = −ln ρ, σ = SD·√(2r/(1−ρ²)), the exact Ornstein–Uhlenbeck discretisation); S03 README §3 | yes; σ is one constant for the whole year (no seasonal spread in the two-waves model) |
| average · 27.1 °C | figures/S02_temperature_fit/two_waves/results.json params_all_years T_m = 27.120848 | yes (3 s.f.) |
| yearly wave · size 4.54 °C | eps_1 = 4.539565 | yes |
| half-year wave · size 2.44 °C | eps_2 = 2.442149 | yes |
| day-to-day randomness | X = T − S(t), S02 fit_two_waves | yes |
| pulled back to the seasonal curve · r = 0.238 per day | r = 0.237626; −rX pulls X to 0, i.e. T to the seasonal curve | yes |
| random kicks · σ = 1.11 °C per √day | sigma = 1.114485 (units °C/√day as in docs/02 §3 for σ_m) | yes |
| Notes: φ_1 = 268 days, φ_2 = 126 days | phi_1 = 268.390321, phi_2 = 125.656785 | yes |
| Notes: half-life ln 2 / r = 2.9 days | derived: 0.6931 / 0.237626 = 2.92 | yes (derived by the doer) |
| Notes: smooth curve peaks on day 130 | figures/S03_temperature_check/two_waves/results.json "peak day of the smooth curve (day 1 = 1 Jan)" = 130 | yes |
| Notes: R² 0.649 (one wave) and 0.836 (two waves) | S03 results.json of both tracks | yes |

## Slide 16 — Step 1: the model covers the real data (16_step1_result.html)

| Text / number | Source | True? |
|---|---|---|
| Step 1: the model covers the real data (title) | S03 result below | yes |
| Chart: black line = real daily mean, 1,096 days | window.D.temp from figures/S01_data/common/daily_data.csv T_mean | yes |
| Chart: gray band = model's 95% band | data key band95 added in build/build_opening.py: S03 step code simulate_daily_mean with the saved S02 params_all_years and the saved S03 settings (manifest.json: band_runs 200, warmup_days 365), seed 1, percentiles 2.5–97.5. The builder asserts that this band's coverage equals results.json coverage_all_by_seed[0] = 94.89%, so it is the same band as figures/S03_temperature_check/two_waves/band.png | yes (not a new simulation; reproduced exactly) |
| Axes: Daily mean temperature (°C); 15–35; Date; 2022, 2023, 2024 | chart layout; data range 14.06–33.78 °C, band 16.2–34.9 °C | yes |
| real daily mean / model's 95% band (legend) | as above | yes |
| 94.4% of real days fall inside the model's 95% band | figures/S03_temperature_check/two_waves/results.json summary "95% band coverage, all days, mean of seeds (%)" = 94.4 (mean of the 20 values in coverage_all_by_seed = 94.4024; bands.csv row 95: 94.4024). Definition: share of the 1,096 days whose real daily mean lies between the 2.5th and 97.5th percentile of 200 runs, averaged over 20 seeds; parameters fitted on all three years | yes |
| 2024 left out of the fit: 86.0% of 2024 days inside | results.json "95% band coverage on 2024, model fitted without it, mean of seeds (%)" = 86.02 | yes |
| Notes: SD over seeds 0.27 | results.json "SD over seeds (%)" = 0.27 | yes |
| Notes: seed 1 has 56 days outside, 17 in January, 25 in March–May | computed by the doer from the reproduced seed-1 band (same as band.png) | yes (derived) |
| Notes: monthly spread 2.07 °C (January), 0.95 °C (November); model 1.53–1.57 °C | figures/S03_temperature_check/two_waves/monthly.csv | yes |
| Notes: one wave 93.2%, band width 9.37 °C vs 6.20 °C | S03 results.json one_wave 93.16, 9.367; two_waves 6.199 | yes |

## Slide 17 — Step 2: MINN for the temperature model (17_step2_minn.html)

| Text | Source | True? |
|---|---|---|
| Step 2: MINN for the temperature model (title) | DECISIONS P34; SLIDE_GUIDE slide 17 | yes |
| t · time → network → T̂(t) · predicted temperature | notes/meetings/2026-12-07 (network output = the solution); S07 README §3 Part A (inputs: start day, start state, time ahead s — said in the notes) | yes (simplified on the slide; full input in the notes) |
| Loss = model part + data part | notes/meetings/2026-12-07 ("Loss Function (Model + Data)"); DECISIONS P34 | yes |
| (dT̂/dt − f(t, T̂))² · obeys the step 1 model | docs/09 §2 model part; S07 README Part A (dy/ds − (a + k y))² | yes |
| (T̂(t_i) − T_i)² · close to the real daily mean | docs/09 §2 data part; S07 README Part A | yes |
| Moment version: mean and spread, as in SPINODE | DECISIONS P34; notes/meetings/2026-12-10 §3; references/LearyMesbah_SPINODE_arXiv2022.pdf (abstract: moments of the stochastic states, matched to moments estimated from data) | yes |
| m(t) mean · v(t) spread | docs/11 §1 (network outputs mean and variance); S07 README Part B | yes |
| many random runs of the step 1 model | docs/11 §2 method 2; S07 README Part B method 2 (64 random paths per start day) | yes |
| (m − mean of runs)² + (v − variance of runs)² | docs/11 §2 method 2 loss; S07 README Part B (variance term scaled by σ² in the code, said nowhere on the slide) | yes |
| Gray random paths | a sketch only (no data, said in the notes) | – |

## Slide 18 — Step 3: the stochastic mosquito model (18_step3_mosquito.html)

| Text | Source | True? |
|---|---|---|
| Step 3: the stochastic mosquito model (title) | DECISIONS P34 | yes |
| eggs laid · λ1 = kδ(T)(1 − A/C)M | docs/04 §1; S04 README §3 (code uses max(1 − A/C, 0)) | yes |
| aquatic → adult · λ2 = θ(T)A | docs/04 §1 | yes |
| aquatic deaths · λ3 = μ_a(T)A | docs/04 §1 | yes |
| adult deaths · λ4 = μ_m(T)M | docs/04 §1 | yes |
| dA = (λ1 − λ2 − λ3)dt + √λ1 dW1 − √λ2 dW2 − √λ3 dW3 | docs/04 §1; S04 README §3 | yes |
| dM = (λ2 − λ4)dt + √λ2 dW2 − √λ4 dW4 | docs/04 §1 (M_s); S04 README §3 (M) | yes |
| average change / random events | dt part = drift; √λ dW = one Wiener process per event (DECISIONS G6; meeting 10 Dec §5) | yes |
| A: eggs, larvae, pupae | docs/04 §1 | yes |
| M: adult females | docs/04 §1 | yes |
| T: temperature from step 1 | S04 README §1, §3 | yes |
| Vaidya and Wang 2021; Allen 2017 (source line) | docs/04 §1 ("Vaidya & Wang 2021", "Allen's method") | yes |
| Notes: k = 0.5, C = 10,000, hourly step, start A = M = C/2 | research_steps/config/tracks.yaml mosquito; DECISIONS G7; S04 README §3 | yes |

## Slide 19 — Step 4: the two models combined (19_step4_combined.html)

| Text | Source | True? |
|---|---|---|
| Step 4: the two models combined (title) | DECISIONS P34 | yes |
| Random temperature · step 1, hour by hour | S04 README §3 (one step = 1 hour; hourly temperature from the step 1 model) | yes |
| Mosquito model · step 3, A and M | S04 README §1 | yes |
| Predicted mosquito population | DECISIONS P34; meeting 10 Dec §2, §7 | yes |
| Smooth temperature · no randomness | S04 README §3 "Smooth run: no randomness anywhere" | yes |
| Same mosquito model → Mosquito population · smooth | S04 README §1 ("compare a smooth run with random runs") | yes |
| difference = effect of the day-to-day randomness | S04 README §1; meeting 10 Dec §7 ("Effect of the randomness") | yes (method only, no number) |
| No mosquito counts for Dhaka: the model predicts the population | data/README.md; meeting 10 Dec §2 ("our model creates the mosquito data: it predicts the mosquito population") | yes |
| Not used: a check against literature ranges | no repo doc supports it | – |

## Slide 20 — Research fields (20_research_fields.html)

| Text | Source | True? |
|---|---|---|
| Research fields (title) | CSRC template section "Problem background (Research fields)"; SLIDE_GUIDE slide 20 | yes |
| Stochastic differential equations · Random temperature and random mosquito events (steps 1, 3) | slides 15 and 18 (S02/S04) | yes |
| Mathematical biology and population dynamics · Temperature-driven mosquito population (steps 3, 4) | S04 README; DECISIONS P34 | yes |
| Scientific machine learning · MINN: a neural network trained by the model (step 2) | notes/meetings/2026-12-07 ("training the machine by forcing the differential equation") | yes |
| Epidemiology · Mosquito-borne disease risk, the long-term aim | meeting 10 Dec §1 (ultimate goal: dengue risk); official title (START_HERE §1) | yes (dengue not named on the slide, by the guide's rule) |

## Other checks
- Old method name: not in any of the nine files. "guessed": not used. Repo folder name "mmnn" not used on the slides.
- Spelling: all unknown words in the slide text are author names, "PINN" and a split of "Šaltytė" (check run 15 Dec with the check_slide_text.py word list; check_slide_text.py itself reads only the opening template).
- Previews: /tmp/doer1220/slide_12.png … slide_20.png (reduced motion) and anim_15_*, anim_16_* (with motion); end states identical to the static screenshots.

# Verifier C (final round): Section 5 Problem background

Date: 18 Dec 2026. Role: verifier (DECISIONS H3), no fixes made.
Scope: `document/proposal.md` lines 145–277 (Section 5.1–5.5), built PDF `document/COMP797_Proposal_Karve.pdf` printed pages 6–12 (PDF pages 10–16), against slides `build/slides_v2/03b, 03c, 03d (notes), 03j1, 03j2, 03k1, 03k2, 03k3, 03l, 03m1` (text and `data-notes`), the code and the saved outputs.

## MUST-FIX

**M1. Table 2 shows a stray, duplicated header row in the PDF (printed page 10, PDF page 14).**
- Evidence: the page opens with a lone ruled header "Parameter | Meaning | Fitted value". Below it come the caption "Table 2. Fitted parameters of the temperature model, 2022–2024." and then the real table, with the same header again. Tables 1 and 3 display correctly.
- Likely cause: the longtable breaks at its very start. `\needspace{6\baselineskip}` (proposal.md line 223) is too small for a table of about 14 lines, so the repeated `\endhead` header prints before the caption.
- Suggested correction: raise the guard to about `\needspace{16\baselineskip}`, or force the page break before the table. Rebuild the PDF and check that page again.

## SHOULD-FIX

**S1. The Lenz et al. (2027) description is not correct for that paper ("trained with the model equations and the data").**
- Sentences: Table 1, "Lenz et al. (2027): a network trained with the model equations and the data". Also the 5.2 paragraph: "Lenz et al. (2027) built the MINN, a neural network trained with the model equations and the data."
- Evidence: `notes/reading/2026-12-13_Lenz2026_MINN_reproduction_number.md` §1 says the loss is the equation part, the start part and the boundary part only. It also quotes the paper: "No data was used for the research described in the article" (p. 15). Slide 03j1 has the same wording, so this is a match with the slides but a factual error.
- Suggested correction (for Anusha to decide, since the slide said it): "a neural network trained so that its output satisfies the model equations".

**S2. Lenz drawback is ambiguous, and one reading is false ("Not yet used for random temperature or mosquito models").**
- Evidence: the same reading note, §2, says Lenz et al. already apply the MINN to vector-borne (dengue) models. Those models use the Vaidya–Wang aquatic equation and the same rates δ, θ, μ_a, μ_m, without randomness. The paper names "incorporating stochasticity" as future work. So the statement is true only if "random" covers both nouns.
- Suggested correction, in the table and the paragraph: "Not yet used for random models, such as random temperature or random mosquito models". The shorter option is "Not yet used for random (stochastic) models".

**S3. Repeated content in 5.1 (rules E1 and E3), and the second 5.1 paragraph has no 5.1 slide behind it.**
- "Laboratory studies have also shown that daily temperature swings change mosquito survival and development even when the mean temperature is the same (Carrington et al., 2013)." This is the same fact as Section 4.1 (line 125: "…daily temperature swings change the survival and development of *Aedes aegypti* even when the mean temperature is the same (Lambrechts…; Carrington…)") and Section 1.3 (line 44). On the slides it is on the Justification slide 03h only.
- "In Dhaka, statistical studies have linked weather to dengue cases (Sharmin et al., 2015; Islam et al., 2021), but, as Section 2.1 explains, they leave out the mosquito life cycle." This repeats Section 2.1. On the slides it is on 03f (Problem statement) only.
- "What is not yet known is how the random variation of a real city's temperature changes its mosquito population." This repeats the gap in 1.4 (last sentence) and 2.1/2.2. On the slides it is on 03f ("We found no study…").
- "…models predict that dengue spreads between about 18 °C and 34 °C…" The 18–34 °C range is already in Section 1.4 (line 48). Only 26–29 °C is new here.
- Suggested correction: delete the second paragraph of 5.1, or cut it to one pointer sentence. In the Mordecai sentence, keep only "fastest between 26 °C and 29 °C" with a back-reference to Section 1.4 for the range.

**S4. 5.1 conflicts with Section 1.3 on egg laying (outside my section, but the two contradict each other).**
- 5.1 says "egg laying rises with warmth and levels off above 30 °C". That is correct: δ(T) in `research_steps/plugins/mosquito/vaidya_wang_allen.py` is a Hill function that only increases.
- Section 1.3 (line 44) says "Egg laying and development are fastest, and mortality is lowest, at intermediate temperatures". For egg laying, that is wrong under the model's rates.
- Suggested correction, in 1.3: "Development is fastest, and mortality is lowest, at intermediate temperatures; egg laying rises with warmth and levels off." Pass this to the verifier of Section 1.

**S5. Tense (rule B2), 5.3.**
- Sentence: "These data are used in step 1 and will be used in steps 2 to 4."
- Step 1 is reported work, so it should be in the past tense.
- Suggested correction: "These data were used in step 1 and will be used in steps 2 to 4."

**S6. 188,187 appears twice (rule E1).**
- It is in 5.3 ("…give a total of 188,187 cases") and in Section 1.2 (line 40: "record 188,187 dengue hospital cases…"). On the slides it is said once (03d notes), and 03j2 notes give it as "Total 188,187".
- Suggested correction: keep the number in one place. 5.3 is the natural home, next to the 8 missing days. In 1.2, say "more than 188,000" or point to Section 5.3.

## MINOR

- **m1.** 5.1: "the virus grows inside the mosquito for 8–12 days at 25–28 °C". WHO (21 Aug 2025) says "The EIP takes **about** 8–12 days when the ambient temperature is 25–28°C." Suggest "for about 8–12 days".
- **m2.** 5.1 leaves out the last step of slide 03b ("The newly infected person starts the cycle again"). This is optional: the cycle is implied.
- **m3.** 5.4.1: "Without the random terms, and with the amplitudes at their averages, the model reduces to the smooth profile … which has the form of the temperature curve of Vaidya and Wang (2022)." This is not on the slides. The 03k1 notes only say "extending Vaidya and Wang (2022)". The sentence is mathematically correct: with A = ε̄_m sin θ_m, the drift of Eq. (3) gives dA/dt = ω_m ε̄_m cos θ_m. Under the "exactly as presented" rule it could be cut; it explains the equations, so keeping it is defensible.
- **m4.** 5.4.4: "…are within 0.5 °C of the observed values". This is not said on slide 18, which lists the numbers only. It is correct: the differences are 0.02, 0.27, 0.41 and 0.07 °C.
- **m5.** Table 1, row "Random temperature". The "How this work will overcome it" cell ("Fit the model to the daily data of Dhaka") does not answer the second half of the drawback ("never … linked to mosquitoes"). The paragraph below does ("will use it to drive the mosquito model"). This matches the slide, so it is optional. A possible fix: "Fit it to Dhaka's daily data and use it to drive the mosquito model".
- **m6.** Table 1 / 5.2: "Made for finance and weather (applications)". This is accurate but vague. Both papers model temperature for pricing weather derivatives. Benth and Šaltytė-Benth (2005) fitted Norwegian data, and Alaton et al. (2002) fitted Stockholm data. "Made for pricing weather derivatives" would be more precise. It matches the slide as written.
- **m7.** Figure 3: the bottom-panel y-axis ticks read "8000, 6000…", with no thousands comma (rule D5). No panel has an x-axis title ("Date"); the month/year ticks make the axis clear. The caption range says "to 31 December 2024", but the weekly bars stop at 27 December 2024, because the last 4 days do not make a full 7-day block (`build_opening.py` docstring). The top panel also shows the daily range band (it has a legend), but the caption says only "Daily temperature". This is acceptable.
- **m8.** 5.3: "proportional to the predicted number of adult female mosquitoes". The 03j2 notes say "proportional to the mosquito population". The meaning is the same and it matches Section 2.4 (line 82), so it is consistent. No change needed.
- **m9.** 5.1: "development … is fastest near 33 °C". The exact maximum of θ(T) is at 33.49 °C, so "near 33 °C" is acceptable (the slide says the same). "Near 33.5 °C" would be more exact if desired.

## Confirmed correct

**Eq. (3).**
- dε_m = r_m(ε̄_m − ε_m)dt and dθ_m = ω_m dt.
- Product rule: dA = sin θ_m dε_m + ε_m cos θ_m ω_m dt = [r_m ε̄_m sin θ_m − r_m A + ω_m A cos θ_m / sin θ_m] dt, using ε_m = A / sin θ_m. Then add σ_m dW_m.
- This matches the document, slide 03k1 (`data-tex`) and the code (`one_wave.py`, `simulate_daily_mean`, `_hourly_seasonal_step`, `torch_y1_step`).

**Eq. (2) and Eq. (4).**
- They match slide 03k1: θ_m = (2π/365)(t + φ_m) and θ_d = 2π(t + φ_d).
- They match `base.py` (`hourly_T`, `hourly_step`): the ε_d mean reversion is stepped hourly, and W_d is drawn separately from W_m.
- φ_d = 0.625 day puts the peak at sin = 1 when t mod 1 = 0.625, which is 3 p.m. Correct.
- The zeros of sin θ_m with φ_m = 268.4 fall at t ≈ 96.6 (about 7 April) and t ≈ 279.1 (about 6–7 October). So "early April and early October" is correct.

**Eq. (5).**
- It matches `fit_one_wave` exactly: Y = ΔA − ω A cos/sin and X = ε̄ sin − A, with no intercept. r = ΣXY/ΣX², and σ = SD(Y − rX) with ddof = 1.
- Pairs are kept where |sin θ_m(t_i)| > 0.1.
- A_i = T_i − T_m.
- The day–night regression is the same type (`fit_day_night`).

**Eq. (6).**
- Standard Euler–Maruyama. It matches the code: A + f·dt + σ·√dt·N(0,1).
- Settings: daily step `temperature_dt_days` = 1, `warmup_days` = 365, `sin_limit` = 0.1, clamped as sign·max(|sin|, 0.1). Source: the S03 manifest.

**Table 2, against `figures/S02_temperature_fit/one_wave/results.json`, all correct after rounding.**
- T_m = 27.1147
- ε̄_m = 4.5420
- φ_m = 268.395
- r_m = 0.11136
- σ_m = 1.0374
- ε̄_d = 3.8590
- r_d = 0.27770
- σ_d = 0.88400
- φ_d = 0.625

**Fit details, re-run from `figures/S01_data/common/daily_data.csv`.**
- I re-ran the fit with `OneWave().fit_one_wave` and got identical values.
- Yearly amplitudes: 4.313, 4.258 and 5.055, which round to 4.31, 4.26 and 5.06.
- 1,026 of 1,095 pairs were used.
- `eps_d_obs` = (T_max − T_min)/2, with mean 3.859.

**Data (5.3).**
- 1,096 rows, from 2022-01-01 to 2024-12-31.
- No missing T_mean, T_max or T_min.
- Missing dengue days are exactly 2023-01-11, 2023-02-16 and 2024-07-18 to 2024-07-23 (8 days).
- The sum is 188,187 (column `dengue_cases_dhaka`).

**Validation (5.4.4), against the S03 results.**
- 93.16% mean of 20 seeds, rounded to 93.2%. SD 0.34 (ddof = 1).
- 200 runs per band. Band = 2.5th–97.5th percentiles.
- Figure 4 uses seed 1, the same band as `build_opening.py` (which asserts it equals S03 seed 1).

**Table 3, against `build_opening.py` asserts.**
- Mean: 27.11 vs 27.09
- Maximum: 31.28 vs 31.01
- Minimum: 23.56 vs 23.15
- Half range: 3.86 vs 3.93
- Method: the mean of 200 runs (seed 1), with the daily path plus the hourly ε_d. The text "day–night component computed every hour" is accurate.

**Stage optima (5.1), recomputed from `plugins/mosquito/vaidya_wang_allen.py`.**
- Development: θ max at 33.49 °C.
- Aquatic survival: μ_a min at 17.43 °C.
- Adult survival: μ_m min at 24.46 °C.
- Egg laying: δ is an increasing Hill function (half-maximum 22.55 °C). It is at 88% of its maximum at 30 °C and 92% at 32 °C, so "levels off above 30 °C" holds.

**Literature.**
- WHO fact sheet (21 Aug 2025): "The EIP takes about 8–12 days when the ambient temperature is 25–28°C". Confirmed.
- Mordecai et al. (2017) abstract: "transmission occurs between 18-34°C with maximal transmission occurring in a range from 26-29°C". Confirmed.
- Benth and Šaltytė-Benth (2005): a mean-reverting Ornstein–Uhlenbeck process with a seasonal mean, for weather derivatives, fitted to Norwegian data. Confirmed.
- Alaton et al. (2002): "On modelling and pricing weather derivatives", a seasonal mean-reverting model. This is consistent with the description.
- Vaidya and Wang (2022): a deterministic, smooth seasonal plus diurnal sine temperature. Consistent.

**Same as the slides.**
- 5.1 matches 03b/03c text and notes (apart from S3 and m1–m2).
- Table 1 and the 5.2 paragraphs match 03j1 text and notes, including Allen (2017), SPINODE (O'Leary et al., 2022) and the closing sentence.
- 5.3 matches 03j2 and the 03d notes (no simple linear link; nonlinear model with life cycle, delays and randomness).
- 5.4.1–5.4.4 match 03k1, 03k2, 03k3 (one possible weather history; same seasons, different swings), 03l (band; limit: wide, bulges) and 03m1.
- Research fields is kept as agreed (template requirement).

**Rendering (printed pages 6–12).**
- Eqs. (2)–(6) typeset correctly and are numbered.
- Tables 1 and 3 display correctly.
- Figures 3, 4 and 5 are legible, with y-axis titles and units.
- The only display fault is M1.

**Words.**
- No "BSDE".
- No "guessed".
- US spelling throughout ("modeled", "behavior").
- No filler words.
- "I" is used for Anusha's own fitting and simulation, and "we" for the model choice (rule B3).

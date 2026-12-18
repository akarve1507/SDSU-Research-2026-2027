# 116 Final check, Verifier B: Sections 2, 3 and 4 of the written proposal (18 Dec 2026)

Scope: `document/proposal.md` lines 56–139 (Section 2 Problem statement and proposed solution with Figure 1; Section 3 Objectives; Section 4 Justification and importance with Eq. (1) and Figure 2), built PDF `document/COMP797_Proposal_Karve.pdf` printed pages 2–6 (PDF pages 6–10), compared with slides 8–11 (`build/slides_v2/03f_problem.html`, `03g_objectives.html`, `03h_justification.html`, `03i_importance.html`, visible text and `data-notes`), `06_time_budget.html`, `document/build/make_figures.py`, `docs/04_mosquito_model.md`, `docs/02_parameter_estimation_and_simulation.md`, `research_steps/plugins/mosquito/vaidya_wang_allen.py`, `research_steps/README.md`, `prof_review_tracker.md`, and the cited papers online. Rules: `notes/proposal/PROPOSAL_RULES.md`. No file other than this report was changed.

## Result

No MUST-FIX problem. Every number in Sections 2–4 is correct, Figures 1 and 2 match slides 8 and 10, and the literature descriptions match the papers. There are 4 SHOULD-FIX items (wording differs from the slides; content repeated across sections) and 7 MINOR items.

## MUST-FIX

None.

## SHOULD-FIX

**S1. The research question is worded differently from slide 8.**
- Document (2.3): "How does random variation in temperature, across seasons and from day to day, change the predicted mosquito population and dengue risk in Dhaka?"
- Slide 8 (red box): "How does random variation in temperature, across seasons and from day to day, change the mosquito population in Dhaka?"
- Evidence: the document adds "predicted" and "and dengue risk". The general objective on slide 9 does include "predicted mosquito population and dengue risk", so the document's wording agrees with the objective but not with the slide's question. Anusha's rule says the document should give the information presented on the slides.
- Suggestion: Anusha chooses one of two options. (a) Use the slide wording in 2.3. (b) Keep the document wording and record that it was chosen on purpose to match the general objective. Option (b) is reasonable because the document's version is the more complete one. This is her text, so the choice is hers.

**S2. The problem-statement box states the gap more absolutely than the slide does.**
- Document (2.2 box): "As a result, the effect of this random variation on the mosquito population of Dhaka, and therefore on dengue risk, has not been quantified."
- Slide 8: "We found no study that measures what this random variation does to the mosquito population in Dhaka." The notes say "We found no study…". In the document, 1.4 says "To our knowledge…" and 4.2 says "to our knowledge".
- Evidence: the slide limits the claim to what the literature search found. The box states it as a fact. The box also adds "and therefore on dengue risk", which the slide does not say.
- Suggestion: "As a result, to our knowledge, the effect of this random variation on the mosquito population of Dhaka, and therefore on dengue risk, has not been quantified."

**S3. The 2023 Bangladesh numbers appear twice in the document (rule E1). On the slides they appear only on slide 11.**
- Document 4.2: "in 2023 alone, 321,179 dengue cases were reported in the country and 1,705 people died (Hasan et al., 2025)."
- Document 1.2 (outside my scope, given here for the fix): "The 2023 outbreak was the largest in the country's history, with 321,179 reported cases and 1,705 deaths (Hasan et al., 2025)."
- Evidence: `grep 321,179 build/slides_v2/*.html` finds only `03i_importance.html`. The slide 11 notes add "the worst year on record". Content map rule: one fact, one place.
- Suggestion: keep the numbers in 4.2, as on slide 11, and change the 4.2 sentence to: "The burden of dengue in Bangladesh makes this work important: the 2023 outbreak was the largest on record, with 321,179 reported cases and 1,705 deaths (Hasan et al., 2025)." Then cut the numbers from 1.2, for example: "The 2023 outbreak was the largest in the country's history (Hasan et al., 2025)." The Section 1 verifier and the supervisor should coordinate this change.

**S4. The laboratory-studies sentence in 4.1 is almost the same as a sentence in 5.1 (rules E1, E5).**
- Document 4.1: "Laboratory studies show the same behavior: daily temperature swings change the survival and development of *Aedes aegypti* even when the mean temperature is the same (Lambrechts et al., 2011; Carrington et al., 2013)."
- Document 5.1 (outside my scope): "Laboratory studies have also shown that daily temperature swings change mosquito survival and development even when the mean temperature is the same (Carrington et al., 2013)." The last sentence of 1.3 makes the same point a third time.
- Evidence: the sentence in 4.1 matches slide 10 ("Lab studies show that daily swings change mosquito survival and development, even when the mean temperature is the same"), so 4.1 is the place where this fact belongs.
- Suggestion: keep 4.1. Remove the sentence from 5.1, or change it to point back: "…as Section 4.1 notes (Carrington et al., 2013)". The Section 5 verifier should take this into account.

## MINOR

**M1. Section 2.4 contains text that is not on slide 8.** These sentences do not contradict the slides. Anusha wrote this section, so they are reported for information only:
- "Further runs will switch the temperature randomness and the randomness of life events on and off in turn, to separate their effects." The repository supports this (S05_noise_split; the `random_T`, `random_dn` and `random_mosq` flags in `vaidya_wang_allen.py`), but no slide says it.
- The Dengue risk limitation: "This leaves out the effect of temperature on transmission at each bite and on virus development inside the mosquito…" This is correct and fits rule C4, but it is not on the slides.
- The smooth-curve comparison paragraph. It agrees with the slide 9 notes ("by comparing with a smooth temperature curve") and with the S04 smooth run, which has no randomness anywhere and uses the mean day–night wave, as `vaidya_wang_smooth` shows. So the claim that "the same model, without any randomness, is driven by the smooth seasonal and day–night curve" is correct.

**M2. The order in which the MINN is trained is written three times**: 1.5, 2.4 (MINN bullet) and 3.2 item 2 ("It will learn the temperature model first and, in step 4, the mosquito model…"). The plan is consistent with the time-budget slide (step 2 "MINN for temperature", step 4 "Final results"). However, `prof_review_tracker.md` Q-a / row 7 still says "MINN order to confirm" with the professor. Suggestion: keep it in one place, preferably the objective, and close Q-a once the professor confirms.

**M3. Something from slide 8 is missing.** The slide 8 notes say the MINN is trained "so that any weather input gives the mosquito population". The document's version is "fast predictions" in 4.2. Optionally add "for any temperature input" to the MINN bullet in 2.4.

**M4. Eq. (1) leaves out its range of validity.** The repository uses θ(T) only for a₁θ ≤ T ≤ a₂θ and ε_θ outside that range (`docs/04` §1; `theta()` in the plugin). Suggestion: after the constants, add "for 11.386 ≤ T ≤ 40.1461 °C". Also note that slide 10 does not show the equation at all; the equation and its constants are extra detail in the document only. This is acceptable because the assignment brief includes Eq. (1).

**M5. Grammar.** In 3.2, "The work is organized in four steps" → "The work is organized into four steps".

**M6. Layout.** PDF page 8 (printed page 4) is about one third empty at the bottom, because Section 4 starts on a new page. If a tighter layout is wanted, lower `\needspace{8\baselineskip}` before Section 4 or remove it.

**M7. Figure 2 legend font.** The legend is 6.8 pt, which is small next to the 8–9 pt axis labels. It is still readable when printed. Optionally increase it to 7.5–8 pt.

Not a document problem, noted for the record: the slide 9 notes say the MINN loss compares the moments "of the model with those of the data". The tracker (R-D3, Q3) and the document say the moments are matched to runs of our own model, not to the real data. The document is correct here.

## Confirmed

**Numbers**
- Eq. (1) recomputed with the constants in `docs/04_mosquito_model.md` §1, which are the same as `theta()` in `research_steps/plugins/mosquito/vaidya_wang_allen.py` (a₀θ = 8.044e-5, a₁θ = 11.386, a₂θ = 40.1461, ε_θ = 1e-6):
  - θ(27.11) = 0.12381
  - θ(20.11) = 0.06317
  - θ(34.11) = 0.15319
  - mean of the two = 0.10818
  - reduction = 12.6%, so "about 13%" is correct, and the rounded values 0.124 / 0.063 / 0.153 / 0.108 are correct.
- 27.11 °C is the observed 2022–2024 mean of the daily mean (`docs/02` lines 55 and 63). The one_wave T_m is 27.1147 (`figures/S02_temperature_fit/one_wave/results.json`).
- The slide 10 values (27.1, 20, 34 °C; 0.124 and 0.108) are the same point rounded. The slide script uses m = 27.11 and ±7.

**Figures**
- Figure 1 (`make_figures.py`) has the same five boxes, titles and sub-labels as slide 8, in the same order: Stochastic temperature / Seasonal and day-to-day; Stochastic mosquito / Temperature plus random life events; MINN / Learns both models; Mosquito population / Predicted mean and spread; Dengue risk / Proportional to mosquito numbers. The last two boxes are red output boxes and the last arrow is red, as on the slide.
- Figure 2 uses the same function, the same points (27.11 and 27.11 ± 7), the same axes (12–40 °C, 0–0.16 per day, ticks 15–40 and 0–0.15) and the same axis labels as slide 10. It has the same dashed line, red chord and marker for the gap. The script includes asserts on 0.124, 0.063, 0.153 and 0.108.
- The rendered pages show both figures cleanly. Both axes are labelled with units, and nothing overlaps.

**Literature**
- Sharmin et al. (2015), PMC4498835: monthly Dhaka dengue counts, daily maximum, minimum and mean temperature records, and "High mean temperature with low fluctuation increases dengue incidence one month later". The document's description is correct.
- Islam et al. (2021), Atmosphere 12(7):905: relates temperature, relative humidity and rainfall to the Container and Breteau indices and to dengue cases. The document's description is correct.
- Hasan et al. (2025), PMC11704938: "During 2023 … a total of 321,179 dengue cases were reported, resulting in 1,705 deaths". The paper calls it the largest and deadliest outbreak; volume 153, e3. Correct.
- Lambrechts et al. (2011): under a larger daily temperature range around the same mean, mosquitoes survived less and were less often infected. Carrington et al. (2013): fluctuations change immature survival, development time and fecundity. Taken together, the 4.1 sentence ("survival and development … even when the mean temperature is the same") is correct.
- Lenz et al. (2027): J. Comput. Appl. Math. 493 (2027) 118135, as in the reading note. The year 2027 is the volume year. MINN is a deterministic network informed by the model's equations. The document correctly gives moment matching to O'Leary et al. (2022, SPINODE), which matches moments of stochastic models, and not to Lenz.

**Plan and slides**
- The objectives in 3.1 and 3.2 match slide 9: the general objective text is word for word the same, and steps 1–4 plus "if time allows" step 5 have the same meaning.
- The objectives match the time-budget slide: step 1 completed in Fall 2026; steps 2 MINN, 3 Mosquito model and 4 Final results planned for Spring; step 5 if time allows.
- The objectives match the repository step boxes: S02/S03 for the temperature model, S07/S08 for the MINN, S04 for the mosquito model, S04/S05 for the final comparison, and S09/S10 for the dengue model.
- "Its results are presented in Section 5.4": the PDF numbering is correct (5.4 = Preliminary results).
- "Sections 1.3 and 1.4" in 2.1 point to the right subsections.
- All four rates of the mosquito model depend on temperature (δ, θ, μ_a, μ_m), so "Every rate in the model depends on temperature" is correct.
- The temperature model has random terms in both the seasonal part and the day–night part (`random_T`, `random_dn`), as 2.4 says.

**Slides 10 and 11**
- Every point on slide 10 and in its notes is in 4.1: the question, curves versus straight lines, the rate at the average, the average rate under swings, "they are not the same", "here the swings lower the average rate", the laboratory studies, the bias, and "the range of likely mosquito numbers". The notes' "If asked" ±3.9 °C line is not needed in the document.
- Every point on slide 11 is in 4.2: the banner numbers, Public health, A new link (hedged with "to our knowledge", as in the notes), Methods, Other cities ("once a temperature model has been fitted for each of them", as in the notes), and the closing line.

**Rules**
- No "BSDE" and no "guessed".
- US spelling throughout (analyzed, organized, behavior).
- No filler words (rule D4).
- Tense: the plan is in the future tense, the literature in the past tense, and step 1 is described as done (B1, B2). "We" is used only for the plan and for joint statements (B3). Step 5 is conditional (B4).
- Objectives give no reasons (rule E3), and Justification describes no methods beyond the illustration.

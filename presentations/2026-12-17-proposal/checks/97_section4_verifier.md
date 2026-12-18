# Verifier report: proposal Section 4 vs slides 10–11 (2026-12-17)

Checked: `document/proposal.md` Section 4, `COMP797_Proposal_Karve.pdf` (identical to `proposal.pdf`), PDF page 9 (printed page 5), slides `build/slides_v2/03h_justification.html` and `03i_importance.html` (text, data-notes, plot script), previous version `document/archive/v8_before_final_2026-12-17/proposal_before_sec4_slide_match.md`, `docs/04_mosquito_model.md`, `docs/02_parameter_estimation_and_simulation.md`, `figures/S02_temperature_fit/one_wave/results.json`.

## MUST-FIX

None.

## MINOR

1. **"20.11 °C" splits across a line in the PDF** (page 9, 4.1, line 2 after Eq. 1): "20.11" ends one line and "°C" starts the next. Use a non-breaking space between number and unit (e.g. `20.11\ °C` or `~°C` in the LaTeX build) for all temperatures in this paragraph.
2. **Eq. (1) has no stated domain.** `docs/04_mosquito_model.md` line 13 defines θ(T) only for a1θ ≤ T ≤ a2θ (the slide script also sets θ = εθ outside it). As written, Eq. (1) is negative below 11.386 °C and undefined above 40.1461 °C. Suggest adding ", for 11.386 ≤ T ≤ 40.1461 °C" or similar. Not on the slide, so optional under the "exact slide content" rule; the values used (20.11–34.11 °C) are inside the range, so the numbers are correct.
3. **Overgeneral wording, 4.1 sentence 2:** "so the rate at the average temperature is not the same as the average rate" reads as always true. Suggest "is in general not the same". The slide says "They are not the same" only about the example.
4. **4.2 Public health:** "could help the city of Dhaka plan" adds an actor (city government) that the slide does not name ("could help plan mosquito control in Dhaka"). Suggest "could help plan mosquito control in Dhaka before dengue cases rise."
5. **4.2 closing sentence:** "The project is therefore a first step". The slide says "It is the first step". "Therefore" claims that the four points prove this, which they do not. Suggest "The project is a first step toward predicting dengue risk in Dhaka." ("a" is the safer word for a written document. "the" matches the slide exactly. Anusha decides.)
6. **Slide-side, not document:** the slide 11 notes credit the 321,179 / 1,705 banner to "DGHS Bangladesh", but the document (Sections 1.2 and 4.2) and `checks/sources_document.md` cite Hasan et al. (2025). Consider changing the notes to "(Hasan et al. 2025, from DGHS data)" so the spoken source matches the written one. Not a document error.

## Checks

### (1) Content match
- **Section 4 content that is not on the slides:** Eq. (1) and its constants come from the slide's plotted function (script: a0 = 8.044e-5, a1 = 11.386, a2 = 40.1461, ε = 1e-6). These match `docs/04_mosquito_model.md`. The 0.124 / 0.063 / 0.153 / 0.108 / 13% values come from the slide notes and plot. "Not a result for Dhaka" comes from the notes ("illustration, not a Dhaka result"). "*Aedes aegypti*" is a correct specific form of the slide's "mosquito", and both cited studies used *Ae. aegypti*. "Once a temperature model has been fitted for each of them" comes from the notes ("another city would need its own temperature fit"). "The project contributes in four ways" is a linking sentence only. No new claims were found beyond minor items 4 and 5.
- **Removed content from the previous version:** Jensen's inequality, "similar errors for egg laying and mortality", the Liu-Helmersson DTR claim, early-warning system, weather-derivative pricing and "MINN applied so far to deterministic models" are all gone, as required.
- **Slide content missing from Section 4:** none. Every slide-10 item is present: the question, the curves answer, the rate at the average, the swing example, "not the same", the swings lowering the rate, lab studies, bias, and the range of likely numbers. Every slide-11 item is present: the banner, the four points and the close. The slide-10 "If asked" note (±3.9 °C, 0.1195 vs 0.1238) is backup material and is correctly left out.

### (2) Numbers (recomputed with the Eq. (1) constants)
| T (°C) | θ(T) per day |
|---|---|
| 27.11 | 0.12381 → 0.124 ✓ |
| 20.11 | 0.06317 → 0.063 ✓ |
| 34.11 | 0.15319 → 0.153 ✓ |
| average of 20.11 and 34.11 | 0.10818 → 0.108 ✓; 1 − 0.10818/0.12381 = 12.6% → "about 13%" ✓ |

- 27.11 °C = T_m 27.114659 (`results.json`; `docs/02` "Mean of daily mean 27.11 °C") ✓. The plot uses m ± 7 = 20.11 / 34.11 ✓.
- Slide rounding: "27.1 °C", "20 °C", "34 °C" are 27.11, 20.11 and 34.11 rounded. Using the rounded values gives the same results: θ(20) = 0.0622 and θ(34) = 0.1533 average to 0.108, which is 12.9% below θ(27.1) = 0.1237, so still "about 13%". Consistent ✓.
- 321,179 cases and 1,705 deaths (Hasan et al., 2025) are identical to Section 1.2 (line 40) and to the reference entry (Epidemiology and Infection 153, e3) ✓.

### (3) Claims
- "A link that, to our knowledge, has not been made in earlier work" matches the notes ("in my literature search I found no study"). The slide's unhedged wording is "a link not made in earlier work", so the document's hedge is the safer and correct form ✓. This agrees with Section 1.4 ("To our knowledge … has not been quantified for Dhaka") and with Table 1 ✓.
- "In this case, the temperature swings lower the average rate" is correct, because θ is concave over 20–34 °C in this example ✓.
- Lambrechts et al. (2011) and Carrington et al. (2013) support "daily temperature swings change the survival and development … even when the mean is the same" ✓.
- The future tense is used for planned work ("will drive", "will give", "will need", "will show") ✓.

### (4) Grammar, spelling, formality
Grammar is correct, US spelling is used ("behavior"), the register is formal, and no internal jargon or "BSDE" appears. The only wording points are minor items 3–5.

### (5) Liu-Helmersson et al. (2014)
It is no longer cited in Section 4 but is still cited in Section 5.1 (proposal.md line 147, PDF page 10). It is therefore correct that it stays in the reference list ✓.

### (6) PDF layout (pdftoppm, pages 9–10)
Section 4 fits on one page (printed page 5). Eq. (1) is centered and numbered (1). The bold run-in headings render correctly. The citations are in author-year style. Section 5 starts on a new page. There are no overflows, widows or stray text, and no captions, notes or remarks were added. The only issue is the °C line split (minor item 1).

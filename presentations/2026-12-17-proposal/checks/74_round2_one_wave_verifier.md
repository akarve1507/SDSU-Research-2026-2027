# 74 Round 2 verifier: one_wave proposal document and slides 15–17 (15 Dec 2026)

Verifier (fresh context). Nothing was fixed. "l." = line of `document/proposal.md`. Screenshots: `/tmp/v74/slide_15.png`, `slide_16.png`, `slide_17.png` (rebuilt with `preview_slides.py`; this also rewrote `sample/opening.html`). PDF: all 8 pages viewed at 80 dpi (`/tmp/v74pdf`).

## What was checked and is correct

- **Step 1 equations (l.57–79)** match docs/01 Eqs 1, 2, 4 and docs/02 Eqs 9–12: sin/cos form (no cot); θ_m = 2π/365 (t+φ_m), θ_d = 2π(t+φ_d); signs of all dA terms; Y_i, X_i, r_m = ΣXY/ΣX², σ_m = SD(Y − r_m X), with Δt = 1 day; |sin θ_m| < 0.1 left out in the fit, ≥ 0.1 clip in the simulation (same as S02 `fit_one_wave` and S03 `simulate_daily_mean`).
- **Values** (table l.81–91, slide 15): 27.11, 4.54, 268.4, 0.111, 1.04, 3.86, 0.278, 0.884, 0.625; yearly sizes 4.31/4.26/5.06; 1,026 of 1,095 pairs. All match `figures/S02_temperature_fit/one_wave/results.json` `params_all_years`. φ_m comes from the all-years fit (S02 step_code l.24–26), as l.73 says.
- **Result**: 93.2% (93.16), SD 0.34, 20 seeds, 200 paths, warm-up year, 1-day step: match S03 one_wave results.json and tracks.yaml. Same number in the Abstract, l.93, slide 16 and its notes. Seed 1 = 94.07 (notes "94.1%") is correct.
- **Slide 16 band**: the built deck's `band95` gives 94.07% coverage with the drawn (rounded) temperatures, the same as `coverage_all_by_seed[0]`. So it is the S03 one_wave seed-1 band. The builder assert passes. The band spans 16.9–37.15 °C and the data spans 14.06–33.78 °C. Both fit inside the 12–40 axis. The axis labels, legend and year labels are correct.
- **Removed**: no "BSDE", "guessed", "measure", "two waves", 94.4, 86.0, 87.76, 0.27, 2.44, 0.238 or 1.11 in proposal.md, the PDF text, the docx, or slides 15–17.
- **References**: spot-checked again on Crossref today. All match the document: Lenz et al. (JCAM 493, 118135, issued 2027-03); Vaidya & Wang (DCDS-B 27(1) 393–420, 2022); Vaidya, Li & Wang (24(1) 321–349, 2019); O'Leary, Paulson & Mesbah (JCP 468, 111466, 2022); Benth & Šaltytė-Benth (AMF 12(1) 53–85, 2005); Raissi et al. (JCP 378, 686–707, 2019); Hasan 2024 and 2025.
- **PDF**: 8 pages. Equations, table, √day units and Gantt marks render correctly. Nothing is cut off, and there are no captions, headers or footers beyond page numbers. Spell check (pyspellchecker) of the document and of slides 15–17 flags names only.
- **Report 71 items now resolved in the document**: 1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 15, 16, 17, 18, 19, 24, 26, 31, 34 (slides 15–16 rewritten). Item 9 is worded neutrally ("First trial versions … exist"). Item 32 (step names) now matches slides 24–26.

## Problems

1. **Development stages, l.153.** "Complete when the data source is cited and the model is checked against the data on all years **and on the test year**." **Problem:** the held-out 2024 check was already run (S03 one_wave, 87.76%, not approved). Here it is written as future work (PROPOSAL_RULES B2 / DECISIONS P30: done work in the past tense). It also clashes with l.53 "The year 2024 will be kept as a test year **in the later steps**", which says step 1 does not use it. **Evidence:** S03 one_wave results.json key "95% band coverage on 2024, model fitted without it"; l.53. **should-fix** (ask Anusha: drop "and on the test year", or keep it on purpose)

2. **Slide 14 notes, line 5, and the "2024: test year" label (14_data.html l.31).** "for the check on the next slide the model is also fitted without 2024 and tested on it." **Problem:** the next slide is now 15, and slide 16 no longer shows a held-out check. The note describes the unapproved held-out check, and the label is left without an explanation. Report 72 item 13 is **still open**. **Evidence:** 14_data.html notes; 16_step1_result.html. **should-fix**

3. **Slide 2 Abstract chart: two-waves curve still drawn.** build_opening.py l.37–38 `data["season"]` reads `two_waves/results.json` (eps_1, phi_1, eps_2, phi_2). opening_template.html l.303 draws that two-wave seasonal curve on the Abstract slide (comment "seasonal 20.2 °C" on 16 Jan 2024). **Problem:** this is two-waves material left in the deck. The proposal is one_wave only. **Evidence:** build_opening.py l.37; opening_template.html l.303–309. **should-fix**

4. **build_opening.py band95 block, l.58.** `assert _res3["summary"]["95% band coverage on 2024, model fitted without it, mean of seeds (%)"] == 87.76`. **Problem:** the unapproved held-out number is not shown anywhere, but the builder still depends on it. **minor**

5. **l.61.** "The seasonal size ε_m and the day–night size ε_d are random and are pulled back to their averages … For the seasonal part this gives dA = […]dt + σ_m dW_m." **Problem:** in docs/01, Eq. 3 has no noise. The noise σ_m dW_m is added to A after the product rule and the substitution ε_m = A/sin θ_m ("add noise σ dW"). If ε_m itself had noise σ dW, the dA noise would be σ sin θ_m dW. So "this gives" overstates the derivation. **Evidence:** docs/01 Eq. 3 and "How 4 and 5 were obtained". **should-fix** (for example: "pulled back to their averages; the product rule, ε_m = A/sin θ_m and an added random term give")

6. **l.67.** "I simulated the day–night part through its size:" **Problem:** the step 1 check (the only result) simulates T_m + A only (l.93; S03). B was simulated only in the mosquito steps, which are not reported. A reader may think B was checked. **minor** (for example: "The day–night part is simulated through its size")

7. **l.55.** "Extending the temperature profile of Vaidya and Wang (2022), the temperature is a mean …" **Problem:** dangling modifier (the temperature does not extend anything). **minor (grammar)**

8. **Step 2, l.97.** "a model part, the squared difference between the network's rate of change and the right-hand side of the model equation". **Problem:** only the drift (the dt part) is used, and dW is not in this loss (S07 README §3 Part A; meeting 10 Dec §3; 72 item 3a). For an SDE, "right-hand side" suggests the random term is included too. Also, "a + ky" uses y without defining it. **should-fix**

9. **Notation clashes (71 item 28, still open).** λ (data weight, l.97) vs λ₁–λ₄ (l.102); k (drift slope, l.97) vs k = 0.5 (l.105); θ_m (angle) vs θ(T) (development rate, l.102). The clash for A now has a note (l.99). **minor**

10. **I / we.** Abstract l.13 "we found no study" and l.23 "Therefore, we found no study" vs l.51 "In my literature search I found no study". The search was Anusha's (sources_document: "search by Anusha, so 'I'"). **minor**

11. **Software methodology, l.122.** "Each result was checked by a separate verifier and a supervisor before it was saved". **Problem:** the verifier and supervisor are AI agents (DECISIONS H3), but a committee reader will take them to be people. H3 also says "before GitHub", not "before saving". **should-fix** (ask Anusha for the wording)

12. **l.93, limit sentence.** "the band is wide, and it bulges near early April and early October". **Problem:** this is true, but the largest misses are not mentioned. Seed-1 coverage is 75.3% in January, 82.2% in April and 83.9% in March (one_wave monthly.csv). The slide 16 notes mention the January cold spells; the document does not. **minor** (C4 "results with their limits")

13. **Time budget and Gantt vs slides 24 and 26 (71 items 29–30, still open).** Document: 15 weeks / 135 h (9 h a week); step 2 is 4 weeks/36 h; "Final report and presentation" is one row of 3 weeks; step 5 is "remaining time"; Gantt months are step 3 = Mar and step 4 = Apr. Slide 24: 17 weeks / 170 h (10 h a week); step 2 is 3/30; report 4/40 and presentation 2/20 are separate rows; step 5 is (2)/(20). Slide 26: step 3 is 23 Feb–15 Mar and step 4 is 16 Mar–5 Apr. **must-fix** (one plan, confirmed by Anusha, in both)

14. **Slide 2 Abstract, opening_template.html l.109 (71 items 22/35, still open).** "We propose to **measure** how much day-to-day randomness …". This breaks the no-"measure" rule and disagrees with the document's "shows with models". **must-fix**

15. **Citation years, document vs slides.** The document uses the Crossref print years: Vaidya & Wang **2022**, Vaidya et al. **2019**, Lenz et al. **2027**. The slides use **2021 / 2018 / 2026**: slides 5, 6, 10, 12, 13, 18, 20, 27, and the **slide 17 notes** ("Lenz et al. 2026 (MINN)"). **should-fix** (one convention everywhere)

16. **Slide 27 vs document references (71 item 33, still open).** Slide 27 still lists Liu-Helmersson et al. 2014, which the document leaves out (not checked). Allen 2017, El Moustaid 2019, Hasan 2025, Islam 2018, Lu 2021, Rahman 2020, Vaidya et al. and Viet Cuong 2024 are cited but missing from slide 27. **should-fix**

17. **DECISIONS.md.** It has no entry for Anusha's 15 Dec decision "proposal uses only the one_wave model" (sources_document cites "Anusha, 15 Dec 00:10"), and P10 still says "two parallel tracks to the end". CLAUDE.md asks for every new decision to be added. **should-fix (process)**

18. **Slide 15 notes.** "eps_m_bar and phi_m from a sine fit on each year". **Problem:** φ_m comes from one fit on all three years. Only ε̄_m is the average of the yearly fits (S02 step_code l.24–26; document l.73). **minor**

19. **Slide 15, line 1.** The slide shows B = ε_d sin θ_d but not A = ε_m(t) sin θ_m(t), so ε_m is never defined on the slide (the label uses ε̄_m). The document shows both (l.58). 72 item 22 is now resolved for φ (θ and φ values are on the slide). **minor**

20. **Slide 15 vs document, rounding.** The slide labels T_m "27.1 °C"; the document table has 27.11. Every other value has the same digits on both (4.54, 0.111, 1.04, 3.86, 0.278, 0.884, 268.4, 0.625). **minor**

21. **Slide 15 layout and typography.** The labels "seasonal part" and "day-night part" touch and read as one phrase (screenshot, row 1). The slide uses a hyphen in "day-night"; the document uses an en dash, "day–night". **minor**

22. **Slide 16 wording vs document.** Slide: "93.2% of real days fall inside the model's 95% band". Document: "the real daily mean temperature was inside the model's 95% band on 93.2% of the days". The phrase "real days" (71 item 39) is unclear, and the two wordings differ. **minor**

23. **Slide 16 layout.** A large empty gap (about 18% of the slide height) separates the x-axis labels and the "93.2%" line (screenshot). **minor**

24. **Slide 17, status of report 72 item 3.** All four parts are **still open**:
    - (a) The slide still shows "t → T̂(t)" and "(dT̂/dt − f(t,T̂))² obeys the step 1 model". The notes now say "without the random kick", but the slide does not. **must-fix** (as in 72)
    - (b) The start part is still missing from both the slide and the notes ("Loss = model part + data part"). **minor**
    - (c) The notes still say "Method only; we will build it in the semester." This contradicts S07 (built and run 13 Dec) and document l.95 "First trial versions of steps 2–4 exist in the repository". **must-fix** (as in 72)
    - (d) The slide says "v(t) spread" but also "variance of runs", and the 1/σ² scaling is not shown. **minor**

25. **Slide 17 vs document step 2 (consistency).** Document: the input is the start day, the state (A, ε_d) and the time ahead s; the output is the state; the loss has three parts (model, start, λ·data); the moment version has two methods (forcing dm/ds, dv/ds, and moment matching). Slide: the input is t, the output is the temperature T̂, the loss has two parts, and only moment matching is shown. **should-fix** (fix together with item 24)

26. **Slide 17 render.** preview_slides.py reports the KaTeX of "(m − mean of runs)² + (v − variance of runs)²" as outside the slide area. In the screenshot it wraps onto two lines, with "+" left hanging at the end of line 1. **minor**

## Counts

- **must-fix: 4** — items 13, 14, 24(a), 24(c). All were found in earlier reports and are still open. No new must-fix was found in the rewritten step 1 text, the values or the 93.2% result.
- **should-fix: 10** — items 1, 2, 3, 5, 8, 11, 15, 16, 17, 25
- **minor: 14** — items 4, 6, 7, 9, 10, 12, 18, 19, 20, 21, 22, 23, 26, plus 24(b) and 24(d), counted together as one item

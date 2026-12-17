# Professor's review of the proposal deck (16 Dec 2026): what he said and what we changed

Source: `notes/meetings/2026-12-16_professor_deck_review.md`. All changes are in the **final deck** (`build/slides_v2/`, `build/deck_template.html`; 24 slides), finalized by Anusha on 16 Dec (DECISIONS P39). Removed slides are kept in `build/slides_draft_archive/`.

Status: ✅ done in the final deck · 🔄 waiting · ❓ open question · ⬜ not started · ✂ made, then removed at Anusha's request

| # | What he said | What we changed | Slide (final number) | Status |
|---|---|---|---|---|
| 1 | Add the committee members to the title slide | "Committee member" blocks: Prof. Barbara A. Bailey (Mathematics and Statistics) and Prof. Parag Katira (Mechanical Engineering), same style as Presented by / Advisor, aligned in two columns | 1 Title | ✅ |
| 2 | Abstract not needed in the talk | Abstract slide removed; the outline is slide 2 | 2 Outline | ✅ |
| 3 | Call the data "cases", not "hospital admissions" | "Hospital cases" on the Dhaka film legend, the total, the weekly strip, the source line, the Data slide, Feasibility and all speaker notes; Importance banner now "dengue cases were reported" | 6, 11, 13, 20 | ✅ |
| 4 | No direct correlation in the film, so a nonlinear mosquito model with randomness is needed | Added to the speaker notes of the Dhaka film | 6 (notes) | ✅ |
| 5 | Research question: seasonal and day-to-day randomness | Already in the deck before the meeting (the professor saw an older draft) | 8 | ✅ |
| 6 | Do not say "combine" the models | "Combined models" replaced everywhere: objective 4, Software step 4 and time budget row 4 are "Final results"; progress strip on slide 14; Background close line "This work will address each drawback within one temperature-driven mosquito model" | 8, 9, 12, 14, 19, 21 | ✅ |
| 7 | Neural network trained by the temperature and mosquito model together | Solution chain: Stochastic temperature → Stochastic mosquito → MINN ("Learns both models") → Mosquito population → Dengue risk. Objective 2: "Build a MINN that learns the temperature and mosquito models by moment matching." | 8, 9, 12 | ✅ ❓ order to confirm |
| 8 | Show dengue risk in the solution (proportional); full dengue model only if time allows | "Dengue risk, proportional to mosquito numbers" box; general objective ends "…mosquito population and dengue risk in Dhaka"; Data slide: dengue data "Used to check the predicted dengue risk" | 8, 9, 13 | ✅ |
| 9 | Objectives: remove "combined model", say what the final results show | Objective 4 "Final results: Predict the mosquito population and dengue risk, and show how much temperature randomness changes them." | 9 | ✅ |
| 10 | Justification and importance are fine | No change in content | 10, 11 | ✅ |
| 11 | Data slide: cases | "Dengue hospital cases", "Daily dengue cases in Dhaka" | 13 | ✅ |
| 12 | Keep the results, add a model-versus-observed graph showing the model is accurate (a graph "we have") | Slide 18 "model versus observed": the complete model (with the day–night part, hourly) against the observed daily range, plus averages over 1,096 days (observed vs model, 200 runs): mean 27.11/27.09, max 31.28/31.01, min 23.56/23.15, day–night size 3.86/3.93 °C. A 2024 test slide was also made, then removed at Anusha's request; the 2024 test stays in the written proposal (Figure 5) | 18 | ✅ |
| 13 | New slide before Software: MINN with moment matching, figure from the reference | Slide "Proposed method: MINN with moments" (adapted from O'Leary, Paulson and Mesbah 2022) was made, then removed from the deck at Anusha's request. The method stays in the written proposal, Section 5.5.1, Eq. (8) | — | ✂ |
| 14 | Feasibility: remove the limited-time risk | Risk 2 removed; heading "Risk and how we will handle it" | 20 | ✅ |
| 15 | Time budget: mention publishing a paper | Last row "Paper, report and presentation"; notes say we plan to publish the work as a paper | 21 | ✅ |
| 16 | Talk is 30 min + 30 min questions | Speaking script rewritten for the final 24-slide deck at about 45 min (Anusha's choice); cut list ready if 30 min is required | script | ✅ |
| 17 | Send him the final deck today or tomorrow | Final deck ready (`sample/deck.pdf`, 24 pages); Anusha to send | — | 🔄 |

## Open questions

- Q-a (row 7): MINN order. The deck and proposal say the MINN learns the temperature model first (step 2); the written proposal adds that it is extended to the temperature-driven mosquito model in step 4. Confirm with the professor.
- Q-b (feasibility): Anusha said "remove the risk and something else". The meeting only asked to remove the limited-time risk.
- Q-c: name of the temperature data provider, for the written proposal's data section and references.

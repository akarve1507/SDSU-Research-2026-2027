# 124 Round 2, Verifier B: Sections 2, 3 and 4 of the written proposal (18 Dec 2026)

Checked: `document/proposal.md` lines 56–143, compared with `document/archive/v8_before_final_2026-12-17/proposal_before_final_4x4_fixes.md` (full diff); built PDF `document/COMP797_Proposal_Karve.pdf` (23 pages), PDF pages 6–11 rendered and inspected; slides `build/slides_v2/03f_problem.html`, `03g_objectives.html`, `03h_justification.html`, `03i_importance.html` (visible text and `data-notes`); round-1 reports 116 and 120; `notes/proposal/PROPOSAL_RULES.md`; `checks/sources_document.md`; `document/build/make_figures.py`, `make_final.sh`. Only this file was written.

## Result

1 MUST-FIX (a layout defect in the PDF at the end of Section 4), 3 SHOULD-FIX, 5 MINOR. All numbers are correct, and the four requested changes are in place.

## MUST-FIX

**M1. A stray Table 1 header row appears at the top of PDF page 11 (printed page 7), above the "5 Problem background" heading, and PDF page 10 (printed page 6, Section 4.2) is about 60% empty.**
- Evidence: in the rendered page 11, the header row "Part | Starting point | Drawback | How this work will overcome it" is printed with its rules before Section 5 starts. It is printed again, correctly, under the Table 1 caption. `pdftotext -f 11 -l 11 -layout` shows the same thing.
- Cause (likely): the longtable for Table 1 interacts with the page break before Section 5. In a test build (in `/tmp`, not in the repo) with the `\needspace{8\baselineskip}` before Section 5 removed, Section 5 starts on page 10 and the stray header goes away. That build has only the normal repeated header on the continuation page.
- Suggestion: remove or lower the `\needspace` before `# Problem background` (proposal.md line 142), or put `\clearpage` there. Then rebuild with `build/make_final.sh` and look at pages 10–11 again. This is outside the Section 2–4 text, but it is visible directly after Section 4.

## SHOULD-FIX

**S1. 2.1, last sentence: "this random variation" has nothing in 2.1 to refer to.**
- 2.1 now ends: "…smooth seasonal and daily sine waves. We found no study that measures what this random variation does to the mosquito population of Dhaka." No earlier sentence in 2.1 mentions random variation. The last mention is in 1.4 ("random departures"), in a different section. Slide 8 is worded the same way, but on the slide the line follows "Mosquito numbers depend on daily temperature".
- Suggestion: "We found no study that measures what the random variation of Dhaka's temperature does to its mosquito population."

**S2. Inspector items that Anusha asked to apply ("apply all inspector fixes") are not yet done.**
- Item 5: the slide 9 (`03g_objectives.html`) notes still say the MINN loss compares moments "of the model with those of the data". The inspector's text: "…of the network with those of many runs of the model…".
- Item 6: Eq. (1) still has no range of validity. Suggested text: after "$\varepsilon_\theta=10^{-6}$", add ", for $a_{1\theta}\le T\le a_{2\theta}$ (outside this range the rate is $\varepsilon_\theta$)". The three temperatures used (20.11, 27.11 and 34.11 °C) are all inside 11.386–40.1461 °C, so no number changes.
- Item 10: 3.2 still says "organized in four steps". Suggested: "organized into four steps".
- Item 11: the Figure 2 legend is still 6.8 pt (`make_figures.py` line 90, `fontsize=6.8`). Suggested: 7.5–8 pt. The page-4 gap (PDF page 8, about 30% empty after 3.2) is still there.
- Items 5–6 and 10–11 were optional in report 120. If Anusha's "all" was meant to include them, they are open. If it was not, record that they were skipped on purpose.

**S3. The gap is still stated in 5.1, which is outside the places allowed for it (2.1/2.2; rule E1).**
- 5.1: "What is not yet known is how the random variation of a real city's temperature changes its mosquito population." This says the same as the last sentence of 2.1 and the 2.2 box. It was already there before this round. It is outside my sections, so I pass it to the Section 5 verifier.
- Suggestion: cut the sentence, or replace it with a pointer back: "Section 2.2 states what is not yet known."

## MINOR

1. 2.1 "Mechanistic mosquito models, in contrast, use…": what the contrast is about is left for the reader to work out. Optional: "Mechanistic mosquito models represent the life cycle, but use a constant or a smooth periodic temperature curve." That makes it parallel to the statistical studies, which "do not represent the mosquito life cycle".
2. The 2.1 sentence on Vaidya and Wang (2022) ("smooth seasonal and daily sine waves") overlaps with Table 1 and the "Mosquito model" paragraph of 5.2 ("temperature is a smooth seasonal and day–night curve"). This overlap already existed when the sentence was in 1.4. Table 1 is required by the template, so this is acceptable. Note it only.
3. 2.1 (last sentence) and the 2.2 box state the gap in two paragraphs in a row. This mirrors slide 8 ("Why it matters" followed by "Problem statement") and is inside the allowed places. Acceptable.
4. 4.2: "in 2023 alone, the worst year on record, 321,179 …" is correct but heavy. Optional: "2023 was the worst year on record: 321,179 dengue cases were reported in the country and 1,705 people died (Hasan et al., 2025)."
5. Cross-reference outside my scope: 1.2 now cites "(Figure 3)" before Figures 1 and 2 appear, so the first figure the text refers to is Figure 3. This is allowed, but unusual. Pass it to the Section 1 verifier.

## Confirmed

**Requested changes**
- 2.1: the last three sentences ("Mechanistic mosquito models, in contrast, … We found no study that measures …") are in place. The gap sentence and the old "To our knowledge …" sentence are gone from 1.4, and 1.4 now ends with the modelling need. The examples (Mordecai 2017 at constant temperatures; Vaidya and Wang 2022 with sine waves) match the slide 8 notes and are no longer in Section 1. The old pointer "Sections 1.3 and 1.4" in 2.1 is gone, so no cross-reference broke.
- 2.2 box: "As a result, to our knowledge, … has not been quantified." This is the exact text from report 120, item 1, and it is grammatical.
- 2.3: the question is word for word slide 8's red box: "How does random variation in temperature, across seasons and from day to day, change the mosquito population in Dhaka?"
- 4.2: "the worst year on record" matches the slide 11 notes and is supported by Hasan et al. (2025) ("largest", "fatal" outbreak; `sources_document.md` line 33).

**Numbers (recomputed with `docs/04` §1 constants)**
- θ(27.11) = 0.12381, θ(20.11) = 0.06317, θ(34.11) = 0.15319, mean = 0.10818, reduction 12.6%. So 0.124 / 0.063 / 0.153 / 0.108 and "about 13%" are correct.
- 4.2: 321,179 cases and 1,705 deaths in 2023 (Hasan et al., 2025, PMC11704938, Epidemiol. Infect. 153, e3), as in the reference list.
- Sharmin et al. (2015) and Islam et al. (2021) are described as in round 1. That text did not change and is still correct.

**No repetition (rule E1)**
- 321,179 and 1,705 appear only in 4.2. The 1.2 sentence was removed completely, Hasan et al. (2024) was also removed from the references, and it is not cited anywhere.
- The laboratory-studies fact (Lambrechts 2011; Carrington 2013) appears only in 4.1. It was removed from 1.3 and 5.1, and both references are still cited (4.1), so the reference list is complete. 1.3 now credits the effect of daily swings on the incubation time to WHO (2025), which the WHO fact sheet says.
- The gap appears in 2.1 and 2.2 only within Sections 1–4. The exceptions are the 4.2 "A new link" contribution (as on slide 11) and 5.1 (S3). The Abstract states it once, which rule E4 allows.

**Consistency**
- 2.3 (slide 8) vs. 3.1 (slide 9): the general objective adds "predicted" and "and dengue risk". This matches the slides as they are. 2.4's last comparison sentence ("the same comparison gives the relative change in dengue risk") links the question to the objective. There is no contradiction.
- 2.4 "We will answer the research question by comparing …" still fits the new question, which is about the mosquito population.
- Cross-references: "Section 5.4" (3.2) = Preliminary results in the PDF; "Figure 1", "Figure 2" and "Eq. (1)" resolve correctly; 5.1's "Sections 1.3 and 1.4 … Section 2.1" point to the right content.

**Slides 8–11 against Sections 2–4**
- Slide 8: what is missing (with the notes' references), why it matters, the problem statement, the research question, the proposed solution and all five boxes are in Section 2 and Figure 1. Figure 1 is unchanged and identical to the slide.
- Slide 9: the general objective is word for word the same; steps 1–4 and the conditional step 5 are in 3.2.
- Slide 10: every visible line and note is in 4.1, with Figure 2 (unchanged).
- Slide 11: the banner, the four contributions and the closing line are in 4.2.

**Rules**
- No "BSDE" and no "guessed" in Sections 2–4.
- US spelling (analyzed, organized, behavior).
- Tense: the plan is in the future tense; the literature and "We found" are in the past tense; step 1 is "has been completed"; step 5 is conditional.
- "We" is used for the joint plan and the literature statements (the same as slide 8). "I" is not used in these sections.
- Rendered PDF pages 6–10: the boxes, Figures 1–2 and Eq. (1) are clean, with no overflow. The only layout defects are M1 and S2 item 11.

# Verifier report 101: Section 5.2 and Table 1 (2026-12-18)

Scope: proposal.md lines 151-169; COMP797_Proposal_Karve.pdf pages 6-7 (physical pages 10-11) and the List of Tables (page iv). Sources: slide 12 (03j1_background.html, with its speaker notes), 07_references.html, and the archived version proposal_before_sec5_2_slide_match.md.

## MUST-FIX
None.

## MINOR
1. Table 1 breaks across pages 6 and 7. Only the "Neural network (MINN)" row is on page 7, under a repeated header. The table is still complete and readable. Keeping it on one page (for example with a `\needspace` before the table) would look cleaner. This is optional.
2. Page 7 has about a third of a page blank after Section 5.3, because Figure 2 floats to the next page. This is a layout issue, not a content issue.
3. The three paragraphs repeat Table 1 almost word for word, with one or two extra details each. This matches the slide (the table) plus its speaker notes (the extra details), so it follows the rule. The repetition is acceptable and does not need to change.

## Checks done
(1) Match to slide 12:
- Opening sentence: matches the notes ("For each part of the plan, the paper we started from, its drawback, and how this work overcomes it").
- Table rows: each matches the slide's text and drawback/overcome boxes. The only differences are the change from "we" to "this work" and full words ("random life events"; "daily data of Dhaka").
- Paragraphs: these match the notes, including "smooth seasonal and day-night curve", "Allen 2017", "in sin/cos form ... use it to drive the mosquito model", and "mean and spread by moment matching, as in SPINODE (O'Leary et al. 2022)".
- Closing sentence: matches the slide footer.
- Nothing on slide 12 is missing, and nothing was added beyond the slide and its notes.

(2) Correct for the project:
- Vaidya and Wang (2022): deterministic, with a seasonal plus diurnal temperature curve. The text says "smooth seasonal and day-night curve" and "without any randomness". Correct.
- The project's temperature model: "written in sine-cosine form". This is consistent with the sin/cos rule.
- MINN: trained by moment matching, as in SPINODE. Correct.
- "Not yet used for random temperature or mosquito models": this refers to the MINN itself, so it is correct.

(3) Citations:
- None of the five removed references is cited anywhere. I found zero hits for Vaidya et al. 2019, El Moustaid, Raissi, Lu et al./DeepXDE, Viet Cuong, and PINN.
- Every in-text citation has an entry in the reference list. This includes DGHS 2022 and WHO 2025.
- Every reference is cited in the text. Gillespie (2000) is still cited in 5.5.2 (line 316), and Allen (2017) is cited in 5.2 and 5.5.2.

(4) Language:
- Grammar is fine.
- US spelling is used throughout ("modelling" appears only inside the titles of references).
- Terms are consistent ("drawback", "overcome").
- The table cells are short phrases, which is acceptable in a table.

(5) Rendered pages 10-11:
- Table 1 is intact: four columns, all text present, no overflow.
- There is no stray header.
- The caption is correct.
- The List of Tables entry reads "Table 1 Earlier approaches, their drawbacks, and how this work will overcome them. ... 6", which matches the caption and the page.
- The Table of Contents entry for 5.2 is on page 6, which is correct.
- COMP797_Proposal_Karve.pdf is identical to proposal.pdf and has 23 pages.

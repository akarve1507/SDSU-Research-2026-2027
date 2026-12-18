# Supervisor report 102: Section 5.2 and Table 1 (2026-12-18)

Decision: APPROVED.

## Verifier findings (report 101)
- Minor 1 (Table 1 splits across pages 6 and 7): real, optional. The \needspace attempt was reverted because it added a stray header. Current state is acceptable: the table starts on printed page 6, and the last row (Neural network (MINN)) sits on page 7 under the standard repeated header. Nothing is lost. Accepted as is.
- Minor 2 (blank space on page 7 after 5.3): real, layout only. Accepted as is.
- Minor 3 (paragraphs repeat the table): real, but this is what the rule asks for (the table = slide 12, the paragraphs = its speaker notes). Accepted as is.
- No must-fix items. I found none either.

## Own checks
1. Slide 12 match (03j1_background.html, visible text and data-notes): the three rows, the drawbacks, the "how we overcome it" items, the note details (smooth seasonal and day-night curve; Allen 2017; MINN with mean and spread by moment matching, as in SPINODE, O'Leary et al. 2022) and the closing line are all present. Nothing from outside the slide and its notes was added. The only changes are "we" to "this work" and turning the text into full sentences.
2. Correct for the project: the text matches Vaidya and Wang (2022), which is deterministic with a seasonal and day-night temperature curve. The temperature model uses sine-cosine form, the MINN is trained by moment matching, and "Lenz et al. (2027)" uses the slide's four authors in APA form.
3. PDF: COMP797_Proposal_Karve.pdf has 23 pages and is identical to proposal.pdf. I rendered physical pages 10-11 (printed pages 6-7). There is no stray header above the Table 1 caption. The caption is followed by the header row and then the Mosquito model and Random temperature rows on page 6. Page 7 has the standard repeated header and the Neural network (MINN) row. All four columns are complete, with no overflow, and the three paragraphs and the closing sentence follow.
4. References: every author-year citation in the body has an entry in the reference list, including DGHS (2022-2024) and WHO (2025). Each of the 18 entries is cited at least once. Removed references are not cited anywhere.

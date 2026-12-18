# 128 Round 2, Inspector B (supervisor): Sections 2–4 (18 Dec 2026)

Checked: `document/proposal.md` (Sections 2–4 and the break before Section 5), `document/COMP797_Proposal_Karve.pdf` (21 pages; PDF pages 6–12 rendered and inspected; `pdftotext` on every page), slides `build/slides_v2/03f`–`03i` (visible text and `data-notes`), reports 120 and 124. Only this file was written.

## Decision: APPROVED

No must-fix items.

## Fixes confirmed

1. **Stray Table 1 header (124 M1): fixed.** `\clearpage` now stands before `# Problem background` (line 142). Section 4.2 ends on PDF page 10. Section 5 starts at the top of PDF page 11. The header row "Part | Starting point | Drawback | How this work will overcome it" is printed once only, under the Table 1 caption (page 11). It does not appear on page 10 or page 12, and Table 1 is not split across pages. The empty space under 4.2 on page 10 is the expected result of the page break.
2. **2.1 last sentence (124 S1): fixed.** The text is now "We found no study that measures what the random variation of Dhaka's temperature does to its mosquito population." It makes sense on its own and has the same meaning as the "Why it matters" line on slide 8.
3. **3.2 (120 item 10): fixed.** The text is now "The work is organized into four steps".
4. **5.1 (124 S3): fixed.** 5.1 now only points back to Sections 1.3, 1.4 and 2.1. The gap is no longer stated again there.

## Slides 8–11 against Sections 2–4

- **Slide 8 (03f).** The research question in 2.3 is word for word the same as slide 8. Both slide lines on what is missing are in 2.1, and the references in the notes (Mordecai 2017, Vaidya and Wang 2022, Sharmin 2015, Islam 2021) are all cited. The problem statement has the same meaning as the slide, with the "to our knowledge" hedge added. The proposed solution and the five boxes match Figure 1 and the 2.4 list.
- **Slide 9 (03g).** The general objective is word for word the same. Steps 1–4 and the "if time allows" dengue step match 3.2.
- **Slide 10 (03h).** The question, the answer, the 27.1 °C average, the half-at-20 / half-at-34 example, "about 13% lower", "illustration, not a Dhaka result", the lab studies and the bias sentence are all in 4.1. The slide rounds 27.11, 20.11 and 34.11 °C, which rule D5 allows on slides.
- **Slide 11 (03i).** The banner numbers (321,179 cases and 1,705 deaths in 2023), "worst year on record" (from the notes), the four contributions and the closing line are all in 4.2. "To our knowledge" matches the hedge in the notes.

## Eq. (1) numbers (recomputed)

With $a_{0\theta}=8.044\times10^{-5}$, $a_{1\theta}=11.386$, $a_{2\theta}=40.1461$ and $\varepsilon_\theta=10^{-6}$:
- θ(27.11) = 0.12381
- θ(20.11) = 0.06317
- θ(34.11) = 0.15319
- mean = 0.10818, which is 12.6% lower

The text says 0.124, 0.063, 0.153, 0.108 and "about 13%". All correct.

## Repetition with Sections 1 and 5

- The gap appears in 2.1 and the 2.2 box only. It is gone from 1.4 and 5.1. The 4.2 "A new link" item is a contribution, as on slide 11.
- 321,179 and 1,705 appear only in 4.2. The lab studies (Lambrechts, Carrington) appear only in 4.1.
- No "BSDE" or "guessed" anywhere in the PDF.

## Optional items not applied (accepted)

These are not required, and leaving them out is accepted:
- the range of Eq. (1): the three temperatures lie inside 11.386–40.1461 °C, so no number is affected;
- the size of the Figure 2 legend (cosmetic);
- the slide 9 notes (the slides are not being changed; the document itself describes moment matching correctly).

## Minor (optional, not blocking)

1. The Problem statement box in 2.2 breaks across PDF pages 6 and 7: its last line, "on dengue risk, has not been quantified.", is at the top of page 7. This is cosmetic only. If wanted, put `\needspace{6\baselineskip}` before "## Problem statement".
2. Sections 1.5 and 2.4 both say that the MINN learns the temperature model first and that the stochastic result is compared with the smooth-curve result. This was already accepted in round 1 (report 120, item 7): the two places agree and serve different roles (aim versus method). No change needed.

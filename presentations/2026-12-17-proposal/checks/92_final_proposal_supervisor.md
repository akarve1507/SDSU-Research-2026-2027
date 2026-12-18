# 92 Final written proposal: supervisor report (17 Dec 2026)

Checked: `document/proposal.md` and `document/proposal.pdf` (both saved 22:17; PDF has 24 pages: 4 front-matter pages plus 20 numbered pages), against verifier report 91 and `checks/sources/mean_vs_smooth_profile.py` / `_output.txt`.

## Verifier items

| # | Item | Status |
|---|------|--------|
| 1 | 0.7 °C without a source | FIXED. §5.4.1 now reads "in 20,000 simulated paths ... up to about 0.6 °C cooler ... about a month after early April and up to about 0.5 °C warmer ... after early October, and within 0.03 °C of it on average at other times". The saved output supports every part: max 0.56 °C (cooler, 18 Apr 2023); April periods −0.49 to −0.56 °C at most; October periods +0.47 to +0.53 °C at most; 25–27 days per period; mean |difference| on other days 0.026 °C; 20,000 runs pooled. No "0.7" left in the text. The script and output are saved in the repo. |
| 2 | Running header | ACCEPTED AS IS. Anusha's own build (`archive/v8_before_final_2026-12-17/anusha_intro_v3_build.pdf`) uses the same header, so it is her choice, not an extra the doer added. H2 is about content nobody asked for; this was asked for by her build. |
| 3 | cot → cos/sin | FIXED (§5.4.1 and §5.5.1). |
| 4 | Future tense in §2.4 | FIXED ("will be trained", "will give", "will come from", "will use direct simulation", "will predict", "will be trained"). |
| 5 | Repeated facts | FIXED. Number only in §5.4.1; §2.4 says "the two differ only for about a month after early April and after early October (Section 5.4.1)". 18–34 °C only in §1.4; §5.1 keeps only 26–29 °C. |
| 6 | Scaled loss | FIXED ("with each term scaled so that means and variances of different sizes count equally"). |
| 7 | Memory after the two periods | FIXED in §2.4 and §5.5.3 item 1 ("and the weeks that follow them"). |
| 8 | Blank half pages | FIXED. Table 2 now sits on p. 11 with its text; feasibility pages 16–18 have no blank half page. |
| 9 | Page count | Now 20 numbered pages + 4 front-matter pages (24 in all). Nothing in the text states a page count. |
| 10 | analysed → analyzed | FIXED. |
| 11 | "They" unclear | FIXED ("the two differ"). |
| 12 | Comma after "concave"; Jensen wording | FIXED ("Similar errors arise for egg laying and mortality"). |
| 13 | 20.11/34.11 sentence | FIXED ("(the same mean) ... at these two temperatures, and its average, 0.108 per day, would be about 13% lower"). |
| 14 | Table 6 lead-in | FIXED ("Table 6 shows the same plan month by month."). |
| 15 | θ notation | FIXED (clause in §5.5.2). |
| 16 | Fig. 1 dash | FIXED (en dash). |
| 17 | Fig. 5 caption | FIXED. |
| 18 | s = 1..7 | Acceptable as a plan (no change needed). |

## New errors from the fixes
None found.
- Cross-references after reordering: TOC shows 7.3 Development stages (p. 17), 7.4 Time budget (p. 17), 7.5 Gantt chart (p. 18). The text cites only Sections 1.3, 1.4, 2–7, 5.4.1, 5.4.3, 5.4.4 and Tables 4, 5, 6 by number; all point to the right places. No "Section 7.x" reference exists that could have broken.
- Table 5 lead-in, caption and totals (14 weeks, 126 h) unchanged and correct.
- Tense, commas and US spelling consistent in the changed sentences. No "BSDE", "guess", file or track names.

## Layout (all 24 pages rendered)
Title, Abstract, TOC, lists: fine. Figures 1–5 sit next to their text. Tables 1–6 fit the page width and are not split. No blank half pages, no orphan headings. References start on p. 18 after the Gantt chart and run to p. 20.

## Decision
**APPROVED.** Ready to submit and push. No must-fix items.

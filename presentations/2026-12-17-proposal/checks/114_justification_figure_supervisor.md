# 114 Supervisor: justification figure (Figure 2) after fixes to 113

Decision: **APPROVED**

## Fixes from 113
- Minor 1 FIXED: make_figures.py line 151 writes the test-year figure only to document/archive/v8_before_final_2026-12-17/figures/fig5_test_year_removed.pdf (present, 38987 bytes). document/figures/ holds exactly five files: fig1_framework, fig2_data, fig3_band, fig4_observed, fig_justification.
- Minor 2 FIXED for the block comments (Figure 1-5 now match the document). Remaining nit: the module docstring (lines 3-7) still lists the old numbers and says Fig. 5 test year is written with the document figures. Comment only, no effect on output; optional cleanup.
- Minor 3 FIXED: legend reads "half the time at 20 °C, half at 34 °C", matching slide 10 (03h_justification.html side label).
- Minor 4 left as agreed (ellipse vs circle, visual only).

## Checks
- fig_justification.pdf rendered: same curve, points (20.1, 27.1, 34.1), chord, dashed line, ring and axis labels as slide 10; legend clear of the curve; reads cleanly.
- COMP797_Proposal_Karve.pdf and proposal.pdf byte-identical, 22 pages.
- Figure 2 on page 5, Section 4.1, right after the paragraph that cites it.
- List of Figures: Figures 1-5, pages 3, 5, 8, 11, 11.
- "Figure n" references in the text: 1 framework, 2 justification, 3 data, 4 band, 5 model vs observed; all correct.
- References start at the top of page 17 (PDF page 21), previous page ends with page 16 content.

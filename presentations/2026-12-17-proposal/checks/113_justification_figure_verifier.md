# 113 Verifier: justification figure (Figure 2), renumbering, References page

Checked: document/build/make_figures.py (block "Justification figure"), build/slides_v2/03h_justification.html, document/figures/fig_justification.pdf (rendered at 200 dpi), document/proposal.md, document/proposal.pdf and COMP797_Proposal_Karve.pdf (byte-identical, 22 pages; pages 4, 9, 21 rendered).

## MUST-FIX
None.

## MINOR
1. make_figures.py still ends with the "Fig. 5: test year" block, which writes `fig5_test_year.pdf` into document/figures/ (OUT). The folder is clean now, but rerunning the script puts the unused file back (breaks check 5). Remove the block or write it elsewhere.
2. The block comments in make_figures.py use old numbers ("Fig. 3: 95% band", "Fig. 4: complete model", "Fig. 5: test year"); in the document the band is Figure 4 and model vs observed is Figure 5. Comments only, no effect on output.
3. Legend says "half the time at 20.1 °C, half at 34.1 °C"; the slide side label says "half the time at 20 °C and half at 34 °C". The values match the document text (20.11, 34.11) and the slide's code, so this is not new information, only more decimals than the slide label. Optional: match the slide wording.
4. The slide marks the two middle points with a circle; the figure uses an ellipse (data units). Same role, purely visual. Optional.

## Passed
- (1) Same theta(T) and constants (a0 = 8.044e-5, a1 = 11.386, a2 = 40.1461, eps = 1e-6), range 12–40 °C and 0–0.16, ticks 15–40 and 0–0.15, black point at 27.11, red points at 20.11 and 34.11 joined by a chord, red point at the average, ring around the two middle points, dashed line at 27.11 down to the black point, axis labels identical to the slide ("Temperature (°C)", "Development rate, aquatic stage to adult (per day)"). Asserted 0.124 / 0.063 / 0.153 / 0.108 recomputed independently: 0.12381, 0.06317, 0.15319, 0.10818; drop 12.6% ("about 13%" in text is correct). Legend texts match the slide side labels 1 and 2 (27.1 °C). Render: no overlaps, legend clear of the curve, readable at 80% width.
- (2) proposal.md: Figure 1 (framework, l.76), Figure 2 (l.123, justification), Figure 3 (l.175, 177, data), Figure 4 (l.253, band), Figure 5 (l.257, model vs observed): all point to the right figure; no other "Figure n" references. List of Figures: Figures 1–5 with correct captions, pages 3, 5, 8, 11, 11, matching the captions on those pages. Figure 2 caption accurate and minimal.
- (3) Figure 2 sits on page 5 directly after the Section 4.1 paragraph that cites it; layout fine.
- (4) References start at the top of page 17 (PDF page 21) after \clearpage; TOC lists References at 17.
- (5) document/figures/ holds only fig1_framework, fig2_data, fig3_band, fig4_observed, fig_justification, all used; no fig5_test_year.pdf.

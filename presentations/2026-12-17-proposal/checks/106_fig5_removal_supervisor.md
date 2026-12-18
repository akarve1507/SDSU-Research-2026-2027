# Check 106: removal of Figure 5 and the 87.8% result (supervisor, DECISIONS H3)

Date: 2026-12-18. Reviews check 105 and the doer's M1 fix.

## Decision: APPROVED

1. No mention left. proposal.md and the text of COMP797_Proposal_Karve.pdf (22 pages) contain no "87.8", "Figure 5", "fig5" or "test year". The remaining "2024" matches are only the data range (2022–2024), case counts, WHO figures, citations and the January 2024 limitation in 7.2, which check 105 point 5 showed is supported by the all-years fit.
2. PDFs current. COMP797_Proposal_Karve.pdf and proposal.pdf are identical (md5 a12ad2ee5c84ca2b13ae4702bffbba16), as check 105 reported.
3. Abstract reads well: "...to within 0.5 °C." is followed by "If time permits, ...". No broken sentence.
4. Numbering. proposal.md includes only fig1_framework, fig2_data, fig3_band and fig4_observed. The PDF text refers to Figures 1–4 only, with no gaps.
5. Build. make_final.sh runs only pandoc on proposal.md, and proposal.md does not reference fig5, so the build does not need fig5.
6. M1 fix confirmed. fig5_test_year.pdf is no longer in document/figures/. It is archived as archive/v8_before_final_2026-12-17/figures/fig5_test_year_removed.pdf and was not deleted.

## Remaining note (not blocking)

- build/make_figures.py line 126 still writes figures/fig5_test_year.pdf. If that script is run again, the unused file will come back. This does not affect the proposal. Remove or comment out that block if a clean figures folder is wanted.

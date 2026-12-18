# Check 105: removal of Figure 5 (2024 test year) and the 87.8% result (verifier, DECISIONS H3)

Date: 2026-12-18. Files: document/proposal.md, proposal.pdf, COMP797_Proposal_Karve.pdf, proposal.docx. Previous: archive/v8_before_final_2026-12-17/proposal_before_fig5_removed.md.

## Result: MUST-FIX none. MINOR 2.

1. No remaining mention. Searched proposal.md, the text of both PDFs and proposal.docx for "87.8", "test year", "2022 and 2023", "2022–2023", "Figure 5", "held out", "refit": no matches. The diff with the archived version shows exactly the three planned cuts (Abstract sentence; 5.4.4 paragraph and Figure 5; "and the 2024 test year" in 7.3 stage 1).
2. Both PDFs: 22 pages, identical (md5 a12ad2ee5c84ca2b13ae4702bffbba16), built 8 s after the .md was saved; docx rebuilt at the same time.
3. Flow: the Abstract now goes from "...within 0.5 °C." to "If time permits, ..." and reads naturally. Section 5.4.4 now ends with Figure 4 and Table 3, which is a natural close. Stage 1 in 7.3 ("tested with the 95% band and the comparison with observed daily temperatures") is grammatical.
4. Numbering: List of Figures has Figures 1–4 only; the text refers to Figures 1, 2, 3, 4 only; no gaps.
5. Section 7.2 limitation "underestimates unusually cold periods, such as January 2024" is still supported by the all-years fit (recomputed with the S03 code, track one_wave, params_all_years, 200 runs × 20 seeds): of the 74.95 missed days per seed (= 93.16% coverage, matches results.json), January 2024 has 19.6 of its 31 days outside the 95% band, all of them below it; it is the month with by far the most misses (next: March 2022, 13.0, all above). January 2023 adds 5.9 days below. monthly.csv also shows January has the lowest coverage (75.3%, seed 1). No other sentence depended on the test-year result.

## MINOR

- M1. figures/fig5_test_year.pdf is still in document/figures/ and build/make_figures.py still makes it. Not used by the document; move to archive/ if a clean folder is wanted (do not delete).
- M2. No text needs changing; optionally, nothing in the document now says that January 2024 lies outside the band (only the 7.2 limitation states it). It is true for the all-years fit (point 5), so it can stay as it is.

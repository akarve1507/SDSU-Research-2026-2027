# 126 — Round 2, verifier D: Sections 6–7, References, front matter and layout

Date: 18 Dec 2026. Checked: `document/proposal.md` against `document/archive/v8_before_final_2026-12-17/proposal_before_final_4x4_fixes.md` (diff), `document/proposal.pdf` = `document/COMP797_Proposal_Karve.pdf` (byte-identical, `cmp`; 23 pages, built 12:05, same time as `proposal.md`), slide 20 (`build/slides_v2/05_feasibility.html`), Islam et al. (2021) at mdpi.com/2073-4433/12/7/905. All 23 pages rendered with `pdftoppm` and looked at. Fix tests were done on a copy in `/tmp/v126/w` only. No repository file other than this report was changed.

## MUST-FIX

**M1. Stray Table 1 header at the top of printed page 7 (PDF page 11).**
- What is on the page: a ruled header row "Part | Starting point | Drawback | How this work will overcome it" prints alone at the top of page 7, above the "5 Problem background" heading. The real Table 1 (caption, header, rows) follows lower on the same page.
- Cause: this is the same longtable problem as round-1 M1. The `\needspace{8\baselineskip}` before `# Problem background` (proposal.md line 141–143) forces the page break while the longtable is being set, so longtable's repeated head is put on the new page.
- Fix (tested): lines 141–143, replace `\needspace{8\baselineskip}` with `\clearpage`. Page 6 already ends after Section 4.2 with its lower half blank, so Section 5 starts at the top of page 7 as now, and the stray row disappears.

**M2. Printed page 10 (PDF page 14) holds only two lines of text; the rest of the page is blank.**
- What is on the page: the last two lines of Section 5.4.2 ("same type of regression. … Table 2 lists the fitted values."), then nothing. Table 2 starts on page 11.
- Cause: the round-1 fix raised the `\needspace` before Table 2 (line 218–220) to `16\baselineskip`. `\needspace` is tested before the end of the paragraph above is placed, so it breaks after that paragraph overflows and leaves a near-empty page.
- Fix (tested together with M1): delete the block at lines 218–220 (the `\needspace{16\baselineskip}` raw LaTeX). With M1's `\clearpage` in place, Table 2 then sits on page 10 directly under the two lines, with its caption and one header only (no stray header: checked with `pdftotext` on every page — each of Tables 1–6 has exactly one header row). Sections 5.4.3 and 5.4.4 follow on page 10; Figures 4 and 5 on page 11; Table 3 and 5.5 on page 12; Sections 6 (p. 13), 7 (p. 14) and References (p. 17) still each start on a new page.

## SHOULD-FIX

**S1. The last reference (World Health Organization, 2025) sits alone on a page of its own (PDF page 23, printed 19).** One two-line entry on an otherwise empty page.
- Fix (tested on top of M1 + M2): directly under `# References {-}` add
  ```
  ```{=latex}
  \setstretch{1.15}
  ```
  ```
  All 16 entries then fit on one page (printed 17), clear of the page number; the PDF becomes 21 pages; `pdftotext` of pages 1–20 is identical to the M1+M2 build, so nothing else moves. (Tried and rejected: `\enlargethispage{3\baselineskip}` makes the WHO entry touch the page number; `\parskip 3pt` does not save the page.)
- After M1, M2, S1: TOC, List of Figures and List of Tables numbers change (Table 2 → 10, Figures 4–5 → 11, Table 3 and 5.5 → 12, Section 6 → 13, Section 7 → 14, Table 5 → 15, Table 6 → 16, References → 17). In my test build the TOC/LoF/LoT already showed these values (pandoc runs LaTeX twice), but the doer must re-check them after the real build, re-copy `proposal.pdf` to `COMP797_Proposal_Karve.pdf`, and update any note that says "23 pages".

**S2. Slide 20 no longer says the same as Sections 7.1 and 7.2 (rule A3/C3).** The document now has (7.1) "the mosquito model parameters are taken from published studies" and (7.2) "compare the predicted aquatic stage in the monsoon months with published larval surveys … and the predicted mosquito peaks with the dengue data". Slide 20 text and notes still say "Published studies for the model parameters" and "I will compare predicted peaks with Dhaka mosquito surveys and dengue data" (`05_feasibility.html` lines 4, 8, 58, 63). The slide's "predicted peaks with Dhaka mosquito surveys" is the claim the paper does not support (see Confirmed, item 1). Suggested slide wording (as in 122, needs Anusha's approval because the slide wording was her choice): "I will compare predictions with Dhaka larval surveys and dengue data"; "Published studies for the mosquito model parameters"; notes to match the document.

## MINOR

- **m1. "(June–October, 2002–2013; …)" in 7.2** can be read as every year 2002–2013; the surveys exist for seven years only (2002–2005, 2009, 2012, 2013), one set of indices per year. Optional: "(June–October of seven years between 2002 and 2013; Islam et al., 2021)".
- **m2. Figure numbering vs first mention.** Figure 3 is first referred to in Section 1.2 (page 1), before Figures 1 and 2 are mentioned. Figures are numbered by position, which is correct for LaTeX; optional only.
- **m3. Carried over from round 1, unchanged and still optional:** "All computations will run on a laptop" vs Google Colab in Table 4; laptop specification in both Section 6 and 7.1; Table 4 step 4 lists NumPy only; "et al." inside reference entries; "SDSU Student Symposium preparation" wraps in Table 6.

## Confirmed

1. **7.2 risk sentence is correct against the paper.** Islam et al. (2021): larval indices (House, Breteau, Container Index of *Ae. aegypti*) from DGHS surveys "available only for seven years: 2002, 2003, 2004, 2005, 2009, 2012 and 2013", done "during June–October months" (monsoon); "the entomological data did not cover adult Aedes mosquitoes". So comparing the predicted aquatic stage in the monsoon months with these larval surveys, and peaks only with the dengue data, is what the data allow. The meaning keeps slide 20's idea (compare with Dhaka surveys and dengue data) but is narrower and more correct (see S2).
2. **7.1 Data availability** now reads "the mosquito model parameters are taken from published studies" — round-1 item fixed; it no longer contradicts Table 2 (fitted temperature parameters).
3. **Hasan et al. (2024)** is removed from both the text and the reference list (diff checked; no "Hasan" left except Hasan et al., 2025).
4. **Citations ↔ references: 16 entries, all cited, none missing.** Alaton et al. 2002 (5.2, Table 1); Allen 2017 (5.2); Benth & Šaltytė-Benth 2005 (5.2, Table 1); Carrington et al. 2013 (4.1); DGHS 2022–2024 (1.2, 5.3, Figure 3 caption); Hasan et al. 2025 (4.2); Higham 2001 (5.4.3); Islam et al. 2021 (2.1, 7.2); Kloeden & Platen 1992 (5.4.3); Lambrechts et al. 2011 (4.1); Lenz et al. 2027 (1.5, 2.4, Table 1, 5.2); Mordecai et al. 2017 (1.3, 2.1); O'Leary et al. 2022 (1.5, 2.4, 5.2); Sharmin et al. 2015 (2.1); Vaidya & Wang 2022 (1.3, 2.1, 4.1, Table 1, 5.2, 5.4.1); WHO 2025 (1.1, 1.3). Alphabetical order correct; every in-text author/year matches its entry.
5. **Front matter:** title page unnumbered; Abstract ii; Table of Contents iii; List of Figures and List of Tables iv; arabic numbering from Section 1; running header "COMP 797 Project Proposal / A. A. Karve" on the main pages only.
6. **TOC, LoF (Figures 1–5) and LoT (Tables 1–6) in the current 23-page PDF all match** the pages where the headings and captions are (checked page by page with `pdftotext`): e.g. 5.4 p. 9, Table 2 p. 11, Figures 4–5 p. 12, Table 3 and 5.5 p. 13, Section 6 p. 14, Section 7 p. 15, 7.3/7.4 p. 16, 7.5 p. 17, References p. 18. (These will change with M1–S1; see S1.)
7. **Sections 6, 7 and References each start on a new page.** No text overflow into margins; figures are on or next to the page of their first discussion (Figure 1 p. 3, 2 p. 5, 3 p. 8, 4–5 p. 12 after 5.4.4 on p. 11). Apart from M1, M2 and S1 the layout is clean; Table 2 no longer has the round-1 stray header.
8. **Cross-references all point to the right place:** Figure 1 (2.4), Figure 2 (4.1), Figure 3 (1.2, 5.3), Figure 4 (5.4.4), Figure 5 (5.4.4); Tables 1–6 each in their own section; Section 1.3 (1.4: range for dengue spread, given in 1.3), Sections 1.3 and 1.4 (5.1), Section 2.1 (5.1), Section 5.4 (3.2 item 1, 7.4 item 1), Section 7.3 (7.1), Sections 2–7 roadmap (1.5); Eq. (1) (Figure 2 caption), Eq. (3) (5.4.1, 5.4.2, 5.4.3).
9. **Words:** no "BSDE" and no "guess" anywhere in `proposal.md`; US spelling ("analyzed", "modeled", "summarize", "visualize", "behavior"); "modelling" only inside the original titles of Alaton (2002), Benth (2005) and the journal *Infectious Disease Modelling*. Sections 6–7 grammar is correct; tense and person follow rules B1–B4 ("I" in 7.2, "we" in 7.3, step 1 past tense, step 5 conditional).

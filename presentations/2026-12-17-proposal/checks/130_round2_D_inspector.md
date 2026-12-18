# 130 — Round 2, inspector D (supervisor, DECISIONS H3): Sections 6–7, References, whole layout

Date: 18 Dec 2026. Checked: `document/proposal.md`, `document/proposal.pdf` = `document/COMP797_Proposal_Karve.pdf` (`cmp`: byte-identical; 21 pages), against 126 (round-2 verifier D), 122, and slides `build/slides_v2/04_software.html`, `05_feasibility.html`, `06_time_budget.html`. All 21 pages rendered with `pdftoppm` and looked at. Nothing edited except this file.

## Decision: APPROVED

No must-fix items.

## Fixes from 126 — confirmed applied and correct

- **M1** `\clearpage` before "Problem background": Section 5 starts at the top of printed page 7; no stray Table 1 header (the header "Starting point" appears once in the whole PDF, on the page with the Table 1 caption).
- **M2** `\needspace{16}` before Table 2 removed: printed page 10 now holds the end of 5.4.2, Table 2 (caption + one header), 5.4.3 and 5.4.4. No near-empty page.
- **S1** `\setstretch{1.15}` under References: all 16 entries on printed page 17; the WHO entry is not alone and is clear of the page number. PDF is 21 pages.
- **m1** 7.2 now reads "(June–October, in seven years between 2002 and 2013; Islam et al., 2021)"; correct against Islam et al. (2021) as quoted in 126.
- **S2** (slide 20 wording) not applied: accepted. The slides are the presented deck; Sections 7.1/7.2 are more precise than slide 20 and correct it, with the same meaning.

## Layout (every page)

- Each of Tables 1–6 has exactly one header row, on its own caption page; no stray headers.
- No overflow into margins; figures and tables inside the text block.
- Sections 6 (p. 13), 7 (p. 14) and References (p. 17) each start on a new page. Pages 6, 12, 13, 14 and 16 are partly empty only because the next section starts on a new page; acceptable.
- Front matter: title page, Abstract ii, Table of Contents iii, List of Figures and List of Tables iv; arabic numbers 1–17; running header on main pages only.

## Table of Contents, List of Figures, List of Tables

Every entry checked against the page where the heading or caption actually prints (`pdftotext`, page by page): all match. Sections 1–1.4 p. 1; 1.5, 2, 2.1, 2.2 p. 2; 2.3, 2.4, Figure 1 p. 3; 3 p. 4; 4, 4.1, Figure 2 p. 5; 4.2 p. 6; 5, 5.1, 5.2, Table 1 p. 7; 5.3, Figure 3 p. 8; 5.4 p. 9; Table 2 p. 10; Figures 4–5 p. 11; Table 3, 5.5 p. 12; 6, Table 4 p. 13; 7, 7.1, 7.2 p. 14; 7.3, Table 5, 7.4 p. 15; 7.5, Table 6 p. 16; References p. 17.

## Cross-references

Figures 1–5 and Tables 1–6 each referred to and pointing to the right item; Eq. (1) = development rate (Figure 2 caption), Eq. (3) = temperature SDE with division by sin θm (5.4.1–5.4.3); Section 1.3 (1.4), Sections 1.3 and 1.4 and Section 2.1 (5.1), Sections 2–7 roadmap (1.5), Section 5.4 (7.4 item 1), Section 7.3 (7.1): all correct.

## Citations and references

16 reference entries, all cited in the text; every in-text citation (Alaton, Allen, Benth & Šaltytė-Benth, Carrington, DGHS, Hasan 2025, Higham, Islam, Kloeden & Platen, Lambrechts, Lenz, Mordecai, O'Leary, Sharmin, Vaidya & Wang, WHO) has an entry. Alphabetical order correct. No Hasan 2024 left.

## Sections 6–7 against the slides

- Section 6 / Table 4 = slide 19: same stages, tasks and tools (pandas, Matplotlib; NumPy; PyTorch, SciPy; NumPy; NumPy; Matplotlib, Jupyter, Colab; Git, GitHub), same laptop.
- Section 7.1 = slide 20 six items, same meaning ("mosquito model parameters" is the agreed correction). 7.2 keeps the slide's idea (compare with Dhaka surveys and dengue data), stated more precisely.
- Section 7.3 / Table 5 / Table 6 = slide 21: same weeks and hours (4/6/5; 4/36, 2/18, 3/27, 3/27, 2/18; total 14/126 at 9 h a week), spring break 29 March – 2 April 2027 in step 4, dengue model if time allows; Gantt months match the slide's dates.

## Words

No "BSDE" and no "guess" in `proposal.md`.

## Minor (optional, not required)

126 items m2 and m3 remain optional and unchanged. Any note that still says "23 pages" should now say 21.

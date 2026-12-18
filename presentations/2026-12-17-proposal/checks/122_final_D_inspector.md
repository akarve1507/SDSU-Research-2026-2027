# 122 — Final check, inspector D (supervisor): review of verifier D (118)

Date: 18 Dec 2026. Scope: Sections 6–7, References and layout of `document/proposal.md` / `COMP797_Proposal_Karve.pdf`, against slides 19–23 (`04_software`, `05_feasibility`, `06_time_budget`, `06z_references_background`, `07_references`) and their notes. Every problem in 118 was checked independently. No repo file except this report was changed; the build test was done on a copy in `/tmp/insD/document`.

## Ranked list

| Rank | Item (118) | Verdict |
|---|---|---|
| 1 | M1 Table 2 stray header | **MUST-FIX** (confirmed, fix tested) |
| 2 | S1 Section 7.2 larval surveys | **SHOULD-FIX** (confirmed; wording narrowed below) |
| 3 | m2 "the model parameters are taken from published studies" | **SHOULD-FIX** (upgraded from minor; one-word fix) |
| 4 | m4 Table 4 step 4 "NumPy" only | MINOR |
| 5 | m1 "All computations will run on a laptop" vs Google Colab | MINOR |
| 6 | S2 reference list vs reference slides | NOT A PROBLEM for the document; MINOR for slides (no action needed) |
| 7 | S2 2023 numbers: Hasan et al. (2025) vs "DGHS Bangladesh" | NOT A PROBLEM (both right) |
| 8 | m3 laptop specification in Sections 6 and 7.1 | MINOR (matches slides 19 and 20) |
| 9 | m5 "et al." in reference list | MINOR |
| 10 | m6 Table 6 task wraps to two lines | MINOR (cosmetic) |
| 11 | m7 "Summarise/Visualise" on slide 19 | MINOR (slides only) |

## 1. MUST-FIX — Table 2 stray header (page 14 of the PDF, printed page 10)

- Real: the current PDF shows "Parameter | Meaning | Fitted value" above the Table 2 caption, then the header again (rendered and seen).
- Test: copied `document/` to `/tmp/insD/document`, changed line 223, ran `build/make_final.sh`, rendered pages 13–14. The stray row is gone; Table 2 starts at the top of printed page 10 with caption, one header and all nine rows; printed page 9 ends after "Table 2 lists the fitted values." PDF still 22 pages. `pdftotext -layout` diff old vs new: only the three stray lines removed, so the TOC, List of Figures and List of Tables page numbers stay correct.
- Exact change, `document/proposal.md` line 223:
  - old: `\needspace{6\baselineskip}`
  - new: `\needspace{14\baselineskip}`
- After the build: copy `proposal.pdf` to `COMP797_Proposal_Karve.pdf` again (they must stay byte-identical). `make_final.sh` also rebuilds `proposal.docx`; the raw LaTeX block does not reach the docx, so its content is unchanged.

## 2. SHOULD-FIX — Section 7.2 (and slide 20 / slide 03j2 notes)

Checked against the paper (mdpi.com/2073-4433/12/7/905): the larval data (House, Breteau and Container Index of *Ae. aegypti*) are "available only for seven years: 2002, 2003, 2004, 2005, 2009, 2012 and 2013", collected "during June–October months" of the monsoon; "the entomological data did not cover adult Aedes mosquitoes". The paper gives no month-by-month larval pattern (it seems to have one value per survey year) and does not itself report a larval peak month. So the surveys cannot be used to check predicted *peaks* of 2022–2024; they can only be used as a monsoon-season, larval-stage (aquatic) comparison. Peaks can only be compared with the dengue data.

Exact replacement (document, line 320, second sentence; smallest change that keeps the slide's meaning "compare predictions with Dhaka mosquito surveys and dengue data"):

- old: `To handle this risk, I will compare the predicted mosquito peaks with published larval surveys of Dhaka (Islam et al., 2021) and with the dengue data.`
- new: `To handle this risk, I will compare the predicted aquatic stage in the monsoon months with published larval surveys of Dhaka (June–October, 2002–2013; Islam et al., 2021), and the predicted mosquito peaks with the dengue data.`

Slides (only with Anusha's approval, because the slide wording "compare predicted peaks with Dhaka mosquito surveys and dengue data" was her choice, DECISIONS P38 option A):
- Slide 20 text, old: `I will compare predicted peaks with Dhaka mosquito surveys and dengue data` → new: `I will compare predictions with Dhaka larval surveys and dengue data`
- Slide 20 notes, last line, new: `- Risk, no mosquito count data for Dhaka: I will compare the predicted aquatic stage in the monsoon months with Dhaka larval surveys (June–October, 2002–2013; Islam et al. 2021), and the predicted peaks with the dengue data.`
- Slide 03j2 notes, old: `and its predicted peaks compared with published Dhaka mosquito surveys and dengue data (see Feasibility).` → new: `and its predictions compared with published Dhaka larval surveys and dengue data (see Feasibility).`

Section 2.1's description of Islam et al. (2021) is correct as it stands.

## 3. SHOULD-FIX — Section 7.1, Data availability (upgraded from m2)

Real: the temperature-model parameters are fitted to the Dhaka data (Table 2, Section 5.4.2), so "the model parameters are taken from published studies" contradicts the document's own Table 2. Only the mosquito-model parameters come from the literature (Vaidya and Wang (2022), Table 2.1, per `docs/04_mosquito_model.md`).

- old: `and the model parameters are taken from published studies.`
- new: `and the mosquito model parameters are taken from published studies.`

Optional, same meaning on slide 20 (needs Anusha's approval): `Published studies for the model parameters` → `Published studies for the mosquito model parameters`; notes `published studies for the model parameters` → `published studies for the mosquito model parameters`.

## 4–11. MINOR / NOT A PROBLEM

- **m4 Table 4 step 4 (MINOR).** "Run the trained models" implies PyTorch (the MINN code in S07/S08 imports torch), but step 4 is not built yet and its outputs could be used with NumPy alone. Same as slide 19. Optional: "NumPy, PyTorch" in both.
- **m1 Colab (MINOR).** "Open-source Python tools" is correct for the libraries (pandas, NumPy, SciPy, PyTorch, Matplotlib, Jupyter); Colab and GitHub are services, not Python tools, so the phrase is not false. "All computations will run on a laptop" sits slightly against "Google Colab" in Table 4, but the notebooks only *can* run in Colab. Same on slides 19–20. No change needed; optional: drop "All".
- **S2 reference lists (NOT A PROBLEM for the document).** The document list is complete and exact (17 cited = 17 listed; confirmed by 118). Vasilakis et al. (2011) is cited only in a slide question box shown "only if asked" (slide 03b); the document does not discuss dengue's origin, so leaving it out of the document list is correct. Hasan (2024, 2025), DGHS, Higham and Kloeden & Platen are cited in the document text, so they must be in its list. The slides use a short reference list split 7 + 6 by Anusha's choice (DECISIONS P38), and DGHS appears as a source line on slides 03d, 03i, 03j2. Optional (MINOR, slides only): add "Higham (2001); Kloeden & Platen (1992)" to the slide 03k3 notes as the Euler–Maruyama source.
- **2023 numbers (NOT A PROBLEM).** Hasan et al. (2025), *Epidemiology and Infection* 153:e3 (PMC11704938), states "a total of 321,179 dengue cases were reported, resulting in 1,705 deaths", with data from "the daily press release of the Management Information System (MIS) of the Ministry of Health and Family Welfare" — the DGHS daily dengue press releases. So DGHS is the primary source and Hasan et al. (2025) is the peer-reviewed paper that reports it. The document (citing the paper) and slide 03i notes (naming the primary source) are both right. Optional harmonisation of the notes: "(DGHS press releases; Hasan et al., 2025)".
- **m3 laptop repeated (MINOR).** Rule E1 is touched, but the template asks for resources under Feasibility and the slides (19, 20) do the same, so the document matches the slides. No change needed.
- **m5 "et al." in references (MINOR).** APA 7 lists up to 20 authors; optional.
- **m6 Table 6 wrap (MINOR).** Cosmetic; optional.
- **m7 British spelling on slide 19 (MINOR).** Slides only; the document already uses US spelling. Optional "Summarize", "Visualize".

## Conclusion

One MUST-FIX (Table 2 header, fix tested and safe) and two SHOULD-FIX (Section 7.2 larval-survey sentence; "mosquito" in Data availability), each a one-line change in `proposal.md`. Slide changes for items 2 and 3 are optional and need Anusha's approval because the slide wording was her decision. After the fixes: rebuild with `build/make_final.sh`, copy to `COMP797_Proposal_Karve.pdf`, render printed pages 10 and 14. Tested on the copy with all three fixes together: still 22 pages, and the `pdftotext` diff shows only the changed sentences (7.2 gains one line), so no page break or TOC/LoF/LoT number moves.

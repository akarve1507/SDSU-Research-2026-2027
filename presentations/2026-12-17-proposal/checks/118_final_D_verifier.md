# 118 — Final check, verifier D (of four): Sections 6–7, References, front matter and layout

Date: 18 Dec 2026. Checked: `document/proposal.md`, `document/proposal.pdf` (22 pages) = `document/COMP797_Proposal_Karve.pdf` (byte-identical, `cmp`), slides `build/slides_v2/04_software.html` (19), `05_feasibility.html` (20), `06_time_budget.html` (21), `06z_references_background.html` (22), `07_references.html` (23), `08_thanks.html` (24), with their `data-notes`; `sample/deck.pdf` pages 19–24 (rendered). Every PDF page rendered with `pdftoppm` and looked at. No file other than this report was changed.

## MUST-FIX

**M1. Table 2 (page 10): a stray header row prints above the caption.**
- What is on the page: the top of page 10 shows a ruled row "Parameter | Meaning | Fitted value", then "Table 2. Fitted parameters of the temperature model, 2022–2024.", then the same header row again, then the rows. (Not in my sections, but it is a whole-document layout error.)
- Cause: `\needspace{6\baselineskip}` (proposal.md line 223) is too small for the table, so the longtable starts at the foot of page 9, breaks at once and prints its repeated header (`\endhead`) on page 10 before the first-page caption and header.
- Suggested correction: line 223, `\needspace{6\baselineskip}` → `\needspace{14\baselineskip}`. Tested on a copy in /tmp with `make_final.sh`'s pandoc command: the stray row disappears, the PDF is still 22 pages, and the text of every other page is unchanged (`pdftotext` diff shows only the three removed lines), so the TOC/LoF/LoT page numbers stay correct.

## SHOULD-FIX

**S1. Section 7.2 overstates what Islam et al. (2021) can be compared with.**
- Sentence: "To handle this risk, I will compare the predicted mosquito peaks with published larval surveys of Dhaka (Islam et al., 2021) and with the dengue data."
- Evidence (the paper, mdpi.com/2073-4433/12/7/905): the vector data are larval indices (House, Breteau and Container Index) from DGHS entomological surveys "available only for seven years: 2002, 2003, 2004, 2005, 2009, 2012 and 2013", carried out "during the same period (monsoon season) of each year, namely during June–October", and "the entomological data did not cover adult Aedes mosquitoes". So: (a) "larval surveys" is the right kind of data; (b) they do not cover 2022–2024; (c) they cover June–October only, so they cannot place a yearly peak; (d) they measure the aquatic stage, while the document's predicted population is adult females.
- Suggested correction: "To handle this risk, I will compare the seasonal pattern of the predicted aquatic stage with the larval indices of the monsoon surveys of Dhaka, 2002–2013 (Islam et al., 2021), and the predicted mosquito peaks with the dengue data." (Or keep it shorter, but do not suggest the surveys show peaks in 2022–2024.) The slide 20 line "I will compare predicted peaks with Dhaka mosquito surveys and dengue data" has the same issue; the notes could say "larval surveys, 2002–2013, monsoon months only".
- Section 2.1's description ("related temperature, rainfall and humidity to mosquito larval indices and to dengue cases") is correct: the paper uses monthly mean temperature, relative humidity, rainfall and one-month-lagged rainfall.

**S2. References: the document and the reference slides do not list the same sources.**
- In the document list but on neither reference slide (22, 23): DGHS (2022–2024), Hasan et al. (2024), Hasan et al. (2025), Higham (2001), Kloeden & Platen (1992). All five are cited in the document text (Sections 1.2, 4.2, 5.3, Figure 3; 1.2; 1.2, 4.2; 5.4.3; 5.4.3). DGHS does appear on slides as a source line (slides 03d, 03i, 03j2); Hasan, Higham and Kloeden & Platen appear nowhere on the slides (the Euler–Maruyama slide 03k3 cites no source).
- On slide 22 but not in the document: Vasilakis et al. (2011), "Fever from the forest…", Nature Reviews Microbiology 9(7), 532–541. It is not cited anywhere in the document text, so leaving it out of the document list is correct; it is slide-only (slide 03b).
- Related mismatch: the document attributes "321,179 cases and 1,705 deaths" (2023) to Hasan et al. (2025) (Sections 1.2, 4.2), while slide 03i attributes the same numbers to "DGHS Bangladesh".
- Suggested correction: either add Hasan et al. (2025) (and, if wanted, Hasan 2024, Higham 2001, Kloeden & Platen 1992, DGHS) to the reference slides and change the slide 03i source to Hasan et al. (2025), or state in the change register that the slides carry only a short reference list by design. Within the document itself the list is complete: all 17 cited works are listed and every listed work is cited.

## MINOR

**m1. "All computations will run on a laptop" vs Google Colab (Section 7.1 vs Table 4).** Table 4 lists "Jupyter, Google Colab" to "run each step"; Colab runs in the cloud, and Colab and GitHub are free but not open-source. Suggest: "All computations will run on a laptop with 32 GB of RAM and an NVIDIA RTX 5080 laptop GPU, using free Python tools; the notebooks can also be run in Google Colab." (Slide 20 has the same wording.)

**m2. "the model parameters are taken from published studies" (Section 7.1, Data availability).** The temperature-model parameters were fitted to the Dhaka data (Table 2); only the mosquito-model parameters come from a published study (Vaidya and Wang, 2022). Suggest: "…and the mosquito model parameters are taken from a published study (Vaidya and Wang, 2022)." (Slide 20 has the same wording.)

**m3. Laptop specification written twice (Section 6 and Section 7.1), against rule E1.** The slides also repeat it (19 and 20), so the document matches the slides. If wanted, 7.1 could say "on the laptop described in Section 6".

**m4. Table 4, Step 4 tool.** "Run the trained models to predict the mosquito population…" with NumPy only: the trained MINN is a PyTorch network (`research_steps/S08_minn_mosquito/step_code.py` imports torch). Suggest "NumPy, PyTorch" (slide 19 too), or keep it if the step is meant to use only the mosquito simulations.

**m5. Reference style: "et al." inside the reference list** (Hasan 2024, Hasan 2025, Lambrechts 2011, Mordecai 2017), while Carrington 2013 lists all five authors. APA 7 lists up to 20 authors. Optional.

**m6. Table 6: "SDSU Student Symposium preparation" wraps to two lines** in the task column (page 16). Optional: widen the first column or shorten to "Symposium preparation".

**m7. Slide-only spelling (not in the document):** slide 19 text and notes use "Summarise" and "Visualise" (British); the document correctly has "summarize" and "visualize". US spelling would be "Summarize", "Visualize".

## Confirmed

**Same as the slides (question 1)**
- Section 6 opening and every cell of Table 4 match slide 19 and its notes (Python, rerun from raw data; HP Omen 16 Max, 32 GB RAM, NVIDIA RTX 5080 laptop GPU; Data: pandas, Matplotlib; Step 1: NumPy fit and simulate paths; Step 2: PyTorch build/train, SciPy test; Step 3: NumPy; Step 4: NumPy; Results: Matplotlib, Jupyter, Colab; Git and GitHub). "is written, or will be written" in the document is a correct tense refinement of the slide's "is written".
- Section 7.1: the six feasibility items (resources, time constraints, data availability, ethical considerations, research environment, practical impact) match slide 20 and its notes in the same order and meaning. Section 7.2: the one risk (no mosquito count data for Dhaka) and its handling match slide 20 (see S1 for content accuracy).
- Section 7.3 and Table 5 match slide 21 and its notes: Fall 2026 completed 4 / 6 / 5 weeks; Spring 2027 4/36, 2/18, 3/27, 3/27, 2/18; total 14 weeks, 126 hours at 9 h/week; spring break 29 March – 2 April 2027 (Table 5 caption); "We plan to publish the work as a paper"; step 5 dengue model if time allows (Table 5 last row, 7.4 item 5, written conditionally per B4).
- References slides 22–23 entries that are also in the document agree in authors, year, title, journal, volume, issue and pages (journal abbreviations PNAS and "DCDS – B" on slides are acceptable short forms).
- Slide 24 (Thank you) has no document counterpart, as expected.

**Correct (question 2)**
- Sums: 4+2+3+3+2 = 14 weeks; 36+18+27+27+18 = 126 hours = 14 × 9.
- Gantt Table 6 agrees month by month with the bar positions on slide 21 (`06_time_budget.html` comment and `data-w`): topic finding 21 Aug–20 Sep (Aug, Sep); background 21 Sep–1 Nov (Sep, Oct; one day in Nov); step 1 2 Nov–6 Dec (Nov, Dec); MINN 18 Jan–14 Feb (Jan, Feb); symposium prep 15–26 Feb (Feb); mosquito model 1–21 Mar (Mar); final results 22–28 Mar and 5–18 Apr (Mar, Apr), split by spring break 29 Mar–2 Apr, so "falls within step 4" is right; paper 19 Apr–2 May (Apr, May). Weekdays and week offsets checked with Python (all start on Mondays, end on Sundays/Fridays as stated).
- Spring break 29 March – 2 April 2027 matches the SDSU Registrar's Spring 2027 calendar (registrar.sdsu.edu/calendars/academic/spring-2027: spring recess 29 Mar–2 Apr 2027; classes 21 Jan–5 May 2027). The plan starts the MINN work on 18 Jan, three days before classes; this is not a contradiction.
- Laptop: HP Omen 16 Max, 32 GB RAM, RTX 5080 laptop GPU matches the user's saved hardware profile (from memory, not from a repo file; the repo has no separate hardware record).
- Tools match the code: `research_steps/` imports numpy (41 files), matplotlib (21), torch (11; MINN learners in `plugins/learner/`, S07, S08), scipy (`scipy.stats` t-test in `plugins/learner/base.py` `c8_test` and S08, i.e. "test its predictions"), pandas (S01, S02, S03, S04, S06, S08, S09d). Mosquito simulation (S04, `plugins/mosquito/vaidya_wang_allen.py`) uses NumPy.
- All 15 DOIs resolve in Crossref and match author list, year, title, journal, volume, issue and pages/article number: Alaton 2002 (9(1), 1–20); Allen 2017 (2(2), 128–142); Benth & Šaltytė-Benth 2005 (12(1), 53–85); Carrington 2013 (8(3), e58824); Hasan 2024 (61(2), 345–353); Hasan 2025 (153, e3); Higham 2001 (43(3), 525–546); Islam 2021 (12(7), 905); Kloeden & Platen 1992 (Springer); Lambrechts 2011 (108(18), 7460–7465); Lenz 2027 (493, 118135; print March 2027); Mordecai 2017 (11(4), e0005568); O'Leary 2022 (468, 111466); Sharmin 2015 (9(7), e0003901); Vaidya & Wang 2022 (27(1), 393–420). WHO fact sheet date 21 August 2025 confirmed on who.int.
- Citations: all 17 works cited in the text are in the list and all 17 listed works are cited; alphabetical order correct.
- Front matter: title page (no number), Abstract ii, Table of Contents iii, List of Figures and List of Tables iv; arabic numbering 1–18 from Section 1; running header "COMP 797 Project Proposal / A. A. Karve" on pages 1–18 only. Every TOC, LoF and LoT page number matches the page where the heading or caption actually is (checked with `pdftotext` for all 31 headings, 5 figures and 6 tables).
- Sections 6 (p. 13), 7 (p. 14) and References (p. 17) each start on a new page. No overflow, no orphan headings, no broken tables other than M1. The blank lower halves of pages 13, 14 and 16 come from the required new-page starts and `\needspace`, and are acceptable.
- Numbering: Figures 1–5 and Tables 1–6, in order. Every cross-reference points to the right place: Figure 1 (2.4), Figure 2 (4.1), Figure 3 (5.3, twice), Figures 4 and 5 (5.4.4); Tables 1–6 each referenced in their sections; "Sections 1.3 and 1.4" (2.1), "Section 5.4" (3.2 item 1, 7.4 item 1), "Section 2.1" (5.1), "Section 1.2" (5.3), "Section 7.3" (7.1); Eq. (1) (Figure 2 caption), Eq. (3) (5.4.1, 5.4.2, 5.4.3). Section 1.5's roadmap (Sections 2–7) is correct.
- Words and tense in Sections 6–7: future tense for planned work, past tense for completed step 1 (7.4 item 1), "I" for Anusha's own work (7.2), "we" for the joint plan (7.3); US spelling ("summarize", "visualize", "modeled"; "modelling" only inside original British titles of Alaton, Benth and the journal Infectious Disease Modelling); no "BSDE" anywhere in the document or slides_v2; no "guessed".

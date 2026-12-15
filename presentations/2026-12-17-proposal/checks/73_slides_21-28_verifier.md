# Verifier report: slides 21–28 (round 1, 15 Dec 2026)

Fresh-context verifier (DECISIONS H3). Nothing was fixed. Checked: slide text and data-notes in build/slides/21–28, checks/sources_slides_21-28.md, document/proposal.md, DECISIONS (P4, P8, P14, P19, P30–P34, G9, H1–H6), PROPOSAL_RULES, SLIDE_GUIDE, content_map, literature_review, requirements.txt, research_steps (run.py, README, step code, manifests), professor's requests tracker. New screenshots at 1920×1080: /tmp/v73/slide_21.png … slide_28.png (preview_slides.py, `env -u RESEARCH_QUICK`; no console errors, nothing outside the slide). The old set /tmp/s21 had no slide_28.png. References were checked against Crossref by DOI. SDSU dates come from the Registrar's Spring 2027 calendar (registrar.sdsu.edu/calendars/academic/spring-2027).

Format: slide · exact text · problem · evidence · severity.

## Must-fix

1. **Slides 24 and 26, and the document · whole time plan (weeks, hours, dates)** · The deck and the written proposal give two different plans. Every number that differs:
   - Hours per week: slides "about 10 hours of work per week" (24 notes); document 135 h / 15 weeks = 9 h/week.
   - Total weeks: slide 17; document 15.
   - Total hours: slide 170 (190 with step 5); document 135.
   - Step 1: slide 2 wk / 20 h; document 2 wk / 18 h.
   - Step 2: slide 3 wk / 30 h; document 4 wk / 36 h.
   - Step 3: slide 3 wk / 30 h; document 3 wk / 27 h.
   - Step 4: slide 3 wk / 30 h; document 3 wk / 27 h.
   - Report and presentation: slides have two rows, "Final report" 4 wk / 40 h and "Final presentation" 2 wk / 20 h (6 wk / 60 h); the document has one row, "Final report and presentation" 3 wk / 27 h.
   - Step 5: slide "(2)" weeks and "(20)" hours; document "remaining time" and "–".
   - Total label: slide "Total, January–May 2027"; document "Total (steps 1–4)". The document's label is wrong on its own terms, because its total also counts the report row.
   - Gantt, step 4: slide bar 16 Mar–5 Apr (mostly March); document ■ in April only.
   - Gantt, step 3: slide 23 Feb–15 Mar; document March only.
   - Gantt, step 5: slide dashed bar 6–19 Apr only; document □ in April and May.
   - Gantt, report and presentation: slide bars 6 Apr–3 May and 4–17 May; document April–May.
   - Row names: the document uses "Step 1: complete the temperature model", "Step 4: combined temperature and mosquito model" and, in its Gantt, "Step 3: mosquito model" and "Step 4: combined model". The slides use the P34 names. PROPOSAL_RULES D3 says the same name is used for the same thing.
   Evidence: build/slides/24_time_budget.html, 26_gantt.html; document/proposal.md "Time budget" and "Gantt chart"; PROPOSAL_RULES A3, C3. · must-fix (one plan must be chosen and used in both).

2. **Slides 24 and 26 · all weeks, hours and dates** · The plan has not been approved. content_map.md "Points to settle with Anusha" item 2 still lists "the dates and hours for the time budget and the Gantt chart" as open. Row 26 and row 28 say "to be agreed". sources_slides_21-28.md marks every row "PLAN … proposed by the doer". The 10 h/week figure has no source anywhere in the repo. Evidence: notes/proposal/content_map.md; checks/sources_slides_21-28.md (slide 24 table). · must-fix (Anusha must approve the exact numbers before they go on a slide).

3. **Slides 24 and 26 · "Final presentation — 2 — 20" / bar 4–17 May; notes "end in mid-May (17 May 2027)"** · The planned final presentation runs past the end of the SDSU term. Spring 2027 last day of classes is 5 May, final exams are 6–12 May, the College of Graduate Studies commencement is 13 May, and the semester ends 21 May. A presentation that ends on 17 May falls after graduation. Spring recess (29 Mar–2 Apr) also falls inside the step 4 bar (16 Mar–5 Apr), and the plan does not account for it. Evidence: SDSU Registrar, Spring 2027 academic calendar; bar `left:81.457%;width:9.272%` = 4–17 May. · must-fix.

4. **Slide 27 · reference list vs citations shown on other slides** · Three papers are printed on earlier slides but are missing from References:
   - Islam et al. 2018 (slide 12, on screen). Slide 27 has only Islam et al. 2021, so the slide 12 citation points to the wrong paper.
   - El Moustaid and Johnson 2019 (slide 12, on screen).
   - Allen 2017 (slide 18, on screen).
   Five more are cited in the slide 13 speaking notes and are also missing: Rahman 2020, Vaidya et al. 2018, Taghikhani and Gumel 2018, Lu 2021, Viet Cuong 2024. The other way round, Mordecai 2017, Lambrechts 2011, Carrington 2013, Liu-Helmersson 2014 and Islam 2021 appear on slide 27 but are cited only in the slide 13 notes, never on a slide. Evidence: grep of build/slides/12_known.html, 13_previous.html, 18_step3_mosquito.html (visible text vs data-notes). Slides 05–11 were not in build/slides, so their citations could not be checked. · must-fix for the 3 on-screen papers. Recheck once slides 05–11 exist.

5. **Slide 22 · "Doer — does the work" (notes: "The doer, verifier and supervisor are separate AI-assistant (Claude) sessions")** · This contradicts the deck's own rule. PROPOSAL_RULES B3 says "I" = Anusha's own work (data preparation, code, runs, figures, writing), but the notes say an AI session is the doer that "does the work". On the slide, the committee is likely to read "Doer" as the student. The written document (Software methodology) does not mention AI sessions at all. The deck and the document must give the same, accurate account. How to word it is Anusha's decision, and she may want to check it with her advisor. Evidence: 22_workflow.html data-notes; CLAUDE.md "Three roles"; PROPOSAL_RULES B3; document/proposal.md line 119. · must-fix (decision needed; neutral, accurate wording in both places).

## Should-fix

6. **Slide 24 notes · "Planned weeks start on 19 January 2027, the first day of Spring 2027 (DECISIONS P4)"** · The citation is misleading. P4 says "Finish the whole project before winter break ends (Spring 2027 starts 19 Jan)", and P14 puts all research before 17 Dec. P4 supports the date only, not a plan that runs January–May. The date itself is right: the semester begins 19 Jan, and classes start 21 Jan. Evidence: DECISIONS P4, P14. · should-fix (cite P4 for the date only, or cite the Registrar).

7. **Slides 24 and 26 · step 5 "(2) (20)", 6–19 Apr, at the same time as the final report** · During 6–19 April the plan stacks step 5 (10 h/week) on the final report (10 h/week), which makes about 20 h/week. That breaks the "about 10 hours per week" assumption. Evidence: 24 notes; 26 bars (dengue 62.914%, report 62.914%). · should-fix.

8. **Slide 24 · "Total, January–May 2027 — 17 — 170"** · The slide does not say that step 5 is left out of the total. Only the notes say "without step 5". A reader may add the (2) and (20). Evidence: 24_time_budget.html. · should-fix (minor wording, e.g. "Total without step 5", once Anusha approves).

9. **Slide 23 · "Computing — a laptop is enough"** · This is an inference. The repo records CPU-only runs on a 2-core cloud container (S07 2,548.5 s and 3,004.9 s), not a run on a laptop. The sources file itself says "the repo does not record a run on a laptop". The document says something different again: "an earlier version of the temperature network trained in about 20 seconds per run". Evidence: figures/S07_minn_temperature/*/manifest.json; sources_slides_21-28.md slide 23 row; document/proposal.md line 125. · should-fix (record a laptop run, or say "a CPU is enough"; make the document match).

10. **Slide 23 · "No mosquito count data" / "Dengue data are hospital admissions"** · These repeat facts already shown on slide 14 ("Mosquito counts none"; "Daily dengue hospital admissions") and slide 19 ("No mosquito counts for Dhaka … smooth temperature"). PROPOSAL_RULES E1 and E5 say each fact appears in one place only. Risk rows may point back to earlier slides, but here they restate them. Evidence: 14_data.html, 19_step4_combined.html. · should-fix (Anusha decides whether risk rows count as pointing back).

11. **Slides 21–28 vs content_map.md** · The content map was not updated for these slides. Its rows 23–30 still use the old numbers. Row 25 lists "weekly meetings with the advisor, most methods already tested", not the risk table now on slide 23. Row 30 lists "lab, committee, funding", while slide 28 has advisor and committee only. PROPOSAL_RULES E2 says a new item is added to the map before it goes on a slide. · should-fix.

12. **Slide 27 vs document reference list** · The two lists do not match.
   - Liu-Helmersson et al. 2014 is on slide 27 but missing from the document's reference list.
   - O'Leary, Paulson & Mesbah 2022: the slide gives *J. Comput. Phys.*, but the document gives "arXiv:2109.01621". Crossref shows the journal version, J. Comput. Phys. 468, 111466 (2022), so the slide is correct and the document should give the journal.
   - The document lists Allen 2017, El Moustaid 2019, Hasan 2025, Islam 2018, Lu 2021, Rahman 2020, Vaidya et al. 2018 and Viet Cuong 2024, which are not on slide 27 (see item 4).
   Evidence: document/proposal.md References; Crossref 10.1016/j.jcp.2022.111466. · should-fix.

13. **Slide 26 · label "4 Temperature and mosquito models combined"** · The label is wider than its column (scrollWidth 814 px vs 806 px). Its text ends at x = 929 px, past the left edge of the chart (922 px), so it touches the month axis line. Evidence: DOM measurement in the built deck (sample/opening.html). · should-fix (visual).

14. **Slide 25 notes · "Each stage builds on the one before it"** · This is not true for stage 3. The mosquito model uses the step 1 temperature model, not the step 2 MINN (P34: "no MINN" in step 3). The document puts it correctly: "each stage starts when the one before it is complete". · should-fix.

15. **Slide 28 · "My committee members"** · No names are given. P32 says "names from Anusha", and the timeline (docs/07 item 52) says "committee to be picked now". The slide is correct not to invent names, but Anusha needs to supply them before 17 Dec. · should-fix.

16. **Slides 21, 22 and 23 notes · "We will keep using the same tools", "We will use this workflow for every step", "In Spring 2027 we will complete and check them"** · Under PROPOSAL_RULES B3, code, runs and tools are Anusha's own work, so these should say "I". "What we will do" on slide 23 is fine for joint decisions such as confirming the data provider. · should-fix.

## Minor

17. **Slide 21 notes · "NumPy, SciPy and pandas: reading the Dhaka data, fitting the temperature model, simulating …"** · The fitting uses NumPy (np.linalg.lstsq in S02). SciPy is used only for the t-test (S07 and S08 `scipy.stats.ttest_ind`). The document says this correctly: "SciPy for statistical tests". The sources file also says `pandas` is imported in "S01–S10 step_code.py". In fact pandas appears in S01, S02 and a few other files, not in all of them. · minor.

18. **Slide 21 / requirements.txt** · The settings file tracks.yaml is read with PyYAML (`import yaml` in research_steps/common.py), but PyYAML is not in requirements.txt. This does not affect the slide text, but the slide's source list is incomplete. · minor.

19. **Slide 21 notes · "Matplotlib: every figure"** · The PDFs are made with reportlab (12 imports in tools/), and the slide figures are drawn in HTML/SVG. Matplotlib makes the repo's result figures. "Every figure" overstates it. · minor.

20. **Slide 27 · "Lenz, Gan, Wang & Vaidya 2026" and "Vaidya & Wang 2021"** · Both years are online-first years. Crossref dates the issues 2027 (JCAM 493, 118135) and 2022 (DCDS-B 27, 393–420). This is consistent with the document and the repo, so nothing has to change, but expect the question. The other 11 references matched Crossref on authors, year and journal: Alaton 2002, Benth 2005, Carrington 2013, Hasan 2024, Islam 2021, Lambrechts 2011, Liu-Helmersson 2014, Mordecai 2017, O'Leary 2022, Raissi 2019, Sharmin 2015. · minor.

21. **Slide 27 · body text at size s16** · PROPOSAL_RULES F2 says body text is at least 20 pt. The reference list and the data line use the 16 pt (figure-label) size. This is likely acceptable for a reference slide, but it is a rule exception. The same applies to the slide 25 stage descriptions. · minor.

22. **Slide 27 notes · "each DOI checked on Crossref, 14 Dec 2026"** · The sources file says 14–15 Dec. · minor.

23. **Slide 24 · column heading "Step"** · The "Final report", "Final presentation" and "Total" rows are not steps. · minor.

24. **Slide 23 · "Dengue data are hospital admissions — Use them in step 5 only"** · The action does not answer the risk (the data undercount infections). The document gives the reason: "this affects step 5 only". · minor.

25. **Slide 28 · "Acknowledgements"** · The US spelling "Acknowledgments" is more common, and the deck otherwise uses US spelling ("color", "modeling", "organized"). Both spellings are accepted. · minor.

26. **Slide 27 · "O'Leary" uses a straight apostrophe** · Typographic consistency (’). · minor.

## Checked and correct
- Slide 21: NumPy, SciPy, pandas, PyTorch, Matplotlib, Jupyter (nbformat and nbconvert in tools/build_step_notebooks.py), Colab (google.colab upload cell; docs/08), Git and GitHub (origin github.com/akarve1507/sdsu-research-2026-2027; 62 commits) are all used in the repo.
- Slide 22: tracks.yaml as the single settings file; run.py ORDER and rerun-downstream logic; results in figures/<STEP>/<track>/ with an archive; notebooks rebuilt by tools/build_step_notebooks.py; tools/verify_notebooks.py exists; every S box has README, step_code.py and checks/; doer, verifier, supervisor and "nothing to GitHub until the supervisor confirms" match CLAUDE.md and H3.
- Slide 23: the data file exists (1,096 days); all runs are CPU only, the longest is S07 at under 1 hour, and the others take 0–148 s. "Steps 1–4 first versions in the repository" is true: step 1 = S01–S03; step 2 = S07; steps 3 and 4 = S04, which drives the A/M model with the stochastic temperature model, plus S05 and S06. The repo also holds first versions of step 5 (S09, S09c–e, S10), which the slide does not claim. The risk rows match P31, D6, G2, P19 and P34.
- Slides 24 and 26, internal arithmetic: 2+3+3+3+4+2 = 17 weeks; 19 Jan + 119 days = 17 May; 20+30+30+30+40+20 = 170 h. Every Gantt bar position equals (day of year − 1)/151 and every width equals days/151; month widths are correct (31/28/31/30/31). The bars match the dates in the notes.
- Slide 25 matches P34: no MINN in step 3; dengue (step 5) is dashed and "if time allows".
- Rules: "BSDE" and "guessed" do not appear in slides 21–28. Speaking-note times add up to 11.5 min, the same as content_map rows 23–30. Slide 26 notes give both axes.
- Spelling and grammar: no errors found in the visible text.

## Counts
must-fix 5 · should-fix 11 · minor 10

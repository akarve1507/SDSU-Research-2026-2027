# 111 Verifier: Sections 6 and 7 against slides 19–21 (2026-12-18)

Files: document/proposal.md (lines 276–377), proposal.pdf = COMP797_Proposal_Karve.pdf (cmp identical, 20 pages).
Sources: build/slides_v2/04_software.html, 05_feasibility.html, 06_time_budget.html (text, data-notes, bar comment lines 66–68); notes/proposal/PROPOSAL_RULES.md A1, B1–B4; archive/v8_before_final_2026-12-17/proposal_before_sec6_7_slide_match.md.

## MUST-FIX

1. **7.4 Development stages: the items are not full sentences and have no tense.** Each item after the bold label is a fragment ("Fitted to the daily data …", "A MINN that learns …", "A temperature-driven stochastic mosquito model …", "The predicted mosquito population …", "A full dengue model compared …"). This breaks Anusha's "full meaningful sentences" rule and B2 (planned stages in future tense) and B4 (step 5 conditional). Proposed wording:
   1. Stochastic temperature model (completed in Fall 2026). I fitted the model to the daily data of Dhaka for 2022–2024 and checked it against the observed temperatures (Section 5.4).
   2. MINN for temperature. A MINN will learn the temperature model by moment matching.
   3. Mosquito model. A temperature-driven stochastic mosquito model with random life events will be built.
   4. Final results. The mosquito population and dengue risk in Dhaka will be predicted, and the effect of the randomness in temperature on them will be measured.
   5. Dengue model (if time allows). If steps 1–4 are finished in time, a full dengue model will be built and compared with the hospital cases of Dhaka.
2. **Table 5 splits across pages 13–14** (rows Step 4, Paper, Spring total, Step 5 fall on page 14 under a repeated header). The earlier version had `\needspace{6\baselineskip}` before the table; it was removed. Keep the table on one page (for example `\needspace{14\baselineskip}` before it, or let it start on page 14). Recheck TOC/LoT page numbers afterwards (7.3 and Table 5 currently p. 13).
3. **Section 6 describes planned work in the present tense** (B1/B2): "NumPy is used … to simulate the stochastic mosquito model. PyTorch is used to build and train the MINN, and SciPy to test its predictions." Steps 2–4 are not done and the document shows no runs of them. Use future tense for the planned steps, e.g. "NumPy will be used to simulate the stochastic mosquito model and to predict the mosquito population and dengue risk; PyTorch will be used to build and train the MINN, and SciPy to test its predictions." (Data reading and Step 1 can stay present/past.)

## MINOR

1. Gantt (Table 6): the "May" header sticks out about 1.5 mm beyond the right end of the table rules (seen at 200 dpi, page 14); the Mar and Apr columns are also narrower than the others. Narrow the Task column or the column padding.
2. Gantt row "Symposium preparation" vs Table 5 "SDSU Student Symposium preparation": use the same name.
3. 7.1 opening sentence "The project can be completed with the available resources and within the available time." is not on slide 20 (a summary claim). Acceptable as a lead-in; remove if the "exactly the slide content" rule is applied strictly.
4. Section 6 paragraph after Table 4 repeats the table almost word for word (no new information, nothing wrong). Optional: shorten or drop one of the two.
5. Section 6 omits the slide note detail for Step 4 "run the trained models"; the table says only "Predict the mosquito population and estimate the dengue risk". Optional: "Run the trained models to predict …".
6. 7.2 calls Islam et al. (2021) "published mosquito surveys of Dhaka"; Section 2.1 describes the same study as using "mosquito larval indices". Consistent in substance; "published larval surveys of Dhaka" would match Section 2.1 and the earlier version exactly.
7. 7.3 "The work is planned to be published as a paper." is correct; the slide note's active form "We plan to publish the work as a paper." (B3 "we" = Anusha and Prof. Vaidya) reads more naturally.
8. 7.4 stage 4 does not say that the MINN will also learn the mosquito model (Section 3, objective 2: "in step 4, the mosquito model built in step 3"). Not on slide 21, so not required; mention only if Section 3 consistency is wanted.

## Checked and correct

- Slide 19 content all present: Python, rerun from raw data, laptop (HP Omen 16 Max, 32 GB RAM, RTX 5080 laptop GPU), all seven stages with tasks and tools (pandas, Matplotlib, NumPy, PyTorch, SciPy, Jupyter, Colab, Git, GitHub). No removed architecture paragraph remains.
- Slide 20: all six feasibility items and the one risk present; no limitations paragraph.
- Slide 21: Fall weeks 4/6/5; Spring 4/2/3/3/2 = 14 weeks, 36+18+27+27+18 = 126 hours, 9 h/week (each row = weeks x 9); spring break 29 Mar – 2 Apr 2027 in caption; "falls within step 4" agrees with the slide bars (step 4 = 22–28 Mar and 5–18 Apr); paper plan; step 5 if time allows. No dates column, no completion criteria, no "journal manuscript".
- Gantt months agree with the previous dated plan and the slide bars: topic Aug–Sep, literature Sep–Oct, step 1 Nov–Dec, step 2 Jan–Feb, symposium Feb, step 3 Mar, step 4 Mar–Apr, paper Apr–May.
- Order in 7 follows A1: Time budget, Development stages, Gantt chart.
- Cross-references: "Section 7.3" = Time budget; "Section 5.4" = Preliminary results (validation in 5.4.4).
- References: all 17 entries cited in the text; every citation listed; Islam et al. (2021) cited in 2.1, 5.1 and 7.2 and listed.
- PDF: Section 6 starts at top of page 16 (p. 12), Section 7 at top of page 17 (p. 13). TOC: 6 → 12, 7/7.1/7.2/7.3 → 13, 7.4/7.5/References → 14, all correct. List of Tables: Table 4 p. 12, Table 5 p. 13, Table 6 p. 14, captions match.
- US spelling ("summarize", "visualize", "modeled"); no British forms in the document text; no "BSDE"; "I" used only for Anusha's own work (7.2).

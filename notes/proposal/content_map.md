# Proposal content map (DRAFT v3, 14 Dec 2026)

v4 (14 Dec, DECISIONS P32): Anusha added an Outline slide (after the Abstract) and an Acknowledgements slide (last), from Audrey Oliver's 2023 deck. Final numbering when the slides are built: 1 Title, 2 Abstract, 3 Outline, 4 Dhaka opening, 5 temperature and the mosquito life cycle, 6 the gap (opens with the question), ... 27 References, 28 Acknowledgements.

v3 (DECISIONS P31): slide 3 is the Dhaka opening (map, clock, daily temperature and weekly hospital admissions, total); old slide 5 is merged into it; the research question opens slide 6.

v2: Anusha (14 Dec) chose to show only one result, step 1 fits the Dhaka data (slide 15); the other results are dropped and those slides describe methods only. Slide numbers and times are redone when the slides are built.

One row per slide. Every item lives on one slide only (PROPOSAL_RULES E1). Numbers are filled in from the sources when the slide is built, and checked by the verifier. Tense: P = past (done, reported), F = future (plan). Times in minutes; total 50.

| # | Section (template, exact) | Slide title (the takeaway) | Content (one idea) | Tense | Source in the repository | Min |
|---|---|---|---|---|---|---|
| 1 | Title and Abstract | Title | Title, Anusha A. Karve, advisor Prof. Naveen K. Vaidya, COMP 797, SDSU, 17 Dec 2026 | – | – | 0.5 |
| 2 | Title and Abstract | Abstract | One proposal sentence; chart: real daily temperature, seasonal part, one marked day of randomness; plan line steps 1–4 (no dengue, no section label); the full abstract paragraph goes in the written proposal | P/F | S01, S02, DECISIONS P32 | 1.5 |
| 2b | Title and Abstract | Outline | The 9 sections of the template, in order (a road map, no extra text) | – | CSRC template | 0.5 |
| 3 | Introduction | (the date is the title) Dhaka opening | Map of Dhaka city; clock 2022–2024; city colour = daily mean temperature; dots = weekly dengue hospital admissions; timeline of both with the 8,059 peak; total about 188,000 | P (data) | S01 daily_data.csv; assets/dhaka_city_thanas.geojson; build/build_opening.py | 2.5 |
| 4 | Introduction | Temperature drives the mosquito life cycle | How temperature sets egg laying, development, death and biting (diagram, no equations) | – | Vaidya and Wang; S04 README | 1.5 |
| 5 | Introduction | MERGED into slide 3 (daily temperature is in the opening's timeline) | – | – | – | 0 |
| 6 | Problem statement and proposed solution | The gap | Opens with the question "How does day-to-day randomness in temperature change the mosquitoes behind these waves?"; mosquito models use smooth temperature; randomness and its effect on mosquitoes are not studied for Dhaka; neural networks guided by these models are new here | – | docs, reading notes | 2 |
| 7 | Problem statement and proposed solution | Our idea: one linked pipeline | Interactive pipeline: random temperature → mosquito model → MINN → (dengue) | F | flowchart docs/00 | 2 |
| 8 | Objectives (general and specific) | General objective | Predict mosquito numbers in Dhaka from a random temperature model, with a math-model-guided neural network | F | DECISIONS G9, P19 | 1 |
| 9 | Objectives (general and specific) | Specific objectives | Step 1 stochastic temperature model; step 2 MINN for the temperature model (loss = model + data; moment version as in SPINODE); step 3 stochastic mosquito model without dengue, no MINN; step 4 temperature and mosquito models combined to predict the mosquito population (no mosquito count data); step 5 dengue if steps 1–4 are finished in time (Anusha's notes) | F | DECISIONS P19, P30 | 2 |
| 10 | Justification and importance | Why randomness matters | The reason in words, no number: a random temperature may change mosquito numbers compared with a smooth curve | F | – | 1.5 |
| 11 | Justification and importance | Why it matters for Dhaka | Health burden, early warning, a method that can be reused for other cities | – | literature | 1.5 |
| 12 | Problem background | What is known | Temperature-driven mosquito models (Vaidya and Wang), dengue temperature curves (Mordecai et al.), neural networks guided by equations (Lenz et al., SPINODE) | P | reading notes, references | 2 |
| 12b | Problem background | Previous approaches and ours | Five groups of prior work (statistical climate–dengue in Dhaka; temperature and mosquito biology; temperature-driven models with smooth temperature; stochastic temperature models; neural networks with equations) and what we do differently; from notes/proposal/literature_review.md | P | literature_review.md | 2 |
| 13 | Problem background | Data | What the data are, not the plots (shown on slide 3): sources (DGHS dengue press releases; historical weather data for Dhaka), columns (mean, max, min temperature), 8 days missing, 2024 kept as the test year; no mosquito counts in the data (said openly, with how the mosquito model will be checked instead) | P | S01, DECISIONS P31 | 1.5 |
| 14 | Problem background | Step 1: the random temperature model | Equations built term by term (sin/cos form), both versions (one wave, two waves) | P | docs/02, S02 | 2.5 |
| 15 | Problem background | Step 1: it covers the data | Interactive simulator: random paths and the 95/90/85% bands against the data; share of days covered | P | S03 | 2 |
| 16 | Problem background | Step 2: MINN for temperature | Method only: what MINN is; loss = model + data; how it will be checked (best-fit line, t-test) | F | – | 2.5 |
| 17 | Problem background | Step 3: the mosquito model | Equations (A, M) and the four events; random version | P | S04 README | 2 |
| 18 | Problem background | Step 3: mosquitoes under random temperature | DROPPED (result) | – | – | 2 |
| 19 | Problem background | Step 4: which randomness matters | Method only: how we will split the effect of each noise source (no result) | F | – | 2 |
| 20 | Problem background | Step 4: temperature + mosquito combined | Method only: the stochastic temperature model drives the stochastic mosquito model to predict the mosquito population; no mosquito counts, so how it is checked (no result) | F | Anusha's notes | 2 |
| 21 | Problem background | Step 5, first look (if time) | DROPPED (result); step 5 stays only as the plan in Objectives, Development stages and Gantt Chart | – | – | 1.5 |
| 22 | Problem background · Research fields | Where this work sits | Stochastic differential equations, population biology, scientific machine learning, epidemiology (one map) | – | – | 2 |
| 23 | Software methodology | Tools | Python (NumPy, SciPy, PyTorch, Matplotlib), Jupyter notebooks, Git and GitHub | P | repository | 1.5 |
| 24 | Software methodology | Workflow | Step boxes with fixed settings, automatic reruns, every result checked by a verifier and a supervisor before it is saved | P | research_steps/README, DECISIONS P8, H3 | 1.5 |
| 25 | Feasibility | Can it be done? | Data in hand, computing on a laptop, weekly meetings with the advisor, most methods already tested | P/F | – | 2 |
| 26 | Feasibility · Time budget | Time budget | Hours per step (table) | F | to be agreed | 2 |
| 27 | Feasibility · Development stages | Development stages | Steps 1 → 2 → 3 → 4 → (5), what each delivers | F | DECISIONS P19 | 2 |
| 28 | Feasibility · Gantt Chart | Gantt chart | Interactive timeline; step 5 dashed (if time) | F | to be agreed | 1.5 |
| 29 | References | References | Key papers | – | references | 0.5 |
| 30 | (after References; not a template section) | Acknowledgements | Advisor, lab, committee, funding (names to be given by Anusha) | – | Anusha | 0.5 |
| | | | | | **Total** | **49.5** (0.5 to place when the slides are built) |

## Points to settle with Anusha
1. (settled: only one result, slide 15)
2. Slides 26 and 28: the dates and hours for the time budget and the Gantt chart (the semester plan for completing steps 1–4 and step 5).
3. Slide 11: the health-burden numbers need sources (to be looked up and checked).

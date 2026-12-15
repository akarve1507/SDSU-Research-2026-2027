# Sources for slides 21–28 (doer check, 15 Dec 2026)

Every line of text shown on slides 21–28 | source in the repository | true?
"Planned" items are proposals for Anusha to confirm (marked PLAN). The speaking notes (data-notes) give the same sources.

## Slide 21 — Software methodology · Tools

| Text on slide | Source | True? |
|---|---|---|
| Software methodology · Tools (title) | CSRC template heading (notes/proposal/CSRC_thesis_proposal_template.pdf); PROPOSAL_RULES A2 | yes |
| Models and data: NumPy, SciPy, pandas | requirements.txt (numpy, scipy, pandas); `import numpy as np, pandas as pd` in research_steps/S01–S10 step_code.py; `from scipy import stats` in S07 step_code.py line 101 | yes |
| MINN: PyTorch | requirements.txt (torch); torch imported in research_steps/S07_minn_temperature and S08_minn_mosquito step_code.py | yes |
| Figures and notebooks: Matplotlib | requirements.txt (matplotlib); matplotlib imported in the step code | yes |
| Jupyter notebooks | tools/build_step_notebooks.py (nbformat, `jupyter nbconvert --execute`); notebooks/<STEP>/*.ipynb | yes |
| Google Colab | research_steps/README.md ("full code cells for Colab"); docs/08_how_to_run.md | yes |
| Version control: Git, GitHub | `git remote -v`: origin https://github.com/akarve1507/sdsu-research-2026-2027; 62 commits | yes |
| Python | all code is .py / Python notebooks (research_steps/, tools/, src/) | yes |

## Slide 22 — Software methodology · Workflow

| Text on slide | Source | True? |
|---|---|---|
| Software methodology · Workflow (title) | CSRC template; PROPOSAL_RULES A2 | yes |
| Run | row label | – |
| Settings file — tracks.yaml | research_steps/config/tracks.yaml header ("ONE place for every setting"); DECISIONS P8 | yes |
| Step boxes — one runner: run.py | research_steps/README.md; research_steps/run.py (ORDER, one runner for all steps); DECISIONS P8, P12 | yes |
| Results — saved for each step | figures/<STEP>/<track>/ (results.json, manifest.json); research_steps/README.md | yes |
| Notebooks — rebuilt from the steps | tools/build_step_notebooks.py; research_steps/README.md ("built by tools/build_step_notebooks.py"); CLAUDE.md item 4 | yes |
| Check | row label | – |
| Doer — does the work | CLAUDE.md "Three roles": "Doer (main Claude): does the work and saves it"; DECISIONS H3 | yes |
| Verifier — lists the problems | CLAUDE.md: verifier "checks the work independently … and writes a list of problems"; research_steps/*/checks/verifier_*.md | yes |
| Supervisor — confirms each fix | CLAUDE.md: supervisor "after the doer's fixes confirms each fix is correct and complete"; research_steps/*/checks/supervisor_*.md | yes |
| Git and GitHub — only after the supervisor | CLAUDE.md: "Nothing goes to GitHub until the supervisor confirms"; DECISIONS H3 | yes |

## Slide 23 — Feasibility · Can it be done?

| Text on slide | Source | True? |
|---|---|---|
| Feasibility · Can it be done? (title) | CSRC template heading "Feasibility"; SLIDE_GUIDE slide 23 | yes |
| Ready | heading | – |
| Data — Dhaka, 2022–2024, in hand | data/dhaka_weather_dengue_2022_2024.xlsx; figures/S01_data/common/daily_data.csv (1,096 days from 1 Jan 2022; build_opening.py assert) | yes |
| Computing — a laptop is enough | all runs on a CPU, no GPU (torch.cuda not available in the run environment, 2 CPU cores); figures/*/*/manifest.json "seconds": longest S07 2,548.5 s (one_wave) and 3,004.9 s (two_waves), i.e. under 1 hour; all other steps 0–148 s; docs/08: "free CPU is enough" | yes (inference: CPU-only runs of under 1 hour each; the repo does not record a run on a laptop) |
| Steps 1–4 — first versions in the repository | PROGRESS.md Done table (S01–S03 step 1; S07 step 2; S04, S05, S06 steps 3–4); research_steps/README.md status column | yes |
| Risk / What we will do | headings | – |
| Temperature data provider not yet confirmed — Confirm it before the final report | DECISIONS P31 ("provider still to be confirmed; audit B17"); literature_review.md "Gaps still open" | risk: yes; action: PLAN |
| Dengue data are hospital admissions — Use them in step 5 only | DECISIONS P31 (DGHS press releases, hospital admissions); P34 (dengue = step 5 only) | yes |
| No mosquito count data — Compare random and smooth temperature | DECISIONS D6, G2; docs/02 §1 "There are no mosquito counts"; S04 README (smooth run vs 200 random runs) | risk: yes; action: PLAN, based on the existing S04 smooth run |
| Time runs short — Stop after step 4 | DECISIONS P19, P30 ("step 5 only if steps 1–4 are finished in time"), P34; PROPOSAL_RULES B4 | yes |

## Slide 24 — Feasibility · Time budget (PLAN)

| Text on slide | Source | True? |
|---|---|---|
| Feasibility · Time budget (title) | CSRC template sub-heading | yes |
| Step / Planned weeks / Planned hours | headings; content_map.md row 26 "to be agreed" | PLAN |
| 1 Stochastic temperature model — 2 — 20 | step name DECISIONS P34; weeks/hours proposed by the doer (19 Jan–1 Feb 2027, ~10 h/week) | PLAN |
| 2 MINN for the temperature model — 3 — 30 | P34; proposed (2–22 Feb) | PLAN |
| 3 Stochastic mosquito model — 3 — 30 | P34; proposed (23 Feb–15 Mar) | PLAN |
| 4 Temperature and mosquito models combined — 3 — 30 | P34 ("temperature and mosquito models combined"); proposed (16 Mar–5 Apr) | PLAN |
| 5 Dengue, if time allows — (2) — (20) | P34 ("dengue only if time"); proposed (6–19 Apr, alongside the report) | PLAN |
| Final report — 4 — 40 | PROGRESS.md "Final project report, graduation Spring 2027"; proposed (6 Apr–3 May) | PLAN |
| Final presentation — 2 — 20 | proposed (4–17 May) | PLAN |
| Total, January–May 2027 — 17 — 170 | arithmetic: 2+3+3+3+4+2 = 17 weeks (19 Jan–17 May 2027); 20+30+30+30+40+20 = 170 h (step 5 not counted; 190 h with it) | yes (arithmetic); PLAN |

## Slide 25 — Feasibility · Development stages

| Text on slide | Source | True? |
|---|---|---|
| Feasibility · Development stages (title) | CSRC template sub-heading | yes |
| 1 Stochastic temperature model — temperature model checked against the data | P34 step 1; S03 temperature check | yes (future deliverable) |
| 2 MINN for the temperature model — network that predicts temperature | P34 step 2 (loss = model + data); S07 README | yes (future deliverable) |
| 3 Stochastic mosquito model — random model of aquatic and adult mosquitoes | P34 step 3; PROPOSAL_RULES D3 (A and M); DECISIONS G6; S04 README | yes (future deliverable) |
| 4 Temperature and mosquito models combined — predicted mosquito population | P34 step 4 ("to predict the mosquito population") | yes (future deliverable) |
| 5 Dengue — if time allows (dashed) | P34; P30 | yes |
| Expected outcomes: Code and results in the GitHub repository | CLAUDE.md save-and-verify workflow (push to main); git remote | yes (future) |
| Final report and presentation | PROGRESS.md "Final project report, graduation Spring 2027"; content_map.md row 27 ("written report/thesis") | yes (future) |

## Slide 26 — Feasibility · Gantt Chart (PLAN)

| Text on slide | Source | True? |
|---|---|---|
| Feasibility · Gantt Chart (title) | CSRC template sub-heading ("Gantt Chart") | yes |
| January … May; 2027 | x axis, 1 Jan–31 May 2027 (151 days; bar positions = day of year / 151) | yes |
| 1 Stochastic temperature model — bar 19 Jan–1 Feb | same as slide 24 (2 weeks) | PLAN, consistent |
| 2 MINN for the temperature model — bar 2–22 Feb | slide 24 (3 weeks) | PLAN, consistent |
| 3 Stochastic mosquito model — bar 23 Feb–15 Mar | slide 24 (3 weeks) | PLAN, consistent |
| 4 Temperature and mosquito models combined — bar 16 Mar–5 Apr | slide 24 (3 weeks) | PLAN, consistent |
| 5 Dengue — dashed bar 6–19 Apr, "if time allows" | slide 24 (2 weeks); P34 | PLAN, consistent |
| Final report — bar 6 Apr–3 May | slide 24 (4 weeks) | PLAN, consistent |
| Final presentation — bar 4–17 May | slide 24 (2 weeks) | PLAN, consistent |

## Slide 27 — References

Each checked against notes/proposal/literature_review.md and, by DOI, against Crossref (14–15 Dec 2026); PDFs in references/ where noted.

| Text on slide | Source | True? |
|---|---|---|
| Alaton, Djehiche & Stillberger 2002, Appl. Math. Finance | lit. review E1; Crossref 10.1080/13504860210132897 (9: 1–20) | yes |
| Benth & Šaltytė-Benth 2005, Appl. Math. Finance | lit. review E2; Crossref 10.1080/1350486042000271638 (12: 53–85) | yes |
| Carrington et al. 2013, PLoS ONE | lit. review C3; Crossref 10.1371/journal.pone.0058824 | yes |
| Hasan et al. 2024, J. Med. Entomol. | lit. review A5; Crossref 10.1093/jme/tjae001 (61: 345–353) | yes |
| Islam et al. 2021, Atmosphere | lit. review A4; Crossref 10.3390/atmos12070905 | yes |
| Lambrechts et al. 2011, PNAS | lit. review C2; Crossref 10.1073/pnas.1101377108 (108: 7460–7465) | yes |
| Lenz, Gan, Wang & Vaidya 2026, J. Comput. Appl. Math. | references/LenzGanWangVaidya_MINN_R0_JCAM2026.pdf (title "Math-model informed neural network (MINN) for reproduction number of infectious diseases", vol. 493 (2027) 118135, online 9 Sep 2026); references/README.md | yes (year = online year, as in the repo; the volume is dated 2027) |
| Liu-Helmersson et al. 2014, PLoS ONE | lit. review C4; Crossref 10.1371/journal.pone.0089783 | yes |
| Mordecai et al. 2017, PLoS Negl. Trop. Dis. | lit. review C1; Crossref 10.1371/journal.pntd.0005568 | yes |
| O'Leary, Paulson & Mesbah 2022, J. Comput. Phys. | references/LearyMesbah_SPINODE_arXiv2022.pdf (authors J. O'Leary, J. A. Paulson, A. Mesbah; arXiv:2109.01621v2, 2022); published version Crossref 10.1016/j.jcp.2022.111466 (J. Comput. Phys. 468, 2022) | yes (repo holds the arXiv version; journal from Crossref) |
| Raissi, Perdikaris & Karniadakis 2019, J. Comput. Phys. | lit. review F1; Crossref 10.1016/j.jcp.2018.10.045 (378: 686–707) | yes |
| Sharmin et al. 2015, PLoS Negl. Trop. Dis. | lit. review A1; Crossref 10.1371/journal.pntd.0003901 | yes |
| Vaidya & Wang 2021, Discrete Contin. Dyn. Syst. B | references/VaidyaWang_2021_PeriodicDengueModel_DCDSB.pdf (doi:10.3934/dcdsb.2021048); DECISIONS P33 | yes (online 2021; Crossref lists the issue as vol. 27, 2022) |
| Data | heading | – |
| DGHS dengue press releases | DECISIONS P31; opening slide source line | yes |
| historical weather data for Dhaka | DECISIONS P31 (provider to be confirmed) | yes |
| map: geoBoundaries (CC BY 4.0) | presentations/2026-12-17-proposal/assets/SOURCES.md | yes |

## Slide 28 — Acknowledgements

| Text on slide | Source | True? |
|---|---|---|
| Acknowledgements (title) | DECISIONS P32 (slide added after References) | yes |
| Prof. Naveen K. Vaidya — Advisor | START_HERE.md §1 (supervisor); title slide (Advisor) | yes |
| My committee members | notes/proposal/Comp_797_Proposal_Outline.doc ("three-member faculty committee"); no names in the repo, so none written | yes |

## Other checks
- Old method name: not in slides 21–28 (grep). "guessed": not used.
- No results from runs on these slides (only the run times in the slide 23 notes).
- Spelling: all visible words known (dictionary + project/tool names); check_slide_text.py run (it reads only the opening template, so slides 21–28 were checked with the same SpellChecker in a separate script).
- Preview: slides 21–28 at 1920×1080, nothing outside the slide, no console errors.

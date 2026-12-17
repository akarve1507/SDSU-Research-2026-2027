# START HERE: how to resume this project in a new chat

This file is the **starter file**. If a chat with Claude restarts, upload or link this repo and paste the prompt at the bottom. Everything needed to continue is in this repo.

---

## 1. Who and what

| | |
|---|---|
| **Student** | Anusha A. Karve, graduate student, San Diego State University (master's, computational science / data science) |
| **Supervisor** | Professor Naveen K. Vaidya (SDSU) |
| **Project** | Graduation research (COMP 798 Special Study, finishing Spring 2027) |
| **Official project title** | **Data-Driven Stochastic Mosquito Dynamic Model for Predicting Dengue Risk** (from the project form; `notes/official/`) |
| **Topic** | Data-driven **stochastic temperature model** for **Dhaka, Bangladesh** (2022–2024), coupled with a **temperature-dependent mosquito population model**, plus a neural-network prediction method called **MMNN (Math Model Neural Network) prediction** |
| **Reference papers** | Vaidya & Wang 2021 (DCDS-B), periodic dengue model · Allen 2017, primer on stochastic epidemic models · Han, Jentzen & E 2018 (PNAS), deep learning for high-dimensional PDEs. All are in `references/`. |

## 2. How Claude must work with Anusha (standing rules)

1. **Explain everything in very simple, easy words, step by step**, for the whole project (like explaining to a beginner).
2. Use the word **"predicted"**, never "guessed".
3. **Never write "BSDE" or "deep BSDE"** in anything new (plots, tables, notebooks, PDFs, paper). The method is always called **"MMNN prediction"**. Han, Jentzen & E is only cited as the source of the method.
4. When giving meeting/speaking scripts: **don't compare with the reference papers**, just say what we did and found.
5. Anusha prefers **PDFs** for things she will read or present (plots + speaking notes). Speaking notes in **plain style** (no coloured boxes), point-wise, matching plot numbers, and **always state the x-axis and y-axis** of each plot.
6. Give Colab code **as full cells or full notebooks**, tested first when possible. Avoid variable names that clash (e.g. never name a variable `nn`, which is `torch.nn`).
7. Keep the temperature equations in **sin/cos form** (not cot).
8. **Save every conversation's work to this repo, but verify twice first** (run the checks, fix, check again, then commit and push). Never put out something unverified. Details: `CLAUDE.md`, "Save-and-verify workflow".
9. Never export `RESEARCH_QUICK` in a shell that runs `research_steps/run.py`; it is set only by the notebook tools (the S05–S08 steps stop if it is set without `RESEARCH_OUT`).

See `DECISIONS.md` for every decision and why.

## 3. Where we are right now (as of 2026-12-07)

**Done**
- Temperature model: equations, analytical solution, parameter estimation from Dhaka data, simulation, 200-run bands, data band. (`docs/01_temperature_model.md`, `docs/02_parameter_estimation_and_simulation.md`)
- MMNN prediction for temperature: 1-day and 7-day predictions, error tables, hidden-layer test, **error regression line (perfect = slope 0)**, **t-test** (all p > 0.05). (`docs/03_mmnn_temperature.md`)
- Combined temperature + mosquito model: deterministic, stochastic, 200-run bands. (`docs/04_mosquito_model.md`)
- MMNN prediction for mosquitoes: tables, regression line, t-test (p = 0.999, 0.987), hidden-layer test. (`docs/05_mmnn_mosquito.md`)
- Presentation PDFs and speaking notes. (`presentations/`)
- Interactive 10-minute DiMo Lab presentation (HTML): `presentations/2026-12-dimo-lab-talk/`, https://claude.ai/artifact/SGobVw6huB9RruXXAywiai

**Open questions for the professor**
- **Carrying capacity C**: no value in our paper or in Vaidya–Wang. We use **C = 10,000** as a working value. *Ask the professor.*
- **Paper title**: waiting for the professor's decision.
- Is there any **real mosquito count data** for Dhaka? (We have none.)

**Next steps**
1. Get C from the professor and rerun the mosquito notebooks if it changes (only one line: `C = 10_000`).
2. Add the MMNN method, tables and plots (temperature + mosquito) into the paper (Sections 6 and 7; 7.2 is empty).
3. Write the mosquito results (Section 7.2).
4. Discussion and conclusion (left empty for now on purpose).

Details: `PROGRESS.md`.

## 4. Map of the repo

| Folder / file | What is inside |
|---|---|
| `START_HERE.md` | this file |
| `DECISIONS.md` | every decision we made, with reasons |
| `research_steps/plugins/` | every model version as a plug-in (DECISIONS P41): how to add a new model or switch versions in `research_steps/plugins/README.md`; overview `docs/14_plugin_architecture.md` |
| `PROGRESS.md` | done / pending / next steps / open questions |
| `docs/` | full explanations with all equations and all numbers (read in order 01 → 08) |
| `data/` | the Dhaka dataset (xlsx) |
| `references/` | the 3 reference papers (PDF) |
| `paper/latest/` | **latest paper draft** (version 18, .tex + .pdf) |
| `paper/archive/` | older paper versions 5–17 |
| `notebooks/` | Colab notebooks with outputs, in the order the work was done (01 → 04) |
| `src/` | the same code as plain Python files |
| `figures/` | every plot as PNG, grouped by topic |
| `presentations/` | handout PDFs, speaking-notes PDFs, and their LaTeX sources |
| `notes/` | professor's handwritten notes (photos), screenshots, small text excerpts from the chat |

## 5. Prompt to paste into a new chat

```
I am Anusha Karve, SDSU graduate student doing research with Professor Naveen Vaidya
(stochastic temperature model for Dhaka + mosquito model + MMNN prediction).
Everything is in my GitHub repo akarve1507/SDSU-Research-2026-2027.
Please read START_HERE.md, DECISIONS.md, PROGRESS.md and docs/ first.
Follow the working rules in START_HERE.md section 2 (simple words, "predicted",
never "BSDE", PDFs for presentations, plain speaking notes with axes).
Then continue from the "Next steps" in PROGRESS.md.
```

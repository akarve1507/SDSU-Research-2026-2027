# Instructions for Claude (read automatically)

This repo is Anusha Karve's graduation research with Prof. Naveen Vaidya (SDSU).

Before doing anything:
1. Read `START_HERE.md`, `DECISIONS.md`, `PROGRESS.md`, and the relevant file in `docs/`.
2. Follow the working rules in `START_HERE.md` section 2:
   - explain in very simple words, step by step
   - say "predicted", never "guessed"
   - **never write "BSDE"**: the method is "MMNN prediction"
   - PDFs for presentation material; plain speaking notes, point-wise, with x/y axes
   - tested, complete Colab cells/notebooks; never use `nn` as a variable name
   - temperature equations stay in sin/cos form
3. Settings: `research_steps/config/tracks.yaml` (single source, DECISIONS P8); fitted values: `figures/S02_temperature_fit/<track>/results.json`. The current model's values are also recorded in `docs/02_parameter_estimation_and_simulation.md` §3 and `docs/04_mosquito_model.md` §1.
4. New work goes into the step boxes in `research_steps/` (DECISIONS P8): run `python research_steps/run.py`, rebuild notebooks with `python tools/build_step_notebooks.py`.

When work is finished:
- Update `PROGRESS.md` (done / next steps / meeting log) and add any new decision to `DECISIONS.md`.
- No extra comments: never add notes, captions, headers, footers or remarks to a deliverable unless required; only the content asked for (DECISIONS H2).
- Meeting audio: save only the professor's decisions and the discussion as notes in `notes/meetings/`; never add audio or transcripts to the repo (DECISIONS H1).
- Put new notebooks in `notebooks/NN_topic/` (step-box notebooks: `notebooks/<STEP>/`, built automatically), figures in `figures/<topic>/` (step results: `figures/<STEP>/<track>/`), PDFs in `presentations/<date-topic>/`, and older versions in an `archive/` folder (never delete).

## Check before doing (Anusha's standing instruction, 2026-12-13; DECISIONS H4)

Before implementing or running anything in the project:
1. **Understand** what the task is and why it is needed.
2. **Check** that it serves the end goal (DECISIONS G9; flowchart `docs/00_progress_flowchart.md`) and does not break or duplicate earlier work.
3. **Verify** the inputs it relies on (files, parameters, earlier results) are correct and current.
4. Write this plan in a few lines before executing. Keep the flowchart up to date after every step.

## Verify answers before giving them (Anusha's standing instruction, 2026-12-13; DECISIONS H5)

Any answer to Anusha that contains equations, numbers or claims about the project is first written as a draft and checked by a separate verifier agent against the repo (docs, code, saved outputs). Only the checked answer is given; if the verifier finds an error, fix it first.

## Professor's requests tracker (Anusha's standing instruction, 2026-12-13; DECISIONS H6)

`docs/00_professor_requests_tracker.md` lists everything Prof. Vaidya asked, with its status for both tracks. Every verifier checks new work against it; update it after every step and every meeting.

## Three roles for every task (Anusha's standing instruction, 2026-12-13; DECISIONS H3)

Every task has a **doer**, a **verifier** and a **supervisor**:
1. **Doer** (main Claude): does the work and saves it.
2. **Verifier** (a separate agent with fresh context): checks the work independently — math, code, every number against saved outputs, claims, rules — and writes a list of problems. It does not fix anything.
3. **Supervisor** (another separate agent): checks that each reported problem is real, ranks them, and after the doer's fixes confirms each fix is correct and complete.
Nothing goes to GitHub until the supervisor confirms.

## Save-and-verify workflow (Anusha's standing instruction, 2026-12-07)

Every conversation's work must be saved to this repo, and **nothing goes to GitHub unless it has been checked twice**:

1. **Save:** put new files in the right folders; update `PROGRESS.md`, `DECISIONS.md` and `docs/07_project_timeline.md` with what was done and decided.
2. **Verify (round 1):**
   - run `python tools/verify_notebooks.py` (fast check that every notebook runs from the repo files);
   - check every number written in `docs/` against the notebook outputs;
   - render any new PDF and look at every page;
   - search for the old method name: it may appear only in the rule lines and in `archive/` folders.
3. **Fix** anything wrong, then **verify again (round 2)**.
4. Only then `git commit` with a clear message and `git push` to `main`.
5. Tell Anusha in simple words what was saved and verified.

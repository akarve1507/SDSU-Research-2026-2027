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
3. Parameter values: `docs/02_parameter_estimation_and_simulation.md` §3 and `docs/04_mosquito_model.md` §1.

When work is finished:
- Update `PROGRESS.md` (done / next steps / meeting log) and add any new decision to `DECISIONS.md`.
- No extra comments: never add notes, captions, headers, footers or remarks to a deliverable unless required; only the content asked for (DECISIONS H2).
- Meeting audio: save only the professor's decisions and the discussion as notes in `notes/meetings/`; never add audio or transcripts to the repo (DECISIONS H1).
- Put new notebooks in `notebooks/NN_topic/`, figures in `figures/<topic>/`, PDFs in `presentations/<date-topic>/`, and older versions in an `archive/` folder (never delete).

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

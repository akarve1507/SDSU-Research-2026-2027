# 90. Supervisor, final confirmation: plug-in architecture fixes (branch `plugin-architecture`, uncommitted fixes on 521a4c7)

Final supervisor check (DECISIONS H3) of the doer's fixes for reports 87, 88 and 89. Nothing fixed, committed or pushed;
no tracked file changed by this check (run.py was run in the repo: every step "up to date", all 25 manifest.json files
byte-identical before and after). Reproductions were done in memory against the repo with changed settings dictionaries
(no file written); the temporary script in `/tmp/sup90` was deleted. Date: 2026-12-17.

## Decision: APPROVED for merge into `main` and push

No must-fix item remains. Every problem in report 88 and every item in report 89 is fixed correctly and completely,
except m5 (cosmetic), which is left as is on purpose and accepted (see below).

## 1. Problems from report 88

| Item | Confirmed fixed? | Supervisor check |
|---|---|---|
| M1 plug-in names not in fingerprint | yes | `common.fingerprint()` hashes `plugin_names`; run.py passes `plugin_context.plugin_names(mod, c)`. Reproduced: `mosquito: vaidya_wang_smooth` (same file as `vaidya_wang_allen`) changes the fingerprints of S04, S05, S06, S08, S09, S09c, S09d, S09e only. |
| M2 preparation plug-ins given to every step | yes | `needed_preparations()` used in `plugins_of_step`, `plugin_names`, `available_names`. Reproduced: `prepare: [weekly_cases]` and `prepare: [temperature_paths]` give no check message and change no fingerprint (25 of 25 unchanged). Code read: starts from the REQUIRES of the step's `run` plug-ins not given by DEPENDS/MAKES and follows the preparation plug-ins' own REQUIRES; returned in settings order. |
| S1 `NAMES` in fingerprinted `context.py` | yes | `NAMES` in `plugins/names.py`, imported by `context.py`; contract check "names.py is in no step fingerprint" passes. Check message now points to `names.py`. |
| S2 misspelt name gives a traceback | yes | `check_step` catches `KeyError`. Reproduced: `learner_mosquito: zz_typo` gives the message `S08_minn_mosquito: no plug-in called 'zz_typo'; registered: [...]` (run.py then exits with `plug-in inputs missing`), no traceback. |
| S3 PROGRESS next step | yes | "From 2026-12-17" next-step block present. Tracker: no change needed (decision in report 88). |
| minor `vaidya_wang_smooth` ADDED/SOURCE, README §7 | yes | as reported in 89. |
| minor docs/14 §1 arrows | yes | as reported in 89; docs/14 names `names.py`. |
| minor archive note 5 | yes | wording now says the `2026-12-16_*` folders hold the outputs from before the plug-in change; names git `a5d2cfa`. |
| minor temperature `base.py` `fit()` | yes | raises a clear `ValueError` if `temperature_model` differs from `MODEL_ID`; S02 up to date for both tracks. |
| minor archive lacks old READMEs/notebooks/tools | yes | archive note 5 points to git `a5d2cfa`. |
| minor compare_results does not compare figures | handled | PNG byte check done (section 3). |

## 2. Items from report 89

| Item | Confirmed fixed? | Supervisor check |
|---|---|---|
| S1 FILE_INDEX.md and plugins/README.md §8 | yes | FILE_INDEX.md line 302 lists `names.py` and `regression_report_2026-12-17.md`; README §8 table lists both. |
| m1 archive note 6 | yes | now "for S02–S04 only", "about a minute", and says the current S01 output comes from the stopped run. |
| m2 regression report 17 Dec | yes | now says "every step except S01, whose output from a run stopped a minute earlier was already up to date". |
| m3 PROGRESS.md date and source line | yes | "Last updated: 2026-12-17"; the data-source line now says it was given by Anusha on 17 Dec, exact site name to check when the proposal is revised. The supervisor cannot see that conversation; the doer states it comes from Anusha. |
| m4 flowchart row 7 and P41 | yes | row 7 says "full rerun done (results identical), then merge"; P41 cites `regression_report_2026-12-16.md` and `regression_report_2026-12-17.md`. |
| m5 misspelt preparation name printed once per step | left on purpose, accepted | cosmetic (clear message, no traceback); changing run.py would change every fingerprint and need another full rerun of about 2 h. |

## 3. Results unchanged (supervisor's own runs)

- `python tools/compare_results.py /tmp/pre_plugin_snapshot`: **25 of 25 PASS**.
- `python research_steps/run.py`: all **25** step/track entries "up to date"; fingerprints equal the saved manifests (also recomputed in memory: 25 of 25 equal); no file written.
- PNG byte check: **50 of 50** tracked step PNGs byte-identical to HEAD.
- `python research_steps/plugins/test_contracts.py`: **417 of 417 PASS**.
- Changed output files other than manifests (S07 `partA_runs.csv`/`partB_runs.csv`, S08 `results.json`, `training_runs.csv`, `hidden_layers.csv`) differ from HEAD only in timing values (compare_results leaves timing out and passes).
- Step notebooks: all 479 embedded `%%writefile` copies in the 13 step notebooks equal the current repo files (the files changed after the build are Markdown only; the builder uses only the Purpose section of each step README, which did not change).

## 4. Notebook check (`tools/verify_notebooks.py`, run by the doer)

Process `python -u tools/verify_notebooks.py` started 04:26:12 (no `timeout` wrapper), finished at about 04:52.
Log `/tmp/rerun/verify_nb.log`: 27 notebooks started, **27 "OK"**, no failure or traceback, last line
**"ALL NOTEBOOKS OK"** (not cut off). 27 = every notebook in `notebooks/*/` outside `archive/`.

## 5. Rules

- "BSDE": only in DECISIONS.md (rule line) and in check reports 87 and 89 (quoting the rule); not in code, docs or notebooks.
- No variable named `nn` in the changed code. Nothing deleted: no deleted or renamed tracked files; old outputs in 31 new `figures/<STEP>/archive/2026-12-17_*` folders.

## 6. For the merge

Commit everything shown by `git status` on `plugin-architecture` (tracked changes, the 31 archive folders, `plugins/names.py`,
`plugins/regression_report_2026-12-17.md`, checks 87–90), then merge into `main` and push. After the merge, set flowchart
row 7 and the PROGRESS next-step block to done.

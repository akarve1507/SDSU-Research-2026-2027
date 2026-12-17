# 89. Verifier round 2: plug-in architecture fixes (branch `plugin-architecture`, uncommitted fixes on 521a4c7)

Independent check of the doer's fixes for the problems in reports 87 and 88. Report only: nothing fixed, committed or
pushed, no tracked file changed (run.py was run in the repo; every step was "up to date", so it wrote nothing new; the
step README md5 sums were the same before and after). Reproductions were done on a temporary copy, `/tmp/v89/repo`
(research_steps, data, src, figures without archive folders), deleted afterwards. Date: 2026-12-17.

## Summary

**No must-fix problems.** M1, M2, S1, S2 and the code minors are fixed correctly and completely, and the reproductions
agree with the docs. The results are unchanged (25 of 25 PASS, 50 of 50 PNGs byte-identical to HEAD, every step "up to
date", 417 of 417 contract checks PASS). Four small record problems are left (one should-fix, three minor).

## 1. Items from report 88

| Item | Fixed? | How it was checked |
|---|---|---|
| M1 plug-in names not in fingerprint | **yes** | `common.fingerprint()` now hashes `plugin_names` (run.py passes `plugin_context.plugin_names(mod, c)`). On the copy, `mosquito: vaidya_wang_smooth` changes the fingerprints of S04, S05, S06, S08, S09, S09c, S09d, S09e for both tracks (16 entries); S01, S02, S03, S07, S10 keep theirs (they do not use the mosquito role). New contract test 10d passes. |
| M2 preparation plug-ins given to every step | **yes** | New `needed_preparations()` is used in `plugins_of_step`, `plugin_names` and `available_names`. On the copy: `prepare: [temperature_paths]`, `[weekly_cases]` and `[weekly_cases, temperature_paths]` each give no check message and all 25 fingerprints unchanged; the real `run.py` on the copy says "up to date" for all 25 with `[temperature_paths]` and with `[weekly_cases]`. README section 6 example (a real `path_learner` file in `plugins/learner/`, added to `learner_temperature_part_b`): without `prepare` run.py exits 1 with exactly the one message shown in README section 6; with `prepare: [temperature_paths]` the check passes, only S07 (both tracks) changes fingerprint, `plugin_names(S07)['prepare'] == ['temperature_paths']`, `prepare/temperature_paths.py` and `prepare/base.py` are in S07's files only. At run time a `Context` for S07 gives the learner's view `temperature_paths` of shape (1096, 200) for both tracks, and the view still refuses `daily_data` (not in its REQUIRES). |
| S1 `NAMES` in fingerprinted `context.py` | **yes** | `NAMES` moved unchanged to `plugins/names.py` (same 26 entries); `context.py` imports it. On the copy, adding a line to `names.py` left all 25 fingerprints unchanged. `registry.files_of()` still includes `registry.py` and `context.py` (as proposed). Test 10f passes. |
| S2 misspelt name gives a traceback | **yes** | `check_step` catches `KeyError`. On the copy, `learner_mosquito: zz_typo` → run.py exit 1, `run.py: plug-in inputs missing:` + `S08_minn_mosquito: no plug-in called 'zz_typo'; registered: [...]`, no traceback. A misspelt `prepare: [weekly_case]` also gives a clean exit (no traceback). Tests 10e pass. |
| S3 PROGRESS next step | **yes** | Next-step block "From 2026-12-17" added. Tracker: no change needed (supervisor decision). See minor item m3 below. |
| minor: `vaidya_wang_smooth` ADDED/SOURCE, README §7 | **yes** | Own `ADDED`/`SOURCE`; module and class docstrings and README §7 say "as in the S04 smooth run; not used by any step". |
| minor: docs/14 §1 arrows | **yes** | Temperature arrows now S02–S09e (S02, S03, S04, S05, S06, S07, S08, S09, S09c, S09d, S09e) and mosquito arrows S04, S05, S06, S08, S09, S09c, S09d, S09e: these match `USES` in every step_code.py (S10 uses no plug-in, S01 only data). |
| minor: archive note 5 | **yes** | Wording now "hold the outputs from before the plug-in change, moved there by the full rerun"; 25 `2026-12-16_*` folders exist; `research_steps/archive/pre_plugin_2026-12-16/` exists; commit `a5d2cfa` exists and is the pre-plug-in commit. |
| minor: temperature `base.py` `fit()` | **yes** | `fit()` now raises a clear `ValueError` if `temperature_model` differs from the plug-in's `MODEL_ID`; both tracks pass (S02 up to date, numbers identical). |
| minor: compare_results does not compare figures | handled | PNG byte check done separately (below). |

## 2. Results unchanged (my own runs)

- `python tools/compare_results.py /tmp/pre_plugin_snapshot`: **25 of 25 PASS**. The table rows are identical to the table in `regression_report_2026-12-17.md`.
- PNG byte check: all **50** tracked PNGs in `figures/S*/<track>/` are byte-identical to `git show HEAD:<path>` (0 differ).
- `python research_steps/run.py`: all **25** step/track entries "up to date" (fingerprints listed equal the manifests; a dry recomputation gave the same).
- `python research_steps/plugins/test_contracts.py`: **417 of 417 PASS**.
- Archived outputs of the 17 Dec runs (`2026-12-17_*` folders of S01–S04, including the stopped run and the partial `S04 .../2026-12-17_015621_two_waves_unknown`): every non-manifest file is byte-identical to the current output.

## 3. Code review (new bugs)

No bugs found. Checked:
- `needed_preparations`: starts from the REQUIRES of the step's `'run'` plug-ins that its DEPENDS/MAKES do not give, adds a preparation plug-in that PROVIDES such a name, then follows that plug-in's own REQUIRES; returns them in settings order. `available_names` uses the same list, so a needed preparation plug-in whose own inputs are missing is still reported. `Context` still builds `_prep` from all chosen preparation plug-ins; this is harmless because a plug-in can only ask for its REQUIRES through its view and the steps read only DEPENDS/MAKES names directly (checked every `ctx[...]` in step_code.py), so a preparation plug-in that runs is always one in the fingerprint.
- `from plugins.names import NAMES` works in run.py, test_contracts.py (which still uses `context.NAMES`, re-exported) and in the step notebooks (they embed `plugins/names.py`; `tools/verify_notebooks.py` purges `plugins.*`, so `plugins.names` is reloaded too).
- `check_step` with a `KeyError`: returns one message per step; `available_names` is only reached after the lookup succeeded.
- `test_contracts.py` 10b–10f: `track_cfg` returns deep copies, so the tests do not change `cfg`; the temporary test plug-ins are removed in `finally`.

## Must-fix

None.

## Should-fix

**S1. `FILE_INDEX.md` not updated.** Line 302 lists `registry.py`, `context.py`, `test_contracts.py`, `regression_report_2026-12-16.md` but not the new `names.py` or `regression_report_2026-12-17.md`. Same in `research_steps/plugins/README.md` §8 file table: `names.py` was added, but `regression_report_2026-12-17.md` is missing (only the 16 Dec report is listed). No rerun needed.

## Minor

- **m1. Archive note 6 (research_steps/README.md) is slightly wrong about S01.** It says "for S01–S04 only, the outputs of a run stopped after a few seconds". S01 has only one `2026-12-17_*` folder (`015453_common_69a0adf0...`, the first plug-in run = HEAD fingerprint); S01 was rerun in the stopped run and its output was kept (current S01 manifest `run_at` 2026-12-17 01:54; the final run.log says S01 "up to date"). Correct: "for S02–S04 only". Also the stopped run lasted about a minute (01:54:53 to after 01:55:15, S04 two_waves was cut off, which is why its folder is named `..._two_waves_unknown` and holds only adults.png, daily_adults.csv, runs.csv), not "a few seconds". The claim that the numbers are identical is true (checked byte for byte).
- **m2. `regression_report_2026-12-17.md` says "Full rerun after the fixes"**, but S01 was not rerun in the final run (it ran in the stopped run with the same fingerprint). The comparison itself covers S01, so the result stands; a half sentence would make it exact.
- **m3. PROGRESS.md:** "Last updated: **2026-12-16**" was not changed to 2026-12-17. Next step 3 ("Open for Anusha: MINN order (Anusha thinks ...); data source given by Anusha as the Dhaka official website ...") is new content not related to the plug-in fixes, and the "Dhaka official website" statement has no source in the repo (the existing item 4 under 15 Dec says the weather data provider is still to be confirmed). The doer should confirm it comes from Anusha in this conversation, or remove it.
- **m4. Flowchart row 7 and P41:** row 7 says "rerun 🔄"; the rerun is finished (update to done after the supervisor confirms). DECISIONS P41 still names only `regression_report_2026-12-16.md`; it could also name the 17 Dec report.
- **m5. Misspelt preparation plug-in name** gives the same message once per step (13 lines). Clear, no traceback; cosmetic only.

## 4. Rules

- "BSDE": not in any changed or new file except the rule line DECISIONS C6 (unchanged) and the round-1 report 87, which quotes it in a rule check (as earlier check reports already in HEAD do). Not in the step notebooks.
- No variable named `nn` in the changed files; no "guess".
- Nothing deleted: `git status` shows no deleted or renamed tracked files; old outputs are in new `figures/<STEP>/archive/2026-12-17_*` folders (31 folders: S01 1, S02–S04 4 each, S05–S10 2 each).

## 5. Notebook check (tools/verify_notebooks.py, run by the doer)

**No result yet.** `tools/build_step_notebooks.py` finished at about 03:54: all 13 step notebooks now hold the new
plug-in files (`names.py`, `needed_preparations`, the new `fingerprint`). `tools/verify_notebooks.py` started at about
03:53 and was still running at 04:04, when this check ended. The task output file holds only the regression report
tail and the build output so far. Note: the doer's command runs it under `timeout 3000` (50 min); the earlier fast run
needed 438 s for S09e alone, so check that it was not stopped by the timeout before reading it as a pass. The supervisor
must read this result before signing off.

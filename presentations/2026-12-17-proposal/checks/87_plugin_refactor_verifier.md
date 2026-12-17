# 87. Verifier: plug-in architecture refactor (branch `plugin-architecture`, commits 2acf9a2, 521a4c7 on a5d2cfa)

Independent check, report only (nothing fixed, committed or pushed). Date: 2026-12-17.

## Summary

The refactor is a true refactor for the current settings: every result is unchanged, nothing was deleted, the contract
tests pass and the proposal builds give the same output. Two design problems were found in the new plug-in machinery
(both only appear when someone switches or adds a plug-in, which is the purpose of the change), plus some
documentation inaccuracies.

## What was checked and passed

1. **Results identical.**
   - `python tools/compare_results.py /tmp/pre_plugin_snapshot`: **25 of 25 PASS**.
   - The snapshot was confirmed to be the real pre-refactor state: `compare_results.py` against `git archive a5d2cfa figures` also gives 25/25 PASS, and every results.json/CSV in the snapshot has the same md5 as in a5d2cfa.
   - Byte comparison of all 136 results.json/CSV files: 126 identical; the 10 that differ (S07 partA/partB_runs.csv, S08 results.json, training_runs.csv, hidden_layers.csv, both tracks) differ only in timing values ("seconds"), checked in the git diff.
   - Hand spot-check: S02 one_wave, S07 two_waves, S09e one_wave results.json are byte-identical to the snapshot (S02 T_m 27.114659367396595, eps_m_bar 4.542045599821824, phi_m 268.39517518167236, r_m, sigma_m, r_d, sigma_d all equal; S09e summary rows equal).
   - All 50 PNG figures in the step folders are byte-identical to the archived pre-refactor copies.
   - `python research_steps/run.py`: all 25 step/track entries "up to date".
2. **Nothing deleted.** `git diff --name-status a5d2cfa..plugin-architecture` has 262 A and 86 M entries, **no D or R**. Every modified step_code.py, common.py, run.py and config/tracks.yaml is in `research_steps/archive/pre_plugin_2026-12-16/`, byte-identical to a5d2cfa. Old outputs are in `figures/<STEP>/archive/2026-12-16_*` for all 25 step/track folders; each archived results.json equals the snapshot.
3. **Plug-in design.** Six slots (data, temperature, mosquito, learner, dengue, prepare), registry, a `base.py` contract per slot, REQUIRES/PROVIDES/SETTINGS on every plug-in (15 plug-ins). `python research_steps/plugins/test_contracts.py`: **249 of 249 PASS**. End-to-end test of run.py on a copy of the repo (`/tmp/v87copy`, repo untouched): a learner whose REQUIRES includes `weekly_cases` stops run.py before anything runs, exit 1, with the expected message (`S08_minn_mosquito: learner 'zz_needs_weekly' needs 'weekly_cases', which no earlier slot provides; ...`); an unknown name also gives the "not a standard name" message. The fingerprint includes the plug-in files and their settings sections.
4. **Backward compatibility.** S03 `smooth_curve` / `simulate_daily_mean` wrappers exist. `SLIDES_DIR=slides_v2 python build_opening.py deck_template.html deck_check_tmp.html` runs and its output is **byte-identical to `sample/deck.html`**. `make_figures.py` runs with all its asserts passing; the five figure PDFs differ from the committed ones only in `/CreationDate`. Temp deck deleted, `git checkout -- presentations/`, `git status` clean.
5. **Rules.** No "BSDE" in any changed file except the rule lines in DECISIONS.md C6 and START_HERE.md; no variable named `nn` (only `torch.nn`); no "guess"; temperature equations in sin/cos form (`np.exp` appears only in the real OU decay factor in two_waves.py).
6. **verify_notebooks.py.** The two added lines remove the cached `plugins` modules before each notebook, so each step notebook uses its own written copy. This is correct: each step's code puts its own absolute research_steps folder first on sys.path, so the fresh import finds that notebook's copy. It does not affect non-step notebooks. Fast run of the step notebooks: S01–S09d all OK (S09e and S10 were rerun separately after a server restart: both OK).

## Must-fix

**M1. Switching between two plug-ins in the same file does not rerun the step (stale results reported as "up to date").**
`research_steps/common.py` `fingerprint()` hashes the plug-in file paths, file contents and settings sections (`plugin_context.plugin_files`, `plugin_settings`), but **not the plug-in names**. `vaidya_wang_allen` and `vaidya_wang_smooth` are both in `plugins/mosquito/vaidya_wang_allen.py` and use the same settings. Test (copy of the config): S04 one_wave fingerprint is `e7642fa6075029b2` both with `mosquito: vaidya_wang_allen` and with `mosquito: vaidya_wang_smooth`. run.py would print "up to date" and keep the old results, while the manifest's `plugins` would not match. This contradicts README §2 ("change the name on the right ... the steps that use that role rerun"). Fix: add `plugin_context.plugin_names(mod, c)` to the fingerprint. This changes every fingerprint, so the whole pipeline reruns once (the results should stay identical; check again with compare_results.py).

**M2. Preparation plug-ins are applied to every step, so the documented "one line" (`prepare: [...]`) makes run.py stop.**
`research_steps/plugins/context.py` `plugins_of_step()` adds every chosen preparation plug-in to every step, and `check_step()` checks their REQUIRES at every step (also steps that never ask for the name, and S10, which uses no plug-ins). Tested on a copy:
- README §6 worked example (a `path_learner` in `learner_temperature_part_b` + `prepare: [temperature_paths]`): run.py still stops, with 10 messages for S01, S02, S04, S05, S06 and S10 (e.g. `S01_data: prepare 'temperature_paths' needs 'temperature_params' ...`). README §6 says "Now the check passes"; it does not.
- `prepare: [weekly_cases]` (example in docs/14 §3 and in the tracks.yaml comment): stops with messages for S01, S04, S05, S06.
- In addition, because the preparation plug-in's files and settings go into the fingerprint of **every** step, switching one on would rerun all steps of the track, not only "the step that uses it" (README §6).

`test_contracts.py` does not catch this: its missing-input test calls `check_step` for S07 only. Fix: count a preparation plug-in in a step only when a plug-in of that step (directly or through another preparation plug-in) REQUIRES one of its PROVIDES names, for the check, the fingerprint and the manifest; extend the test to run `check_step` on all steps with `prepare` set.

## Should-fix

**S1. Editing `context.py` reruns every step.** `registry.files_of()` puts `registry.py` and `context.py` into the fingerprint of every step that uses a plug-in. README §6 tells the user to "add one line for the new name to NAMES in context.py" for a new input; that one line then reruns the whole pipeline (about 2 h 19 min, regression report). Either keep NAMES in a separate file that is not fingerprinted, or say this in README §6 and docs/14.

**S2. A misspelt plug-in name gives a Python traceback, not a clear message.** With `learner_mosquito: zz_typo`, run.py ends with `KeyError: "no plug-in called 'zz_typo'; registered: [...]"` and a traceback from `registry.find`, instead of the clean `run.py: ...` exit used for missing inputs. Catching KeyError in run.py's check loop would make it consistent.

**S3. Records not fully updated.**
- `PROGRESS.md`: the done row was added, but no next-step entry for "verifier/supervisor check, then merge `plugin-architecture` into main".
- `docs/00_professor_requests_tracker.md` (H6, "update after every step") was not touched. The request came from Anusha, not the professor, so a short note or no change are both acceptable; please decide.

## Minor

- `research_steps/plugins/README.md` §7: `vaidya_wang_smooth` "Date added: 16 Dec" and "the S04 smooth comparison run". The code's ADDED/SOURCE are inherited from `vaidya_wang_allen` ("2026-12-13 (S04); plug-in 2026-12-16"), and S04 does not use this plug-in: S04 makes its smooth run by calling `vaidya_wang_allen.simulate` with the random flags off. Give the class its own ADDED/SOURCE and change the wording to "same as the S04 smooth run; not used by any step".
- `docs/14_plugin_architecture.md` §1 diagram: the temperature arrows leave out S05, S06 and S09c–S09e, and the mosquito arrows leave out S09c–S09e. The table in §4 is correct.
- `research_steps/README.md` "Archive note 5": the `2026-12-16_*` archive folders hold the **outputs from before** the plug-in change (moved away by the full rerun). Clearer: "previous outputs, moved there by the full rerun after the plug-in change; identical to the current ones".
- `plugins/temperature/base.py` `fit()`: the docstring says `'temperature_model' (= MODEL_ID)`, but the code writes `c['temperature_model']`. These are equal in all current tracks, and `temperature_for` catches a mismatch later. Writing `self.MODEL_ID` (or asserting equality) would match the docstring.
- The archive holds the old step code, run.py, common.py and config, but not the old versions of the step READMEs, step notebooks, `tools/build_step_notebooks.py` and `tools/verify_notebooks.py`. These are generated or only lightly changed (step READMEs: fingerprints/timings only), and the old versions are in git history (a5d2cfa), so nothing is lost. Mention this in the archive note if a complete copy is wanted.
- `tools/compare_results.py` compares results.json and CSV files only, not figures. (This check confirmed separately that all 50 PNGs are byte-identical.)

## Notebook check (S09e, S10)
`python tools/verify_notebooks.py` (fast mode) on S09e and S10: both OK (438 s, 26 s). All 13 step notebooks therefore run without errors.

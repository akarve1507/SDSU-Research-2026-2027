# 88. Supervisor: plug-in architecture refactor (branch `plugin-architecture`, commits 2acf9a2, 521a4c7 on a5d2cfa)

Supervisor check of the verifier report 87. Each problem was checked against the code; M1, M2 and S2 were reproduced on a
temporary copy (`/tmp/sup88`, repo untouched, full pipeline not run). Nothing fixed, committed or pushed. Date: 2026-12-17.

**Decision: the branch may NOT be merged as it is.** Two must-fix problems are confirmed. The current results are correct
(the current settings are not affected by either problem); the problems appear as soon as someone switches or adds a
plug-in, which is the purpose of the change.

## Ranked list

| Rank | Item | Real? | Class |
|---|---|---|---|
| 1 | M1 switching between two plug-ins in the same file does not rerun the step | confirmed | must-fix |
| 2 | M2 preparation plug-ins are applied to every step (documented example fails) | confirmed | must-fix |
| 3 | S1 editing `context.py` (e.g. adding a name to `NAMES`) reruns every step | confirmed | should-fix |
| 4 | S2 misspelt plug-in name gives a traceback | confirmed | should-fix |
| 5 | S3 records: no next-step entry in PROGRESS.md; tracker not touched | confirmed (PROGRESS); tracker: no change needed | should-fix (small) |
| 6 | `vaidya_wang_smooth` ADDED/SOURCE and README §7 wording | confirmed | minor |
| 7 | docs/14 §1 diagram arrows incomplete | confirmed | minor |
| 8 | research_steps/README.md archive note 5 wording | confirmed (unclear, not wrong) | minor |
| 9 | temperature `base.py` `fit()` writes `c['temperature_model']`, docstring says MODEL_ID | confirmed (no effect now) | minor |
| 10 | archive lacks old step READMEs/notebooks/tools | real but nothing lost (git a5d2cfa) | minor (note only) |
| 11 | `compare_results.py` does not compare figures | real (by design) | minor (note only) |

## Must-fix

**M1. Plug-in names are not in the fingerprint (confirmed).**
`common.fingerprint()` receives `plugin_context.plugin_files()` and `plugin_settings()` only; `plugin_names()` is written
to the manifest but not hashed. Reproduced: S04 one_wave fingerprint with `mosquito: vaidya_wang_allen` and with
`mosquito: vaidya_wang_smooth` is the same, `7e2a132483a87de3`, and equals the fingerprint in the saved manifest, so
run.py would say "up to date". The results would be stale: `VaidyaWangSmooth.simulate` forces all three random flags off,
so S04 (and S05, S06, S08, S09 family) would give different numbers. The same happens for any two plug-ins in one file.
(The verifier's value `e7642fa6075029b2` differs from ours only because it was computed with a different settings
dict; both runs agree that the two names give the same value.)
- *Proposed fix:* hash the chosen names in `fingerprint()` (pass `plugin_context.plugin_names(mod, c)` and add
  `json.dumps(names, sort_keys=True)`), using the M2-corrected list so that `prepare` names enter only the steps that use them.
  Add a contract test: two configs that differ only in a plug-in name must give different fingerprints.
- *Cost:* every fingerprint changes, so one full rerun (about 2 h 19 min, regression report) and a new
  `python tools/compare_results.py <pre-fix snapshot>` check (expected 25/25 PASS), plus rebuilding/verifying the step
  notebooks. Do it in the same change as M2, S1 and S2 so the rerun happens once.

**M2. Preparation plug-ins are added to every step (confirmed).**
`plugins_of_step()` appends every `prepare` plug-in to every step, whatever the mode; `check_step()`, `plugin_files()`,
`plugin_settings()` and `plugin_names()` all use it. Reproduced on the copy with a test learner `path_learner`
(REQUIRES `minn_problem`, `temperature_paths`) in `learner_temperature_part_b`:
- without `prepare`: 1 message (S07), as README §6 says;
- with `prepare: [temperature_paths]`: 10 messages, for S01, S02, S04, S05, S06 and S10 (S10 uses no plug-in at all).
  README §6 "Now the check passes" is false.
- `prepare: [weekly_cases]` alone: messages for S01, S04, S05, S06.
- Fingerprints of S01, S02, S07 and S10 all change when `prepare: [weekly_cases]` is switched on, so every step would rerun.
`test_contracts.py` only checks S07 for this case (line 158-162), so it did not catch it.
- *Proposed fix:* in `context.py`, give a step only the preparation plug-ins it needs: start from the REQUIRES of the
  step's own plug-ins, add each preparation plug-in that PROVIDES one of those names, and repeat for the new plug-ins'
  REQUIRES. Use this one list in `plugins_of_step` (check, files, settings) and in `plugin_names` (manifest/fingerprint).
  Extend `test_contracts.py` to run `check_step` on every step and both tracks with `prepare: [weekly_cases]`,
  `prepare: [temperature_paths]` and with the README §6 `path_learner` example, and to check that switching `prepare`
  on does not change the fingerprint of steps that do not use it.
- *Cost:* edits `context.py`, which is fingerprinted for every step (S1), so the full rerun is needed anyway; shared
  with M1 (one rerun, one compare_results.py check).

## Should-fix

**S1. `registry.py` and `context.py` are in every step's fingerprint (confirmed,** `registry.files_of()`**).**
README §6 asks the user to add a line to `NAMES` in `context.py`; that alone reruns the whole pipeline (about 2 h 19 min).
- *Proposed fix:* move `NAMES` to its own file (e.g. `plugins/names.py`) that is not in `files_of()`; it is used only by
  the check and does not affect results. Keep `context.py` and `registry.py` fingerprinted (they affect how inputs are loaded).
  Update README §6 and docs/14 to name the new file.
- *Cost:* changes `context.py`, so it must go into the same change and rerun as M1/M2 (no extra rerun if bundled; a
  separate full rerun if done later).

**S2. Unknown plug-in name ends with a Python traceback (confirmed).**
With `learner_mosquito: zz_typo` the check loop raises `KeyError: "no plug-in called 'zz_typo'; registered: [...]"`
from `registry.find`; run.py does not catch it.
- *Proposed fix:* in run.py's check loop, catch `KeyError` from `check_step` and add the message to `msgs`, so it ends
  with the same `run.py: plug-in inputs missing:` exit. Add a test.
- *Cost:* run.py is fingerprinted (all but its ORDER line), so this also changes every fingerprint; bundle with M1/M2.

**S3. Records.**
- PROGRESS.md: confirmed, only the done row was added; no next-step entry for "supervisor check, fixes, full rerun,
  then merge `plugin-architecture` into main". *Fix:* add that next step (and later the meeting-log/done entry after merge).
  *Cost:* none (no rerun).
- `docs/00_professor_requests_tracker.md`: not touched. The request came from Anusha, not Prof. Vaidya, so no change is
  needed (supervisor decision: not a problem).

## Minor (fix with the same change, no rerun of their own)

- `vaidya_wang_smooth`: give the class its own ADDED/SOURCE; README §7 should say "same as the S04 smooth run; not used by
  any step" (S04 makes its smooth run by calling the chosen mosquito plug-in with the random flags off).
- docs/14 §1 diagram: add temperature arrows to S05, S06, S09c, S09d, S09e and mosquito arrows to S09c, S09d, S09e
  (matches `USES` in each step_code.py).
- research_steps/README.md archive note 5: say the `2026-12-16_*` folders hold the previous outputs, moved there by the
  full rerun, identical to the current ones.
- `plugins/temperature/base.py` `fit()`: write `self.MODEL_ID` or assert it equals `c['temperature_model']`. Note: this file
  is fingerprinted, so it changes S02 onward; do it only in the bundled rerun.
- Archive note may add that old step READMEs, notebooks and the two tools are in git a5d2cfa.
- compare_results.py checks results.json/CSV only; after the rerun also compare the PNGs byte by byte, as the verifier did.

## Order of work proposed

1. Make one code change for M1, M2, S1, S2 (and the base.py minor, if wanted), plus the new tests; run `test_contracts.py`.
2. Snapshot `figures/`, run the full pipeline once (about 2 h 19 min), then `compare_results.py` (expect 25/25 PASS)
   and the PNG byte check; rebuild step notebooks and run `tools/verify_notebooks.py`.
3. Fix the docs (README §6/§7, docs/14, archive note, PROGRESS next step).
4. Verifier round 2, then supervisor confirmation, then merge.

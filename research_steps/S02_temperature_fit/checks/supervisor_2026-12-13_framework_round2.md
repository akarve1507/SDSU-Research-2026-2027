# Supervisor report 19: round-2 re-check of the step-box framework and S01–S03

Date: 2026-12-13. Role: supervisor (round 2). Checks the doer's fixes for report 18 (which ranked verifier report 17).

I did not edit, move, delete or commit anything in the real repo (git status: same 30 entries before and after). All tests ran on a fresh copy, `/tmp/sup19/repo`.

## Fix by fix

| # | Fix | Verdict |
|---|---|---|
| 1 | Data file in S01 fingerprint; input-file content in later fingerprints; run.py hashed | CONFIRMED |
| 2 | `--force` cascades; clear error for unknown names | CONFIRMED |
| 3 | READMEs keep both tracks; relative paths in manifests | CONFIRMED |
| 4 | Rerun gives identical results | CONFIRMED |
| 5 | Step notebooks (%%writefile, folder cell, empty-folder run, outputs, verify tool) | CONFIRMED |
| 6 | Git tags | CONFIRMED |
| 7 | Records | MOSTLY CONFIRMED: one gap (R1) |
| 8 | checks/ reports | CONFIRMED (this report still to be added, R3) |
| 9 | Protected files and rule words | Protected files CONFIRMED; rule-word problem found (R2) |

### 1. Change detection (tested on the copy)
- Run with no change: all 5 (step, track) pairs "up to date". The saved fingerprints match the current code.
- Added 10 to the first day's `temp` in the xlsx: S01 reran, then S02 and S03 for both tracks reran automatically. S01 mean and S02 T_m both became 27.119728, so the steps agree. The next run: all up to date.
- Put the original xlsx back: everything reran. Fingerprints went back to the original ones (`2f718ea6…`, `64e9751e…`, `7f90e878…`, `f6658817…`, `36f2855e…`). Every output file (daily_data.csv, results.json, monthly.csv, band.png) is byte-identical to the original.
- Edited S02 one_wave results.json by hand: S03 one_wave reran and S03 two_waves did not. That is correct. Restoring the file reran S03 one_wave back to the original fingerprint.
- Appended one comment line to run.py: all 5 pairs reran. Restoring it reran all 5 again.
- manifest.json is left out of the content hash. Repeated runs do not cascade.
- The design differs slightly from report 18: the data file goes in through `input_files` rather than `settings`. The effect is the same, so it is accepted.

### 2. --force and names
- `--force S02_temperature_fit`: S01 up to date; S02 and S03 reran for both tracks.
- `--track two_waves --force S01_data`: S01, S02 two_waves and S03 two_waves reran.
- `--track one_wave --force S03_temperature_check`: only S03 one_wave reran.
- `--force S99_typo` and `--track tw`: clear message listing the valid tracks and steps, exit code 1.

### 3. READMEs and manifests
- After `--track one_wave …`, the S02 and S03 READMEs still show both track tables.
- In the real repo, every README results table matches its results.json row by row, and the fingerprints match the manifests.
- The current manifests store relative paths (`figures/<STEP>/archive/…`). Older archived manifests keep their old paths as a history record, as agreed.

### 4. Results
The results.json summaries match the expected values:

| Expected | Found |
|---|---|
| one_wave coverage 93.16% | 93.16% (SD 0.34) |
| two_waves coverage 94.40% | 94.4% |
| two_waves exact coverage 95.26% / 2024 test year 86.61% | 95.26% / 86.61% |
| docs/02 §3 parameters: T_m 27.114659, φ_m 268.3952, r_m 0.111365, σ_m 1.037413, ε̄_d 3.858957, r_d 0.277695, σ_d 0.883995, φ_d 0.625 | the same values |
| docs/02 §3 ε̄_m 4.541995 | 4.542046 (the known 5e-5 difference, written down in DECISIONS P8) |
| notebook 11A `A_parameters.csv` (two_waves, both fits) | all 14 values match exactly |
| notebook 11A `A_coverage.csv` | 95.2555 / 86.612 / 94.4024 match after rounding |
| `coverage_20_seeds.csv` | 93.16 and 94.4 match |

### 5. Notebooks
- Each notebook has:
  - a folder-making cell;
  - `%%writefile` cells for tracks.yaml, common.py and each step's step_code.py (readable code);
  - a data cell;
  - a loader/run cell;
  - a figure cell.
- Every `%%writefile` body is identical to the repo file.
- Saved outputs:
  - every printed summary in all three notebooks equals the matching results.json;
  - the two band images in S03 are byte-identical to `figures/S03_temperature_check/<track>/band.png`.
- I ran each notebook with `jupyter nbconvert --execute` in an empty folder that held only `data/`:
  - all three ran without errors;
  - the S03 outputs (results.json, band.png, monthly.csv, the S02 results, daily_data.csv) are byte-identical to `figures/`.
- I rebuilt the notebooks with `tools/build_step_notebooks.py` on the copy. The cell sources are identical to the saved notebooks.
- `tools/verify_notebooks.py` handles `%%writefile`: it writes the file, makes the folder and skips the cell. It now finds every notebook folder (archive excluded).

### 6. Tags
- `shared-with-professor-2026-12-10` → `1a7ebdc`, annotated.
- `shared-s3-abstract-2026-12-11` → `2738cd9`, annotated.
- Both exist locally. They must be pushed with the commit (`git push origin --tags` or by name).

### 7. Records
These are confirmed:
- DECISIONS:
  - P8 has the ε̄_m note;
  - P9 (proposal 17 Dec) is added;
  - P10 (two tracks to the end) is added.
- CLAUDE.md: folder rule for step notebooks and step results.
- Flowchart: step 1 is marked 🔄 "checks in progress", and it says one_wave keeps the 0.1 limit.
- notebooks/README: the notebook 11 wording (part A in S01–S03; B and C go to S04–S06).
- PROGRESS:
  - date 2026-12-13;
  - meeting-log wording: 93.16% = notebook 10's 20-seed mean; docs/02's single run was 92.97%;
  - new next steps.
- research_steps/README: change detection (including the library-version limit), `--force`, tags, archive note.
- Step READMEs:
  - S01 §4 says the data content is in the fingerprint;
  - S02 two_waves S(t) includes T_m;
  - S03 lists `temperature_model`.

R1 (gap): see the remaining items.

### 8. checks/
Each box has `verifier_2026-12-13_framework_round1.md` and `supervisor_2026-12-13_framework_round1.md`. Both are byte-identical to reports 17 and 18.

### 9. Protected files and rules
- No change to notebooks 01–08 (git), notebooks 09–11, src/two_waves_model.py, figures/two_waves_track, figures/temperature_two_waves_trial or figures/temperature_options (all identical to the round-1 copy).
- No change to src/mosquito_combined_model.py or docs 01–04, 06, 08–12. Only docs/05 and docs/07 changed, and neither is protected.
- No "guessed" and no variable `nn` in new files.
- `__pycache__` is ignored.
- R2 (rule-word problem): see the remaining items.

### Notebook check (tools/verify_notebooks.py, fast mode, on the copy)
- Step notebooks S01–S03 and notebooks 09, 10, 11: ALL NOTEBOOKS OK (2 min 43 s).
- Notebooks 01–08: ALL NOTEBOOKS OK.
- Every notebook in the repo passes.

## Remaining items

- **R1 (minor, part of report 18 fix 7):** the PROGRESS.md "Done ✅" table has no row for the new work. Add rows for:
  - the S01–S03 step boxes for both tracks (research_steps/, figures/S0X_*/, notebooks/S0X_*/);
  - the two_waves parallel track (notebooks 09–11, src/two_waves_model.py, P7).
- **R2 (rule, must fix before commit):** the old method name (the word banned by DECISIONS C6) appears outside the rule lines and outside `archive/` folders, in files that this commit would add:
  - the 3 copies `research_steps/S0X_*/checks/verifier_2026-12-13_framework_round1.md` (line 150);
  - `notes/audit/2026-12-13_full_project_audit_master_list.md` (lines 346, 459);
  - `notes/audit/2026-12-13_verifier_01_temperature.md`, `_02_networks.md`, `_03_mosquito.md` and `_04_documents.md`.

  They only name the rule, but CLAUDE.md says the word may appear only in rule lines and `archive/`. Replace the word with "the old method name" in these lines, then rerun the search: the only hits should be DECISIONS C6 and the other rule lines.
- **R3 (procedure):** copy this report into each box's `checks/` as `supervisor_2026-12-13_framework_round2.md` (it does not contain the banned word).

Nits (optional, not blocking):
- **Proposal order.** P9 moved the proposal to 17 Dec, but two records still show the old order:
  - in the flowchart, "13. Proposal, written last" still comes after Paper 2;
  - `notes/plans/2026-12-13_timeline_finish_before_spring.md` still says 16–18 Jan.

  P9 says it replaces these, so this is only cosmetic.
- **Old PROGRESS list.** PROGRESS still has the list "After the 2026-12-10 meeting (these come first)". Some of its items are done or are now replaced by the new list.
- **Notebook output.** The figure cell of the saved notebooks prints a temporary build path (`/tmp/stepnb_…/outputs/…`).
- **Figure count.** verify_notebooks reports "0 figures" for S03, because band.png is written to `outputs/` and not saved through the figure folder.
- **Information only.** If a step's own output files are edited by hand, that step still reports "up to date"; only the later steps notice. This is acceptable.

## Verdict

NOT READY. The remaining items are:
1. R1: add the S01–S03 boxes and the two_waves track rows to the PROGRESS "Done ✅" table.
2. R2: reword the banned old method name in the 3 checks/ verifier copies and the 5 notes/audit files, then rerun the search.
3. R3: copy this report into the three `checks/` folders.

All the code, results and notebook work is correct, and no scientific number changed. The work is ready to commit once R1–R3 are done. They are text-only edits; a quick grep is enough to confirm them, and no new run is needed. Push the two tags with the commit.

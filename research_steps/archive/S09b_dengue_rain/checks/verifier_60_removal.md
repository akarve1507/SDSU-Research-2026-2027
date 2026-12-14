# Verifier 60: removal of the rain step S09b (fresh context; nothing fixed)

Base: commit e5cf6af. Work checked: `git status`, `git diff e5cf6af -M`.

## Results of the requested checks
1. Nothing deleted: all 117 S09b paths in e5cf6af (`git ls-tree -r e5cf6af --name-only | grep S09b`) exist under `research_steps/archive/`, `notebooks/archive/` and `figures/archive/` (0 missing). All except the README are 100% renames. The README only gets the "archived" header and one line of pointers. The old folders are gone.
2. No other step changed: `python research_steps/run.py` (RESEARCH_QUICK unset) printed "up to date" for every step and track, S01–S10. `git status` was the same before and after the run. Changed files are only the listed ones, plus the new untracked `config_dengue_rain_block.yaml`. S09 code, outputs and notebook have no diff against e5cf6af.
3. Config block: the removed lines and the saved copy are the same, byte for byte, apart from one header comment line in the copy. Parsed YAML: the block is equal, and the rest of `tracks.yaml` is unchanged.
4. Live references: outside `archive/` and `checks/`, no path points to the old `research_steps/S09b_dengue_rain`, `figures/S09b_dengue_rain` or `notebooks/S09b_dengue_rain`. `run.py` ORDER no longer has S09b. `build_step_notebooks.py` uses ORDER, and `verify_notebooks.py` skips `/archive/`. The remaining mentions (DECISIONS P25/P26, PROGRESS, research_steps/README, FILE_INDEX, tracker, flowchart, docs/07) say it is archived, or are history.
5. Records: consistent overall. The problems are listed below.
6. Notebook check `/tmp/vnb_rm.log`: DONE, "ALL NOTEBOOKS OK". 10 notebooks ran (S01–S08, S09, S10; fast mode), all OK, and S09b is not among them. This is not the full set: there are 24 notebooks outside archive (see S2).
7. Rules: the added lines contain no old four-letter B-name and no "guess"/"guessed". Outside archive, the old name appears only in rule lines, DECISIONS C6, a chat excerpt, and one false match inside base64 image data in the S03 notebook.

## Problems

### Must
None.

### Should
S1. Tracker Q20 (reworded) says "...so the model peaks in October–December." This is not accurate for S09 (S09 README §2, table rows 45/54/68/77):
   - The 2022 peaks are "still rising at the end of the year" (Dec 30/23/16), so they are not real peaks.
   - The 2023 peaks are 24 Nov – 29 Dec.
   - The 2024 peaks are 5 Jan or 12 Apr.
   - one_wave has "no clear yearly wave after 2023".
   - No line peaks in October.
   The word "so" also states as a cause what the archived S09b README §8 point 3 calls "a likely reason (not tested by a separate run)". Suggested wording: "the waves come late in the year (November–December in 2023); a likely reason, not tested: ...".
S2. CLAUDE.md save-and-verify asks for `python tools/verify_notebooks.py` with no arguments (every notebook). The log shows only the 10 step-box notebooks ran. The other 14 (notebooks/0x–1x topic notebooks) were not checked in this round. The risk is low, because none of them touch S09b, but round 1 is incomplete under the rule.
S3. Q20 now gives 27.5 °C, 27.2 °C and "March most suitable" with no source. Those numbers exist only in the archived S09b outputs: `figures/archive/S09b_dengue_rain/*/temperature_suitability.csv` and `monthly_suitability.csv`, and archived README §8 point 3. The values themselves check out: 27.17 °C, suitability 0.9996. Add a pointer, as Q19 now has.
S4. DECISIONS P25 still reads "A full temperature–mosquito–rain model (way B ...) is the plan only if the professor agrees". P26 says "No rain in the model for now" but does not say that P25 is superseded or closed. Add "(superseded by P26)" to P25, or say so in P26.

### Low
L1. P26 cites "(Q19, Q20)" for "the Table 2.1 dengue rates are most suitable at about 27.5 °C". Q19 is about the γ_m formula and units, not the 27.5 °C optimum, so it should be "(Q20; γ_m: Q19)". docs/07 item 68 has the same pairing, but that is history.
L2. PROGRESS row 9b: a full stop is missing before the new sentence: "...(Q19, Q20) Removed and archived on Anusha's instruction (P26)".
L3. PROGRESS.md now ends with an extra blank line after the new log row.
L4. PROGRESS log row of 14 Dec (line 137) still describes Q20 as "(rain model or temperature curves)". Q20 is now reworded. This is acceptable as history, but it no longer matches the tracker text.
L5. `research_steps/archive/S09b_dengue_rain/config_dengue_rain_block.yaml` is untracked (`??`). It must be `git add`ed with the commit, or the saved copy is lost from GitHub.

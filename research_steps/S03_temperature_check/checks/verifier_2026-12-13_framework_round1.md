# Verifier report 17: step-box framework and S01–S03 (DECISIONS P8)

Date: 2026-12-13. I only read files and ran tests. Nothing in the repo was edited, moved or committed. The framework tests ran on a copy in /tmp/v17/repo, with RESEARCH_ROOT pointing at the copy. Afterwards, `git status` and the README fingerprints of the real repo were unchanged.

## Problems

### 1. MAJOR: a change to the data file is not detected, and `--force S01_data` leaves S02/S03 stale without any warning
- Where: `research_steps/S01_data/step_code.py` `settings()` returns only `{'data_file': path}`. `common.fingerprint` hashes the code, common.py, the settings and the input *fingerprints*, never the content of the input files. `run.py` does not pass `--force` on to later steps.
- Evidence (test on the copy):
  1. I changed one temperature in the xlsx, then ran `run.py`. Result: all steps "up to date".
  2. I ran `run.py --force S01_data`. S01 ran again, but its fingerprint stayed the same (f67b85b2206a76c2), so S02 and S03 stayed "up to date".
  3. End state: S01 results.json had a mean of daily mean of **27.119728**, while S02 still had T_m = **27.114659**. The outputs disagree with each other and no message says so.
- This is not written down anywhere. research_steps/README.md says "A step reruns only if its code, the shared helpers, the settings it reads, or its inputs changed", and P8 says "reruns a changed step and every step after it".
- Fix:
  - put a sha256 of the data file in S01's fingerprint (for example, add `'data_sha256'` to `settings()` or hash it in `run.py`);
  - for later steps, hash the content of the input result files (or results.json), not only the upstream fingerprint;
  - make `--force X` also rerun every later step (or add a run id to the manifest).
  - Until then, document the limit in research_steps/README.md and S01 README §4.

### 2. MAJOR: research_steps/README.md says a git tag exists, but it does not
- Where: research_steps/README.md, last line: "Git tag `shared-with-professor-2026-12-10` marks the repo state before that meeting."
- Evidence: `git tag` prints nothing, and `git log --all` has no such ref.
- Fix: create the tag on the right commit (it must be pushed with `git push --tags`), or remove or reword the sentence ("to be tagged").

### 3. MAJOR: the step notebooks do not contain readable "full code cells"
- Where: `tools/build_step_notebooks.py`; `notebooks/S0X_*/*.ipynb`, cells 3 to 6.
- Evidence: each code cell is `exec(compile('<whole file as one escaped string literal>', ...))`. In Colab the student sees one long line full of `\n` and `\'`, not the code. The cells do not import from the repo and they do run, but P8 says "full code cells" and the working rule asks for "complete Colab cells".
- Also:
  - the notebooks are saved without outputs;
  - `band.png` is written to `./outputs/` but never shown in the notebook (no `plt.show`/display);
  - verify_notebooks reports 0 figures for all three notebooks.
- Fix: write the step source straight into the cell as code (for example, `src` with the module header). Use `STEP = ...` globals in one shared namespace, or keep a `types.ModuleType` but put the source as code, not as a string. Show band.png at the end and save the executed outputs.

### 4. MINOR: `run.py --track X` deletes the other track's table from each step README
- Where: `run.py`, `common.fill_readme(s, run_tracks ...)`. With `--track`, `run_tracks = [X]`.
- Evidence: on the copy, `run.py --track two_waves` → research_steps/S02_temperature_fit/README.md then shows only the `two_waves` table, and the one_wave table is gone until the next full run.
- Fix: in fill_readme, always use every track that has a results.json (`list(cfg['tracks'])`, or the folders that exist).

### 5. MINOR: `--force` does not do what the docstring says
- Where: run.py docstring and the README example `--force S03_temperature_check`.
- Detail: the docstring promises "reruns a step and everything after it", but `--force S02` reruns only S02, because the fingerprint does not change. This is harmless for deterministic code, but wrong for the data case in problem 1.
- Fix: same as problem 1, or document it.

### 6. MINOR: the fingerprint leaves out run.py, and the manifests use absolute paths
- run.py is not hashed. A change to how inputs are passed (`inputs_for`) or how configs are merged (`track_cfg` is in common.py, so that part is covered) would not trigger a rerun. Fix: hash run.py too.
- `previous_outputs_archived_to` stores `/home/claude/sdsu-research-2026-2027/...`. That path is wrong on any other machine or in Colab. Fix: store paths relative to ROOT.
- `figures/S02_temperature_fit/archive/2026-12-13_propagation_test/` and the matching S03 folder were made by hand during development. They are not documented, and the manifests inside them point to paths that no longer exist. Fix: add a one-line note, or leave them out of the commit (move them to `archive/`, which is already the case; just document it).

### 7. MINOR: PROGRESS.md says more than docs/02 supports, and parts of PROGRESS were not updated
- PROGRESS meeting log: "one_wave reproduces docs/02 (93.16% coverage, 20 seeds)". But docs/02 §5 says **92.97%** (a single run, no code saved, audit D1).
  - 93.16% reproduces the notebook 10 `sim_current` table, not docs/02.
  - 92.97 is inside the seed range of S03 (92.61 to 94.07), so the two agree, but the wording is not exact.
  - The parameters do reproduce docs/02 §3 (apart from ε̄_m, see problem 8).
  - Fix: "one_wave reproduces the docs/02 §3 parameters and the notebook 10 20-seed coverage 93.16% (docs/02's single run: 92.97%)".
- PROGRESS still says "Last updated: 2026-12-11". The Done table and the next steps were not updated (CLAUDE.md asks for done / next steps / meeting log). Only the meeting-log row was added.

### 8. MINOR: the ε̄_m difference (4.542046 vs 4.541995) is written down in one place only
- It is written only in S02 README §8.
- docs/02 §3 still says "exact values used in all code" = 4.541995, but the one_wave box now uses 4.542046 (fitted). There is no DECISIONS entry and no note in docs/02 or P8.
- My recomputation:
  - yearly amplitudes 4.313183, 4.257715, 5.055239 → **4.5420456**;
  - r_m = 0.1113645 with both values (difference 2e-8);
  - σ_m = 1.0374131 with both;
  - 20-seed coverage 93.1615% with both.
  - So the effect is nil.
- Fix: one line in P8 or under docs/02 §3 (docs/02 is a protected file, so put it in DECISIONS/P8 or in the S02 README, which is already done).

### 9. MINOR: the `checks/` folders are empty, so git will not keep them
- Every S0X README §7 says "Verifier and supervisor reports: `checks/`". The folders are empty, and git does not track empty folders, so on GitHub the link will not work.
- Fix: put the verifier and supervisor reports there before committing (or a `.gitkeep`).

### 10. MINOR: small README gaps
- S03 README §4 lists the settings but leaves out `temperature_model` (settings() reads it).
- S02 README §3, two_waves: "S(t) = ε_1 sin θ_1 + ε_2 sin θ_2" leaves out T_m (the code fits T_m as the intercept).
- S01 README §4 does not say that changes to the file's content are not detected (problem 1).

### 11. MINOR: some records are not consistent with each other
- notebooks/README.md says notebook 11 is "superseded by the step boxes", but only part A (temperature) is covered by S01–S03. Parts B and C (mosquito, experiments) are not yet in boxes.
- CLAUDE.md still says "Put new notebooks in `notebooks/NN_topic/`", while new rule 4 and P8 put step notebooks in `notebooks/<STEP>/` (S0X_name). One of the two lines should say which wins.
- docs/00 flowchart and table mark "1. Temperature model ✅ Done for both tracks (S01–S03)" before this verifier and the supervisor have finished. The two_waves claim "fixes critical 1" is fine for that track; the one_wave track still divides by sin θ_m (with the 0.1 limit).

### 12. MINOR (information): a phi_d change reruns S03 even though S03 does not use phi_d
- This happens because the S02 fingerprint changes. It is a safe choice (no stale outputs) and costs about 1 s, so no fix is needed. It is mentioned so the behaviour is known.

## What I confirmed correct

**S01**
- °F→°C is correct.
- ε_d,obs = (Tmax − Tmin)/2.
- 1096 days, 2022-01-01 to 2024-12-31, no missing days or temperatures.
- Mean 27.114659; mean ε_d 3.858957.

**S02 one_wave (docs/02 Eq. 9–10)**
- T_m = mean; yearly sine fits are averaged; φ_m comes from the all-years fit.
- Recomputed independently:
  - T_m 27.114659;
  - φ_m 268.395175 (docs 268.3952);
  - r_m 0.111365;
  - σ_m 1.037413 (ddof = 1; ddof = 0 would give 1.036907, so ddof = 1 matches docs);
  - 1026 of 1095 pairs, with strict |sin| > 0.1.

**S02 Eq. 11, day–night (both tracks)**
- ε̄_d 3.858957, r_d 0.277695, σ_d 0.883995 with ddof = 1 (ddof = 0 would give 0.883591). All match docs/02 §3.

**S02 two_waves**
- Identical to `src/two_waves_model.fit_two_waves` and notebook 11 A cell 3, both fits:
  - T_m 27.120848, ε_1 4.539565, φ_1 268.390321, ε_2 2.442149, φ_2 125.656785, r 0.237626, σ 1.114485;
  - the 2022–2023 fit also matches.
- `years != 2024` is the same as `years <= 2023`.

**S03 one_wave**
- The simulation is the same as notebook 10 `sim_current` (same start A = ε̄ sin θ(−365), the 0.1 limit, dt = 1, same random number generator use).
- 20-seed coverage **93.16%**, SD 0.34 (I recomputed it independently with both ε̄ values).
- R² 0.649, peak on day 189, largest monthly error 3.23 (notebook 11 A cell 4), mean |ratio − 1| 0.512 (notebook 10 W3).

**S03 two_waves**
- Exact band **95.26%**, width 6.337, 2024 exact **86.61%**, 200-run 20-seed **94.40%** (SD 0.27), 2024 200-run 86.02%, R² 0.836, peak on day 130, largest monthly error 0.99, ratio 0.207. All match notebooks 10 and 11 A.

**S03 one_wave test-year coverage 87.76%**
- This is a new number; there is no source to compare it with. The code path is the same as for the all-days coverage, using the fit without 2024.

**Framework (tested on a copy)**
- Changing band_seeds reruns only S03, both tracks.
- Changing sin_limit reruns S02 and S03 one_wave only.
- Changing phi_d reruns S02 and S03, both tracks.
- Changing mosquito.C (not read by S01–S03) reruns nothing.
- Editing S02 step code reruns S02 and S03.
- Editing common.py reruns everything.
- Archiving moves folders and never deletes: 32 results.json files were kept after 7 rounds of reruns.
- settings() lists are complete for what each step reads. S03 gets the parameters only through the S02 results; `c['track']` is used only in the figure title.

**fill_readme**
- Replaces only the text between the markers, and escapes `|` in keys and values (tested: `a\|b | c\|d`).

**Notebooks**
- `tools/verify_notebooks.py` on the three S0X notebooks only: **ALL NOTEBOOKS OK**, 3 s.
- The printed summaries are identical to `figures/S0X/*/results.json`.
- The embedded yaml, common.py and step code match the current repo files byte for byte.
- There are no imports from the repo.

**verify_notebooks.py change**
- The glob now covers `notebooks/*/` and leaves out `archive`.

**Protected files**
- `git diff` changes only CLAUDE.md, DECISIONS, PROGRESS, docs/05 (P6 withdrawal note), docs/07, notebooks/README, research_steps/README and tools/verify_notebooks.py.
- Notebooks 01–08, src/mosquito_combined_model.py and docs 01–04, 06 and 08–12 are unchanged.
- Notebooks 09–11 and src/two_waves_model.py are new (untracked). Notebook 11 cell 1 is identical to the src/two_waves_model.py body.

**Rules**
- No "the old method name", "guess" or `nn` in any new file. The only hits are the rule lines and older history lines in docs/07 and DECISIONS C6.

**DECISIONS P7 and P8 and CLAUDE.md rules 3–4**
- They describe the structure as built, except for the points listed above: "full code cells" (problem 3), "reruns … every step after it" for data and `--force` (problems 1 and 5), and the docs/02 "exact values" wording (problem 8).

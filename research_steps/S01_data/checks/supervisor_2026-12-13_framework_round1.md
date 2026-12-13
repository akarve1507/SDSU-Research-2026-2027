# Supervisor report 18: step-box framework and S01–S03 (checks report 17)

Date: 2026-12-13. Role: supervisor.

I did not edit, move, delete or commit anything in the real repo. At the end, `git status` of the real repo was the same as at the start.

All tests ran on a copy in `/tmp/sup18/repo`, with `RESEARCH_ROOT` set to the copy. I tried the proposed fixes on that copy so the doer can see that they work. The copy is a test bed only; the doer makes the real changes.

## Verdicts, ranked (most important first)

| Rank | Finding | Verdict | Severity |
|---|---|---|---|
| 1 | F1: a change to the data file is not detected; S02 and S03 go stale (F5 is part of the same problem) | CONFIRMED | major |
| 2 | F3: the step notebooks show the code as escaped strings, have no outputs and do not show band.png | CONFIRMED | major |
| 3 | F2: the README names a git tag that does not exist | CONFIRMED | major |
| 4 | F7: the PROGRESS wording (93.16 vs 92.97), "Last updated", and the Done / next steps sections not updated | CONFIRMED | minor |
| 5 | F9: the `checks/` folders are empty | CONFIRMED | minor |
| 6 | F8: the ε̄_m difference is written down only in the S02 README | CONFIRMED | minor |
| 7 | F4: `--track X` removes the other track's table from the READMEs | CONFIRMED | minor |
| 8 | F6: run.py is not in the fingerprint; absolute paths in the manifests; propagation_test folders not documented | CONFIRMED | minor |
| 9 | F10: README gaps (S03 `temperature_model`, T_m missing in the S02 two_waves formula, S01 limit) | CONFIRMED | minor |
| 10 | F11: records that disagree (notebooks/README notebook 11, CLAUDE.md notebook folder rule, flowchart "Done") | CONFIRMED | minor |
| 11 | F5: `--force` does not rerun later steps | CONFIRMED (fixed together with F1) | minor |
| 12 | F12: a phi_d change reruns S03 | CONFIRMED; for information only, no fix | info |

None of the 12 findings is false.

---

## F1 + F5: data-change detection and `--force` (rank 1)

### How I re-checked
On the copy:
1. I added 10 °F to the first day's `temp` value in the xlsx, then ran `run.py`. Result: everything "up to date" (S01 fingerprint `f67b85b2206a76c2`).
2. I ran `run.py --force S01_data`. S01 reran, but its fingerprint did not change. S02 and S03 stayed "up to date".
3. End state:
   - S01 results.json: mean = 27.119728;
   - S02 results.json: T_m = 27.114659.

   The two steps disagree, and no message says so. This is the same as the verifier found.
4. `--force S99_typo`: silently does nothing. `--track tw`: crashes with a KeyError. The verifier missed these two (see N1).

### Answer to key question 1: is "hash the data file in S01 + hash the input content" the right fix?
Yes. Use both, plus the `--force` chain:

- **(a) Data hash in S01: required.** It is the only thing that can notice a change to the xlsx.
- **(b) Input-content hash in later steps: recommended.**
  - With (a) in place, the fingerprint chain is complete for deterministic code.
  - (b) also catches results.json files that were edited by hand or corrupted.
  - It also catches upstream outputs that change for reasons outside the fingerprint, for example a pandas or numpy update followed by a `--force` rerun.
  - It must leave out `manifest.json`, because that file holds `run_at`. If it were hashed, every rerun would cascade.
  - I checked that every other output is byte-identical across reruns: daily_data.csv, results.json, monthly.csv and band.png (two forced reruns, same sha256). So hashing them is stable.
- **(c) Answer to key question 2: `--force X` should rerun X and every later step that depends on X.** Yes. Track which (step, track) pairs ran in this call. A step reruns if any of its DEPENDS ran.

### Exact fix (tested on the copy)
`research_steps/common.py`:
```python
def file_sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()

def outputs_sha256(step, track):
    """Hash of the CONTENT of a step's outputs (every file except manifest.json, which holds the run time)."""
    d = os.path.join(OUT_BASE, step, track); h = hashlib.sha256()
    for f in sorted(os.listdir(d)):
        if f == 'manifest.json' or not os.path.isfile(os.path.join(d, f)): continue
        h.update(f.encode()); h.update(file_sha256(os.path.join(d, f)).encode())
    return h.hexdigest()[:16]
```
In `fingerprint()`, also hash `run.py` (this is F6): `h.update(open(os.path.join(STEPS_DIR, 'run.py'), 'rb').read())`.

`research_steps/S01_data/step_code.py`:
```python
def settings(c):
    from common import file_sha256, ROOT
    return {'data_file': c['data_file'], 'data_sha256': file_sha256(os.path.join(ROOT, c['data_file']))}
```
(The hash is then also saved in the manifest's `settings`, which is useful as a record.)

`research_steps/run.py`:
- in `inputs_for`:
  ```python
  fps.append(man['fingerprint'] + ':' + common.outputs_sha256(d, t))
  ```
- at the start of `main()`, check the names:
  ```python
  bad = [s for s in a.force if s not in ORDER] + ([a.track] if a.track and a.track not in cfg['tracks'] else [])
  if bad: sys.exit(f'unknown step or track: {bad}; steps: {ORDER}; tracks: {list(cfg["tracks"])}')
  ```
- keep a set `reran = set()`. Add `(s, t)` after `write_results`. The skip test becomes:
  ```python
  upstream_reran = any(((d, t if mods[d].PER_TRACK else 'common') in reran) for d in mod.DEPENDS)
  if old and old.get('fingerprint') == fp and s not in a.force and not upstream_reran: ...
  ```
- manifest: `'previous_outputs_archived_to': os.path.relpath(moved, common.ROOT) if moved else None` (this is F6).
- README tables: `common.fill_readme(s, list(cfg['tracks']) if mod.PER_TRACK else ['common'])` (this is F4).

### Test results on the copy, after the fix
| Test | Result |
|---|---|
| First run after the fix | Every step reruns once. This is expected, because the fingerprints change. |
| Run again with no change | Everything "up to date". |
| Put the original xlsx back | S01, then S02 and S03 for both tracks rerun automatically. |
| `--force S02_temperature_fit` | S01 is left alone; S02 and S03 rerun for both tracks. |
| `--track two_waves --force S03_temperature_check` | Only S03 two_waves reruns. The S03 README still shows both track tables. |
| `--force S99` | Clear error message listing the valid names. |
| New manifests | Relative paths, e.g. `figures/S02_temperature_fit/archive/2026-12-13_144838_one_wave_…`. |
| All 5 results.json after the fix | Byte-identical to the real repo's current ones. The fix changes no number. |

### Documentation to update with the fix
- research_steps/README.md "How it works": the data file content counts; `--force X` reruns X and every later step that uses it.
- run.py docstring: the same.
- S01 README §4: the data file's sha256 is part of the fingerprint.
- tracks.yaml header comment: already correct once this is fixed.

---

## F3: notebooks (rank 2). Answer to key question 3

### Confirmed
- Cells 3 to 6 are `exec(compile('<one escaped string>' …))`. They are not readable in Colab.
- There are no outputs.
- band.png is never shown.
- verify_notebooks reports 0 figures.

### Best design: one `%%writefile` cell per file, then load each file as its own module
I checked the alternatives:

- **Plain code cells that define everything in the notebook's global namespace.** Not safe. S02 and S03 both define `STEP`, `DEPENDS`, `OMEGA`, `settings` and `run`. Python looks up global names when a function is called, not when it is defined. So S02's functions would silently use S03's names once S03's cell has run. This gets worse with S04 to S13.
- **A raw triple-quoted string that is then exec'd.** Readable, but there is no syntax highlighting, and it breaks if the code ever contains `'''`.
- **`%%writefile common.py`, `%%writefile S01_data.py`, … followed by one loader cell. Recommended.**
  - Each cell shows the real file as normal, highlighted code, the same as in the repo.
  - Each step stays a separate module with its own namespace.
  - `from common import …` inside the step code works (the F1 fix needs this).
  - The student can edit a cell, rerun it and rerun the loader.

Loader cell (tested):
```python
import sys, importlib.util
sys.path.insert(0, os.getcwd())
def load(name):
    spec = importlib.util.spec_from_file_location(name, name + '.py'); mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod; spec.loader.exec_module(mod); return mod
common = load('common')
S01_data = load('S01_data'); S02_temperature_fit = load('S02_temperature_fit'); ...
```
- Last cell: after printing each summary, show the figure if there is one:
  ```python
  png = os.path.join(common.OUT_BASE, mod.STEP, t, 'band.png')
  if os.path.exists(png): from IPython.display import Image, display; display(Image(png, width=900))
  ```
- **This needs a change in `tools/verify_notebooks.py` too.** It currently removes every line that starts with `%`. A `%%writefile` cell would then run all the step code in one shared namespace, and no file would be written. Add before the strip:
  ```python
  if src.startswith('%%writefile'):
      name = src.splitlines()[0].split()[1]; open(name, 'w').write(src.split('\n', 1)[1]); continue
  ```
  (verify already runs each notebook inside its own temporary folder, so the files land there. The loader sets `sys.modules[name]` again for each notebook, so the three notebooks do not share stale modules.)
- I tested this on the copy:
  - builder rebuilt;
  - `verify_notebooks.py notebooks/S0*/*.ipynb` gives ALL NOTEBOOKS OK in 3 s;
  - `jupyter nbconvert --execute` on S03 in an empty folder with only `data/` works: the `%%writefile` cells write the files, and the last cell has 2 printed summaries and 2 displayed band figures.

### Should the notebooks be saved with outputs?
Yes.
- Prof. Vaidya can then read the results and see the band on GitHub without running anything.
- The builder should run each notebook (nbclient or `jupyter nbconvert --execute --inplace`) in a temporary folder that contains `data/`, then save it.
- Note: the executed S03 notebook is about 1 MB, because band.png is saved at 200 dpi. This is acceptable. If smaller is wanted, the notebook can show a 100-dpi copy.
- Update the markdown header so it says outputs are from the last build. That text is part of the generated notebook, not an extra remark.

---

## F2: git tag (rank 3). Answer to key question 4

### Git log around the meeting
| Commit | Date and time | What |
|---|---|---|
| `1a7ebdc` | 2026-12-08 18:30 −0800 | "Questions PDF for Prof. Vaidya: final outline of the research" |
| (none) | 9 and 10 Dec | no commits |
| `42333b0` | 2026-12-11 11:55 | "10 Dec meeting notes …" (made after the meeting) |

So **the tag must point to `1a7ebdc`**, the last commit before the 10 Dec meeting.

Exact commands, run by the doer when committing:
```
git tag -a shared-with-professor-2026-12-10 1a7ebdc -m "Repo state before the 10 Dec 2026 meeting with Prof. Vaidya"
git push origin shared-with-professor-2026-12-10
```
Optional: the S3 abstract (11 Dec) was also shown to the professor. A second tag `shared-with-professor-2026-12-11` on `2738cd9` (final S3 abstract PDF) would mark that too. If it is added, mention it in the same README line.

---

## Records to correct (key question 5)

### F7: PROGRESS.md
- **Meeting-log row.** Replace "one_wave reproduces docs/02 (93.16% coverage, 20 seeds)" with:

  > one_wave reproduces the docs/02 §3 parameters and the notebook 10 20-seed coverage 93.16% (docs/02 §5 single run: 92.97%)

  I confirmed:
  - 93.16 is in `figures/S03_temperature_check/one_wave/results.json` and in notebook 10 / `figures/temperature_two_waves_trial/coverage_20_seeds.csv`;
  - docs/02 line 69 says 92.97%.
- **"Last updated".** Change it to 2026-12-13.
- **Done table and next steps.** Add the S01–S03 boxes and the two_waves track to the Done table. Add S04 to the next steps (and the open fixes, if any remain).

### F8: ε̄_m note
I recomputed it: the yearly amplitudes are 4.313183, 4.257715 and 5.055239, and their average is 4.5420456.

- docs/02 §3 says 4.541995, "exact values used in all code".
- P8 already calls docs/02 §3 "the record of the current model". So put the note in **DECISIONS**, not in docs/02. Add one line to P8 (or a new decision P9):

  > The S02 one_wave box fits ε̄_m = 4.542046 from the data (docs/02 §3 and older code: 4.541995; difference 5e-5). r_m, σ_m and the 20-seed coverage are unchanged to the digits shown. docs/02 stays as the record of what was shown.

- The S02 README §8 already has this note; keep it.

### F11: CLAUDE.md notebook rule
Change line 21 to:

> Put new notebooks in `notebooks/NN_topic/` (step-box notebooks: `notebooks/<STEP>/`, built by `tools/build_step_notebooks.py`, DECISIONS P8)

### F11: flowchart (docs/00)
- Until this supervisor's re-check passes, mark the temperature model 🔄 "built for both tracks (S01–S03), checks in progress".
- Change it to ✅ only after confirmation.
- Also say that the one_wave track keeps the 0.1 limit on sin θ_m. Only two_waves fixes critical 1.

### F11: notebooks/README
Change "superseded by the step boxes" to:

> part A (temperature) is replaced by S01–S03; parts B–C (mosquito, experiments) go into S04–S06 later

### F9: `checks/` folders (all three are empty, confirmed)
- Copy into each `research_steps/S0X_*/checks/`:
  - verifier report 17, as `2026-12-13_verifier_17_framework_S01_S03.md`;
  - this supervisor report, as `2026-12-13_supervisor_18_framework.md`;
  - the round-2 re-check, when it exists.
- Simplest: the same files in all three boxes, because both reports cover S01 to S03 together.
- Do not put in a `.gitkeep` instead; the real reports are better.

### F6: propagation_test archive folders
Both exist:
- `figures/S02_temperature_fit/archive/2026-12-13_propagation_test/` (2 subfolders);
- `figures/S03_temperature_check/archive/2026-12-13_propagation_test/`.

Keep them (the rule is never delete). Add one line to research_steps/README.md:

> `archive/2026-12-13_propagation_test/` folders hold outputs from the rerun tests made while building the framework; their manifests point to paths of that test

### F6: absolute paths
- New manifests: the relpath fix above.
- Old archived manifests keep their absolute paths as a historical record. Do not rewrite them.

### F10: README gaps
- **S03 README §4.** Add `temperature_model` to the settings list.
- **S02 README §3, two_waves.** Write either "S(t) = T_m + ε_1 sin θ_1 + ε_2 sin θ_2" or "X_i = T_i − T_m − S(t_i)". (In the code, `seasonal_two_waves` includes T_m.)
- **S01 README §4.** Say that the data file's content is part of the fingerprint (after the F1 fix).

### F4
Covered by the run.py fix above (tested: both tables stay).

---

## What the verifier missed (new points)

- **N1 (minor).** `--force` with an unknown step name is silently ignored. `--track` with an unknown name crashes with a KeyError. Fix: the name check above.
- **N2 (important side effect of the F1 fix).**
  - Once the fingerprint changes, the first `run.py` reruns every step and archives the current outputs once. This is expected.
  - I checked that the new results.json files are byte-identical to the current ones.
  - The doer should then rebuild the notebooks and refresh the README tables, so they show the new fingerprints.
- **N3 (minor, needed by F3).** verify_notebooks.py removes `%` lines, so it needs the `%%writefile` handling above. Without it, the new notebooks would fail the check or, worse, run in one shared namespace.
- **N4 (minor).** The content hash must leave out `manifest.json` (it holds `run_at`). Otherwise every run cascades forever. This is already in the fix.
- **N5 (nit).** Archive folder names use the time to the second. If the same step and track were archived twice in one second, `shutil.move` would put the second folder *inside* the first. Nothing is lost, but it would be confusing. This is unlikely with real run times. Optional fix: add the microseconds, or a counter if the folder already exists.
- **N6 (confirmation).** Things I checked that are correct:
  - the two_waves σ formula: σ = SD(res)·√(2r/(1−ρ²)), the exact OU form with ρ = e^{−r};
  - the ε̄_m recomputation;
  - `__pycache__` is in `.gitignore`;
  - the new results do not depend on where the repo sits, because the data path in settings is relative.

---

## Fixes in order (plain words)

1. **Make the framework notice data changes.** Put the data file's fingerprint (sha256) into S01. Let later steps check the content of their input files, but not manifest.json. Hash run.py too.
2. **Make `--force` rerun the step and every later step that uses it.** Stop with a clear message if a step or track name is wrong.
3. **Fix the smaller run.py points.** README tables always show both tracks. Manifests store relative paths.
4. **Run `python research_steps/run.py` once.** Everything reruns one time; the numbers stay the same. Then update the four README gaps (S01 §4, S02 §3 T_m, S03 §4 `temperature_model`, the research_steps/README run rules and propagation_test line).
5. **Rebuild the step notebooks.**
   - one `%%writefile` cell per file (common.py and each step), then a loader cell, then the run cell, which shows band.png;
   - teach verify_notebooks.py to handle `%%writefile`;
   - run the notebooks and save them with outputs.
6. **Create the git tag** `shared-with-professor-2026-12-10` on commit `1a7ebdc` (8 Dec, the last commit before the meeting). Push it when committing.
7. **Correct the records:**
   - PROGRESS: the 93.16 / 92.97 wording, the date, Done and next steps;
   - DECISIONS: the ε̄_m line;
   - CLAUDE.md: the notebook folder line;
   - flowchart: 🔄 until confirmed, and one_wave keeps the 0.1 limit;
   - notebooks/README: notebook 11 is only partly replaced.
8. **Copy reports 17 and 18 (and the round-2 check)** into each `checks/` folder.
9. **Run the round-2 checks:**
   - `python tools/verify_notebooks.py` (all notebooks);
   - the search for the old method name;
   - every number in the READMEs and PROGRESS against results.json.

**Ready to commit?** Not yet.

Once fixes 1 to 9 are done and I have re-checked them, the work will be ready to commit and push:
- I will repeat the data-change and `--force` tests and the notebook run on a fresh copy;
- I will confirm the records.

All 12 findings are real. None of them changes a scientific number.

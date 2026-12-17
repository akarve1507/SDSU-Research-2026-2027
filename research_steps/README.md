# Research steps: one box per step, parallel tracks (DECISIONS P5, P7, P8)

**How it works**
- `config/tracks.yaml`: every setting and choice, written once, per track (`one_wave` = current model as shared with the professor; `two_waves` = parallel version).
- `plugins/`: every model version as a registered plug-in (DECISIONS P41); `config/tracks.yaml` `plugins:` chooses one per role and track. New model = one plug-in file + one line in the settings. How to: `plugins/README.md`; tests: `python research_steps/plugins/test_contracts.py`.
- `run.py`: runs the steps in order for every track. A step reruns only if its code, the plug-ins it uses (their files and settings sections), the shared helpers, `run.py` (except its `ORDER` line, so adding a step does not rerun the earlier ones), the settings it reads, its inputs' fingerprints or the content of its input files changed (for S01: the content of the data file); then every later step that uses it reruns. `--force S` reruns S and every later step that uses it. Not detected automatically: changes in installed library versions (use `--force S01_data` after updating libraries). Old results are moved to `figures/<STEP>/archive/` (never deleted).
- Each box `S0X_name/` has `README.md` (purpose, why, equations, inputs, outputs, results filled automatically, status, notes, change log, shown to the professor?), `step_code.py`, `checks/` (verifier and supervisor reports).
- Notebook per step: `notebooks/<STEP>/<STEP>.ipynb`, built by `tools/build_step_notebooks.py` with full code cells for Colab.
- Results per step and track: `figures/<STEP>/<track>/` (results.json, manifest.json, CSVs, figures).

**Run**
```
python research_steps/run.py                    # all steps, all tracks (only what changed)
python research_steps/run.py --track two_waves
python research_steps/run.py --force S02_temperature_fit   # S02 and every later step
python tools/build_step_notebooks.py            # rebuild the Colab notebooks
python tools/verify_notebooks.py                # check that every notebook runs
```

**Steps**

| Step | What | Status |
|---|---|---|
| S01_data | read and clean the Dhaka data | built 2026-12-13 |
| S02_temperature_fit | fit the temperature model per track | built 2026-12-13 |
| S03_temperature_check | 95/90/85% bands, data bands, sample paths, day–night plot, monthly spread, test-year check | built 2026-12-13 (both tracks) |
| S04_mosquito | mosquito model (1-hour steps, one random term per event, C from config) | built and checked (2026-12-13) |
| S05_noise_split | which randomness matters | built 2026-12-13 (both tracks) |
| S06_experiments | noise levels, wave sizes, C, step size | built 2026-12-13 (both tracks) |
| S07_minn_temperature | MINN: 7 Dec loss (model + data) and mean and spread (moment equations, moment matching); RMSE, regression, t-test | built 2026-12-13 (both tracks) |
| S08_minn_mosquito | MINN mean and spread for the temperature + mosquito model (moment matching) | built 2026-12-13 (both tracks) |
| S09_dengue_model | full dengue model: fit to the Dhaka weekly cases (2022–2023), random version with bands, test 2024 | built 2026-12-14 (both tracks; DECISIONS P23, P24) |
| S09b_dengue_rain | test: S09 with the carrying capacity following the measured rain (way A) | removed and archived 2026-12-14 (`research_steps/archive/`; DECISIONS P25, P26) |
| S09c_dengue_mordecai | test: S09 with the Mordecai et al. 2017 dengue rates | built 2026-12-14 (both tracks; DECISIONS P27) |
| S09d_dengue_waning | step ⑤ part b: S09c with dengue from 1 Jan 2022 and immunity fading after 2 years | built 2026-12-14 (both tracks; DECISIONS P28) |
| S09e_dengue_seed | step ⑤ part c: S09d with dengue already present on 1 Jan 2022 (I0 infectious people, fitted) | built 2026-12-14 (both tracks; DECISIONS P29) |
| S10_dengue_vs_data | rough check: dengue cases = α × mosquitoes vs Dhaka cases, both columns (DECISIONS P15, P23) | built 2026-12-13 (both tracks; does not match the data) |
| S11_proposal / S12_paper1 / S13_paper2 | proposal 17 Dec after S01–S10; then Paper 1 and Paper 2 ready to send by 25 Dec (drafting steps pending; DECISIONS P14) | to build |

**Earlier topic sheets (before the boxes):** `01_noise_split` → now S05, `02_what_our_networks_do` → S07 README §3, `03_minn_mean_and_spread_temperature` → now S07, `04_paper1_experiments` → now S06. The sheets stay as the record.

**Shown to the professor:** the 10 Dec meeting (temperature model; networks discussed; mosquito work not shown) and the S3 abstract (11 Dec). Git tags: `shared-with-professor-2026-12-10` (last commit before the meeting, 8 Dec) and `shared-s3-abstract-2026-12-11` (the S3 abstract PDF). Everything in the boxes: not yet shown.

**Archive note:** `figures/S02_temperature_fit/archive/2026-12-13_propagation_test/` and `figures/S03_temperature_check/archive/2026-12-13_propagation_test/` hold outputs from the first test of change detection (settings changed on purpose, then restored); they are not results.

**Archive note 2:** the `2026-12-13_1640*` and `2026-12-13_1641*` folders in `figures/S01–S04/archive/` come from two reruns when S04 was added (the first because `run.py` changed, the second after the `ORDER` line was taken out of the fingerprint). Their results are identical to the current ones.

**Archive note 3:** the `2026-12-13_1657*` folders in `figures/S01–S04/archive/` come from the rerun after the round-1 fixes to S04 (run.py step-list check, whole numbers with commas in README tables). Their numbers are identical to the current ones; the S04 folders still have the old figure labels and number format.

**Archive note 4:** the `2026-12-13_17*` folders in `figures/S01–S04/archive/` come from the rerun after the round-2 fixes (S04 docstring; the fingerprint now skips any line of run.py starting with `ORDER`). Their numbers are identical to the current ones.

**Archive note 5:** the `2026-12-16_*` folders in `figures/S01–S10/archive/` hold the outputs from before the plug-in change (DECISIONS P41), moved there by the full rerun after it; their numbers are identical to the current ones (`plugins/regression_report_2026-12-16.md`). The step code from before the change is in `research_steps/archive/pre_plugin_2026-12-16/`; the old step READMEs, notebooks and the two tools as they were are in git commit `a5d2cfa`.

**Archive note 6:** the `2026-12-17_*` folders in `figures/S01–S10/archive/` hold the outputs of the first plug-in run, moved there by the full rerun after the plug-in fixes (fingerprint includes plug-in names; each step gets only the preparation plug-ins it needs; standard names moved to `plugins/names.py`), and, for S02–S04 only, the outputs of a run stopped after about a minute to add one more fix (the current S01 output comes from that stopped run; S01 did not change in the final run). Their numbers are identical to the current ones (`plugins/regression_report_2026-12-17.md`).

**Rule for `run.py`:** keep `ORDER` on one line and list every step after the steps it uses; `run.py` stops with a message otherwise.

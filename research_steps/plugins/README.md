# Plug-ins: put new models in, keep every old one (DECISIONS P41)

Anusha's request (16 Dec 2026): "a plug-in architecture where we can plug or remove anything and the project still works;
we don't remove anything, we put new models in and keep everything documented."

So every model version in the step boxes is now a **plug-in**: one file in this folder, registered under a name.
The settings file `research_steps/config/tracks.yaml` says which plug-in each track uses.
A new idea from the professor becomes **one new plug-in file plus one line in the settings**. Nothing old is deleted.

The results did not change: the whole pipeline was rerun after the change and every number is the same as before
(`regression_report_2026-12-16.md` in this folder).

---

## 1. The idea in five steps

1. A **slot** is one kind of model. There are six slots:

   | Slot | What a plug-in in this slot is | Used by |
   |---|---|---|
   | `data` | a data source, turned into the standard daily table | S01 |
   | `temperature` | a temperature model (fit, smooth curve, random runs, hourly model) | S02–S09e |
   | `mosquito` | a mosquito model (A aquatic, M adult females) driven by the temperature model | S04–S06, S08, S09 family |
   | `learner` | a neural network (MINN) that learns from the model | S07, S08 |
   | `dengue` | a version of the full dengue model | S09, S09c, S09d, S09e |
   | `prepare` | a small helper that makes a new input from existing ones (optional) | any step, when asked |

2. A **plug-in** is a class in a file `plugins/<slot>/<name>.py`, with the line `@register('<slot>', '<name>')` above it.
   That line puts it in the list (the **registry**, `registry.py`).
3. Each slot has a **contract** in `plugins/<slot>/base.py`: the functions every plug-in of that slot must have, and
   **what they must return** (shapes and units). Because every plug-in returns the same kind of thing, the steps after it
   never change when a plug-in is swapped.
4. Each plug-in says what it **needs** (`REQUIRES`), what it **gives** (`PROVIDES`) and which **settings** sections it reads
   (`SETTINGS`). The names come from one list, `NAMES` in `names.py` (for example `daily_data`, `temperature_params`).
5. The runner (`run.py`) checks **before running anything** that every need is met, puts every plug-in's files, settings and
   chosen names into the step's fingerprint (edit a plug-in, or switch a role to another plug-in, even one in the same
   file, and that step and every later step rerun), and writes the plug-in names into each `manifest.json`. A misspelt
   plug-in name stops the run with a clear message.

## 2. Which plug-in does each track use? (the settings)

In `research_steps/config/tracks.yaml`:

```yaml
common:
  plugins:
    data: dhaka_2022_2024
    mosquito: vaidya_wang_allen
    learner_temperature_part_a: residual_loss_minn
    learner_temperature_part_b: [moment_equation_minn, moment_matching_minn]   # method 1, method 2
    learner_mosquito: mosquito_moment_matching_minn
    dengue_s09: vaidya_wang_table21
    dengue_s09c: mordecai_rates
    dengue_s09d: waning_immunity
    dengue_s09e: seeded_start
    prepare: []
tracks:
  one_wave:
    plugins: {temperature: one_wave}
  two_waves:
    plugins: {temperature: two_waves}
```

- The words on the left (`data`, `mosquito`, `learner_temperature_part_a`, ...) are **roles**: a place in a step.
- The words on the right are plug-in names from the table in section 7.
- A track's `plugins:` is added to the common `plugins:` (the track wins if both name the same role).
- Each plug-in keeps its own settings section as before (`minn:`, `minn_mosquito:`, `mosquito:`, `dengue:`, ...).
  Its `SETTINGS` list says which sections it reads.

**To switch a version:** change the name on the right, then run `python research_steps/run.py`.
Only the steps that use that role (and the steps after them) rerun.

## 3. How to run several versions side by side

Add a new track. A track is a full copy of the pipeline with its own results folder `figures/<STEP>/<track>/`.
Example, the same as `one_wave` but with a new temperature model `three_waves` (made in section 4):

```yaml
tracks:
  one_wave:   {...}                # unchanged
  two_waves:  {...}                # unchanged
  three_waves:
    plugins: {temperature: three_waves}
```

Then `python research_steps/run.py --track three_waves`. The old tracks are not touched; the new track's results go to
`figures/S0X_.../three_waves/`. (`temperature_model` is filled in from the plug-in when the track does not give it.)

## 4. Worked example 1: add a new temperature model

Say the professor asks for a seasonal curve with three waves (1, 2 and 3 cycles per year) and the same OU random part.

**Step 1.** Copy the closest plug-in: `plugins/temperature/two_waves.py` → `plugins/temperature/three_waves.py`.

**Step 2.** Change the name, the ID and the parts that differ:

```python
@register('temperature', 'three_waves')
class ThreeWaves(TemperatureModel):
    """Three-sine seasonal curve (1, 2 and 3 cycles per year) + OU anomaly X."""
    MODEL_ID = 'three_waves_ou'
    ADDED = '2027-01-10'; SOURCE = 'professor meeting 2027-01-09 (notes/meetings/...)'
    def fit_seasonal(self, T, t, years, mask, c): ...      # least squares with 7 columns, then AR(1) on X
    def smooth_curve(self, p, t): ...                      # T_m + eps_1 sin(...) + eps_2 sin(2...) + eps_3 sin(3...)
    # simulate_daily_mean, the hourly parts, torch parts and the linear form: as in two_waves (X is the same OU)
```

Everything the contract asks for is listed at the top of `plugins/temperature/base.py`. The day-night part is already in
the base class, so a new model does not repeat it.

**Step 3.** One line in the settings: a new track `three_waves: {plugins: {temperature: three_waves}}` (section 3).

**Step 4.** Check and run:

```
python research_steps/plugins/test_contracts.py      # the new plug-in must pass its contract
python research_steps/run.py --track three_waves
```

Nothing else changes: S03 to S09e call the plug-in through the contract.

## 5. Worked example 2: add a new learner

Say we want a third network for the temperature mean and spread (S07 Part B), for example with a different loss.

**Step 1.** New file `plugins/learner/my_moment_learner.py`. The easiest start is a subclass of the shared moment loop,
so only the loss is new:

```python
from plugins.registry import register
from plugins.learner._moments_common import MomentLearner

@register('learner', 'my_moment_learner')
class MyMomentLearner(MomentLearner):
    """MINN for mean and variance with <the new loss>."""
    ADDED = '2027-01-10'; SOURCE = 'professor request ...'
    def loss(self, torch, P, model, t0, y0, mc, h, gen, steps_B):
        ...                       # return one number (a torch scalar)
```

It must return what the contract says (`plugins/learner/base.py`): `{'mean': (N, 2), 'var': (N, 2)}` for every start day.
The shared loop already does that.

**Step 2.** One line in the settings: add it to the list

```yaml
    learner_temperature_part_b: [moment_equation_minn, moment_matching_minn, my_moment_learner]
```

S07 then trains it as **method 3**: its rows appear in `partB_runs.csv`, `predictions.csv`, the t-test table and the
summary, next to methods 1 and 2. The old methods give exactly the same numbers as before.

**Step 3.** `python research_steps/plugins/test_contracts.py`, then `python research_steps/run.py`.

## 6. Worked example 3: a new learner that needs an input nobody provides yet

Different plug-ins in the same slot may need different inputs. Each one lists them in `REQUIRES`.
Say a new learner trains on simulated temperature paths:

```python
@register('learner', 'path_learner')
class PathLearner(MomentLearner):
    """MINN trained on random daily mean temperature paths."""
    REQUIRES = ['minn_problem', 'temperature_paths']
    ...
    def fit_predict(self, view, mc, h, method, run_id):
        paths = view['temperature_paths']          # a plug-in reads its inputs from the view it is given
        ...
```

Add it to `learner_temperature_part_b` and run `python research_steps/run.py`. Before anything runs, it stops with:

```
run.py: plug-in inputs missing:
  S07_minn_temperature: learner 'path_learner' needs 'temperature_paths', which no earlier slot provides; add a plug-in or a preparation step that provides 'temperature_paths'
```

Fix: a **preparation plug-in** makes the missing input from inputs that exist. One already exists for this case,
`plugins/prepare/temperature_paths.py`:

```python
@register('prepare', 'temperature_paths')
class TemperaturePaths(Preparation):
    REQUIRES = ['temperature_params', 'temperature_model', 'daily_data']
    PROVIDES = ['temperature_paths']
    def make(self, view, c):
        p = view['temperature_params']; tm = view['temperature_model']; n = len(view['daily_data'])
        return {'temperature_paths': tm.simulate_daily_mean(p, c, n, c['band_runs'], 1)}
```

and the one line in the settings is

```yaml
    prepare: [temperature_paths]
```

Now the check passes for every step. A step is given only the preparation plug-ins its own plug-ins need: here only S07
gets `temperature_paths`, so its file is part of the S07 fingerprint and of no other step's, and no other step reruns.
The preparation plug-in runs only when a plug-in asks for `temperature_paths`. No existing step was changed
(`test_contracts.py` checks this example for both tracks).

If the input is new, write a new preparation plug-in in `plugins/prepare/` (copy `weekly_cases.py`) and add one line for
the new name to `NAMES` in `names.py` (that file is in no fingerprint, so this reruns nothing). A plug-in can only read the names it lists in `REQUIRES`; asking for any other
name stops with a message.

Where the names come from:
- each step's `PROVIDES` (what it saves for later steps, e.g. S01 `daily_data` = `daily_data.csv`; S02 `temperature_params`);
- each step's `MAKES` (made inside the step before its plug-ins are called, e.g. S07 `minn_problem`, S08 `path_bank`);
- preparation plug-ins chosen in `prepare:`.
A step can give its plug-ins names from the steps in its own `DEPENDS`. If an earlier step saves the name but is not in
`DEPENDS`, the message says which step to add.

## 7. Every registered plug-in

Nothing is removed from this table. New plug-ins are added at the end of their slot.

| Name | Slot | What it is | Date added | Why / source | Files |
|---|---|---|---|---|---|
| `dhaka_2022_2024` | data | Dhaka xlsx: daily mean/max/min temperature (°F → °C) and both dengue columns | 13 Dec (S01); plug-in 16 Dec | DECISIONS P8, P15 | `data/dhaka_2022_2024.py` |
| `one_wave` | temperature | the current model: one seasonal wave with a random amplitude A (Eq. 4/12, \|sin\| ≥ sin_limit), as shared with the professor | 7 Dec (docs/02); plug-in 16 Dec | docs/02 Eq. 9–12; DECISIONS A6, A8, A9 | `temperature/one_wave.py`, `temperature/base.py` |
| `two_waves` | temperature | 1 and 2 cycles per year + OU random part X (exact OU steps) | 12 Dec; plug-in 16 Dec | DECISIONS P7 | `temperature/two_waves.py`, `temperature/base.py` |
| `vaidya_wang_allen` | mosquito | Vaidya–Wang A and M, hourly steps, one sqrt(rate) dW per event (Allen); also the torch paths for S08 | 13 Dec (S04); plug-in 16 Dec | Vaidya and Wang; professor 10 Dec (C ≥ 10,000, G7); src/mosquito_combined_model.py | `mosquito/vaidya_wang_allen.py` |
| `vaidya_wang_smooth` | mosquito | the same model with no randomness, as in the S04 smooth run; not used by any step (S04 makes its smooth run by calling the chosen plug-in with the random flags off) | 16 Dec | DECISIONS P41 | `mosquito/vaidya_wang_allen.py` |
| `residual_loss_minn` | learner | MINN with the professor's 7 Dec loss: equation residual + start + λ × data (expected value) | 7 Dec (notebook 05); S07 Part A 13 Dec; plug-in 16 Dec | 7 Dec loss (docs/09); DECISIONS C2 | `learner/residual_loss_minn.py`, `learner/base.py` |
| `moment_equation_minn` | learner | MINN for mean and variance, method 1: moment equations forced | 11 Dec (notebook 07); S07 Part B 13 Dec; plug-in 16 Dec | professor 10 Dec; docs/11 | `learner/moment_equation_minn.py`, `learner/_moments_common.py` |
| `moment_matching_minn` | learner | MINN for mean and variance, method 2: matches sample moments of random paths | 11 Dec (notebook 07); S07 Part B 13 Dec; plug-in 16 Dec | professor 10 Dec; docs/11 | `learner/moment_matching_minn.py`, `learner/_moments_common.py` |
| `mosquito_moment_matching_minn` | learner | MINN mean and variance of A and M (temperature + mosquito model), moment matching | 13 Dec (S08); plug-in 16 Dec | professor 10 Dec §4; DECISIONS D1, G3, P18 | `learner/mosquito_moment_matching_minn.py` |
| `vaidya_wang_table21` | dengue | full dengue model, Vaidya and Wang Eq. 2.1 with the Table 2.1 rates | 14 Dec (S09); plug-in 16 Dec | DECISIONS P23, P24 | `dengue/vaidya_wang_table21.py` |
| `mordecai_rates` | dengue | S09 model with the Mordecai et al. 2017 rates (biting, infection, infectiousness, PDR) | 14 Dec (S09c); plug-in 16 Dec | DECISIONS P27 | `dengue/mordecai_rates.py` |
| `waning_immunity` | dengue | mordecai_rates model, imports from 1 Jan 2022, immunity fading (mean 2 years) | 14 Dec (S09d); plug-in 16 Dec | DECISIONS P28 | `dengue/waning_immunity.py` |
| `seeded_start` | dengue | waning_immunity model with I0 infectious people on 1 Jan 2022 | 14 Dec (S09e); plug-in 16 Dec | DECISIONS P29 | `dengue/seeded_start.py` |
| `weekly_cases` | prepare | real dengue cases per week, both columns, complete-week flags (example; not used yet) | 16 Dec | DECISIONS P41 | `prepare/weekly_cases.py` |
| `temperature_paths` | prepare | random daily mean temperature paths of the track model (example; not used yet) | 16 Dec | DECISIONS P41 | `prepare/temperature_paths.py` |

To print the list from the code: `python -c "import sys; sys.path.insert(0,'research_steps'); from plugins import registry; [print(r['slot'], r['name'], '-', r['what']) for r in registry.list_plugins()]"`

**Older versions that are not plug-ins** (they are not used by any step, so they stay where they are, unchanged):

| Version | Where | Why not a plug-in |
|---|---|---|
| MMNN with the end-value loss for temperature (before 7 Dec) | `notebooks/02_mmnn_temperature/MMNN_temperature_data.ipynb`, `notebooks/archive/` (v1–v5) | a notebook with its own settings; no step uses it, so registering it would mean writing new code with no saved step results to check it against |
| MMNN for mosquitoes (before the step boxes) | `notebooks/04_mmnn_mosquito/MMNN_mosquito.ipynb`, `src/mmnn_mosquito.py` | same reason; replaced in the steps by `mosquito_moment_matching_minn` |
| first coupled mosquito model and first two-wave model | `src/mosquito_combined_model.py`, `src/two_waves_model.py` | the plug-ins `vaidya_wang_allen` and `two_waves` copy their equations |
| S09b dengue with rain (removed 14 Dec) | `research_steps/archive/S09b_dengue_rain/` | removed by decision (DECISIONS P25, P26) |
| the step code before the plug-ins | `research_steps/archive/pre_plugin_2026-12-16/` | the exact files as they were on 16 Dec before this change |

## 8. Files in this folder

| File | What |
|---|---|
| `registry.py` | the list: `register`, `get`, `find`, `list_plugins`, `files_of` |
| `names.py` | the standard names (`NAMES`); in no fingerprint |
| `context.py` | the check of `REQUIRES` (and which preparation plug-ins each step needs), and the context/view that gives each plug-in its inputs |
| `<slot>/base.py` | the slot's contract |
| `<slot>/<name>.py` | one or more plug-ins |
| `test_contracts.py` | checks every plug-in against its contract on a small input (`python research_steps/plugins/test_contracts.py`) |
| `regression_report_2026-12-16.md` | proof that the results are identical after the change |
| `regression_report_2026-12-17.md` | proof that the results are still identical after the 17 Dec fixes |

## 9. Rules

- Never delete a plug-in. To stop using one, change the settings; it stays registered.
- Plug-in names are unique over all slots.
- A plug-in that changes numbers gets a new name (a new version); an existing plug-in is only edited to fix a bug, and that
  edit is recorded in `DECISIONS.md`.
- Keep the temperature equations in sin/cos form. Never name a variable `nn`.
- After adding a plug-in: add its row to the table in section 7, run `test_contracts.py`, then `run.py`, then
  `python tools/build_step_notebooks.py`.

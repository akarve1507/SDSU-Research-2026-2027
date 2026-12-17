# 14. Plug-in architecture (DECISIONS P41, 16 Dec 2026)

**What changed.** Every model version used by the step boxes (S01–S10) is now a registered **plug-in** in
`research_steps/plugins/`. The settings (`research_steps/config/tracks.yaml`, `plugins:`) say which plug-in fills each
role in each track. The steps call the plug-ins through fixed contracts, so a new model is **one new plug-in file plus one
line in the settings**, and the steps after it do not change.

**What did not change.** No model, equation, setting, random seed or order of random numbers. The whole pipeline was rerun
after the change and every value in every `results.json` and every CSV is identical to the run before it
(`research_steps/plugins/regression_report_2026-12-16.md`). Nothing was deleted: the step code as it was before is in
`research_steps/archive/pre_plugin_2026-12-16/`, and old names used outside the steps (for example
`S03_temperature_check/step_code.py: simulate_daily_mean, smooth_curve`, used by the proposal build scripts) still work.

## 1. The picture

```mermaid
flowchart LR
    CFG["config/tracks.yaml<br/>plugins: role → name"] --> RUN["run.py<br/>checks REQUIRES, fingerprints<br/>(step + plug-in files)"]
    REG["plugins/registry.py<br/>every plug-in by slot and name"] --> RUN
    subgraph Slots["plug-in slots (contracts in plugins/&lt;slot&gt;/base.py)"]
      D["data<br/>dhaka_2022_2024"]
      T["temperature<br/>one_wave · two_waves"]
      M["mosquito<br/>vaidya_wang_allen · vaidya_wang_smooth"]
      L["learner<br/>residual_loss_minn · moment_equation_minn<br/>moment_matching_minn · mosquito_moment_matching_minn"]
      G["dengue<br/>vaidya_wang_table21 · mordecai_rates<br/>waning_immunity · seeded_start"]
      P["prepare (optional)<br/>weekly_cases · temperature_paths"]
    end
    RUN --> S01["S01 data"] --> S02["S02 fit"] --> S03["S03 check"]
    S02 --> S04["S04 mosquito"] --> S05["S05 noise split"] & S06["S06 experiments"] & S08["S08 MINN mosquito"] & S10["S10 rough dengue check"]
    S02 --> S07["S07 MINN temperature"]
    S04 --> S09["S09 dengue"] --> S09c["S09c"] --> S09d["S09d"] --> S09e["S09e"]
    D -.-> S01
    T -.-> S02 & S03 & S04 & S05 & S06 & S07 & S08 & S09 & S09c & S09d & S09e
    M -.-> S04 & S05 & S06 & S08 & S09 & S09c & S09d & S09e
    L -.-> S07 & S08
    G -.-> S09 & S09c & S09d & S09e
```

## 2. The parts

| Part | File | What it does |
|---|---|---|
| Registry | `research_steps/plugins/registry.py` | `@register(slot, name)` adds a plug-in; `get`, `find`, `list_plugins` find them |
| Contracts | `research_steps/plugins/<slot>/base.py` | the functions each slot's plug-ins must have and what they must return |
| Names | `research_steps/plugins/names.py` | the standard input names (`NAMES`); not part of any fingerprint, so adding a name reruns nothing |
| Context | `research_steps/plugins/context.py` | `check_step` (every `REQUIRES` is provided); `Context`/`View` (each plug-in reads only what it lists) |
| Settings | `research_steps/config/tracks.yaml` (`plugins:`) | role → plug-in name, common and per track |
| Runner | `research_steps/run.py` | checks all `REQUIRES` before running; the fingerprint now includes the plug-in files, their settings sections and the plug-in names chosen (switching to another plug-in, even one in the same file, reruns the step); a misspelt plug-in name stops with a clear message; `manifest.json` lists the plug-ins used |
| Tests | `research_steps/plugins/test_contracts.py` | every plug-in against its contract, on a small input |
| Regression check | `tools/compare_results.py` | compares two runs value by value |

## 3. Inputs and outputs between steps and plug-ins

Each step lists what it saves for later steps (`PROVIDES`, e.g. S01 `daily_data`, S02 `temperature_params`,
S04 `mosquito_daily_adults`) and what it makes for its own plug-ins (`MAKES`, e.g. S07 `minn_problem`, S08 `path_bank`).
Each plug-in lists what it needs (`REQUIRES`) and gives (`PROVIDES`). Before a run, `run.py` stops with a clear message if
a plug-in needs a name that nothing gives, for example

```
learner 'X' needs 'Y', which no earlier slot provides; add a plug-in or a preparation step that provides 'Y'
```

A **preparation** plug-in (slot `prepare`) can make such a new input from existing ones (for example `weekly_cases` from
`daily_data`) and is switched on with one line (`plugins: prepare: [weekly_cases]`). Each step is given only the preparation plug-ins its
own plug-ins need, so switching one on changes nothing in the other steps. Worked examples:
`research_steps/plugins/README.md` sections 4–6.

## 4. Roles used by the steps

| Step | Roles (plug-ins it uses) |
|---|---|
| S01 | `data` |
| S02, S03 | `temperature` |
| S04, S05, S06 | `temperature`, `mosquito` |
| S07 | `temperature`, `learner_temperature_part_a`, `learner_temperature_part_b` (a list: method 1, 2, ...) |
| S08 | `temperature`, `mosquito`, `learner_mosquito` |
| S09, S09c, S09d, S09e | `temperature`, `mosquito`, and `dengue_s09`, `dengue_s09c`, `dengue_s09d`, `dengue_s09e` |
| S10 | none (uses the saved outputs of S01 and S04) |

## 5. Notes

- Older versions that no step uses (the end-value-loss MMNN notebook `notebooks/02_mmnn_temperature/`, `src/` scripts)
  are listed as archived versions in the plug-in README, section 7; they were not turned into plug-ins because no saved
  step results exist to check them against.
- The step notebooks (`notebooks/<STEP>/`) now also write the plug-in files (`tools/build_step_notebooks.py`).
  `tools/verify_notebooks.py` runs all notebooks in one Python process, so it now loads each step notebook's own copy of
  the plug-ins fresh.

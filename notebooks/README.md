# Notebooks (Google Colab, saved WITH outputs)

| Folder | Notebook | What it does |
|---|---|---|
| `01_temperature/` | `Temperature_code_with_new_method.ipynb` | **Main temperature notebook**: parameter estimation, simulation (B via amplitude), plots, 200-run bands, data band |
| `01_temperature/` | `Temperature_code.ipynb` | Earlier temperature notebook (before the new B method) |
| `02_mmnn_temperature/` | `MMNN_temperature_data.ipynb` | MMNN prediction for temperature: Tables 1–3, plots, error regression (8C), t-test (8D), hidden layers (9). **Skip the old Step 6 cell.** |
| `03_mosquito_combined/` | `Mosquito_temperature_model.ipynb` | Combined temperature + mosquito model (deterministic + 200 stochastic runs) |
| `04_mmnn_mosquito/` | `MMNN_mosquito.ipynb` | MMNN prediction for mosquitoes: tables, plots, regression, t-test, hidden layers |
| `05_minn_residual_temperature/` | `MINN_residual_temperature.ipynb` | **MINN prediction with the professor's residual loss** (equation residual² + start² + optional data²), model only vs model + data, 2024 as test year. See `docs/09`. |
| `archive/` | v1–v5 | Earlier versions of the temperature neural-network notebook, kept so nothing is lost (made before the rename to MMNN) |

Run order and tips: `docs/08_how_to_run.md`. Quick check that all run: `python tools/verify_notebooks.py`.

## Added 2026-12-13
| Folder | What |
|---|---|
| 06_noise_split | temperature randomness vs mosquito randomness (docs/04) |
| 07_minn_moments_temperature | MINN for mean and spread, temperature (docs/11) |
| 08_paper1_experiments | noise levels, wave sizes, C, step size (docs/12) |
| 09_temperature_model_options | test of option 1 (amplitude form) and option 2 (seasonal curve + random anomaly), audit A1 |
| 10_temperature_two_waves_trial | one wave vs two waves, including the mosquito effect |
| 11_two_waves_track | first two-wave track (A temperature, B mosquitoes, C experiments); known issue: the "one-wave smooth" row in B uses the two-wave warm-up (35,143 instead of 35,258); part A (temperature) now in step boxes S01–S03; parts B and C will move to S04–S06 |
| S01_data, S02_temperature_fit, S03_temperature_check | step-box notebooks, built automatically from research_steps/ (DECISIONS P8); do not edit by hand |

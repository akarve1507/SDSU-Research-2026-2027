# 08. How to run the code (Google Colab)

All notebooks run in **Google Colab** (free CPU is enough). Each asks you to upload `data/dhaka_weather_dengue_2022_2024.xlsx` when it needs data.

| Order | Notebook | Run | Time |
|---|---|---|---|
| 1 | `notebooks/01_temperature/Temperature_code_with_new_method.ipynb` | all cells, top to bottom | a few minutes |
| 2 | `notebooks/02_mmnn_temperature/MMNN_temperature_data.ipynb` | Steps 1–5, **skip old Step 6**, run STEP 6 (NEW), 7, 8, 8B, 8C, 8D; Step 9 optional | ~30 min (+45 min for Step 9) |
| 3 | `notebooks/03_mosquito_combined/Mosquito_temperature_model.ipynb` | M1 → M4 (no upload needed) | seconds |
| 4 | `notebooks/04_mmnn_mosquito/MMNN_mosquito.ipynb` | Steps 1 → 10; Step 11 optional | ~20–25 min (+25 min for Step 11) |

## Common problems
- **NameError (`np`, `NN_pred`, …):** Colab restarted and forgot everything. Rerun from Step 1 in order (skip the old Step 6 in notebook 2).
- **`'numpy.ndarray' object has no attribute 'Module'`:** something overwrote `nn`. Run `import torch.nn as nn` and never use `nn` as a variable name.
- **Changing C:** edit `C = 10_000` in notebook 3 (cell M1) and notebook 4 (Step 1), then rerun.
- Seeds are fixed, so reruns give the same numbers.

## Running the Python files locally
`src/` holds the same code as plain Python. `src/mmnn_mosquito.py` expects a variable `DATA_PATH` pointing to the xlsx (set at the top of the file). Requirements: `requirements.txt`.

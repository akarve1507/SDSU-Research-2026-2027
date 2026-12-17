# S01_data

## 1. Purpose
Read the Dhaka weather and dengue file and write one clean daily table that every later step uses.

## 2. Why this step is needed
Every result starts from the data; doing it once, in one place, means a fix to the data reading reaches every step.

## 3. Equations
Temperatures in the file are in °F: T_°C = (T_°F − 32)·5/9. Observed day–night amplitude: ε_d,i = (T_i^max − T_i^min)/2 (docs/02, Eq. 11).

## 4. Inputs
`data/dhaka_weather_dengue_2022_2024.xlsx`; setting `data_file` in `config/tracks.yaml`.

## 5. Outputs
`figures/S01_data/common/daily_data.csv` (date, T_mean, T_max, T_min, eps_d_obs, dengue_cases_dhaka, dengue_cases_corrected). Used by S02, S03 (and later S04, S10).

## 6. Results (filled in automatically by `run.py` from `figures/S01_data/<track>/results.json`)
<!-- RESULTS:START -->
**Track `common`** (run 2026-12-16 21:09, fingerprint `69a0adf0a4844b28`)

| Result | Value |
|---|---|
| days | 1,096 |
| first day | 2022-01-01 |
| last day | 2024-12-31 |
| missing days in the date range | 0 |
| missing temperature values | 0 |
| mean of daily mean (C) | 27.114659 |
| mean day-night amplitude (C) | 3.858957 |
| days with dengue cases (Dengue Cases in dhaka) | 1,088 |
| days with dengue cases (cases_corrected) | 1,087 |

<!-- RESULTS:END -->

## 7. Status
Built 2026-12-13. Verifier and supervisor reports: `checks/`.

## 8. Notes
Track-independent (folder `common`). A change inside the data file is detected (its content is part of the fingerprint) and reruns every step. Both dengue columns are carried and compared in S10 (`dengue_column: both` in the config; DECISIONS P15).

## 9. Change log
- 2026-12-13: step created (DECISIONS P8).

## 10. Shown to the professor?
Not yet.

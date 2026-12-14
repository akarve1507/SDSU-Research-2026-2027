# Data

`dhaka_weather_dengue_2022_2024.xlsx`: daily weather for Dhaka, 1 Jan 2022 – 31 Dec 2024 (1096 rows). Originally uploaded as `corrected_dengue_full_data_1_1.xlsx`.

- Used columns: `datetime`, `temp` (daily mean), `tempmax`, `tempmin`, all in °F (converted to °C in the code).
- The dengue columns are read by S01 and used from S10, where both are compared (DECISIONS P15). `cases_corrected`: each Friday replaced by the average of Thursday and Saturday, rounded up, where both have a value. The other columns (humidity, rain, …) are **not used**.
- There are **no mosquito counts** in this dataset.

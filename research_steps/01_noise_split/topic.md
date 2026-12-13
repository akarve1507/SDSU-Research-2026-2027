# Step 01: Noise split (2026-12-11)

**Question:** with random temperature the model gives about 7% fewer adult mosquitoes. Does that come from random temperature or from random mosquito events (births, maturation, deaths)?

**What we did:** ran the combined temperature + mosquito model (C = 10,000, 200 runs) four ways: no randomness, random temperature only, random mosquito events only, both.

**Result:**

| Case | Mean adults | Change |
|---|---|---|
| No randomness | 35,258 | — |
| Random temperature only | 32,764 | −7.07% |
| Random mosquito events only | 35,257 | about 0% |
| Both | 32,762 | −7.08% |

- Random temperature explains 99.9% of the drop; random mosquito events almost nothing (with 30,000–38,000 adults their noise averages out).
- Same answer with 3 other seeds (−7.07% to −7.43%).

**Figure:** `01_noise_split_adults.png`. x-axis: date (2022–2024); y-axis: adult female mosquitoes (mean of runs).

**Code:** `notebooks/06_noise_split/Noise_split.ipynb`. Details: `docs/04_mosquito_model.md`.

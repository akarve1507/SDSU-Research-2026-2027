# Step 03: MINN that learns the mean and the spread, temperature (2026-12-13)

**Question (Prof. Vaidya, 10 Dec):** a stochastic equation has no single solution, so how can the network learn the randomness?

**What we did:** a network that outputs the **mean and the variance** of the temperature state for any start day and any time ahead. Trained two ways, using only the model:
1. **Moment equations:** force the equations that the mean and variance follow.
2. **Moment matching (SPINODE idea):** match the mean and variance of 64 random model paths (with dW).

Checked against the exact mean and variance (possible because the temperature equations are linear).

**Result (5 runs each):**

| Horizon | Method | Error in mean | Error in spread |
|---|---|---|---|
| 1 day | moment equations | 0.03% | 0.20% |
| 1 day | moment matching | 0.06% | 0.80% |
| 7 days | moment equations | 0.14% | 0.44% |
| 7 days | moment matching | 0.19% | 1.84% |

- The real temperature is inside the predicted 95% band about 94% of the time, the same as the exact model.
- Moment equations: more accurate, but only possible for linear models.
- Moment matching: works with any model, so it is the one we use next for the mosquito model.

**Figure:** `01_minn_moments_band_2024_h7.png`. x-axis: date (2024); y-axis: daily mean temperature (°C). Blue band: MINN 95% band (moment matching); dashed: exact band; red: real temperature.

**Code:** `notebooks/07_minn_moments_temperature/MINN_moments_temperature.ipynb`. Details: `docs/11_minn_mean_and_spread_temperature.md`.

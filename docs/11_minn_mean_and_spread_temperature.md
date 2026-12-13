# 11. MINN that learns the mean and the spread (temperature)

Notebook: `notebooks/07_minn_moments_temperature/MINN_moments_temperature.ipynb`. Results: `figures/minn_moments/` (runs, summary, band coverage, figure). Follows DECISIONS G3 (10 Dec: learn the moments, not one path; try equation-forcing and moment matching).

## 1. What the network does

Input: start day t0, start state x0 = (A0, ε_d0) from the real data, time ahead s (0 ≤ s ≤ h).
Output: mean and variance of A and of ε_d at t0 + s.
Start conditions are built in: mean = x0 + s·(…), variance = s·softplus(…), so at s = 0 the mean is x0 and the variance is 0.
Layers: 5 inputs → 32 → 32 → 32 → 4, tanh; Adam lr 0.01 → 0.001 at step 1800; 3000 steps; 256 start days per step; 5 runs; float64.

## 2. The two training methods (no real data in either loss)

**Method 1, moment equations (equation-forcing on the moments).** Our equations are linear, so by Itô the mean m and variance v follow:
- dm_A/dt = r_m ε̄_m sin θ_m + (b(t) − r_m) m_A, with b(t) = (2π/τ_m) cos θ_m / sin θ_m
- dv_A/dt = 2 (b(t) − r_m) v_A + σ_m²
- dm_ε/dt = r_d (ε̄_d − m_ε)
- dv_ε/dt = −2 r_d v_ε + σ_d²

Loss = (derivative from the network − right-hand side)² for all four, at 8 random times s per start day. (Same safety limit |sin θ_m| ≥ 0.1 as all notebooks.)

**Method 2, moment matching (SPINODE idea, O'Leary, Paulson & Mesbah 2022).** For each start day, simulate 64 random paths of the model with dW (Euler–Maruyama), compute their sample mean and variance at every path step, and make the network match them. Loss = (network mean − sample mean)² + (network variance − sample variance)².

**Reference:** the exact mean and variance from the moment equations (RK4, step 1/240 day). Checked against 5,000 Monte Carlo paths: sd of A after 7 days differs by 0.76% (normal sampling noise).

## 3. Results (5 runs each, all start days 2022–2024)

**Table 11.1: error against the exact moments (%, mean ± SD over 5 runs)**

| Horizon | Method | Mean temperature | Spread (sd) of temperature | Spread (sd) of ε_d | Time per run |
|---|---|---|---|---|---|
| 1 day | 1, moment equations | 0.03 ± 0.00 | 0.20 ± 0.01 | 0.09 ± 0.01 | 25 s |
| 1 day | 2, moment matching | 0.06 ± 0.02 | 0.80 ± 0.12 | 0.58 ± 0.21 | 116 s |
| 7 days | 1, moment equations | 0.14 ± 0.01 | 0.44 ± 0.09 | 0.20 ± 0.03 | 24 s |
| 7 days | 2, moment matching | 0.19 ± 0.02 | 1.84 ± 0.32 | 2.22 ± 0.12 | 132 s |

**Table 11.2: how often the real daily mean temperature falls inside the predicted 95% band (%)**

| Horizon | Exact, all days | Exact, 2024 | Method 1, all days | Method 1, 2024 | Method 2, all days | Method 2, 2024 |
|---|---|---|---|---|---|---|
| 1 day | 93.9 | 90.2 | 93.9 | 90.1 | 94.0 | 90.4 |
| 7 days | 94.3 | 92.1 | 94.3 | 92.1 | 94.8 | 92.8 |

## 4. What this means (simple words)

- **The network now learns the spread, not only the average.** Both methods give the mean within 0.2% and the spread within about 2% of the exact answer.
- **Method 1 is more accurate and about 5 times faster** here, but it needs the moment equations, which are exact only because the temperature model is linear.
- **Method 2 needs no moment equations**: it only needs random paths of the model (with dW). Its small extra error comes from using 64 paths per start day. **This is the method that carries over to the nonlinear mosquito model**, where exact moment equations do not exist.
- The predicted 95% bands contain the real temperature about 94% of the time overall (90–93% in 2024), the same as the exact model, so the network adds no error of its own.
- In the figure, the band gets wider and narrower around mid-April and mid-October. This comes from the term (2π/τ_m) A cos θ_m / sin θ_m in our equation, near where sin θ_m crosses zero; the exact band does the same, so it is a property of the model, not of the network.

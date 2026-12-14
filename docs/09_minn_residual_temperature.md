# 09. MINN prediction for temperature: residual loss (the professor's version)

**MINN = Math-model Informed Neural Network** (DECISIONS F1, 2026-12-07). This is the version Prof. Vaidya described in the 2026-12-07 meeting (`notes/meetings/2026-12-07_professor_meeting_MINN.md`). The older network (end-value loss, `docs/03`) is kept for comparison (DECISIONS F2).

Notebook: `notebooks/05_minn_residual_temperature/MINN_residual_temperature.ipynb`. Results table: `figures/minn_temperature/minn_residual_temperature_results.csv`. Plot: `figures/minn_temperature/minn_residual_rmse_2024.png`.

## 1. Old way vs new way (simple words)

| | Old network (end-value loss, Han, Jentzen & E) | New MINN (residual loss, the professor's) |
|---|---|---|
| What the network outputs | The prediction at the start, Y₀, plus corrections Z along each path | **The solution itself**: A and ε_d at any time s after the start day |
| How the equation is used | To make **random paths** (with noise σ dW) | **Inside the loss**: (derivative − right-hand side)² |
| Derivatives | Not used | dA/ds, dε_d/ds **calculated from the network** |
| Loss | (network end value − random path end value)² | model part + start part (+ data part) |
| Data in the loss | No | Optional: version "model + data" uses 2022–2023 only |
| Random paths needed | Yes | No |

## 2. Equations

Network: $X_\theta(t_0,x_0,s)=(A,\varepsilon_d)$ at time $t_0+s$, $0\le s\le h$.

**Model part** (Eq. 4 in sin/cos form, and the ε_d equation):
$$L_{\text{model}}=\Big(\tfrac{dA}{ds}-\big[r_m\bar\varepsilon_m\sin\theta_m-r_mA+\tfrac{2\pi}{\tau_m}A\tfrac{\cos\theta_m}{\sin\theta_m}\big]\Big)^2+\Big(\tfrac{d\varepsilon_d}{ds}-r_d(\bar\varepsilon_d-\varepsilon_d)\Big)^2$$
(same safety limit |sin θ_m| ≥ 0.1 as the other notebooks.)

**Start part:** $L_{\text{start}}=\big(X_\theta(t_0,x_0,0)-x_0\big)^2$

**Data part:** $L_{\text{data}}=\big(g(X_\theta(t_0,x_0,h))-\text{actual}(t_0+h)\big)^2$, $g=(T_m+A,\ T_m+A+\varepsilon_d,\ T_m+A-\varepsilon_d)$, start days in 2022–2023 only.

Written as on the professor's 7 Dec slide (multiply each model term by $dt$): $(dA-[\dots]dt)^2+(d\varepsilon_d-r_d(\bar\varepsilon_d-\varepsilon_d)dt)^2+\dots$ — the same loss.

**Loss** $=L_{\text{model}}+L_{\text{start}}+\lambda L_{\text{data}}$, with λ = 0 ("model only") or λ = 1 ("model + data").

Why no σ dW in the model part: the drift is linear in A and ε_d, so the **expected value** of the stochastic equations follows the same equation without noise. The network therefore predicts the expected temperature, the same thing the old network and the Monte Carlo reference predict.

Settings: inputs (A₀/5, (ε_d0 − ε̄_d)/1.3, sin θ_m, cos θ_m, s/h) → 32 → 32 → 32 → 2, tanh; Adam lr 0.01 → 0.001 at step 1800; 3000 steps; 256 start days × 8 times s per step; 5 runs; float64. Reference: 2000 random paths per day.

## 3. Results (5 runs each; 2024 = test year; the data part used 2022–2023 start days, so the first 1 or 7 days of 2024 entered it, see DECISIONS P20)

**Table 9.1: Relative error against the stochastic equations (%, mean ± SD over 5 runs)**

| Horizon | Version | Daily mean | Daily max | Daily min |
|---|---|---|---|---|
| 1 day | MINN model only | 0.081 ± 0.003 | 0.086 ± 0.003 | 0.116 ± 0.003 |
| 1 day | MINN model + data | 1.671 ± 0.039 | 2.003 ± 0.074 | 2.056 ± 0.055 |
| 7 days | MINN model only | 0.536 ± 0.088 | 0.498 ± 0.075 | 0.643 ± 0.104 |
| 7 days | MINN model + data | 4.676 ± 0.102 | 5.043 ± 0.164 | 5.822 ± 0.088 |

For comparison, the old network (docs/03, Table 1): 0.27 / 0.25 / 0.35 % (1 day) and 0.35 / 0.36 / 0.49 % (7 days).

**Table 9.2: RMSE against the actual data (°C)**

| Horizon | Quantity | Stoch. eqs, all days | MINN model only, all days | MINN model + data, all days | Stoch. eqs, 2024 | MINN model only, 2024 | MINN model + data, 2024 |
|---|---|---|---|---|---|---|---|
| 1 day | mean | 1.031 | 1.031 | 0.869 | 1.175 | 1.178 | 1.224 |
| 1 day | max | 1.657 | 1.657 | 1.361 | 1.863 | 1.866 | 1.879 |
| 1 day | min | 1.207 | 1.207 | 0.964 | 1.300 | 1.303 | 1.235 |
| 7 days | mean | 1.893 | 1.891 | 1.389 | 1.999 | 2.025 | 2.120 |
| 7 days | max | 2.464 | 2.476 | 1.768 | 2.578 | 2.611 | 2.567 |
| 7 days | min | 2.038 | 2.042 | 1.379 | 2.126 | 2.147 | 1.976 |

Time per run: about 18–22 s on a CPU (both versions).

## 4. What this means (simple words)

1. **Model only:** the MINN learns the stochastic equations' prediction very closely. At 1 day it is closer than the old network (about 0.1 % vs about 0.3 %); at 7 days it is a little less close (about 0.5–0.6 % vs about 0.35–0.5 %). Its RMSE against the actual data is the same as the stochastic equations'.
2. **Model + data:** it fits 2022–2023 much better (all-days RMSE drops), but those are the days it trained on. On the unseen 2024 days it is **not clearly better**: daily min improves (1.30 → 1.24 °C at 1 day, 2.13 → 1.98 °C at 7 days), daily mean gets worse (1.18 → 1.22 °C, 2.00 → 2.12 °C), and daily max is about the same.
3. So the data part mostly helps where the model has a known bias (daily min) and otherwise adds little. Fair comparisons must use the 2024 columns.

## 5. Plot

`minn_residual_rmse_2024.png`. x-axis: quantity (daily mean, max, min); y-axis: RMSE against the actual 2024 data (°C), lower = better. Left panel 1 day ahead, right panel 7 days ahead. Circles = stochastic equations; squares = MINN model only; triangles = MINN model + data.

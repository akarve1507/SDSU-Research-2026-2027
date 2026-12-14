# 03. MMNN prediction for the temperature model

**Name rule:** this method is always called **"MMNN prediction" (Math Model Neural Network prediction)**. Never write "BSDE". It follows the method of Han, Jentzen & E (PNAS 2018), which is cited as the source.

Notebook: `notebooks/02_mmnn_temperature/MMNN_temperature_data.ipynb` (with all outputs).

## 1. Step-by-step method

1. **Starting points from real days.** For each day: $A=T_{\text{obs}}-T_m$, $\varepsilon_d=(T_{\max}-T_{\min})/2$.
2. **Model for the computer.** State $X=(A,\varepsilon_d)$, moving with the stochastic equations (Eq. 13).
3. **What to predict.** Expected daily mean $T_m+A$, max $T_m+A+\varepsilon_d$, min $T_m+A-\varepsilon_d$, at **h = 1 and h = 7 days**.
4. **Reference (Monte Carlo).** From each real day, 2000 random paths of the stochastic equations, averaged = "stochastic equations" prediction.
5. **Network.** Time split into N steps: 24 × 1 h (h = 1) or 28 × 6 h (h = 7). One small network per step (gives $Z_n$) + one start network (gives $Y_0$ = prediction). Each: 4 inputs $(A/5,\ (\varepsilon_d-\bar\varepsilon_d)/1.3,\ \sin\theta_m,\ \cos\theta_m)$ → 14 → 14 → output, BatchNorm, ReLU.
6. **Training.** 256 random real days per step; simulate paths; $Y_{n+1}=Y_n+Z_n\Delta W_n$; **loss** $=\text{mean}\,|Y_N-g(X_N)|^2$; Adam lr 0.01 → 0.001 at step 1800; 3000 steps; 5 runs; float64.
7. **Prediction.** After training, $Y_0$ for each real day = MMNN prediction (`model.predict`).
8. **Compare.** Tables 1–2, plots.
9. **Hidden-layer test.** 0–4 hidden layers, 3 runs each, h = 1.
10. **Error regression line.** Perfect = slope 0, intercept 0.
11. **t-test.** Best-fit line, then values on the line, then two-sample t-test. p > 0.05 means not statistically different.

## 2. Equations

**Eq. 13: Forward stochastic equation**
$$dX_t=\mu(t,X_t)dt+\Sigma\,dW_t,\quad X=(A,\varepsilon_d),\quad \mu=\begin{pmatrix}\text{drift of Eq. 4}\\ r_d(\bar\varepsilon_d-\varepsilon_d)\end{pmatrix},\quad \Sigma=\mathrm{diag}(\sigma_m,\sigma_d)$$

**Eq. 14: What is predicted**
$$u(t_0,x)=E[g(X_{t_0+h})\mid X_{t_0}=x],\qquad g=(T_m+A,\ T_m+A+\varepsilon_d,\ T_m+A-\varepsilon_d)$$

**Eq. 15: PDE behind it (Feynman–Kac)**
$$\partial_tu+\mu\cdot\nabla u+\tfrac12\mathrm{Tr}(\Sigma\Sigma^\top\nabla^2u)=0,\quad u(t_0+h,x)=g(x);\qquad Y_t=u(t,X_t),\ Z_t=\Sigma^\top\nabla u,\ dY_t=Z_t^\top dW_t$$

**Eq. 16: MMNN step and training loss**
$$Y_{n+1}=Y_n+Z_n\Delta W_n,\quad Y_0=\text{network}(t_0,X_0),\quad Z_n=\text{network}_n(t_n,X_n);\qquad \text{Loss}=E\big[|Y_N-g(X_N)|^2\big]$$

**Eq. 17: Error measures**
$$\text{RMSE}=\sqrt{\tfrac1n\sum(\hat T_i-T_i)^2},\quad \text{Rel. error}=\tfrac{100\%}{n}\sum\tfrac{|\hat T_i-T_i|}{|T_i|},\quad R^2=1-\tfrac{\sum(\hat T_i-T_i)^2}{\sum(T_i-\bar T)^2}$$

**Eq. 18: Best-fit line and t-test**
$$y=mx+c,\quad \hat y_i=mx_i+c,\quad t=\frac{\bar x-\bar{\hat y}}{\sqrt{s_x^2/n+s_{\hat y}^2/n}}$$

## 3. Where things are in the code

| Thing | Notebook step | Code |
|---|---|---|
| Model definition | Step 5 | `class MMNN(nn.Module)`: `__init__` builds `u0` (prediction network) and `z_nets` (one per step); `forward` runs $Y_{n+1}=Y_n+Z_n dW_n$ and returns **Y_end** = $Y_N$; `predict` returns $Y_0$ |
| Model is created | Step 6 (NEW) | `model = MMNN(N)` |
| Model is called | Step 6 (NEW) | `model(t0, X, dW, dt)` → runs `forward` → Y_end |
| Loss | Step 6 (NEW) | `loss = torch.mean((model(t0, X, dW, dt) - daily_targets(X[-1])) ** 2)` |
| Loss plot | Step 8 (3rd plot) | "Training loss of the MMNN prediction" (`figures/mmnn_temperature/mmnn_training_loss.png`) |

Note: the notebook has an **old Step 6** cell (skip it) and **STEP 6 (NEW)** (run it). Run order: Steps 1–5, Step 6 NEW, 7, 8, 8B, 8C, 8D, (9 optional, ~45 min).

## 4. Results

**Table 1: MMNN vs stochastic equations (relative error, mean ± SD over 5 runs)**

| | Daily mean | Daily max | Daily min |
|---|---|---|---|
| 1 day | 0.27% ± 0.05% | 0.25% ± 0.03% | 0.35% ± 0.05% |
| 7 days | 0.35% ± 0.05% | 0.36% ± 0.04% | 0.49% ± 0.06% |

Training-time final error: 0.29% ± 0.04% (1 day), 0.40% ± 0.05% (7 days). Runtime per run (latest run): 146 s (1 day), 168 s (7 days).

**Table 2: RMSE (°C) against the actual data (relative error in brackets)**

| Horizon | Quantity | Average curve | Stochastic eqs | MMNN |
|---|---|---|---|---|
| 1 day | mean | 2.364 (7.55%) | 1.030 (2.92%) | 1.027 (2.91%) |
| 1 day | max | 2.936 (7.68%) | 1.657 (4.13%) | 1.652 (4.13%) |
| 1 day | min | 2.470 (9.43%) | 1.207 (4.15%) | 1.203 (4.16%) |
| 7 days | mean | 2.365 (7.54%) | 1.897 (5.75%) | 1.883 (5.71%) |
| 7 days | max | 2.940 (7.69%) | 2.469 (6.38%) | 2.459 (6.35%) |
| 7 days | min | 2.465 (9.37%) | 2.042 (7.56%) | 2.028 (7.51%) |

**Table 3: Hidden layers (1 day, 3 runs)**

| Hidden layers | Rel. error | SD | RMSE vs data | Time/run (latest run) |
|---|---|---|---|---|
| 0 | 0.318% | 0.036% | 1.027 °C | 80 s |
| 1 | 0.328% | 0.004% | 1.030 °C | 113 s |
| **2 (used)** | **0.289%** | 0.042% | 1.029 °C | 144 s |
| 3 | 0.266% | 0.041% | 1.028 °C | 174 s |
| 4 | 0.278% | 0.025% | 1.030 °C | 204 s |

Depth barely matters; 2 layers is a good balance.

**Error regression (error = MMNN − true, perfect slope 0 & intercept 0)**

| Horizon | Comparison | Slope (95% CI) | Intercept (95% CI) | Mean error |
|---|---|---|---|---|
| 1 day | vs stochastic eqs | −0.0085 [−0.0100, −0.0070] | 0.243 [0.202, 0.284] °C | 0.011 °C |
| 7 days | vs stochastic eqs | −0.0088 [−0.0115, −0.0061] | 0.253 [0.179, 0.327] °C | 0.013 °C |
| 1 day | vs actual data | −0.0735 [−0.0881, −0.0589] | 2.024 [1.622, 2.425] °C | 0.030 °C |
| 7 days | vs actual data | −0.2380 [−0.2623, −0.2136] | 6.592 [5.924, 7.260] °C | 0.130 °C |

(The predicted-vs-true version has slope = 1 + error slope, e.g. 0.991 and 0.762.) Bottom row: too warm on cold days, too cold on hot days, more so at 7 days. "Not perfect is better for us" (Prof).

**t-test (x = true value, ŷ = best-fit line value)**

| Horizon | Comparison | m | c | Mean x | Mean ŷ | t | p (two-sample) | t (paired) | p (paired) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | vs stochastic eqs | 0.9915 | 0.2428 | 27.139 | 27.151 | −0.068 | **0.9455** | −11.281 | 5.35e-28 |
| 1 | vs actual data | 0.9265 | 2.0235 | 27.121 | 27.151 | −0.182 | **0.8559** | −3.367 | 7.85e-04 |
| 7 | vs stochastic eqs | 0.9912 | 0.2531 | 27.273 | 27.287 | −0.091 | **0.9275** | −14.576 | 4.29e-44 |
| 7 | vs actual data | 0.7620 | 6.5919 | 27.157 | 27.287 | −0.858 | **0.3910** | −4.533 | 6.46e-06 |

All two-sample p > 0.05, so **not statistically different**. Paired p-values are tiny because this paired test is not usable (correction below); report only the two-sample test. Correction (2026-12-13, DECISIONS C9): the paired test here compares x with the line values ŷ = m x + c; their daily differences hardly vary when m ≈ 1, so its p-value is near 0 even with no real difference. It is not a usable test. A paired test would have to compare x with the MINN values themselves. Why 4 p-values: 2 horizons × 2 comparisons.

Figures: `figures/mmnn_temperature/`.

# 05. MMNN prediction for the mosquito population

Notebook: `notebooks/04_mmnn_mosquito/MMNN_mosquito.ipynb` (with all outputs). Code: `src/mmnn_mosquito.py` (set `DATA_PATH` at the top, or use the notebook with `files.upload()`).

Same method as the temperature MMNN (`03_mmnn_temperature.md`), applied to the **combined temperature + mosquito model**. C = 10,000.

## 1. Steps

1. **Settings** (Step 1): temperature parameters, mosquito parameters, C = 10,000, HORIZONS = [1, 7], N_RUNS = 5, ITERS = 3000, BATCH = 256, LR = 0.01.
2. **Upload data** (Step 2): actual Dhaka temperature (1096 days).
3. **Mosquitoes driven by the actual temperature** (Step 3): hourly $T=T_{\text{obs}}(\text{day})+\varepsilon_{\text{obs}}(\text{day})\sin\theta_d$, deterministic mosquito equations, 1 warm-up year. This gives the mosquito numbers at the start of each day, which are the **starting points** (we have no real mosquito counts, decision D6). Also run with the smooth temperature for comparison.
4. **Combined stochastic model** (Step 4): state $X=(A_{\text{temp}},\varepsilon_d,A_{aq},M_s)$, 6 Wiener processes (W_m, W_d, W_1…W_4); Euler–Maruyama with clipping at 0.
5. **Monte Carlo** (Step 5): 2000 paths per start day.
6. **MMNN** (Step 6): 6 inputs (A_temp/5, (ε_d − ε̄_d)/1.3, sin θ_m, cos θ_m, A_aq/C, M_s/(4C)); hidden width 16; 2 hidden layers; Z has K × 6 = 12 outputs per step; targets = (M_s, A_aq)/1000. **Start value = today's mosquito numbers + network output** (it learns the change, decision D7).
7. **Training** (Steps 7, 7B): same settings as temperature, 5 runs per horizon (about 2 min per run in Colab).
8. **Tables** (Step 8), **plots** (Step 9), **regression line + t-test** (Step 10), **hidden layers** (Step 11, optional, about 25 min).

## 2. Results

**Withdrawn (audit 2026-12-13, DECISIONS P6):** all **7-day** results below are not valid. For h = 7 the code used 6-hour steps (`N = 4*h`), too large for the aquatic equation (aquatic numbers went above C on 40% of start days even without noise). The old network is not rerun; the new mosquito MINN (mean and spread) uses 1-hour steps. The 1-day results used 1-hour steps and stand. (from the Colab run, 2026-12-01)

Mosquitoes driven by the actual temperature: adult females min 15,313, mean 33,590, max 39,935.

**Table 1: MMNN vs stochastic equations (relative error, 5 runs)**

| | Adult females | Aquatic |
|---|---|---|
| 1 day | 0.0282% ± 0.0019% | 0.0474% ± 0.0071% |
| 7 days | 0.1956% ± 0.0088% | 0.1878% ± 0.0220% |

Runtime per run: 124 s (1 day), 143 s (7 days).

**Table 2: Error against the mosquitoes driven by the actual temperature**

| Horizon | Quantity | Method | RMSE (mosquitoes) | Rel. error |
|---|---|---|---|---|
| 1 | Adults | Deterministic (smooth T) | 4609.7 | 12.928% |
| 1 | Adults | Stochastic eqs | 16.8 | 0.041% |
| 1 | Adults | MMNN | 17.9 | 0.042% |
| 1 | Aquatic | Deterministic (smooth T) | 58.4 | 0.267% |
| 1 | Aquatic | Stochastic eqs | 5.8 | 0.011% |
| 1 | Aquatic | MMNN | 14.2 | 0.033% |
| 7 | Adults | Deterministic (smooth T) | 4621.4 | 12.978% |
| 7 | Adults | Stochastic eqs | 675.2 | 1.579% |
| 7 | Adults | MMNN | 661.0 | 1.550% |
| 7 | Aquatic | Deterministic (smooth T) | 58.6 | 0.267% |
| 7 | Aquatic | Stochastic eqs | 258.1 | 2.211% |
| 7 | Aquatic | MMNN | 255.9 | 2.190% |

Using the real, changing temperature matters a lot (smooth curve is about 13% off for adults).

**Error regression (adults, error = MMNN − stochastic; perfect slope 0, intercept 0)**

| Horizon | Slope | Intercept | Mean error |
|---|---|---|---|
| 1 | 0.000194 | −6.20 | 0.32 mosquitoes (0.0001%) |
| 7 | 0.001834 | −57.81 | 3.83 mosquitoes (0.0043%) |

**t-test (adults, x = stochastic value, ŷ = best-fit line value)**

| Horizon | m | c | Mean x | Mean ŷ | t | p |
|---|---|---|---|---|---|---|
| 1 | 1.00019 | −6.20 | 33,587.7 | 33,588.0 | −0.0013 | **0.9990** |
| 7 | 1.00183 | −57.81 | 33,601.5 | 33,605.3 | −0.0157 | **0.9874** |

Both: not statistically different.

**Table 3: Hidden layers (adults, 1 day, 3 runs)**

| Hidden layers | Rel. error | SD | Time/run |
|---|---|---|---|
| 0 | 0.3871% | 0.0004% | 84 s |
| 1 | 0.0366% | 0.0014% | 100 s |
| **2 (used)** | **0.0283%** | 0.0022% | 117 s |
| 3 | 0.0283% | 0.0012% | 135 s |
| 4 | 0.0248% | 0.0003% | 162 s |

Different from temperature: 0 hidden layers is about 14× worse. The mosquito model is more complicated, so the network needs at least one hidden layer; 2 is a good balance.

Figures: `figures/mmnn_mosquito/`.

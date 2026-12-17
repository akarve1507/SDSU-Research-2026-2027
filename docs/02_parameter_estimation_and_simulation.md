# 02. Parameter estimation, simulation and temperature results

## 1. Data

- File: `data/dhaka_weather_dengue_2022_2024.xlsx` (1096 days, 1 Jan 2022 – 31 Dec 2024).
- Columns used: `datetime`, `temp` (daily mean), `tempmax`, `tempmin`, all in **°F**, converted with $(F-32)\cdot 5/9$.
- Other columns (humidity, precipitation, dengue cases, …) are **not used** (no dengue part, decision B1). **There are no mosquito counts.**

Notation: $T_i$ = daily mean on day $t_i$, $T_i^{\max}, T_i^{\min}$, $\Delta t=1$ day.

## 2. Estimation equations

**Equation 9: Mean and seasonal wave (sine fit)**
$$T_m=\frac1n\sum_i T_i,\qquad T_i\approx\beta_0+\beta_1\sin(\omega_mt_i)+\beta_2\cos(\omega_mt_i)$$
$$\bar\varepsilon_m=\text{average over 2022, 2023, 2024 of }\sqrt{\beta_1^2+\beta_2^2},\qquad \phi_m=\frac{\operatorname{atan2}(\beta_2,\beta_1)}{\omega_m}\bmod 365$$
Yearly amplitudes: 4.31, 4.26, 5.06 °C → average 4.54 °C.

**Equation 10: $r_m$ and $\sigma_m$ (regression through the origin on Eq. 4)**
$$A_i=T_i-T_m,\quad Y_i=\frac{A_{i+1}-A_i}{\Delta t}-\omega_mA_i\frac{\cos\theta_m(t_i)}{\sin\theta_m(t_i)},\quad X_i=\bar\varepsilon_m\sin\theta_m(t_i)-A_i$$
$$r_m=\frac{\sum X_iY_i}{\sum X_i^2}\ \ (\text{only }|\sin\theta_m|>0.1),\qquad \sigma_m=\mathrm{SD}(Y_i-r_mX_i)\sqrt{\Delta t}$$
1026 of 1095 days used (69 excluded near April/October).

**Equation 11: Day–night parameters**
$$\varepsilon_{d,i}=\frac{T_i^{\max}-T_i^{\min}}2,\quad \bar\varepsilon_d=\overline{\varepsilon_{d,i}},\quad Y_i=\frac{\varepsilon_{d,i+1}-\varepsilon_{d,i}}{\Delta t},\ X_i=\bar\varepsilon_d-\varepsilon_{d,i},\quad r_d=\frac{\sum X_iY_i}{\sum X_i^2},\ \sigma_d=\mathrm{SD}(Y_i-r_dX_i)\sqrt{\Delta t}$$
$\phi_d=0.625$ assumed (peak at 3 PM).

## 3. Parameter values (exact values used in all code)

| Parameter | Value | Meaning |
|---|---|---|
| $T_m$ | 27.114659 °C | mean temperature |
| $\bar\varepsilon_m$ | 4.541995 °C | seasonal wave size |
| $\phi_m$ | 268.3952 days | seasonal timing |
| $r_m$ | 0.111365 /day | seasonal pull-back rate |
| $\sigma_m$ | 1.037413 °C/√day | seasonal randomness |
| $\bar\varepsilon_d$ | 3.858957 °C | day–night wave size |
| $\phi_d$ | 0.625 day | day–night timing (assumed) |
| $r_d$ | 0.277695 /day | day–night pull-back rate |
| $\sigma_d$ | 0.883995 °C/√day | day–night randomness |
| $\tau_m,\tau_d$ | 365, 1 days | periods |

## 4. Simulation

**Equation 12: Euler–Maruyama**
$$A_{n+1}=A_n+\Big[r_m\bar\varepsilon_m\sin\theta_m-r_mA_n+\omega_mA_n\frac{\cos\theta_m}{\sin\theta_m}\Big]\Delta t+\sigma_m\sqrt{\Delta t}\,\xi_n$$
$$\varepsilon_{d,n+1}=\varepsilon_{d,n}+r_d(\bar\varepsilon_d-\varepsilon_{d,n})\Delta t_h+\sigma_d\sqrt{\Delta t_h}\,\eta_n,\quad B_n=\varepsilon_{d,n}\sin\theta_d,\quad T_n=T_m+A_n+B_n$$
- $\Delta t=1$ day for A; $|\sin\theta_m|$ clipped at ≥ 0.1 in the denominator.
- $\Delta t_h=1$ hour for $\varepsilon_d$ (B simulated through its amplitude, decision A10).
- 200 runs for the bands; data band from a 31-day rolling window.

## 5. Temperature results

| Quantity | Real data | Model |
|---|---|---|
| Mean of daily mean | 27.11 °C | 27.46 °C |
| Mean of daily max | 31.28 °C | 31.40 °C |
| Mean of daily min | 23.56 °C | 23.49 °C |
| Mean day–night amplitude | 3.86 °C | 3.94 °C |
| Median day–night amplitude | 3.88 °C | 3.97 °C |

- Average curve vs data: RMSE 2.36 °C, $R^2=0.649$.

**Current one_wave model, complete model vs data (2026-12-16, proposal Table 3 and slide 18):** averages over the 1,096 days, data vs model (mean of 200 runs, seed 1; daily part = S03 band runs, B with ε_d stepped hourly, per-day max/min/mean of 24 hours): daily mean 27.11 vs 27.09 °C, daily max 31.28 vs 31.01 °C, daily min 23.56 vs 23.15 °C, day–night size (half range) 3.86 vs 3.93 °C. Computed (with asserts) in `presentations/2026-12-17-proposal/document/build/make_figures.py` and `build/build_opening.py`. The table above is older and kept as the record.
- Real amplitude is larger in the dry season (about 4.5–5 °C) than in the monsoon (about 2.6–3 °C); the model uses one average size.
- Winter cold spells (Jan 2023: 16.2 °C, Jan 2024: 14.1 °C) are colder than the model.

**Band coverage (200 runs)** — older single-run numbers, kept as the record; the step box S03 now makes these numbers and figures from code for both tracks (`figures/S03_temperature_check/<track>/bands.csv`).

| Band | Expected | Real days inside |
|---|---|---|
| 2.5–97.5 | 95% | 92.97% |
| 5–95 | 90% | 88.78% |
| 7.5–92.5 | 85% | 84.12% |

**Data band vs model band:** mean width 5.089 °C (data) vs 9.372 °C (model); the model band covers 92.78% of the data band. The model band bulges near April/October ($\sin\theta_m\approx0$).

"Covers" = for each day, the part of the data band inside the model band ÷ the data band's width, averaged over days. S03 now computes it from code: 92.54% (one_wave, mean of 20 seeds; seed range 92.01–93.01%), so the 92.78% above is within seed noise. two_waves: 91.79%.

Figures: `figures/temperature/` (fig_seasonal, fig_diurnal, fig_complete, fig_paths, fig_bands, fig_databand, data_band_95).

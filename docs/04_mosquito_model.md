# 04. Mosquito model and the combined temperature + mosquito model

Notebook: `notebooks/03_mosquito_combined/Mosquito_temperature_model.ipynb` (with outputs). Code: `src/mosquito_combined_model.py`.

## 1. Mosquito model (Vaidya & Wang 2021; paper §4–5)

State: $A(t)$ = aquatic mosquitoes (eggs, larvae, pupae), $M_s(t)$ = adult female mosquitoes. (In code `A_aq`, to avoid confusion with the temperature part `A_temp`.) No dengue, so $N_M=M_s$.

**Deterministic system**
$$\frac{dA}{dt}=k\,\delta(T)\Big(1-\frac{A}{C}\Big)N_M-\big[\theta(T)+\mu_a(T)\big]A,\qquad \frac{dM_s}{dt}=\theta(T)A-\mu_m(T)M_s$$

**Four temperature-dependent rates**
$$\delta(T)=\varepsilon_\delta+\frac{\delta_m(T-a_\delta)^{N_\delta}}{b_\delta^{N_\delta}+(T-a_\delta)^{N_\delta}}\ \ (T\ge a_\delta),\qquad \theta(T)=\varepsilon_\theta+a_{0\theta}T(T-a_{1\theta})\sqrt{a_{2\theta}-T}\ \ (a_{1\theta}\le T\le a_{2\theta})$$
$$\mu_a(T)=a_{0}+a_{1}T+a_{2}T^2+a_{3}T^3+a_{4}T^4,\qquad \mu_m(T)=b_{0}+b_{1}T+b_{2}T^2$$

**Parameter values (paper table = Vaidya–Wang Table 2.1)**

| Parameter | Value | Parameter | Value |
|---|---|---|---|
| $k$ | 0.5 | $a_{0\theta}$ | 8.044e-5 |
| $\delta_m$ | 9.531 | $a_{1\theta}$ | 11.386 |
| $b_\delta$ | 22.55 | $a_{2\theta}$ | 40.1461 |
| $N_\delta$ | 7.084 | $\varepsilon_\theta$ | 1e-6 |
| $a_\delta$ | 0 | $\mu_a$: $a_0..a_4$ | 2.914, −0.4986, 0.03099, −8.236e-4, 7.975e-6 |
| $\varepsilon_\delta$ | 1e-6 | $\mu_m$: $b_0..b_2$ | 0.1901, −0.0134, 2.739e-4 |
| **$C$** | **10,000 (set by Prof, DECISIONS G7)** | | |

**Stochastic mosquito model (Allen's method, paper §5).** Four events with rates
$\lambda_1=k\delta(T)(1-A/C)M_s$ (new aquatic), $\lambda_2=\theta(T)A$ (aquatic → adult), $\lambda_3=\mu_a(T)A$ (aquatic death), $\lambda_4=\mu_m(T)M_s$ (adult death):
$$dA=(\lambda_1-\lambda_2-\lambda_3)dt+\sqrt{\lambda_1}dW_1-\sqrt{\lambda_2}dW_2-\sqrt{\lambda_3}dW_3,\qquad dM_s=(\lambda_2-\lambda_4)dt+\sqrt{\lambda_2}dW_2-\sqrt{\lambda_4}dW_4$$

## 2. What the rates look like at Dhaka temperatures

| T (°C) | δ (eggs/day) | θ (/day) | μ_a (/day) | μ_m (/day) | adult life 1/μ_m (days) | aquatic→adult 1/θ (days) |
|---|---|---|---|---|---|---|
| 14 | 0.315 | 0.0151 | 0.0540 | 0.0562 | 17.8 | 66.4 |
| 15 | 0.503 | 0.0219 | 0.0318 | 0.0507 | 19.7 | 45.7 |
| 20 | 2.854 | 0.0622 | 0.0252 | 0.0317 | 31.6 | 16.1 |
| 25 | 6.433 | 0.1065 | 0.0642 | 0.0263 | 38.0 | 9.4 |
| 27.1 | 7.493 | 0.1237 | 0.0710 | 0.0281 | 35.6 | 8.1 |
| 30 | 8.417 | 0.1431 | 0.0696 | 0.0346 | 28.9 | 7.0 |
| 33 | 8.929 | 0.1534 | 0.0683 | 0.0462 | 21.7 | 6.5 |

- δ and θ rise with temperature; μ_a stays low in the Dhaka range; μ_m is U-shaped, lowest at about 24–25 °C.
- Dhaka (average 27.1 °C) is close to the best range for mosquitoes.
- The rate plot (`figures/mosquito/01_mosquito_rates_vs_temperature.png`) uses the **formulas only**, over a grid of 10–40 °C. The shaded area is the Dhaka range (14–34 °C), and the dotted line is $T_m=27.1$. **It does not use the temperature model.**

## 3. Combined model (how the two models connect)

Temperature model T(t) → the 4 rates at each hour → mosquito equations → A_aq(t), M_s(t).

- Hourly step (Euler / Euler–Maruyama), warm-up year 2021, start A = M = C/2.
- (1) Deterministic: smooth $T_{\det}$ + deterministic mosquito equations. (2) Stochastic: stochastic temperature + stochastic mosquito equations, 200 runs.

## 4. Results (C = 10,000)

| | Det. mean | Det. min | Det. max | Stochastic mean (200 runs) |
|---|---|---|---|---|
| Aquatic A_aq | 9,851 | 9,822 | 9,867 | 9,837 |
| Adult females M_s | 35,258 | 30,468 | 38,685 | 32,738 |

- Aquatic stays near C (water almost always full).
- Adults: lowest in January; peaks around May and Oct–Nov; dip in Jul–Aug (hottest, ~31–32 °C, adults die faster).
- Stochastic runs drop to about 22,000–25,000 in some winters (e.g. Jan 2024); bands are widest in winter.
- **Finding:** random temperature lowers the average adult population by about 7% (32,700 vs 35,300), because the rates are curved: cold days hurt more than warm days help.

Figures: `figures/mosquito/`.

## Noise split: temperature randomness vs mosquito randomness (2026-12-11)

Notebook: `notebooks/06_noise_split/Noise_split.ipynb` (same model as above, C = 10,000, 200 runs per random case). Figure: `figures/noise_split/01_noise_split_adults.png`; table: `figures/noise_split/noise_split_table.csv`.

| Case | Mean aquatic A | Mean adults M | Change in adults vs case 1 |
|---|---|---|---|
| 1. Smooth temperature, deterministic mosquitoes | 9,851 | 35,258 | 0.00% |
| 2. Random temperature only | 9,837 | 32,764 | −7.07% |
| 3. Random mosquito events only | 9,851 | 35,257 | −0.00% |
| 4. Both random | 9,837 | 32,762 | −7.08% |

- **Finding:** temperature randomness explains almost all (99.9%) of the drop in adults; random mosquito events explain almost none. S05 (3 seeds, both tracks): 99.4% and 98.0%, both within Monte Carlo noise of 100%.
- Why: with about 30,000–38,000 adults, the random event terms (size about the square root of the event rates) are tiny compared with the numbers themselves, so they average out.
- Checked with three more seeds (21, 22, 23): random temperature only gave −7.21%, −7.43%, −7.07%; random mosquito events only gave +0.011%, −0.028%, −0.006%.


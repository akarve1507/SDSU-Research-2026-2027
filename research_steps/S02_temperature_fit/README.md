# S02_temperature_fit

## 1. Purpose
Fit the temperature model of each track from the daily data, on all years and once without the test year.

## 2. Why this step is needed
The temperature drives the mosquito and dengue models; every later step reads these fitted values, so a change here reaches all of them.

## 3. Equations
**one_wave** (current model, docs/02): Eq. 9 seasonal sine T_m + ε̄_m sin θ_m, θ_m = (2π/365)(t + φ_m), ε̄_m = average of yearly amplitudes, φ_m from the all-years fit; Eq. 10: A_i = T_i − T_m, Y_i = (A_{i+1} − A_i) − (2π/365) A_i cos θ_m/sin θ_m, X_i = ε̄_m sin θ_m − A_i, r_m = ΣXY/ΣX², σ_m = SD(Y − r_m X), days with |sin θ_m| > 0.1.

**two_waves** (DECISIONS P7): S(t) = T_m + ε_1 sin θ_1 + ε_2 sin θ_2 (T_m = fitted intercept), θ_1 = (2π/365)(t + φ_1), θ_2 = (4π/365)(t + φ_2) by least squares; X_i = T_i − S(t_i), ρ = ΣX_iX_{i+1}/ΣX_i², r = −ln ρ, σ = SD(X_{i+1} − ρX_i)·√(2r/(1 − ρ²)).

**Both:** day–night Eq. 11: ε̄_d = mean ε_d,i, Y = ε_d,i+1 − ε_d,i, X = ε̄_d − ε_d,i, r_d = ΣXY/ΣX², σ_d = SD(Y − r_d X); φ_d = 0.625 (assumed, DECISIONS A6).

## 4. Inputs
S01 `daily_data.csv`; settings `temperature_model`, `sin_limit`, `day_night`, `test_year`.

## 5. Outputs
`figures/S02_temperature_fit/<track>/results.json` (`params_all_years`, `params_without_test_year`). Used by S03 (and later S04–S09).

## 6. Results (filled in automatically by `run.py` from `figures/S02_temperature_fit/<track>/results.json`)
<!-- RESULTS:START -->
**Track `one_wave`** (run 2026-12-16 21:09, fingerprint `cfa6321f1760b3b1`)

| Result | Value |
|---|---|
| T_m (fit on all years) | 27.114659 |
| eps_m_bar (fit on all years) | 4.542046 |
| phi_m (fit on all years) | 268.395175 |
| r_m (fit on all years) | 0.111365 |
| sigma_m (fit on all years) | 1.037413 |
| pairs_used (fit on all years) | 1,026 |
| pairs_total (fit on all years) | 1,095 |
| eps_d_bar (fit on all years) | 3.858957 |
| r_d (fit on all years) | 0.277695 |
| sigma_d (fit on all years) | 0.883995 |
| phi_d (fit on all years) | 0.625 |
| T_m (fit without 2024) | 27.38105 |
| eps_m_bar (fit without 2024) | 4.285449 |
| phi_m (fit without 2024) | 268.465872 |
| r_m (fit without 2024) | 0.110366 |
| sigma_m (fit without 2024) | 0.955792 |
| pairs_used (fit without 2024) | 683 |
| pairs_total (fit without 2024) | 729 |
| eps_d_bar (fit without 2024) | 3.840677 |
| r_d (fit without 2024) | 0.271642 |
| sigma_d (fit without 2024) | 0.857226 |
| phi_d (fit without 2024) | 0.625 |

**Track `two_waves`** (run 2026-12-16 21:09, fingerprint `c743d8be10fdb5bb`)

| Result | Value |
|---|---|
| T_m (fit on all years) | 27.120848 |
| eps_1 (fit on all years) | 4.539565 |
| phi_1 (fit on all years) | 268.390321 |
| eps_2 (fit on all years) | 2.442149 |
| phi_2 (fit on all years) | 125.656785 |
| r (fit on all years) | 0.237626 |
| sigma (fit on all years) | 1.114485 |
| eps_d_bar (fit on all years) | 3.858957 |
| r_d (fit on all years) | 0.277695 |
| sigma_d (fit on all years) | 0.883995 |
| phi_d (fit on all years) | 0.625 |
| T_m (fit without 2024) | 27.38105 |
| eps_1 (fit without 2024) | 4.285082 |
| phi_1 (fit without 2024) | 268.465872 |
| eps_2 (fit without 2024) | 2.274519 |
| phi_2 (fit without 2024) | 127.809079 |
| r (fit without 2024) | 0.234938 |
| sigma (fit without 2024) | 1.017864 |
| eps_d_bar (fit without 2024) | 3.840677 |
| r_d (fit without 2024) | 0.271642 |
| sigma_d (fit without 2024) | 0.857226 |
| phi_d (fit without 2024) | 0.625 |

<!-- RESULTS:END -->

## 7. Status
Built 2026-12-13. Verifier and supervisor reports: `checks/`.

## 8. Notes
one_wave reproduces docs/02 §3 (ε̄_m = 4.542046 from the fit; docs/02 and the old code use 4.541995, audit minor item 1).

## 9. Change log
- 2026-12-13: step created (DECISIONS P8).

## 10. Shown to the professor?
Not yet.

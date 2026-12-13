# Audit 01: stochastic temperature model and parameter estimation

Scope: docs/01_temperature_model.md, docs/02_parameter_estimation_and_simulation.md, notebooks/01_temperature/*.ipynb (saved outputs), data/dhaka_weather_dengue_2022_2024.xlsx, and the temperature sections of paper/latest/Research_under_professor_vaidya_18.tex (Sec. 2, 3, 6.1 to 6.7, 7.1). Nothing in the repo was changed. My check scripts are in /tmp/audit/scripts/ (a1.py to a4.py). I used short scripts only and did not run whole notebooks.

## Problems found

1. **CRITICAL: the SDE is singular at the zeros of sin θ, so the analytical solution and the claim E[T] = T_det only hold up to the first zero.**
   - Where: paper Sec. 3.7 (lines 594 to 679, Eq. A_solution_general, A_solution, B_solution, T_det); docs/01 §3 (Eq. 6 to 8).
   - What is wrong: the drift term ω A cos θ / sin θ is singular wherever sin θ = 0. Just before a zero it acts like −A/(t0 − t), which is a Brownian-bridge drift: it forces A(t0) = 0 almost surely. Just after a zero the solution is not unique, because A = sin θ(t)·[C + …] works for any C, and the stochastic integral ∫ ds / sin² θ(s) diverges there. So the formula with ∫₀ᵗ … / sin θ(s) dW(s) is undefined once [0, t] contains a zero.
   - With φ_m = 268.395, sin θ_m = 0 at t ≈ 96.6 (about 7 April) and t ≈ 279.1 (about 6 October) each year. Starting from t = 0, the A solution is valid only until about 7 April 2022. For B (zeros every half day, the first at t = 0.875) it is valid for less than one day.
   - Line 657 ("Since the Itô integrals … have zero mean, the expected temperature is T_det") is therefore not justified over the 3-year period. Line 679 states the "between zeros" limit, but Eq. T_det is still presented as valid for all t. docs/01 Eq. 8 also adds "or after a long time", but a long time is impossible because a zero comes every half year.
   - The clipped simulation is a different, well-posed model. In my 200-run ensemble its mean differs from T_det by up to 0.90 °C near the zeros (average difference 0.012 °C).
   - The same singularity explains why direct simulation of the dB equation "collapsed" (DECISIONS A10). B is pinned to 0 twice a day. Paper line 1574 calls this "accumulated numerical error", but it is a property of the equation itself.
   - Suggested fix: state that Eq. final_A/final_B define a process only between zeros, that the zeros are an intrinsic singularity, and that the model actually used is the clipped version (|sin θ_m| ≥ 0.1) for A and the amplitude form for B. Restate E[T] = T_det as an approximation, checked against the ensemble mean. Or reformulate A through its amplitude ε_m (as already done for B), which removes the singularity.

2. **MAJOR: the noise placement is inconsistent between the equations, the estimation and the simulation (A versus B).**
   - Where: paper Eq. final_B (line 486 to 508), Eq. temperature_variance (line 512 to 520), line 1603; docs/01 Eq. 5 and 7; docs/02 Eq. 12.
   - What is wrong: the product rule (no Itô correction is needed, because sin θ is deterministic) applied to A = ε sin θ with dε = r(ε̄ − ε)dt + σ dW gives a noise term σ sin θ dW, not σ dW.
     - For A, the docs and paper add additive noise σ_m dW_m after the derivation, and σ_m is estimated on the A equation. This is consistent with itself, but it is not "derived" from noisy amplitudes.
     - For B, the simulation puts the noise on ε_d. The effective equation is dB = […]dt + σ_d sin θ_d dW_d, and σ_d was estimated from the ε_d series. So the B process that is simulated and reported is not Eq. final_B / docs Eq. 5.
   - Paper line 1603 says the representation "has the same drift as equation final_B". That is true, but the diffusion term differs, and the paper does not say so.
   - Eq. temperature_variance, Var[dT] = (σ_m² + σ_d²)dt, is wrong for the simulated model. The correct value is (σ_m² + σ_d² sin² θ_d)dt.
   - Suggested fix: write the B equation actually used, with σ_d sin θ_d dW_d (or state B = ε_d sin θ_d with the ε_d SDE as the model), correct the variance formula, and explain why A and B are treated differently.

3. **MAJOR: the ε_d parameters are estimated as a daily Euler AR(1) but simulated as a continuous OU process with an hourly step, so the simulated day–night variability is too small.**
   - Where: docs/02 Eq. 11 and 12; paper Eq. rd_sigmad_est and epsd_EM; paper Table tab:diurnal_comparison.
   - What is wrong: r_d = 0.277695 and σ_d = 0.883995 come from a regression of 1-day differences, so they are discrete-time quantities at Δt = 1 day. They are then used as continuous-time rates with Δt_h = 1/24.
   - Evidence:
     - The data imply a daily lag-1 autocorrelation of 1 − r_d = 0.722, which corresponds to a continuous rate of −ln(0.722) = 0.325 per day. The simulation gives e^(−0.278) = 0.757.
     - Stationary SD of ε_d: the simulation gives σ_d / √(2 r_d) = 1.186 °C, while the data AR(1) gives σ_d / √(1 − 0.722²) = 1.278 °C, which matches the observed SD of 1.2786.
     - This is why paper Table tab:diurnal_comparison has a simulated SD of 1.10 against an observed 1.28, a 5th percentile of 2.16 against 1.85, and a 95th percentile of 5.73 against 6.00. I reproduced these numbers exactly.
   - For A the same Euler bias exists (continuous-time r_m would be 0.118 rather than 0.111), but A is simulated with the same 1-day step, so it is consistent.
   - Suggested fix: convert to continuous-time values before the hourly simulation: r_d,c = −ln(1 − r̂_d) ≈ 0.325 and σ_d,c = σ̂_d·√(2 r_d,c / (1 − (1 − r̂_d)²)) ≈ 1.03. Alternatively, simulate ε_d with a daily step.

4. **MAJOR: the band-coverage, model-band-width and overlap numbers have no source code or output anywhere in the repo, and my independent rerun gives somewhat lower values.**
   - Where: docs/02 §5 (92.97 / 88.78 / 84.12 %, 9.372 °C, 92.78 %); paper Table tab:band_coverage (93.0 / 88.8 / 84.1 %), line 1910 (9.37 °C, 92.8 %), abstract line 126; DECISIONS A10 (1.58 °C).
   - Evidence: none of the notebooks (01 to 08, or archive) contains a percentile or 31-day rolling computation for temperature or these numbers. CLAUDE.md requires every number in docs/ to be checked against notebook outputs.
   - My reimplementation (same equations, clipping, hourly ε_d, daily means from 24 hourly values, 200 runs) over four seeds gave:

     | Quantity | Written | My rerun (4 seeds) |
     |---|---|---|
     | 95% band coverage | 92.97% | 91.9 to 92.4% |
     | 90% band coverage | 88.78% | 86.4 to 88.1% |
     | 85% band coverage | 84.12% | 82.1 to 83.5% |
     | Mean model 95% band width | 9.372 °C | 9.05 to 9.20 °C |
     | Overlap with data band | 92.78% | 91.9% |
     | Data band width | 5.089 °C | 5.089 °C (exact match, rolling quantiles with min_periods=1) |

   - All written coverage values are above all four of my seeds. The difference may come from the seed or an implementation detail, so I cannot call the written numbers wrong. They are unverifiable.
   - Suggested fix: add the ensemble/band code to notebooks/01_temperature with saved outputs and a fixed seed, then update the numbers to match.

5. **MAJOR: "consistent with the observed variability" is an in-sample result, and it hides months where the model is badly over- or under-dispersed.**
   - Where: paper line 1896 and abstract line 126; docs/02 §5; DECISIONS E10 ("93% of real days inside the 95% band").
   - What is wrong: all 9 parameters are fitted on the same 1,096 days that are used for coverage.
   - Evidence:
     - Out of sample: I refit all parameters on 2022–2023 only and simulated 200 runs. 2024 coverage drops to 86.6 / 80.9 / 76.2 % for the nominal 95 / 90 / 85 % bands. The 2022–2023 in-sample values were 91.4 / 87.4 / 81.9 %.
     - By month (seed 42 rerun, 95% band): January 67 %, March–April 82 %, May and November 100 %, July–August 99 %.
     - Near the zeros (|sin θ_m| < 0.3) coverage is 83 %; elsewhere it is 94 %.
     - The overall figure close to 95 % comes from these errors averaging out, not from a well-calibrated spread.
   - Suggested fix: report it as in-sample, add a held-out-year check, and report coverage by season or month.

6. **MAJOR: the explanation of why the model band is wider than the data band is wrong.**
   - Where: paper line 1924 ("wider … mainly because it widens markedly … around April and October"); docs/02 line 128.
   - Evidence:
     - Away from the zeros (|sin θ_m| > 0.5) my ensemble 95% band is already 8.66 °C wide, which matches the OU theory value 2·1.96·σ_m/√(2 r_m) = 8.62 °C.
     - Near the zeros it is 9.91 °C, so the bulges add only about 0.5 °C to the mean width of about 9.1 °C. The main reason is the stationary OU spread.
   - The comparison is also not like for like. The 31-day rolling band measures local within-window spread of one realisation (anomalies have about 9-day memory, so 31 days do not sample the full variance). The ensemble band measures spread across realisations.
   - Suggested fix: rewrite the explanation, or drop or recast the data-band comparison.

7. **MAJOR: the one-harmonic seasonal curve misfits the data systematically, but the paper says it reproduces the timing and that there is no systematic bias.**
   - Where: paper line 1735 ("reproduces the timing of the annual cycle … maximum in June–July"), line 1833 ("rather than a systematic bias"); docs/02 line 116.
   - Evidence:
     - The hottest month in the data is April (monthly mean 30.65 °C). The fitted curve peaks at day 187.9 (about 7 July).
     - Monthly mean residual (observed − T_det): Jan −3.23, Feb −0.89, Mar +1.74, Apr +2.90, May 0.00, Jun −1.41, Jul −1.32, Aug −1.21, Sep +0.93, Oct +2.11, Nov +1.65, Dec −1.16 °C.
     - The lag-1 autocorrelation of the residual is 0.90.
     - A 2-harmonic fit gives R² = 0.836 (RMSE 1.61 °C) against 0.649 (RMSE 2.36 °C) for one harmonic.
   - Consequences: this structured misfit goes into A_obs, so r_m and σ_m partly describe model misspecification, not only weather noise. It also explains the January under-coverage in item 5 and the cold spells.
   - The "no systematic bias" sentence relies on one seed-42 realisation (Table tab:temperature_summary).
   - Suggested fix: soften the wording, show the monthly residuals, and consider a 2-harmonic mean (with the professor's agreement, because it changes the model).

8. **MAJOR: summary statistics labelled "Model" in docs/02 come from one realisation (seed 42), and the abstract builds a general claim on them.**
   - Where: docs/02 §5 table (column "Model"); paper Table tab:temperature_summary and abstract ("reproduces the observed mean, daily maximum, daily minimum, and diurnal amplitude").
   - Evidence: I reproduced 27.46 / 31.40 / 23.49 / 3.94 / SD 4.12 exactly with seed 42. This single path's mean of the daily mean is 0.35 °C above the data. My 200-run ensemble mean is 27.12 °C.
   - Suggested fix: label the column "one simulation (seed 42)", or report ensemble means with spreads.

9. **MINOR: the paper uses the same label for two different RMSE values.**
   - Where: paper line 1735 (3.345 °C) and Table tab:temperature_fit (3.309 °C, R² 0.312), both called "single stochastic realization".
   - Evidence: I reproduced both. 3.345 is T_m + A only. 3.309 is the daily mean of the full hourly model T_m + A + B.
   - Suggested fix: say which is which.

10. **MINOR: the ε̄_m value used in the code does not match the data, despite the "exact values" claim.**
    - Where: docs/02 §3 says "exact values used in all code": ε̄_m = 4.541995. The same value is hard-coded in src/*.py, notebooks 02 to 08 and presentations/2026-12-dimo-lab-talk/index.html.
    - Evidence: recomputed from the data, (4.313183 + 4.257715 + 5.055239)/3 = **4.5420456**. The notebook prints 4.5420. I could not find any variant (τ = 365.25 or 366, day-of-year time, mean of rounded values = 4.542033) that gives 4.541995.
    - The effect is negligible (5×10⁻⁵ °C), but the table should say 4.542046, or the hard-coded value should be fixed.
    - All other parameters match to every printed digit: T_m 27.114659, φ_m 268.3952, r_m 0.111365, σ_m 1.037413, ε̄_d 3.858957, r_d 0.277695, σ_d 0.883995.

11. **MINOR: the 0.1 limit is a modelling choice, not just a numerical safeguard.**
    - Where: paper line 1443 and 1571; docs/02 §4; DECISIONS A8 and A9.
    - Evidence:
      - Regression sensitivity: r_m = 0.1084 / 0.1114 / 0.1104 / 0.1054 for thresholds 0.05 / 0.1 / 0.2 / 0.3. This is fairly robust, which is fine.
      - In the simulation, the clipped cot term reaches ω/0.1 = 0.17 per day. That exceeds r_m = 0.111, so for several days after each zero the drift is net explosive. This creates the April/October bulge (band up to 18.8 °C wide).
      - Paper line 1571 says the adjustment "affects a small number of time steps" (about 6 % of days), but its effect on the bands lasts for weeks.
    - Suggested fix: say that results depend on the 0.1 value, and show a sensitivity check.

12. **MINOR: the diurnal shape and amplitude rest on hidden assumptions.**
    - Where: paper line 1362 to 1389; DECISIONS A6 and A7.
    - What is wrong:
      - ε_d = (Tmax − Tmin)/2 assumes the day's extremes come only from B. Within-day changes of A and the noise are ignored. The noise is why the simulated mean of daily max (31.40) and min (23.49) match the data only approximately.
      - A sine B forces daily mean = midpoint. In the data the mean of the midpoint (Tmax + Tmin)/2 is 27.42 °C, while the mean of the daily mean is 27.11 °C. The 0.31 °C gap shows the real daily cycle is skewed, so the model cannot match both.
      - φ_d = 0.625 gives a minimum at 03:00, not near sunrise. This is correctly flagged as assumed.
      - T_mid is defined in the paper but never used.
    - Suggested fix: state these assumptions plainly.

13. **MINOR: the simulated ε_d can become negative.**
    - Evidence: in the seed-42 run, ε_d_sim goes below 0 in 0.10 % of hours (minimum −0.48 °C). There is no positivity constraint.
    - Suggested fix: note it, or reflect or clip ε_d at zero.

14. **MINOR: W_m and W_d are not independent in the reported single run.**
    - What is wrong: notebook Temperature_code_with_new_method.ipynb cells 10 and 12 both call np.random.seed(42). The first 1,095 hourly ε_d shocks are the same numbers as the 1,095 daily A shocks. The paper (line 512) assumes the two processes are independent.
    - Suggested fix: use one generator, or different seeds.

15. **MINOR: constant σ_m, although the residual spread changes by month.**
    - Evidence: the SD of the r_m-regression residuals by month ranges from 0.70 (Nov) to 1.37 (May). Lag-1 autocorrelation of the residuals is 0.05, which is fine.
    - Also, ε̄_m varies between years (4.26 to 5.06), and this variation is not represented by the model's randomness. The 3-year sample is small.
    - Suggested fix: mention it as a limitation.

16. **MINOR: the paper's description of the drift terms is muddled.**
    - Where: paper line 405.
    - What is wrong: it calls the first term "pull toward mean wave" and the second "mean reversion". Together, r_m(ε̄_m sin θ_m − A), they are one mean-reversion term. The third term is the rate of change of the wave itself.

17. **MINOR (rule): cot is used in a temperature equation.**
    - Where: docs/01 line 37 writes a_m = −r_m + ω_m cot θ_m. The rule (START_HERE §2.7, DECISIONS A2) says sin/cos form.
    - Suggested fix: write ω_m cos θ_m / sin θ_m. The paper already does this.

18. **MINOR (rule, outside the strict file list): the forbidden method name appears outside archive/.**
    - Where: presentations/latex/archive_summary_paper_style.tex line 89 contains "The deep the old method name method of Han, Jentzen, and E". The file is named "archive_…" but sits in presentations/latex/, not in an archive/ folder. The same file also repeats the unsupported 93.0 % and 1.58 °C numbers.
    - Suggested fix: move it into an archive/ folder, or reword it.

19. **MINOR: the old notebook is stale and unlabelled, and the notebooks cannot run from the repo as they are.**
    - What is wrong:
      - notebooks/01_temperature/Temperature_code.ipynb still contains the rejected direct dB simulation (cells 12 and 15) and the unused alternatives (monthly-mean ε̄_m = 5.617, median ε̄_d). It sits beside the current notebook with no "old" label. This conflicts with the repo rule that older versions go in archive/.
      - Both notebooks load data with google.colab files.upload of "corrected_dengue_full_data (3).xlsx", not data/dhaka_weather_dengue_2022_2024.xlsx. Their saved outputs match the repo file exactly, so the data are the same.
    - Suggested fix: archive or label the old notebook, and read the repo data path.

## Checked and correct

- Data: 1,096 rows, 1 Jan 2022 to 31 Dec 2024. No missing days, no duplicates, sorted, no NaN, and Tmin ≤ mean ≤ Tmax on every day. The 2024 leap day is handled correctly (t = 0…1095). The τ = 365 phase drift over the leap year is about 1 day, which is negligible.
- °F to °C conversion: (F − 32)·5/9 is correct in the notebooks, docs and paper.
- T_m = 27.114659; yearly amplitudes 4.3132, 4.2577, 5.0552 (mean 4.5420); φ_m = 268.3952 (pooled fit; the pooled amplitude 4.5437 is close to 4.542, and the yearly phases are 267.7, 269.2, 268.3, so the phase is stable).
- r_m = 0.111365 and σ_m = 1.037413 from 1,026 used and 69 excluded day pairs.
- ε̄_d = 3.858957 (median 3.875); r_d = 0.277695; σ_d = 0.883995.
- T_det RMSE 2.364 and R² 0.649; range 22.57 to 31.66 °C (the paper's 22.6 / 31.7) with minimum about 6 January and maximum about 7 July.
- Monthly ε_d: Dec–Apr 4.55 to 5.00, Jun–Sep 2.58 to 2.97 (matches "4.5–5" and "2.6–3").
- January minima of the daily mean: 16.17 °C (6 Jan 2023) and 14.06 °C (22 Jan 2024).
- Seed-42 reproduction: diurnal table (3.94, SD 1.10, 5th/50th/95th percentiles 2.16 / 3.97 / 5.73; data 1.28, 1.85, 3.88, 6.00), summary table (27.46 / 31.40 / 23.49 / 3.94 / 4.12), RMSE 3.345 (A only) and 3.309 / R² 0.312 (full model), A range −9.56 to 11.65.
- Data 31-day 95% band mean width 5.089 °C.
- Product rule derivation of the drift of Eq. 4 and 5 (no Itô term is needed because sin θ is deterministic). The integrating factor e^{r t}/sin θ and the solution formula are algebraically correct between zeros. The simplification with A(0) = ε̄ sin θ(0) is correct.
- φ_m = atan2(β₂, β₁)/ω mod 365 is the correct phase for β₁ sin + β₂ cos.
- φ_d = 0.625 gives the peak at 15:00 and the minimum at 03:00. On the hourly grid the peak is at hour 15, as stated.
- σ = SD(residual)·√Δt is the correct Euler–Maruyama estimator.
- Rules: no "the old method name" and no "guessed" in docs/01, docs/02, the paper or the temperature notebooks (the notebook matches were inside base64 image data). No variable named `nn` in the temperature notebooks. Paper temperature equations use cos/sin form.

## Summary

All 9 parameters in docs/02 and the paper can be reproduced exactly from the data file, except one: ε̄_m is written as 4.541995 but the data give 4.5420456 (negligible effect). All single-run numbers (seed 42) and the data-band width also reproduce. The main problems are in the math and the method, not the arithmetic.

- The A and B SDEs have a cot singularity, so the "analytical solution" and the claim E[T] = T_det only hold up to the first zero of sin θ (about 7 April 2022 for A, less than one day for B). The clipped simulation is a different model, whose behaviour depends on the 0.1 limit.
- B is simulated with noise on its amplitude (effectively σ_d sin θ_d dW), not with Eq. final_B, which makes the stated variance formula wrong for the simulated model.
- r_d and σ_d are daily discrete-time estimates used as continuous hourly rates, which makes the simulated day–night spread too small (SD 1.10 against 1.28).
- The band-coverage, model-band-width and overlap numbers (92.97 / 88.78 / 84.12 %, 9.372 °C, 92.78 %) have no code in the repo. My rerun gives slightly lower values (about 92.2 / 87.5 / 83 %, about 9.1 °C).
- Coverage is in-sample: refit on 2022–2023 and tested on 2024, it drops to 86.6 / 80.9 / 76.2 %. By month it ranges from 67 % (January) to 100 %.
- The paper's explanation for the wide model band (April/October bulges) is wrong: the stationary OU spread (about 8.6 °C) is the main reason.
- The one-harmonic seasonal curve misses the April peak and January cold (monthly residuals from −3.2 to +2.9 °C), against the paper's "reproduces the timing" and "no systematic bias".
- Smaller items: wording and consistency issues, a cot in docs/01, a "deep the old method name" mention outside archive/, and an unlabelled old notebook.

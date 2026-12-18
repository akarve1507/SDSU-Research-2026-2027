# Check 107: Section 5.4 equations (verifier, DECISIONS H3/H5)

Date: 2026-12-18. File checked: `document/proposal.md` §5.4 (lines 179–270) and `document/COMP797_Proposal_Karve.pdf` (22 pages; identical to `proposal.pdf`; §5.4 is on pages 8–11, printed numbers). Compared with `document/archive/v8_before_final_2026-12-17/proposal_before_sec5_4_slide_match.md`.

## Verdict

**MUST-FIX: none.** Every equation in §5.4 is mathematically correct and matches the code that produced the results. All equation numbers and cross-references in the whole document are correct after the renumbering. All of Table 2, Table 3, 93.2% and SD 0.34 match the saved outputs. The equations render correctly in the PDF.

## 1. Mathematics, equation by equation

| Eq. | Verdict |
|---|---|
| (2) | Correct. T = T_m + A + B; θ_m = ω_m(t+φ_m), ω_m = 2π/365; θ_d = 2π(t+φ_d). Same as the code (`OMEGA = 2*np.pi/365.0`, `sin(2*pi*(t+phi_d))`). |
| (3) | Correct. Re-derived: dA = sinθ_m dε_m + ε_m ω_m cosθ_m dt = [r_m ε̄_m sinθ_m − r_m A + ω_m A cosθ_m/sinθ_m] dt after ε_m = A/sinθ_m; then + σ_m dW_m. |
| (4) | Correct. OU equation for ε_d, B = ε_d sinθ_d; matches `hourly_step` / `fit_day_night`. |
| (5) | Correct. Euler step of Eq. (3) with Δt = 1 gives A_{i+1} − A_i − ω_m A_i cosθ_m(t_i)/sinθ_m(t_i) = r_m(ε̄_m sinθ_m(t_i) − A_i) + σ_m ξ_i, i.e. Y_i = r_m X_i + σ_m ξ_i. r_m = ΣXY/ΣX² is least squares through the origin; σ_m = SD of residuals (σ_m√Δt with Δt = 1). |
| (6) | Correct (standard Euler–Maruyama). |
| Smooth-profile sentence | Correct. With σ = 0 and A = ε̄_m sinθ_m: drift = r_m ε̄_m sinθ_m − r_m ε̄_m sinθ_m + ω_m ε̄_m cosθ_m = ω_m ε̄_m cosθ_m = d(ε̄_m sinθ_m)/dt, so it is an exact solution; ε_d = ε̄_d is the fixed point of Eq. (4) without noise. (With the 0.1 bound used in simulation it is only approximate within a few days of each zero of sinθ_m; the sentence speaks of the model equations, so no change needed.) |
| "drift becomes very large near early April and early October" | Correct: sinθ_m = 0 at t + 268.4 = 182.5k, i.e. t ≈ 96.6 (7 April) and t ≈ 279.1 (6 October). |

Eqs. (7)–(10) (§5.5, outside §5.4) were also re-checked: (8) is the correct Itô moment equations for a linear SDE; a(t) = ω_m cosθ_m/sinθ_m − r_m, b(t) = r_m ε̄_m sinθ_m match Eq. (3); a = −r_d, b = r_d ε̄_d match Eq. (4).

## 2. Equations against the code

Code read: `research_steps/plugins/temperature/one_wave.py` (`fit_one_wave`, `simulate_daily_mean`), `research_steps/plugins/temperature/base.py` (`fit_day_night`, `hourly_step`), `research_steps/S03_temperature_check/step_code.py`, `presentations/2026-12-17-proposal/build/build_opening.py` lines 74–88, `research_steps/config/tracks.yaml` (one_wave: `sin_limit: 0.1`, `temperature_dt_days: 1`, `warmup_days: 365`, `phi_d: 0.625`).

- T_m = mean of daily means: yes. Yearly sine fits (with intercept, sin + cos, period 365) → amplitude; ε̄_m = mean of 3 yearly amplitudes; φ_m from the all-years fit: yes.
- A_i = T_i − T_m (daily mean): yes. Y_i and X_i exactly as Eq. (5), cos/sin at t_i: yes. r_m = (X·Y)/(X·X), σ_m = std(Y − r_m X, ddof=1): yes.
- Day–night: ε_{d,i} = (Tmax − Tmin)/2, ε̄_d = mean, Y = ε_{i+1} − ε_i, X = ε̄_d − ε_i, same through-origin regression: yes ("same type of regression" is accurate).
- Daily mean simulation: Euler–Maruyama, Δt = 1 day, 365-day warm-up, start A = ε̄_m sinθ_m at t = −365: yes. 2.5/97.5 percentiles of 200 runs, 20 seeds: yes.
- Hourly ε_d (Table 3, Figure 4): Euler–Maruyama with Δt = 1/24, √Δt noise, start at ε̄_d: yes. Hourly T = (daily mean interpolated between day centres) + ε_d sinθ_d. Consistent with the text; the text does not claim a warm-up for ε_d.

Differences found (both MINOR wording, no effect on numbers):
- M1. "In the drift of Eq. (3), |sin θ_m| was bounded below by 0.1": the code bounds only the sinθ_m in the denominator (`ss`); the term r_m ε̄_m sinθ_m uses the unbounded sine. Optional precise wording: "the sin θ_m in the denominator of Eq. (3) was kept at 0.1 or more in absolute value".
- M2. Exclusion: the code keeps pairs with |sinθ_m| > 0.1, i.e. it leaves out |sinθ_m| ≤ 0.1; the text says < 0.1. Measure-zero difference; no change needed.

## 3. Equation numbers and references (whole document)

Tags (1)–(10) are in order. References: "Eq. (3)" at lines 204, 208, 247, 296, 361 → Eq. (3) seasonal SDE ✔; "Eq. (6)" at 280, 317 → Euler–Maruyama ✔; "Eq. (8)" at 296, 368 → moment equations ✔; "Eq. (4)" at 296 → ε_d equation ✔; "Eq. (2)" and "Eq. (1)" at 300 → temperature decomposition and θ(T) ✔; "equations (3)–(4) and (10)" at 317 ✔. Section references (1.2, 2.1, 5.4, 5.4.1) correct. No reference to the removed closed-form solution or the old §5.4.1 "narrows/widens" argument remains.

- M3 (outside §5.4, optional). Line 361: "results for about a month after early April and early October will be interpreted with care" — the "about a month" figure was supported by the removed 0.6 °C note. It is still consistent with Figure 3 (the band is wide for about 3–5 weeks after each zero), so it can stay.

## 4. Numbers

Table 2 vs `figures/S02_temperature_fit/one_wave/results.json` (params_all_years): T_m 27.1147→27.11, ε̄_m 4.5420→4.54, φ_m 268.395→268.4, r_m 0.11136→0.111, σ_m 1.0374→1.04, ε̄_d 3.8590→3.86, r_d 0.27770→0.278, σ_d 0.88399→0.884, φ_d 0.625; yearly amplitudes 4.313/4.258/5.055 → 4.31/4.26/5.06; pairs 1,026 of 1,095. All ✔.
93.2% and SD 0.34: `figures/S03_temperature_check/one_wave/results.json` 93.16 and 0.34 ✔. Table 3 (27.11/27.09, 31.28/31.01, 23.56/23.15, 3.86/3.93): asserted in `build_opening.py` lines 87–88 ✔.

## 5. Text against slides 14–18

Model (2)–(4) matches slide 14 (03k1) equations and notes; the fitting text matches slide 15 (03k2); "one possible weather history … same seasonal pattern, different day-to-day swings" matches slide 16 (03k3); band text, 93.2%/0.34, "wide, bulges near early April and early October" matches slide 17 (03l); Figure 4/Table 3 text and "reproduces both the seasons and the daily temperature range" match slide 18 (03m1). Beyond the slides, §5.4 adds only the equations used (Eq. 5 regression, Eq. 6 method), the derivation sentence, the smooth-profile sentence (needed by §5.5.3 item 1, "smooth temperature profile of Section 5.4.1") and the bounded-drift sentence (slide 17 notes). Nothing else extra.

- M4 (optional). "bulges near early April and early October": a rerun (seed 1, 200 runs) gives a 95% band about 6 °C wide just before each zero and 14–17 °C wide 1–3 weeks after; median width about 8.8 °C. "near" is acceptable and matches slide 17; "just after" would be more exact.

## 6. Rendering

Pages 8–11 (printed) rendered at 100 dpi: Eqs. (2)–(6) display correctly (fractions, bars, subscripts, √Δt, 𝒩(0,1)); Table 2 units °C/√day render; no overflow or broken symbols. PDF text matches the current `proposal.md` (new sentences present). No "BSDE" and no "guess" in `proposal.md`.

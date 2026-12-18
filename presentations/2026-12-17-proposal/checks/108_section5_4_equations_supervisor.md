# Check 108: Section 5.4 equations (supervisor, DECISIONS H3)

Date: 2026-12-18. Reviewed: check 107 (verifier), `document/proposal.md` §5.4 after the M1 fix, `research_steps/plugins/temperature/one_wave.py`, `research_steps/plugins/temperature/base.py` (`fit`), `research_steps/S02_temperature_fit/step_code.py`, `research_steps/config/tracks.yaml`, `document/COMP797_Proposal_Karve.pdf`.

## Verdict: APPROVED

## 1. Independent re-derivation

- Eq. (3): A = ε_m sinθ_m, dθ_m = ω_m dt, so dA = sinθ_m dε_m + ε_m ω_m cosθ_m dt = [r_m ε̄_m sinθ_m − r_m ε_m sinθ_m + ω_m ε_m cosθ_m] dt. With ε_m = A/sinθ_m: [r_m ε̄_m sinθ_m − r_m A + ω_m A cosθ_m/sinθ_m] dt; plus additive σ_m dW_m (the text says "adding a random forcing", so additive noise is a stated modeling choice). Matches Eq. (3).
- Eq. (5): Euler step of Eq. (3) with Δt = 1 day: A_{i+1} − A_i = r_m ε̄_m sinθ_m(t_i) − r_m A_i + ω_m A_i cosθ_m(t_i)/sinθ_m(t_i) + σ_m ξ_i. Moving the known cos/sin term left gives Y_i = r_m X_i + σ_m ξ_i with Y_i, X_i exactly as written. Least squares through the origin gives r_m = ΣX_iY_i/ΣX_i²; residual SD estimates σ_m (Δt = 1). Correct.
- Smooth profile: with σ = 0 and A = ε̄_m sinθ_m the drift equals ω_m ε̄_m cosθ_m = d(ε̄_m sinθ_m)/dt; ε_d = ε̄_d is the fixed point of Eq. (4). Correct.

## 2. Code

- Fit (`fit_one_wave`, lines 35–39): A = T − T_m with T = `daily['T_mean']` (daily mean) and T_m = its mean; Y and Xr exactly as Eq. (5); pairs with |sinθ_m| ≤ 0.1 excluded, sine not clipped in the fit; r_m = Xr·Y/Xr·Xr, σ_m = std(…, ddof=1). Confirmed.
- Simulation: only the denominator sine (`ss`) is clipped to |sinθ_m| ≥ 0.1; the term r_m ε̄_m sinθ_m uses the unclipped `s` (daily step lines 55–56, hourly lines 70–71, torch lines 80–81; moment drift line 90 likewise). `sin_limit: 0.1` in `tracks.yaml`. The M1 wording "In the denominator of Eq. (3), |sin θ_m| was kept at 0.1 or more" is therefore exact. M1 fixed.

## 3. Verifier's minor items

- M1: fixed correctly (proposal.md and PDF).
- M2 (< vs ≤): agreed, no practical difference; no change.
- M3 ("about a month", §6): agreed, consistent with Figure 3; no change.
- M4 ("bulges near"): agreed, matches slide 17 wording; no change.

## 4. Equation numbers and references

Tags (1)–(10) appear in order (lines 120, 187, 194, 201, 215, 244, 286, 293, 304, 314). References: Eq. (3) at 204, 208, 247, 296, 361; Eq. (6) at 280; Eq. (8) at 296, 368; Eq. (4) at 296; "equations (3)–(4) and (10)" at 317. All point to the right equations.

## 5. PDF

`COMP797_Proposal_Karve.pdf` and `proposal.pdf` are byte-identical, 22 pages. §5.4 is on PDF pages 12–15 (printed 8–11), rendered and inspected: Eqs. (2)–(6) display correctly (fractions, bars, subscripts, √Δt, 𝒩(0,1), aligned Eq. (5) with one tag), Tables 2–3 and Figures 3–4 intact, no overflow. The PDF contains the new M1 sentence.

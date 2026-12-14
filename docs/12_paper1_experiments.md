# 12. Paper 1 experiments: what controls the effect of temperature randomness on mosquitoes

Notebook: `notebooks/08_paper1_experiments/Paper1_experiments.ipynb`. Results: `figures/paper1_experiments/` (two tables, one figure). Model: `src/mosquito_combined_model.py`, 200 runs per setting. **Random** = stochastic temperature + stochastic mosquito events; **smooth** = deterministic, same parameters. Reported: change in mean adult females (all days 2022–2024), random vs smooth, with a 95% confidence interval over the 200 runs.

## 1. Noise levels (one at a time, the other at its fitted value)

| Factor | σm (seasonal noise) | σd (day–night noise) |
|---|---|---|
| × 0 | −0.65% (−0.71 to −0.58) | −6.33% (−6.64 to −6.02) |
| × 0.5 | −2.34% (−2.49 to −2.18) | −6.54% (−6.85 to −6.23) |
| × 1 (fitted) | −7.15% (−7.46 to −6.83) | −7.15% (−7.46 to −6.83) |
| × 1.5 | −14.34% (−14.81 to −13.87) | −8.13% (−8.45 to −7.82) |
| × 2 | −22.76% (−23.36 to −22.17) | −9.49% (−9.81 to −9.17) |

## 2. Wave sizes (one at a time)

| Factor | ε̄m (seasonal wave size) | ε̄d (day–night wave size) |
|---|---|---|
| × 0.5 | −7.44% | −7.05% |
| × 0.75 | −7.30% | −7.08% |
| × 1 (fitted) | −7.15% | −7.15% |
| × 1.25 | −7.00% | −7.27% |
| × 1.5 | −6.89% | −7.45% |

## 3. Carrying capacity and step size

| Test | Setting | Smooth mean adults | Random mean adults | Change |
|---|---|---|---|---|
| Carrying capacity | C = 10,000 | 35,258 | 32,738 | −7.15% |
| Carrying capacity | C = 20,000 | 70,516 | 65,477 | −7.14% |
| Carrying capacity | C = 50,000 | 176,289 | 163,695 | −7.14% |
| Step size | 1 hour | 35,258 | 32,738 | −7.15% |
| Step size | 30 minutes | 35,258 | 32,768 | −7.06% |

## 4. What this means (simple words)

- **The seasonal noise σm controls the effect.** With no seasonal noise the drop is only 0.65%; at the fitted value 7.15%; at twice the fitted value 22.76%. The drop grows faster than the noise (roughly with its square), as expected when nonlinear rates average over random temperatures.
- **The day–night noise σd matters much less** (−6.33% without it, −9.49% at twice its value).
- **The wave sizes barely matter** (−6.89% to −7.45% over a ±50% change). So the drop comes from the randomness, not from how big the seasonal or day–night waves are.
- **C only scales the numbers.** Doubling or quintupling C doubles or quintuples the mosquito numbers but leaves the percentage drop unchanged (−7.14% to −7.15%), because the equations depend on A/C. So the professor's "10,000 or more" does not change our conclusion.
- **The step size does not matter**: 30-minute steps give −7.06%, inside the 1-hour confidence interval.
- The fitted-value run reproduces docs/04 exactly (smooth 35,258; random 32,738).
- Step box S06 now makes these tables for both tracks from code (DECISIONS P22); it uses the full S02 values, so three numbers here differ in the last digit (σ_m × 2: −22.76 → −22.77; C = 20,000 smooth 70,516 → 70,515; C = 50,000 smooth 176,289 → 176,288).

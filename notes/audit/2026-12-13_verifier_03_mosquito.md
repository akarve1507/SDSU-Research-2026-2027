# Audit 03: temperature-driven stochastic mosquito model and its experiments

Auditor: independent verifier, 2026-12-13. Nothing in the repo was edited. Small test scripts are in /tmp/audit/work (t1–t5.py). They use the model code from src/mosquito_combined_model.py, cells M1–M2, unchanged, with n_runs ≤ 20.

## Problems found

1. **MAJOR: the "random vs smooth" comparison is not fully fair. The random temperature is noisier than the real Dhaka temperature in most months, so the 7% drop is probably overstated.**
   - Where: docs/04 §4 "Finding", docs/12 §4, research_steps/04 topic.md, and the E12 slide claim in DECISIONS.
   - What is wrong: σm was fitted from the residuals around the smooth seasonal sine. Those residuals include the systematic misfit of the sine (monthly mean deviations of the data from the smooth curve are −3.2 °C in Jan, +2.9 °C in Apr, +2.1 °C in Oct). The model treats all of this as random noise. In most months the model's day-to-day spread around the smooth curve is clearly larger than the real spread.
   - Evidence (t5.py): standard deviation of daily mean temperature minus the smooth profile, per month. Data (2022–2024 pooled, °F converted to °C) vs model (20 runs):

     | Month | Data SD (°C) | Model SD (°C) |
     |---|---|---|
     | Apr | 1.65 | 3.75 |
     | May | 1.75 | 2.58 |
     | Jun | 1.63 | 2.36 |
     | Jul | 1.17 | 2.16 |
     | Oct | 1.22 | 2.96 |
     | Nov | 1.14 | 2.65 |
     | Dec | 1.63 | 2.28 |

     The overall SDs only agree (data 2.36, model 2.43) because the data's figure includes the seasonal misfit. docs/12 shows that the drop grows faster than linearly in σm (σm × 0.5 gives −2.34%), so a too-large effective noise inflates the drop.
   - The spread is largest in April and October. Those are the zeros of sin θm, where the drift term ω_m A cos θm / sin θm amplifies deviations. The paper itself calls this a weakness ("the stochastic band … widens markedly for several weeks around April and October"). The mosquito drop is also large right after these months (model monthly drop: May −10.3%, Nov −8.7%, Dec −8.9%; t2.py).
   - Suggested fix: state this limitation. Rerun the comparison with a temperature process whose random part matches the data's spread month by month, for example an OU anomaly fitted to the residuals after removing the monthly mean misfit, or the data's own anomalies. Report the drop as depending on the temperature-noise model, not as a fixed "7%".

2. **MAJOR: the numerical scheme alone moves the result a little; part of the "effect of randomness" is an artefact.**
   - Where: src/mosquito_combined_model.py, temperature step (s_safe clipping of sin θm at ±0.1).
   - Evidence (t2.py): with σm = σd = 0, the "stochastic temperature" path should equal the smooth temperature exactly. It does not. Daily mean temperature differs by up to 0.53 °C near the zeros of sin θm, and mean adults change by +0.19%.
   - So at σ = 0 the random and smooth curves already differ. The σm × 0 sweep row (−0.65%) therefore mixes σd noise with this clipping artefact.
   - Suggested fix: disclose it. Better, simulate ε_m (not A) and set A = ε_m sin θm, as is already done for the day–night part (decision A10). That removes the 1/sin θm drift.

3. **MAJOR: the "three more seeds" claim has no saved output.**
   - Where: docs/04 noise-split section ("Checked with three more seeds (21, 22, 23): −7.21%, −7.43%, −7.07%; +0.011%, −0.028%, −0.006%") and research_steps/01 topic.md ("Same answer with 3 other seeds (−7.07% to −7.43%)").
   - Evidence: notebooks/06_noise_split only runs seeds 1, 2 and 3. No notebook, script or CSV in the repo uses seeds 21–23 (grep found none).
   - This breaks the rule "check every number in docs against notebook outputs".
   - Suggested fix: add a cell that runs these seeds and saves the output, or remove the numbers.

4. **MAJOR (overstated precision): "temperature randomness explains 99.9% of the drop."**
   - Where: docs/04 noise split; research_steps/01 topic.md.
   - Evidence: 99.9% = (−7.07%)/(−7.08%). The two numbers come from different seeds (case 2 seed 1, case 4 seed 3). The temperature paths also differ completely, because when mosquito noise is on, the code draws the 4 mosquito normals before the temperature normals each step.
   - The Monte Carlo uncertainty of each % change is about ±0.3 points (95% CI half-width in docs/12). The repo's own extra seeds range from −7.07% to −7.43%. So the share is "about 100%, within Monte Carlo error", roughly ±5 points, not 99.9%.
   - Suggested fix: say "essentially all (within simulation error)". Or use common random numbers: separate RNG streams for temperature and mosquito noise, so that cases 2 and 4 share the same temperature paths.

5. **MAJOR (misleading wording): "The wave sizes barely matter … So the drop comes from the randomness, not from how big the seasonal or day–night waves are."**
   - Where: docs/12 §4; research_steps/04 topic.md ("Wave sizes barely matter").
   - Evidence: figures/paper1_experiments/sweeps_noise_and_waves.csv. The *smooth* mean adults change strongly with wave size: ε̄m × 0.5 gives 38,606, × 1.5 gives 30,557 (−21%); ε̄d × 0.5 gives 37,588, × 1.5 gives 31,748. Only the *percentage drop caused by randomness* is insensitive.
   - Suggested fix: say "the wave sizes change the mosquito numbers a lot, but they barely change the percentage drop caused by randomness".

6. **MINOR/MAJOR: "C only scales the numbers … because the equations depend on A/C" is exact only for the deterministic model.**
   - Where: docs/12 §4; topic 04.
   - What is wrong: the deterministic system is invariant under (A, M, C) → (cA, cM, cC), so that statement is exact (smooth 35,257.79 × 2 = 70,515.58, matching the CSV). The noise terms √λ_i scale like √C, not C, so relative demographic noise shrinks like 1/√C.
   - Evidence (t4.py, mosquito noise only, 10 runs): relative run-to-run SD of M is 0.46% at C = 10,000, 1.46% at C = 1,000 and 4.63% at C = 100 (a factor √10 each step). The random means in the CSV are also not exact multiples (65,477.33/2 = 32,738.67 vs 32,738.21; 163,695.34/5 = 32,739.07).
   - The conclusion (the % drop is unchanged) holds because demographic noise is negligible here.
   - Suggested fix: say "the deterministic equations are unchanged when A, M and C are scaled together; the random mosquito-event terms grow only like √C, so they become relatively smaller, which is already negligible".

7. **MINOR: two different "both random" numbers with no explanation.**
   - docs/04 §4 gives 32,738 (seed 1). The docs/04 noise-split table (case 4) gives 32,762 (seed 3).
   - notebooks/06_noise_split cell 0 says case 4 is "the 200-run result in docs/04", but it uses seed=3, not seed=1, so it is not.
   - Suggested fix: use seed 1 for case 4, or state the seed.

8. **MINOR: the "cold days hurt more than warm days help" explanation is only partly right.**
   - Where: docs/04 §4 Finding.
   - Evidence (t1.py, t2.py):
     - The quasi-equilibrium adult number M*(T) = θA*/μ_m, with A* = C(1 − (θ+μ_a)μ_m/(kδθ)), peaks at about 27–28 °C (43,488 at 28 °C) and falls on both sides. So near Dhaka's mean, warm swings also lower mosquitoes (34 °C: 29,490).
     - Below about 22 °C, M*(T) is convex, so random swings there would raise the average.
     - A whole-year shift of the smooth temperature gives −1 °C → −2.48%, +1 °C → +0.60%, −2 °C → −6.75%, +2 °C → −0.69%. So "cold costs more than warm gains" is true on average over the year.
     - In the hot months (May, Jun) the drop is large (−10.3%, −8.1%), and there it comes from swings in both directions.
   - Suggested fix: say "the mosquito response to temperature is curved and peaks near 27–28 °C, so random swings lower the average; overall, cooler swings cost more than warmer swings gain".

9. **MINOR: "drop grows … roughly with its square".**
   - Where: docs/12 §4.
   - Evidence: −0.65, −2.34, −7.15, −14.34, −22.76% at σm × 0, 0.5, 1, 1.5, 2. After removing the σm = 0 value, the ratios to × 1 are 0.26, 1, 2.11 and 3.40, while a square law gives 0.25, 1, 2.25 and 4. So it is roughly quadratic up to the fitted value and grows more slowly above it.
   - Suggested fix: "roughly quadratic for small noise, a bit slower for large noise".

10. **MINOR: timing wording in docs/04 §4.**
    - "Adults: lowest in January": the deterministic minimum is on 2 Feb every year (30,468; t3.py), and the February monthly mean (30,908) is below January's (31,107).
    - "dip in Jul–Aug (hottest, ~31–32 °C)": smooth monthly means are Jun 31.3, Jul 31.55 and Aug 30.6 °C, so the hottest months are Jun–Jul.
    - "Stochastic runs drop to about 22,000–25,000 in some winters (e.g. Jan 2024)": the 2.5% band edge reaches about 21,000–22,000 every Jan–Feb (figure 04). Single runs go lower (down to about 12,000–18,000 in a 20-run test). Because the random temperature is not tied to the observed weather, no particular year such as "Jan 2024" is special.
    - Suggested fix: make the wording precise, and drop "e.g. Jan 2024" or explain it.

11. **MINOR: the paper's numerical-methods section does not match the code used for the mosquito runs.**
    - Paper §6 ("Simulation of the temperature process") says the seasonal A is integrated with Δt = 1 day and linearly interpolated to hours. The coupled code integrates A_temp hourly (dt = 1/24) with σm√dt.
    - The paper also does not give the mosquito Δt (1 hour), the initial values (A = M = C/2), the warm-up year, the value of C (10,000), or the clipping of A and M at 0. Only [1 − A/C]_+ is disclosed.
    - Clipping is harmless here: the minimum M in a 20-run test was about 11,600 and A never exceeded C. It is disclosed in DECISIONS D5 but not in the paper.
    - Suggested fix: add these settings to "Simulation of mosquito dynamics" and fix the time-step description.

12. **MINOR: naming and labels.**
    - The paper and docs call the δ(T) half-saturation parameter b_δ; Vaidya–Wang call it δ_h. The value 22.55 is correct.
    - The code comment says "Vaidya and Wang, Table in Section 4", but it is Vaidya–Wang Table 2.1. (Section 4 is our paper.)
    - Vaidya–Wang give no units for the rate parameters. The docs' "/day" units are a reasonable reading but are not stated in the source.
    - Suggested fix: optionally note "δ_h in [VW]" and fix the comment.

13. **MINOR (modelling choice, worth one sentence): the logistic recruitment kδ(1 − A/C)M is treated as one "birth" event.**
    - In Allen's event approach, the logistic factor could also be split into births kδM and density-dependent losses kδMA/C. That gives a larger variance λ_birth + λ_loss instead of their difference.
    - The current choice is valid and the effect is negligible at these population sizes.
    - Suggested fix: mention it as a modelling choice.

## Checked and correct

- **A and M equations:** match Vaidya–Wang eq. (2.1)/(3.5) with N_M = M_s: dA/dt = kδ(1 − A/C)N_M − (θ + μ_a)A and dM/dt = θA − μ_m M. The carrying-capacity form kδ(T)(1 − A/C)M matches the source.
- **δ(T):** ε_δ + δ_m(T − a_δ)^N_δ/(δ_h^N_δ + (T − a_δ)^N_δ) for T ≥ a_δ, and ε_δ below.
- **θ(T):** ε_θ + a0θ T(T − a1θ)√(a2θ − T) on [a1θ, a2θ], and ε_θ outside.
- **μ_a and μ_m:** the 4th- and 2nd-degree polynomials.
- **Parameter values:** all match Table 2.1 in code, docs/04 and the paper (k 0.5; 9.531, 22.55, 7.084, 0, 1e-6; 2.914, −0.4986, 0.03099, −0.0008236, 7.975e-6; 8.044e-5, 11.386, 40.1461, 1e-6; 0.1901, −0.0134, 2.739e-4). Temperature is in °C and time in days, consistent with the source figure axes.
- **Rate table (docs/04 §2):** every entry reproduced exactly. The μ_m minimum is at 24.5 °C.
- **Diffusion approximation:** matches Allen (2017) dX = f dt + G dW with columns ν_i√λ_i. The signs are correct, the maturation W2 is shared with opposite signs in A and M, and the covariance matrix in the paper is correct.
- **Hourly temperature:** T = T_m + A + ε_d sin θ_d with θ_d = 2π(t + 0.625), so the peak is at 15:00. Units are consistent: λ in individuals/day and dt in days.
- **Indexing and averaging:** t = 0 is 1 Jan 2022, with a 365-day warm-up (8,760 steps, divisible by 24). Daily T is the mean of 24 hourly values. A and M are end-of-day values.
- **Warm-up:** sufficient. The deterministic minimum is the same in 2022, 2023 and 2024 (30,467.9).
- **docs/04 §4 table:** 9,851 / 9,822 / 9,867 / 9,837 and 35,258 / 30,468 / 38,685 / 32,738 match the notebook-03 output.
- **Noise-split table:** matches the notebook-06 output and the CSV.
- **docs/12 tables and topic sheet 04:** every number in all three docs/12 tables and in topic sheet 04 matches the notebook-08 outputs and CSVs.
- **The 95% CIs in docs/12:** computed correctly for each setting (SE of the per-run % change against a fixed deterministic baseline, 200 independent runs). Settings share seed 1, which is common random numbers. That is fine, but the separate CIs overstate the uncertainty of differences between settings. The 30-minute run uses a different number of draws, so the "inside the CI" comparison is acceptable.
- **notebooks 03/06/08:** use code identical to src cells M1–M2.
- **Rules:** no "the old method name", no "guess…" and no `nn` variable in any audited file (figures checked too).

## Summary

The mosquito model is transcribed correctly from Vaidya–Wang. All four rate formulas and every coefficient match Table 2.1 exactly, and the carrying-capacity term is right. The Allen-style diffusion approximation is correct, including the shared maturation noise. Every number in docs/04, docs/12 and the two topic sheets matches the saved notebook outputs and CSVs, except the "three more seeds" values, which have no saved output.

The main problems are in interpretation, not transcription:

1. The headline "random temperature lowers adults by about 7%" compares against a temperature process whose day-to-day spread is 1.3–2.3 times the real Dhaka spread in April–December. Its fitted σm absorbs the misfit of the seasonal sine, and the noise is amplified near the zeros of sin θm. Since the drop grows faster than linearly in σm, the 7% is probably overstated.
2. The sin θm clipping alone shifts the result by about 0.2% even with zero noise.
3. "99.9%" claims far more precision than the Monte Carlo error allows.
4. "Wave sizes barely matter" and "C only scales the numbers because of A/C" need careful rewording.
5. "Cold days hurt more than warm days help" is only true on average over the year: the response peaks near 27–28 °C, so warm swings also hurt in summer.

No CRITICAL (equation or code) errors were found.

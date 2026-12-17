# 83 Formal proposal verifier (proposal.md / proposal.pdf, formal rewrite)

Scope: what is new or changed compared with `document/archive/v7_before_formal_v2/proposal.md`. Numbers carried over unchanged were checked in report 81 and not re-checked here, except that Eq. (1) was recomputed.
Method: line-by-line diff; hand derivation of Eqs. (3), (5), (9) and of the variance; numeric check of Eq. (1); Crossref lookup of the four new DOIs; Sharmin et al. (2015) abstract (PMC4498835); `notes/proposal/literature_review.md`; `docs/01`, `docs/04`, `docs/11`, `data/README.md`; professor review `notes/meetings/2026-12-16_professor_deck_review.md`; all 18 PDF pages rendered at 70 dpi, plus Figure 3 at 200 dpi.

## Summary

- Must-fix: 1 (the variance statement and how it explains the band widening, Section 5.4.1).
- Should-fix: 5.
- Minor: 9.
- Correct: the derivation of Eq. (3), the closed form Eq. (5) (same as docs/01 Eq. 6, and checked by differentiating), the mean result, Eq. (7), Eq. (9) with a(t) and b(t), Jensen, the Allen/Gillespie wording, the shared dW_2, the °F to °C conversion, all new references, the new literature claims, a two-way match of citations and reference entries (26 entries, all cited), all cross-references, and every item from the professor's review. No banned words ("BSDE", "guessed", "combine/combined", "admissions", the limited-time risk).

## 1. Mathematics

### Checked and correct
- **Eq. (3).** Product rule: dA = sinθ_m dε_m + ε_m ω_m cosθ_m dt = [r_m ε̄_m sinθ_m − r_m ε_m sinθ_m + ω_m ε_m cosθ_m] dt. Substituting ε_m = A/sinθ_m gives r_m ε̄_m sinθ_m − r_m A + ω_m A cosθ_m/sinθ_m. This is exactly the drift shown. sinθ_m is deterministic, so Itô adds no correction term.
- **Eq. (5).** Put u = A/sinθ_m. Then du = r_m(ε̄_m − u)dt + (σ_m/sinθ_m)dW_m (the cot terms cancel). This is an OU process with time-varying noise, and its solution multiplied by sinθ_m(t) gives Eq. (5) term by term. It is identical to docs/01 Eq. 6, including the "valid between zeros" qualifier.
- **Mean.** m = ε̄_m sinθ_m solves dm/dt = (ω_m cotθ_m − r_m)m + r_m ε̄_m sinθ_m exactly: both sides equal ε̄_m ω_m cosθ_m. The homogeneous part c·sinθ_m·e^{−r_m t} decays, so E[A] → ε̄_m sinθ_m and E[T] = T_m + ε̄_m sinθ_m + ε̄_d sinθ_d. Correct for the exact SDE, globally, not just between zeros.
- **Itô isometry formula.** σ_m² sin²θ_m(t) ∫ e^{−2r_m(t−s)} sin^{−2}θ_m(s) ds is the correct variance for deterministic A(0), but only while [0, t] contains no zero of sinθ_m (see the must-fix below).
- **Eq. (7)** (Euler–Maruyama) is correct.
- **Eq. (9)** is correct for a linear SDE with additive noise. a(t) = ω_m cotθ_m − r_m and b(t) = r_m ε̄_m sinθ_m for Eq. (3), and a = −r_d, b = r_d ε̄_d for Eq. (4), are correct and agree with docs/01 line 37 and docs/11 lines 15–16. (Note: docs/11 uses the letter b(t) for (2π/τ_m)cotθ_m, so the letters differ from the proposal. Inside the proposal the notation is consistent. See minor item M9.)
- **Jensen.** "in general E[f(T)] ≠ f(E[T]) … definite sign whenever f is convex or concave" is correct.
- **Eq. (1) numbers** recomputed: θ(27.11) = 0.1238, θ(20.11) = 0.0632, θ(34.11) = 0.1532, average 0.1082, 12.6% lower ("about 13%"). Correct.
- **Zeros of sinθ_m:** t = 96.6 (7 April) and 279.1 (6 October). "Early April and early October" is correct.
- **Allen/Gillespie.** "Each event contributes a noise term whose variance equals its rate" and "independent Wiener process … square root of its rate" are correct chemical Langevin / diffusion approximation statements. The development event sharing dW_2 with opposite signs in Eq. (11) matches docs/04 line 30.
- **°F → °C:** data/README.md line 5 confirms the values are in °F and converted in the code.

### Problems

**MUST-FIX 1 — Section 5.4.1, last paragraph (PDF p. 7).**
Text: "Second, by the Itô isometry the variance of A is σ_m² sin²θ_m(t) ∫_0^t e^{−2r_m(t−s)} sin^{−2}θ_m(s) ds. The integrand is singular where sinθ_m vanishes, near early April and early October, which explains the widening of the model's band in those periods."
Why this is wrong:
- t = 0 (1 January 2022) lies between the zeros at t = −85.9 and t = 96.6. So the formula with lower limit 0 holds only for t < 96.6 days. For any later t the integral runs over a zero, where sin^{−2} cannot be integrated, so the formula gives an infinite variance.
- The singular integrand does not "widen" the band. In the exact model the variance tends to 0 as t approaches a zero from the left (v ≈ σ_m²(t₀ − t), because the drift pins A to 0) and is infinite just after the zero. The band in Figure 3 behaves the same way, under the 0.1 bound. At 200 dpi it pinches just before 7 April and 6 October and widens in the weeks just after.
- The correct mechanism is the sign of a(t) = ω_m cotθ_m − r_m. It is strongly negative just before each zero (deviations contract) and positive just after (deviations grow). In the exact model this growth is unbounded, which is why the drift is bounded in practice.
Suggested fix: "Second, Eq. (9) below shows that the variance grows wherever a(t) = ω_m cotθ_m − r_m > 0, that is, in the weeks just after each zero of sinθ_m (early April and early October), and contracts just before them. Near the zeros the exact variance is unbounded, which is why the drift is bounded in the simulations (Section 5.4.3) and why the band widens after early April and early October." Also rewrite the Itô-isometry formula with the integral starting at the last zero s₀ before t (∫_{s₀}^{t}), or drop it.
Related text that follows from this: in Section 5.4.4, "As predicted by the variance in Section 5.4.1, the band widens near early April and early October" is fine once 5.4.1 is fixed. Changing "near" to "just after" would be more precise.

**SHOULD-FIX 1 — Section 5.5.1 (PDF p. 11).** "Equation (9) provides exact reference moments against which the network can be checked." For Eq. (3), the variance ODE dv/dt = 2(ω_m cotθ_m − r_m)v + σ_m² blows up just after each zero of sinθ_m. So the exact reference moments exist only for the bounded drift used in the simulations, or away from the zeros. Fix: "Equation (9), with the same lower bound on |sinθ_m| as in the simulations, provides exact reference moments …".

**SHOULD-FIX 2 — Section 5.4.1 ("the mean temperature is exactly the smooth profile") and Section 5.5.3 ("which, by Eq. (5), has the same mean temperature").** This is exact for the SDE. In the simulated model, however, the 0.1 bound changes the drift where |sinθ_m| < 0.1 (about 11–12 days around each zero, twice a year). There, m = ε̄_m sinθ_m no longer solves the mean equation. Fix: add "apart from the short windows around the zeros where the bound is active" to the Step 4 sentence, or say "the same mean temperature up to the effect of the bound".

## 2. New references and claims

All four new DOIs were resolved on Crossref:
- Gillespie (2000), *The chemical Langevin equation*, J. Chem. Phys. 113(1), 297–306, doi:10.1063/1.481811 — correct. The attribution (noise equals the square root of the rate) is fair.
- Higham (2001), SIAM Review 43(3), 525–546, doi:10.1137/S0036144500378302 — correct. Fair use for Euler–Maruyama.
- Kloeden & Platen (1992), *Numerical Solution of Stochastic Differential Equations*, Springer, doi:10.1007/978-3-662-12616-5 — correct.
- Liu-Helmersson, Stenlund, Wilder-Smith, Rocklöv (2014), PLoS ONE 9(3), e89783, doi:10.1371/journal.pone.0089783 — correct. "Vectorial capacity depends on the daily temperature range as well as on the mean" is fair (lit review C4).
- DGHS entry: unchanged in substance, with "Bangladesh" dropped from the caption. Acceptable.

Claims:
- Sharmin et al. (2015), "high mean temperatures and small fluctuations associated with more cases about one month later": the abstract says "High mean temperature with low fluctuation increases dengue incidence one month later." Correct. "with time-series regression" also matches lit review A1.
- Vaidya and Wang (2022), "derived threshold conditions for persistence": the title ("Persistence of mosquito vector and dengue …") and lit review D1 ("threshold dynamics") support this. Correct.
- Alaton et al. (2002) as an OU-type mean-reverting model with a seasonal mean, and Benth & Šaltytė-Benth (2005) adding seasonal volatility and non-Gaussian (Lévy) noise, are fair (lit review E1/E2).
- Islam et al. (2021) "larval indices": lit review A4 lists Breteau and container indices, which are larval indices. Correct.
- **SHOULD-FIX 3 — Introduction, para 2 (PDF p. 1).** "Dhaka, the capital and one of the most densely populated cities in the world, has long been the centre of transmission." This claim is new and has no citation. It also sits next to Hasan et al. (2025), whose title stresses a 2023 shift of cases away from Dhaka. Fix: cite it (for example Hasan et al., 2024, or Islam et al., 2018), or soften it to "has historically reported a large share of the country's cases". Also change "centre" to the US spelling "center" (see M1).
- "Hasan et al. (2024) … strong seasonal pattern linked to temperature and rainfall": supported by the title and lit review A5. Fine.

## 3. Citations and cross-references

- All 26 reference entries are cited in the text, and every in-text citation has an entry. Checked both ways.
- Section numbers in the PDF: 5.4.1 is Model formulation and 5.4.4 is Model validation. "Section 5.4.4" for the test year and "Section 5.4.1" for the variance both resolve correctly. The roadmap paragraph ("Section 2 … Sections 6 and 7") matches the table of contents.
- Equations (1)–(11), Figures 1–5 and Tables 1–6 are numbered in order and every reference to them resolves. "Eq. (7)" in Step 3 and "Eq. (9)" in Development stages are correct.

## 4. Consistency with the deck, the plan and the professor's review

- None of the banned or flagged words appear: "combine/combined" models, "admission(s)", "BSDE", "guessed", or the limited-time risk.
- "Cases" (dengue hospital cases) is used throughout.
- Dengue risk is taken as proportional (Abstract, Section 2, Section 5.5.3).
- MINN moment matching follows O'Leary, Paulson and Mesbah (2022).
- The paper and journal manuscript are mentioned (Section 3.2, Section 7.3, Section 7.4).
- The research question covers both seasonal and day-to-day variation.
- The model-versus-observed graph is present (Figure 4).
- Everything requested in the review is satisfied.

## 5. Tone, grammar and formatting (rendered PDF)

**SHOULD-FIX 4 — "I" and "we" are mixed in the preliminary-results section.** Section 5.4.1 says "we write the temperature …" and "We instead let them vary …", while 5.4.2–5.4.4 and 5.3 say "I estimated", "I fitted", "I solved", "I repeated", "I refitted", "I used", "I converted", and the Abstract says "I fitted". Using "I" for completed work and "we" for the plan is a defensible convention, but 5.4.1 is completed work written with "we". Fix: pick one convention and apply it throughout. For example, "I" for all completed work (including 5.4.1: "I write the temperature …", "I instead let them vary …") and "we" for the planned work. Or use "we" everywhere.

**SHOULD-FIX 5 — Table 1 (PDF p. 6) still reads like slide text** next to the formal prose around it: "a seasonal pattern plus a random part pulled back to it", "Built for finance and weather studies", "add a random term for each life event". Suggested wording:
- "a deterministic seasonal mean plus a mean-reverting (Ornstein–Uhlenbeck) component"
- "Developed for weather derivatives; not fitted to Dhaka or linked to mosquito dynamics"
- "add demographic noise for each life event (Allen, 2017)"

**Minor items**
- M1. Introduction p. 1: "centre" → "center" (US spelling). "modelling" in the Alaton and Benth reference titles is the original title spelling and should stay.
- M2. Section 4.1: "A model driven by the average temperature therefore evaluates every rate at the wrong point." This overstates the point and is slightly informal. Suggest: "A model driven by the average temperature therefore evaluates each nonlinear rate at the mean temperature instead of averaging it over the fluctuations."
- M3. Section 4.2: "an honest measure of uncertainty" is informal. Suggest "a quantified measure of uncertainty".
- M4. Section 4.1: "Laboratory studies confirm that such effects are real" is slightly strong for associative and laboratory evidence. Suggest "Laboratory studies show that such effects occur".
- M5. Section 5.2, last italic paragraph (p. 6–7): the closing sentence "This work will address each of the drawbacks above within one temperature-driven stochastic mosquito model." sits inside the "Equation-informed neural networks" paragraph, but it summarizes all four. Put it in its own short paragraph.
- M6. Repetition: "If time allows" appears 6 times (Abstract, Section 2, Objective 5, Data, Table 5, Stage 5), and "To our knowledge" / "as far as we know" / "that we found" appear 4 times across Sections 2, 4.2 and 5.2. Vary or trim a few, for example "if time permits" and "as an optional extension".
- M7. Line breaks: "Figure" / "1" split across lines at the end of p. 1, and "Hasan et" / "al." split on p. 5 (Section 4.2). Use non-breaking spaces (Figure~1, et~al.).
- M8. White space: about the bottom third of p. 5 is empty because `\needspace{18\baselineskip}` pushes Section 5.2 and Table 1 to p. 6. About the bottom 40% of p. 13 and the bottom 35% of p. 14 are empty because Tables 5 and 6 are kept whole. No table is split and no heading is orphaned. Optionally lower the needspace before 5.2 (for example to 6) so the heading and intro sentence stay on p. 5 with the table floating to p. 6, or accept as is.
- M9. Notation across documents: docs/11 calls the cotangent term b(t), while the proposal uses a(t) = ω_m cotθ_m − r_m and b(t) = forcing. The proposal is internally consistent. If the deck or speaking notes take the docs/11 notation, align them with the proposal.

No grammar errors were found beyond the items above. Figures sit next to their first mention. US spelling is otherwise consistent: modeled, summarize, organized, realization.

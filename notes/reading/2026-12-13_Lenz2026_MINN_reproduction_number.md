# Reading note: Lenz, Gan, Wang & Vaidya (2026), MINN for the reproduction number

Paper: `references/LenzGanWangVaidya_MINN_R0_JCAM2026.pdf` — J. Comput. Appl. Math. 493 (2027) 118135, online 9 Sep 2026, doi:10.1016/j.cam.2026.118135, open access (CC BY-NC-ND). The paper Prof. Vaidya asked us to read on 10 Dec (tracker R-F2).

## 1. What the paper does
- Goal: compute the basic reproduction number R0 (how many new infections one infected individual causes) when the model has seasons, temperature or space in it, where the usual formula is hard to use.
- Idea: R0 is the number λ at which the system du/dt = ((1/λ)F − V)u neither grows nor shrinks over one period of the model (one year in the temperature models); in maths, the spectral radius of the one-period map is 1 (Theorem 4.1).
- Two loops (Algorithm 1, p. 7):
  - **Inner loop:** a network u_θ(t, x, λ) learns the solution of the equations. Loss = w_pde·(equation part) + w_ic·(start part) + w_bc·(boundary part) (Eq. 12–15):
    equation part (∂_t u_θ − D ∂_xx u_θ − ((1/λ)F − V) u_θ)², start part (u_θ(0, x) − u_0(x))², boundary part (∂_x u_θ at x = 0)² + (∂_x u_θ at x = 1)².
  - **Outer loop:** change λ until the growth over one period is 1; that λ is R0.
- Tested on direct, environmental and vector-borne (dengue or malaria) models, with constant, seasonal and space-dependent parameters; MINN is within 1.7–9.6% of the exact R0 for the constant-parameter models (Table 1) and close to the reference values in the seasonal and space cases (Fig. 4–8).
- Network choices (Section 6, Fig. 9), tested on the environmental model at T_m = 10 °C (R0 ≈ 4.05):
  - tanh and sigmoid equally good, both better than ReLU;
  - neurons per layer: the text says 16, 32 and 64 are stable and 128 less stable, but the Fig. 9 caption lists 20, 40, 60 and 128 (the paper does not match itself here);
  - one or two hidden layers stable, the deepest tested (three) less stable.
- No real data used ("No data was used for the research described in the article", p. 15).

## 2. How it connects to our project
- **Same MINN idea as the 7 Dec slides:** the network output is the solution, and the loss forces the equation, the start values and the boundary condition. The professor's 7 Dec mosquito slide loss, (∂M/∂t − θA + μ_M M − D_M ΔM)² + (M(0,x) − M_0(x))² + (∂M/∂x)², has the same three parts as Eq. 13–15, but it is not the same equation: the slide has no λ and no F/V split, it is coupled to A, and it has one boundary term.
- **Same mosquito model and rates:** the dengue model (Eq. 19, 24) uses the Vaidya–Wang A equation and the same temperature-dependent rates δ, θ, μ_a, μ_m (Eq. 22, written rounded). For μ_m the rounding changes the value a lot: the paper prints −0.01T, while Vaidya–Wang Table 2.1 and our code use −0.0134T (at 25 °C about 0.111 vs 0.026 per day). Our code follows Vaidya–Wang.
- **Temperature form:** T = T_m + ε sin(2π/365 (t + φ)) (Sec. 5.2.2; Sec. 5.4.1 adds −0.0637x for space), the same sin form as our one_wave smooth curve; the dengue ODE example (Sec. 5.2.3) writes sin(2πt/365 + φ).
- **Everything in the paper is without randomness (deterministic).** The paper names "incorporating stochasticity" as a future extension and says "fully stochastic dynamics" still pose large computing demands (p. 15). Our project (random temperature → random mosquitoes) works on exactly this open part.
- **The professor's "another point" on 10 Dec** (a random reproduction number for mosquitoes, how many mosquitoes one mosquito produces) would use this paper's method on our A, M model: later, not now (tracker R-F3).
- **Our docs/11 network** uses tanh with three hidden layers of 32; for its test model the paper found three layers less stable than one or two. Worth trying two layers when we build S07.

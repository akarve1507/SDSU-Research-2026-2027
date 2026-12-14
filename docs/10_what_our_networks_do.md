# 10. What our neural networks actually do (step by step)

Written for Prof. Vaidya's question on 2026-12-10: *"Where exactly does the network use the differential equation, the dW?"* (DECISIONS G5: no black box). It covers the three networks we have built. Details and results: `docs/03`, `docs/05`, `docs/09`.

## The short answer

| | Network 1: end-value loss (temperature, docs/03) | Network 2: end-value loss (temperature + mosquito, docs/05) | Network 3: residual loss MINN (temperature, docs/09) |
|---|---|---|---|
| Where the equation is used | To make random paths of the model (Euler–Maruyama) | Same, for the 4-variable model | Inside the loss: (dA/ds − right-hand side)² |
| Where dW is used | **Twice:** (1) in the random paths, (2) in the network's own update Y_{n+1} = Y_n + Z_n ΔW_n | Same (6 Wiener processes) | **Not used.** Only the drift, no σ dW |
| What the network learns | The **expected value** E[g(X_{t0+h}) given X_{t0}] | The expected mosquito numbers | The **expected (average) path** |
| Learns the spread (randomness)? | **No** | **No** | **No** |

None of the three networks learns the spread. They all learn the average. This is why we now try moment matching (DECISIONS G3).

## Network 1: end-value loss (Han, Jentzen & E, 2018), temperature

**Goal:** for a real day t0 with state x0 = (A, ε_d), predict the expected temperature h days later (h = 1 or 7).

Step by step, for one training step:

1. **Pick 256 real days** at random. Their states (A, ε_d) are the starting points.
2. **Make random paths with the equation.** Split [t0, t0 + h] into N small steps (24 × 1 hour for h = 1). For each step draw random numbers ΔW_n (size √Δt) and move the state with Euler–Maruyama:
   X_{n+1} = X_n + μ(t_n, X_n) Δt + Σ ΔW_n, with μ = the drift of our temperature equations and Σ = diag(σ_m, σ_d).
   → **This is where the equation and dW are used (first time).**
3. **The network makes its own prediction along the same path.**
   - A start network gives Y_0 = network(t0, x0). This is the prediction we want.
   - At every small step a second network gives Z_n = network_n(t_n, X_n).
   - The network updates Y_{n+1} = Y_n + Z_n ΔW_n, **using the same ΔW_n as the path.**
   → **This is where dW is used the second time.**
4. **Loss:** at the end of the path, compare the network's end value Y_N with the true end value g(X_N) = (T_m + A, T_m + A + ε_d, T_m + A − ε_d):
   Loss = mean of (Y_N − g(X_N))².
5. **Adjust the weights** (Adam) to make the loss smaller. Repeat 3000 times.

**Why this gives the expected value:** the paths are random, so g(X_N) is different on every path. The only Y_0 that makes the loss smallest on average over all paths is the expected value E[g(X_N)]. The Z_n terms cancel the randomness of each path. (Mathematically: Feynman–Kac, Y_t = u(t, X_t), Z = Σᵀ∇u.)

**After training:** Y_0 for each real day = the prediction. We checked it against 2000 Monte Carlo paths per day: 0.25–0.49% apart (docs/03, Table 1).

## Network 2: end-value loss, temperature + mosquito

Same method as Network 1. The only differences:
- The state has 4 variables: X = (A_temp, ε_d, A_aq, M_s).
- The paths use **6 Wiener processes**: 2 for temperature (W_m, W_d) and 4 for the mosquito events (egg laying, maturation, aquatic death, adult death), with event noise √(rate) dW (Allen's method).
- The end value is g(X_N) = (M_s, A_aq), the mosquito numbers.
- The start value is today's mosquito numbers plus the network's correction.

It also learns only the **expected** mosquito numbers.

## Network 3: residual-loss MINN (the professor's 7 Dec version), temperature

1. **The network outputs the solution itself:** X_θ(t0, x0, s) = (A, ε_d) at time t0 + s, for 0 ≤ s ≤ h.
2. **Derivatives from the network:** dA/ds and dε_d/ds are calculated from the network (automatic differentiation).
3. **Loss**, three parts:
   - model part: (dA/ds − [drift of A])² + (dε_d/ds − r_d(ε̄_d − ε_d))²
   - start part: (X_θ(t0, x0, 0) − x0)²
   - data part (optional, λ = 1): (predicted − real temperature at t0 + h)², 2022–2023 only
4. **No random paths and no dW.** The model part uses only the drift, without σ dW.

**Why we could leave out dW here:** our temperature drift is linear in A and ε_d, so the average of the random paths follows the same equation without noise. So this network also learns the **average path**: 0.08–0.12% from Monte Carlo at 1 day, 0.50–0.64% at 7 days (docs/09).

**Why this will not work for the mosquito model:** the mosquito rates (egg laying, maturation, death) are nonlinear in temperature. The average of the random paths does **not** follow the equation without noise. That gap is exactly the 7% fewer adult mosquitoes with random temperature (noise split, docs/04). Dropping dW there would give the wrong answer, which is the professor's concern.

## What this means for the next step

- All three networks learn the **average**, never the **spread**.
- Network 1 and 2 do use the equation and dW, but only to train the average.
- To learn the randomness itself, the loss must also compare the **spread** (variance) of the network's paths with the model's: moment matching (O'Leary, Paulson & Mesbah 2022, SPINODE, in `references/`), and/or equation-forcing with sampled noise (DECISIONS G3).

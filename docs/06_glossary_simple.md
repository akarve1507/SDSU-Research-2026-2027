# 06. Simple explanations (glossary)

Plain-word explanations given to Anusha during the project. Use the same style when explaining again.

| Term | Simple meaning |
|---|---|
| **Deterministic** | No randomness: the same input always gives the same curve (the smooth "average curve"). |
| **Stochastic** | Has randomness: every run is different, like real weather. |
| **Wiener process / dW** | The random kicks added at each small time step. |
| **Mean reversion** | Something that wanders but is always pulled back to its average (like a ball on a spring). |
| **Euler–Maruyama** | Move forward one small step at a time: today's value + drift × step + a random kick. |
| **Monte Carlo** | Run the random model many times (2000) and average the results. |
| **Percentile band (95%)** | The range where 95% of the 200 runs fall on each day. |
| **Diurnal amplitude** | Half of the daily max − min (how far above/below the daily middle the day/night goes). |
| **MMNN prediction** | Math Model Neural Network prediction: a neural network that learns the stochastic equations and predicts the expected temperature (or mosquito number) h days ahead. **Never call it BSDE.** |
| **Y₀** | The network's prediction at the start. |
| **Y_end / Y_N** | Where that prediction ends up after following one random path step by step ($Y_{n+1}=Y_n+Z_n\Delta W_n$). |
| **g(X_N)** | Where the random path really ended (the true end value). |
| **Loss** | Average of $(Y_N-g(X_N))^2$: how far the network's end value is from the true end value. Training makes it small. |
| **model(...)** | In PyTorch, calling `model(t0, X, dW, dt)` runs the `forward` function of `class MMNN` (Step 5) and returns Y_end. |
| **Hidden layer** | A layer of neurons between input and output. |
| **RMSE** | Typical error in °C (or in mosquitoes). |
| **Relative error** | Typical error in percent. |
| **R²** | Share of the day-to-day variation the model explains (1 = all). |
| **Regression line** | Best straight line through the dots, $y=mx+c$ (m = slope, c = intercept). |
| **Error regression, perfect = 0** | Plot error vs true value; perfect means slope 0 and intercept 0 (flat on zero). In the predicted-vs-true version, perfect is slope 1 and intercept 0. |
| **t-test** | Checks whether two averages are really different or just luck. It gives a t-value and a **p-value**. |
| **p-value** | If there were really no difference, how likely a difference this big would be. **p > 0.05 means not statistically different.** |
| **Two-sample vs paired t-test** | Two-sample compares the two averages; paired compares each day one by one (very sensitive with ~1095 days). The old paired test (notebook 02) compared x with the best-fit-line values and is not usable (DECISIONS C9 correction). |
| **Stochastic equations vs actual data** | Stochastic equations = what our math model says (Monte Carlo average; in S07, the exact mean computed from the mean equation). Actual data = what really happened (Excel file). |
| **Carrying capacity C** | The largest aquatic mosquito population the water can hold. |

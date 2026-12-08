# Meeting with Prof. Vaidya, 2026-12-07 (video recording, 5 min)

Source: WhatsApp video recorded by Anusha of the professor's screen-share. Full transcript (speech recognition with Whisper small, may have small errors): `2026-12-07_meeting_transcript.txt`. Key slides: the PNG files in this folder.

## What the professor showed
His own talk slides used Anusha's work:
1. "Climate (Temperature) Model: Stochasticity": Anusha's dA and dB equations (Equations 4 and 5).
2. **"Math-model Informed Neural Network (MINN)"**: neural network → "Model Terms A, B, dA, dB, …" → **"Loss Function (Model + Data): (dA − r_m A dt − …)², … + Data"**.
3. "Climate-Driven Mosquito Population: Spatiotemporal": ∂A/∂t = kδ(1 − A/C)M − (θ + μ_A)A, ∂M/∂t = θA − μ_M M + **D_M ΔM** (adult movement/diffusion), with a MINN loss: (∂M/∂t − θA + μ_M M − D_M ΔM)², (M(0,x) − M₀(x))², (∂M/∂x (x,t))².
4. "Climate-Driven Dengue Epidemic": MINN solution vs ODE solution (earlier lab work, shown as an example).

## What he said (in simple words)
- The network's **output** is the solution (A, B, …). From it you **calculate** A, B, dA, dB.
- In the **loss function** you do **not solve** the equation: move the right-hand side of the equation to the left ("dA minus this"), **square** it and **minimise** it. A perfect network makes this zero, which **is** the differential equation. "You are training the machine by forcing the differential equation."
- Also add **model − data, squared** ("+ Data"), and for the PDE the initial and boundary conditions.
- "We are not solving, but we develop the neural network … informed by the math model. You may even not have data."
- **"I just said that we did it. And so, that's what I would like to make sure we did."** → he told his audience that our neural network works this way and wants us to **verify** it.
- The mosquito PDE / dengue slides were explained as **how the lab did it before** (examples of the same idea).
- "That means that you can proceed in paper and something."

## Did we already do this? (checked against our code)
| MINN as the professor described | Our current method ("MMNN", Steps 5–6 of the notebooks) | Same? |
|---|---|---|
| Network output = the solution (A, B, T, M) | Network outputs the **prediction Y₀** (expected value h days ahead) and **Z** at each step | Partly |
| Derivatives dA, dB computed from the network | Not computed; the model enters through **simulated random paths** of the stochastic equations | No |
| Loss = (equation residual)², e.g. (dA − drift·dt − …)² | Loss = (Y_end − true end value)², the method of Han, Jentzen & E | **No** |
| + (model − data)² | **No data** in the loss (data used only to choose the starting days and to evaluate) | No |
| Trained by the math model, not by data | Yes: trained only on the stochastic equations | Yes |

**Conclusion:** our network *is* informed by the math model (trained only from the equations), but its loss function is **not** the residual-squared + data form the professor presented. To match what he said, we need a **MINN version** (residual loss + data loss), or we must tell him clearly that ours uses a different loss (the end-value loss of Han, Jentzen & E).

## Name
His slides say **MINN = Math-model Informed Neural Network** (the handwritten note read "MINM"; we used "MMNN = Math Model Neural Network"). → Decided: rename to MINN, build the residual-loss version and keep the old one (DECISIONS F1–F2). Result: `docs/09_minn_residual_temperature.md`.

# Step 02: What our neural networks actually do (2026-12-12)

**Question (Prof. Vaidya, 10 Dec):** where exactly does the network use the differential equation and dW?

**Answer:**

| | End-value network (temperature) | End-value network (temperature + mosquito) | Residual MINN (7 Dec version) |
|---|---|---|---|
| Equation used | to make random paths | same, 4 variables | inside the loss |
| dW used | twice: in the paths and in Y_{n+1} = Y_n + Z_n ΔW_n | same, 6 Wiener processes | not used |
| Learns | the expected value | the expected mosquito numbers | the average path |
| Learns the spread? | no | no | no |

- Leaving out dW worked for temperature only because its equations are linear.
- For the mosquito model it would be wrong: the nonlinear rates make the average differ from the no-noise solution (that difference is the 7% in step 01).
- So the next step is a network that learns the spread too (step 03).

**Full write-up:** `docs/10_what_our_networks_do.md`.

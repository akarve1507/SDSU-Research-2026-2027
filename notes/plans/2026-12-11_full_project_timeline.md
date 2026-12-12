# Full project timeline: temperature → mosquito → dengue (made 2026-12-11)

Goal (G9): predict dengue risk in Dhaka by linking the stochastic temperature model to temperature-driven mosquito and dengue transmission models, with a MINN. Proposal written last (P2), presented 17 Dec 2026.

## Where we are now (11 Dec 2026)

| Part | Status |
|---|---|
| Stochastic temperature model fitted to Dhaka 2022–2024 | Done |
| MINN for temperature, mean only (end-value and residual versions) | Done |
| Stochastic mosquito model (A, M; one Wiener process per event; C = 10,000), 200 runs | Built; professor has not approved it yet |
| Mosquito network (end-value version) | Done |
| Paper draft v18 (temperature sections, result 7.1) | Done |
| MINN that learns randomness (mean and spread) | Not started |
| Full stochastic dengue model | Not started |
| Comparison with Dhaka dengue cases | Not started |

## Timeline

| Phase | Dates | Work | Ends with |
|---|---|---|---|
| 0. Proposal week | 11–17 Dec | Save and check the noise-split result; write down exactly what the current MINN does; show the professor the mosquito model; write the proposal last (15–16 Dec) | Proposal presented 17 Dec |
| 1. Paper 1 experiments | 18 Dec – 10 Jan | Random vs smooth temperature; temperature noise only / mosquito noise only / both; sweeps over σm, σd, ε̄m, ε̄d; C = 10,000 / 20,000 / 50,000; step-size check; read SPINODE | All Paper 1 figures |
| 2. Write Paper 1 | 11 – 31 Jan | Results 7.2–7.4, introduction (literature review), discussion, conclusion | Paper 1 draft to the professor, 31 Jan |
| 2b. MINN with randomness (parallel) | 18 Jan – 7 Feb | Moment-matching MINN on temperature, checked against the exact mean and variance; try equation-forcing with sampled noise | Working method, or a clear "does not work" |
| 3. Dengue model | 1 – 28 Feb | Build the stochastic dengue model (Vaidya–Wang full model + our temperature and mosquito parts; one Wiener process per event); first runs; S3 talk prepared by 19 Feb, given 26 Feb | **28 Feb checkpoint: keep the full dengue model or use the fallback (cases = α × M)** |
| 4. Dengue results | 1 – 31 Mar | Predicted cases vs Dhaka cases 2022–2024; effect of randomness on dengue; MINN on the full system; Paper 1 revisions | Paper 1 submitted, 31 Mar |
| 5. Write-up | 1 – 30 Apr | Paper 2 draft (15 Apr); final project report (papers as chapters) | Report draft, 30 Apr |
| 6. Finish | May | Final corrections and submission (SDSU date to confirm) | Graduation |

## Working efficiently

- One notebook per experiment; every number in the papers comes from a saved notebook output.
- Long runs (200-run sweeps) go overnight; writing happens while they run.
- Write each results section as soon as its figures exist, not at the end.
- Short check-in with the professor every one to two weeks, so nothing waits on approval.
- The 28 Feb checkpoint is fixed: if the dengue model is not working by then, switch to the fallback without delay.

# S09_dengue_model (explored, not built yet; decision for Anusha at the checkpoint)

## 1. Purpose
The full dengue model of Vaidya and Wang (Eq. 2.1): mosquitoes A, Ms, Me, Mi and humans Hs, He, Hi, Hr, with the temperature-dependent rates of Table 2.1, driven by our temperature model, one random term per event (16 events).

## 2. What was tried (2026-12-13, under Anusha's autopilot instruction)
`explore_full_model.py` runs the model without randomness: smooth two_waves temperature with the mean day–night wave, hourly steps. Only the two_waves track was tried.
- Humans: N_H = 10,278,882 people in Dhaka city (Dhaka North 5,979,537 + Dhaka South 4,299,345; Population and Housing Census 2022, Bangladesh Bureau of Statistics, preliminary report of July 2022, as reported by Prothom Alo, 27 Jul 2022, "Over 10.2m people live in Dhaka city: BBS", https://en.prothomalo.com/bangladesh/city/fzkq4hv4k7). μ_h = 4.22 × 10⁻⁵ per day (Table 2.1).
- Our choices (not given in the paper): Λ_h = μ_h N_H, so the number of people stays the same; carrying capacity C = ratio × N_H, where the ratio is the number of mosquitoes per person (Dhaka has no measured value, so it was varied); egg laying uses max(1 − A/C, 0).
- Start: the infection starts on 1 Jan 2021, the first day of the one warm-up year, with infected humans = 10⁻⁵ N_H (about 103 people). At that moment the mosquitoes start at A = Ms = C/2 and are still settling. Already-immune (recovered) humans at the start: 0, 30% or 60%.
- Mosquitoes per person: 0.5, 1, 2, 4, 8, 10, 11, 12, 13, 14, 16, 18, 20, 24, 28, 32, 48, 64. Starting infected humans 10⁻⁶ and 10⁻⁴ N_H were also tried for 12, 14, 16, 20 and 32.
- Output: `figures/S09_dengue_model_explore/explore_table.csv` (new infectious humans per year and the peak day of each year).

## 3. Results
New infectious humans per year (nobody immune at the start, infected at the start 10⁻⁵ N_H):

| Mosquitoes per person | 2022 | 2023 | 2024 | What happens |
|---|---|---|---|---|
| 0.5–11 | at most 54 | at most 43 | at most 35 | the infection fades out |
| 12 | 102 | 123 | 150 | a small wave every year, slowly growing |
| 14 | 345 | 870 | 2,208 | a wave every year, growing |
| 16 | 1,081 | 5,313 | 26,138 | a wave every year, about 5 times bigger each year |
| 20 | 8,745 | 136,697 | 1,657,406 | a wave every year, growing very fast |
| 28 | 300,777 | 7,143,176 | 1,591,882 | a huge epidemic in 2023, then it falls |
| 64 | 9,820,301 | 15,486 | 13 | one huge epidemic in 2022, then almost nothing |

- From 12 to about 20 mosquitoes per person, the predicted waves peak every year between 23 Nov and 7 Dec. The real Dhaka cases peaked on 30 Oct 2022, 26 Jul 2023 and 5 Nov 2024.
- With 30% of people immune at the start, the waves appear only from about 16 mosquitoes per person; with 60% immune, from about 28.
- The size of the waves follows the number infected at the start: 10 times more infected people at the start gives about 10 times more cases (16 mosquitoes per person: 1,081 / 5,313 / 26,138 with 10⁻⁵ N_H; 10,776 / 52,357 / 243,759 with 10⁻⁴ N_H). The point where waves start (about 12 mosquitoes per person) does not change.
- Real Dhaka cases (as reported): 39,220 in 2022, 109,834 in 2023, 39,133 in 2024.

## 4. What this means
The full model can give a dengue wave every year, late in the year. But with one fixed number of mosquitoes per person and one start of infection, the waves either fade, or grow every year, or become one huge epidemic. It does not give waves of a steady size like the real data, and the size of the predicted cases depends on values Dhaka has no data for. So the model is not wrong; it is not yet fitted.

## 5. Choices needed (for Anusha, then the professor; tracker Q17)
To make the full model usable, at least:
(a) the number of mosquitoes per person (C / N_H), or a way to fit it to the Dhaka cases;
(b) how new infections come in: imported cases each year, or a fixed number of infected people each year;
(c) the share of real infections that are reported as cases;
(d) the share of people already immune at the start.
Also open: running both tracks and the random version (16 events). Each choice changes the results, so none was chosen without Anusha.

## 6. Checkpoint (DECISIONS P16; proposal P23, to be reviewed by Anusha)
Step ⑤ was done under Anusha's autopilot instruction. S10 (α × M, both tracks, both dengue columns) was built because the professor asked for it (tracker R-E2). Whether the dengue part of the proposal uses S10 instead of the full model is the 15 Dec checkpoint decision (P16). It is written as a proposal (P23), not decided; G9 (full dengue model chosen) still stands.

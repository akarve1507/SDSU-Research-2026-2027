# DiMo Lab talk (December 2026): interactive presentation

**Open it:** https://claude.ai/artifact/SGobVw6huB9RruXXAywiai (private to Anusha until shared from the page's Share menu). The same page is `index.html` here; open it in any browser (keep the 3 PNG files next to it).

A 10-minute informal lab-meeting talk. It follows the outline of the lab template (`DiMo_Lab_Slides_Template.pptx`: background, methods, results, conclusions) but is a custom interactive web page, not PowerPoint.

## How to present
- **Next / Back** buttons, or the ← → arrow keys (also PageUp/PageDown for clickers).
- **Full screen** button. **Speaker notes** button (or the `N` key) shows the script for the current slide.
- Each slide has a link (`#slide-5` and so on).

## Slides and what you can click
| # | Title | Interaction |
|---|---|---|
| 1 | A stochastic temperature model for Dhaka and its effect on mosquitoes | the model draws a new random year live; "Draw another random year" |
| 2 | Mosquitoes run on temperature | temperature slider + presets (15, 27.1, 33 °C): eggs/day, days to adult, adult lifespan |
| 3 | Real weather is not a smooth curve (aim) | switch lines: smooth average, real data, one model run |
| 4 | The model: an average plus two random waves | click T<sub>m</sub>, A(t), B(t) for their numbers; randomness slider 0–2× |
| 5 | Is the randomness the right size? | 200 runs build the 95% band live, then the real data; "Run 200 again"; live coverage |
| 6 | MMNN prediction: learn the average of all possible futures | "Add 50 futures" from 9 Jan 2024; running average |
| 7 | Your guess: how close can we predict tomorrow’s temperature? | audience vote, then RMSE bars |
| 8 | Does the network match the equations? | tabs: vs stochastic equations / vs real data (regression + t-test) |
| 9 | Temperature drives the mosquito population | live mosquito simulation, smooth vs random temperature, add runs |
| 10 | Your guess: more mosquitoes, the same, or fewer? | vote, then "7% fewer" |
| 11 | The same network predicts mosquitoes | results (0.03%, 0.2%, p = 0.999) |
| 12 | Takeaways | — |

All live parts run the real model with the fitted Dhaka parameters and the real 2022–2024 daily data (embedded in the page). Checked: the live mosquito simulation gives exactly 35,258 average adults with smooth temperature (same as the Python notebook), and the live 200-run band covers about 93% of real days.

Design: "thermograph" idea (chart-paper grid, the model as the pen), navy + heat orange (chosen by Anusha), Sofia Sans Condensed + Instrument Sans.

Check it still works: `node tools/test_presentation.js` (from the repo root).

# DiMo Lab talk (December 2026): interactive presentation

**Open it:** https://claude.ai/artifact/SGobVw6huB9RruXXAywiai (private to Anusha until shared from the page's Share menu). The same page is `index.html` here; open it in any browser (no extra files needed).

**Current version (2026-12-07): a one-page interactive scroll story in 5 chapters** (DECISIONS E6–E7). The older 12-slide version is kept in `archive/v1_12_slides/` (with its 3 PNG files).

## How to present
- Scroll, or press **Space** / → / PageDown for the next chapter (← / PageUp for the previous one). Clickers work.
- The **chapter bar** on top jumps to any chapter and shows where you are (orange line = progress).
- **Speaker notes** button (or the `N` key) shows the script for the current chapter. **Full screen** button.
- Each chapter has a link (`#c3` and so on). After the talk, people can open the same link and play with everything.

## Chapters and what you can click
| # | Chapter | Story step | Interaction |
|---|---|---|---|
| 1 | The problem | Dengue 2023 (321,179 hospitalised, 1,705 deaths; DGHS) → mosquitoes run on temperature → Dhaka's temperature is random → most models use a smooth average → our question | real Dhaka data, smooth curve and a live random year; "Draw another random year" |
| 2 | Weather model | Step one: build Dhaka's weather | click T<sub>m</sub>, A(t), B(t); 200 runs build the 95% band live, then the real data (93%); "Run 200 again" |
| 3 | MINN | Step two: predict it | before (end-value loss) vs now (professor's residual loss); chart of 2024 test error builds on arrival; "Build the chart again" |
| 4 | Mosquitoes | Step three: what randomness does to mosquitoes | temperature slider + presets → rates; live mosquito simulation, smooth vs random, add runs; 7% fewer |
| 5 | Takeaways | Back to the question: 93%, 0.08%, 7% fewer; next steps | — |

Sources for chapter 1: DGHS figures as reported by The Business Standard ("Dengue deaths in 2023 double the total toll in 23 years") and The Financial Express (2022: 62,423 cases, 281 deaths); daily temperature swings linked to dengue in Dhaka: PMC4498835.

All live parts run the real model with the fitted Dhaka parameters and the real 2022–2024 daily data (embedded in the page). Checked: the live mosquito simulation gives exactly 35,258 average adults with smooth temperature (same as the Python notebook), and the live 200-run band covers about 93% of real days.

Design: "thermograph" idea (chart-paper grid, the model as the pen), navy + heat orange (chosen by Anusha), Sofia Sans Condensed + Instrument Sans.

Check it still works: `node tools/test_presentation.js` (from the repo root).

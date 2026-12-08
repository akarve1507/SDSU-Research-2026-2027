# DiMo Lab talk (December 2026): interactive presentation

**Open it:** https://claude.ai/artifact/SGobVw6huB9RruXXAywiai (private to Anusha until shared from the page's Share menu). The same page is `index.html` here; open it in any browser (no extra files needed).

**Current version (2026-12-07, DECISIONS E14): a 5-slide temperature-only research update, presented as work in progress.** No mosquito model and no result numbers (the professor has not yet seen the mosquito work). Older versions are in `archive/` (`v1_12_slides`, `v2_scroll_story`, `v3_five_slides_with_mosquito`).

## How to present
- **→ / Space / PageDown / clicker** = next slide; **← / PageUp** = back; **Home / End** = first / last. Back and Next buttons bottom right; swipe on a phone.
- The **slide bar** on top jumps to any slide. **Speaker notes** button (or `N`) shows the script. **Full screen** button.

## Slides
| # | Title | Live element |
|---|---|---|
| 1 | A Stochastic Temperature Model for Dhaka and Its Effect on Mosquito Populations (full project title; "Progress update · This talk: Part 1") + Motivation | real Dhaka data vs smooth curve, our model drawing a random year |
| 2 | The Stochastic Temperature Model | click T<sub>m</sub>, A(t), B(t); 200 simulated years, then the real data |
| 3 | Fitting the Model to Dhaka Data | build the model on the data step by step (real data → + mean → + seasonal cycle → + randomness); 9 fitted parameters |
| 4 | Math-Model Informed Neural Network (MINN) | click Input → Network → Output → Loss in the diagram |
| 5 | Work in Progress and Future Work | — |

Sources for slide 1: DGHS figures as reported by The Business Standard ("Dengue deaths in 2023 double the total toll in 23 years") and The Financial Express (2022: 62,423 cases, 281 deaths); daily temperature swings linked to dengue in Dhaka: PMC4498835.

All live parts run the real model with the fitted Dhaka parameters and the real 2022–2024 daily data (embedded in the page). Checked: the live mosquito simulation gives exactly 35,258 average adults with smooth temperature (same as the Python notebook), and the live 200-run band covers about 93% of real days.

Design: "thermograph" idea (chart-paper grid, the model as the pen), navy + heat orange (chosen by Anusha), Sofia Sans Condensed + Instrument Sans.

Check it still works: `node tools/test_presentation.js` (from the repo root).

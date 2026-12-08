# DiMo Lab talk (December 2026): interactive presentation

**Open it:** https://claude.ai/artifact/SGobVw6huB9RruXXAywiai (private to Anusha until shared from the page's Share menu). The same page is `index.html` here; open it in any browser (no extra files needed).

**Current version (2026-12-07): a 5-slide interactive HTML deck** (DECISIONS E6–E8): one slide at a time, pitch order (problem → solution → proof → why it matters), each headline a claim, at most three points per slide. Older versions: `archive/v1_12_slides/` (12 slides) and `archive/v2_scroll_story/` (one-page scroll story).

## How to present
- **→ / Space / PageDown / clicker** = next slide; **← / PageUp** = back; **Home / End** = first / last. Back and Next buttons bottom right; swipe on a phone.
- The **slide bar** on top jumps to any slide. **Speaker notes** button (or `N`) shows the script. **Full screen** button.
- Each slide has a link (`#s3` and so on). After the talk, people can open the same link and play with everything.

## Slides
| # | Headline (the claim) | Live element |
|---|---|---|
| 1 | A Stochastic Temperature Model for Dhaka and Its Effect on Mosquito Populations (title + Motivation) | real Dhaka data vs smooth curve, our model drawing a random year live; dengue 2023: 321,179 hospitalisations, 1,705 deaths (DGHS) |
| 2 | A stochastic model that captures Dhaka's real variability | click T<sub>m</sub>, A(t), B(t); 200 runs build the 95% band live (93%) |
| 3 | MINN: a neural network trained by the equation itself | 2024 test-error chart builds on arrival; loss formula; 0.08% |
| 4 | Ignoring variability overestimates mosquitoes by 7% | temperature slider → rates; live mosquito simulation, smooth vs random |
| 5 | Mosquito and dengue models need the real temperature variability | 93% · 0.08% · 7%; next steps |

Sources for slide 1: DGHS figures as reported by The Business Standard ("Dengue deaths in 2023 double the total toll in 23 years") and The Financial Express (2022: 62,423 cases, 281 deaths); daily temperature swings linked to dengue in Dhaka: PMC4498835.

All live parts run the real model with the fitted Dhaka parameters and the real 2022–2024 daily data (embedded in the page). Checked: the live mosquito simulation gives exactly 35,258 average adults with smooth temperature (same as the Python notebook), and the live 200-run band covers about 93% of real days.

Design: "thermograph" idea (chart-paper grid, the model as the pen), navy + heat orange (chosen by Anusha), Sofia Sans Condensed + Instrument Sans.

Check it still works: `node tools/test_presentation.js` (from the repo root).

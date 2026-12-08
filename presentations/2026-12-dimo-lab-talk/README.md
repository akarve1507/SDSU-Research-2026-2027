# DiMo Lab talk (December 2026): interactive presentation

**Open it:** https://claude.ai/artifact/SGobVw6huB9RruXXAywiai (private to Anusha until shared from the page's Share menu). The same page is `index.html` here; open it in any browser (no extra files needed).

**Current version (2026-12-07, DECISIONS E14): a 5-slide temperature-only research update, presented as work in progress.** No mosquito model and no result numbers (the professor has not yet seen the mosquito work). Older versions are in `archive/` (`v1_12_slides`, `v2_scroll_story`, `v3_five_slides_with_mosquito`).

## PowerPoint version
`Dhaka_temperature_talk.pptx`: the same 5 slides as static PowerPoint slides (same wording, native editable charts from the real data and MINN's saved 2024 predictions; no animations or clicker steps). Built by `tools/pptx/build_talk_pptx.js` from data made from `data/dhaka_weather_dengue_2022_2024.xlsx`.

## How to present (clicker, no mouse; DECISIONS E17)
- **Forward** (Page Down / → / Space): plays the next build step on the slide; when the steps are done, goes to the next slide. **Back** (Page Up / ←): one step back.
- **F5**: full screen. **"." or B**: blackout (press again or Forward to return). Home / End: first / last slide.
- The Back/Next buttons and the mouse pointer hide while presenting; move the mouse to show them. No top bar and no speaker-notes button (notes are on the speaker's own device; the notes text is still inside each slide's `<aside class="notes">`).
- Tests: `tools/test_presentation.js` (layout, all slides, 3 screen sizes) and `tools/test_presentation_clicker.js` (clicker sequence).

## Slides
| # | Title | Live element |
|---|---|---|
| 1 | Data-Driven Stochastic Mosquito Dynamic Model for Predicting Dengue Risk (official project title; "Progress update · This talk: Part 1") + Motivation | real Dhaka data vs smooth curve, our model drawing a random year |
| 2 | How We Model Dhaka's Temperature | 4 clicker steps building the equations (T = T<sub>m</sub>+A+B → waves → mean-reverting sizes → stochastic dA); 200 simulated years, then the real data |
| 3 | Fitting the Model to Dhaka Data | 5 clicker steps, each with a real-data figure: data → mean → seasonal sine fit → regression scatter (slope rm) → daily day–night size εd,i |
| 4 | MINN for the Temperature Model | 5 clicker steps: Input → Network → Output → Check (diagram boxes light up) → example: MINN's real 2024 predictions (7 days ahead) over the real temperature |
| 5 | Where We Are and What's Next | roadmap, one stage per press: 3 done (temperature model, fitted to data, MINN) → next: mosquito model → both together → goal: dengue risk |

Sources for slide 1: DGHS figures as reported by The Business Standard ("Dengue deaths in 2023 double the total toll in 23 years") and The Financial Express (2022: 62,423 cases, 281 deaths); daily temperature swings linked to dengue in Dhaka: PMC4498835.

All live parts run the real model with the fitted Dhaka parameters and the real 2022–2024 daily data (embedded in the page). Checked: the live mosquito simulation gives exactly 35,258 average adults with smooth temperature (same as the Python notebook), and the live 200-run band covers about 93% of real days.

Design: "thermograph" idea (chart-paper grid, the model as the pen), navy + heat orange (chosen by Anusha), Sofia Sans Condensed + Instrument Sans.

Check it still works: `node tools/test_presentation.js` (from the repo root).

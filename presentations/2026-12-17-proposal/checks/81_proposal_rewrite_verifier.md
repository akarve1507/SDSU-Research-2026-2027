# 81. Verifier report: rewritten written proposal (proposal.md / proposal.pdf) and deck slide 18 "model versus observed"

Verifier: independent agent with fresh context, 2026-12-16. I only report problems and fixed nothing. One side effect: running `make_figures.py` as instructed rewrote `document/figures/*.pdf`. The content is the same (the code is deterministic and the asserts pass), but the files are newer than `proposal.pdf`.

## How it was checked

- I recomputed every number from `figures/S01_data/common/daily_data.csv`, `figures/S02_temperature_fit/one_wave/results.json`, `figures/S03_temperature_check/one_wave/results.json` and manifest, and the S03 step code.
- I compared the equations with `docs/01_temperature_model.md`, `docs/02_parameter_estimation_and_simulation.md`, `docs/04_mosquito_model.md` and `research_steps/S02_temperature_fit/step_code.py`.
- I compared the loss and the SPINODE description with `references/LearyMesbah_SPINODE_arXiv2022.pdf` (§2.1–2.3, Eq. 15–17).
- I compared the WHO, DGHS and Hasan facts and the reference list with `document/archive/v3_before_redraft/proposal.md`. The reference lists are identical.
- I checked the wording against `notes/meetings/2026-12-16_professor_deck_review.md`.
- `make_figures.py` ran with exit code 0, and all asserts passed. I rendered all five figures and every page of `proposal.pdf` (16 pages) and looked at them.
- Deck: the build ran with exit code 0 (`total 188187, missing days 8, largest 7-day block 8059`). Playwright, Chromium, 1920x1080:
  - ArrowRight: 126 presses through all 26 slide states, from the cover to 'ty' (Thank you). On 'dh' I called `dhSeek(N-1)`.
  - ArrowLeft: 127 presses back to the cover.
  - **0 page errors, 0 console errors or warnings, 0 `.katex-error`.** Slide 'mo' is number 18. After 3.6 s every build element is visible, and the four comparison cards read exactly 27.11/27.09, 31.28/31.01, 23.56/23.15, 3.86/3.93. All plotted series (data 11.0–40.33 °C, model 12.18–40.11 °C) lie inside the 10–45 °C axis.

## Confirmed correct (no problem)

- **Table 3 and the abstract claim "to within 0.5 °C".**
  - Recomputed: 27.11/27.09, 31.28/31.01, 23.56/23.15, 3.86/3.93. Gaps: 0.02 (0.025 unrounded), 0.27, 0.41, 0.07. Every gap is below 0.5.
  - Seed robustness (my extra check, seeds 1–10, 200 runs each): the largest |gap| is 0.04, 0.28, 0.41 and 0.07, so the claim holds for every seed tried.
  - The minimum-temperature gap (0.41) is the closest to the limit, but it never crosses 0.5.
- **Band results.**
  - 93.2% (93.16) and SD 0.34 (ddof = 1) match S03 `results.json`.
  - 87.8% (87.76) on 366 days of 2024 matches.
  - 200 runs, 20 seeds, one-day step, 365-day warm-up and |sin θm| ≥ 0.1 in the drift match the S03 manifest and code.
  - The zeros of sin θm fall on day 96.6 (7 April) and day 279 (6 October), so "early April and early October" is right.
- **"About half of the missed days in January 2024".**
  - Over the 20 seeds, January's share of the 2024 misses has a mean of 54.9% (range 48.9–60.5%).
  - With seed 1, all 23 January misses lie below the band, so "cold spell" is a fair description.
  - The coldest day is 14.06 °C on 22 January 2024.
- **14.1 °C (22 January 2024) and 33.8 °C (29 April 2024)**: confirmed.
- **Eq. (1).** θ(27.11) = 0.1238, θ(20.11) = 0.0632, θ(34.11) = 0.1532, average 0.1082, which is 12.6% lower ("about 13%"). The constants match docs/04 §1.
- **Rate optima in the Introduction.**
  - θ is largest at 33.5 °C ("near 33").
  - μa is smallest at 17.4 °C.
  - μm is smallest at 24.5 °C.
  - δ = 8.42 at 30 °C, 8.93 at 33 °C and 9.13 at 35 °C ("levels off above 30 °C").
  - Adult lifetimes are 17.8–38 days ("a few weeks").
- **Table 2** matches `params_all_years`: 27.11, 4.54, 268.4, 0.111, 1.04, 3.86, 0.278, 0.884, 0.625.
- **Fitting details.**
  - The yearly amplitudes are 4.31, 4.26 and 5.06.
  - 1,026 of the 1,095 pairs were used.
  - ε_d = (Tmax − Tmin)/2 is exactly the `eps_d_obs` column.
  - φd = 0.625 puts the peak at 15:00.
- **Eqs. (2)–(5)** match docs/01 Eq. 1, 2 and 4 (sin/cos form kept), docs/02 Eq. 9–12, and the S02 code (regression through the origin, `std(ddof=1)`, |sin| > 0.1).
- **Eqs. (7)–(8)** match docs/04 §1 exactly:
  - λ1–λ4;
  - Allen square-root noise, with dW2 shared between A and M;
  - k = 0.5 and C = 10,000 (G7, set by the professor);
  - an hourly Euler–Maruyama step (docs/04 §3).
- **Eq. (6) and the four stages** agree with SPINODE:
  - Eq. 16 is the scalar version (squared mean error plus squared variance error).
  - The moments are estimated from repeated trajectories (§2.1).
  - The prediction uses uncertainty propagation (unscented transform).
  - Training uses (mini-batch) gradient descent.
  - The statement that SPINODE needs repeated trajectories is correct.
- **Data facts.**
  - 1,096 days and no missing temperature days.
  - 188,187 cases.
  - No case value on 8 days (11 January 2023, 16 February 2023, 18–23 July 2024).
  - Peak 7-day block of 8,059 cases on 22–28 July 2023.
- **WHO and Hasan facts** (505,430 to 14.6 million, about 29 times; more than 12,000 deaths; more than 100 countries; 100–400 million infections; 8–12 days at 25–28 °C; 321,179 cases and 1,705 deaths) are the same as in the previously verified v3. The Mordecai 18–34 °C and 26–29 °C figures match `checks/sources_document.md` (verifier 71 item 12).
- **Citations.** Every in-text author–year citation has a reference entry, and all 22 references are cited.
- **Time budget.**
  - Every Spring row starts on a Monday and ends on a Sunday, except Symposium preparation, which ends on Friday 26 February.
  - Weeks: 4 + 2 + 3 + 3 + 2 = 14. Hours: 36 + 18 + 27 + 27 + 18 = 126 = 14 × 9.
  - Spring break (Monday 29 March – Friday 2 April) lies inside step 4.
  - The Gantt month cells match every date range.
  - The dates are the same as on deck slide 06 and in v3.
- **Professor's review notes.**
  - "cases" is used for the Dhaka data.
  - Dengue risk is described as proportional to the predicted mosquito population.
  - The MINN learns the temperature and mosquito models by moment matching.
  - Publishing a paper is mentioned in §7.3.
  - The only risk listed is the absence of mosquito data; the limited-time risk has been removed.
  - "BSDE" and "guessed" appear nowhere: not in the md, pdf or docx, nor in `make_figures.py`, `build_opening.py` or the slide.
- **Figures match their captions.**
  - Fig. 1: weekly bars, with gray bars for weeks that have missing days.
  - Fig. 3: seed 1, 200 runs, 2.5–97.5%.
  - Fig. 4: one run, hourly minimum to maximum.
  - Fig. 5: gray for the fitted years, red for 2024.
- **Deck 'obs' block.** The method is the S03 `day_night_plot` method (daily part = seed-1 band runs, joined linearly between day centres, plus B = ε_d sin 2π(t + φd), with ε_d stepped hourly from rng seed 1), extended to all 1,096 days and all 200 runs. The code is identical to `make_figures.py` Fig. 4, and both scripts assert the same four pairs. The slide notes agree with the slide and the code.

## Problems

| # | Location | Exact text | Why | Severity |
|---|---|---|---|---|
| 1 | proposal.md l.53 (Objective 2), l.210 (Step 2), Table 5 row "Step 2: MINN for temperature", §7.4 stage 2 | "Build a MINN that learns the temperature and mosquito models … first for the temperature model and then for the temperature-driven mosquito model." / "The network will first learn the temperature model and then the temperature-driven mosquito model." | 1. The MINN is said to learn the mosquito model, but it comes *before* the mosquito model (step 3) in the objectives, the steps and the schedule. 2. No time is budgeted for the MINN on the mosquito model: the schedule row says "MINN for temperature", and stage 2 is "complete when the network reproduces … the temperature model". 3. The professor's notes (§4) say the network is trained by the temperature-and-mosquito model once the temperature work is done. This is the same open question as Q-a in `prof_review_tracker.md` and report 80 K1, and it is still unresolved in the document. Either schedule "MINN for the mosquito model" (for example inside step 4), or reorder and reword so that the plan holds together. | should-fix (Anusha to decide, Q-a) |
| 2 | proposal.md l.79, Importance, "Burden of dengue" | "In 2023, 321,179 people in Bangladesh were hospitalised with dengue and 1,705 died" | The professor asked for "cases", not admissions or hospitalisations (notes §3). The Introduction (l.18) says "321,179 reported cases" for the same figure, so the two passages disagree. Suggestion: "In 2023, Bangladesh reported 321,179 dengue cases and 1,705 deaths, the worst year on record". | should-fix |
| 3 | docs/02 §5 table vs proposal Table 3 and slide 18 | docs/02: model "27.46 / 31.40 / 23.49 / 3.94 °C"; proposal: "27.09 / 31.01 / 23.15 / 3.93" | The new Table 3 values come from a different computation (200 runs, the S03 band seed, every day). They are not recorded in `docs/` or in any step-box output (`figures/S03_temperature_check/one_wave/results.json`). They exist only as asserts in two build scripts (`document/build/make_figures.py` and `build/build_opening.py`), and the code is duplicated in both. Under CLAUDE.md ("check every number in docs/ against outputs") and DECISIONS P8 (new work in step boxes), the stale docs/02 §5 row and the missing saved output should be dealt with. Update docs/02 §5, or add the comparison to S03 `results.json`. | should-fix |
| 4 | proposal.md l.18 | "Dengue has been reported in Bangladesh every year since 2000, with a rising trend (Hasan et al., 2024)." | Hasan et al. (2024) cover 2000–2022. "Since 2000" implies up to the present. The verified v3 said "every year from 2000 to 2022". | minor |
| 5 | proposal.md l.52 and l.82 | "The model combines a seasonal component…" / "The MINN combines equation-based models with neural networks." | The brief asks for no "combine/combined". These two uses are not about combining the temperature and mosquito models (the professor's point), but they break the literal rule. Suggestions: "consists of", "joins" or "brings together". | minor |
| 6 | proposal.md l.79 | "(DGHS; Hasan et al., 2025)" | "DGHS" is cited as a source, but there is no DGHS entry in References. This was already the case in v3. | minor |
| 7 | proposal.md Eq. (1), Eq. (2), Eq. (6) | θ(T) (development rate), θ_m(t), θ_d(t) (phase), "a neural network with parameters θ" | The symbol θ has three meanings in one document. The text notes the clash for A but not for θ. A different symbol for the network parameters (for example w) would avoid confusion. | minor |
| 8 | proposal.md l.105, l.203, l.347 (Lenz et al., 2027) | "Lenz et al. (2027)" | `references/README.md` and tracker R-F2 give 2026 (online 2026, volume dated 2027). This is consistent within the proposal and the deck, but not with the repo records. It was already noted in report 80. | minor |
| 9 | proposal.pdf pp. 7–8 | Table 2 | The table breaks across the page: the last two rows (σd, φd) are on page 8. | minor |
| 10 | Figures 3, 4 and 5 (legends) vs text and captions | legend "real daily mean", "real daily range"; captions and text say "observed" | Mixed wording between the figures and the text. Slide 18 has the same mix ("model versus observed" in the title, "real" on the cards). | minor |
| 11 | Table 5, Fall row | "Topic finding · 21 Aug – 20 Sep 2026 · 4" | That span is 31 days (about 4.4 weeks). This is harmless because Fall has no hours, but it is inexact. | minor |
| 12 | build_opening.py 'obs' comment, slide 18 notes | "Same method as the S03 day-night figure (day_night_plot)" | The method is the same. The random numbers are not, because S03 draws one scalar path starting in May 2023 and the deck draws 200 paths from day 0. The hourly run on slide 18 is therefore not the same path as `figures/S03_temperature_check/one_wave/day_night.png` on overlapping dates. This is fine as long as no one claims the plots are identical. | minor (note only) |
| 13 | proposal.md l.255 | "Each result is checked by an independent verifier before it is saved, and a tracker records every request of the advisor and its status." | This is internal housekeeping. The stored preference for the senior-audience deck is not to include such details. It is acceptable in a software-methodology section, but it could be cut. | minor |

## Summary

- Must-fix: none.
- Every number, equation and claim checked is correct against the repo, the asserts pass, and the deck builds and clicks through with no errors.
- Should-fix:
  - #1: the order of the MINN and the mosquito model, and the missing schedule for the MINN on the mosquito model (Q-a).
  - #2: "hospitalised" should be "cases".
  - #3: the Table 3 and slide-18 numbers are not recorded in docs or step outputs, and docs/02 §5 is stale.
- Minor: #4–#13.

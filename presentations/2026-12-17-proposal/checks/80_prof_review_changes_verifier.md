# Verifier report: changes after Prof. Vaidya's deck review (16 Dec 2026)

Scope: `build/slides_draft/*.html` and `build/deck_template_draft.html` (built file `sample/deck_draft.html`), compared with `build/slides_v2/` and `build/deck_template.html`. I only checked the work. I fixed nothing.

## 1. Numbers on slide 18 (03m_temp_heldout.html)

I recomputed everything with `research_steps/S03_temperature_check/step_code.py`, `params_without_test_year` from `figures/S02_temperature_fit/one_wave/results.json`, and the S03 settings. The settings in the manifest match `tracks.yaml`/`track_cfg('one_wave')`: band_runs 200, band_seeds 20, test_year 2024, warmup 365, sin_limit 0.1, dt 1.

| Claim on the slide or in the notes | Recomputed | Verdict |
|---|---|---|
| 87.8% of the 2024 days inside the band | mean of 20 seeds = 87.7596%, which matches results.json (87.76) | OK |
| 20 seeds, 200 runs | 20, 200 | OK |
| 366 days in 2024 | 366 | OK |
| coldest day 14.1 °C | 14.06 °C on 22 Jan 2024 (also the coldest day of all three years) | OK |
| "about half of the missed days are in January 2024" | 24.55 of 44.8 missed days on average = 54.8% | OK ("about half") |
| "without January about 94%" | 93.96% | OK |
| fit used only 2022 and 2023 | test_year = 2024 | OK |

The `held95` block in `build_opening.py` is correct. It uses the S03 step code, `params_without_test_year`, the S03 manifest settings and seed 1, with 2.5 to 97.5 percentiles. The assert checks that seed-1 coverage on 2024 equals `coverage_test_by_seed[0]` (89.62%), and the build passes. The band values stay between 17.9 and 36.7 °C, so they fit the 12 to 40 °C axis. The dashed line at index 730 falls on 1 Jan 2024, which is correct.

Minor problems:
- M1 (minor). The picture shows the band for seed 1 only, which covers 89.6% of 2024. The headline number is the mean of 20 seeds. The notes for slide 17 say "The band shown is from one random seed", but the notes for slide 18 do not. Suggest adding the same line.
- M2 (minor). Notes, slide 18: "This shows the model is not only fitted to the data but can also predict new data." This slightly oversells, because coverage is 87.8% against a nominal 95%. Suggest "…can also predict a year it has not seen reasonably well" or similar.
- M3 (minor). Notes, slide 18: "a cold spell in January 2024". The misses are spread over the whole of January (23 of 38 for seed 1), and almost all of them fall below the band (33 below, 5 above). "a cold January" would be more exact. This is optional.

## 2. Slide 19 (03n_minn_moments.html) against SPINODE (O'Leary, Paulson and Mesbah 2022)

- The four steps match Fig. 1 and Section 2. (i) The data moments are estimated at each t_k. (ii) The hidden physics g(x;θ) is a neural network, shown as "The unknown part of the model". (iii) Uncertainty propagation gives the predicted moments. The slide folds SPINODE's separate step (iv), the neural ODE solver, into this box, which is acceptable. (v) Moment matching with mini-batch gradient descent updates θ. The text is faithful.
- The loss is a fair scalar simple form of SPINODE Eq. (16), L(θ)=Σ_k ‖μ_x(t_k)−μ̂_x(t_k|t_{k−1};θ)‖² + ‖Σ_x(t_k)−Σ̂_x(t_k|t_{k−1};θ)‖². The credit is given as "Adapted from", so it is not misattributed. OK.
- The loop arrow runs from box 4 back to box 2 with the label "Gradient descent updates the network until the gap is small". This makes sense and matches the "right" panel of Fig. 1. The geometry is correct: the arrow ends at the centres of boxes 4 and 2.
- KaTeX renders with no errors.

Problems:
- S1 (minor). SPINODE predicts each moment one step ahead from the data moment at t_{k−1} (μ̂(t_k|t_{k−1};θ)). The slide writes μ̂(t_k;θ). This is acceptable as a simplification, but if asked the speaker should know it. Optional: add a line to the notes.
- S2 (minor). The symbols μ̂, μ, σ̂², σ² and θ are not defined on the slide. The notes explain them only in words. That is acceptable for an audience of senior academics.
- S3 (should-fix). Notes, slide 19: "One option is a moving window over the days, as in our 31-day data band." The "31-day data band" is internal jargon and appears on no slide. Rephrase, for example "a moving window of about a month around each day".
- S4 (minor). Notes, slide 19: "2 Neural network: it stands for the unknown part of the stochastic model." Nothing says what that unknown part will be for our models. A committee member may ask. Suggest preparing a one-line answer in the notes.

## 3. Text rules

### "combine/combined" left in the drafts or the template (must-fix, by the stated rule)

- C1 (must-fix). `build/deck_template_draft.html`, line 261, `NOTES[1]`: "'[1:30] Abstract … 4 the temperature and mosquito models combined to predict the mosquito population. …'". This is the notes entry for the removed Abstract. The code never reaches it, because goPage skips page 1, but it is still in the template and in the built file. Delete the entry or replace it with an empty string.
- C2 (must-fix). `build/slides_draft/06_time_budget.html`, JS comment in `SLIDE_INIT["tb"]`: "mosquito model 1 - 21 Mar (28-31); combined models 22 - 28 Mar and 5 - 18 Apr …; report and presentation 19 Apr - 2 May". This is not shown on screen, but it breaks the rule, and the built HTML contains it. Change it to "final results … paper, report and presentation".

### "admission"
None is left in the drafts, the template, the notes or the built deck. OK.

### "guessed", "BSDE"
None found. OK.

### Colons and semicolons in visible text
The new and changed visible text has no colons or semicolons in sentences. The only colons are in titles ("Preliminary result: …", "Proposed method: …") and in the unchanged "If time allows:" label, which are accepted. The notes keep the deck's usual "Label: …" style and some semicolons, for example slide 19 "…data moments; gradient descent…". This is consistent with the existing notes, so I am not flagging it.

### Tense, jargon, grammar and spelling
Proposed work is in future tense on slides 8, 9, 12, 19, 20 and 22. Spelling check: no unknown words in the changed slides, apart from proper names and pre-existing British spellings (Summarise, Visualise). Grammar is fine.
- G1 (minor). Slide 8: the solution sentence breaks as "…random life events. A / Math-model Informed…", leaving a lone "A" at the end of the line at 1920x1080. Optional fix: a non-breaking space after "A".

### "Cases" wording
- W1 (minor). The professor asked for "cases" (meeting notes §3: "dengue cases reported in hospitals"). The drafts mostly say "hospital cases": the Dhaka film legend, the total, the weekly label, Data slide "Dengue hospital cases", and Objectives "Dhaka's hospital cases". Feasibility says "dengue case counts" and the Data card says "Daily dengue cases". This is acceptable, but it is mixed. Consider one form throughout, either "dengue cases" or "reported dengue cases".

## 4. Consistency across slides

- K1 (must-fix before finalizing; contradicts the meeting notes). The professor said (notes §4): "after the temperature work there is one model of temperature and mosquitoes together, and the neural network is trained by that model". Several parts of the draft do not tell that story:
  - Time budget, row 2: "MINN for temperature" (4 weeks, Jan to Feb) is scheduled before row 3, "Mosquito model" (Mar). A network trained by the temperature-and-mosquito model cannot be trained before the mosquito model exists.
  - Objectives: step 2 is "MINN: Build a MINN that learns the temperature and mosquito models by moment matching", but it comes before step 3, "Mosquito model". The same order appears in the progress strip on slide 14, in Software (Step 2 MINN, Step 3 Mosquito model) and in the time budget.
  - Objectives notes: "a neural network trained by the temperature model and then the mosquito model". Slide 19 notes: "We will use it first for the temperature model and then for the temperature-driven mosquito model." Both describe two stages one after the other, not one model "together".
  - Slide 8 (the pipeline Temperature → Mosquito → MINN) and the Background card match the professor's version.
  This is already listed as open question Q-a in `prof_review_tracker.md`. It must be settled with Anusha, and then the step order, the time-budget row and both sets of notes should be made to agree.
- K2 (should-fix). Slide 20, Software overview: the bypass arrow still runs from Step 1 (Temperature model) over the top to Step 4 (Final results), and no arrow joins Step 2 (MINN) to Step 3 (Mosquito model). These are the old "combined models" links. Under the new story, temperature drives the mosquito model and the MINN is trained by both, so this arrow layout no longer matches slide 8.
- K3 (should-fix). Data slide notes (slide 13): "In the later steps, the year 2024 will be kept aside as a test year." Slide 18 already shows 2024 held out as a preliminary result. Reword, for example "2024 is kept aside as a test year (slide 18) and will be again in the later steps".
- K4 (minor). The research question on slide 8 ("…change the mosquito population in Dhaka?") does not mention dengue risk. The general objective on slide 9 and the proposed solution both now include "dengue risk". This is acceptable, since dengue risk is taken as proportional, but check that it is intended.
- K5 (minor). Importance (slide 11): "It is the first step toward predicting dengue risk in Dhaka." Feasibility, practical impact: "Will lay the groundwork for dengue risk prediction in Dhaka." The proposal now predicts a proportional dengue risk itself. This still reads acceptably, but it slightly understates the new scope.
- K6 (minor). References slide 24, item 6: the tag for O'Leary et al. is "Mean and spread". Slides 9, 12 and 19 now say "moment matching". Optional: change the tag to "Moment matching".
- Numbering: title 1, outline 2, then data-num 3 to 25 in a row with no gaps or repeats. The displayed numbers in the click test matched (1…25 forward, 24…1 back). OK.
- References: every paper named on a slide appears on slide 23 or 24: WHO 2025, Vasilakis 2011, Lambrechts 2011, Carrington 2013, Mordecai 2017, Sharmin 2015, Islam 2021, Vaidya and Wang 2022, Alaton 2002, Benth and Šaltytė-Benth 2005, Allen 2017, Lenz et al. 2027, O'Leary, Paulson and Mesbah 2022. OK. Note, outside this review: `docs/00_professor_requests_tracker.md` R-F2 gives Lenz et al. as 2026, but the deck says 2027. This was already like this before the review, but check that the year is the same everywhere.

## 5. Template leftovers from the removed Abstract (minor, cleanup)

- T1 (minor). `deck_template_draft.html` still contains the `#abstract` CSS (lines 39–46), the `drawAbstract` function (lines 279–309; it reads `#abscv`, which no longer exists, but nothing calls it), and the `if(p===1){… show(['abstract']) …}` branch in goPage, which can no longer be reached. None of this causes an error. Removing it, together with C1, would leave no trace of the Abstract.
- T2 (minor). `build/check_slide_text.py` still lists `#abstract` among the blocks it checks, and it reads `opening_template.html`, not the deck template. It does not check the new slides.
- T3 (info). Title slide: the committee members, Prof. Barbara A. Bailey and Prof. Parag Katira, were added at the professor's request (meeting notes §2). The layout looks clean at 1920x1080. The repo has no other record of the committee names or departments, so Anusha should confirm them. The title notes do not mention the committee (optional).

## 6. Click-through test

Build: `SLIDES_DIR=slides_draft python build_opening.py deck_template_draft.html deck_draft.html`. It ran without errors: total 188187, 8 missing days, largest week 8059. All asserts passed, including the new held95 assert.

Playwright, Chromium, 1920x1080: ArrowRight through all pages, with `dhSeek(N-1)` on 'dh', to the Thank-you slide, then ArrowLeft back to the title.
- Page errors: 0. Console errors: 0.
- KaTeX: 0 `.katex-error` elements. The formula on slide 19 renders, and every `[data-tex]` element is rendered.
- Forward order of slide ids: (title) → (outline) → gd, sp, tm, dh, ns, ps, ob, ju, im, bg, da, tq, tf, pp, tb2, ho, mm, sw, fe, tb, rb, rf, ty. The page skips the removed Abstract in both directions.
- Visual check of the end states of slides 1, 8, 9, 18, 19, 20, 21 and 22: no overlap or clipping. On slide 8, the bottom of the pipeline sits close to the SDSU wordmark but does not touch it.

## Summary by severity

- Must-fix: C1 ("combined" in the dead Abstract notes entry of the template), C2 ("combined models" in the JS comment of the time budget), K1 (the order of MINN and mosquito model, and "MINN for temperature", contradict "trained by the temperature and mosquito model together"; settle with Anusha, open question Q-a).
- Should-fix: K2 (the Software arrows still show the old combined flow), K3 (the Data notes say 2024 "will be" held out, but slide 18 already did it), S3 ("31-day data band" jargon in the slide 19 notes).
- Minor: M1, M2, M3, S1, S2, S4, G1, W1, K4, K5, K6, T1, T2, T3.
- Every number on slide 18 is correct, and the SPINODE description and loss are faithful.

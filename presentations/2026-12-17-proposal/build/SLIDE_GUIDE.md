# Guide for building slides 5 onwards (agents read this first)

Proposal talk, COMP 797, Anusha A. Karve, advisor Prof. Naveen K. Vaidya, SDSU, 17 December 2026 (shown to the professor 15 Dec 10:00).
Repo root: /home/claude/sdsu-research-2026-2027. Read: CLAUDE.md, START_HERE.md §2, notes/proposal/PROPOSAL_RULES.md, notes/proposal/content_map.md, DECISIONS.md P30–P34, notes/proposal/literature_review.md.

## Anusha's hard rules (do not break)
- Put nothing on a slide that is not true to the repo or to Anusha's notes. Every sentence must have a source (doc, data file, results.json, DECISIONS, a paper in literature_review.md). Keep a table per slide: text | source.
- Very few words. No paragraphs on slides. A title + at most 3 short lines, or a picture with short labels. Detail goes in the speaking notes (data-notes), not on the slide.
- No extra notes, captions, headers, footers or remarks (H2). No section label at the top of the slide.
- Tense: what was done before the proposal = past ("I fitted…"); the plan = future ("We will…"). "I" = Anusha's own work, "we" = Anusha and the professor.
- Words: say "predicted", never "guessed"; never write the old method name (B S D E); temperature equations in sin/cos form; MINN = Math-model Informed Neural Network.
- Only ONE result in the whole deck: step 1 (slide 16). Every other step is method only, no results, no numbers from runs.
- No dengue in steps 1–4; dengue is step 5, only if time allows (appears only in Objectives, Development stages and the Gantt chart).

## The step plan (Anusha's handwritten notes, DECISIONS P34) — use exactly this
1. Stochastic temperature model (Dhaka daily mean temperature: seasonal sin/cos part + random part).
2. MINN for the temperature model (loss = model + data; also a moment version, as in the SPINODE paper).
3. Stochastic mosquito model, without dengue. No MINN in this step.
4. Temperature and mosquito models combined to predict the mosquito population. We have no mosquito count data.
5. Dengue, only if time allows.

## Slide list (number, file name, title idea, what it shows)
5  05_life_cycle — Temperature drives the mosquito life cycle — simple diagram: egg → larva → pupa → adult, temperature changes development, survival, egg laying, biting (Mordecai 2017; Vaidya & Wang 2021).
6  06_gap — title is the question "How does day-to-day randomness in temperature change the mosquito population?" — the gap: mosquito models use smooth (seasonal) temperature; the day-to-day randomness is left out.
7  07_approach — Our approach — one linked flow of the 4 steps (boxes/arrows), same words as the Abstract.
8  08_general_objective — General objective — one sentence.
9  09_specific_objectives — Specific objectives — steps 1–4 as objectives, step 5 dashed "if time allows".
10 10_why_randomness — Why randomness matters — reason in words (lab evidence: fluctuations change mosquito traits, Lambrechts 2011, Carrington 2013); no numbers from our runs.
11 11_why_dhaka — Why it matters for Dhaka, and what is new — burden (cite only verified sources from literature_review.md), what is new (random temperature driving a mosquito model + MINN for Dhaka).
12 12_known — What is known — short groups from literature_review.md.
13 13_previous — Previous approaches and ours — the five groups vs ours (table-like, short words).
14 14_data — Data — sources (dengue: "DGHS dengue press releases"; temperature: "historical weather data for Dhaka"), 1 Jan 2022–31 Dec 2024, daily mean/max/min temperature, 8 days without dengue data, NO mosquito counts. Check every fact in figures/S01_data and data/README.md.
15 15_step1_model — Step 1: the stochastic temperature model — the equation in sin/cos form, built term by term (KaTeX via data-tex), labels in words. Use docs/02 and research_steps/S02 for the exact form; two-waves version.
16 16_step1_result — Step 1: it covers the data — THE ONE RESULT: real daily temperature with the model's 95% band; "94.4% of real days fall inside the model's 95% band" (figures/S03_temperature_check/two_waves results / bands.csv; check). Interactive or static chart drawn from window.D (D.temp daily temperatures, D.season seasonal parameters); simulate the band in the browser only from saved parameters (figures/S02_temperature_fit/two_waves/results.json params_all_years) — or precompute in the builder.
17 17_step2_minn — Step 2: MINN for the temperature model — method only: network takes time, outputs temperature; loss = model + data; moment version (SPINODE). Diagram.
18 18_step3_mosquito — Step 3: the stochastic mosquito model — equations from docs/04_mosquito_model.md (aquatic A, adults M), temperature-dependent rates, random part; no dengue, no MINN. Method only.
19 19_step4_combined — Step 4: temperature and mosquito models combined — method only: step 1 temperature drives step 3 model → predicted mosquito population; no mosquito counts, so say how it will be checked (e.g. against the model with smooth temperature, and literature ranges — only if supported by docs).
20 20_research_fields — Research fields — stochastic differential equations, mathematical biology / population dynamics, scientific machine learning (equation-informed neural networks), epidemiology.
21 21_tools — Software methodology: tools — Python (check the repo: NumPy, SciPy, PyTorch, Matplotlib, Jupyter/Colab), Git/GitHub.
22 22_workflow — Software methodology: workflow — step boxes (research_steps/, run.py), notebooks, each result checked by a verifier and a supervisor (DECISIONS H3), version control.
23 23_feasibility — Can it be done? — data in hand, laptop is enough (check docs), steps 1–4 already set up; risks and fallback: temperature data provider to be confirmed; dengue data are hospital admissions; no mosquito counts; if time is short we stop after step 4.
24 24_time_budget — Time budget — planned weeks/hours per step (Spring 2027 semester: Jan–May 2027; Anusha graduates Spring 2027). Mark nothing as fact; it is a plan.
25 25_stages — Development stages — steps 1 → 2 → 3 → 4 → (5), what each delivers; expected outcomes (code, written report/thesis).
26 26_gantt — Gantt chart — Jan–May 2027 bars for steps 1–4, writing; step 5 dashed (if time).
27 27_references — References — key papers from literature_review.md, short style (Author et al. year, journal). Only verified ones.
28 28_acknowledgements — Acknowledgements — Prof. Naveen K. Vaidya; committee members; nothing invented (no names we do not have).

## How to write a slide file
One file per slide in presentations/2026-12-17-proposal/build/slides/, e.g. 05_life_cycle.html:

```html
<section class="slide" id="s05" data-num="5" data-notes="[1:00] Speaking notes, point-wise, with x/y axes for any chart, and sources.">
 <h2 class="st">Slide title</h2>
 <div class="body s20"> ... </div>
 <img class="wm" src="__WORDMARK__" alt="SDSU, San Diego State University">
</section>
<script>window.SLIDE_INIT["s05"]=function(el){ /* optional: draw a chart or start a calm animation when the slide opens */ };</script>
```

- Sizes: only classes s40 (titles, 40 pt), s20 (body, 20 pt), s16 (labels, 16 pt), s12 (source line, 12 pt). In SVG/canvas use the same sizes (16 pt = 2.97 % of slide height, 20 pt = 3.71 %).
- Colours: black #2D2926 text, SDSU red #A6192E accent only, gray #5f6264 secondary text, #8A8D8F lines. White background. No gradients, no icons, no stock images, no shadows.
- Equations: `<span data-tex="..."></span>` (add data-display="1" for display style). sin/cos form only.
- Shared classes (see the CSS in opening_template.html): .st title, .body content area (left 6cqw, right 6cqw, top 28cqh, bottom 15cqh), .wm wordmark, ol.nums with <span class="n">1</span>, .box, .later (dashed), .red, .gray, .src.
- Motion: at most one calm build per slide (fades ≤ 0.5 s, ≤ 8 px); respect reduced motion; nothing flashy.
- Data available in JS: window.D (D.temp = 1096 daily mean temperatures from 1 Jan 2022; D.weekly; D.season = two-waves seasonal parameters T_m, eps_1, phi_1, eps_2, phi_2; seasonal(t) = T_m + eps_1 sin(2π/365 (t+phi_1)) + eps_2 sin(4π/365 (t+phi_2)), t = 0 on 1 Jan 2022). If you need more data, add it in build/build_opening.py (only from saved repo files) and say so.

## Check your own work before finishing
- `python presentations/2026-12-17-proposal/build/preview_slides.py /tmp/<you> <first> <last>` and LOOK at every screenshot (Read tool): nothing clipped, overlapping, or tiny; consistent with slides 2–3 (title position, wordmark).
- `python presentations/2026-12-17-proposal/build/check_slide_text.py` (spelling; add real project words to its PROJECT_WORDS only if correct).
- Write presentations/2026-12-17-proposal/checks/sources_slides_<first>-<last>.md: for every line of text on your slides: text | source (file and line/key) | true?
- Do not edit other agents' slide files, the opening slides (title, abstract, outline, opening), DECISIONS.md, or git. Do not commit.

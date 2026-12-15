# Brief: Software methodology slide (review loop)

## The talk
- Anusha A. Karve, MS proposal (COMP 797, Computational Science, San Diego State University), advisor Prof. Naveen K. Vaidya.
- Title: "Data-Driven Stochastic Mosquito Dynamic Model for Predicting Dengue Risk".
- Audience: a senior academic committee (mathematics, computational science, mathematical biology). Very important presentation, 17 Dec 2026; shown to the advisor 15 Dec 10:00.
- Plan (DECISIONS P34): step 1 stochastic temperature model for Dhaka (done: fitted and checked); step 2 a MINN (Math-model Informed Neural Network) for the temperature model; step 3 a stochastic mosquito model (aquatic + adult, no dengue); step 4 the temperature and mosquito models combined to predict the mosquito population (no mosquito count data exist). Dengue only if time allows. Steps 2–4 are the proposed work (first trial versions exist, nothing from them is shown).

## The deck
- One interactive HTML deck. Slide file: presentations/2026-12-17-proposal/build/slides_v2/04_software.html (one `<section class="slide" id="sw">` plus a script with window.SLIDE_INIT["sw"] and window.SLIDE_STEPS["sw"] = {count, show(el,k)}; each click/arrow advances k).
- Build: `cd /home/claude/sdsu-research-2026-2027 && SLIDES_DIR=slides_v2 python presentations/2026-12-17-proposal/build/build_opening.py deck_template.html deck.html` → presentations/2026-12-17-proposal/sample/deck.html.
- Screenshots: open deck.html in Playwright (python, chromium, viewport 1920×1080), press ArrowRight 3 times to reach slide 4, then ArrowRight once per build step; screenshot each step. Check no element overflows (scrollHeight/scrollWidth).
- Style: white background, SDSU red #A6192E accent, black #2D2926, grays #5f6264 / #8A8D8F; fonts Source Serif 4 (titles) and Source Sans 3; size classes s40, s20 (main text, ~20 pt), s16 (smallest allowed), on a 16:9 stage with cq units. SDSU wordmark lower right (keep).

## Rules (Anusha's, strict)
- Professional, plain words for a senior academic audience. No internal project jargon (file names like tracks.yaml/run.py, folder codes like S02, labels like "old equation", "track", "step box") and no housekeeping details (settings files, archiving, "runs automatically").
- Detailed and interactive, not a plain PowerPoint slide; but few words, no paragraphs.
- Never write "BSDE". Say "predicted", never "guessed".
- Tense: what was done is past; the plan (steps 2–4) is future.
- No extra notes, captions or remarks on the slide.
- Every claim must be true for the repo (/home/claude/sdsu-research-2026-2027: research_steps/, requirements.txt, docs/01, docs/02, docs/04, tools/build_step_notebooks.py). Temperature model = the one-wave model (docs/01 Eqs 1–5).
- Verified facts available: pandas reads the data (1,096 days, 1 Jan 2022–31 Dec 2024, daily mean/max/min temperature, dengue hospital admissions); step 1 fitted by least squares (np.linalg.lstsq) and simulated by Euler–Maruyama, 95% band from 200 random runs (result: 93.2% of real days inside); MINN in PyTorch, 3 hidden layers × 32 units, tanh, Adam, loss = model part + start part + data part, checked with error plots and t-tests (SciPy); mosquito model in NumPy: aquatic and adult stages, random births/maturation/deaths, temperature-dependent rates, 1-hour step; step 4 runs the same mosquito model with random and with smooth temperature; figures in Matplotlib; Jupyter notebooks run in Google Colab; Git and GitHub.

## Anusha's corrections for this slide (15 Dec, 01:05–01:06), highest priority
- The slide is the PROPOSED methodology: every line in future tense, "We will use <tool> to …".
- Say what each tool will be used for in this project, tool by tool.
- No run details or results on this slide (no "200 random runs", no 93.2%, no layer sizes, no counts or settings).

## Loop protocol
- Critics write critiques only; they never edit the slide. Each critique ends with exactly one line: `VERDICT: AGREE` or `VERDICT: CHANGES NEEDED`.
- The doer fixes every point it accepts and explains briefly any point it rejects (with reason); the critic may accept the reason.
- Record each round in checks/loop_software_log.md (append: round, who, points, decision).

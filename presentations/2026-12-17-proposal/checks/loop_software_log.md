
## Round 0 (doer)
- Backed up the slide to build/archive/04_software_before_loop.html.
- Applied Anusha's two instructions (via coordinator): every panel line is "We will use <tool> to ..." (future tense, proposed methodology); no run details, settings, counts or results on cards or panels.
- Step 4 panel rewritten (drive the mosquito model with the stochastic temperature model and predict the population; repeat with smooth temperature to measure the effect of day-to-day randomness).
- Panel widened to full width and moved up; cards kept at original height so chips no longer clip; Data card renamed "Daily Dhaka data" (no date range).
- Screenshots /tmp/loop_sw/k0.png ... k7.png; no overflow.

## Round 1 — Critic 1 (wording and visual design)
Screenshots checked: /tmp/loop_sw/k0–k7. No text clipping found; the points below are about wording, readability and polish.

Wording
1. **One bullet = one tool.** Anusha's "We will use <tool> to …" form is right, but saying the same tool twice in a row reads as filler (pandas ×2, NumPy ×2 in Step 1, NumPy ×2 in Step 4). The rule should be: each panel has exactly one bullet per tool. That keeps her form and makes the slide strictly parallel.
   - Data: "We will use **pandas** to read the daily temperature and dengue admission records into one clean, gap-checked table"
   - Step 1: "We will use **NumPy** to fit the temperature model to the data by least squares and simulate it with the Euler–Maruyama method"
   - Step 4: "We will use **NumPy** to drive the mosquito model with the stochastic temperature model, predict the mosquito population and compare it with the population under smooth temperature"
2. **Step 2, PyTorch:** "train it on the temperature model and the data" is unclear ("train on a model"?). Use: "We will use **PyTorch** to build the neural network and train it on both the temperature model equations and the data".
3. **Step 2, SciPy:** "test its predictions statistically" is vague. Use: "We will use **SciPy** to check its predictions against the data with statistical tests".
4. **Step 3:** "simulate aquatic and adult mosquitoes" → "We will use **NumPy** to simulate the aquatic and adult stages, with random births, maturation and deaths at temperature-dependent rates".
5. **Results, Jupyter line:** "keep its outputs" sounds like housekeeping. Use: "We will use **Jupyter** notebooks in **Google Colab** to run each step and show its code and results together".
6. **Git line:** "GitHub to host the project and its full history online" → "We will use **GitHub** to share the project and its full history".
7. **Overview (k0):** "every stage" does not match the cards, which say "Step". The second bullet is passive and the only line not in "we will" form. Use: "We will write every step in **Python**" / "We will produce every number and figure from code that can be rerun from the raw data".
8. **Heading duplicates:** the Data panel heading is exactly the same as the card ("Daily Dhaka data"), so the panel adds nothing. Panel heading: "Dhaka temperature and dengue data". Card "Models combined" is vague as a label. Card: "Combined models" (the panel keeps "Temperature and mosquito models combined").

Visual
9. **Panel headings are too narrow.** At 21cqw the left headings wrap to 3–4 lines ("From data to predicted / mosquito / population"; "Stochastic / temperature / model"), and "MINN: Math-model…" breaks at the hyphen ("Math-" / "model"), which looks careless. Fix: grid-template-columns 27cqw 1fr (column-gap 2.5cqw), and use a non-breaking hyphen in "Math&#8209;model". Shorten the k0 heading to "From data to prediction".
10. **The flowing arrow does not read.** The red live arrow is about 30 px long with stroke 2.2, and the dash pattern breaks up the arrowhead (it shows as "-ˎ"). From the back of the room it is invisible, so the "flow" interaction is lost. Fix: draw the arrowhead as a separate solid path (no dasharray) or use marker-end, raise the stroke to about 3.5, make the arrowhead about 7 units, and widen the lane column-gap to about 2.2cqw.
11. **k0 opening view looks washed out.** All six cards are at 55% opacity with grey dashed borders, so the first thing the committee sees is a faded, unfinished-looking slide. At k0 (overview) show all cards at full opacity with a thin solid grey border. Fade the cards that are not yet reached only from k1 onward.
12. **The Git bar's dashed line is meaningless and ends in a stray dot** at the far right (about x=1770). Replace the dots with six small commit dots on a thin line, one under the centre of each card above (a commit-graph motif). That shows version control covers every step. At k7 the dots turn red. Change the label to "Git and GitHub · version control for every step".
13. **"Jupyter, Colab" chip:** it is the only chip with a comma. Split it into two chips, "Jupyter" and "Colab" (they fit on one row under Matplotlib).

Checked and fine: future tense everywhere; no run details, counts, settings or results; no jargon; no "BSDE"; s20/s16 sizes; card lift, red fill and chip colour change read clearly; SDSU wordmark kept.

VERDICT: CHANGES NEEDED

## Round 1 — Doer response to Critic 1
1. Accepted: one bullet per tool (Data, Step 1, Step 4 merged into one line each).
2. Accepted: "train it on both the temperature model equations and the data".
3. Partly accepted: the code's t-test compares the network with the stochastic model, not with the data (S07 c8_test: x = stochastic value, y = MINN). Line: "check its predictions against the stochastic temperature model with statistical tests".
4. Accepted: "simulate the aquatic and adult stages, ...".
5. Accepted: "run each step and show its code and results together".
6. Rejected: "share" claims the repository is shared with others, which the repo does not record; "host the project and its full history online" kept.
7. Accepted: "every step in Python"; "We will produce every number and figure from code that can be rerun from the raw data".
8. Accepted: panel heading "Dhaka temperature and dengue data"; card "Combined models".
9. Accepted: heading column 27cqw (gap 2.5cqw), non-breaking hyphen in "Math-model", k0 heading "From data to prediction".
10. Accepted: separate solid arrowhead, stroke 3.5, lane gap 2.2cqw; viewBox now matches the lane's aspect ratio, so arrowheads are not stretched.
11. Accepted: at k0 all cards at full opacity with a thin solid grey border; fading starts at k1.
12. Accepted: commit rail with six dots, each under a card centre; label "Git and GitHub · version control for every step"; rail and dots turn red at k7. Bar height raised to 8cqh to hold the rail above the label.
13. Accepted: "Jupyter" and "Colab" chips split; chip padding reduced so both fit on one row (they did not at the old padding).
Rebuilt; screenshots /tmp/loop_sw/k0-k7.png; overflow check clean on all 8 steps.

## Round 2 — Critic 1 (re-check of revised slide, screenshots k0–k7 and file)
- Points 1, 2, 4, 5, 7–13: all applied correctly. Each panel now has one bullet per tool, all in strictly parallel "We will use <tool> to …" form. Headings wrap cleanly ("Math-model" no longer breaks). The live arrow is now visible, with a solid arrowhead. The k0 view is at full strength. The commit dots sit under the card centres and turn red at k7. Jupyter and Colab are separate chips. No clipping or overflow.
- Point 3 (partly accepted): accepted. "against the stochastic temperature model" is the true comparison and reads clearly.
- Point 6 (rejected): accepted. "host … online" is accurate and professional, and "share" would claim more than the repo records.
- Rules re-checked: future tense on every line; no run details, numbers or results; no jargon or housekeeping; no "BSDE"; wordmark kept.
- Optional polish (not blocking):
  (a) The highlighted red chips almost touch ("PyTorch|SciPy", "Jupyter|Colab"). Raise the .ch column gap from .35cqw to about .5cqw.
  (b) The commit rail sits close to the top edge of the Git bar. A slightly larger top offset (about 2.6cqh) would balance it with the label.

VERDICT: AGREE

## Round 1 — Critic 2 (senior committee member: SDEs, mathematical biology, scientific machine learning)
Checked: slide file, screenshots /tmp/loop_sw/k0–k7, and the claims against S01, S02, S04, S05, S07 step_code.py/README, docs/01, docs/02, docs/04, DECISIONS P34, config (seeds). Rules (future tense, no numbers/results, no jargon, no "BSDE", "predicted") are all met. Critic 1's wording/visual fixes are good. The points below are about technical precision and what a committee will ask.

1. **The flow diagram claims a link that does not exist (most important).** The lane is a single chain Data → Step 1 → Step 2 → Step 3 → Step 4, and at k4 the red live arrow runs from MINN into the Mosquito model. In the plan (DECISIONS P34: "3 stochastic mosquito model without dengue, no MINN"; S04 drives the mosquito model with the Step 1 temperature model, not the network) the MINN feeds nothing downstream. A committee member will ask at once: "How does the neural network's output enter the mosquito model?", and there is no answer. Fix the arrows to show the real dependencies:
   - remove the arrow between Step 2 and Step 3 (leave a plain gap);
   - add a curved arc above the cards from Step 1 to Step 4, lit red together with the Step 3 → Step 4 arrow at k5 (Step 4 uses the stochastic temperature model and the mosquito model);
   - optional: at k3, a thin arc from Data to Step 2 (the network also trains on the data).
   Keep Data → Step 1, Step 1 → Step 2, Step 3 → Step 4, Step 4 → Results.

2. **Step 2, PyTorch line: training a network "on" an SDE needs one more word.** An SDE has no single solution, so "train it on the temperature model equations" invites "on which realisation?". The code answers this: Part A forces the drift (so, for these linear equations, the network learns the expected temperature), and Part B learns the mean and the variance (moment equations and moment matching). Say so. Replace with:
   "We will use **PyTorch** to build the neural network and train it to predict the mean and spread of the stochastic temperature, using both the model equations and the data"

3. **Step 2, SciPy line: "against the stochastic temperature model" is unclear, and "statistical tests" claims more than a t-test can show.** A deterministic prediction cannot be compared with a random model. It is compared with that model's mean (S07 Part C: x = the exact mean, and in a second row the real data). The Welch t-test only finds an average shift. Replace with:
   "We will use **SciPy** to test for systematic differences between its predictions and both the mean of the stochastic temperature model and the data"

4. **Step 1 line: be exact about what least squares fits, and say why we simulate.** Least squares (lstsq) fits the mean and seasonal wave. The pull-back rates are a regression through the origin on the discretised equation, and the noise strengths come from the residual spread (docs/02 Eqs 9–11). "Fit the temperature model by least squares" sounds as if the whole SDE were a curve fit. Also, a single Euler–Maruyama path tells us little: the purpose is many sample paths, for bands. Replace with:
   "We will use **NumPy** to estimate the model parameters from the data by least-squares regression and simulate many sample paths of the stochastic equations with the Euler–Maruyama method"

5. **Step 3 line: say what kind of stochastic model it is.** A specialist will ask: "Is this a continuous-time Markov chain (Gillespie) or a diffusion approximation?" In the repo it is the SDE (diffusion) approximation built from the four events (docs/04 §1, "Allen's method"; S04: λ1–λ4 with √λ dW terms). "Births" is also imprecise: the event is egg laying into the aquatic stage. Replace with:
   "We will use **NumPy** to simulate the aquatic and adult stages as stochastic differential equations built from random egg-laying, maturation and death events (Allen's method), with temperature-dependent rates"
   (If it does not fit on three lines, drop "(Allen's method)" and say it aloud.)

6. **Step 4 line: name the real comparison, which is the separation of the two sources of randomness.** "Compare it with the population under smooth temperature" undersells the design and is not exact: in the code the smooth run also switches off mosquito noise. The planned design (S05, the professor's 10 Dec request) switches temperature randomness and mosquito-event randomness on and off separately. A committee in stochastic modelling will value this most. Replace with:
   "We will use **NumPy** to drive the mosquito model with the stochastic temperature model, predict the mosquito population, and switch the temperature and mosquito randomness on and off to measure how much each changes the population"

7. **Missing: validation, the first question at any proposal with no mosquito counts.** The slide never says how each piece will be checked. Add a third Overview bullet (true for the repo: temperature against the data, MINN against the exact mean and the data, mosquito model against its deterministic version):
   "We will check each model against the data where data exist, and against the model's deterministic version where they do not"

8. **Reproducibility of stochastic results: mention fixed random seeds.** For Monte Carlo work, "code that can be rerun" is reproducible only with fixed seeds, which the project uses (config: seeds for every random step). Replace Overview bullet 2 with:
   "We will produce every number and figure from code with fixed random seeds, so every result can be rerun from the raw data"

For the speaker notes, not the slide (likely hard questions, so Anusha can prepare short answers):
- the seasonal drift has a cot θ term that is singular where sin θ = 0 (April/October); the code bounds |sin θ| from below (docs/02 §4);
- Euler–Maruyama with √λ diffusion can step below zero; the code clips at zero;
- the t-test treats nearby days as independent, so the p-values are optimistic (S07 README Part C);
- "How is a MINN different from a PINN?"

Checked and fine: future tense on every line; no counts, settings or results; no internal labels; no "BSDE"; "predicted" not needed here; Data line (pandas, missing-day check) matches S01; Matplotlib, Jupyter/Colab, Git/GitHub lines are accurate.

VERDICT: CHANGES NEEDED

## Round 1 — Doer response to Critic 2
1. Accepted: Step 2 -> Step 3 arrow removed; arc above the cards Step 1 -> Step 4 (red with Step 3 -> Step 4 at k5); arc below the cards Data -> Step 2 (red with Step 1 -> Step 2 at k3). At k4 no arrow is lit (the mosquito model alone).
2. Accepted in short form (2-line limit): "train the network on the model equations and the data to predict the mean and spread of temperature" (S07 Part A learns the expected path from model + data; Part B the mean and variance; P34 "loss = model + data; moment version").
3. Accepted: "test its predictions for systematic differences from the model mean and the data" (S07 Part C rows x = exact mean and x = real data).
4. Accepted, shortened: "estimate the parameters by least squares and simulate many Euler–Maruyama sample paths" (lstsq for the wave; regression through the origin for the rates; both least squares).
5. Accepted, shortened: "simulate aquatic and adult mosquitoes as stochastic equations of random egg-laying, maturation and death"; "Allen's method" left for speech; temperature dependence moved to the panel heading "Temperature-driven stochastic mosquito model".
6. Accepted (S05 switches temperature randomness and mosquito-event randomness on and off with the S04 model): "predict the mosquito population, switching temperature and mosquito randomness on and off".
7. Accepted: Overview bullet "We will check each model against the data where data exist, and against its deterministic version where they do not".
8. Accepted, merged into Overview bullet 1: "We will write every step in Python, with fixed random seeds so every result can be rerun from the raw data".
Speaker-note questions passed on for the notes (not on the slide).
Every bullet is at most 2 lines at 20 pt; overflow check clean on k0-k7; screenshots /tmp/loop_sw/k0-k7.png.

## Round 2 — Critic 2 (re-check of revised slide, file and screenshots k0, k3, k5; arrow logic checked in the script)
1. Arrows: fixed correctly. No arrow between Step 2 and Step 3. The arc from Step 1 to Step 4 lights up with Step 3 → Step 4 at k5. The arc from Data to Step 2 lights up with Step 1 → Step 2 at k3. No arrow lights up at k4. The diagram now matches DECISIONS P34 and S04: the MINN feeds nothing further, Step 4 uses the Step 1 temperature model, and the mosquito model takes no data. Accepted.
2. PyTorch line ("train the network on the model equations and the data to predict the mean and spread of temperature"): accurate for S07 Parts A and B, and it answers "which realisation?". Accepted.
3. SciPy line ("systematic differences from the model mean and the data"): matches S07 Part C (x = exact mean; x = real data) and claims no more than a t-test shows. Accepted.
4. Step 1 line: "least squares" is true for the wave and for the rates, and "many Euler–Maruyama sample paths" states the Monte Carlo purpose. Accepted.
5. Step 3 line, with the heading "Temperature-driven stochastic mosquito model": names the event structure. Leaving "Allen's method" for the talk is fine. Accepted.
6. Step 4 line: separating the two sources of randomness is now stated. Accepted.
7. Validation line in the Overview: true for the repo, and it answers the expected "no mosquito counts" question. Accepted.
8. Fixed seeds merged into Overview bullet 1: accepted.
Whole slide: future tense throughout; no numbers, settings or results; no internal labels; no "BSDE"; no clipping seen; wordmark kept.
Optional polish (not blocking): the Step 4 panel no longer says in words how the two models are joined; the arc shows it. If space allows, use: "We will use **NumPy** to drive the mosquito model with the stochastic temperature model and predict the population, switching each source of randomness on and off".

VERDICT: AGREE

## Round 2 — Doer (optional tweaks)
- Critic 2's optional Step 4 wording tried: it renders on 3 lines at 20 pt, breaking the 2-line limit, so it was not kept. Step 4 stays: "We will use NumPy to predict the mosquito population, switching temperature and mosquito randomness on and off" (2 lines).
- Critic 1's tweaks applied: chip gap .5cqw (Jupyter and Colab still on one row); commit line and dots moved down to 2.6cqh; Git label moved down slightly (bottom .4cqh) to keep clear of the dots.
- Rebuilt; screenshots /tmp/loop_sw/k0-k7.png; overflow check clean on all 8 steps.

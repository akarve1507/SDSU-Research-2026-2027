# 78 Software slide, final verifier (fresh context, 15 Dec)

Slide: build/slides_v2/04_software.html. Deck rebuilt (`SLIDES_DIR=slides_v2 ... build_opening.py`). Screenshots of every step: /tmp/verify_sw/k0.png ... k7.png (viewed one by one, plus k126.png).

What I checked:
- Navigation: ArrowRight goes through k0 to k7 in order. ArrowLeft goes back k7 to k0, then to the previous slide (Outline, no. 3). ArrowRight from the Outline lands on k0. A left click on an empty area moves forward one step, and a right click goes back one step or one slide. A click on a card or on the Git bar jumps to its step (card 5 gave k5, card 2 gave k2, Git gave k7, card 3 gave k3), and the next blank click goes on from that step (k3 to k4). This slides_v2 build holds only this one slide, so ArrowRight at k7 stays on k7, which is correct. The jump back from a later slide to k7 (`goPage(p,true)`, sub = count) is correct in the code.
- No console errors or page errors. All three fonts loaded (Source Sans 3 400/600, Source Serif 4 600). The scrollHeight/scrollWidth check found no overflow at any of the 8 steps.
- Arrows in the script match the DECISIONS P34 plan: Data→1, 1→2, 3→4 and 4→Results; an arc from 1 to 4 above the cards (lit at k5); an arc from Data to 2 below the cards (lit at k3). Nothing leaves Step 2, so the MINN feeds nothing further, and Step 4 = Step 1 temperature model + Step 3 mosquito model.
- Truth of each tool line, checked in the repo:
  - pandas: S01 uses `pd.read_excel` and counts missing days and missing temperature values.
  - NumPy, Step 1: S02 uses `np.linalg.lstsq` for the seasonal wave and least-squares slopes (ΣXY/ΣX²) for the rates; S03 makes the Euler paths with `rng.standard_normal`.
  - PyTorch: S07 trains with `torch.nn`, autograd and Adam; the loss has a model part and a data part (Part A), and a mean-and-variance version (Part B).
  - SciPy: S07 uses `stats.ttest_ind`, with x = the exact mean and x = the real data.
  - NumPy, Step 3: S04 has λ1 to λ4 (egg laying, maturation, aquatic death, adult death) with √λ dW terms.
  - NumPy, Step 4: S05 switches the temperature randomness and the mosquito-event randomness on and off.
  - Matplotlib: S03, S04 and S05 make their figures with it.
  - Jupyter and Colab: tools/build_step_notebooks.py uses nbformat, `google.colab` and `jupyter nbconvert`.
  - Git and GitHub: the origin is on github.com, and figures/ is tracked in Git.
  - Fixed seeds: tracks.yaml has seeds; S03 uses `default_rng(seed)`; S07 uses `manual_seed`.
  - "Dengue admission" matches the DECISIONS P31 wording.
- Rules: every line is in the future tense, "We will use <tool> to …". There are no numbers, settings or results, no file or folder names and no housekeeping. "BSDE" and "guess" appear 0 times. There are no captions, and the SDSU wordmark is kept.

## Findings

1. **Overview, bullet 1.** Text: "so every result can be rerun from the raw data". Problem: code is rerun; a result is reproduced, so the wording is slightly loose. Suggestion: "so every result can be reproduced from the raw data" (same length). **Severity: minor.**

2. **Step 3 panel.** Text: "simulate aquatic and adult mosquitoes as stochastic equations of random egg-laying, maturation and death". Problem: "stochastic equations of …" reads a little loosely to a modelling committee. The code uses stochastic differential equations built from these events (S04 §3). Optional: "as stochastic differential equations driven by random egg-laying, maturation and death", but only if it still fits on 2 lines. The current text is not false. **Severity: minor.**

3. **Arrowheads vs lifted cards (k3, and slightly at k0).** At k3 the red arc from Data ends about 15 to 20 px below the bottom of the Step 2 card. The card is raised by translateY(-.8cqh) and the arrowhead does not follow, so there is a visible gap at the moment the arrow is lit. At k5 the top arc meets the raised Step 4 card cleanly. Evidence: /tmp/verify_sw/k3.png. Cosmetic only. **Severity: minor.**

4. **Results card has only one incoming arrow (from Step 4).** Problem: the panel says Matplotlib makes "every figure" and the notebooks run "each step", but the diagram suggests that only Step 4 feeds Results. A committee member is unlikely to read it that way, and the Git rail already shows "every step". No change needed; this is noted for awareness. **Severity: minor.**

5. **Step 1 panel, technical precision.** Text: "estimate the parameters by least squares". Problem: the noise strengths come from the spread of the least-squares residuals, and the day-night phase φ_d is assumed (S02 README §3, DECISIONS A6). At slide level the phrase is acceptable. Be ready to say this aloud if asked. **Severity: minor (no change needed).**

6. **Step 2 panel, PyTorch line.** Text: "train the network on the model equations and the data to predict the mean and spread of temperature". Problem: in the trial code, the data enter only the expected-path version (Part A), and the mean-and-spread version (Part B) uses the equations alone. As a proposed plan (P34: "loss = model + data; moment version") the sentence is fair. Be ready to explain the two versions aloud. **Severity: minor (no change needed).**

7. **Slide attribute `data-notes`** (not visible on the slide). Text: "[draft notes, to be written after the slide text is approved]". Problem: this placeholder shows in the presenter-notes window (N key). It must be replaced with the real speaking notes before 17 Dec. **Severity: should-fix before the talk (not part of the slide text).**

There are no must-fix items. Every visible word is true for the repo, follows Anusha's rules and is grammatical. Names are consistent between cards and panels (the card is a short form, the panel heading the full form). No clipping, overlap or console errors.

VERDICT: AGREE

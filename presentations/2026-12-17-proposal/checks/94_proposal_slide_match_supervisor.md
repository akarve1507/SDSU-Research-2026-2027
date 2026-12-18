# 94 Supervisor: proposal.md / proposal.pdf fixes after verifier 93, 2026-12-17

## Fixes checked
1. Must-fix 1 (5.5.1, l.285): now "take as input a time $t_k$ and will return the predicted mean $\hat m(t_k;w)$ and variance $\hat v(t_k;w)$ of the model state at that time". Matches Eq. 8 (no state argument); no longer circular. FIXED. PDF p.12 shows the new text.
2. Must-fix 2 (abstract "fast"): NOT a problem. Slide 11 (`build/slides_v2/03i_importance.html`, card 4 and notes) says "It will give fast predictions that stay consistent with the mathematics." The word is on the slides and also in 4.2 (l.133). No change needed; verifier finding withdrawn.
3. Minor 1 (1.5): "Finally, we will compare the predicted mean and spread with ..." FIXED.
4. Minor 2 (3, step 2, l.103): "The same network will be trained on the mosquito model in step 4." Consistent with step 4 (l.105) and 5.5.3 (l.334). FIXED.
5. Minor 3 (l.289): "(in practice, each term will be scaled so that means and variances of different sizes count equally)". Future tense, explains why Eq. 8 shows no factors. FIXED.
6. Minor 4 (Figure 1): fig1_framework.pdf subtitles now "Seasonal and day-to-day", "Temperature plus random life events", "Learns both models", "Predicted mean and spread", "Proportional to mosquito numbers", identical to slide 8 (`03f_problem.html`). FIXED.

## Nothing else broke
- PDF and md both 23:14, 23 pages; PDF text has the new wording.
- Leftovers: no "start day", "state of the model", "following week", "compare this predicted"; the only "week" hits are dengue case weeks and hours per week. No "BSDE".
- Rendered pages 1-8 and PDF page 16 (5.5.1, printed p.12): title page, abstract, TOC, lists, sections 1-3 and Figure 1 clean, no overflow, Figure 1 boxes and arrows correct.

## Decision
APPROVED.

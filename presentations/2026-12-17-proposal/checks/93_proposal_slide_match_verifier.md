# 93 Verifier: proposal.md / proposal.pdf vs slides (MINN in main chain), 2026-12-17

Compared: `document/archive/v8_before_final_2026-12-17/proposal_final_weekahead_2026-12-17.md` vs `document/proposal.md`; slide 8 = `build/slides_v2/03f_problem.html`; PDF pages 1–6 rendered.

## Diff scope
Changed lines only: Abstract (l.12), 1.5 (l.52), 2.4 MINN and Mosquito population bullets (l.80–81), Fig. 1 caption (l.84), comparison paragraph (l.86), further-runs paragraph (l.88), 3 step 2 and step 4 (l.103, 105), 3.3 outcomes (l.110), 5.5.1 (l.285–297), 5.5.3 item 1 and final paragraph (l.331, 335), 7.3 item 4 (l.378). No accidental changes elsewhere.

## Check results
1. Leftovers: none. No "week", "one week", "start day", "t_0", "s = 1..7", "direct simulation", "following week" in proposal.md or in the PDF text (the only "week" hits are dengue case weeks and hours per week).
2. MINN role: Abstract, 1.5, 2.4, 3.2, 3.3, 5.5.1, 5.5.3, 7.3 all say the MINN learns the temperature then the mosquito model and predicts the mean and spread. Smooth-curve comparison: the April/October carve-out is removed in 2.4 and 5.5.3 consistently; 5.4.1 (l.207) and Limitations (l.368) still state the April/October difference, which is consistent ("interpreted with care").
3. 5.5.1: three stages, "stage 1" reference correct, Eq. 8 summed over k matches stages, future tense ("will take", "will proceed"). One logic problem (MUST-FIX 1).
4. Grammar of changed sentences: correct.
5. Figure 1: five boxes, titles and subtitles match slide 8 word for word (subtitles lower-case in the figure, title case on the slide; arrows and red output boxes match). Caption "The proposed framework." TOC, List of Figures, List of Tables (pages iii–iv) correct and page numbers plausible; layout of pages 1–6 clean, no overflow. PDF is current (no old wording in its text).
6. Nothing else changed.

## MUST-FIX
1. 5.5.1 l.285: "The network will take as input a time $t_k$ and the state of the model, and will return the predicted mean ... and variance ... of the state". With the start day removed, feeding in the state at $t_k$ and predicting the mean of the state at the same $t_k$ is circular, and Eq. 8 writes $\hat m(t_k;w)$ with no state argument. Fix: "The network will take as input a time $t_k$ and will return the predicted mean $\hat m(t_k;w)$ and variance $\hat v(t_k;w)$ of the model state at that time, ..."
2. Abstract l.12: "will provide fast predictions" — "fast" is not on the slides and is not supported anywhere else in the document (extra information that invites a question). Fix: "will predict the mean and spread of the mosquito population" or "will provide predictions of the mosquito population and its uncertainty".

## MINOR
1. Order of MINN and comparison: 1.5 says "Finally, we will compare this predicted mean and spread [of the MINN] with the single curve ...", while 3 step 4 and 5.5.3 compare the simulated mean first and train the MINN on the mosquito model last. Not wrong (the MINN is trained to match the simulated moments), but a careful reader sees two orders. Option: in 1.5 write "Finally, we will compare the predicted mean and spread with the single curve ..." (drop "this").
2. 3 step 2 (l.103) "will be extended to the mosquito model" vs 5.5.3 "will be trained on the coupled model": harmless wording difference; could use "trained on" in both.
3. Pre-existing (not from this change): l.289 says each term of the loss is scaled, but Eq. 8 shows no scaling factors.
4. Figure 1 subtitles are lower case, slide subtitles are capitalised; acceptable, change only if an exact visual match is wanted.

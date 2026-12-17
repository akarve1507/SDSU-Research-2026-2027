# 85 Speaking script verifier

Checked: `script/speaking_script.md` against `build/deck_template.html` (title, outline), `build/slides_v2/*.html` (visible text, data-notes, SLIDE_STEPS and show functions), and `document/proposal.md`. Report only; nothing was changed.

Verdict: the numbers are almost all correct. The slide order and titles match slides 1 to 24. There are four click-cue mismatches (slides 9, 12, 20 and 23), one claim that contradicts the fitted model (slide 7), one quote that is not exact (slide 9), and several claims that go beyond the sources.

## Must-fix

1. **Slide 7: wrong seasonal claim.** "a hot pre-monsoon period around April and May, and a long warm season through the monsoon". This is not in the slides, notes or proposal, and it contradicts the fitted pattern. T = 27.11 + 4.54 sin(2π(t + 268.40)/365) peaks at t ≈ 188, which is early July, not April–May. Fix: "You can see the clear seasonal rhythm: cool winters around January and a long warm season through the middle of the year."

2. **Slide 9: general objective not quoted exactly.** Script: "...changes the predicted mosquito population and **the** dengue risk in Dhaka." Slide: "...changes the predicted mosquito population and dengue risk in Dhaka." Fix: delete "the".

3. **Slide 9: missing first click.** The general objective box appears only on click 1 (data-k="1"); SLIDE_STEPS count = 6, but the script has 5 clicks. As written, the presenter reads the general objective to an empty slide, and every later click is one step behind. Fix: put **[CLICK]** before "The general objective follows directly from the research question". The other five clicks then line up: objectives 1–4 and "If time allows".

4. **Slide 20 (Feasibility): practical impact skipped and risk clicks off by one.** There are 6 category boxes (clicks 1–6, the 6th is "Practical impact"), and click 7 shows the risk and how it will be handled together. The script's 6th click ("The main risk...") actually brings up *Practical impact*, and the risk only appears on the 7th click. Fix: after the research-environment line add "**[CLICK]** In terms of practical impact, the work will lay the groundwork for dengue risk prediction in Dhaka." Then use "**[CLICK]** The main risk is ... To handle it, I will compare ..." with no separate click before "To handle it".

5. **Slide 12 (Problem background): clicks do not match the reveal order.** Count = 7: k1 mosquito card, k2 its drawback + "how we overcome it" together, k3 temperature card, k4 its drawback + overcome, k5 MINN card, k6 its drawback + overcome, k7 closing line. The script has 6 clicks and splits drawback/overcome for row 1. Its final click therefore shows the MINN drawback, not the closing line. Fix:
   - **[CLICK]** "The mosquito model comes from Vaidya and Wang..."
   - **[CLICK]** "Its drawback is ... I will drive it with a random temperature model ... following Allen." (one click, remove the click before "I will drive it")
   - **[CLICK]** "For the temperature, Alaton and colleagues..."
   - **[CLICK]** "These models were developed for finance..."
   - **[CLICK]** "And for the neural network, Lenz, Gan, Wang and Vaidya..."
   - **[CLICK]** "It has not yet been used for random temperature or mosquito models. I will train it..."
   - **[CLICK]** "So this work addresses each of these drawbacks..."

6. **Slide 3: unsupported claim.** "And because there is no specific treatment for dengue, controlling the disease still depends very much on controlling, and understanding, the mosquito." No slide, note or proposal source states this (DECISIONS H5: every claim must be checked against the repo). Fix: drop the treatment clause, e.g. "So understanding the mosquito is central to understanding dengue." Alternatively, add the WHO statement to the slide-3 notes with its source first.

## Should-fix

7. **Slide 14: "exactly" overstates.** "the solution shows that the average of the random model is exactly the smooth seasonal curve." The proposal (§5.4.1) says this holds "after the initial transient" and "apart from the short periods around the zeros of sin θ_m". Fix: "...shows that, apart from short periods around early April and early October, the average of the random model is the smooth seasonal curve."

8. **Slide 18: the 2024 test is described too strongly.** "Most of the 2024 days fall inside that band, and the main misses come from an unusually cold spell in January 2024." Proposal: 87.8% of the 366 days of 2024 (mean over 20 seeds), and "about half of the missed days occur during a cold spell in January 2024". "Most" is true but vague, and "the main misses" overstates "about half". Fix: "About 88 percent of the 2024 days fall inside that band, and about half of the misses come from an unusually cold spell in January 2024."

9. **Future tense for steps 2–4** (rule).
   - Slide 8: "This temperature drives a stochastic mosquito model." → "This temperature will drive a stochastic mosquito model."
   - Slide 8: "a Math-model Informed Neural Network, or MINN, which learns these models, so that for a given weather input it can give the mosquito population quickly" → "...which will learn these models, so that for a given weather input it will give the mosquito population quickly".
   - Slide 8: "The output is the predicted mosquito population" → "The output will be..."; "which we take to be proportional" → "which we will take to be proportional".
   - Slide 9: "the MINN, a neural network that learns the temperature and mosquito models" → "that will learn".
   - Slide 12: "I fit such a model to Dhaka's daily data and use it to drive the mosquito model." → "I have fitted such a model to Dhaka's daily data, and I will use it to drive the mosquito model."

10. **Slide 23 (References: methods): clicks.** Count = 7 (one reference highlighted per click for 1–6, then all at click 7). The script has 5 clicks and groups Alaton and Benth. Fix: "...**[CLICK]** from the mosquito model of Vaidya and Wang, **[CLICK]** through the stochastic temperature models of Alaton **[CLICK]** and of Benth, **[CLICK]** and Allen's work on stochastic models, **[CLICK]** to the MINN of Lenz and colleagues **[CLICK]** and the moment-matching approach of O'Leary and colleagues. **[CLICK]**" (the last click ends the highlight).

11. **Slide 5: rule wording.** "very hard to guess without a model". The rule says "predicted", never "guessed". Fix: "very hard to predict without a model."

12. **Slide 20: "directly" overstates.** "the timing of the predicted peaks can be compared directly with the timing of the case waves." Proposal §5.6: "Because cases are not exactly proportional to mosquitoes, this comparison is approximate." Fix: "...can be compared with the timing of the case waves, as an approximate check."

13. **Slide 10: Jensen wording.** Jensen's inequality is supported by proposal §3, but the script's version is too absolute. "for a curved function, the average of the function is not the function of the average" → "for a curved function, the average of the function is, in general, not the function of the average". Also "this happens for every rate in the mosquito model" → "for every nonlinear rate in the mosquito model" (proposal: "every nonlinear rate").

## Minor

14. Slide 3: "In 2024 more than twelve thousand people died of dengue" → "more than twelve thousand dengue deaths were reported" (slide: "dengue deaths reported").
15. Slide 10: "Laboratory studies by Lambrechts and by Carrington show the same effect in real mosquitoes" is slightly stronger than the slide ("daily swings change mosquito survival and development, even when the mean temperature is the same"). Suggest: "show that daily swings change mosquito survival and development, even when the mean is the same."
16. Slide 7: "every day is the same as the day before" does not describe a smooth curve (it changes slowly). Suggest: "and every day follows smoothly from the day before."
17. Slide 2: the script mentions "the data and my preliminary results", which are not listed on the outline slide (they fall under the background section). Acceptable; optional: "the background, including the data and my preliminary results".
18. Slide 17: "It means the model predicts the range of likely temperatures correctly" → "about right" (93.2% against 95%, which matches the script's own earlier wording).

## Tone (spoken English)

- Slide 6: "The upper strip at the bottom shows..." is confusing to say. Suggest: "Along the bottom, the upper strip shows the daily temperature over the three years, and the lower strip shows the hospital cases per week."
- Slide 6: "notice three things. First, ... Notice also that ... Third, ..." Replace "Notice also that" with "Second, notice that".
- Slide 18: "So all four agree to within half a degree. So the model reproduces..." has two sentences in a row starting with "So". Suggest: "All four agree to within half a degree. The model therefore reproduces..." Also split the long following sentence: "...how cool the nights get. That matters for the mosquito, because it lives through every hour of the day, not through the daily average."
- Slide 14: "If we write A as epsilon m times sine theta m, let epsilon m revert to its average, apply the product rule and substitute epsilon m equals A over sine theta m, we obtain exactly this equation once the random term is added." This is written prose and hard to say in one breath. Suggest: "We start from A equals epsilon m times sine theta m. We let epsilon m be pulled back to its average, and apply the product rule. Then we replace epsilon m by A over sine theta m and add the random term. That gives exactly this equation."
- Everything else reads naturally.

## Checks that passed

- Numbers that match the slides, notes or proposal: half the world at risk; 100–400 million; about half a million (505,430) in 2000; 14.6 million in 2024; about 29 times; more than 12,000 deaths; more than 100 countries; 8–12 days at 25–28 °C; 33/17/24/30 °C; 18–34 and 26–29 °C; 41 thanas; 8,059 cases on 22–28 July 2023; about 188,000; 1,096 days; 14.1 °C on 22 January 2024, 8.7 °C below; about 3 °C January gap (aside); 27.1 °C, 0.124 vs 0.108, about 13%; 20/34 °C illustration; 0.1195 vs 0.1238 (aside); 321,179 cases and 1,705 deaths, worst year; 8 missing days; 4.54, r_m 0.111, sigma_m 1.04, 3.86; 27.11; 4.31/4.26/5.06; 200 runs; 93.2% over 20 seeds; 27.11/27.09, 31.28/31.01, 23.56/23.15, 3.86/3.93 (all within 0.5 °C); 4/2/3/3/2 = 14 weeks at 9 h = 126 h; 32 GB RAM, RTX 5080. Euler–Maruyama, Islam larval indices, SPINODE (O'Leary, Paulson and Mesbah), and the 3 PM aside are all supported.
- Slide order and titles: 1 Title, 2 Outline, 3–24 in the order of `slides_v2` (sorted), with matching titles.
- Click counts that match: slides 3 (2), 4 (5), 5 (4), 6 (1, film), 7 (3), 8 (9), 10 (5), 11 (6), 13 (3), 14 (4), 15 (5), 16 (4), 19 (7), 21 (7); slides 17, 18, 22 and 24 have no steps and no clicks.
- Rules: no "BSDE", no "guessed", no "admission(s)", no "combine/combined". The problem statement and research question on slide 8 match exactly. Committee names match the title slide.

## Timing

- Spoken words, excluding headings, italic question-only lines and stage directions: about 4,220.
- At 115–125 words per minute this is 33.7–36.7 minutes. Adding about 1.5 minutes for the film (about 55 s at 20 days per second) and click pauses gives **about 35–38 minutes**.
- The heading time guides add up to 45:15, which overstates the real length by about 7–10 minutes.
- The script fits within 45 minutes with room for natural pauses and pointing at figures. If 45 minutes of speaking is required, it runs short. If the 45 minutes includes questions, it is about right.
- The film narration (about 200 words, about 1.6 min) runs longer than the 55 s film. That is fine, because the presenter keeps talking after the last frame, but one click then moves on to slide 7.

# Verifier report: slides 5–11 (round 1, 15 Dec 2026)

What I checked: the slide text and data-notes in build/slides/05–11, sources_slides_05-11.md, fresh screenshots (/tmp/v75, slides 5–28, no console errors), the opening slides (opening_template.html), slides 12–28, DECISIONS P30–P34 and H2, PROPOSAL_RULES, SLIDE_GUIDE, content_map, literature_review, docs/01, docs/04, the professor's requests tracker, the Vaidya & Wang 2021 PDF, and PubMed or PMC records for Hasan et al. 2025, Lambrechts et al. 2011, Carrington et al. 2013 and El Moustaid & Johnson 2019.

Confirmed correct (no action needed):
- Slide 10 formula and plotted values. µm(T) = 0.1901 − 0.0134 T + 2.739×10⁻⁴ T² matches the Vaidya & Wang Table 2.1 PDF text and docs/04 §1. Recomputed: µm(20) = 0.0317, µm(30) = 0.0346, average 0.0331, µm(25) = 0.0263. On 14–34 °C the curve stays between 0.051 and 0.056 at the ends, inside the 0.02–0.06 axis. The red dot is above the black dot, as the slide says.
- Slide 11 numbers. Hasan et al. 2025 (PubMed 39763239, doi:10.1017/S0950268824001791) gives 321,179 cases in 2023 against 244,246 over the 23 years before, "its largest and deadliest outbreak … highest-ever recorded annual cases", and the shift from Dhaka to other districts. "About 321,000" and "largest outbreak on record" are correct.
- Slide 7 and slide 9 follow DECISIONS P34: steps 1–4; step 3 has no MINN; MINN only for temperature; dengue is step 5, dashed, "if time allows".
- None of these words appear on slides 5–11: "BSDE", "guessed", "two waves", "one wave", "novel".

## Problems

1. **Slide 6, "Mosquito models today" / "Smooth seasonal temperature" / "Day-to-day randomness: left out"**
   - Problem: the claim is too strong. Not all mosquito models use a smooth seasonal curve.
   - Evidence: El Moustaid & Johnson 2019, which slide 12 cites as a temperature-driven mosquito model, uses a sine curve only in its idealised runs. For Vitória it uses "weekly average temperatures from Vitòria as inputs" (PMC6920917), so real ups and downs are put into the model. Vaidya & Wang 2021 also add a day-night sine wave (§2, Ψd), not only a seasonal one. literature_review.md group 3 lists only D1, D2 and D4, and the notes cite only those, but the slide says "Mosquito models today", which means all models. What is actually missing in the reviewed papers is a *random (stochastic)* temperature model as the driver, and a measure of how much the randomness changes the mosquitoes.
   - Severity: **must-fix**.

2. **Slide 11, "What is new: 1 Random day-to-day temperature drives a mosquito model for Dhaka; 2 A MINN for the stochastic temperature model" vs slide 13, row "Ours: Random daily temperature drives a mosquito model; MINN for the temperature model"**
   - Problem: almost the same two sentences are on two slides. This breaks PROPOSAL_RULES E1 and E5.
   - Evidence: the two text blocks above. This is the worst repeat in slides 5–11.
   - Severity: **must-fix**.

3. **Slide 11, "About 321,000 … dengue cases in Bangladesh in 2023"**
   - Problem: the paper behind this number, Hasan et al. 2025 (*Epidemiol Infect*), is not on the References slide.
   - Evidence: 27_references.html lists only "Hasan et al. 2024, J. Med. Entomol.", which is a different paper (A5). The 2024 paper gives the 244,246 total, not 321,179.
   - Severity: **must-fix**. Adding the 2025 paper is a fix on slide 27, not on slide 11.

4. **The four steps appear six times: slide 2 (Abstract), slide 7 "Our approach", slide 9 "Specific objectives", slide 24 time budget, slide 25 stages, slide 26 Gantt chart**
   - Problem: too much repetition.
   - Evidence:
     - Slide 7 boxes 1–4 use exactly the words of the Abstract list (opening_template.html lines 111–114), including "Predicted mosquito population".
     - Slide 9 is the same four steps again, only with verbs, two slides later.
     - Slide 25 repeats the four step names with a one-line deliverable each. Slides 24 and 26 repeat the names as row labels.
     - E4 says the Abstract is the only place where everything is summarised. E1 says every item appears once. Anusha (P30): "we are not giving repetitive information".
     - SLIDE_GUIDE asks for "same words as the Abstract" on slide 7, so the guide and the rules disagree.
   - Worst pairs: slide 7 ≡ Abstract (word for word), and slide 7 ≈ slide 9. The step names as row labels on slides 24–26 are acceptable. Slide 25's one-line deliverables partly repeat slide 9.
   - Possible fix (needs Anusha): slide 7 keeps the linked diagram, but its boxes say what flows between the steps rather than the step names. Slide 9 states each objective as a deliverable ("a fitted temperature model checked against the data", …), which would let slide 25 be shortened or say only the order.
   - Severity: **must-fix** (Anusha must choose which slide keeps the list).

5. **Slide 10, "In the lab, daily temperature swings change how mosquitoes grow, survive and lay eggs, even at the same mean"** (slide title "Why randomness matters")
   - Problem: on screen, "daily temperature swings" can be read as day-to-day randomness. Both studies are about fixed swings within one day (a set diurnal range), not randomness. The notes say this honestly, but the slide text does not.
   - Evidence: Lambrechts 2011 (PubMed 21502510) tests "diurnal temperature range (DTR) … around the same mean temperature". Carrington 2013 (PubMed 23520534) tests "large and small daily temperature fluctuations".
   - Possible wording: "In the lab, swings within a day change …"
   - Severity: should-fix.

6. **Slide 10 notes, Carrington et al. 2013: "larval development time, larval survival and adult reproduction depend on the mean and on the size of the swings"**
   - Problem: the notes leave out that these results are at extreme means only, not near Dhaka's average of 27.1 °C.
   - Evidence: the abstract says the swings were tested "at low (16°C) and high (35-37°C) mean temperatures", at the critical thermal limits. Lambrechts 2011 does cover moderate means (survival and infection), so the on-screen claim still stands if it rests on both papers.
   - Severity: should-fix (notes).

7. **Slide 10 notes, "These studies are about swings within a day; our randomness is from day to day"**
   - Problem: this is incomplete for the current one_wave model, which also has a random day-night part.
   - Evidence: docs/01 Eq. 4 and line 44 (B(t) with σ_d dW_d); slide 15 shows "day-night part … random kicks σ_d = 0.884 °C per √day". The day-night swing in our model is itself random, so the lab studies fit better than the notes say.
   - Severity: should-fix (notes).

8. **Slide 11, title "Why it matters for Dhaka, and what is new" with "About 321,000 dengue cases in Bangladesh in 2023"**
   - Problem: the title says Dhaka, but the number is for the whole country. The paper's own point is that in 2023 cases moved away from Dhaka to other districts, which the notes repeat. A listener will link 321,000 to Dhaka.
   - Evidence: Hasan et al. 2025 abstract; slide 11 notes, point 1.
   - Possible fixes: name the slide for Bangladesh, or add the Dhaka link in a few words.
   - Severity: should-fix.

9. **Slide 11, "What is new" column, in the Justification section**
   - Problem: "what is new" is the gap and our idea, which E3 places in the Problem statement (slide 6) and Problem background (slide 13), not in Justification ("why it matters, no methods").
   - Evidence: content_map row 11 plans "Health burden, early warning, a method that can be reused for other cities". None of these is on the slide except the burden. Moving or dropping the right column would also fix problem 2.
   - Severity: should-fix.

10. **Slide 6 vs slide 13, row 3 "Temperature-driven models | Smooth seasonal curve | No day-to-day randomness"**
    - Problem: the same contrast is shown twice (E1).
    - Evidence: slide 6 left and right captions; slide 13 row 3. Slide 13 row 4 ("Random daily temperature | Not linked to mosquitoes") also repeats the gap.
    - Severity: should-fix (moderate repeat).

11. **Slide 5 vs slide 12, box 2 "Temperature-driven mosquito models: Egg laying, development and death depend on temperature"**
    - Problem: the same fact appears twice, with the same three words as slide 5's labels (E1).
    - Evidence: slide 5 labels "egg laying", "development", "survival"; slide 12 box 2.
    - Severity: should-fix (moderate repeat).

12. **Slide 10, point 1 vs slide 13, row 2 "Temperature and mosquito biology | Fluctuations change traits"**
    - Problem: the same claim appears on two slides, with the same two papers in the notes (Lambrechts, Carrington).
    - Severity: should-fix (mild repeat).

13. **Slide 8, "We will predict the mosquito population in Dhaka from a stochastic temperature model, and show how much day-to-day randomness in temperature changes it." vs Abstract, "We propose to measure how much day-to-day randomness in temperature changes the mosquito population in Dhaka."**
    - Problem: the second half of the slide 8 sentence is almost the Abstract sentence, and it is also the slide 6 title question. The same idea appears three times (slides 2, 6, 8).
    - Evidence: some overlap is built into the template (question → objective), but the wording could differ more.
    - Severity: should-fix (mild).

14. **Slide 8, general objective**
    - Problem: the objective does not cover two things.
      - Step 2 (the MINN) is not in it, although it is a specific objective on slide 9. content_map row 8 had "with a math-model-guided neural network".
      - It has no link to dengue risk, which is in the official title ("… for Predicting Dengue Risk"). The professor's request R-E1 allows "indirect risk: more dengue-carrying mosquitoes = more risk".
    - Evidence: content_map row 8; tracker R-E1; P31 official title.
    - Severity: should-fix (check with Anusha).

15. **Slide 6, caption "Day-to-day randomness: left out" under the heading "Real daily temperature"**
    - Problem: unclear wording. The sketch above it *contains* the randomness, so "left out" needs "of the models" to make sense. The red marker on the sketch is not explained on the slide (the notes do explain it).
    - Severity: should-fix.

16. **Slide 11, "1 Random day-to-day temperature drives a mosquito model for Dhaka"**
    - Problem (a), tense: present tense for planned work. Rule B1 asks for future ("will drive").
    - Problem (b), unhedged claim: "what is new" rests on one literature search (literature_review.md, 14 Dec). The notes hedge ("compared with the papers we reviewed"), but the slide does not. A committee member may know a stochastic weather generator that drives a mosquito model.
    - Severity: should-fix.

17. **Slides 7, 9 and 11, "no MINN" for mosquitoes (P34) vs professor's request R-D4**
    - Problem: the slides follow P34, but the professor asked for something different.
    - Evidence: tracker R-D4 records the professor asking for a network "trained by the model, weather in → mosquitoes out" (10 Dec §4), and the S08 MINN for mosquitoes exists. P34 leaves S08 out "unless Anusha or the professor says otherwise". The professor will see this deck before the talk.
    - Severity: should-fix. This is not a slide error; it is a point to confirm with the professor.

18. **Slide 9, "1 Model Dhaka's daily temperature as seasons plus a random part"** (notes: "seasonal part (sin/cos form) plus a random part")
    - Problem: it leaves out the day-night part B(t) of the one_wave model, which slide 15 shows.
    - Evidence: docs/01 Eq. 4, T = T_m + A + B.
    - Severity: minor.

19. **Slide 10 chart, "cold day" 20 °C and "warm day" 30 °C**
    - Problem: the example uses a 10 °C gap, centred at 25 °C, which is much larger than the day-to-day randomness of the model (σ_m = 1.04 °C per √day, slide 15), and is not Dhaka's average of 27.1 °C.
    - Evidence: the point (curvature) is right, but the notes could say the gap is enlarged to make it visible.
    - Severity: minor.

20. **Slide 6 notes "the models we read"; slide 11 notes "the papers we reviewed"**
    - Problem: the literature search is Anusha's own work, so it should be "I read" / "I reviewed" (B3).
    - Severity: minor.

21. **Slide 6 notes: "temperature enters as a smooth seasonal (and day-night) cycle: Vaidya and Wang 2021, Vaidya, Li and Wang 2018, Taghikhani and Gumel 2018"**
    - Problem (a): literature_review.md describes D2 (Vaidya, Li & Wang 2018) as temperature that varies in space, not a seasonal cycle.
    - Problem (b): D2 and D4 are not on the References slide. They are only in the notes, which is acceptable, but the written proposal should list them.
    - Severity: minor.

22. **Slide 5, "development" dashed lines on the Egg→Larva, Larva→Pupa and Pupa→Adult arrows**
    - Problem: in the model, eggs, larvae and pupae are one group (A), and θ(T) is only the aquatic → adult rate. The sources table says so; the notes say "eggs, larvae and pupae together are the aquatic stage". This simplification is acceptable for an Introduction picture.
    - Severity: minor.

23. **Slide 5, layout**
    - "egg laying" sits about 50 px under the two-line title (screenshot y ≈ 340 vs title bottom ≈ 290). It reads as tight and could be confused with a subtitle.
    - The key "temperature acts here" is close to an extra caption (H2), because every red dashed line already has its own red label. Keep it only if Anusha wants it.
    - Severity: minor.

24. **Slide 6, layout**
    - The three-line title ends at about 35% of the slide height, so this slide moves its content down by its own offset (col top 12cqh) instead of using the shared .body top. The content position therefore differs from slides 7–11.
    - The noise line in the right sketch touches the top of the y axis.
    - Line 2 of the title is short ("in temperature change").
    - Severity: minor.

25. **Slide 11, label "Why it matters"**
    - Problem: it repeats the first words of the title.
    - Severity: minor.

26. **Slide 11, "dengue cases"**
    - Problem: the rest of the deck says "dengue hospital admissions" (slides 4 and 14). Hasan et al. count cases from the DGHS Management Information System, which records hospitalised patients. A short note in the speaking notes would stop listeners comparing 321,000 "cases" with 188,000 "admissions" as if they were the same kind of count.
    - Severity: minor.

27. **Slide 10 chart axes**
    - Problem: the x axis runs from 14 to 34 °C, but the ticks are only 15–30, so the end of the range (34) is not marked. The notes say "14 to 34, the Dhaka range".
    - Severity: minor.

## Grammar and spelling

No spelling or grammar errors found in the slide text or notes of slides 5–11. Apostrophes are typographic (’) on slides 9 and 10.

## Counts

- must-fix: 4 (items 1–4)
- should-fix: 13 (items 5–17)
- minor: 10 (items 18–27)

# Check 115: final written proposal, Verifier A (title page, Abstract, Section 1)

Date: 18 Dec 2026. Role: verifier (DECISIONS H3). This check lists problems and fixes nothing.
Checked: `document/build/header_formal.tex` (title page), `document/proposal.md` lines 1–54 (Abstract, 1.1–1.5), and the rendered `document/COMP797_Proposal_Karve.pdf` pages i–2.
Compared with: the title slide (`build/deck_template.html`, `#title`) and `build/slides_v2/03a`–`03f` (visible text and `data-notes`), plus `sample/deck.pdf` pages 1–8. Also compared with the S3 abstract (`notes/s3/2027_S3_abstract_draft.md`).
Numbers were checked against `figures/S01_data/common/daily_data.csv`, `figures/S02_temperature_fit/one_wave/results.json`, `figures/S03_temperature_check/one_wave/results.json`, `build/build_opening.py` (Table 3 asserts) and `docs/04_mosquito_model.md`. The literature was checked against the WHO fact sheet (21 Aug 2025), Hasan et al. 2024 (PMC10936167), Hasan et al. 2025 (PMC11704938), Mordecai et al. 2017 (Penn State record and the NSF author copy), Lambrechts et al. 2011 (PMC3088608) and Carrington et al. 2013 (PMC3592833).

Note: the deck as presented has **no Abstract slide**. Page 2 of `deck.pdf` is the Outline; the `#abstract` CSS in the template has no markup. The Abstract can therefore only be checked for contradictions with slides 1–8.

---

## MUST-FIX

**M1. Section 1.1: the "better reporting" claim is not in the cited source.**
Sentence: "Roughly half of the world's population now lives where dengue can be transmitted, and although part of the rise reflects better reporting, the disease has also spread to new regions (WHO, 2025)."
Evidence: the WHO fact sheet of 21 Aug 2025 does not say that part of the rise comes from better or changed reporting. Asked directly, the page has no "partly explained" sentence. It names vector distribution, climate change, limits of health systems, and limits of surveillance and reporting, and it says cases are *under*-reported. The same claim is in the notes of slide 03a ("part of the rise comes from better reporting"). No source for it exists in the repo: there is nothing in `literature_review.md`, `checks/sources_*` or `content_map.md`. This breaks PROPOSAL_RULES C1/C2.
Fix: "About half of the world's population is now at risk of dengue, and the disease is spreading to new areas (WHO, 2025)." Also tell the slide owner that the 03a note has no source.

**M2. Section 1.3 contradicts slide 03c and the Vaidya–Wang rates it cites.**
Sentence: "Egg laying and development are fastest, and mortality is lowest, at intermediate temperatures; mortality rises toward both extremes."
Evidence:
- Slide 03c (visible text and notes) says: "Egg laying rises with warmth, levels off above 30 °C", "Development fastest near 33 °C", "Aquatic survival best near 17 °C", "Adult survival best near 24 °C" and "No single temperature is best for every stage."
- In `docs/04_mosquito_model.md` §1–2, δ(T) is a saturating Hill function (8.417 eggs/day at 30 °C, 8.929 at 33 °C), not a peaked curve. μ_a "stays low in the Dhaka range", and only μ_m is U-shaped (lowest at about 24–25 °C).
- The sentence cites (Mordecai 2017; Vaidya & Wang 2022). It holds only for Mordecai, whose fitted traits are unimodal.

Fix: replace the two sentences with the slide 03c content, for example: "In the temperature-dependent rates of Vaidya and Wang (2022), development from the aquatic stage to the adult is fastest near 33 °C, aquatic survival is best near 17 °C, adult survival is best near 24 °C, and egg laying rises with warmth and levels off above 30 °C, so no single temperature is best for every stage." Then move this content out of 5.1 so it is not stated twice (see S1).

**M3. Section 1.2 repeats the 2023 numbers from Section 4.2 (rule E1), and they are not on the Introduction slides.**
Sentence: "The 2023 outbreak was the largest in the country's history, with 321,179 reported cases and 1,705 deaths (Hasan et al., 2025)."
Evidence: 4.2 (line 129) repeats "321,179 dengue cases were reported in the country and 1,705 people died (Hasan et al., 2025)". On the slides the numbers are only on 03i (Importance), not on 03a–03e.
Fix: remove the numbers from 1.2 and keep them in 4.2. If the outbreak must be mentioned, write "The 2023 outbreak was the largest in the country's history (Hasan et al., 2025)" without the numbers.

---

## SHOULD-FIX

**S1. The Introduction slides 03b and 03c are written in Section 5.1, not in Section 1 (rule A3, and "the written proposal gives exactly the information presented").**
- The deck presents "How dengue spreads" (03b) and "Temperature drives the mosquito" (03c) under Introduction.
- In the document, the transmission cycle, the 8–12 days at 25–28 °C, the four stage values and the 18–34 °C / 26–29 °C range sit in 5.1, "What is known" (line 149). Section 1 has a generic paragraph instead (1.3).

Fix: move the first paragraph of 5.1 into 1.3, replacing the generic text there, and leave 5.1 with only what the 03j1 background slide says. Verifier B or C should agree this with whoever checks Section 5.

**S2. The lab-study finding is stated three times (rule E1).**
Sentence in 1.3: "Mosquitoes reared under fluctuating temperatures differed in survival, development time and virus transmission from mosquitoes reared at a constant temperature with the same mean (Lambrechts et al., 2011; Carrington et al., 2013)."
Evidence: the same fact is in 4.1 ("Laboratory studies show the same behavior …", line 125) and in 5.1 (line 151, Carrington). On the slides it is on 03h (Justification), with a sources-only mention in the 03b notes.
Fix: delete the sentence from 1.3. The content itself is correct (see "Confirmed").

**S3. The last three sentences of 1.4 are the gap, which belongs to Section 2 (rules E1 and E3), and they repeat 2.1 and 2.2.**
Sentences: "Temperature-dependent mosquito and transmission models generally leave the irregular part out. For example, Mordecai et al. (2017) evaluated … and Vaidya and Wang (2022) described temperature with smooth seasonal and daily sine waves. To our knowledge, how much the irregular departures change the mosquito population … has not been quantified for Dhaka."
Evidence: this is slide 03f, "What is missing" (Problem statement section). 2.1 closes with "they generally leave out its irregular departures", and the 2.2 box says "has not been quantified".
Fix: move these sentences to 2.1, or cut them, and end 1.4 with the slide 03e message (see S6). The Mordecai 18–34 °C sentence is also in 5.1. Keep it in one place only.

**S4. Slide 03a facts are left out of 1.1.**
Missing: "100–400 million estimated infections each year" and "More than 100 countries with dengue". Both are on slide 03a (visible) and both are confirmed in the WHO fact sheet: "an estimated 100–400 million infections occurring each year" and "endemic in more than 100 countries".
Fix: add "An estimated 100–400 million infections occur each year, and dengue is endemic in more than 100 countries (WHO, 2025)."

**S5. In 1.2 the exact total hides the missing days, and the number is repeated in 5.3.**
Sentence: "… record 188,187 dengue hospital cases from 1 January 2022 to 31 December 2024."
Evidence: the CSV sum is 188,187 over 1,088 days. Eight days have no value (11 Jan 2023, 16 Feb 2023, 18–23 Jul 2024). 5.3 already gives "188,187 cases" with the missing days. Slide 03d shows "About 188,000"; its notes say "188,187 on the days with data".
Fix: in 1.2 write "record about 188,000 dengue hospital cases …" (as on the slide and in the Abstract) and keep the exact number only in 5.3.

**S6. The main messages of slides 03d and 03e are missing from 1.2 and 1.4.**
- 03d notes: "the cases do not simply rise and fall with temperature. There is no direct, linear link. That is why we need a nonlinear mosquito model with a life cycle, delays and randomness."
- 03e (visible): "Temperature follows a seasonal pattern, with random swings that can last for days. A model of Dhaka temperature has to capture both." The 03e click shows the largest gap: 22 Jan 2024, 14.1 °C, 8.7 °C below the pattern. I recomputed it from `daily_data.csv` and S02 `params_all_years`: 8.68 °C.

Fix:
- 1.2, for example: "The cases did not simply rise and fall with temperature, which points to the mosquito life cycle, with its delays and randomness, between the two."
- 1.4, for example: "These departures can last for several days; the largest, on 22 January 2024, was 8.7 °C below the seasonal pattern. A model of Dhaka's temperature therefore has to capture both the seasonal pattern and the random departures."

**S7. The Abstract overstates the gap.**
Sentence: "Most mechanistic mosquito models, however, represent temperature by a constant or by a smooth seasonal curve, so the effect of these fluctuations is not known."
Evidence: lab studies do show effects of fluctuations (Lambrechts 2011; Carrington 2013; the proposal's own 4.1). Slide 03f says: "We found no study that measures what this random variation does to the mosquito population in Dhaka." The 2.2 box says "has not been quantified".
Fix: "… so the effect of these fluctuations on the mosquito population of Dhaka has not been quantified."

**S8. The first sentence of 1.2 (Hasan et al., 2024) is on no slide.**
Sentence: "Bangladesh reported dengue in every year from 2000 to 2022, with a rising trend and a strong seasonal pattern (Hasan et al., 2024)."
Evidence: no slide 1–7 (or any `slides_v2` file) cites Hasan 2024. The content is roughly correct: the paper calls dengue endemic since 2000, reports an 8-fold rise in mean annual cases in the second decade, and describes seasonality. It does not literally say "every year".
Fix: delete it (rule: no information beyond the slides). If Anusha keeps it, write "Dengue has been endemic in Bangladesh since 2000, with an eightfold rise in mean annual cases in the second decade and a strong seasonal pattern (Hasan et al., 2024)."

---

## MINOR

**m1. 1.1 rewords the WHO statement.** "lives where dengue can be transmitted" should be "is at risk of dengue", as on slide 03a and in the WHO text. (This is fixed by M1's wording.)

**m2. The Abstract changes the name of the population (rule D3).** "Dengue risk will be taken as proportional to the predicted number of adult mosquitoes" should be "adult female mosquitoes", as in 2.4 and 5.3.

**m3. Two sentences in 1.3 are not on the slides.** "Aedes aegypti cannot regulate its body temperature" and "two places with the same average temperature but different amounts of variation can support different mosquito populations" do not appear on any slide. The second is the Justification idea (03h, 4.1). Drop both if S1 is applied.

**m4. Some 1.4 facts are not on slides 1–7.**
- "cool from December to February and warm from April to September" is true in the data: monthly means are Dec 21.8, Jan 19.5 and Feb 22.7 °C, and Apr–Sep 29.4–30.6 °C. It is on no slide.
- "33.8 °C" is only in the 03h "If asked" note.

Keep these or cut them, as Anusha decides.

**m5. Two sentences in 1.5 are not on slides 03f or 03g.** They are "whose mean and variance are known exactly and so provide a check on the network" and "The mosquito model is nonlinear, so its mean and spread (variance) have no closed-form equations and must be estimated from many simulations". Both are true in the repo (`docs/11` lines 47–48). This wording was approved by Anusha (DECISIONS P42; checks 93–94), but it repeats 2.4 ("whose exact mean and variance provide a check"). Anusha should decide; it is not a correctness issue.

**m6. The Abstract's tense reads as a contradiction.** "will be fitted to observed data" is followed by "In preliminary work, the temperature model was fitted …". This matches slide 03f ("We will create …"), so it is allowed, but a reader may see a contradiction. Option: "A stochastic differential equation model of daily temperature … fitted to observed data will drive …".

**m7. The Keywords line is not required.** The CSRC template (`notes/proposal/CSRC_thesis_proposal_template.pdf`) does not ask for it. Under H2 / the "no extras" preference, Anusha should decide whether to keep it.

**m8. Cross-document differences with the S3 abstract are compatible, not contradictions.**
- S3 cites "Vaidya and Wang (2021)"; the proposal cites 2022. 2022 matches the volume (DCDS-B 27(1), 2022; doi …2021048).
- S3 gives "about 93%" (92.97%, docs/02); the proposal gives 93.2% (S03 one_wave, mean of 20 seeds, 93.16). Both round to 93%.
- S3 says "hospitalized"; the proposal says "reported cases" for 321,179. Hasan 2025 uses hospital-based surveillance, so both hold.
- Nothing in the proposal Abstract contradicts S3.

**m9. Outside my part, for the Section 5 verifier.** 5.1 (line 149) cites Lambrechts et al. 2011 for "this time [8–12 days] changes with … daily temperature swings". The experiment found that a large daily range (20 °C) "decreased the probability of midgut infection, but not duration of the virus extrinsic incubation period". The EIP effect comes only from the paper's thermodynamic model prediction, so the wording should say "is predicted to change".

---

## Confirmed (no problem found)

**Title page**
- Title matches the slide exactly: "Data-Driven Stochastic Mosquito Dynamic Model for Predicting Dengue Risk".
- Name: Anusha A. Karve.
- Advisor: Prof. Naveen K. Vaidya. Members: Prof. Barbara A. Bailey (Mathematics and Statistics) and Prof. Parag Katira (Mechanical Engineering), as on the title slide.
- COMP 797, and the date 17 Dec 2026 (written December 17, 2026, US style).
- The rendered PDF title page, Abstract (p. ii), contents and lists are clean. The header reads "COMP 797 Project Proposal / A. A. Karve".

**Abstract**
- "more than 188,000 … 2022 and 2024": the CSV sum is 188,187.
- 93.2%: S03 one_wave gives 93.16 (SD 0.34), mean of 20 seeds.
- "within 0.5 °C": Table 3 asserts in `build_opening.py` give mean 27.11/27.09, max 31.28/31.01 (0.27), min 23.56/23.15 (0.41), and amplitude 3.86/3.93.
- MINN is spelled out correctly. "fast predictions" is on slide 03i.
- Step 5 is conditional ("If time permits"; B4).
- No "BSDE", no "guessed", US spelling.

**Section 1.1**
- WHO 2025 (21 Aug 2025) confirms 505,430 (about 0.5 million) cases in 2000 and 14.6 million in 2024, more than 12,000 deaths in 2024, about half the world population at risk, spread to new areas, transmission by female *Aedes*, mainly *Ae. aegypti*, and that dengue can be fatal.

**Section 1.2**
- 321,179 cases and 1,705 deaths in 2023, the largest and deadliest outbreak: Hasan et al. 2025, Epidemiol Infect 153:e3.
- Hasan 2024: J Med Entomol 61(2):345–353, covering 2000–2022.
- Weekly peaks by 7-day blocks from 1 Jan 2022:
  - 2022: 29 Oct–4 Nov, 3,529 cases.
  - 2023: 22–28 Jul, 8,059 cases.
  - 2024: 2–8 Nov, 2,822 cases.
  So "late October or early November" holds, "more than three months earlier" holds (about 3.2–3.4 months), and the 8,059 peak is correct.
- Cases were mostly in the second half of each year (Jan–Jun vs Jul–Dec): 961 vs 38,259; 6,067 vs 103,767; 1,307 vs 37,826.

**Section 1.3**
- Lambrechts 2011: fluctuations lowered survival and infection at the same 26 °C mean.
- Carrington 2013: larval development time, larval survival and reproduction depend on the size of the fluctuation; degree-days depart 10–20% from constant-temperature predictions.
- The combined sentence is correct (but repeated; see S2).

**Section 1.4**
- Daily mean temperature ranged from 14.06 °C (22 Jan 2024) to 33.78 °C (29 Apr 2024), which rounds to 14.1–33.8 °C.
- Mordecai 2017: "transmission occurs between 18–34 °C", maximal at 26–29 °C. Trait curves were fitted to lab data measured at constant temperatures.
- 24 days were below 18 °C, and the highest day was 0.2 °C under 34 °C.
- Vaidya & Wang 2022 use smooth periodic seasonal and diurnal temperature (literature_review D1).

**Section 1.5**
- The MINN role (first temperature, then mosquito; mean and spread) and the smooth-curve comparison match slides 03f/03g and DECISIONS P42.
- The structure paragraph matches the Outline slide order.
- Lenz et al. 2027 and O'Leary et al. 2022 are in the reference list.

**Rules**
- No "BSDE"; "predicted" is used.
- US spelling throughout (no -our/-ise forms).
- The tense follows B1–B4.
- No "I"/"we" misuse in these sections ("To our knowledge" means Anusha and the professor).

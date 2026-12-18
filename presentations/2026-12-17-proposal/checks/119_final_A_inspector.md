# Check 119: final written proposal, Inspector A (supervisor of check 115)

Date: 18 Dec 2026. Role: supervisor (DECISIONS H3). I checked each finding in `115_final_A_verifier.md` again against `document/proposal.md`, slides `build/slides_v2/03a`–`03j2` (visible text and `data-notes`), `docs/04_mosquito_model.md`, `figures/S01_data/common/daily_data.csv` and the sources. No project file was edited.

Sources re-checked online on 18 Dec 2026:
- WHO fact sheet "Dengue and severe dengue" (21 Aug 2025).
  - It has no sentence saying that part of the rise in cases comes from better reporting. It says cases are "under-reported" and lists "limitations in surveillance and reporting" as a risk factor.
  - It confirms these facts: "About half of the world's population is now at risk of dengue"; "an estimated 100–400 million infections occurring each year"; "endemic in more than 100 countries"; "spreading to new areas"; and an EIP of 8–12 days at 25–28 °C.
  - It also says that the EIP is changed by "the magnitude of daily temperature fluctuations".
- Lambrechts et al. 2011 (PMC3088608).
  - In the experiments, a large daily range (DTR) lowered survival and midgut infection.
  - In the experiments, the EIP "did not seem … to be significantly affected by DTR". Only the paper's model predicts a modest shortening.
- Hasan et al. 2024, "Two decades of endemic dengue in Bangladesh (2000–2022): trends, seasonality…": the content of the first 1.2 sentence is correct.
- Largest gap from the pattern, recomputed: on 22 Jan 2024, T_mean = 14.06 °C and the pattern 27.11 + 4.54 sin(2π(t+268.40)/365) gives 22.73 °C at t = 751. The gap is 8.68 °C, which rounds to 8.7 °C.

## Where each repeated fact will live (one place, following the slide order)

| Fact | Slide | Keep in | Remove from |
|---|---|---|---|
| WHO global facts | 03a | 1.1 | — |
| Transmission cycle; 8–12 days at 25–28 °C; changed by daily swings | 03b | 1.3 | 5.1 |
| Four stages; stage optima (33, 17, 24, 30 °C); "no single temperature is best" | 03c | 1.3 | 5.1 |
| Mordecai 18–34 °C, fastest 26–29 °C | 03c | 1.3 | 5.1; 1.4 (1.4 keeps only a pointer) |
| 188,000 total; peaks; "no direct, linear link" message | 03d | 1.2 (about 188,000) | 5.3 para 2 (the message) |
| Exact 188,187 and the 8 missing days | 03j2 | 5.3 | 1.2 |
| Seasonal pattern plus random swings; largest gap | 03e | 1.4 | — |
| Gap: models use constant or smooth temperature (Mordecai; Vaidya & Wang); no study measures it | 03f | 2.1 / 2.2 | 1.4 |
| Lab studies: swings at the same mean change survival and development | 03h | 4.1 | 1.3, 5.1 |
| 2023: 321,179 cases and 1,705 deaths, worst year | 03i | 4.2 | 1.2 |

5.1 and 5.3 are outside Section 1. Inspector C, for Section 5, should confirm those two edits. They are listed below because the Section 1 fixes depend on them.

---

## Ranked list

### MUST-FIX

**1. (verifier M1) 1.1: "part of the rise reflects better reporting" has no source. REAL.**
The WHO fact sheet does not say this; it says cases are under-reported. The sentence also uses "lives where dengue can be transmitted" for WHO's "is at risk of dengue" (m1). The repair also adds the two facts from slide 03a that are missing (S4). Replace the third sentence of 1.1 with the text below and keep the first two sentences as they are. New 1.1:

> Dengue is a viral disease transmitted to humans by the bite of infected female *Aedes* mosquitoes, mainly *Aedes aegypti*, and it can progress to a severe, potentially fatal form (WHO, 2025). About half of the world's population is now at risk of dengue, and an estimated 100–400 million infections occur each year (WHO, 2025). Cases reported worldwide rose from about 0.5 million in 2000 to 14.6 million in 2024, and more than 12,000 deaths were reported in 2024 (WHO, 2025). The disease is endemic in more than 100 countries and is spreading to new areas (WHO, 2025).

(The sentence order follows slide 03a: at risk, infections, the chart, deaths, countries.) The slide owner should also remove "part of the rise comes from better reporting" from the 03a speaker notes.

**2. (verifier M2, with S1, S2, m3 and m9) 1.3 is wrong about the model's rates and contradicts slide 03c. REAL.**
1.3 says "Egg laying and development are fastest, and mortality is lowest, at intermediate temperatures". This is wrong for three reasons:
- In Vaidya and Wang (2022), egg laying δ(T) saturates (8.42 at 30 °C, 8.93 at 33 °C; docs/04 §2), so it has no intermediate peak.
- μ_a stays low across the Dhaka range.
- Slide 03c says "No single temperature is best for every stage."

The two checks before this one (checks 99/100 m3 and 117 S4) found the same problem, and it was left only because the text had been approved. It is a factual error, so changing approved wording is justified.

Slide order puts 03b and 03c in the Introduction. Their content, which today sits in 5.1, therefore moves here. Three further changes:
- The lab-study sentence goes, because it lives in 4.1.
- "Two places with the same average…" goes, because it is the Justification idea, not on an Introduction slide.
- The incubation-period sentence is cited to WHO, because Lambrechts measured no significant DTR effect on the EIP.

Replacement for the whole of 1.3 (reusing Anusha's and 5.1's own sentences):

> A female *Aedes aegypti* mosquito takes in the dengue virus when it bites an infected person. The virus grows inside the mosquito for 8–12 days at 25–28 °C before the mosquito can infect a healthy person, and this time also depends on the size of the daily temperature swings (WHO, 2025). The newly infected person can then start the cycle again. The life cycle of *Aedes aegypti* has four stages: egg, larva, pupa and adult. Eggs, larvae and pupae live in water and together form the aquatic stage. The mosquito cannot regulate its body temperature, so its rates of egg laying, development and death all depend on the temperature of its surroundings. These relationships are nonlinear. In the temperature-dependent rates of the mosquito model of Vaidya and Wang (2022), development from the aquatic stage to the adult stage is fastest near 33 °C, aquatic survival is best near 17 °C, adult survival is best near 24 °C, and egg laying rises with warmth and levels off above 30 °C. No single temperature is therefore best for every stage. Combining the temperature responses of the mosquito and the virus, models predict that dengue spreads between about 18 °C and 34 °C and fastest between 26 °C and 29 °C (Mordecai et al., 2017).

Edit that goes with it, in **5.1** (Inspector C to confirm). Replace both paragraphs of 5.1 with:

> Sections 1.3 and 1.4 describe how temperature acts on the mosquito and the virus and how it varies in Dhaka, and Section 2.1 describes the statistical studies that link weather to dengue in Dhaka. What is not yet known is how the random variation of a real city's temperature changes its mosquito population.

Afterwards, Lambrechts (2011) and Carrington (2013) are still cited in 4.1, and WHO and Mordecai are still cited, so the reference list does not change.

### SHOULD-FIX

**3. (verifier S3) 1.4 ends with the gap, which is slide 03f (Problem statement), and repeats 2.1 and 2.2. REAL.**
1.4 is also missing the message of slide 03e and its largest-gap click (S6, second half). It repeats Mordecai's 18–34 °C range, which now lives in 1.3. Replace the whole of 1.4 with:

> Temperature in Dhaka varies in two ways. It follows a regular annual cycle, cool from December to February and warm from April to September. It also departs from that cycle irregularly, by different amounts each year and each day, and these departures can last for several days. The largest, on 22 January 2024, was 8.7 °C below the smooth seasonal pattern. Between 2022 and 2024 the daily mean temperature ranged from 14.1 °C to 33.8 °C, so the coldest days fell below the lower limit of the range for dengue spread given in Section 1.3, and the warmest came close to its upper limit. A model of Dhaka's temperature therefore has to capture both the seasonal pattern and the random departures.

The removed gap sentences move into **2.1**. Replace its last sentence ("The mechanistic studies discussed in Sections 1.3 and 1.4 … irregular departures.") with:

> Mechanistic mosquito models, in contrast, use a constant or a smooth periodic temperature curve. For example, Mordecai et al. (2017) evaluated mosquito traits at constant temperatures, and Vaidya and Wang (2022) described temperature with smooth seasonal and daily sine waves. We found no study that measures what this random variation does to the mosquito population of Dhaka.

This follows slide 03f, "What is missing" and "Why it matters". The 2.2 box then states the problem, as on the slide.

**4. (verifier M3, downgraded: repetition, not an error) 1.2 repeats the 2023 numbers that slide 03i and 4.2 carry. REAL.**
**5. (verifier S8) The first sentence of 1.2 (Hasan et al., 2024) is on no slide. REAL.** It is correct, but DECISIONS P42 says the document gives no information beyond the slides.
**6. (verifier S5) 1.2's exact total 188,187 hides the 8 missing days and repeats 5.3. REAL.**
**7. (verifier S6, first half) The 03d message "no direct, linear link" is missing from 1.2. REAL.** That message today sits in 5.3, paragraph 2. Slide 03j2 (Data) does not carry it, so it belongs in 1.2.

One replacement for the whole of 1.2 covers items 4 to 7:

> In Dhaka, the capital of Bangladesh, the daily press releases of the Directorate General of Health Services (DGHS, 2022–2024) record about 188,000 dengue hospital cases from 1 January 2022 to 31 December 2024. Cases rose in the second half of every year, but the peak did not come at the same time. In 2022 and 2024 weekly cases peaked in late October or early November. In 2023 the peak came more than three months earlier, with 8,059 cases in the week of 22–28 July. The cases did not simply rise and fall with temperature, and there is no direct, linear link between the two (Figure 3). This is why a nonlinear mosquito model, with a life cycle, delays and randomness, is needed.

Edit that goes with it, in **5.3** (Inspector C to confirm): delete the second paragraph ("Figure 3 shows that the dengue cases do not simply rise and fall … is needed."). The first paragraph already cites Figure 3 and keeps 188,187 and the missing days.

Optional, in **4.2**, to keep "largest outbreak" without repeating it: "… in 2023 alone, the worst year on record, 321,179 dengue cases were reported in the country and 1,705 people died (Hasan et al., 2025)." This matches the 03i notes, "the worst year on record".

**8. (verifier S7) The Abstract overstates the gap. REAL, but mild.** Lab studies do show effects of fluctuations (4.1), and slide 03f and the 2.2 box say "not quantified" or "no study measures". This is the smallest change. Replace "so the effect of these fluctuations is not known." with:

> so the effect of these fluctuations on the mosquito population has not been quantified.

**9. (verifier S2) The lab-study finding is stated three times. REAL.** Items 2 and 3 fix it: the finding is kept only in 4.1.

**10. (verifier S1) The slide 03b and 03c content is in 5.1, not in Section 1. REAL.** Item 2 fixes it.

**11. (verifier S4) The 03a facts are missing. REAL.** Item 1 fixes it.

### MINOR

- **m2 (Abstract, rule D3). REAL, a one-word fix; recommended.** Replace "proportional to the predicted number of adult mosquitoes" with "proportional to the predicted number of adult female mosquitoes".
- **Subsection order. REAL, optional; Anusha decides.** The slide order is: global (03a), spread (03b), temperature and mosquito (03c), Dhaka (03d), Dhaka temperature (03e). The document has 1.2 Dhaka before 1.3 mosquito. Swapping 1.2 and 1.3 would match the slides exactly. It would also change the cross-references "Section 1.2" (now only in 4.2 if the optional text is used), "Sections 1.3 and 1.4" (2.1, 5.1) and "Section 1.3" (new 1.4). The current order also reads well, because the Dhaka subsections 1.2 and 1.4 frame the mosquito subsection.
- **m4. Not on slides, but true.** "cool from December to February and warm from April to September" and 33.8 °C both appear only on the 03e plot and in an 03h "If asked" note. They are kept in the replacement for item 3, because they describe the data shown on 03e. Anusha decides.
- **m3. "cannot regulate its body temperature".** It is not on a slide, but it is a true, plain explanation in Anusha's approved wording. It is kept in item 2.
- **m5. 1.5 repeats the 2.4 point "exact mean and variance provide a check".** This is Anusha's approved MINN wording (P42; checks 93–94). Leave it unless she wants it cut.
- **m6. The Abstract's tense ("will be fitted" … "In preliminary work … was fitted").** This is allowed by B2 and matches 03f. No change needed.
- **m7. The Keywords line is not in the CSRC template.** Anusha decides (H2).
- **Slide 03b notes (for the slide owner).** The notes cite Lambrechts 2011 and Carrington 2013 for "daily temperature swings" changing the 8–12 days. WHO (2025) is the source that supports this; Lambrechts found no significant measured effect on the EIP.
- **Slide 03i notes (for the slide owner).** The notes give "DGHS Bangladesh" as the source of 321,179 and 1,705, while the document cites Hasan et al. (2025). Both are consistent, because Hasan reports the DGHS surveillance figures.

### NOT A PROBLEM

- **m8.** The S3 abstract differences (2021 vs 2022 citation year, 93% vs 93.2%, "hospitalized") are compatible.
- **m9 as written for 5.1.** This is absorbed by item 2: the sentence now cites WHO, which states that daily temperature fluctuations alter the EIP.
- The verifier's "Confirmed" list (title page, Abstract numbers, 1.1 WHO figures, the 1.2 peaks and halves, the 1.4 range, the 1.5 structure): I re-checked the WHO figures, the 22 Jan 2024 values and the Lambrechts reading, and they agree.

## Decision

Not approved yet. Items 1 and 2 must be fixed, and items 3 to 8 should be fixed, using the texts above. The edits to 5.1 and 5.3 must be confirmed by Inspector C. After the fixes, rebuild the PDF and check:
- Section 1 cross-references ("Section 1.3" in 1.4; Figure 3 cited in 1.2).
- No sentence appears twice across 1.x, 2.1, 4.x and 5.x.
- The reference list is unchanged: WHO, Mordecai, Vaidya & Wang, Lambrechts and Carrington are all still cited; Hasan 2024 is no longer cited and must be removed from the list if item 5 is applied.

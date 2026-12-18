# Check 123: round 2, Verifier A (title page, Abstract, Section 1)

Date: 18 Dec 2026. Role: verifier (DECISIONS H3). This check lists problems and fixes nothing.
Checked: `document/proposal.md` lines 1–56, compared line by line (diff) with `document/archive/v8_before_final_2026-12-17/proposal_before_final_4x4_fixes.md`; the round-1 reports 115 and 119; slides `build/slides_v2/03a`–`03g` (visible text and `data-notes`); the built `COMP797_Proposal_Karve.pdf` (23 pages, same build time as `proposal.md`; pages 1–6 rendered and read: title, Abstract, contents, lists, Sections 1–2.2).
Numbers recomputed from `figures/S01_data/common/daily_data.csv`, `figures/S02_temperature_fit/one_wave/results.json` and `research_steps/plugins/mosquito/vaidya_wang_allen.py`. WHO fact sheet re-fetched on 18 Dec 2026 (page dated 21 Aug 2025).

## MUST-FIX

None.

## SHOULD-FIX

None.

## MINOR

**m1. 1.4: part of the 8.7 °C gap is not random.** The sentence "The largest, on 22 January 2024, was 8.7 °C below the smooth seasonal pattern" is correct (recomputed: 14.06 − 22.73 = −8.68 °C). But it follows "departs from that cycle irregularly", so a reader takes all 8.7 °C as a random departure. The one-wave pattern sits above the data in every January: the mean January residual is −3.2 °C over 2022–2024, and −5.0 °C in January 2024. The 03e notes give this caveat only "if asked". Text and slide agree, so no change is required; Anusha decides whether to add it (rule C4).

**m2. 2.1 (Verifier B's part, raised because it carries the moved gap): "this random variation" has no antecedent.** 2.1 never mentions random variation before its last sentence "We found no study that measures what this random variation does …". On slide 03f the phrase follows "Mosquito numbers depend on daily temperature". Option: "… what the random variation of temperature does to the mosquito population of Dhaka."

**m3. 5.1 (Inspector C's part) restates the gap.** "What is not yet known is how the random variation of a real city's temperature changes its mosquito population" repeats the last sentence of 2.1 and the 2.2 box (rule E1). Option: end 5.1 after the pointer sentence, or point back: "… and Sections 2.1 and 2.2 state what is not yet known."

**m4. Figure 3 is cited (1.2) before Figures 1 and 2 (2.4, 4.1).** This was asked for (inspector item 7). LaTeX numbers figures by where they appear, not by where they are first cited, so the numbering is right. Some readers expect first citations in order. It is not a rule breach. No change is needed.

**m5. "more than 188,000" (Abstract) vs "about 188,000" (1.2, slide 03d).** Both are true (188,187). Optional: use "about" in both for one wording.

**m6. 1.3: "The mosquito cannot regulate its body temperature …" now has no citation.** In v8 it cited Mordecai 2017 and Vaidya & Wang 2022. It is common knowledge and is followed by the cited Vaidya & Wang sentence, so this is optional.

**m7. Slide 03a notes (for the slide owner, not the document).** They still say "part of the rise comes from better reporting". WHO has no such sentence (round 1 M1). The document is now correct, but the notes are not.

## Confirmed

**Round-1 items (115/119), each applied as the inspector recommended or better**
- Item 1 / M1, S4, m1 (1.1): applied word for word. The "better reporting" claim is gone. "At risk of dengue", 100–400 million infections and more than 100 countries are added, in the slide 03a order.
- Item 2 / M2, S1, S2, m3, m9 (1.3): applied. The text adds "about" before 8–12 days, which matches WHO ("about 8–12 days"), so it is better than the recommendation. The intermediate-temperature error is gone. The lab-study sentence and the "two places with the same average" sentence are gone. The EIP sentence is cited to WHO.
- Item 3 / S3, S6 second half (1.4 and 2.1): applied word for word. The gap sentences now sit in 2.1, with the 03f wording. 1.4 ends with the 03e message.
- Items 4–7 / M3, S5, S6 first half, S8 (1.2): applied word for word. Hasan 2024 and the 2023 numbers are gone from 1.2. 1.2 uses "about 188,000". The "no direct, linear link" message is in 1.2, and its old 5.3 paragraph is deleted. 4.2 adds "the worst year on record".
- Item 8 / S7 (Abstract): applied word for word ("… on the mosquito population has not been quantified").
- m2 (Abstract): applied ("adult female mosquitoes").
- Hasan et al. (2024) is removed from the text and the reference list (no match left in `document/`). WHO, Mordecai, Vaidya & Wang, Lambrechts and Carrington are all still cited (Lambrechts and Carrington in 4.1).
- Anusha's decisions:
  - The 03b and 03c content is in 1.3, and 5.1 is reduced to pointers.
  - The research question (2.3) matches the slide 03f wording exactly.
  - The Hasan 2024 sentence and reference are removed.

**Slides 03a–03f against Section 1 (meaning, nothing important missing)**
- 03a: every visible fact is in 1.1. "About 29 times" is not written out, but 0.5 million and 14.6 million are both given.
- 03b: the cycle and 8–12 days at 25–28 °C, plus daily swings, are in 1.3. The "where did dengue come from" box is "only if asked" and is rightly left out.
- 03c: in 1.3. The four stages, the aquatic stage, the four optima, "no single temperature is best", and Mordecai's 18–34 °C range with 26–29 °C fastest are all there.
- 03d: in 1.2. About 188,000, the 8,059 peak in 22–28 July 2023, and the no-direct-linear-link message with the nonlinear-model conclusion are there.
- 03e: in 1.4. The seasonal pattern plus random swings lasting days, the 22 Jan 2024 gap of 8.7 °C, and "has to capture both" are there.
- 03f: the research question and the gap are in 2.1–2.3. 1.5 matches 03f and 03g.

**Correctness**
- WHO (re-fetched):
  - "About half of the world's population is now at risk of dengue".
  - "an estimated 100–400 million infections occurring each year".
  - "505 430 cases in 2000 to 14.6 million in 2024".
  - "more than 12 000 dengue-related deaths reported" in 2024.
  - "endemic in more than 100 countries".
  - "spreading to new areas".
  - "The EIP takes about 8–12 days when the ambient temperature is 25–28°C", altered by "the magnitude of daily temperature fluctuations".
  - Infected female mosquitoes, "primarily the Aedes aegypti mosquito".
  - "dengue can be fatal".
- Largest gap: 22 Jan 2024 (t = 751). T_mean = 14.06 °C and the pattern 27.11 + 4.54 sin(2π(t+268.40)/365) = 22.73 °C, so the gap is −8.68 °C, which rounds to 8.7 °C. The parameters match S02 one_wave "fit on all years" (27.1147, 4.5420, 268.395).
- Range: 14.06 °C (22 Jan 2024) to 33.78 °C (29 Apr 2024), so "14.1 to 33.8 °C" is right. 24 days were below 18 °C. The maximum is 0.2 °C below 34 °C.
- Monthly means: Dec 21.8, Jan 19.5 and Feb 22.7 °C; Apr–Sep 29.4–30.6 °C. This supports "cool / warm".
- Dengue total: 188,187 over 1,088 days, with 8 missing days (11 Jan 2023, 16 Feb 2023, 18–23 Jul 2024). So "about 188,000" and "more than 188,000" are both true.
- Weekly peaks (7-day blocks from 1 Jan 2022):
  - 2022: 29 Oct–4 Nov, 3,529 cases.
  - 2023: 22–28 Jul, 8,059 cases.
  - 2024: 2–8 Nov, 2,822 cases.
  So "late October or early November" and "more than three months earlier" hold. The second half of the year dominates in all years (38,259, 103,767 and 37,826 vs 961, 6,067 and 1,307).
- Stage optima from `vaidya_wang_allen.py`, which match "near 33 / 17 / 24" and "levels off above 30 °C":
  - θ(T) is largest at 33.5 °C.
  - μ_a(T) is smallest at 17.4 °C.
  - μ_m(T) is smallest at 24.5 °C.
  - δ(T) is 8.42 at 30 °C, 8.93 at 33 °C, 9.13 at 35 °C and 9.37 at 40 °C (Hill saturation).
- Mordecai 2017: 18–34 °C, peak 26–29 °C, as confirmed in round 1. The wording matches slide 03c.

**No repetition across sections**
- The 2023 numbers (321,179; 1,705) appear only in 4.2.
- Lambrechts and Carrington are cited only in 4.1, plus the reference list.
- The exact figure 188,187 appears only in 5.3. The Abstract and 1.2 give the rounded number.
- The research gap (constant or smooth models; no study) is only in 2.1 and 2.2, except for the 5.1 sentence in m3. The Abstract is the allowed summary (E4).
- The 8–12 days, the stage optima and Mordecai's range now appear only in 1.3.
- The 8.7 °C gap and 22 January appear only in 1.4.

**Cross-references**
- "Section 1.3" in 1.4 is correct: the 18–34 °C range is in 1.3.
- "Figure 3" in 1.2 is the data figure (temperature and weekly cases) in 5.3, as numbered in the List of Figures.
- "Sections 1.3 and 1.4" and "Section 2.1" in 5.1 are correct.
- "Section 1.2" is not cited anywhere any more (the old 5.3 pointer is gone).

**Language and rules**
- No "BSDE" and no "guess".
- US spelling (behavior, analyzed; no -our/-ise forms).
- The tense follows B1–B4: the Abstract plan is in the future tense and the preliminary work in the past; 1.5 is future; the 1.2 data statements are past or present.
- No grammar errors found.

**Rendered PDF**
- Pages i–iv: title page as on the title slide, Abstract, Contents (1.1–1.5 titles unchanged), List of Figures and List of Tables.
- Pages 1–2: Sections 1–2.2 are clean, with no overflow, no broken characters, the °C signs set correctly, and the keybox renders.

## Decision

Section 1, the Abstract and the title page pass round 2. No MUST-FIX or SHOULD-FIX items remain. m1–m7 are optional (m2 and m3 belong to Verifiers B and C).

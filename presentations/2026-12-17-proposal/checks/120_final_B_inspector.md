# 120 Final check, Inspector B (supervisor): Sections 2–4 of the written proposal (18 Dec 2026)

Checked: report `116_final_B_verifier.md` against `document/proposal.md` (Sections 1–5), slides `03f_problem`, `03g_objectives`, `03h_justification`, `03i_importance` (text and `data-notes`), the other `build/slides_v2/` slides (for where each fact is presented), `notes/proposal/PROPOSAL_RULES.md`, `DECISIONS.md` (P38, P39), `docs/04_mosquito_model.md`, `research_steps/plugins/mosquito/vaidya_wang_allen.py`, `prof_review_tracker.md`, `docs/00_professor_requests_tracker.md`, and the sister reports 115 (Section 1) and 117 (Section 5). Only this file was written.

## Independent checks

- Eq. (1) recomputed: θ(27.11) = 0.12381, θ(20.11) = 0.06317, θ(34.11) = 0.15319, mean 0.10818, 12.6% lower. The document's 0.124 / 0.063 / 0.153 / 0.108 / "about 13%" are correct.
- `grep` over all slides: 321,179 and 1,705 appear only on 03i (slide 11). The laboratory-studies sentence is visible only on 03h (slide 10); 03b cites Lambrechts and Carrington in its notes for the virus incubation time only.
- Reports 115 (M3, the 1.3 lab sentence) and 117 (the 5.1 lab sentence) give the same fixes as recommended below, so Sections 1, 4 and 5 stay consistent.

## Result

No MUST-FIX. All numbers, both figures and all literature statements in Sections 2–4 are correct. There are 4 SHOULD-FIX items (one is Anusha's decision) and 9 MINOR or NOT A PROBLEM items.

## Ranked list

### 1. S2: the problem-statement box states the gap as a fact. SHOULD-FIX (confirmed)
Real. Slide 8 says "We found no study that measures …", 1.4 says "To our knowledge …", and laboratory studies (4.1) have measured effects of temperature swings on mosquito traits. So "has not been quantified" without a hedge claims more than the repository and the slide support. "And therefore on dengue risk" is fine, because slide 8's proposed solution ends in dengue risk.

Replace (2.2 box, second sentence):
> As a result, the effect of this random variation on the mosquito population of Dhaka, and therefore on dengue risk, has not been quantified.

with:
> As a result, to our knowledge, the effect of this random variation on the mosquito population of Dhaka, and therefore on dengue risk, has not been quantified.

### 2. S3: the 2023 numbers are in both 1.2 and 4.2. SHOULD-FIX (confirmed, rule E1)
Real. On the slides the numbers are only on slide 11 (Importance), so they belong in 4.2. 4.2 already matches the slide 11 banner, so leave 4.2 unchanged. The only change is in 1.2 (Section 1; agreed with report 115 M3).

Replace (1.2):
> The 2023 outbreak was the largest in the country's history, with 321,179 reported cases and 1,705 deaths (Hasan et al., 2025).

with:
> The 2023 outbreak was the largest in the country's history (Hasan et al., 2025).

(Not a problem: the slide 11 notes credit "DGHS Bangladesh" and the document credits Hasan et al. (2025). Hasan et al. report the DGHS surveillance numbers, so both sources hold.)

### 3. S4: the laboratory-studies fact is written three times (1.3, 4.1, 5.1). SHOULD-FIX (confirmed, rules E1 and E5)
Real. On the slides the fact is on slide 10 only, so 4.1 keeps it unchanged. Delete it in the other two places (agreed with reports 115 and 117):

- 1.3, delete the last sentence: "Mosquitoes reared under fluctuating temperatures differed in survival, development time and virus transmission from mosquitoes reared at a constant temperature with the same mean (Lambrechts et al., 2011; Carrington et al., 2013)."
- 5.1, second paragraph, delete the first sentence: "Laboratory studies have also shown that daily temperature swings change mosquito survival and development even when the mean temperature is the same (Carrington et al., 2013)." The paragraph then begins "In Dhaka, statistical studies have linked weather to dengue cases …".

Both references are still cited in 4.1 and 5.1, so the reference list does not change.

### 4. S1: the research question is worded differently from slide 8. SHOULD-FIX. **Anusha's decision**
Real. Slide 8 says "… change the mosquito population in Dhaka?". The document (2.3) says "… change the predicted mosquito population and dengue risk in Dhaka?". Nothing in the document's version is wrong: slide 8's proposed solution and slide 9's general objective both name dengue risk. But the research question is the one sentence the committee will compare with the slides, and the slide wording was reviewed by the professor (DECISIONS P39). Dengue risk is still covered by the general objective (3.1) and the last sentence of the comparison paragraph in 2.4.

Recommendation, (a): use the slide wording.
> How does random variation in temperature, across seasons and from day to day, change the mosquito population in Dhaka?

Option (b) is also acceptable: keep the current wording on purpose, so that the question matches the general objective word for word, and record this choice in DECISIONS. Section 2 is Anusha's own text, so nothing changes until she chooses.

### 5. Slide 9 notes misdescribe the MINN loss (verifier's "for the record" note). MINOR (notes only, not the document)
Real. The slide 9 notes say the loss compares moments "of the model with those of the data". The tracker (R-D3, Q3) and the document say the moments are matched to runs of the model. The document is correct. The talk has already been given, so this matters only if the HTML or PDF copy with notes is handed in. Optional fix to the notes: "Its loss compares the mean and variance (the moments) of the network with those of many runs of the model, because with random noise the equation has no single solution (moment matching, as in SPINODE)."

### 6. M4: Eq. (1) is given without its range of validity. MINOR
Real but harmless: 20.11, 27.11 and 34.11 °C all lie inside 11.386–40.1461 °C. Optional, after the constants in 4.1: "…and $\varepsilon_\theta=10^{-6}$, for $a_{1\theta}\le T\le a_{2\theta}$ (outside this range the rate is $\varepsilon_\theta$)."

### 7. M2: the MINN training order is written in 1.5, 2.4 and 3.2. MINOR
The three places are consistent with each other and with the slide 9 notes. The order is still open with the professor (tracker Q-a, row 7: "order to confirm"). Make no change now. Once he confirms, keep the order in 3.2 item 2 only.

### 8. 1.4 states the gap again (outside scope, found while checking S2). MINOR
The last sentence of 1.4 ("To our knowledge, how much the irregular departures change the mosquito population … has not been quantified for Dhaka") says the same thing as the 2.2 box. Rule E3 puts the gap in the Problem statement. Pass this to the Section 1 supervisor (report 115 S7). If 1.4 keeps the sentence, item 1 above still applies.

### 9. Cross-references after the Section 1 and 5 edits. MINOR
If report 115 M2 is applied (the first paragraph of 5.1 moved into 1.3), check that "the mechanistic studies discussed in Sections 1.3 and 1.4" (2.1) and "as Section 2.1 explains" (5.1) still point to the right places.

### 10. M5: "organized in four steps". MINOR, optional
Correct English as written. "Organized into four steps" reads a little better.

### 11. M6 and M7: layout and figure legend. MINOR
Empty space on printed page 4, and the 6.8 pt legend in Figure 2. Cosmetic only. Optional.

### 12. M3: "for any temperature input" is missing. NOT A PROBLEM
This comes from the slide 8 speaking notes, not from the visible slide. "Fast predictions" in 4.2 carries the same idea.

### 13. M1: 2.4 contains text that is not on slide 8. NOT A PROBLEM
These sentences are true in the repository (S05_noise_split and the `random_T`, `random_dn`, `random_mosq` flags), they contradict no slide, and the dengue-risk limitation is required by rule C4. The document may give more detail than the slides, as long as it does not contradict them.

## Not a problem (checked)
- Problem-statement first sentence ("generally represent … whereas …") vs. slide 8 ("treat … but …"): same meaning.
- 27.11 / 20.11 / 34.11 °C in the document vs. 27.1 / 20 / 34 °C on slide 10: the same point, rounded on the slide (rule D5 applies to slides only).
- 4.2 "to our knowledge" vs. slide 11 "a link not made in earlier work": the slide 11 notes hedge the same way ("in my literature search I found no study").

## Supervisor decision
Items 1–3 may be applied after Anusha sees the exact text above. Items 2 and 3 also change Sections 1 and 5, so they must be applied together with the fixes from reports 115 and 117. Item 4 waits for Anusha's choice. Nothing goes to GitHub until the edits are made and a supervisor confirms them.

# Inspector C (supervisor, DECISIONS H3): Section 5, final round

Date: 18 Dec 2026. Checks the problems in `117_final_C_verifier.md`. No project file was edited.
Sources used: `document/proposal.md`, `document/COMP797_Proposal_Karve.pdf` (rendered page 14 and page 13), the slides `build/slides_v2/03b, 03c, 03d, 03f, 03h, 03j1, 03j2` (text and data-notes), `references/LenzGanWangVaidya_MINN_R0_JCAM2026.pdf` (full text), `notes/reading/2026-12-13_Lenz2026_MINN_reproduction_number.md`, the Lambrechts et al. (2011) PNAS paper (PMC3088608), `research_steps/plugins/mosquito/vaidya_wang_allen.py`, and `notes/proposal/PROPOSAL_RULES.md`.

## Ranked list

| Rank | ID | Problem | Real? | Class |
|---|---|---|---|---|
| 1 | M1 | Table 2 has an extra header row above its caption (printed page 10) | Yes, reproduced and fix tested | MUST-FIX |
| 2 | S1 | Lenz et al.: "trained with the model equations and the data" | Yes. The paper used no data | MUST-FIX (factual error; also on slide 12) |
| 3 | S2 | Lenz et al.: "Not yet used for random temperature or mosquito models" | Yes. The paper already uses dengue models with the Vaidya–Wang mosquito equation; only "random" is true | MUST-FIX (factual error; also on slide 12) |
| 4 | D | 5.1: incubation time "changes … with daily temperature swings (Lambrechts et al., 2011)" | Yes. In the experiments it did not change; only their model predicts a small change | SHOULD-FIX |
| 5 | S3 | 5.1 second paragraph repeats 1.3, 1.4, 2.1 and 4.1; 18–34 °C is repeated from 1.4 | Yes (rules E1, E3); this paragraph has no 03b/03c content behind it | SHOULD-FIX |
| 6 | S5 | 5.3: "These data are used in step 1" | Yes (rule B2: step 1 is done) | SHOULD-FIX |
| 7 | S6 | 188,187 appears in 1.2 and 5.3 | Yes (rule E1) | SHOULD-FIX |
| 8 | m1 | "for 8–12 days": WHO says "about 8–12 days" | Yes | MINOR (fold into the item 4 fix) |
| 9 | S4 | 1.3 says egg laying is fastest at intermediate temperatures; 5.1 says it rises and levels off | Partly. 5.1 is correct for the Vaidya–Wang rates (δ is an increasing Hill function in the code). 1.3 cites Mordecai et al. (2017), where fecundity is unimodal, so 1.3 is not wrong for that paper. The two sentences read as a clash. Section 1 is outside Section 5 | MINOR (pass to the Section 1 owner) |
| 10 | m3–m9 | other verifier minor items | Checked; none is an error | MINOR / NOT A PROBLEM; keep as is |
| – | m2 | 5.1 leaves out "the newly infected person starts the cycle again" | The cycle is implied | NOT A PROBLEM |

## Details and exact replacement text

### 1. M1 Table 2 header row (MUST-FIX)
- Confirmed: on PDF page 14 (printed page 10), a ruled "Parameter | Meaning | Fitted value" row comes first, then the caption, then the real header. Page 13 ends with white space, so `\needspace{6\baselineskip}` already forces a page break. Longtable then prints its `\endhead` row before the caption.
- Test: I compiled the same pandoc LaTeX in `/tmp` with `\needspace{16\baselineskip}`. The break now happens before the table starts. Page 14 then opens with the caption and a single header, and nothing else on pages 13–14 moves.
- Replacement in `document/proposal.md` (the line just before Table 2):
  - old: `\needspace{6\baselineskip}`
  - new: `\needspace{16\baselineskip}`
- Then rebuild with `document/build/make_final.sh`. It writes `proposal.pdf`, which is byte-identical to `COMP797_Proposal_Karve.pdf`, so copy it over again. Render page 14 to check. Re-check it after the item 5 deletion as well, because the page breaks will move.

### 2–3. S1 and S2 Lenz et al. (2027) (MUST-FIX, smallest wording)
- Evidence from the paper itself:
  - "Data availability: No data was used for the research described in the article."
  - "Unlike purely data-driven neural networks, MINN embeds the governing linear differential equation system … into the learning process."
  - Directly assimilating observational data is listed as a future extension.
  - The loss has only the equation, start and boundary parts (reading note §1).
- The paper applies MINN to vector-borne (dengue) models that use the Vaidya–Wang aquatic equation and the same δ, θ, μ_a, μ_m (reading note §2). So "not yet used for … mosquito models" is false. The paper is fully deterministic, and it names "incorporating stochasticity" as future work, so "not yet used for random models" is true.
- Table 1 (proposal.md line 161):
  - "a network trained with the model equations and the data" → **"a network trained with the model equations"**
  - "Not yet used for random temperature or mosquito models" → **"Not yet used for models with randomness"**
- 5.2 paragraph (line 169), new text: **"Lenz et al. (2027) built the MINN, a neural network trained with the model equations. It has not yet been used for models with randomness. This work will build a MINN that learns the mean and spread of the random temperature and mosquito models by moment matching, as in SPINODE (O'Leary et al., 2022)."**
  - "these models" becomes "the random temperature and mosquito models", because "these" would otherwise have nothing to point to.
- Slide 12 (`03j1_background.html`) has the same error, so it needs the same change. That is for Anusha to approve:
  - Card text: "A network trained with the model equations." / "Not yet used for models with randomness."
  - Notes: "Lenz, Gan, Wang and Vaidya (2027) built the MINN, a network trained with the model equations. Drawback: not yet used for models with randomness. We will build a MINN that learns the mean and spread of our random temperature and mosquito models by moment matching, as in SPINODE (O'Leary et al. 2022)."
- Justification for changing approved text: both sentences are factually wrong about the advisor's own group's paper, and a committee member who co-wrote it would notice.

### 4. D Lambrechts et al. (2011) incubation sentence (SHOULD-FIX; includes m1)
- What the paper found:
  - In the experiments, a large daily range lowered midgut infection and survival. The incubation period "did not seem, in our experiments, to be significantly affected by DTR."
  - Their thermodynamic model predicts that larger daily swings shorten the incubation period a little ("The effect is modest, even at the greatest DTR").
  - So "this time changes … with daily temperature swings" is stated too strongly.
- 5.1 (line 149), replace:
  - old: "the virus grows inside the mosquito for 8–12 days at 25–28 °C before the mosquito can infect a healthy person (WHO, 2025), and this time changes with temperature and with daily temperature swings (Lambrechts et al., 2011)."
  - new: **"the virus grows inside the mosquito for about 8–12 days at 25–28 °C before the mosquito can infect a healthy person (WHO, 2025). This time changes with temperature, and a model predicts that daily temperature swings shorten it slightly (Lambrechts et al., 2011)."**
- Slide 03b (optional, for Anusha): the box "depends on temperature and daily swings" is the same overstatement. The note line could read: "This time changes with temperature; a model predicts that daily swings shorten it slightly (Lambrechts et al. 2011)."

### 5. S3 Repetition in 5.1: one home for each item (SHOULD-FIX)
| Item | One home | Matching slide | Action in 5.1 |
|---|---|---|---|
| Lab studies: daily swings change survival and development at the same mean (Carrington; Lambrechts) | 4.1 Justification | 03h, the only slide that shows it | delete |
| Statistical Dhaka studies leave out the life cycle (Sharmin; Islam) | 2.1 Gap | 03f | delete |
| "What is not yet known …" (the gap) | 2.1 / 2.2 (rule E3: Problem statement = the gap) | 03f | delete |
| Dengue spreads at 18–34 °C | 1.4, where it is compared with Dhaka's 14.1–33.8 °C | 03c | keep only 26–29 °C in 5.1 |

- Delete the whole second paragraph of 5.1 (line 151), starting "Laboratory studies have also shown …" and ending "… changes its mosquito population." Nothing that 03b/03c show is lost.
- Last sentence of 5.1 paragraph 1, replace:
  - old: "Combining the temperature responses of the mosquito and the virus, models predict that dengue spreads between about 18 °C and 34 °C and fastest between 26 °C and 29 °C (Mordecai et al., 2017)."
  - new: **"Combining the temperature responses of the mosquito and the virus, models predict that dengue spreads fastest between 26 °C and 29 °C, within the range given in Section 1.4 (Mordecai et al., 2017)."**
- Outside Section 5 (MINOR, for the Section 1 owner): the last sentence of 1.3 restates the lab-studies fact that 4.1 also gives. Both texts are approved, so leave them unless Anusha wants a strict E1 pass.

### 6. S5 Tense in 5.3 (SHOULD-FIX)
- old: "These data are used in step 1 and will be used in steps 2 to 4."
- new: **"These data were used in step 1 and will be used in steps 2 to 4."**

### 7. S6 188,187 (SHOULD-FIX)
- One home for the exact number: **5.3**. It sits next to the 8 missing days, which is what "on the days with data" needs. This matches the 03j2 notes ("Total 188,187").
- Section 1.2 (line 40):
  - old: "record 188,187 dengue hospital cases from 1 January 2022 to 31 December 2024."
  - new: **"record more than 188,000 dengue hospital cases from 1 January 2022 to 31 December 2024."**
- This matches slide 03d ("about 188,000 hospital cases in three years") and the Abstract ("more than 188,000"). The Abstract is the one place allowed to summarise (rule E4).

### 8. S4 Egg laying in 1.3 vs 5.1 (MINOR, outside Section 5)
- 5.1 is correct for the model used: in the code, δ(T) = 1e-6 + 9.531·T^7.084/(22.55^7.084 + T^7.084) only increases.
- 1.3 cites Mordecai et al. (2017) together with Vaidya and Wang (2022). In Mordecai, egg production peaks at an intermediate temperature, so 1.3 is not false. The two sentences do read as a clash.
- Optional fix in 1.3: "Development is fastest, and mortality is lowest, at intermediate temperatures; mortality rises toward both extremes." (Drop "Egg laying and".)

### 9. Remaining minor items
- m3, m4, m8, m9: correct as written. NOT A PROBLEM.
- m5 and m6: match the slides. Keep them.
- m7 (Figure 3 ticks "8000" without a comma; caption says "to 31 December 2024" while the bars stop at 27 December): MINOR. The comma is rule D5, so fix it if Figure 3 is regenerated anyway.

## Checks after the fixes
1. Rebuild the PDF with `make_final.sh`, copy it to `COMP797_Proposal_Karve.pdf`, render pages 9–16 and check that Table 2 has a single header and that no figure or table moved badly.
2. Run `grep "and the data\|random temperature or mosquito\|188,187\|are used in step"` on proposal.md. Expect exactly one 188,187 (in 5.3) and no other hits.
3. If Anusha approves the slide 12 (03j1) change, apply the same wording there so the slide and the document still match.

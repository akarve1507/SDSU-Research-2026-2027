# Inspector C, round 2: Section 5 Problem background (supervisor, DECISIONS H3)

Date: 18 Dec 2026. Checked `document/proposal.md` Section 5 and `COMP797_Proposal_Karve.pdf` (21 pages) after the M1, S1 and S2 fixes from 125. I fixed nothing.

## Decision: APPROVED

There are no must-fix items.

## Fixes from 125

- **M1 applied.** `\clearpage` now stands before `# Problem background` (line 141), and the old `\needspace{8}` guard there is gone. Section 5 starts at the top of PDF page 11 (printed 7). Table 1 has no stray header row.
- **S1 applied.** The `\needspace{16}` guard before Table 2 is gone. Table 2 sits on PDF page 14 (printed 10), directly under its lead-in sentence. It has one caption and one header. 5.4.3 and 5.4.4 follow it on the same page.
- **S2 applied.** 5.1 is now exactly the approved one-sentence text, and the gap sentence that repeated Section 2 is gone.

## Layout (PDF pages 10–17 rendered with pdftoppm, header rows counted with pdftotext)

- **Header rows:** Table 1 (p. 11), Table 2 (p. 14), Table 3 (p. 16) and Table 4 (p. 17) each have exactly one header line. No page starts with a repeated header.
- **No near-empty page inside Section 5.**
  - PDF 10 is the end of Section 4. It is part-empty because of the planned `\clearpage`.
  - PDF 16 holds Table 3 and 5.5, then the planned `\clearpage` before Section 6.
  - Both of these are acceptable.
- **Figures:** Figures 3, 4 and 5 each sit after the text that cites them, and their captions are complete.

## Lenz et al. (2027)

The wording is "a network trained with the model equations" and "not yet used for models with randomness". The paper (`references/LenzGanWangVaidya_MINN_R0_JCAM2026.pdf`) supports it:
- "MINN embeds the governing" equations, "Unlike purely data-driven neural networks".
- "No data was used for the research described in the article."
- It names "incorporating stochasticity" as a future extension.
- The journal line reads "493 (2027) 118135", which matches the reference list.

## 5.1 accuracy

- 1.3 covers how temperature acts on the virus and the mosquito life stages.
- 1.4 covers how Dhaka's temperature varies.
- 2.1 covers the statistical Dhaka studies (Sharmin et al. 2015; Islam et al. 2021) and the gap.
- Every part of the 5.1 sentence is therefore true.

## Numbers checked against saved outputs

| Item in the document | Source | Match |
|---|---|---|
| Table 2 | S02 `params_all_years`: 27.1147, 4.5420, 268.395, 0.11136, 1.0374, 3.8590, 0.27770, 0.88400, 0.625 | yes |
| Yearly amplitudes 4.31, 4.26, 5.06 | S02 `yearly_amplitudes` | yes |
| 1,026 / 1,095 pairs | S02 `pairs_used` / `pairs_total` | yes |
| 93.2% (SD 0.34), 200 runs, 20 seeds | S03 summary: 93.16, 0.34 | yes |
| 1,096 days, no missing temperature | `daily_data.csv`: 1,096 rows, 2022-01-01 to 2024-12-31, no NaN in the temperature columns | yes |
| 8 missing dengue days, with their dates; 188,187 cases | `daily_data.csv` `dengue_cases_dhaka`: 8 NaN on exactly those dates; sum 188,187 | yes |
| Table 3, observed: 27.11, 31.28, 23.56, 3.86 | `daily_data.csv` column means: 27.1147, 31.2828, 23.5649, 3.8590 | yes |
| Table 3, model: 27.09, 31.01, 23.15, 3.93 | `build/build_opening.py` asserts (lines 87–88) | yes |
| All Table 3 values within 0.5 °C | largest gap 0.41 °C (minimum) | yes |

## Section 5 against slides 03j1–03m1

- 03j2, 03k1, 03k2, 03k3, 03l and 03m1 match the document in every number and claim.
- Known differences, none of which needs a change in the document:
  - **03j1 (slide 12) Lenz wording.** The slide still says "trained with the model equations and the data" and "not yet used for random temperature or mosquito models". The document is the correct one. The slide should take the document's wording once Anusha approves it.
  - **03j2** says "Used in steps 1 to 4", while 5.3 says "were used in step 1 and will be used in steps 2 to 4". The meaning is the same, and the document's tense is correct.

## Minor items, carried over (no action needed for approval)

- Figure 3 is first cited in 1.2, before Figures 1 and 2.
- The Figure 3 y-axis ticks read "8000" without a thousands comma.

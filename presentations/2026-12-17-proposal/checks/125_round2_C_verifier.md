# Verifier C, round 2: Section 5 Problem background

Date: 18 Dec 2026. Role: verifier (DECISIONS H3). I fixed nothing.
Scope: `document/proposal.md` Section 5 (5.1–5.5, Tables 1–3, Figures 3–5, Eqs. 2–6). I checked the built `COMP797_Proposal_Karve.pdf` (23 pages, PDF pages 11–17), rendering it with pdftoppm. I compared it with the previous version, `archive/v8_before_final_2026-12-17/proposal_before_final_4x4_fixes.md`, and with the round-1 reports 117, 119 and 121.

## MUST-FIX

**M1. Table 1 now has a stray header row. It is new in this build (PDF page 11, printed page 7).**
- What the page shows:
  - The page opens with a lone ruled row: "Part | Starting point | Drawback | How this work will overcome it".
  - Below it come the heading "5 Problem background", then 5.1, then 5.2, then the real Table 1 with its caption and header.
- Cause: this is the same longtable fault as the old Table 2. The `\needspace{8\baselineskip}` before `# Problem background` forces a page break, but TeX only carries it out once the longtable has started, so the table's repeated header lands at the top of the new page. Shortening 5.1 moved Table 1 onto that page.
- Fix, tested in `/tmp` with the same `make_final.sh` command: replace that guard with `\clearpage`, in the raw-LaTeX block just before `# Problem background`.
  - Result: the stray row is gone.
  - Section 4 already ends on a part-empty page, so the only other change is a small reflow on PDF pages 11–12.

## SHOULD-FIX

**S1. Table 2 is now correct (one header, caption on top), but printed page 10 (PDF 14) is almost empty.**
- That page holds only 2 lines ("same type of regression … Table 2 lists the fitted values.") and is otherwise blank.
- Cause: `\needspace{16\baselineskip}` (the first of the two such lines in proposal.md, before Table 2) pushes the table to the next page.
- Fix, tested together with the M1 fix: delete this guard.
  - Table 2 then sits on the same page as its lead-in sentence, with one header and no stray row.
  - 5.4.3 and 5.4.4 follow it on that page. Figures 4 and 5 and Table 3 each move up one page.
  - The PDF becomes 22 pages. A check of all pages found no duplicated header in Tables 1–4.
- If the page count must stay at 23, apply M1 alone.

**S2. The gap sentence in 5.1 repeats Section 2 (rules E1 and E3).**
- The sentence: "What is not yet known is how the random variation of a real city's temperature changes its mosquito population."
- It repeats the end of 2.1 ("We found no study that measures what this random variation does to the mosquito population of Dhaka") and the 2.2 problem statement.
- Round 1 (121, item 5) also asked for it to be deleted. The 119 replacement text kept it.
- This is Anusha's call, because she approved the linking paragraph. The smallest fix is to end 5.1 after its first sentence.

## MINOR

- **m1. Slide 12 (`03j1_background.html`) still has the old Lenz wording**, in both the card and the data-notes:
  - "A network trained with the model equations and the data."
  - "Not yet used for random temperature or mosquito models."
  - The document now has the new wording, and **the document is the correct one.** The paper (`references/LenzGanWangVaidya_MINN_R0_JCAM2026.pdf`) says:
    - "No data was used for the research described in the article."
    - MINN "embeds the governing … equation system" in the learning, unlike "purely data-driven neural networks".
    - It already applies MINN to "vector-borne transmission" models.
    - It lists "incorporating stochasticity" as a future extension.
  - So "trained with the model equations" and "not yet used for models with randomness" are both accurate, and the slide text is wrong. The slide should take the wording given in 121, item 2, once Anusha approves it.
- **m2. Slide wording differs slightly from the document:**
  - 03j2 says "Used in steps 1 to 4"; 5.3 says "were used in step 1 and will be used in steps 2 to 4". The meaning is the same, and the document's tense is correct (rule B2).
  - 03j1 says "Add random temperature and events"; Table 1 says "… random life events". Same meaning.
  - No change is needed for either.
- **m3. Figure 3 is first cited in 1.2, before Figures 1 and 2.**
  - Cause: the "no direct, linear link" sentences moved from 5.3 to 1.2.
  - The figure stays in 5.3 and the reference resolves correctly. The citation order is just unusual, so this is acceptable.
- **m4. Carried over from round 1 (m7):** the Figure 3 y-axis ticks read "8000" with no thousands comma (rule D5). Fix it only if the figure is regenerated.

## Confirmed

**Round-1 fixes, each applied as recommended**
- Table 2's stray header is gone. PDF page 15 shows the caption, then a single header.
- The Lenz wording in Table 1 and the 5.2 paragraph matches 121 exactly, and the paper supports it. "These models" now reads "the random temperature and mosquito models".
- 5.3 reads "These data were used in step 1".
- The second paragraph of 5.3 (Figure 3, no linear link) has been removed. Its content is now in 1.2, matching slide 03d's notes.
- The old second paragraph of 5.1 (lab studies, statistical studies) has been removed.
- 188,187 now appears only in 5.3. Section 1.2 says "about 188,000".

**The 5.1 linking paragraph**
- It is exactly the text proposed in 119.
- Its claims are true:
  - 1.3 now covers the virus cycle, the life stages, the stage optima and the Mordecai range.
  - 1.4 covers how Dhaka's temperature varies.
  - 2.1 covers Sharmin et al. (2015) and Islam et al. (2021).
- Lambrechts, Carrington, WHO and Mordecai are all still cited elsewhere.
- The Hasan et al. (2024) entry was removed from the reference list, and nothing cites it any more.

**Numbers**

| Item in the document | Source value |
|---|---|
| Table 2 | `S02 .../results.json`: T_m 27.1147, ε̄_m 4.5420, φ_m 268.395, r_m 0.11136, σ_m 1.0374, ε̄_d 3.8590, r_d 0.27770, σ_d 0.88400, φ_d 0.625 |
| 1,026 / 1,095 pairs | pairs_used / pairs_total in the same file |
| 93.2% (SD 0.34) | `S03 .../results.json`: 93.16% (SD 0.34) |
| 1,096 days | `daily_data.csv`: 1,096 rows, 2022-01-01 to 2024-12-31, no missing temperature values |
| 8 missing dengue days | 2023-01-11, 2023-02-16 and 2024-07-18 to 2024-07-23 |
| 188,187 cases | sum of the dengue column |
| Table 3, observed column | the CSV gives 27.115, 31.283, 23.565 and 3.859 |
| Table 3, model column | asserted in `build_opening.py` |

**Equations and the rest of 5.4**
- Eqs. 2–6 and all of 5.4 are unchanged from the previous version (checked with diff). They are correct, as round 1 confirmed against the code.

**Match with the slides**
- 03k1, 03k2, 03k3, 03l and 03m1 have not been edited since round 1, and 5.4 has not changed, so they still match.
- 03j1 matches apart from m1. 03j2 matches.

**Repetition**
- Apart from S2, I found no repeated fact, number or figure between Section 5 and Sections 1, 2 and 4.

**Words**
- No "BSDE" and no "guessed".
- US spelling throughout.
- Tenses follow rule B2: past for step 1 and the data work, future for the plan.
- I found no grammar errors in Section 5.

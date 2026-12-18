# 95 — Section 3 (Objectives) verifier

Checked: `document/proposal.md` §3 (lines 90–108), `document/proposal.pdf` (built 23:22), `document/COMP797_Proposal_Karve.pdf` (built 23:15), slides 8 (`03f_problem.html`), 9 (`03g_objectives.html`), time budget (`06_time_budget.html`), proposal Abstract and §1–2, §5.5, §6, §7, PROGRESS.md.

## MUST-FIX

1. **The submission PDF is out of date.** `COMP797_Proposal_Karve.pdf` (named as the submission file in PROGRESS.md line 93 and the proposal README) was built at 23:15, before the last edit of `proposal.md` (23:22). It still lists "3.3 Expected outcomes" in the Table of Contents and still contains that section. `proposal.pdf` and `proposal.docx` are current (no "Expected outcomes"). Rebuild with `build/make_final.sh` and copy the result to `COMP797_Proposal_Karve.pdf`, then update the page count in PROGRESS.md if it changes from 24.

## MINOR

1. **Step 2 says the MINN learns the mosquito model, but the mosquito model is built only in step 3.** This follows slide 9 word for word, so it does not break the "same information as the slides" rule. But in §5.5 and Table 5, step 2 is "MINN for temperature", and the MINN is trained on the mosquito model in step 4. A reader of §3 may ask how step 2 can learn a model that does not exist yet. Possible wording: "Build a MINN that learns, by moment matching (matching the mean and the variance), first the temperature model and later, in step 4, the mosquito model." Keep it as it is if Anusha wants it to match the slide exactly.
2. **Step 1 has information that is not on slide 9:** "This step has been completed, and its results are presented in Section 5.4." It is supported elsewhere: the time-budget slide marks step 1 as "Fall 2026, completed", the Abstract describes the preliminary work, and PROGRESS.md marks the temperature model as done. "Section 5.4" is the correct cross-reference (5.4 is "Preliminary results: the stochastic temperature model"). Keep it, or cut it if the rule is strictly "slide 9 only".
3. **Introductory sentence:** "four steps, each with its own specific objective, and a fifth step" is a little redundant, because each step *is* the objective. Slide 9 does not number the dengue step, but the time-budget slide and Table 5 call it "5", so numbering it 5 is consistent. One option: "The specific objectives are organized in four steps, with a fifth step if time allows."
4. **Small wording difference in step 4:** the slide has "dengue risk", and the document has "the dengue risk in Dhaka". This is fine, and only noted for completeness.

## Checks passed

- **Slide 9 → §3, nothing missing.** The general objective matches the slide word for word. Steps 1–4 and the "if time allows" dengue step are all present, with the same content (2022–2024 data; moment matching; aquatic and adult female mosquitoes; random temperature and life events; predict the population and dengue risk and show the effect of temperature randomness; compare with Dhaka hospital cases).
- **Extra details come from approved sections.** "Matching the mean and the variance" is in the Abstract and §1.5. "Egg laying, development and death" as random life events is in the Abstract and §2.4. The dengue model "if time allows" is in the Abstract and §2.4.
- **Correct for the project.** Step 1 is complete (PROGRESS.md: S01–S03 built, 93.16% coverage). Moment matching means matching the mean and variance (Eq. 8, §5.5.1). The life events match Eq. (10): egg laying, development, aquatic death and adult death, which together are "death". The order temperature → MINN → mosquito → final results → dengue matches the time-budget slide.
- **Consistency after 3.3 was deleted.** No "Expected outcomes" or "3.3" remains in `proposal.md`. §1.5 ("Section 3 sets out the objectives") is still correct. Every "Section 5.4" or "5.4.x" reference points to existing subsections. Steps 1–5 match Table 4 (steps 1–4), §7.3 Development stages (1–5), Table 5 (steps 1–5, with step 5 "if time allows"), the Gantt chart (steps 1–4) and §7.2 ("dengue model of step 5").
- **Grammar and US spelling.** No errors found ("organized" uses US spelling; the sentences are complete; the long relative clause in step 3 is grammatical).
- **Layout of `proposal.pdf`.** The TOC (page iii) lists 3, 3.1 and 3.2 only, with no 3.3. Section 3 is on page 4, as the TOC says. The keybox, the numbered list and the bold labels render cleanly, with no overflow or awkward breaks; Section 4 follows on the same page.

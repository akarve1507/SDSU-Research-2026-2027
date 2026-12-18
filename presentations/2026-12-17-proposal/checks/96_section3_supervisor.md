# 96 — Section 3 (Objectives) supervisor

Checked against: `checks/95_section3_verifier.md`, slide 9 (`build/slides_v2/03g_objectives.html`), `document/proposal.md` §3 (lines 90–108), `document/COMP797_Proposal_Karve.pdf`, `document/proposal.pdf`, PROGRESS.md.

## Verifier findings and fixes

| # | Finding | Real? | Fix confirmed |
|---|---|---|---|
| MUST-FIX 1 | Submission PDF out of date (still had 3.3 Expected outcomes) | Yes | Yes. `proposal.md` 23:24:18, `proposal.pdf` 23:24:20, `proposal.docx` 23:24:21, `COMP797_Proposal_Karve.pdf` 23:24:21 (all built after the last source edit). `COMP797_Proposal_Karve.pdf` is byte-identical to `proposal.pdf`; 23 pages (pdfinfo). TOC lists 3, 3.1, 3.2 only, page 4; no "3.3" and no "Expected outcomes" in the PDF, `proposal.md` or `proposal.docx`. PROGRESS.md line 93 says "23 pages" (the "24 pages" on lines 12 and 164 are about the slide deck, correct). |
| MINOR 1 | Step 2 order (MINN learns the mosquito model before it exists) | Yes, minor | Yes. Added sentence "It will learn the temperature model first, and the mosquito model once that model is built, in step 4." matches the Abstract (line 52), §2.4 (line 80), Table 4 (step 4 "train the MINN on the mosquito model", line 346), §7.3 step 4 (line 373) and Table 5 / Gantt ("Step 2: MINN for temperature"). Slide-9 notes say the same ("trained by the temperature model and then the mosquito model"). |
| MINOR 2 | Step 1 "completed, results in Section 5.4" not on slide 9 | Real but acceptable | Kept, correctly: supported by the time-budget slide (step 1 completed) and PROGRESS.md; Section 5.4 is the correct cross-reference. |
| MINOR 3 | Intro sentence slightly redundant | Style only | Not changed; acceptable, grammatical, and consistent with Table 5 numbering the dengue step 5. |
| MINOR 4 | "the dengue risk in Dhaka" vs slide "dengue risk" | Not a problem | No change needed. |

## Slide 9 rule

Every item on slide 9 is in §3 as full sentences: general objective (word for word), steps 1–4 (2022–2024 data; moment matching; aquatic and adult female mosquitoes; random temperature and random life events; predict population and dengue risk and show the effect of temperature randomness), and the "if time allows" dengue model compared with Dhaka hospital cases. Additions (MINN full name, mean and variance, egg laying/development/death, step order, step 1 status) are all from approved sections and correct for the project. No "BSDE", no "guessed".

## Optional nit (not blocking)

"once that model is built, in step 4" could be read as "built in step 4" (it is built in step 3, learned in step 4). Possible wording if Anusha wants it tighter: "It will learn the temperature model first and, in step 4, the mosquito model built in step 3."

## Decision

APPROVED.

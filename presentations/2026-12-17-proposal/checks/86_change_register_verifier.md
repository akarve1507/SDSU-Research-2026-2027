# 86. Verifier report: Professor change register (docs/13)

Files checked: `docs/13_professor_change_register.md`, `docs/13_professor_change_register.csv`, `tools/make_change_register_figure.py`, `figures/change_register/changes_by_month_and_area.png`.
Report only; nothing was edited.

## What was checked

1. **Rows checked against their sources (60 rows):** all 15 rows from 16 Dec (104–118), all 13 from 10 Dec (51–63), the 7 Dec rows (22–38), all November rows (10–20), the October rows (1–9), and 10 others (21, 66, 72, 75, 84, 89, 93, 95, 96, 99–101). Sources used: DECISIONS.md (parsed the "By" column of every row), `docs/00_professor_requests_tracker.md`, `prof_review_tracker.md`, `notes/meetings/2026-12-07…`, `…2026-12-10…`, `…2026-12-16…`, `docs/07_project_timeline.md`, the PROGRESS.md meeting log, `presentations/2026-12-17-proposal/document/proposal.md`, and `git show`.
2. **Git hashes:** all 63 hashes cited exist, and each commit message matches the row. Every file count cited (750dfdc 137, 942186d 121, b56ed6f 331, d71f7c2 201, e5cf6af 126, ba65f5f 129, 82ac716 101, a53742a 129, 7d1794d 103, f3e13b3 315, 9b9162c 9) and "b469aec (353 lines removed)" match `git show --stat`. The first commit is 190e444 on 2026-12-07, as the text says.
3. **Paths:** every path in the register exists, including the "earlier version kept" paths, once shorthand such as `docs/09` or `research_steps/S07` is expanded: `build/slides_draft_archive/03m2_temp_heldout_removed_2026-12-16.html`, `03n_minn_moments_removed_2026-12-16.html`, `build/archive/03n_minn_moments_before_wmv.html`, `script/archive/speaking_script_2026-12-15_50min.md/.pdf`, `document/archive/v1_two_waves` … `v7_before_formal_v2`, `notebooks/archive/v1…v5`, `paper/archive/` 5–17, the S09b archives, the DiMo talk v1–v3 archives, `notes/plans/archive/*`, `notes/s3/archive/*`, the handwritten images and the rest.
4. **"Requested by":** every DECISIONS-based row matches the DECISIONS "By" column. The 72 Anusha rows are exactly the Anusha-"By" rows except F1. The 6 joint rows are A1, A4, C1, F1, G3 and G8. The 40 professor-only rows are 18 DECISIONS rows (with A10 counted as his comment, as stated) plus 7 rows from meeting notes, email or slides, plus 15 rows from 16 Dec. P39 and P40 have no "By" entry, as the register says.
5. **16 Dec rows** match the meeting note sections 1–9 and prof_review_tracker rows 1–17 (slide numbers 6/11/13/20, 8/9/12/14/19/21, 18, 20, 21; averages over 1,096 days). Proposal claims check out: Figure 5 is the 2024 test year (proposal.md line 225–227). Section 5.5.1 is "Step 2: MINN with moment matching" when the headings are numbered, and Eq. (8) is `\tag{8}` at line 237. sample/deck.pdf has 24 pages.
6. **No old method name** in the register, the CSV or the script. Quotes are short and come from the meeting notes, DECISIONS or the PROGRESS log. No transcript text is quoted at length.

## Counts (item 2): all correct

- Recomputed from the CSV: 118 rows. 46 professor rows (40 alone + 6 joint) and 72 Anusha rows.
- Professor rows by month: 8 / 8 / 30. By area: Temp 6, NN 9, Mosquito 7, Dengue 1, Validation 4, Slides 15, Scope 4, Data 0, Workflow 0.
- Anusha rows by month: 1 / 3 / 68. By area: Data 1, Temp 4, NN 4, Mosquito 1, Dengue 7, Validation 1, Slides 38, Workflow 8, Scope 8.
- Both markdown tables match these numbers cell by cell. The date line (8 · 3 · 1 · 4 · 2 · 13 · 15) also matches.
- Every one of the 118 markdown table rows matches its CSV row in all text columns (no differences found).
- `python tools/make_change_register_figure.py` runs without errors and prints "saved … from 118 rows". The output PNG is byte-identical to the committed one (same md5, 1784×845). The figure shows n = 46 and n = 72 and bar totals 8/8/30 and 1/3/68. Axes are labelled and the legend lists all 9 areas.

## MUST-FIX

**M1. Row 117 status is out of date (R-H7 was updated).**
- Location: `docs/13_professor_change_register.md` line 180, last column; CSV line 118 (`row 117`), column `status`.
- Current text: "prof_review_tracker row 16: done; requests tracker R-H7: script to rewrite and cut (the two trackers differ)".
- The requests tracker R-H7 (working copy, line 90) now reads "✅ / 🔄 | speaking script rewritten for the final deck at about 45 min (Anusha's choice; cut list ready for 30 min)".
- Suggested text: "Done: script about 45 min (Anusha's choice), cut list ready for 30 min (prof_review_tracker row 16; tracker R-H7)".

**M2. Section 4 open-requests table still lists R-H7 / review row 16 as open, with the old tracker text.**
- Location: md line 255.
- Current text: "review tracker: ✅ … ; requests tracker: ⬜/🔄 "speaking script to rewrite and cut"".
- Suggested fix: delete this row, because the item is now done in both trackers and the table is headed "Professor's requests not finished". If you want to keep it, change the cell to "✅ in both trackers (script about 45 min, Anusha's choice; cut list ready for 30 min)". Keep the row 17 line ("Send him the final deck", 🔄).

## SHOULD-FIX

**S1. Row 117: the "cut list prepared" claim has no source among the cited evidence.**
- Location: md line 180 / CSV row 117, columns `what_changed` and `evidence`.
- No cut list is in `script/speaking_script.md` or `checks/85`. The list appears only in PROGRESS.md "Next steps" item 3 (line 95): "if the professor holds the talk to 30 min, cut the references, the step-folder paragraph, background detail and one model run".
- Suggested fix: add "PROGRESS.md next steps item 3 (cut list)" to the evidence.

**S2. Row 12 (DECISIONS C1) is counted with the professor's rows, but its recorded evidence quotes only Anusha.**
- Location: md line 75 / CSV row 12.
- DECISIONS C1 "By" says "Prof/Anusha", so the counting rule is followed. But the C1 notes quote only Anusha ("we just want it for the stochastic equation and the actual dataset…"). docs/07 #9 also says "Anusha said: only the stochastic temperature equation + the actual data".
- Suggested fix: keep the count (it follows DECISIONS) and add to the Requested-by cell: "(the recorded wording is Anusha's; docs/07 #9)". This keeps the professor's count from looking larger than the evidence shows.

**S3. Row 59 is marked "Prof." but cites DECISIONS G8, which is a joint row and is also counted as row 60.**
- Location: md line 122 / CSV row 59, `source`.
- The request itself (predict the mosquito population; change the temperature values and show the effect) is 10 Dec section 7, which is the professor's.
- Suggested fix: change the source to "notes/meetings/2026-12-10 section 7; tracker R-C1, R-C2, R-C3 (see also DECISIONS G8, row 60)". This makes clear that G8 is not counted twice.

## MINOR

- **m1. Row 1 source "docs/07 #2" is not about the T(t) form.** docs/07 #2 is about the sin/cos form, which is row 2. Suggest citing DECISIONS A1 only.
- **m2. Row 18 quote is altered.** The row has "1 and 0 perfect, if not then deviate". The recorded wording (docs/07 #14) is "1 & 0 → perfect, if not then deviate". Either quote it exactly or drop the quote marks.
- **m3. Row 22 loss description.** The row says "+ initial condition". The 7 Dec note says "+ Data", and initial and boundary conditions are mentioned for the PDE. F2 does list "initial condition²". Suggest "(equation residual)² + (model − data)² (initial/boundary conditions for the PDE)", or cite F2 for the initial-condition term.
- **m4. Row 61 reference count.** The row says "7 MINN/SDE references added". Tracker R-F1 says "6 papers + 1 web overview (5 papers stored)". Suggest "6 papers and 1 web overview listed in references/README.md".
- **m5. Row 11 typo.** "Paper sections 8 left empty" should be "Paper section 8 (discussion and conclusion) left empty".
- **m6. Summary line 16 ("43 changed project files").** This is debatable for row 11 (B3: sections left empty, so possibly no file change). Either recheck it, or write "43 led to recorded work".
- **m7. Requested-by cells repeat themselves.** For example "**Prof. + Anusha**: Prof + Anusha (DECISIONS A1)". Suggest "**Prof. + Anusha** (DECISIONS A1: "Prof + Anusha")", or keep the bold label only and leave the raw "By" text to the CSV.
- **m8. Figure: one-item segments are hard to see.** With `edgecolor="white", linewidth=2` (script line 61), a single item draws as a thin sliver. Anusha's Oct–early Nov bar (1 item) is barely visible, and so are the Data, Mosquito and Validation segments in Anusha's Dec bar. Suggest `linewidth=0.8`.
- **m9. Month categories overlap.** "Oct–early Nov" and "Nov 2026" both cover early November. The labels already say "(day not recorded)". Optionally add one sentence under the summary saying the first column is Phase 1 of docs/07 and the second is Phases 2–4.

## Item 3: tone

There is no blaming, emotional or opinion wording in either file. A search found no "again", "suddenly", "kept changing", "took back", "wasted" or similar. No hours or effort estimates are given (line 3 says so explicitly). Every row cites a source. The phrase "the professor partly took back the 7 Dec loss" appears in DECISIONS G3 and in the meeting note heading, and the register correctly does not repeat it. The quoted "so remove the rain part!" (row 91) is Anusha's own wording as recorded in DECISIONS P26, so it is acceptable.

## Item 4: final deck consistency

Apart from M1 and M2, the register matches the final state:
- 24-slide final deck: section 3 line 228, row 118.
- MINN moment-matching slide made, then removed at Anusha's request: row 114 and section 3.
- 2024 test slide made, then removed at Anusha's request: row 113 and section 3.
- Both removed slides are archived in `build/slides_draft_archive/`, and both files exist.
- Both topics stay in the written proposal (Figure 5; section 5.5.1, Eq. (8)).

## Verdict

The register is accurate and complete in sources, counts, paths, hashes and attribution, and the figure reproduces exactly. Fix M1 and M2 (R-H7 now done) before committing. S1–S3 are recommended; the minor items are optional.

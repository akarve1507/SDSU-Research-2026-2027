# 84 Supervisor check before the GitHub push (16 Dec 2026)

Role: independent supervisor (DECISIONS H3). I checked the work and reported problems. I did not edit, commit or push anything. The only files changed by my checks are the build outputs I was asked to regenerate (see the last section).

## Verdict: FIX FIRST

The deck, the written proposal and the rule checks are in good shape. However, four small problems must be fixed before the push. One speaker note still points to the removed 2024 slide. Two trackers still describe slides that were removed. A stale speaking script and a 25-page draft PDF would go up with a blanket `git add`. Each fix takes a few minutes. After the fixes, a short recheck of items 1–4 below is enough.

## Ranked problems

### Must-fix

1. **Speaker note points to the removed 2024 test slide.**
   - Where: `build/slides_v2/03l_temp_band.html` line 7, and the same line in `build/slides_draft/03l_temp_band.html`, in the notes of slide 17 ("tb2").
   - Text: "- Next: can the model predict a year it has not seen?"
   - Problem: the next slide is now 18, "model versus observed". This line was added in this round, replacing "This is step 1, the preliminary work. Steps 2 to 4 come next."
   - Fix: reword it to match slide 18, for example "- Next: how close is the complete model to the observed temperatures?". Then rebuild `sample/deck.html` and `sample/deck.pdf`.

2. **`docs/00_professor_requests_tracker.md`, section H, does not match the final deck.**
   - R-H1 to R-H6 say "✅ draft" and "final on Anusha's 'finalize'". The deck has now been finalized.
   - R-H3 says "new slide 19". The MINN moment-matching slide was removed from the deck and is covered in the written proposal, §5.5.1.
   - R-H5 says "new slide 18: fitted on 2022–2023, 87.8% of 2024 days inside the predicted 95% band". This is wrong. Slide 18 is now the complete model against the observed data (27.11/27.09, 31.28/31.01, 23.56/23.15, 3.86/3.93 °C). The 2024 test was removed from the deck and appears in the proposal as Figure 5.

3. **`prof_review_tracker.md` does not match the final deck.**
   - The header still says the changes are only in the draft and move to the final deck on "finalize". The deck has been finalized.
   - Row 11 ("Data slide: cases") has the wrong text in its last two cells: "removed … Removed from the deck on 16 Dec at Anusha's request … method stays in the written proposal, Section 5.5.1". That text belongs to row 13, the MINN slide.
   - Row 13 still says "New slide … 20 (new) ✅", but this slide was removed.
   - The slide numbers are from the 25-slide draft. In the final deck, Software is 19 (not 20), Feasibility is 20 (not 21) and Time budget is 21 (not 22). Rows 3, 6, 13, 14 and 15 need updating.

4. **Untracked files that must not go up with a blanket `git add`.**
   - `script/speaking_script.md` and `script/speaking_script.pdf` (dated 15 Dec, never committed):
     - They still contain the removed Abstract section.
     - They contain "combined" or "combine the models" on lines 22, 89, 120, 165 and 187, which breaks the professor's 16 Dec rule.
     - They contain "admissions" on lines 59, 61, 63, 64, 90 and 125.
     - They plan a 50-minute talk, but the talk is now 30 minutes.
     - The tracker (row 16) already marks the script as not started.
     - Fix: leave `script/` out of this commit until the script is rewritten, or archive it.
   - `sample/deck_draft.pdf` (3.8 MB, 25 pages): this is the pre-finalize draft, superseded by `sample/deck.pdf` (24 pages). Do not push it, or move it to `sample/archive/`, or add it to `.gitignore`. Pushing it would add a large, outdated file.

### Should-fix

5. **Importance slide still says "hospitalized".**
   - Where: `build/slides_v2/03i_importance.html` line 26 (visible banner) and line 2 (notes): "people in Bangladesh were hospitalized with dengue in 2023". The same text is in `slides_draft`.
   - Why: report 81 #2 flagged this wording, and it was fixed in the proposal ("321,179 reported cases"). The deck now disagrees with the proposal, and with the professor's request to say "cases" (P39).
   - Suggested text: "dengue cases reported in Bangladesh in 2023, and 1,705 deaths."

6. **PROGRESS.md is only partly updated.**
   - The meeting log has no 2026-12-15 or 2026-12-16 entry. The professor's deck review meeting is not logged. CLAUDE.md asks for "done / next steps / meeting log".
   - "Next steps" still reads "From 2026-12-15".
   - Item 3 there says "rehearse against the 50-minute slot". The talk is now 30 + 30 minutes.
   - Item 4 says the 2024 test-year check is "not shown in the proposal". It is now Figure 5.

7. **The MINN order is still open (known, Q-a), and the deck and proposal differ slightly on step 4.**
   - The proposal is now consistent: the MINN is trained on temperature in step 2 and extended to the mosquito model in step 4 (lines 57 and 272; Table 4 step 4 lists "NumPy, PyTorch"). DECISIONS P39 records the same.
   - The deck does not say this. The Software slide lists step 4 with NumPy only. The step-4 notes on slides 9, 19 and 21 do not mention extending the MINN. The time budget row is still "MINN for temperature".
   - This is acceptable as a known open question to confirm with the professor. Anusha should know about the difference in case the committee asks.

### Minor

8. **DECISIONS P39 and P40 have only two cells.** The table has four columns (#, Decision, Why/detail, Who), so the "Why" and "Who" cells are missing. For example, add "| Professor's review 16 Dec; Anusha's finalize | Prof. Vaidya / Anusha |".
9. **"I" and "we" still mixed in proposal §5.4.1.** It says "we write the temperature …" (line 129), while 5.4.2–5.4.4 use "I". This is report 83 should-fix 4. It is defensible under P40/B3 (where "we" marks a joint choice), but still open.
10. **Proposal §7.2 limitations (line 308).** "widens the band near early April and early October" would be more exact as "narrows and then widens the band around …", to match the corrected §5.4.1. The deck notes for slides 17 and 18 say the band "bulges" there, which is an acceptable simplification.
11. **Leftover Abstract code in `deck_template.html`.** The `#abstract` CSS (lines 40–47), `drawAbstract` (lines 281–310) and the `p===1` branch remain (report 80, T1). The code cannot be reached and causes no errors. The `NOTES[1]` entry that contained "combined" is now an empty string, so report 80's C1 is fixed.
12. **References slide, item 6 tag.** It still reads "learning the mean and spread" (report 80, K6). This is optional now that the moments slide is gone.
13. **Background slide uses present tense.** It says "How we overcome it" (`03j1_background.html`). The proposal's Table 1 was changed for this point. Slide 12 could say "How we will overcome it" (P37 future tense).

## Results of the checks requested

### 1. Must-fix items from reports 80–83

| Report | Must-fix | Status in current files |
|---|---|---|
| 83 | Variance explanation in §5.4.1 | **Fixed.** The Itô-isometry formula is removed. Line 157 now uses the sign of a(t) = ω_m cot θ_m − r_m: negative before each zero (damping), positive after (growth), singular at the zeros, so the band narrows and then widens. §5.4.4 (line 204) refers to it correctly. 83 should-fix 1 (line 247, "same lower bound") and should-fix 2 (lines 157 and 274, "apart from the short periods around the zeros") are also fixed, as are should-fix 3 (no uncited "centre of transmission"), should-fix 5 (Table 1 wording, lines 105–106) and minor items M2–M4. |
| 80 | C1: "combined" in the dead Abstract notes entry | **Fixed.** `NOTES[1]` is `''` (deck_template.html line 262). |
| 80 | C2: "combined models" in the time-budget JS comment | **Fixed.** No "combin" in `slides_v2/*.html`, `deck_template.html` or `build_opening.py`. |
| 80 | K1: MINN order | Known open question Q-a. Settled in the proposal (step 4 extends the MINN) and in P39; the deck is only partly aligned (item 7). |
| 81 | Should-fix #2: "hospitalised" | **Fixed in the proposal** (line 18, "reported cases"; no "hospitali" in md or pdf). **Not fixed on the deck's Importance slide** (item 5). |
| 81 | Should-fix #3: docs/02 out of date | **Fixed.** docs/02 now records the complete-model averages. |
| 81 | Should-fix #4: "since 2000" | **Fixed.** Line 18 now reads "from 2000 to 2022". |
| 82 | M1: DGHS reference | **Fixed.** Line 377. The temperature data provider is still unnamed; P40 lists it as open. |
| 82 | M2: MINN on the mosquito model missing from the timeline | **Fixed in the text.** Lines 57 and 272 add it. |
| 82 | M3: symbol clashes | Not re-checked. This was not raised again in report 83. |
| 80 | K3: data-slide notes on 2024 | **Fixed.** No "kept aside" text is left. |

### 2. Building and clicking through the final deck

- Build: `SLIDES_DIR=slides_v2 python build_opening.py deck_template.html deck.html`.
  - Exit code 0. Output: "total 188187, missing days 8, largest 7-day block 8059". All asserts passed.
  - The output is byte-identical to the existing `sample/deck.html`.
- Playwright click-through (Chromium, 1920x1080). On slide 'dh' I called `dhSeek(N-1)`.
  - Forward with ArrowRight: 1, 2, gd 3, sp 4, tm 5, dh 6, ns 7, ps 8, ob 9, ju 10, im 11, bg 12, da 13, tq 14, tf 15, pp 16, tb2 17, mo 18, sw 19, fe 20, tb 21, rb 22, rf 23, ty 24.
  - Back with ArrowLeft: 24 down to 1, in exact reverse order.
  - The slide numbers run 1 to 24 with no gaps or repeats.
  - Page errors 0. Console errors and warnings 0. `.katex-error` 0.
- No 'mm' (MINN moments) or 'ho' (2024 test) slide is left in the built deck. The slide text contains no reference to them.
- The notes contain one reference to a removed slide (item 1). Mentions of moment matching and SPINODE in the notes for slides 9 and 12 describe the method and cite O'Leary et al., who are on the References slide. They are fine.
- `slides_draft/` equals `slides_v2/` (`diff -rq` is empty). `deck_template_draft.html` equals `deck_template.html`.
- The removed slides are kept:
  - `build/slides_draft_archive/03m2_temp_heldout_removed_2026-12-16.html` and `03n_minn_moments_removed_2026-12-16.html`;
  - `build/archive/03n_minn_moments_before_wmv.html`;
  - `build/archive/slides_v2_2026-12-16_before_finalize_v3/` and `deck_template_2026-12-16_before_finalize_v3.html`;
  - two copies of `build_opening.py` from before the changes.
- Nothing was deleted: `git status` shows no "D" entries.
- `sample/deck.pdf` has 24 pages and is current.

### 3. Rule checks

- "BSDE" and "guessed": none in `slides_v2`, the template, `proposal.md`/pdf/docx, `build_opening.py` or `make_figures.py`. The only occurrences are in the rule lines (DECISIONS C6) and in the check reports that quote the rule.
- "admission": none in the deck, the template or the proposal. Present only in the untracked speaking script (item 4).
- "combine/combined": none in the deck, the template or the proposal. Present only in the speaking script (item 4).
- Future tense for steps 2–4:
  - The proposed solution ("We will create … will learn"), Importance and Feasibility use future tense.
  - Objectives use the infinitive or imperative, which is standard for objectives.
  - Software and Time budget are labels.
  - Only the Background "How we overcome it" is present tense (item 13).
- Audio and transcripts: no .wav, .mp3, .m4a, .mp4, .ogg, .webm, .aac, .flac or *transcript* file anywhere in the repo. The meeting notes keep only decisions and discussion, as H1 requires.
- Secrets: none found in the new or changed files.
- Sizes:
  - The largest new files are `sample/deck_draft.pdf` (3.8 MB, item 4), `sample/deck.pdf` (3.7 MB, the deliverable), `document/proposal.pdf` (0.8 MB), the archived proposal PDFs (0.13–0.8 MB each) and `sdsu_seal.png` (0.44 MB). Everything else is under 0.25 MB.
  - `sample/deck.html` (4.3 MB) was already tracked.
- `.gitignore` covers the preview files. `git status --ignored` lists these as ignored: `sample/bg_prev`, `da_prev`, `deck_draft.html`, `deck_morph`, `intro_corrected`, `intro_preview`, `ns_preview`, `ob_prev`, `old_bg`, `slide_preview`, `tm_prev`, `tmp_prev`, `tq_prev` and `build/only_slide`.
  - `sample/deck.html` is tracked on purpose, as the deck deliverable.
  - `deck_draft.pdf` is **not** ignored (item 4).

### 4. Records

- Consistent with the deck:
  - DECISIONS P39 (24 slides; slide 18 is model versus observed; MINN and 2024 slides removed and archived, both in the proposal);
  - P40;
  - the PROGRESS "Done" row;
  - timeline entry 74 (19-page proposal, which matches the PDF);
  - flowchart S11;
  - docs/02 §5.
- Not consistent:
  - `docs/00_professor_requests_tracker.md` section H (item 2);
  - `prof_review_tracker.md` (item 3);
  - PROGRESS "Next steps" and the meeting log (item 6).

### 5. Building the written proposal

- `sh build/make_v3.sh`: exit code 0. Result: `proposal.pdf` with 19 pages (the same as before) and `proposal.docx`.
- The PDF has no "??" (unresolved references) and no banned words.
- `make_figures.py` also runs with exit code 0, and all its asserts pass.

## Side effects of these checks

- I regenerated `sample/deck.html`; it is byte-identical.
- I regenerated `document/proposal.pdf`, `proposal.docx` and `document/figures/*.pdf` from the same sources. The content is the same, but the checksums differ because of embedded timestamps.
- `tools/verify_notebooks.py` was not run. No notebook or step-box code is in the changes.

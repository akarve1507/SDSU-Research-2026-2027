# Check 131: final layout inspector (after the 2.2 box change)

Date: 18 Dec 2026. Role: supervisor (DECISIONS H3). Checked `document/COMP797_Proposal_Karve.pdf` and `document/proposal.pdf` (`cmp`: byte-identical, 22 pages), all 22 pages rendered with `pdftoppm` and looked at, `pdftotext` page by page, `git diff -- proposal.md build/header_formal.tex`, `archive/v8_before_final_2026-12-17/proposal_before_round2_fixes.md` and checks 127–130. Nothing edited except this file.

## Decision: NOT APPROVED

## MUST-FIX

1. **Near-empty page before Section 4 (PDF page 9, printed page 5).** The page holds only specific objectives 4 and 5 (about 4 lines of text); the rest is blank. Section 4 "Justification and importance" then starts at the top of printed page 6. Section 4 is not one of the sections that start a new page (5, 6, 7, References), so this page is not allowed. In checks 127–130 (21 pages) Section 4 and 4.1 were on printed page 5; the new break has pushed everything after 2.2 down by a page. The `\needspace{8\baselineskip}` before "# Justification and importance" (proposal.md line 113) or the size of the 4.1 text, Eq. (1) and Figure 2 block that follows should be looked at so that 4 and 4.1 start on printed page 5 again.

## Minor (cosmetic, acceptable)

2. Printed page 2 (PDF 6) is about one third empty under 2.1, because `\needspace{9\baselineskip}` sends the whole 2.2 box to page 3. This is the expected cost of keeping the box whole and is acceptable on its own, but it is the start of the shift described in item 1.

## Items that pass

- **2.2 box:** "Problem statement" box is whole on printed page 3; the 3.1 "General objective" box is whole on printed page 4. No box is split across pages anywhere.
- **Table headers:** Tables 1 (p. 8), 2 (p. 11), 3 (p. 13), 4 (p. 14), 5 (p. 16) and 6 (p. 17) each have exactly one header row, none split, no stray header on any other page.
- **Sections on new pages:** 5 (p. 8), 6 (p. 14), 7 (p. 15), References (p. 18) each start a new page; the part-empty pages before them (pp. 7, 13, 14, 17) are expected.
- **References:** all entries together on printed page 18; no lone entry.
- **Table of Contents, List of Figures, List of Tables:** every entry matches the page where the heading or caption actually prints (1–1.4 p. 1; 1.5, 2, 2.1 p. 2; 2.2–2.4 p. 3; 3, 3.1, 3.2, Figure 1 p. 4; 4, 4.1, Figure 2 p. 6; 4.2 p. 7; 5, 5.1, 5.2, Table 1 p. 8; 5.3, Figure 3 p. 9; 5.4 p. 10; Table 2 p. 11; Figures 4–5 p. 12; 5.5, Table 3 p. 13; 6, Table 4 p. 14; 7, 7.1, 7.2 p. 15; 7.3, 7.4, Table 5 p. 16; 7.5, Table 6 p. 17; References p. 18).
- **Text diff:** `git diff` against HEAD also shows the round-2 text fixes, because they are not committed yet. Against the round-2 starting text (`proposal_before_round2_fixes.md`), every other change matches a fix that checks 124–130 approved (2.1 last sentence, "organized into", `\clearpage` before Section 5, 5.1 sentence, `\needspace{16}` removed, "in seven years between 2002 and 2013", `\setstretch{1.15}`). The only new change is the `\needspace{9\baselineskip}` block before "## Problem statement". `build/header_formal.tex` changes only by removing `breakable` from keybox and keyboxnt.

---

## Round 2 (after the must-fix)

Checked `document/COMP797_Proposal_Karve.pdf` = `document/proposal.pdf` (`cmp`: byte-identical, 21 pages). All 21 pages rendered with `pdftoppm` and looked at, `pdftotext` page by page, and diff against `proposal_before_round2_fixes.md`. Nothing edited except this file.

### Decision: APPROVED

- **Must-fix 1 fixed.** The `\needspace{8\baselineskip}` before "# Justification and importance" is gone. Objectives 4 and 5, Section 4 and 4.1 now share printed page 5. No near-empty page before Section 4.
- **Text:** compared with the text before the round-2 fixes, the only layout changes are the new `\needspace{9\baselineskip}` before "## Problem statement" and the removed `\needspace{8}` before Section 4. All other changes are the approved round-2 fixes.
- **Boxes:** the 2.2 "Problem statement" box (p. 3), the 2.3 "Research question" box (p. 3) and the 3.1 "General objective" box (p. 4) are each whole. No box is split.
- **Table headers:** Tables 1 (p. 7), 2 (p. 10), 3 (p. 12), 4 (p. 13), 5 (p. 15) and 6 (p. 16) each have exactly one header row. No table is split and no other page has a stray header.
- **Part-empty pages:**
  - Printed page 2 is about one third empty under 2.1, because the 2.2 box is kept whole. This is minor and acceptable.
  - Pages 6, 12 and 16 are part-empty only because Section 5, Section 6 or References starts on the next page.
  - Page 14 (7, 7.1, 7.2) has the same layout that check 130 approved.
  - No page is near-empty.
- **References:** all entries together on printed page 17; no lone entry.
- **Table of Contents, List of Figures, List of Tables:** each entry matches the page where it actually prints.
  - Sections:
    - 1–1.4: p. 1
    - 1.5, 2, 2.1: p. 2
    - 2.2–2.4: p. 3
    - 3, 3.1, 3.2: p. 4
    - 4, 4.1: p. 5
    - 4.2: p. 6
    - 5, 5.1, 5.2: p. 7
    - 5.3: p. 8
    - 5.4: p. 9
    - 5.5: p. 12
    - 6: p. 13
    - 7, 7.1, 7.2: p. 14
    - 7.3, 7.4: p. 15
    - 7.5: p. 16
    - References: p. 17
  - Figures: Figure 1 p. 4, Figure 2 p. 6, Figure 3 p. 8, Figures 4 and 5 p. 11.
  - Tables: Table 1 p. 7, Table 2 p. 10, Table 3 p. 12, Table 4 p. 13, Table 5 p. 15, Table 6 p. 16.

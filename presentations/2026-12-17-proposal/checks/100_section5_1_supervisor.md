# Supervisor: Section 5.1 "What is known" (2026-12-17)

Checked: checks/99_section5_1_verifier.md; document/proposal.md (Section 5, lines 140-175);
document/COMP797_Proposal_Karve.pdf (23 pages; PDF pages 9-12 rendered); slides 03b, 03c, 03h, 03f (slides_v2).

## Verifier findings and fixes

| # | Finding | Real? | Fix | Confirmed |
|---|---------|-------|-----|-----------|
| M1 | Stray Table 1 header at top of page, half-empty page under 5.1 | Yes (must-fix) | `\needspace` before 5.2 and 5.3 removed | Yes. PDF page 10 (printed 6): 5.1, 5.2 heading, intro sentence and Table 1 (caption, header, all three rows) on one page; page 11 (printed 7): four paragraphs then 5.3 Data; no repeated header row, no large blank area. Table 1 intact. |
| m1 | Carrington (2013) cited for virus incubation time | Yes | Para 1 now cites only (Lambrechts et al., 2011) | Yes (md and PDF) |
| m2 | Lambrechts and Carrington both cited twice in 5.1 | Yes | Para 2 survival/development sentence now cites only (Carrington et al., 2013) | Yes (md and PDF) |
| m3 | Section 1.3 "intermediate temperatures" vs 5.1 egg laying levelling off | Real but minor | Left unchanged (1.3 approved by Anusha) | Correct handling: report to Anusha |
| m4 | Vasilakis et al. (2011) not in proposal | Real, acceptable | Left out (slide says "only if asked") | Correct handling |
| m5 | References heading near page foot | Cosmetic | Not changed | Acceptable |

## Other checks

- Slide match: 5.1 gives the 03b (stages, 8-12 days at 25-28 °C, WHO; Lambrechts), 03c (18-34 °C, fastest 26-29 °C,
  Mordecai; stage optima), 03h (swings at the same mean, Carrington) and 03f (Dhaka statistical studies, Sharmin, Islam;
  the gap) information as full sentences. No extra content.
- Reference list: 23 entries; every entry is cited in the text and every in-text citation has an entry
  (WHO, 2025 = World Health Organization). Lambrechts (2011) and Carrington (2013) are still cited elsewhere, so both
  entries stay.
- PDF text of 5.1 matches proposal.md; PDF is 23 pages, rebuilt after the edit.

## Decision

APPROVED. Report minor 3 (Section 1.3 wording) to Anusha for her decision.

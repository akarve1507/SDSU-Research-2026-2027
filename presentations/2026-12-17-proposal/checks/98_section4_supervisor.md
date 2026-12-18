# Supervisor report: proposal Section 4 fixes (2026-12-17)

Checked: `checks/97_section4_verifier.md`, `document/proposal.md` (lines 112–137 and every °C), `document/COMP797_Proposal_Karve.pdf` (byte-identical to `proposal.pdf`, 23 pages; page 9 rendered, pages 13, 15 and 16 rendered; pdftotext over all pages), slides `build/slides_v2/03h_justification.html` and `03i_importance.html`.

## Verifier findings: real or not, and rank

| # | Real? | Rank | Doer action | Supervisor check |
|---|---|---|---|---|
| 1 °C line split | Real | 1 (visible layout defect) | Non-breaking space before °C | Fixed. All 15 "number + °C" cases in proposal.md use U+00A0; no plain-space "°C" is left. The other 7 "°C" are unit labels in parentheses in Tables 2–3 and are correct without a space. In the PDF no line ends with a number followed by a line starting with "°C"; page 9 shows "27.11 °C", "20.11 °C" and "34.11 °C" each on one line. |
| 3 overgeneral wording | Real | 2 | "is in general not the same" | Fixed (4.1, sentence 2). |
| 4 added actor | Real | 3 | "could help plan mosquito control in Dhaka" | Fixed; now matches slide 11 wording. |
| 5 "therefore" | Real | 4 | Dropped "therefore", kept "a first step" | Fixed. "a" vs slide's "the" is a defensible written-document choice; Anusha may decide. |
| 2 domain of Eq. 1 | Real but optional | 5 | Not added | Accepted. The range is not on the slides (rule: Section 4 gives exactly the slide information), and 20.11–34.11 °C lies inside 11.386–40.1461 °C, so every number stated is correct. |
| 6 slide notes source | Real, outside the document | — | Not in the document | Accepted as out of scope; left for the slide notes. |

## Side effects of the nbsp change

- Tables 2 and 3 (pages 13, 16): columns aligned, unit labels "(°C)" intact.
- Equations (1), (3)–(5) and figure captions: render unchanged; no stray characters.
- Text on pages 2–5, 9, 10 and 13 with temperatures: no breaks between number and unit, no visible spacing errors.
- Section 4 still fits on one page (printed page 5); Section 5 starts on a new page.

## Content rule

Section 4 carries every item on slides 10–11 (question, curved rates, worked example 0.124 / 0.063 / 0.153 / 0.108 / about 13%, "not the same", swings lower the rate here, lab studies, bias, range of likely numbers; banner 321,179 / 1,705; four contributions; close) in full sentences, with no extra claims. Numbers re-checked by the verifier against Eq. (1) and `results.json`; unchanged by the fixes.

## Decision

APPROVED.

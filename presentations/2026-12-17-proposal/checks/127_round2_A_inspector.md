# Check 127: round 2, Inspector A (title page, Abstract, Section 1)

Date: 18 Dec 2026. Role: supervisor (DECISIONS H3). Checked `document/proposal.md` (lines 1–56 and the 2.1 and 5.1 sentences the doer changed after check 123), `COMP797_Proposal_Karve.pdf` (21 pages, byte-identical to `proposal.pdf`), checks 119 and 123, slides `build/slides_v2/03a`–`03e` (visible text and `data-notes`), `figures/S01_data/common/daily_data.csv` and `figures/S02_temperature_fit/one_wave/results.json`. No project file was edited.

## Independent checks

- **WHO fact sheet** (re-fetched 18 Dec 2026, page dated 21 Aug 2025). Every 1.1 and 1.3 fact matches: about half of the world at risk; 100–400 million infections a year; 505 430 cases in 2000 to 14.6 million in 2024; more than 12 000 deaths in 2024; endemic in more than 100 countries; spreading to new areas; EIP "about 8–12 days" at 25–28 °C, changed by "the magnitude of daily temperature fluctuations"; primarily *Aedes aegypti*; can be fatal. The "better reporting" claim is gone from the document.
- **8.7 °C gap**: recomputed from `daily_data.csv` with the one-wave "all years" parameters (27.1147, 4.5420, 268.395). The largest absolute departure is on 22 Jan 2024: T_mean = 14.06 °C, pattern 22.74 °C, gap −8.68 °C. Range 14.06 to 33.78 °C, so "14.1 °C to 33.8 °C" is right.
- **Round-1 fixes (119 items 1–8, m2)**: all present in 1.1–1.4 and the Abstract as recommended.
- **Slides 03a–03e**: 1.1 = 03a; 1.2 = 03d (about 188,000; 8,059 in 22–28 July 2023; no direct, linear link; nonlinear model needed); 1.3 = 03b + 03c (8–12 days at 25–28 °C and daily swings; four stages; 33/17/24/30 °C; no single best temperature; 18–34 °C, fastest 26–29 °C); 1.4 = 03e (seasonal pattern plus random swings lasting days; 22 Jan 2024, 8.7 °C; "has to capture both"). Nothing important is missing and nothing contradicts the slides.
- **Doer's post-verification changes**: 2.1 now ends "... what the random variation of Dhaka's temperature does to its mosquito population." This fixes check 123 m2 (the phrase now has a clear referent). 5.1 is now one pointer sentence ending "... the gap that this work addresses."; the repeated gap sentence is gone, so check 123 m3 is fixed. Neither change touches Section 1 or repeats it.
- **Repetition**: none between Section 1 and other sections. 188,187 only in 5.3; the 2023 totals only in 4.2; the gap only in 2.1/2.2 (Abstract summary allowed).
- **Cross-references**: "Section 1.3" in 1.4 is right (18–34 °C is in 1.3). "Figure 3" in 1.2 is the temperature and weekly-cases figure (List of Figures, page 8). "Sections 1.3 and 1.4" and "Section 2.1" in 5.1 are right. Contents page numbers match the rendered pages.
- **Rendered PDF pages 1–8** (title, Abstract, Contents, Lists, pages 1–4): clean. No overflow, no broken characters, °C and en dashes set correctly. 1.4 runs over a page break normally. No "BSDE", no "guess".

## Verifier's MINOR items (check 123)

- m1 (part of the 8.7 °C gap is the pattern missing the winter low): not needed. The sentence is true as written and matches slide 03e. The caveat stays in the 03e notes "if asked". Anusha may choose to add it.
- m2, m3: fixed by the doer (see above).
- m4 (Figure 3 cited before Figures 1 and 2): no change. The numbering is correct.
- m5 ("more than 188,000" vs "about 188,000"): both are true (188,187). No change needed.
- m6 (no citation for "cannot regulate its body temperature"): no change needed. This is standard textbook knowledge, and the next cited sentences (Vaidya and Wang, 2022; Mordecai et al., 2017) support the temperature dependence. Optional: add "(Mordecai et al., 2017)".
- m7 (slide 03a notes still say "part of the rise comes from better reporting"): this is a real error, but in the slide notes, not the document. It does not block the document. The slide owner should remove that line before the talk.

## Note for Inspector B (outside my part)

On rendered page 3, the last line of the 2.2 "Problem statement" box ("on dengue risk, has not been quantified.") is split onto a new page. This is cosmetic, but a box split across pages looks unfinished; Inspector B or the doer may want to keep the box together.

## Decision

**APPROVED.** The title page, Abstract and Section 1 have no MUST-FIX or SHOULD-FIX items.

# Verifier: Section 5.1 "What is known" (2026-12-17)

Files checked: document/proposal.md (lines 145-149), COMP797_Proposal_Karve.pdf (24 pages; PDF pages 10, 11, 22-24 rendered),
slides 03b, 03c, 03h, 03f, 06z, 07 (text and data-notes), previous version v8 proposal_before_sec5_1_slide_match.md,
research_steps/plugins/mosquito/vaidya_wang_allen.py.

## MUST-FIX

1. Layout, PDF page 11 (printed page 7): a stray repeated table header row ("Component / Starting point / Limitation /
   How this work will address it") is printed at the top of the page, above the 5.2 heading. It comes from the Table 1
   longtable header being placed before the heading; PDF page 10 (printed page 6) is also left about half empty under 5.1.
   The `\needspace{6\baselineskip}` before 5.2 and the longtable float need fixing (e.g. remove the needspace or keep the
   table from starting its head on the previous break) and the page re-rendered.

## MINOR

1. Citation accuracy (para 1): "this time [virus incubation] changes with temperature and with daily temperature swings
   (Lambrechts et al., 2011; Carrington et al., 2013)". Carrington et al. (2013) studied mosquito life-history traits,
   not the virus incubation period (its title and Section 1.3 of this proposal say so). It matches the slide 03b note, but
   for correctness cite only Lambrechts et al. (2011) here; Carrington fits the para 2 sentence.
2. Repetition: Lambrechts and Carrington are cited twice in 5.1 for nearly the same point, and para 2's first sentence
   repeats Section 1.3's last sentence. Consider merging into one sentence.
3. Cross-section consistency: Section 1.3 says "Egg laying and development are fastest ... at intermediate temperatures",
   while 5.1 (correctly, per the model) says egg laying rises and levels off above 30 °C. Consider aligning 1.3 wording
   (1.3 is approved, so only if Anusha agrees).
4. Slide 03b question box and 06z reference 2: Vasilakis et al. (2011), forest origin of dengue, is not in the proposal
   or its reference list. Acceptable since the slide note says "only if asked"; noted so the omission is a conscious choice.
5. PDF page 22 (printed page 18): the "References" heading starts at the page foot with only one entry (Alaton) under it.
   Readable; optional to push the heading to the next page.

## Checks passed

- (1) Slide match: every 5.1 statement is on 03b/03c/03f/03h notes or in Sections 1-4: four stages, aquatic stage,
  stage optima from Vaidya & Wang (2022), "no single temperature is best", 8-12 days at 25-28 °C, Mordecai 18-34 °C and
  26-29 °C, lab swings at same mean (03h), Dhaka statistical studies leave out life cycle (03f; Sharmin 2015, Islam 2021),
  the gap (03f). Old v8 content removed (Islam 2018, Rahman 2020, Liu-Helmersson 2014, Hasan 2024 in 5.1) is not on the
  slides. Dhaka 27.1 °C / 0.124 / 0.108 example is in Section 4 (line 123), so not needed in 5.1.
- (2) Recomputed from the plug-in rate functions (T grid 5-40 °C, step 0.001):
  theta max at 33.49 °C (0.1536/day) -> "near 33 °C" OK;
  mu_a global min at 17.43 °C (0.0132/day) -> "near 17 °C" OK (note: a shallow local min at 32.0 °C, 0.0672/day, five times
  higher; does not change the statement);
  mu_m min at 24.46 °C (0.0262/day) -> "near 24 °C" OK;
  delta (Hill, half-max 22.55 °C): 6.43 at 25, 8.42 at 30, 9.04 at 34, 9.37 at 40 -> rises and levels off above 30 °C OK.
- (3) 8-12 days at 25-28 °C attributed to (WHO, 2025), as in the 03b note; WHO (2025) is in the reference list.
- (4) Islam et al. 2018, Rahman et al. 2020, Liu-Helmersson et al. 2014: no citation anywhere in proposal.md or the PDF
  text ("Rahman" appears only as a co-author of Hasan et al. 2025). All 23 reference entries are cited in the text, and
  every in-text citation has an entry (Hasan 2024 is still cited in Section 1.2, so keeping it is correct).
- (5) Grammar and US spelling in 5.1: no errors found; no "BSDE"; "predict" used, not "guess".
- (6) PDF page 10 (5.1) renders cleanly; reference pages 22-24 render cleanly with hanging indents and DOIs.

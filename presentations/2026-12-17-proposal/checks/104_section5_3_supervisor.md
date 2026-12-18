# 104 Supervisor: Section 5.3 "Data" and Figure 2 (2026-12-18)

Checked: checks/103_section5_3_verifier.md; document/proposal.md lines 171-177; document/COMP797_Proposal_Karve.pdf (text extracted; printed pages 7 and 8 = PDF pages 11 and 12 rendered and looked at; List of Figures); slides 03j2_data.html (slide 13) and 03d_dhaka.html (slide 6) with data-notes.

## Verifier findings

- MUST-FIX: none. Agreed.
- Minor 1 (tense): FIXED. "These data are used in step 1 and will be used in steps 2 to 4." in the .md and on PDF page 7.
- Minor 2 (wording): FIXED. "proportional to the predicted number of adult female mosquitoes", matching the abstract and Section 2.4 wording.
- Minor 3 (wording): FIXED. "a full dengue transmission model", matching Section 2.4 and Objective 5.
- Minor 4 (weather source reference): NOT CHANGED, accepted. Anusha chose to keep the source general; it matches slide 13 and slide 6 notes ("historical weather records for Dhaka").
- Minor 5 (strong claim): FIXED. "no simple, linear link". Slide 6 note says "no direct, linear link"; the meaning is the same and the softer wording is correct for a claim read from a figure.

## Rule check (5.3 = slides 13 and 6, full sentences, correct)

- Slide 13 content: two data sets, 1,096 days, 2022 to 2024, weather records, daily mean/max/min, no missing days, used in steps 1 to 4, DGHS press releases, 8 missing dates, 188,187, check predicted dengue risk (proportional to mosquito numbers), full dengue model if time allows, no mosquito counts. All present. Last note (check against smooth-curve model and Dhaka surveys) is covered in Feasibility, as the note itself says. "Same data as the Dhaka film" is housekeeping, rightly left out.
- Slide 6 data-related notes: waves at different times of the year, no simple rise and fall with temperature, no linear link, nonlinear model with life cycle, delays and randomness; sources DGHS and weather records. All present. Film-only items (map, dots, slider, largest week) belong to the film, not the static Figure 2.
- Numbers: not re-derived; verifier 103 checked them against figures/S01_data/common/daily_data.csv. No number changed in this round.
- Every sentence is complete and meaningful. No forbidden terms ("BSDE", "guessed") in proposal.md.
- PDF matches the .md word for word; Figure 2 on page 8 renders correctly, gray bars in Jan 2023, Feb 2023, Jul 2024; List of Figures caption matches the in-text caption, page 8. Section 1.2 is "Dengue in Dhaka", as cited.

## Decision

APPROVED.

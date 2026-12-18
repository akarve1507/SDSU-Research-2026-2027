# 103 Verifier: Section 5.3 "Data" and Figure 2 (2026-12-18)

Checked: document/proposal.md lines 171-177; document/COMP797_Proposal_Karve.pdf (23 pages; 5.3 on page 7, Figure 2 on page 8, both rendered and looked at); slides 03j2_data.html (slide 13) and 03d_dhaka.html (slide 6) with data-notes; figures/S01_data/common/daily_data.csv; archive v8 proposal_before_sec5_3_slide_match.md.

## MUST-FIX

None.

## Checks

1. Slide match. Every 5.3 statement is on slide 13 or its notes (two data sets, 1,096 days, 2022 to 2024; historical weather records; daily mean/max/min; no missing days; steps 1 to 4; DGHS press releases; 8 days with no value and their dates; total 188,187; used to check predicted dengue risk, taken as proportional to the mosquito population; full dengue model if time allows; no mosquito counts), or on slide 6 notes (waves at different times; not a simple rise and fall with temperature; no direct, linear link; nonlinear model with life cycle, delays and randomness). Nothing on the slides is missing: the last note on slide 13 (check against the smooth-curve model and Dhaka surveys) points to Feasibility, and it is in 5.5.4 item 1 and 7.2 (Islam et al., 2021). "Same data as the Dhaka film" is housekeeping and rightly left out. The °F to °C sentence and the 2024 held-out sentence are gone.
2. Numbers against daily_data.csv: 1,096 rows, 2022-01-01 to 2024-12-31; T_mean, T_max, T_min have 0 missing; dengue_cases_dhaka has exactly 8 missing (2023-01-11, 2023-02-16, 2024-07-18 to 2024-07-23); sum 188,187. All correct. (For information only: the column dengue_cases_corrected has 9 missing days, including 2023-02-17, and a sum of 199,609; the proposal and slides use the raw column, consistently.)
3. "Section 1.2" is "Dengue in Dhaka", which states the 2022/2024 peaks in late Oct/early Nov and the 2023 peak in late July. Correct.
4. Removed held-out sentence: no remaining text points to it. No "Section 5.3" or "Section 5.4.4" cross-reference exists anywhere in proposal.md. Section 5.4.4 (line 279) still describes the 2022-2023 refit and the 2024 test on its own, with Figure 5 (line 281), and the abstract still gives 87.8% for 2024. These stand alone and read correctly without 5.3; the Figure 5 decision is pending with Anusha.
5. Citation: "(DGHS, 2022–2024)" in text and "DGHS (2022–2024)" in the caption match the reference entry "Directorate General of Health Services (DGHS). (2022–2024)". The acronym is defined at first use in 1.2. The Figure 2 caption in the List of Figures (page 2-4) matches the caption in the text word for word, page 8 correct. Figure shows gray bars in Jan 2023, Feb 2023 and Jul 2024, matching the missing dates.
6. Grammar and US spelling: no errors found; no British spellings in the section.

## MINOR

1. Tense: "These data are used in steps 1 to 4." Steps 2 to 4 are future work, and the next sentence about the dengue data uses "will be used". Suggest: "These data are used in step 1 and will be used in steps 2 to 4." (Slide text "Used in steps 1 to 4" has no tense, so either form matches it.)
2. Wording consistency: 5.3 says dengue risk is "proportional to the mosquito population"; the abstract and Section 2.4 say "proportional to the predicted number of adult (female) mosquitoes". Not wrong; "adult female mosquito population" would be exactly consistent.
3. "to test a full dengue model" vs "full dengue transmission model" in the abstract and Section 2.4. Optional for consistency.
4. The weather data source is named only as "historical weather records for Dhaka" with no reference entry, while DGHS has one. This matches the slides and the earlier approved text, so it is a choice, but a committee reader may ask which service the records came from.
5. "Figure 2 shows that ... there is no direct, linear link between temperature and cases" is a strong claim from a picture alone (no correlation is computed). It matches the slide 6 note; softer option: "no simple, linear link".

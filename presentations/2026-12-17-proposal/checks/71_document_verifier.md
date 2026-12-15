# 71 Document verifier: proposal.md / proposal.pdf / proposal.docx (15 Dec 2026)

Verifier (fresh context). Nothing was fixed. Line numbers are lines of `document/proposal.md`.

**Coordinator update while checking (Anusha):** the proposal will use the OLD **one_wave** temperature equation. The step 1 section and the result (94.4% to 93.16%) are being rewritten. So I did **not** finish checking the two-waves material. Items 1–4 below are about that rewrite. **The new step 1 section and the Abstract result need a fresh check.**

Severity: **must-fix** / **should-fix** / **minor**.

## A. Step 1 and the result (affected by the switch to one_wave)

1. **Abstract (l.13) and Step 1 check (l.92).** "contains 94.4% of the real days" / "94.4% of the 1,096 days (standard deviation 0.27 percentage points)". **Problem:** 94.4% is the two-waves result. The one_wave result is 93.16% (SD 0.34 over 20 seeds). The Abstract also never says which version was fitted. **Evidence:** `figures/S03_temperature_check/one_wave/results.json` ("95% band coverage, all days, mean of seeds (%)": 93.16; "SD over seeds (%)": 0.34); two_waves results.json: 94.4 / 0.27. Slide 16 also shows 94.4% and must change with it. Earlier decisions round this to "about 93%" (DECISIONS E10, S1). **must-fix (fresh check after the rewrite)**

2. **Step 1 check (l.92).** "The check has a limit: when the model is fitted without 2024, its band contains 86.0% of the 2024 days." **Problem:** this is a second result. Only one result is allowed (step 1, all-days coverage; content_map v2 "only one result"; DECISIONS P32 "the result itself is shown later", singular). Anusha did not approve showing the held-out 2024 number. After the switch the value would also be different (one_wave: 87.76%). The same number is on slide 16 ("2024 left out of the fit: 86.0% of 2024 days inside"). **Evidence:** S03 two_waves results.json 86.02; one_wave 87.76; content_map.md lines 5 and 50. **must-fix** (remove it from both the document and slide 16, unless Anusha approves it)

3. **Step 1 section, l.53–90 (for the rewrite).** **Problem:** the text describes both versions and the table has a "Two waves" column. With one_wave only, all of these must go: the two-waves equations (l.59–68), the ρ / r = −ln ρ / σ formula (l.76), the ε₂, φ₂, r, σ rows and the column. Things the rewrite must get right for one_wave (from the repo):
   - ε̄_m is the **average of the three yearly fitted sizes** (4.31, 4.26, 5.06). It is not one least-squares fit, so "The seasonal waves were fitted by least squares" is only partly true.
   - r_m comes from the regression Y on X with **days with |sin θ_m| < 0.1 left out** (1,026 of 1,095 pairs).
   - S02 gives ε̄_m = 4.542046; docs/02 §3 gives 4.541995. Both round to 4.54 (DECISIONS P8).
   - The one_wave check uses a 1-day step with sin θ_m clipped at ±0.1 (DECISIONS A8, A9, P11).
   - The known limit near sin θ_m = 0 (about 7 April and 7 October) is tracker Q1 and needs PROPOSAL_RULES C4 ("results with their limits").
   - One_wave values that are correct now: 27.11, 4.54, 268.4, 0.111, 1.04, 3.86, 0.278, 0.884, 0.625.

   **Evidence:** `research_steps/S02_temperature_fit/README.md` l.10; S02 one_wave results.json; DECISIONS A8, A9, P8; tracker Q1. **must-fix (fresh check)**

4. **Step 1 (l.53).** The one-wave model never writes T(t) = T_m + A(t) + B(t) as a full equation. The two-waves version does (l.62). **Problem:** once only one_wave stays, the reader never sees the full temperature equation. **Evidence:** DECISIONS A1. **should-fix**

## B. Numbers and claims I checked (other than step 1)

Confirmed true against `figures/S01_data/common/daily_data.csv` (recomputed): 1,096 days; 188,187 admissions; 8 days missing (2023-01-11, 2023-02-16, 2024-07-18…23); no missing temperature days; yearly sums 39,220 / 109,834 / 39,133 (largest wave 2023); peak 7-day block 8,059 (22–28 Jul 2023); daily mean min 14.06 °C (22 Jan 2024), max 33.78 °C (29 Apr 2024). Also true: adult life 17.8–38.0 days (docs/04 §2), so "a few weeks" holds; k = 0.5 and C = 10,000 (docs/04 §1, G7); the λ1–λ4 equations and the Allen noise match docs/04 §1 exactly; the one-wave dA equation matches docs/01 Eq. 4 (sin/cos form, approved form A2); the moment equations dm/ds = a + km, dv/ds = 2kv + σ² match S07 README §3; "about 20 seconds per run" matches docs/09.

5. **Introduction (l.17).** "the dengue press releases of the Directorate General of Health Services (DGHS) report 188,187 dengue hospital admissions in Dhaka from 2022 to 2024". **Problem:** the press releases give daily numbers. 188,187 is our sum of them, and 8 days are missing, so the true total is a little higher. "Dhaka" is also written twice in the sentence. Suggestion: "the daily DGHS dengue press releases add up to 188,187 … (8 days have no value)". **Evidence:** daily_data.csv; DECISIONS P31. **should-fix**

6. **Introduction (l.17).** "a peak of 8,059 admissions in one week (July 2023)". **Problem:** this is a 7-day block counted from 1 Jan 2022 (22–28 Jul 2023), not a calendar week. If the blocks start on another day, the peak changes. Acceptable, but the sources list should say so. **minor**

7. **Abstract (l.13).** "its effect on the mosquito population of Dhaka has not been studied". Also **Previous approaches (l.49)**: "The random temperature models have not been used to drive a mosquito model." **Problem:** these are absolute claims from one literature search (literature_review.md). The repo can only support "we found no study that …". **Evidence:** notes/proposal/literature_review.md (search of 14 Dec, not a systematic review). **should-fix**

8. **General objective (l.29).** "Predict the mosquito population of Dhaka from a data-driven stochastic temperature model, using a Math-model Informed Neural Network". **Problem:** this reads as if the MINN predicts the mosquito population. In the plan (P34) the MINN is only for the temperature model (step 2), and there is no MINN in step 3 or 4. Anusha already rejected "MINN predicts both" on the Abstract slide (P34). **Evidence:** DECISIONS P34; slide 13 "MINN for the temperature model". **must-fix**

9. **Feasibility (l.125).** "first versions of steps 2–4 are already built in the step boxes". **Problem:** this is true in the repo (S04–S07). But tracker Q9 is still open: the professor has not yet been shown the coupled temperature–mosquito work (DECISIONS E14, S1). The document goes to the advisor and the committee. Anusha should confirm she wants this said. (Slide 23 says the same: "Steps 1–4 first versions in the repository".) **Evidence:** tracker Q9; DECISIONS E14, S1. **should-fix (ask Anusha)**

10. **Problem background, steps 2–4 (l.94–111) vs Feasibility (l.125).** **Problem:** steps 2–4 are written only in the future tense ("The network will take …", "We will use …"), while Feasibility says first versions are built. PROPOSAL_RULES B2 says the first runs of steps 2–4 are reported in the past tense. The one-result rule explains why no results are given, but the tense clash may confuse a reader. Suggestion: one past-tense clause such as "A first version was built; it will be completed and checked." **should-fix**

11. **Introduction (l.17).** "Bangladesh has had dengue every year since 2000, with a rising trend (Hasan et al., 2024)." **Checked:** PubMed abstract (PMID 38253990): cases from 2000 to 2022; mean yearly cases 8 times higher in 2011–2022 than in 2000–2010. So the rising trend is supported. **Problem:** the study ends in 2022, but "since 2000" reads as up to today. Suggestion: "from 2000 to 2022, with a rising trend". **minor**

12. **Problem background (l.47).** "transmission by *Aedes* mosquitoes is possible between about 18 and 34 °C and peaks at 26–29 °C (Mordecai et al., 2017)". **Checked:** PubMed abstract (PMID 28448507): "Across all three viruses, models and human case data both show that transmission occurs between 18–34 °C with maximal transmission occurring in a range from 26–29 °C." **Confirmed.** Small point: the range covers three viruses and two *Aedes* species. Note: PubMed lists a published correction (PLoS NTD 2022, e0010514). It does not affect this claim, but the sources list could mention it. **minor**

13. **Justification (l.41).** "Laboratory studies show that temperature fluctuations change infection, survival and development of *Aedes aegypti* …" Lambrechts 2011 covers infection and survival; Carrington 2013 covers development and survival. Supported. **No problem.**

## C. References (checked on Crossref, PubMed, arXiv)

14. **Viet Cuong et al. 2024.** The DOI 10.1371/journal.pone.0315762 was built, not looked up. **Checked on Crossref:** it resolves to "Adapting physics-informed neural networks to improve ODE optimization in mosquito population dynamics", Viet Cuong, Lalić, Petrić, Thanh Binh, Roantree, PLOS ONE 19(12), e0315762, 2024. **Confirmed correct.** Update the sources list from "to check" to checked. **minor**

15. **Benth & Šaltytė-Benth 2005 (l.180).** No DOI given. **Crossref:** DOI 10.1080/1350486042000271638; Applied Mathematical Finance 12(1), 53–85, March 2005. Title and authors match. **Problem:** the DOI is missing; every other journal entry has one. **should-fix**

16. **O'Leary, Paulson & Mesbah 2022 (l.202).** Cited as "arXiv:2109.01621". **Problem:** the paper is published in *Journal of Computational Physics* 468, 111466 (2022), doi:10.1016/j.jcp.2022.111466 (Crossref). Slide 27 already cites "J. Comput. Phys.", so the document and the slides disagree. **should-fix**

17. **Vaidya, Li & Wang (l.210), cited as 2018.** **Crossref:** DCDS-B **24(1), 321–349, issued 2019** (doi:10.3934/dcdsb.2018099; the "2018" in the DOI is the online-first year). **Problem:** no volume or pages, and the year differs from the print record. **should-fix**

18. **Vaidya & Wang (l.212), cited as 2021.** **Crossref:** DCDS-B **27(1), 393–420, issued 2022** (doi:10.3934/dcdsb.2021048). **Problem:** no volume or pages. Keeping "2021" (online year, used across the repo, DECISIONS P33) is acceptable if done the same way everywhere, but volume and pages should be added. **should-fix**

19. **Lenz et al. 2026 (l.196).** Crossref gives vol. 493, article 118135, issue date **March 2027**. "2026" is presumably the online date. Check with the PDF in `references/`. **minor**

20. **Islam et al. 2018 (l.190), Cureus 10(10), e3398.** Crossref has no volume or issue, but the title, authors and DOI match. **No problem.**

21. Other entries confirmed on Crossref (title, authors, journal, volume, pages, DOI): Alaton 2002, Allen 2017, Carrington 2013, El Moustaid 2019, Hasan 2024 (also PubMed), Hasan 2025, Islam 2021, Lambrechts 2011, Lu 2021, Mordecai 2017 (also PubMed), Rahman 2020, Sharmin 2015. **Raissi 2019** (J Comput Phys 378, 686–707, doi:10.1016/j.jcp.2018.10.045) could not be looked up (Crossref rate limit, doi.org blocked). It is a well-known paper and the details look right. Not checked here.

## D. Rules

22. **Words.** No "BSDE", "guessed", "measure" or filler words in the document (grep). **Pass.** But the **slide 2 Abstract** (build/opening_template.html) says "We propose to **measure** how much day-to-day randomness …". This breaks the no-"measure" rule and disagrees with the document's "shows with models". **must-fix (slides)**

23. **I / we (PROPOSAL_RULES B3).**
    - l.111 "We will run 200 random paths"; l.94 "We will check the network …" — runs and checks are Anusha's own work, so "I will".
    - l.49 "the equation-guided network … that we found" — the literature search was Anusha's, so "I found".

    **minor**

24. **Tense.** Present tense is used where the rules expect past (done) or future (plan):
    - l.51 "The year 2024 is kept as a test year: the model is also fitted without 2024 and then checked on it" (this also points to the held-out result of item 2);
    - l.119 Software methodology, "All code is written … Every result is checked …";
    - l.125 "We meet regularly".

    **minor**

25. **Step plan vs DECISIONS P34.** Steps 1–4 and step 5 conditional (B4): **pass**. No MINN in step 3, stated: **pass**. No mosquito count data, stated: **pass**. Step 4 has no MINN: **pass** (but see item 8). The S08 mosquito MINN is not mentioned: **pass**.

26. **H2 (no extra remarks).** The PDF has page numbers only, no header or footer text, no table captions (**pass**). l.134 "It is a plan, to be agreed with the advisor." is a remark that may not be needed. The table header and l.144 already show it is a plan. **minor**

27. **Repetition (PROPOSAL_RULES E1).** Some facts appear in more than one section:
    - "no mosquito counts": l.51 Data, l.111 Step 4, l.129 Feasibility;
    - "2024 test year": l.51, l.94, l.154;
    - "1,096 days": l.51 and l.92;
    - "step 5 / stop after step 4": l.37, l.130, l.144, l.154, l.171 (B4 requires some of this).

    **minor**

28. **Notation clashes.** Different things share one symbol:
    - λ = data weight (l.94) and event rates λ₁–λ₄ (l.99);
    - k = drift slope (l.94) and k = 0.5 (l.102);
    - A = temperature seasonal part (l.53) and aquatic mosquitoes (l.96);
    - θ_m = angle and θ(T) = development rate.

    A3 allows A, but nothing in the text warns the reader. **minor**

## E. Consistency with the slides (build/slides/*.html, build/opening_template.html)

29. **Time budget (l.136–144) vs slide 24.** Document: step 1 2 wk/18 h; step 2 4/36; step 3 3/27; step 4 3/27; "Final report and presentation" 3/27; **total 15 weeks / 135 h** (9 h/week); step 5 "remaining time". Slide 24: step 1 2/20; step 2 **3/30**; step 3 3/30; step 4 3/30; step 5 **(2)/(20)**; **Final report 4/40 and Final presentation 2/20, as separate rows**; **total 17 weeks / 170 h** ("January–May 2027", 10 h/week, from 19 Jan). Every row except step 1's weeks disagrees. Neither plan has been agreed by Anusha or the professor (sources_document.md: "plan only, written by the doer"). **must-fix** (pick one plan, confirm with Anusha, use it in both)

30. **Gantt (l.164–171) vs slide 26.**
    - Document: whole-month squares, with step 1 Jan, step 2 Feb, step 3 Mar, step 4 Apr, report and presentation Apr–May (one row), step 5 Apr–May.
    - Slide 26: week-scaled bars, with separate "Final report" and "Final presentation" rows. Step 1 is about 3 weeks from mid/late January; step 2 runs from February into early March. Step 5 is a short bar in April only, not Apr–May.

    **must-fix** (follows item 29)

31. **Heading: "Gantt chart" (l.162) vs "Gantt Chart"** in the template, PROPOSAL_RULES A1 and slide 26. **minor**

32. **Step names.**
    - The document uses "Step 1: complete the temperature model", "Step 4: combined temperature and mosquito model" (table) and "Step 4: combined model" (Gantt).
    - The slides use "Stochastic temperature model", "Temperature and mosquito models combined" and so on (slides 24–26).
    - Development stages: document "Temperature model / MINN for temperature / Mosquito model / Combined model"; slide 25 "Stochastic temperature model / MINN for the temperature model / Stochastic mosquito model / Temperature and mosquito models combined".

    **minor** (PROPOSAL_RULES D3 asks for the same name everywhere)

33. **Reference list, document vs slide 27.**
    - Slide 27 has **Liu-Helmersson et al. 2014**, which the document deliberately left out (literature review marks it "check") and which no slide or paragraph seems to cite. Either drop it from slide 27 or check it.
    - Cited on slides but missing from slide 27: Islam et al. 2018 (slide 12), El Moustaid and Johnson 2019 (slide 12), Allen 2017 (slide 18).
    - In the document but not on slide 27: Allen 2017, El Moustaid 2019, Hasan 2025, Islam 2018, Lu 2021, Rahman 2020, Vaidya et al. 2018, Viet Cuong 2024.
    - O'Leary: arXiv in the document vs J. Comput. Phys. on the slide (item 16).
    - Slide 27 lists data sources (DGHS, weather, geoBoundaries map); the document's References has none, although its Data paragraph names them.

    **should-fix**

34. **Result on slides vs document.** Slide 16 shows 94.4% **and** 86.0%; slide 15 shows the two-waves values (r = 0.238, σ = 1.11, half-year wave 2.44 °C). After the switch to one_wave, slides 15–16 must change with the document (items 1–2). **must-fix (slides)**

35. **Abstract.** The slide 2 Abstract uses "measure" (item 22); the document says "shows with models". Steps 1–4 match. **must-fix (slides; same as item 22)**

36. **Research fields (l.115) vs slide 20.** The document has "Epidemiology and public health … use of mosquito predictions for dengue risk"; slide 20 has "Epidemiology: Mosquito-borne disease risk, the long-term aim". Same idea in different words. **No problem.** Titles match (E16 official title); the outline headings on slide 3 match the document.

## F. Headings and length

37. Headings: Abstract; 1 Introduction; 2 Problem statement and proposed solution; 3 Objectives (general and specific); 4 Justification and importance; 5 Problem background (5.1 Research fields); 6 Software methodology; 7 Feasibility (7.1 Time budget, 7.2 Development stages, 7.3 Gantt chart); References. These match the CSRC template order (`notes/proposal/CSRC_thesis_proposal_template.pdf`). Every section the COMP 797 sheet lists has at least one paragraph. **Pass**, apart from the "Chart" capital (item 31). Length: **8 pages** (6.6 pages of text plus 1.4 of references), within the 6–8 page target and much shorter than the 14-page example. **Pass.**

## G. Grammar and spelling

38. l.17 "report 188,187 dengue hospital admissions in Dhaka" right after "For Dhaka, the capital," says Dhaka twice (item 5). **minor**
39. l.13 "the 95% band of its simulated daily mean temperatures contains 94.4% of the real days": the phrase is hard to follow; "real days" really means real daily mean temperatures. **minor**
40. l.41 "respond to temperature in a curved, not straight-line, way" is understandable but awkward ("non-linearly", or "in a curved way, not along a straight line"). **minor**
41. l.23 "Therefore it is not known" needs a comma after "Therefore". **minor**
42. l.47 one very long paragraph (about 230 words, 11 citations); hard to read. **minor**
43. American spelling throughout ("modeling", "organized"). Consistent. No spelling errors found.

## H. PDF layout (all 8 pages viewed at 90 dpi)

44. Page 2: about the bottom eighth is empty because section 5 starts on a new page. Page 6: about the bottom sixth is empty because `\needspace` moves the Gantt chart to page 7. Acceptable, but tighter breaks would help. **minor**
45. Pages 4–5: the table and equations show correctly. The √day units and the Gantt ■/□ marks show correctly (also in the .docx). No overflow, no cut-off lines, no broken equations. The .docx has no header or footer parts. **Pass.**

## Count by severity

- **must-fix: 9** — items 1, 2, 3, 8, 22, 29, 30, 34, 35. Items 22 and 35 are the same slide problem; items 1, 3 and 34 come from the one_wave switch.
- **should-fix: 10** — items 4, 5, 7, 9, 10, 15, 16, 17, 18, 33
- **minor: 18** — items 6, 11, 12, 14, 19, 23, 24, 26, 27, 28, 31, 32, 38, 39, 40, 41, 42, 44

**Fresh check needed:** after the one_wave rewrite, check the Step 1 section, the Abstract result and slides 15–16 again.

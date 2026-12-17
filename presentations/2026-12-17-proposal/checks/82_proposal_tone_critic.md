# 82 Proposal document: tone, structure, formatting and grammar critic

Files checked: `document/proposal.md` and `document/proposal.pdf` (16 pages, every page rendered at 70 dpi and viewed).
Role: critic only. Nothing in the document was changed.

Constraint I respected: `notes/proposal/PROPOSAL_RULES.md` A1 fixes the top-level headings and their order (CSRC template), so I do not ask for any top-level heading to be renamed, added or moved. Content suggestions below fit inside existing sections.

Voice check: no "I", "my" or "me" in the body. First-person plural is used throughout. Good.

---

## MUST-FIX

### M1. Two data sources are cited but missing from the References
- The DGHS press releases are cited in the Introduction, the Figure 1 caption, §5.3 and the Importance bullet ("(DGHS; Hasan et al., 2025)"), but the reference list has no DGHS entry.
- The temperature source is given only as "Historical weather records for Dhaka" (Figure 1 caption, §5.3). A committee member will ask where these came from. `data/README.md` does not name the provider either (the column names `datetime`, `temp`, `tempmax`, `tempmin` suggest a commercial weather API, but Anusha must confirm this).
- Fix: name the provider in §5.3 and the Figure 1 caption, for example "Daily weather records for Dhaka from [provider] provide …", and add two reference entries: "Directorate General of Health Services (DGHS), Bangladesh. (2022–2024). *Daily dengue press releases* [Press releases]. [URL]" and the weather provider, with its URL and access date.

### M2. Plan inconsistency: MINN for the mosquito model has no place in the timeline
- Specific objective 2: "Build a MINN that learns the temperature and mosquito models by moment matching, first for the temperature model and then for the temperature-driven mosquito model."
- §5.5.1: "The network will first learn the temperature model and then the temperature-driven mosquito model."
- Abstract and Figure 2 caption: "a MINN learns both models".
- But Table 5, Table 6 and Development stage 2 only contain "Step 2: MINN for temperature" (stage 2 is "complete when the network reproduces the mean and variance of the temperature model"). Step 3 runs after step 2, so the MINN cannot learn a mosquito model that does not exist yet. DECISIONS P34 also says step 3 is "without dengue, no MINN".
- Fix (one of two, Anusha/advisor to decide): (a) state in Objective 2 and §5.5.1 that the MINN is trained on the temperature model in this project, and that applying it to the mosquito model is part of step 4 or of the "if time allows" extension; or (b) add a timeline row and a completion criterion for "MINN for the mosquito model". Option (a) is the smaller change and matches P34.

### M3. Symbol clashes a mathematics committee will notice
- θ is used for three things: the development rate θ(T) (Eq. 1, 7), the phases θ_m(t), θ_d(t) (Eq. 2–5), and the network parameters θ (Eq. 6).
- A is both the seasonal temperature component (Eq. 2–5) and the aquatic mosquito compartment (Eq. 7–8). The text patches this ("here A denotes a number of mosquitoes, not the seasonal temperature component"), which reads as a workaround.
- σ is both a noise intensity (σ_m, σ_d) and a variance (σ²(t_k)); μ is both a mean μ(t_k) and death rates μ_a, μ_m.
- Fix: keep A and M for mosquitoes (rule D3) and θ(T) for development (Vaidya and Wang notation); rename the network parameters to w ("a neural network with parameters w"), the phases to ψ_m, ψ_d, the seasonal temperature component to S(t), and the data moments to m(t_k), v(t_k) (predicted: m̂, v̂). Then delete the parenthetical patch in §5.5.2.

### M4. Figure 5 splits a sentence and sits far from its text
- In the PDF, Figure 5 (test year) floats to the top of page 10, between "…the gap between the predicted and the estimated moments, (6)" on page 9 and "with gradient descent." on page 10. It belongs to §5.4.3 but appears inside §5.5.1.
- Fix: force Figure 5 (and Figure 4) to stay with their paragraphs, e.g. `\usepackage{float}` and `[H]` or `[!htbp]` for these figures, or move the "Finally, to test the model…" paragraph before Figure 4 so both figures can share a page. Also rewrite the sentence so the equation does not hang mid-sentence: "Fourth, the network is trained by gradient descent to minimize the gap between the predicted and the estimated moments: (6)".

### M5. Orphaned headings and half-empty pages
- Page 5: heading "5.2 Previous approaches and how this work overcomes them" is alone at the bottom, followed by about 40% blank page. Cause: in the source, `\needspace{14\baselineskip}` sits after the heading (line 95–97) instead of before it. Move it above `## Previous approaches…`.
- Page 6: heading "5.4 Preliminary results: the stochastic temperature model" is alone at the bottom of the page; its text starts on page 7. Add `\needspace{6\baselineskip}` before it (or before every `##`/`###`, e.g. via `\usepackage{needspace}` plus a titlesec `\needspace` hook).
- Page 2: Figure 1 is alone on a float page with roughly 60% white space above and below. Fix: allow `[!htbp]`/`[H]` so it sits after the second Introduction paragraph, or reduce its height slightly so it fits on page 1–2 with text.
- Page 8: the bottom ~35% is blank because Figure 4 was pushed to page 9 (same float fix as M4).

---

## SHOULD-FIX

### S1. Spelling: mixed US and UK
US spelling is already used for "modeling" (Abstract) and "Gray" (Figure 1 caption), so standardize on US. Change in the body (do not change cited titles, e.g. Alaton et al. "modelling", Benth "modelling"):
| Line | Current | Replace with |
|---|---|---|
| 79 | hospitalised | hospitalized |
| 99 | summarised | summarized |
| 193 (Table 3 caption) | modelled | modeled |
| 203 | minimising | minimizing |
| 245 (Table 4) | summarise and visualise | summarize and visualize |
| 255 | organised | organized |
Also: "3 PM" (line 156) → "3 p.m."; "with no value on 8 days" → "with values missing on eight days" (numbers below 10 in words, APA).

### S2. Figure legends say "real", the text says "observed"
- Figures 3, 4, 5 legends: "real daily mean", "real daily range". Text and captions use "observed". Use "observed daily mean" / "observed daily range" in the legends.
- Figure 5 caption says "(red)" but the band is drawn in light pink. Use "(pink)" or "(red shading)".

### S3. Equations (5) and (8) overflow; their numbers drop to a new line
Both are single-line displays that are too wide (PDF pages 7 and 10). Split each over two aligned lines, e.g. Eq. (5): first line Y_i and X_i, second line r_m and σ_m; Eq. (8): dA on the first line, dM on the second.

### S4. Table 2 splits across pages 7–8
Only the last two rows (σ_d, φ_d) carry over, with a repeated header. Keep it on one page (`\needspace{12\baselineskip}` before the paragraph "Days with |sin θ_m| < 0.1…", or allow the table to float).

### S5. Table widths are not uniform
Tables 1, 2, 4, 5 and 6 are full text width; Table 3 is narrower and centered. Make Table 3 full width (widen the dash row in the source, line 187) so all six tables look the same.

### S6. Table 5: empty Hours cells for Fall 2026
Blank cells look unfinished. Put "—" in the three Fall rows and in the Step 5 row, or add the actual Fall hours.
Also the date-range style varies: "21 Aug – 20 Sep 2026" (spaced) vs "15 – 26 Feb 2027" (spaced, same month) vs "22–28 July 2023" in the text (unspaced). Use spaced en dash only between full dates and unspaced within a month: "15–26 Feb 2027", "1–21 Mar 2027", "22–28 Mar and 5–18 Apr 2027".

### S7. Redundant box and heading in Objectives
§3.1 heading "General objective" is followed by a box also titled "General objective". Keep the subsection heading and drop the box title (or keep the box and drop the subsection, so §3 reads: box, then "Specific objectives" list). Same pattern is less visible in §2, where the first paragraph and the "Problem statement" box say nearly the same thing:
- Paragraph: "Mathematical models of mosquito populations usually represent temperature as a constant, a seasonal mean or a smooth periodic curve…"
- Box: "Mosquito population models treat temperature as a constant or a smooth periodic curve, but the real temperature of Dhaka varies at random, across seasons and from day to day."
- Suggested box text (adds the gap, not a repeat): "Current mosquito models ignore the random part of temperature, so the size of its effect on the mosquito population of Dhaka is unknown."

### S8. Steps are used before they are introduced
§5.3 says "These data are used in steps 1–4" and later text uses "step 1", "step 4", but "step" is never defined. Add one sentence at the start of §3.2: "The work is organized in five steps, one for each specific objective below."

### S9. Missing content a committee will expect (fits inside existing sections, no new top-level heading)
- **Expected outcomes / contributions.** There is no explicit statement of deliverables. Add a short paragraph at the end of §3.2 or §4.2, e.g.: "The expected outcomes are (i) a stochastic temperature model fitted and validated for Dhaka, (ii) a MINN trained by moment matching for this model, (iii) a temperature-driven stochastic mosquito model, and (iv) an estimate of how much each source of randomness changes the predicted mosquito population, reported in the final project report and a journal manuscript."
- **Limitations.** §7.2 lists one risk only. The document itself shows others; name them with a mitigation each:
  - the drift in Eq. (3) is singular where sin θ_m = 0, which forces the |sin θ_m| ≥ 0.1 cut-off and widens the band in April and October (stated in §5.4.3 but not treated as a limitation);
  - moment matching normally uses many repeated trajectories, but Dhaka gives one series (stated in §5.5.1 as "part of the work", which is really a risk);
  - mosquito parameters (k, C) are not fitted to Dhaka data;
  - the test-year coverage drops to 87.8%, mostly in a January cold spell.
- **Evaluation criteria for step 4.** Development stages give completion criteria, but step 4 has no measure of success. Say how the comparison with cases will be judged (e.g. timing of peaks in weeks, correlation of predicted risk with weekly cases).
- **Data processing.** `data/README.md` says Friday case counts were replaced by the average of Thursday and Saturday (`cases_corrected`). If Figure 1 uses this column, §5.3 should say so in one sentence.

### S10. Parameter choices justified only by "as suggested by the advisor"
- "k = 0.5, and the carrying capacity is C = 10,000, as suggested by the advisor." and "As requested by the advisor, every step of the network will be documented, including where the equation and the noise dW enter."
- To a committee this reads as housekeeping and gives no scientific reason. Suggested: "where … k = 0.5 is the fraction of eggs that develop into females [verify meaning and source in docs/04_mosquito_model.md], and the carrying capacity C = 10,000 is set for illustration; because C scales the population, results will also be reported relative to C." Delete the "As requested by the advisor…" sentence, or rephrase: "Each stage of the network, including where the model equations and the noise dW enter, will be documented."

### S11. Software methodology paragraph reads as internal workflow
"Each result is checked by an independent verifier before it is saved, and a tracker records every request of the advisor and its status." This is internal process (and "verifier" is unclear to a reader). Suggested replacement for the last three sentences of §6:
"Earlier results are archived rather than deleted, and each step has a Jupyter notebook generated from its code. Each step follows the same cycle: derive the equations, set the parameters from the data and the literature, simulate, compare with the data or with an exact solution, and review the result with the advisor."
The paragraph also starts four sentences with "Each"/"Earlier"/"All"; this replacement removes most of them.

### S12. Feasibility bullet that belongs elsewhere
"**Practical impact.** The project will lay the groundwork for dengue risk prediction in Dhaka." This is importance, already covered in §4.2 (rule E3). Delete it.
"**Research environment.** … and is supported by San Diego State University." is vague; say what support (computing, Computational Science Research Center) or drop the clause.

### S13. Repeated facts (rule E1) and repeated phrases
- 321,179 cases and 1,705 deaths appear in the Introduction and again in the Importance bullet. Replace the bullet with: "**Burden of dengue.** Bangladesh had its worst dengue year on record in 2023, and Dhaka carries a large share of its cases."
- The Intro calls them "reported cases"; the Importance bullet says "were hospitalised". Use the same term both times.
- "14.1 °C" appears three times (Intro, §5.4.3 is fine as a result; drop it from one of the others).
- The 2024 test-year design is stated in §5.3 and again in §5.4.3; keep it in §5.4.3 only, or shorten §5.3 to "2024 is held out as a test year (§5.4)".
- Phrase counts in the body: "smooth temperature curve" 6×, "if time allows" 6×, "across seasons and from day to day" 5×, "of Dhaka" 13×. Vary or cut, e.g. "the city" for some "of Dhaka"; "a smooth curve" after the first use; "the optional extension" for some "if time allows".

### S14. Robotic or formulaic sentences (with replacements)
| Where | Current | Suggested |
|---|---|---|
| §4.2 opening | "The proposed work is important for the following reasons." | "The work matters for public health and for methods." |
| §5.6 | "*Stochastic differential equations* provide … *Mathematical biology and population dynamics* provide … *Scientific machine learning* provides … *Epidemiology and public health* provide the setting…" (four identical openings) | "The random temperature and mosquito models, their estimation and their numerical solution draw on *stochastic differential equations*. The temperature-dependent life cycle comes from *mathematical biology and population dynamics*, and the MINN from *scientific machine learning*. *Epidemiology and public health* supply the setting: dengue in Dhaka, its reported hospital cases and the use of mosquito predictions to assess risk." |
| §7.4 | items 2–5 all begin "Complete when …" | Keep the list but vary: "Done once the network reproduces …", "Finished when the mosquito model runs …", "Complete when …", "Concludes with a comparison of the dengue model with …" |
| §4.1 | "In this example the fluctuations reduce the average development rate." (restates the numbers just given) | Delete, or merge: "…an average of 0.108 per day, about 13% lower: here, fluctuations slow development." |
| §7.3 | "In Spring 2027 the tasks follow one another at 9 hours per week (Table 5). We also plan to publish the results as a journal paper." | "In Spring 2027 the tasks run one after another at 9 hours per week (Table 5), ending with a project report and a journal manuscript." |
| §7.1 | "Step 1 is already fitted and validated." | "The step 1 model has already been fitted and validated." |
| Abstract opening and Introduction opening | "Dengue is transmitted mainly by *Aedes aegypti* mosquitoes…" / "Dengue is a viral disease transmitted mainly by *Aedes aegypti* mosquitoes…" | Open the Introduction differently, e.g. "Dengue is one of the fastest-growing mosquito-borne diseases in the world." (then the WHO figures). |
| Abstract | "and a prediction of the mosquito population and of the dengue risk, taken as proportional to the mosquito population." | "and predictions of the mosquito population, with dengue risk taken as proportional to it." |
| §1 ¶1 | "The virus first circulated in forests, between non-human primates and forest mosquitoes, before it moved into human populations and became established in cities (Vasilakis et al., 2011)." | Tangential and breaks the flow from burden to biology. Delete, or move to the end of the paragraph. |
| §1 ¶4 | "dengue cases do not rise and fall with temperature in a simple, linear way" | "dengue cases do not rise and fall in step with temperature" |
| Table 1 header and §5.2 title | "How we overcome it" / "how this work overcomes them" (present tense for planned work, rule B1) | "How we will overcome it" / "how this work will overcome them" |
| §5.5.1 last sentence | "…and with a two-sample t-test." (test of what?) | "…and with a two-sample t-test comparing the network's predicted values with the simulated values." |
| §5.3 | "Days with \|sin θ_m\| < 0.1, near early April and early October, were excluded…" | "Days with \|sin θ_m\| < 0.1, which fall near early April and early October, were excluded…" |

---

## MINOR

- m1. Title page: consider adding the degree line ("Master of Science in Computational Science") under "COMP 797 Project Proposal". Otherwise clean.
- m2. Contents page: fine. Page numbering (roman i on contents, arabic from the Abstract) is correct.
- m3. Capitalization of steps: text uses "step 4", tables and headings use "Step 4". Acceptable, but "Step 4" in running text when it names the step (e.g. "the model comparisons of Step 4") would match the tables.
- m4. Eqs. (2), (4), (5), (6), (7), (8) are never referred to by number. Not wrong; one reference each to (6) and (8) in §5.5.3 or §7.4 would tie the plan together ("the moment loss, Eq. (6)", "the coupled system, Eqs. (4) and (8)").
- m5. Gantt chart (Table 6) has no row for Step 5, whereas Table 5 lists it. Either add an empty or hatched row, or remove it from Table 5 for consistency.
- m6. Table 4 row "Results | Produce the figures and run each step" mixes two things; "Figures and notebooks | Produce the figures and rerun each step" is clearer.
- m7. "SDSU Student Symposium": check the official name (SDSU Student Research Symposium, S3).
- m8. Lenz et al. is dated 2027 while the proposal is dated December 2026; fine if the journal volume is 2027, but a committee may query it. "(2027, in press)" or the online year would avoid the question.
- m9. Abstract sentence "If time allows, the framework will be extended to a full dengue transmission model." is fine; with M2 fixed, also check the Abstract still matches the plan.
- m10. Boxes: the three keyboxes are visually identical (good). Captions: figure captions below, table captions above, same red "Figure n." / "Table n." style (good). Table rules uniform (good).
- m11. Grammar is otherwise clean; no comma splices or agreement errors found. Long sentences that would read better split: §2 last paragraph sentence 4 ("Because the mosquito rates already depend on temperature, …"), §5.5.3 sentence 4 (the semicolon list of four checks; consider a short numbered list).

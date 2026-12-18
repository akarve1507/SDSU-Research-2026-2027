# 91 Final written proposal: verifier report (17 Dec 2026)

Checked: `document/proposal.md` (version saved 22:13) and `proposal.pdf` (22:13, now **26 pages**: 4 front-matter pages, i to iv, plus 22 numbered pages; not 20). Body text is the same as the earlier read; only the front matter changed (Abstract page, TOC, lists of figures and tables).
Verifier only: nothing was fixed.

## Numbers checked and correct
- daily_data.csv: 1,096 days; 188,187 cases (`dengue_cases_dhaka`); 8 missing days = 11 Jan 2023, 16 Feb 2023, 18–23 Jul 2024; weekly peaks with 7-day blocks from 1 Jan 2022: 2022 = 29 Oct–4 Nov (3,529), 2023 = 22–28 Jul (8,059), 2024 = 2–8 Nov (2,822). "More than three months earlier" holds. T_mean 14.06–33.78 °C becomes 14.1–33.8; there are no missing temperature days.
- S02 results.json: Table 2 (27.11, 4.54, 268.4, 0.111, 1.04, 3.86, 0.278, 0.884, 0.625), yearly amplitudes 4.31/4.26/5.06, 1,026 of 1,095 pairs.
- S03 results.json: 93.16 % (shown as 93.2 %), SD 0.34, 87.76 % (shown as 87.8 %). I re-ran these with the plug-in (20 seeds × 200 runs) and got the same values.
- Table 3: 27.11/27.09, 31.28/31.01, 23.56/23.15, 3.86/3.93. The build scripts (`build_opening.py`, `make_figures.py`) assert these values. Every difference is ≤ 0.41 °C, so "within 0.5 °C" holds.
- "About half of the missed 2024 days fall in January": recomputed. On average 44.8 days are missed per seed, and 24.6 of them (55 %) fall in January. The coldest day is 22 Jan 2024. Fair.
- θ(T) constants agree with docs/04 §1 and the mosquito plug-in. k = 0.5 and C = 10,000 also agree.
- Jensen example: θ(27.11) = 0.1238, θ(20.11) = 0.0632, θ(34.11) = 0.1532, average 0.1082, which is 12.6 % lower ("about 13 %"). Correct.
- Eq. (5) (integrating-factor solution), Eq. (6) (matches `fit_one_wave`), Eq. (9) a(t), b(t) for Eq. (3) and Eq. (4), φ_d = 0.625 = 3 p.m., zeros of sin θ_m on 7–8 Apr and 7–8 Oct, and the sign of a(t) before and after each zero: all correct.
- Time budget: Spring total 14 weeks and 126 h at 9 h/week. 29 Mar 2027 is a Monday. The Gantt chart agrees with Table 5.
- References: 26 cited works and 26 entries, matched one to one. Author and year agree. APA style is consistent ("&" inside parentheses, "and" in running text).
- Figure order (1 in 2.4, 2 in 5.3, 3–5 in 5.4.4), Tables 1–6, Eqs. (1)–(11), and the cross-references (Sections 1.3/1.4, 5.4.1, 5.4.3, 5.4.4, Eq. (7), Eq. (9), Eqs. (3)–(4)) all point to the right places.
- There is no "BSDE", no "guess" and no file or track names in the text. "I" is used for own work (5.3, 5.4.2–5.4.4) and "we" for model choices and plans.

## Claim 2: stochastic mean vs smooth profile (recomputed)
Method: the plug-in `OneWave.simulate_daily_mean` with `params_all_years` and the S03 manifest settings (sin_limit 0.1, daily step, 365-day warm-up), compared with `smooth_curve`.
- 2000 runs: max |difference| = 0.66 °C (seed 1), 0.62 °C (seed 2), 0.68 °C (seed 3). The Monte Carlo standard error is about 0.055 °C per day, so these maxima include noise.
- 20,000 runs (seeds 1–10 pooled): the underlying max is **0.56 °C**. Half-month averages peak at about 0.40–0.47 °C.
- Sign: the mean is **cooler** than the profile after early April and **warmer** after early October.
- Periods with |difference| > 0.2 °C: 8–9 Apr to 4–5 May and 8–9 Oct to 1–4 Nov in every year (about 26–28 days). Outside these periods the mean |difference| is 0.03 °C.
- Verdict: "about a month" is fair. "Up to about 0.7 °C" is the high end of single 2000-run maxima; the underlying difference is about 0.55–0.6 °C. The figure also has no saved source in the repo (rule C1): grep finds 0.7 °C only in proposal.md.

## MUST-FIX
1. **0.7 °C has no saved source (C1) and overstates the underlying value.** Sentences: §2.4 "They differ by up to about 0.7 °C, and only for about a month after early April and after early October (Section 5.4.1)." and §5.4.1 "…the mean of the model differs from the smooth profile by up to about 0.7 °C for about a month after early April and after early October."
   Fix: "by up to about 0.6 °C (cooler after early April, warmer after early October), for about a month after each date". Then save the check (script and output) in the repo and record it in `checks/sources_document.md`. If the 2000-run figure is kept, say "up to about 0.7 °C in single sets of 2000 runs" and save that run.
2. **Running header "COMP 797 Project Proposal / A. A. Karve" on every page.** DECISIONS H2 and Anusha's standing preference say no headers or footers unless they are required. Remove the header unless the CSRC template asks for it, or confirm with Anusha.

## SHOULD-FIX
3. **Temperature equations in sin/cos form (rule D2).** §5.4.1 "$a(t)=\omega_m\cot\theta_m-r_m$" and §5.5.1 "with $a(t)=\omega_m\cot\theta_m-r_m$". Fix: write $\omega_m\cos\theta_m/\sin\theta_m-r_m$ in both places.
4. **Present tense for future work (B1).** §2.4 "These runs, like the 2022–2024 comparison, use direct simulation, because the MINN predicts only one week ahead and is trained only on the fully random model." Fix: "…will use direct simulation, because the MINN will predict only one week ahead and will be trained only on the fully random model."
   The same applies to the §2.4 bullets: "It is trained first…" becomes "It will be trained first…"; "the trained network gives" becomes "will give"; "these come from many simulated paths" becomes "these will come from…".
5. **Same fact in two places (E1).** The 0.7 °C sentence appears in both §2.4 and §5.4.1. Keep the number in §5.4.1 only. In §2.4 write: "The two differ only for about a month after early April and after early October (Section 5.4.1)."
   The Mordecai range "about 18 °C and 34 °C" also appears in both §1.4 and §5.1. Keep it in §1.4, and in §5.1 keep only "fastest between 26 °C and 29 °C".
6. **The loss in Eq. (8) is unscaled, but the preliminary runs scale it.** S07 divides the variance term by σ². S08 scales the mean by the path spread and uses log variance. Fix §5.5.1: "minimize a moment-matching loss, for example (with each term scaled to a common size)". Or add after Eq. (8): "Each term will be scaled so that means and variances of different sizes count equally."
7. **"Outside these two periods" (§2.4, §5.5.3 item 1).** The mosquito population carries memory, so a temperature-mean difference in April or October can affect mosquito numbers for weeks afterwards. Suggest: "…outside these two periods and the weeks that follow them", or report the mosquito difference for these periods separately.
8. **Layout: large blank areas.**
   - p. 11: about half the page is blank, because Table 2 (`\needspace{13\baselineskip}`) is pushed to p. 12, where it stands alone.
   - p. 18: the bottom half is blank before Table 5 on p. 19.
   - Fix: allow the tables to float, or lower the `\needspace` values. Otherwise move the sentence "Table 2 lists the fitted values." so that it sits next to the table.
9. **The PDF is now 26 pages, not 20.** Check that this fits any page limit, and update anything that says 20 pages.

## MINOR
10. **Spelling is US throughout** (modeled, modeling, summarizes, minimize, gray) except §2.1 "Sharmin et al. (2015) analysed". Change to "analyzed". "Modelling" in reference titles stays as published.
11. §2.4 "This curve is close to the long-run mean of the stochastic temperature model. They differ by…": "They" is unclear. Fix: "The two differ by…".
12. §4.1 "where $f$ is concave the average rate is lower": add a comma after "concave".
    §4.1 "The same holds for egg laying and mortality": mortality is convex, so its error goes the other way. Suggest: "Similar errors arise for egg laying and mortality."
13. §4.1 "If instead the temperature spent half of the time at 20.11 °C and half at 34.11 °C, which has the same mean, the rate would be 0.063 and 0.153 per day". Smoother: "…half at 34.11 °C (the same mean), the rate would be 0.063 and 0.153 per day at these two temperatures, and its average…".
14. Table 6 (Gantt chart) is never referred to in the text. Add "(Table 6)" to the §7.5 heading text, or a one-line lead-in.
15. Notation: θ is both the development rate θ(T) (Eq. 1, Eq. 10) and the phase θ_m, θ_d (Eq. 2). A is clarified in §5.5.2, but θ is not. Optional: one clause in §5.5.2.
16. Fig. 1 writes "day-night" with a hyphen; the text uses "day–night" with an en dash. A hyphen is the standard form for a compound adjective. Either way, make them the same.
17. Fig. 5 caption "Band of the model fitted to 2022 and 2023 only (gray) and its band for 2024 (red)" reads as two models. Suggest: "Band of the model fitted to 2022 and 2023 only, over the fitting years (gray) and over 2024 (red), with the observed daily mean temperature."
18. §5.5.1 stage 2 "at each day $s=1,\dots,7$": correct for S08 (end of each day). S07 uses the sample moments at every path step. This is acceptable as a plan.

## Consistency of MINN, dengue risk and comparisons (Abstract, 1.5, 2.4, 3, 5.5, 7)
- **MINN.** All sections agree that it is trained on temperature first (checked against exact moments), then on the coupled mosquito model, and gives week-ahead mean and spread from a given day. §2.4 states that the 2022–2024 results come from direct simulation. §3 step 2/4 and §7.4 stages 2/4 match.
- **Match with the steps.** §5.5.1 (start day t0, state on that day, s in 0–7 days, sample mean and variance of simulated paths) matches S07 Part B Method 2 and S08. S08's start state is the day's temperature state plus mosquito numbers from random runs; this matches §2.4 "given the temperature and the numbers of aquatic and adult mosquitoes on any day". No S07 or S08 results are reported. Good.
- **Dengue risk.** Proportional to adult numbers in the Abstract, §2.4, §5.5.3 and §7.2. The comparison with cases (peak timing and correlation) in §5.3 and §5.5.3 is consistent. Step 5 is conditional everywhere.
- **What is compared.** Stochastic vs smooth-driven model, switching sources of randomness on and off, and sensitivity. Consistent across sections.

## Layout (PDF pages viewed)
- Title, Abstract, TOC and lists look fine.
- Fig. 1 is on the same page as its text. Fig. 2 is inside §5.3. Figs. 3–5 sit next to §5.4.4.
- Blank half-pages on pp. 11 and 18 (item 8).
- No overflowing tables. The Gantt chart fits. No orphan headings found.

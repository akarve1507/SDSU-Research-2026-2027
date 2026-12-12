# Decisions log

Every decision made during the project, why it was made, and who decided. Newest decisions are at the bottom of each section. "Prof" = Professor Vaidya.

## A. Temperature model

| # | Decision | Why / notes | By |
|---|---|---|---|
| A1 | Temperature model is $T(t)=T_m+A(t)+B(t)$, with $A=\varepsilon_m(t)\sin\theta_m$ (seasonal) and $B=\varepsilon_d(t)\sin\theta_d$ (day–night). | Extends the Vaidya–Wang smooth profile with random amplitudes. | Prof + Anusha |
| A2 | Final equations stay in **sin/cos form**, not cot form. | Prof's instruction. The boxed equations image (`notes/professor_handwritten/final_boxed_temperature_equations.png`) is final. | Prof |
| A3 | Keep the names **A(t) and B(t)** even though A(t) is also the aquatic mosquito population. | Prof said keep both for now. In code we use `A_temp` and `A_aq` to avoid mixing them up. | Prof |
| A4 | Amplitudes are mean-reverting: $d\varepsilon=r(\bar\varepsilon-\varepsilon)\,dt$, with noise added as $\sigma\,dW$. | Gives the final dA and dB equations. | Prof + Anusha |
| A5 | Analytical solution by integrating factor; it is valid **between zeros of $\sin\theta$**. | It divides by $\sin\theta$. | Claude, accepted |
| A6 | $\phi_d=0.625$ is **assumed** (daily peak at 3 PM). | Data has only daily mean/max/min, no hourly data. | Claude, accepted |
| A7 | Diurnal amplitude $\varepsilon_d=(T_{\max}-T_{\min})/2$ (**half** the daily range). | B swings from $-\varepsilon_d$ to $+\varepsilon_d$. Plots say "diurnal amplitude". | Anusha agreed |
| A8 | In the $r_m$ regression, days with $\lvert\sin\theta_m\rvert<0.1$ are **excluded** (69 of 1095). | Avoid dividing by almost zero (near April and October). | Claude, accepted |
| A9 | Simulate $A$ with Euler–Maruyama (1-day step), $\sin\theta_m$ clipped at ±0.1 in the denominator. | Same zero problem. | Claude |
| A10 | Simulate B through its amplitude: step $\varepsilon_d$ hourly, then $B=\varepsilon_d\sin\theta_d$. | Direct simulation of the dB equation collapsed the day–night swing to 1.58 °C (should be about 3.86 °C). Prof had said the day–night graph was too close to the average. | Claude, accepted |
| A11 | Uncertainty bands from **200 runs**: 2.5–97.5, 5–95, 7.5–92.5 percentiles (95/90/85%). | Prof asked for "97.5th, 95th, 92.5th". | Prof |
| A12 | Also show the **data's own 95% band** (31-day rolling window) vs the model band. | Prof's drawing. | Prof |
| A13 | Plot style: data, stochastic, deterministic and "mimic" on one plot; Allen-style sample paths. | Prof asked. | Prof |

## B. Paper

| # | Decision | Why / notes | By |
|---|---|---|---|
| B1 | **No dengue term.** The infection part is removed, and the dengue case data line is removed from the paper. | Focus is temperature + mosquitoes only. | Prof |
| B2 | Format follows Vaidya & Wang 2021 (spacing, fonts, run-in headings); no boxes around equations. | Anusha's request. | Anusha |
| B3 | Discussion and conclusion **left empty** for now. | Prof's instruction. | Prof |
| B4 | Title: **pending** Prof's decision. | | Prof |
| B5 | Section order: 1 Intro, 2 Data, 3 Temperature model, 4 Mosquito model, 5 Stochastic mosquito, 6 Parameter estimation & numerics, 7 Results (7.1 temperature, 7.2 mosquito: empty), 8 Discussion & conclusion (empty). | | Anusha + Claude |
| B6 | MSC codes suggested: 60H10, 65C30, 92D25, 92D30 (to be confirmed by Prof). | | Claude, pending |

## C. MMNN prediction (neural network)

| # | Decision | Why / notes | By |
|---|---|---|---|
| C1 | Use the neural-network method of Han, Jentzen & E (2018) on **our temperature model and the real dataset only** (no mosquito targets in the first version). | Anusha: "we just want it for the stochastic equation and the actual dataset… not the mosquito part for now". | Prof/Anusha |
| C2 | Predict **daily mean, max, min** at **1 day and 7 days** ahead, starting from **each real day**. | Mean alone only tests A(t); max/min also test the day–night part. | Claude, accepted |
| C3 | Reference answer = **Monte Carlo**, 2000 paths per start day (not the analytical formula). | The analytical formula divides by $\sin\theta_m$. | Claude |
| C4 | Network: one small network per time step; 2 hidden layers of width 14 (= inputs + 10); BatchNorm + ReLU; Adam, lr 0.01 then 0.001 at 60% of 3000 steps; batch 256; 5 runs; float64. | Same design as Han et al. | Claude |
| C5 | Add a **hidden-layer test** (0–4 layers, 3 runs each), like Han et al. Table 1. | Anusha: "yes we will do that". | Anusha |
| C6 | **Rename the method to "MMNN prediction" (Math Model Neural Network prediction). There must be NO "BSDE" anywhere.** | Prof's instruction (2026-11-30). The notebook, handout, plots and tables are all renamed. Older files with the old name are kept only in `archive/` folders. | Prof |
| C7 | Add an **error regression line**: plot error = MMNN − true value against the true value; **perfect = slope 0, intercept 0**. Not perfect is "better for us". | Prof's handwritten note (`notes/professor_handwritten/2026-11-30_regression_line_slope_intercept.jpg`). Prof said a perfect match would look suspicious; a small deviation shows an honest prediction. | Prof |
| C8 | Add a **t-test**: fit $y=mx+c$ (x = stochastic value, y = MMNN), compute y on the line, t-test between x and the line values; **large p means not statistically different**. | Prof's note (`notes/professor_handwritten/2026-11-30_ttest_best_fit_line_MMNN.jpg`). | Prof |
| C9 | Report the **two-sample (Welch) t-test**. The paired t-test is also computed, but it gives tiny p-values because ~1095 days detect a 0.01 °C difference. | Two-sample matches the professor's note; paired is mentioned only if asked. | Claude, accepted |
| C10 | The t-test and regression are also done against the **actual data** (extra rows). | Extra check. | Claude, accepted |

## D. Mosquito model

| # | Decision | Why / notes | By |
|---|---|---|---|
| D1 | **Next phase:** combine the temperature model with the mosquito model, and **repeat everything** done for temperature (simulation, bands, MMNN, tables, regression, t-test, hidden layers). | Prof's email after Thanksgiving + meeting. | Prof |
| D2 | Mosquito model = Vaidya–Wang vector-only model: aquatic $A$ and adult females $M_s$, with $N_M=M_s$ (no dengue). | No infection part (B1). | Claude, accepted |
| D3 | **Carrying capacity C = 10,000** (working value). | No value in our paper or Vaidya–Wang (they only compute reproduction numbers). **Ask Prof.** | Anusha |
| D4 | Hourly time step (Euler / Euler–Maruyama); one **warm-up year** (2021) so starting values don't matter. | | Claude |
| D5 | Stochastic mosquito equations use Allen's method: noise $\sqrt{\lambda_i}\,dW_i$ for the 4 events, clipped at zero. | Matches paper Section 5. | Claude |
| D6 | **No real mosquito counts exist** in the dataset, so for the mosquito MMNN the starting states come from the mosquito model **driven by the actual Dhaka temperature**. "Actual data" rows are therefore model-based, not measured. | Honest labelling: "driven by actual temperature". | Claude, accepted |
| D7 | Mosquito MMNN predicts **today's number + the change** (start value = current mosquito numbers + network output). | Without this the network was no better than "tomorrow = today". With it, it is about 16× more accurate. | Claude, accepted |
| D8 | Mosquito MMNN state X = (A_temp, ε_d, A_aq, M_s), 6 noises (2 temperature + 4 mosquito events); targets M_s and A_aq in thousands. | | Claude |

## F. Decisions after the 2026-12-07 meeting (Anusha, 2026-12-07)

| # | Decision | Notes | By |
|---|---|---|---|
| F1 | **Rename "MMNN prediction" → "MINN prediction" (Math-model Informed Neural Network)** in notebooks, plots, presentation and paper. | Matches the professor's slides. Older files keep the old name only in `archive/`. | Anusha |
| F2 | **Build a MINN version with the professor's loss** (equation residual² + initial condition² + data²) and **keep the current network too**; compare the two. | Current network = "MINN prediction, end-value loss" (Han, Jentzen & E). New one = "MINN prediction, residual loss". Temperature first, then mosquitoes. | Anusha |
| F3 | **The 5-slide talk waits** until the residual-loss MINN results exist. | Then cut the 12-slide deck to 5 slides. | Anusha |

## E. Presentations

| # | Decision | Why / notes | By |
|---|---|---|---|
| E1 | DiMo Lab talk: **10 minutes, informal but important**; use only the **outline** of the lab template (background → methods → results → conclusions). | Lab template `presentations/2026-12-dimo-lab-talk/DiMo_Lab_Slides_Template.pptx`. | Anusha |
| E2 | Title: **"A Stochastic Temperature Model for Dhaka and Its Effect on Mosquitoes"**. | Chosen from 3 options. | Anusha |
| E3 | Colours: **navy + heat orange** (matches the plot colours). | Chosen from 4 rendered theme samples. | Anusha |
| E4 | Must not look like a generic AI deck; must be **smart and interactive** → build a **custom interactive HTML presentation**, not PowerPoint. | "we are not bound to give a ppt". Design idea: thermograph chart paper, the model as the pen. | Anusha |
| E6 | **Shorter: 5 parts, not 12** (2026-12-07). Not a PPT and not slide-by-slide: a **one-page scroll story** with 5 chapters and a chapter bar, deliverable as one link that people can keep playing with. | "we dont want a ppt we want a interactive dec … something that can be delivered"; chose "Scroll story" over "Dashboard explorer". | Anusha |
| E7 | It must tell a **complete story, starting from the problem**: dengue in Bangladesh (2023 worst year: 321,179 hospitalised, 1,705 deaths, DGHS) → mosquitoes run on temperature → Dhaka's temperature is random → most models use a smooth average → our question; each chapter answers one part; the last chapter returns to the question. Uses the name MINN (F1) and the new residual-loss results. | "the problem important is the problem why we are doing this". | Anusha |
| E8 | **Replace the scroll story with a slide deck** (2026-12-07): one slide on screen at a time (arrow keys, Space, clicker, Back/Next buttons, slide bar, swipe on phones), each slide with one live element. Copy is **professional, short and persuasive**: each headline is a claim, at most three points per slide, pitch order problem → solution → proof → why it matters. | "I dont like this scroll … smart interactive deck … very to the point why did we do this project … sell this idea". Scroll version kept in `archive/v2_scroll_story/`. | Anusha |
| E9 | Slide-by-slide review (2026-12-07). **Slide 1 = project title** "A Stochastic Temperature Model for Dhaka and Its Effect on Mosquito Populations", byline (Advisor: Prof. Naveen K. Vaidya, DiMo Lab, SDSU), then **Motivation**: 321,179 dengue hospitalisations in 2023 (1,705 deaths) + three short points; no claim-style headline. **Keep the current font.** **No empty space on a slide**; say plainly that *Aedes* mosquitoes spread dengue. | Anusha found the claim headline unclear and asked for something professional; asked "what is aedes" and "no empty space on the slide". | Anusha |
| E10 | **Slide 2 = "The Stochastic Temperature Model"**: clickable T(t) = T<sub>m</sub> + A(t) + B(t), one point per term (click shows fitted values), fitted to 1,096 days, 93% of real days inside the 95% band; live 200-run band fills the right side. | Chosen from 2 options ("Model + validation"). | Anusha |
| E11 | **Slide 3 = "Math-Model Informed Neural Network (MINN)"**: training loss (dA/ds − model drift)² + (initial condition)² + λ(model − data)²; three points (equation enforced in the loss; data term 2022–2023 only, 2024 held out; same accuracy as the stochastic model on 2024); 0.08%; live 2024 error chart (stochastic model vs MINN vs MINN + data). | Chosen from 2 options ("Method + result"). | Anusha |
| E12 | **Slide 4 = "Effect on Mosquito Populations"**: two points (coupled with the Vaidya–Wang *Aedes* model, hourly; temperature sets egg-laying, development, death), temperature slider with rates, 7% fewer (32,738 vs 35,258, 200 runs), MINN within 0.03%; live mosquito chart (smooth vs random) on the right. | Chosen from 2 options ("Simulation + result"). | Anusha |
| E13 | **Slide 5 = "Conclusions and Future Work"**: three conclusions with their numbers (93%, 0.08%, 7%), three future-work items (residual-loss MINN for mosquitoes; link to Dhaka dengue case data; confirm C), "Thank you · Questions?". Slide bar renamed: Motivation, Model, MINN, Mosquitoes, Conclusions. | Chosen from 2 options ("Conclusions + future work"). | Anusha |
| E14 | **The lab talk covers only the temperature work, as work in progress** (2026-12-07). The professor has not yet seen the coupled temperature–mosquito work, so the talk shows **no mosquito model and no result numbers**, and does not say the project is done. Simple, informal, 5 slides for lab members: 1 title "A Stochastic Temperature Model for Dhaka" + motivation; 2 The Stochastic Temperature Model; 3 Fitting the Model to Dhaka Data (step-by-step build on the data + 9 parameters); 4 MINN (how it works, clickable diagram; status: built, testing in progress); 5 Work in Progress and Future Work. Previous version archived in `archive/v3_five_slides_with_mosquito/`. | "professor does not know that we have implemented the coupled temperature–mosquito model … we cant talk about that"; "keep it simple and dont tell that project is done or show the results"; "talk about work in progress and future work". Slide 3 content was Claude's assumption (Anusha left that question open). | Anusha |
| E15 | Progress talk shows the **full project title** "A Stochastic Temperature Model for Dhaka and Its Effect on Mosquito Populations", with the line **"Progress update · This talk: Part 1, the stochastic temperature model and MINN"**. The title states the project's goal; the talk itself still shows only the temperature work (E14). | "shouldn't we change the title to the model that will happen in future, this is progress presentation right?" | Anusha |
| E16 | **Official project title** (from Anusha's project form): **"Data-Driven Stochastic Mosquito Dynamic Model for Predicting Dengue Risk"**. Used on slide 1 of the lab talk (replaces the E15 title), with "Progress update · This talk: Part 1, the stochastic temperature model and MINN". Scan: `notes/official/2026-12-08_official_project_title_form.png`. | Anusha shared the form. | Anusha |
| E17 | **Presented with a Portronics SlideMate clicker, no mouse.** Forward (Page Down/→/Space) first plays each slide's build steps, then moves on; Back (Page Up/←) goes back step by step; F5 = full screen (no reload); "." or B = blackout. Back/Next buttons and the pointer hide while presenting. **No speaker-notes button** (the speaker has notes on a separate device). **No top slide bar**; only a thin progress line. **More motion**: cinematic slide changes (blur/zoom), staggered entrances, count-up of 321,179, slow grid drift on dark slides (all off with reduced motion). | "we are using a portronics pointer we want a continuous motion"; "remove speaker notes"; "remove the upper bar … add more motion and cinematography". | Anusha |
| E18 | **Slide 1 revised**: progress line says "MINN for the temperature model" (MINN is used only for the temperature section in this talk); DGHS written in full (Directorate General of Health Services; background fact only, **not used in our project**); "Aedes" removed (not in our project files) → "mosquitoes"; third point now states our approach (a smooth curve misses the random changes, so we model temperature as a stochastic process); chart has a title and a key; "Draw another random year" button removed. | Anusha's questions on slide 1. | Anusha |
| E19 | **Slide 2 builds the model in 4 clicker steps** (docs/01, Eq. 1–4): (1) T = T<sub>m</sub> + A + B; (2) A = ε<sub>m</sub> sin θ<sub>m</sub>, B = ε<sub>d</sub> sin θ<sub>d</sub>; (3) mean-reverting sizes dε = r(ε̄ − ε)dt; (4) add randomness → dA SDE (same form for dB; analytical solution found). Right side: **one figure per step** (1: mean / seasonal A over 3 years / day–night B over one week; 2: the same waves with ± size ε̄ dashed; 3: sizes starting high, normal, low pulled back to ε̄ at r<sub>m</sub> = 0.111 and r<sub>d</sub> = 0.278 per day; 4: live 200 simulated years, then the real data). | Chosen from 3 options; figures added because "each step is not shown properly with the help of a figure" ("Build the model step by step"). | Anusha |
| E20 | **Slide 3 = "Fitting the Model to Dhaka Data" in 5 clicker steps, each with a figure from the real data** (docs/02, Eq. 9–11): (1) data; (2) mean Tm = 27.11 °C; (3) seasonal sine fit, ε̄m = 4.54 °C (average of 3 yearly fits 4.31, 4.26, 5.06), φm = 268.4 d; (4) scatter of Xi vs Yi (1,026 days, |sin θm| > 0.1) with the line through the origin, slope rm = 0.111/day, spread σm = 1.037; (5) daily εd,i = (max − min)/2 with average 3.86 °C, rd = 0.278, σd = 0.884, φd = 0.625 (assumed). The page embeds daily εd,i (from the data file) for step 5. The slide is needed because it makes the model **data-driven** (official title). | Chosen ("Yes, build this"); Anusha asked why the slide is needed: answered. | Anusha |
| E21 | **Plain words for a zero-knowledge audience** on every slide (standing rule for the lab talk, reviewed slide by slide from slide 1). Slide 1: "Today: Part 1, a model of Dhaka's temperature, and a neural network that predicts it"; "Why we care"; 321,179 people went to hospital with dengue in 2023 (source: DGHS); four everyday points (bites → heat → daily jumps → our model includes them); chart key: real temperature / smooth average / our model. | "explain in layman's terms … a person with 0 knowledge is also able to understand … start from slide 1 again". | Anusha |
| E22 | **Slide 2 in plain words**: title "How We Model Dhaka's Temperature"; each step leads with an everyday sentence (normal level + summer–winter swing + day–night swing; each swing is a wave with a size; too big/too small → slowly back to normal; small random kicks every day = "stochastic"), the equation small underneath; figure labels and captions in everyday words. | E21 (zero-knowledge audience). | Anusha |
| E23 | **Slide 3 in plain words, and every sentence matches its figure** (standing rule: what is written must be what the diagram shows). Step 1 says the figure is the daily average (max/min used in step 5); step 3 marks the highest point each year (early July, from φm); step 4 figure labels both the line (pull back 0.111/day) and the spread (kick size 1.037); step 5 figure labels the average 3.86 °C and rd = 0.278, σd = 0.884; the 3 PM peak is stated as assumed. | "see that what you are writing is the same represented in the diagram". | Anusha |
| E24 | **Slide 4 = "MINN for the Temperature Model"** (MINN shown on our temperature section, status **done**): 5 clicker steps, plain words, each matching a highlighted diagram box: input (a day in Dhaka, A, εd, days ahead) → network → output (daily average/highest/lowest, 1 and 7 days ahead) → check against our dA equation (+ data 2022–2023 if used) → **example: MINN's real 2024 predictions, 7 days ahead, model-only version (mean of 5 runs), over the real temperature; picture only, no score numbers**. Embedded predictions verified against docs/09 (2024 RMSE 2.025 °C reproduced). Wording: "no real temperatures in its loss" (not "never saw 2024", because 2024 start days were inputs). | "we also want MINN on the temperature section"; chose "MINN on temperature + example". | Anusha |
| E25 | **Slide 5 = "Where We Are and What's Next"**: a roadmap, one stage per clicker press. Done: temperature model · fitted to Dhaka data · MINN for temperature. Next: mosquito model. Then: both together (temperature + mosquito). Goal: dengue risk in Dhaka. Then "Thank you · Questions and suggestions welcome". Kept to 5 slides (Anusha allowed more, but one roadmap slide says it to the point). | "next slide! it can exceed 5 slides … but to the point"; matches Anusha's plan (temperature + MINN done; mosquito, then temperature + mosquito in the coming months). | Anusha |
| E26 | **Loss written in the professor's 7 Dec form** on slide 4: (dA − [right side] dt)² + (dεd − rd(ε̄d − εd) dt)² + (start − real start)² + λ(model − data)², "zero means the equation holds". Same as our trained loss (docs/09, per-day form dA/ds = same equation divided by dt). Day–night part uses the size εd (decision A10), not B: tell the professor. | "we should update according to 7th of December right?" (meeting notes: notes/meetings/2026-12-07_professor_meeting_MINN.md). | Anusha |
| E5 | Interactive parts run the **real model and real data** (live random years, 200-run band, temperature slider for mosquito rates, randomness slider, futures/average, live mosquito simulation) plus **audience votes** before answers and **speaker notes** (N key). | Live numbers checked against the notebooks (35,258 exactly; ~93% coverage). | Claude, accepted |

## G. Meeting with Prof. Vaidya, 2026-12-10 (notes/meetings/2026-12-10_professor_meeting_in_person.md)

| # | Decision | Why / detail | Who |
|---|---|---|---|
| G1 | **Ultimate goal = stochastic dengue risk**, with the randomness carried from temperature. Steps: temperature (done) → stochastic mosquito population → dengue (only if time permits). One paper may stop after the mosquito step. | The professor's answer to "final outline and goal". | Prof. Vaidya |
| G2 | **Dengue stays out of the equations for now** (no β term). Later validation idea: dengue cases = α × M, matched with the Dhaka daily dengue cases; whether α needs its own randomness is still open. | No mosquito counts exist for Dhaka; the model "creates" the mosquito data. | Prof. Vaidya |
| G3 | **MINN loss for stochastic equations: the 7 Dec (equation residual)² idea may not work directly** (no single solution, dW random). Try **moment matching** (mean and variance; stochastic physics-informed neural ODE references) **and** equation-forcing with randomness; report both. Our current residual MINN uses the drift only (no σ dW), so it learns the average path. | The professor partly took back the 7 Dec loss. | Prof. Vaidya + Anusha |
| G4 | **First "solve", not forecast:** the network is trained by the stochastic model; 1-day/7-day forecasting comes later (maybe its own section). | "Let's not do that [7 days, one day] for now." | Prof. Vaidya |
| G5 | **No black box:** every neural-network step must be written down and explained (where the equation and dW are used). | The professor asked this several times. | Prof. Vaidya |
| G6 | **Mosquito model = Vaidya–Wang A and M equations only, always coupled with temperature** (no mosquito-only section); one Wiener process per event (egg laying, maturation, deaths, …). | Mosquito dynamics cannot be separated from temperature. | Prof. Vaidya |
| G7 | **Carrying capacity C = 10,000 or more** (1,000 is too small). | Answer to the C question. | Prof. Vaidya |
| G8 | **Paper: 4–5 results** (temperature description; mosquito dynamics; effect of randomness on mosquitoes, e.g. changing seasonal/daily amplitude; link to dengue risk). Journal format decided later; draft in January. | Answer to the paper question. | Prof. Vaidya + Anusha |
| G9 | **Project end goal (2026-12-11):** "Predict dengue risk in Dhaka by linking a stochastic temperature model to temperature-driven mosquito and dengue transmission models, using a Math-model Informed Neural Network, and show how much the randomness in temperature changes the mosquito population and dengue cases." Scope = **full dengue model** before graduation (9 steps, PROGRESS.md "Project plan"). If time runs short, the paper stops after the mosquito step and the dengue model becomes future work. | Anusha chose "Full dengue model" over "mosquitoes + α×M check" and "stop at mosquitoes"; the professor said the paper may stop after mosquitoes (G1). Tell him this plan. | Anusha |

## H. Repository rules

| # | Decision | Why / detail | Who |
|---|---|---|---|
| H2 | **No extra comments.** Do not add notes, captions, headers, footers or remarks to any deliverable (PDF, slide, abstract, document) unless they are required. Only the content Anusha asked for. | The S3 abstract PDF had an unrequested header line and a length/deadline footer (2026-12-11). | Anusha |
| H1 | **Meeting audio → notes only.** When Anusha gives a meeting recording, save only the professor's decisions and the discussion as notes in `notes/meetings/`. **Never add audio files or transcripts to the repo.** | "dont add audio and transcripts … whenever I give you meeting audio just add decisions from professor or discussion" (2026-12-11). The 2026-12-10 transcripts were removed. | Anusha |

## P. Paper plan

| # | Decision | Why / detail | Who |
|---|---|---|---|
| P1 | **Proposed, waiting for the professor: two papers.** Paper 1 = stochastic temperature + mosquito model and the effect of randomness (no MINN, no dengue). Paper 2 = full stochastic dengue model (Vaidya–Wang) + MINN that learns the spread + comparison with Dhaka cases. Both become thesis chapters. Fallback (G9) decided by end of February: Paper 2 keeps the MINN and a rough dengue check (cases = α × M). Plan: `notes/plans/2026-12-11_two_paper_plan.pdf`; tracker: `notes/plans/2026-12-11_progress_tracker.xlsx`. | MINN that learns randomness is unsolved, so Paper 1 should not wait for it. Open checks: Liu-Helmersson et al. 2014 citation (may study daily temperature range); 31 Jan has three big deliverables. | Anusha (proposal) |
| P2 | **Finish the whole project first, then work backwards:** the COMP 797 proposal is written last, from the finished work (CSRC template in `notes/proposal/`). **Proposal presentation to the committee: 17 Dec 2026.** Order: project work until 14 Dec, then the proposal is written last (15–16 Dec) from what is finished; parts not finished by then appear as the plan. | Anusha's plan (2026-12-11): "it has to be written last". | Anusha |
| P3 | **Proposal document and presentation in our own style, not like the Audrey Oliver 2023 example** (plain bullet slides). | "it is so boring … I hate that presentation" (2026-12-11). The example deck is not stored in the repo. | Anusha |

## S. S3 2027 abstract

| # | Decision | Why / detail | Who |
|---|---|---|---|
| S1 | **S3 abstract shows the mosquito model as in progress, with no mosquito results** (no "7% fewer adults"). Only result: about 93% of real days inside the 95% band (fitting data). Title: "Data-Driven Stochastic Temperature and Mosquito Modeling for Dengue Risk Assessment". Plain human tone, few dashes. | The professor has not seen the mosquito work yet (E14); the abstract cannot be revised after submission. | Anusha |

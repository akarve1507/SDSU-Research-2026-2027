# Sources for slides 5–11 (doer, 15 Dec 2026)

Every line of text shown on slides 5–11: text | source | true?
Papers marked "PubMed" had their abstract checked on PubMed on 15 Dec 2026 (title, authors, year, journal, DOI, and the claim).
Temperature model: these slides name no model version and use no fitted values (Anusha's change of 15 Dec: one_wave model; nothing on slides 5–11 depends on it).

## Slide 5 — Temperature drives the mosquito life cycle

| Text | Source | True? |
|---|---|---|
| Temperature drives the mosquito life cycle (title) | Vaidya & Wang 2021 (references/VaidyaWang_2021_PeriodicDengueModel_DCDSB.pdf) §2: δ, µa, θ, µm "are influenced by the diurnally and seasonally varying environmental temperature"; Mordecai et al. 2017 (literature_review C1; PubMed, doi:10.1371/journal.pntd.0005568) | yes |
| Egg, Larva, Pupa, Adult (boxes and arrows) | Vaidya & Wang 2021 §2 (eggs → larvae and pupae = aquatic phase → adult females); docs/04_mosquito_model.md §1 (A = eggs, larvae, pupae) | yes |
| egg laying (adult → egg arrow) | δ(T), "per capita oviposition rate": Vaidya & Wang §2, Table 2.1; S04 README §3 "(egg laying)" | yes |
| development (on the three arrows) | θ(T), maturation aquatic → adult: Vaidya & Wang §2; S04 README §3 "(aquatic → adult)" | yes (θ is one rate for the whole aquatic stage; the picture shows it on each step) |
| survival (aquatic stages) | µa(T), aquatic death rate: Vaidya & Wang §2; S04 README §3 | yes |
| survival (adult) | µm(T), adult death rate: Vaidya & Wang §2; S04 README §3 | yes |
| temperature acts here (key) | dashed arrows = effects of temperature, as in Vaidya & Wang Fig. 2.1 | yes |

Note: "biting" (in the guide) is NOT on the slide. In Vaidya & Wang the biting rate b = 0.1 is constant (Table 2.1), and the steps 1–4 model has no biting. Mordecai et al. 2017 is the source for a temperature-dependent biting rate, but its PubMed abstract does not name the traits, so it was left out.

## Slide 6 — How does day-to-day randomness in temperature change the mosquito population?

| Text | Source | True? |
|---|---|---|
| Title (the research question) | SLIDE_GUIDE slide 6; DECISIONS P31 (question wording, here with "the mosquito population") | yes (a question) |
| Mosquito models today / Smooth seasonal temperature | literature_review.md D1, D2, D4 and "Previous approaches" group 3: "temperature enters as a smooth seasonal (and diurnal) cycle; no random day-to-day part"; C1 uses mean temperature | yes for the models reviewed (notes say "the models we read") |
| Real daily temperature | the right sketch: seasons plus day-to-day ups and downs | yes (sketch, not data) |
| Day-to-day randomness: left out | literature_review group 3 "no random day-to-day part"; group 4 "not used to drive a mosquito model" | yes |
| time (one year), temperature (sketch axes) | sketch drawn in the slide's script (a cosine and a fixed-seed random wiggle); no data, no model values | sketch |

## Slide 7 — Our approach

| Text | Source | True? |
|---|---|---|
| 1 A stochastic temperature model for Dhaka | DECISIONS P34 step 1; Abstract slide (opening_template.html line 111, same words) | yes |
| 2 A MINN for the temperature model | P34 step 2; Abstract line 112 | yes |
| 3 A stochastic mosquito model, without dengue | P34 step 3; Abstract line 113 | yes |
| 4 The temperature and mosquito models combined | P34 step 4; Abstract line 114 | yes |
| Predicted mosquito population | P34 step 4 "to predict the mosquito population"; Abstract line 114 | yes |
| Arrows 1→2, 1→4, 3→4 | P34: step 2 is MINN for the step 1 model; step 4 = step 1 temperature + step 3 mosquito model (S04 README §1: temperature drives the mosquito model) | yes |

## Slide 8 — General objective

| Text | Source | True? |
|---|---|---|
| We will predict the mosquito population in Dhaka from a stochastic temperature model, and show how much day-to-day randomness in temperature changes it. | DECISIONS G9 ("… show how much the randomness in temperature changes the mosquito population"), limited to steps 1–4 by P34; future tense (PROPOSAL_RULES B1) | yes |

## Slide 9 — Specific objectives

| Text | Source | True? |
|---|---|---|
| 1 Model Dhaka's daily temperature as seasons plus a random part | P34 step 1; SLIDE_GUIDE step plan ("seasonal sin/cos part + random part"); docs/01 Eq. 4 (T = T_m + A + B) | yes |
| 2 Build a MINN for the temperature model | P34 step 2 | yes |
| 3 Build a stochastic mosquito model, without dengue | P34 step 3 | yes |
| 4 Combine the two models to predict the mosquito population | P34 step 4 | yes |
| 5 Add dengue, if time allows (dashed) | P34 step 5; P30; PROPOSAL_RULES B4 | yes |

## Slide 10 — Why randomness matters

| Text | Source | True? |
|---|---|---|
| In the lab, daily temperature swings change how mosquitoes grow, survive and lay eggs, even at the same mean | Carrington et al. 2013 (C3; PubMed, doi:10.1371/journal.pone.0058824): "larval development time, larval survival and adult reproduction depend on the combination of mean temperature and magnitude of fluctuations"; Lambrechts et al. 2011 (C2; PubMed, doi:10.1073/pnas.1101377108): mosquitoes "died faster under larger DTR around the same mean temperature" | yes (both studies are within-day swings; said in the notes) |
| The mosquito rates are curved: a cold day and a warm day do not cancel out | rate formulas, Vaidya & Wang Table 2.1, docs/04 §1–2 (µm U-shaped); docs/04 §4 "because the rates are curved" | yes (property of the formulas; no run result) |
| Adult death rate (per day); Temperature (°C); ticks 0.02–0.06, 15–30 | µm(T) = 0.1901 − 0.0134 T + 2.739×10⁻⁴ T² (docs/04 §1; S04 README §3), drawn 14–34 °C (Dhaka range, docs/04 §2) | yes |
| cold day (20 °C), warm day (30 °C) | µm(20) = 0.0317, µm(30) = 0.0346 (docs/04 §2 table) | yes |
| average of the two days' rates | (0.0317 + 0.0346)/2 = 0.0331 | yes |
| rate at the average temperature | µm(25) = 0.0263 (docs/04 §2 table) | yes |

## Slide 11 — Why it matters for Dhaka, and what is new

| Text | Source | True? |
|---|---|---|
| About 321,000 | Hasan et al. 2025 (B2; PubMed, doi:10.1017/S0950268824001791): 321,179 dengue cases reported in Bangladesh in 2023; rounded to 3 significant figures (PROPOSAL_RULES D5) | yes |
| dengue cases in Bangladesh in 2023, the largest outbreak on record | same abstract: "its largest and deadliest outbreak … reporting the highest-ever recorded annual cases" | yes |
| 1 Random day-to-day temperature drives a mosquito model for Dhaka | literature_review "Previous approaches" groups 3–4 and "Ours"; P34 step 4 | yes (new compared with the papers reviewed; notes say so) |
| 2 A MINN for the stochastic temperature model | P34 step 2; literature_review group 5 (equation-guided networks used for mosquitoes only with deterministic inputs) | yes |
| Why it matters / What is new (labels) | SLIDE_GUIDE slide 11 | — |

## Checks run
- preview_slides.py 5–11: no console errors, nothing outside the slide; every screenshot looked at.
- check_slide_text.py (opening only) and the same spelling check on slides 5–11: no unknown words.
- No "BSDE", "guessed", "two waves" or 94.4% in slides 5–11.

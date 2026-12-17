# Meeting with Prof. Vaidya, 2026-12-16 (review of the proposal deck)

Source: audio recording of the meeting (about 24 min). Only the professor's decisions and the discussion are kept here; audio and transcripts are not stored in the repo (DECISIONS H1).

## 1. Talk format

- The proposal talk is 17 Dec 2026, 11 AM: about 30 minutes of presenting and 30 minutes of questions.
- Send him the final deck today or tomorrow. The plan after the proposal will be discussed after the talk.

## 2. Title and abstract

- Add the committee members to the title slide.
- The abstract is not needed in the talk. It can stay only if it is said to be the abstract just submitted (S3), not the abstract of this talk.

## 3. Dhaka data

- Call the data **cases** (dengue cases reported in hospitals), not "hospital admissions". One dot is about 10 reported cases.
- What the Dhaka film shows: temperature and cases are **not directly (linearly) correlated**. That is the reason for a nonlinear mosquito model with a life cycle, delays and randomness. Without randomness one would expect a perfect correlation.

## 4. Problem statement and proposed solution

- The research question must say random variation across seasons **and** from day to day (already done in the deck).
- Do not say "combine the models". The mosquito model already contains temperature: its rates depend on temperature, so the temperature randomness enters it, together with the mosquito's own randomness from the life events. First the weather study, then the mosquito study.
- The neural network: after the temperature work there is one model of temperature and mosquitoes together, and the neural network is trained by that model ("solve" it).
- Show **dengue risk** in the proposed solution: the predicted mosquito population gives a prediction of dengue risk (taken as proportional). This does not need a full dengue model; a full dengue model only if time allows.

## 5. Objectives

- Seasonal and day-to-day randomness in the objectives.
- Remove "combined model"; say what the final results will show.

## 6. Justification, importance, background

- Justification and importance slides are fine.

## 7. Preliminary results

- Keep the temperature results (three years, the 95% band).
- Add a graph that shows the model is accurate: model versus observed.

## 8. Neural network slide (new)

- The deck had nothing on the neural network method. Add a slide after the temperature section and before Software.
- The deterministic MINN loss (model + data) will probably not work because of the white noise: the path is different every time.
- Present **moment matching** as the way we will solve it, with the figure from the reference (stochastic physics-informed neural ODEs, O'Leary, Paulson and Mesbah 2022). It is a proposal, not a result.

## 9. Feasibility and time budget

- Feasibility: remove the "limited time" risk; limited time is a limitation for everybody.
- Time budget: mention that we eventually want to publish a paper.

---
title: "Speaking script"
subtitle: "Data-Driven Stochastic Mosquito Dynamic Model for Predicting Dengue Risk"
author: "Anusha A. Karve"
date: "17 December 2026, about 50 minutes"
---

[CLICK] means one click, one arrow key or one scroll step.

# 1. Title (0:30)

- Good morning. My name is Anusha Karve, and my advisor is Prof. Naveen Vaidya.
- My project is a data-driven stochastic mosquito model for predicting dengue risk.

# 2. Abstract (1:30)

- I propose a Math-model Informed Neural Network, or MINN, framework for data-driven stochastic modeling of temperature and mosquito dynamics in Dhaka, as a step toward predicting dengue risk.
- The work has four steps.
- One, a stochastic temperature model for Dhaka.
- Two, a MINN for the temperature model.
- Three, a stochastic mosquito model, without dengue.
- Four, the two models combined to predict the mosquito population.
- Step one is already fitted to Dhaka data, and I will show it later as my preliminary result.

# 3. Outline (0:30)

- I will follow the sections of the proposal in this order.

# 4. Dengue is a global problem (2:30)

- [CLICK] About half of the world's population is at risk of dengue.
- There are an estimated 100 to 400 million infections every year.
- [CLICK] This chart shows dengue cases reported to the WHO. On the x axis is the year, 2000 and 2024. On the y axis is the number of reported cases.
- In 2000 there were about half a million reported cases. In 2024 there were 14.6 million. That is about 29 times as many.
- Part of this rise comes from better reporting, but the burden is clearly growing.
- In 2024, more than 12,000 dengue deaths were reported, and dengue is found in more than 100 countries.

# 5. How dengue spreads (2:30)

- [CLICK] Dengue is spread by the female *Aedes aegypti* mosquito.
- [CLICK] The mosquito bites an infected person and takes in the virus.
- [CLICK] The virus grows inside the mosquito for 8 to 12 days at 25 to 28 °C. This time changes with temperature and with daily temperature swings.
- [CLICK] Then the mosquito bites a healthy person, who becomes infected.
- [CLICK] The newly infected person starts the cycle again.
- So the mosquito is the link in the chain. If we understand the mosquito, we understand a big part of dengue.

# 6. Temperature drives the mosquito (3:00)

- The mosquito has four stages: egg, larva, pupa and adult. The first three live in water, so we call them the aquatic stages.
- Every stage depends on temperature.
- [CLICK] Development is fastest near 33 °C.
- [CLICK] Aquatic survival is best near 17 °C.
- [CLICK] Adult survival is best near 24 °C, and egg laying rises with warmth and levels off above 30 °C.
- [CLICK] So no single temperature is best for every stage. Models predict that dengue spreads between 18 and 34 °C, fastest between 26 and 29 °C.

# 7. Dengue in Dhaka, 2022–2024 (3:00)

- Now let me bring this to Dhaka. First, how to read the picture.
- On the right is the map of Dhaka city. Each dot is about 10 dengue hospital admissions in that week. The dots are placed at random, because the data give one total for the city.
- The colour of the city, and the white marker on the colour bar, show that day's mean temperature, blue when cool and amber when hot.
- At the bottom left are two strips. The upper strip shows the daily mean temperature. The lower strip shows hospital admissions per week. On both, the x axis is time, from 2022 to 2024.
- [CLICK] Now the film plays.
- (Let it run. Point out each year's wave. The largest week was 8,059 admissions, in late July 2023.)
- In three years there were about 188,000 dengue hospital admissions in Dhaka.
- After the film ends, the next click goes to the next slide.

# 8. Temperature in Dhaka, 2022–2024 (2:30)

- These are the same daily temperatures that coloured the map. On the x axis is the year, on the y axis the daily mean temperature in °C.
- [CLICK] The red line is the smooth seasonal pattern: warm in summer, cool in winter.
- [CLICK] But the real days jump around it. On 22 January 2024, it was 14.1 °C, 8.7 °C below the pattern.
- [CLICK] So temperature follows a seasonal pattern, with random swings that can last for days. A model of Dhaka temperature has to capture both.

# 9. Problem statement and proposed solution (3:00)

- [CLICK] What is missing? Mosquito models use a constant or a smooth temperature curve. And statistical dengue studies in Dhaka link weather to cases, but leave out the mosquito life cycle.
- [CLICK] Why does it matter? Mosquito numbers depend on daily temperature, and we found no study that measures what this random variation does to the mosquito population in Dhaka.
- [CLICK] So this is my problem statement. Mosquito models treat temperature as a constant or a smooth curve, but Dhaka's real temperature varies at random, across seasons and from day to day. My research question is: how does random variation in temperature, across seasons and from day to day, change the mosquito population in Dhaka?
- [CLICK] My proposed solution: I will create a stochastic temperature model for Dhaka, with a MINN that learns it, and use it to drive a stochastic mosquito model.
- [CLICK] [CLICK] [CLICK] The temperature model drives the mosquito model, and the output is the predicted mosquito population, its mean and spread, compared with a smooth temperature curve.

# 10. Objectives (2:30)

- [CLICK] My general objective is to show, with models, how random variation in temperature, across seasons and from day to day, changes the predicted mosquito population in Dhaka.
- The specific objectives are the four steps.
- [CLICK] One, create a stochastic temperature model for Dhaka, fitted to daily data from 2022 to 2024.
- [CLICK] Two, build a MINN that learns the temperature model from its equations and the data.
- [CLICK] Three, build a stochastic mosquito model for aquatic and adult female mosquitoes, with temperature-dependent rates.
- [CLICK] Four, combine the two models to predict the mosquito population and show how much the randomness changes it.
- [CLICK] If time allows, I will extend this to dengue and compare with Dhaka's hospital admissions.

# 11. Justification (3:00)

- You may ask: why not just use a smooth temperature curve?
- [CLICK] Because mosquito rates follow curves, not straight lines.
- This is the development rate from the mosquito model. On the x axis is temperature, on the y axis the development rate per day.
- [CLICK] The black dot is the rate at Dhaka's average temperature, 27.1 °C.
- [CLICK] Now suppose the temperature is half the time 20 °C and half the time 34 °C. The average is the same, but the average rate is the red dot, which is lower.
- [CLICK] They are not the same. Lab studies show the same effect: daily swings change mosquito survival and development, even when the mean temperature is the same.
- [CLICK] So a smooth temperature curve can give a biased mosquito population. Keeping the randomness will show how large this bias is, and the range of likely mosquito numbers.

# 12. Importance (2:00)

- [CLICK] In 2023, 321,179 people in Bangladesh were hospitalized with dengue, and 1,705 died.
- [CLICK] For public health, predicted mosquito numbers, with their range, could help plan mosquito control before cases rise.
- [CLICK] It is a new link: a random temperature model will drive a mosquito model.
- [CLICK] For methods, the MINN links equation-based models with neural networks.
- [CLICK] And the framework needs only daily temperature data, so it could be adapted to other cities.
- [CLICK] It is the first step toward predicting dengue risk in Dhaka.

# 13. Problem background (3:00)

- My work builds on three parts. For each, I will show the paper, its drawback, and how I overcome it.
- [CLICK] First, the mosquito model of Vaidya and Wang, with temperature-dependent rates for each life stage.
- [CLICK] Its drawback is that temperature is a smooth curve and the model has no randomness. I will add random temperature and random events.
- [CLICK] Second, random temperature models from finance and weather studies, where daily temperature is a seasonal pattern plus a random part pulled back to it.
- [CLICK] They were never fitted to Dhaka or linked to mosquitoes. I fit one to Dhaka's daily data.
- [CLICK] Third, the MINN of our research group, a network trained with the model equations and the data.
- [CLICK] It has not yet been used for a random temperature model. I will build a MINN for it.
- [CLICK] This work will combine the three parts and address each drawback.

# 14. Data (1:30)

- [CLICK] My temperature data are the daily mean, maximum and minimum temperature for Dhaka, from 2022 to 2024, 1,096 days with no missing days. These are used in steps 1 to 4.
- [CLICK] The dengue data are daily hospital admissions in Dhaka from the DGHS press releases, with 8 days missing. These are used only for the dengue extension, if time allows.
- [CLICK] There are no mosquito counts for Dhaka.

# 15. Preliminary result: the temperature model (2:30)

- Of the four steps, step one is already fitted. Here it is.
- [CLICK] Temperature on day t is the average, 27.11 °C, plus a seasonal part, plus a day–night part.
- [CLICK] The seasonal part is a sine wave whose size drifts at random but is pulled back to its average. In the equation, the first part pulls it back to the seasonal wave, the second part moves it with the season, and the last part adds the random kicks. It comes from the product rule on A equals epsilon m times sine theta m.
- [CLICK] The day–night part follows the same idea for the daily cycle.
- [CLICK] Theta m makes one cycle a year, and theta d one cycle a day, with the peak at 3 PM.

# 16. Preliminary result: fitting the model (2:00)

- [CLICK] The average is the mean of all daily temperatures.
- [CLICK] The seasonal wave is a one-year sine wave fitted to each year.
- [CLICK] The pull-back and the random kicks come from a regression on the day-to-day changes. Days near early April and early October are left out, because there the equation divides by almost zero.
- [CLICK] For the day–night part, each day's size is half the gap between the day's maximum and minimum. The 3 PM peak is assumed, because there is no hourly data.
- [CLICK] These are the fitted values.

# 17. Preliminary result: three model runs (1:30)

- The black line is the real temperature in Dhaka.
- [CLICK] [CLICK] [CLICK] Each red line is one run of the fitted model.
- [CLICK] Each run has the same seasons but different day-to-day swings. The band on the next slide is built from 200 such runs.

# 18. Preliminary result: checking the model (2:00)

- On the x axis is the date, on the y axis the daily mean temperature.
- The grey band is the model's 95% band, from 200 runs. The black line is the real temperature.
- 93.2% of the real days fall inside the band, averaged over 20 random seeds. This is close to the expected 95%.
- The band is widest near early April and early October, which I will look at in the next steps.

# 19. Software methodology (3:00)

(This slide has 7 clicks.)

- Everything is written in Python and can be rerun from the raw data, on my laptop with 32 GB of RAM and an RTX 5080 laptop GPU.
- [CLICK] For the data, I use pandas to read, clean and summarise it, and Matplotlib to visualise it.
- [CLICK] For step one, NumPy to fit the model and simulate many random paths.
- [CLICK] For step two, PyTorch to build and train the network, and SciPy to test its predictions.
- [CLICK] For steps three and four, NumPy to simulate and combine the models.
- [CLICK] For the results, Matplotlib for the figures, and Jupyter and Colab to run each step.
- [CLICK] Git records every change, and GitHub hosts the project.

# 20. Feasibility (3:00)

(This slide has 8 clicks.)

- [CLICK] Resources: my laptop and free, open-source Python tools.
- [CLICK] Time: one semester, Spring 2027, with a week-by-week plan.
- [CLICK] Data: daily Dhaka temperature and dengue counts, and published studies for the model parameters.
- [CLICK] Ethics: only public, aggregated data, with no personal or patient information.
- [CLICK] Research environment: guidance from my advisor and support from San Diego State University.
- [CLICK] Practical impact: groundwork for dengue risk prediction in Dhaka.
- [CLICK] There are two risks. There are no mosquito counts for Dhaka, so I will compare predicted peaks with Dhaka mosquito surveys and dengue data. And time is limited, so I will finish steps one to four first, and dengue only if time allows.

# 21. Time budget (2:00)

(This slide has 7 clicks.)

- On the x axis are the months from August 2026 to May 2027.
- [CLICK] In Fall 2026 I completed topic finding, the background and literature review, and the temperature model.
- [CLICK] In Spring 2027, at 9 hours a week, I will do the MINN in 4 weeks, prepare for the SDSU Student Symposium in 2 weeks, the mosquito model in 3 weeks, the combined models in 3 weeks, and the report and presentation in 2 weeks.
- [CLICK] That is 14 weeks and 126 hours. Each task starts when the one before it is finished. Dengue comes only if time allows.

# 22–23. References (1:45)

(The methods slide has 7 clicks, one per paper and one to show all.)

- These are the sources I used for the background, and the papers my methods are built on.

# 24. Thank you (0:30)

- Thank you to the committee and to my advisor, Prof. Vaidya.
- I would be glad to answer your questions and hear your feedback.

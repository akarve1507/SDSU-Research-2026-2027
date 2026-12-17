---
title: "Speaking script"
subtitle: "Data-Driven Stochastic Mosquito Dynamic Model for Predicting Dengue Risk"
author: "Anusha A. Karve · COMP 797 project proposal"
date: "17 December 2026 · about 45 minutes · final deck, 24 slides"
---

**[CLICK]** means one click, one arrow key or one scroll step. The time after each heading is a guide. Lines in *italics* are for questions only; do not read them out.

# 1. Title (0:45)

Good morning, Professor Vaidya, Professor Bailey and Professor Katira. Thank you for serving on my committee and for your time this morning. My name is Anusha Karve, and today I will present my COMP 797 project proposal, which I am carrying out under the supervision of Professor Vaidya.

The title of the project is *Data-Driven Stochastic Mosquito Dynamic Model for Predicting Dengue Risk*. In short, I want to understand what the day-to-day randomness of temperature does to the mosquito population of a city, and through it, to the risk of dengue.

# 2. Outline (0:45)

This is how the talk is organized. I will start with the problem: why dengue, why Dhaka and why temperature. Then I will state the problem formally, along with the research question and the objectives, and explain why the work is worth doing. After that I will go through the background, the data and my preliminary results, and I will finish with the software, the feasibility of the plan and the timeline.

# 3. Dengue is a global problem (2:30)

Let me begin with the size of the problem. **[CLICK]** About half of the world's population today lives at risk of dengue, and there are an estimated one hundred to four hundred million infections every year.

**[CLICK]** This chart shows the number of dengue cases reported to the World Health Organization. In the year 2000 there were about half a million reported cases. In 2024 there were 14.6 million, roughly twenty-nine times as many. Part of that increase reflects better reporting, of course. But even allowing for that, the trend is clear. In 2024 more than twelve thousand dengue deaths were reported, and the disease is now found in more than one hundred countries.

So dengue is not a regional curiosity. It is a large and growing public-health problem. The question I want to ask in this project is one small but important part of that: how does the weather, and in particular the randomness of the weather, shape the mosquito population?

# 4. How dengue spreads (2:30)

To answer that, we need to look at how the virus moves between people, because it never moves directly. **[CLICK]** It needs a carrier, the female *Aedes aegypti* mosquito.

**[CLICK]** The cycle starts when a female mosquito bites a person who is already infected and takes in the virus. **[CLICK]** The virus then grows inside the mosquito. At 25 to 28 degrees Celsius this takes about eight to twelve days, and that period changes with temperature and even with the daily swings in temperature. **[CLICK]** Once that period is over, the mosquito bites a healthy person, and that person becomes infected. **[CLICK]** The newly infected person can then pass the virus to the next mosquito, and the cycle begins again.

Notice that temperature already appears twice in this cycle: it decides how many mosquitoes there are, and it decides how quickly the virus becomes ready inside each mosquito. The point I want you to take from this slide is that the mosquito is the link in the chain. If we can describe the mosquito population well, we have described a large part of the dengue problem.

# 5. Temperature drives the mosquito (2:45)

And the mosquito, in turn, is governed by temperature. Its life cycle has four stages: egg, larva, pupa and adult. The first three live in water, so we call them the aquatic stages. Every one of these stages responds to temperature, but not in the same way.

**[CLICK]** In the model of Vaidya and Wang, development from the aquatic stage to the adult is fastest at around 33 degrees. **[CLICK]** Aquatic survival, on the other hand, is best at around 17 degrees. **[CLICK]** Adults survive best at around 24 degrees, while egg laying increases with warmth and levels off above 30.

**[CLICK]** So there is no single temperature that is best for the whole life cycle. What is good for one stage is bad for another. A warm week may speed up development but shorten the life of the adults; a cool week may help the larvae survive but slow everything down. The net effect depends on the exact sequence of warm and cool days. That is why the size of the population that comes out of a given temperature history is very hard to predict without a model. Mordecai and colleagues found that dengue can spread between about 18 and 34 degrees, and spreads fastest between 26 and 29.

# 6. Dengue in Dhaka, 2022–2024 (3:30)

Now let me bring this to the city I study, Dhaka, the capital of Bangladesh. Before I play this, let me explain what you will see.

On the right is a map of Dhaka. Each red dot stands for about ten dengue hospital cases in that week. The dots are placed at random inside the city, because the data give one total for the whole of Dhaka, not a location for each case. The colour of the city, and the white marker on the colour bar, show the mean temperature of that day: blue when it is cool and amber when it is hot. Below the map, the upper strip shows the daily temperature over the three years, and the lower strip shows the hospital cases per week. The gray bars are weeks with a few days of missing data.

**[CLICK]** *(Let the film run; click again to pause if needed.)*

As the film runs, notice three things. First, each year has its own dengue wave, and the waves are not the same size or at the same time. The largest week was 22 to 28 July 2023, with 8,059 cases. In total, close to 188,000 dengue hospital cases were recorded in Dhaka over these three years.

Second, the temperature itself is never smooth. Even in the middle of summer there are cooler days and hotter days, and in winter there are sudden cold spells.

Third, and this is the key observation, the cases do not simply rise and fall with temperature. There is no direct, straight-line relationship between the two. Temperature acts through the mosquito life cycle, with its delays and its randomness, and that is exactly why we need a nonlinear, stochastic mosquito model rather than a simple correlation.

*If asked about the map: it shows the 41 thanas of Dhaka; the boundaries come from geoBoundaries.*

# 7. Temperature in Dhaka (1:45)

Here are the same temperatures that coloured the map, all 1,096 days, as the gray line. The horizontal axis is time, from January 2022 to December 2024, and the vertical axis is the daily mean temperature in degrees Celsius. You can see the clear seasonal rhythm: cool winters around January and a long warm season through the middle of the year. **[CLICK]** The red line is the smooth seasonal pattern that best fits these data. It captures the warm and cool seasons well.

But look at how far the real temperature moves away from it. **[CLICK]** The largest gap was on 22 January 2024, when the daily mean was 14.1 degrees, 8.7 degrees below the seasonal pattern.

**[CLICK]** So Dhaka's temperature is a seasonal pattern plus random swings, and those swings can last for several days. A model of the temperature has to capture both parts, not only the smooth one. If we used only the red curve, we would be telling the mosquito model that every January is the same as every other January, and every day is the same as the day before. Real mosquitoes never live in such a world.

*If asked: in January the smooth pattern sits about 3 °C above the data on average, so part of this gap is the pattern missing the winter low.*

# 8. Problem statement and proposed solution (3:30)

This brings me to the problem. **[CLICK]** Mechanistic models of the mosquito population, such as those of Mordecai and colleagues and of Vaidya and Wang, describe temperature as a constant or as a smooth periodic curve. Statistical studies of dengue in Dhaka, on the other hand, link weather to case counts, but they leave out the mosquito life cycle. **[CLICK]** And as we just saw, the mosquito depends on the temperature of individual days. I found no study that measures what this random variation does to the mosquito population of Dhaka.

**[CLICK]** So the problem statement is this: mosquito population models treat temperature as a constant or a smooth periodic curve, but Dhaka's real temperature varies at random, across seasons and from day to day. And my research question is: *how does random variation in temperature, across seasons and from day to day, change the mosquito population in Dhaka?*

**[CLICK]** To answer it, I propose the following framework. **[CLICK]** First, a stochastic temperature model for Dhaka, which carries both the seasonal and the day-to-day randomness. **[CLICK]** This temperature will drive a stochastic mosquito model. Because every mosquito rate already depends on temperature, the randomness of temperature will enter the mosquito model directly, and each life event, such as egg laying or death, will add randomness of its own. **[CLICK]** Third, a Math-model Informed Neural Network, or MINN, which will learn these models, so that for a given weather input it can give the mosquito population quickly. **[CLICK]** The output is the predicted mosquito population, with its mean and its spread. **[CLICK]** And from that, the dengue risk, which we take to be proportional to the number of mosquitoes. A full dengue transmission model is something I would add only if time allows.

Let me say a word about why the framework has this shape. The temperature model is needed because the mosquito has to be driven by realistic weather, not by an average. The mosquito model is needed because temperature acts on dengue only through the mosquito, and in a nonlinear way. And the neural network is needed because a stochastic model has to be run many times to give a mean and a spread; once trained, the MINN can give that mean and spread quickly, while staying consistent with the equations it was trained on. Finally, comparing everything with the same model under a smooth temperature curve is what turns this into an answer to the research question, because the only difference between the two is the randomness.

# 9. Objectives (2:30)

**[CLICK]** The general objective follows directly from the research question: to show how random variation in temperature, across seasons and from day to day, changes the predicted mosquito population and dengue risk in Dhaka.

Notice that the general objective is phrased in terms of the mosquito population and the dengue risk, not just the temperature. The temperature model is a means to an end.

I have broken this into four specific objectives, and each one is a piece of work that can be finished and checked on its own. **[CLICK]** The first is the temperature model, fitted to the daily data from 2022 to 2024. This one is already done, and it is my preliminary result. **[CLICK]** The second is the MINN, a neural network that will learn the temperature and mosquito models. Because these models are random, every simulation gives a different path, so there is no single path for the network to copy. Instead, the network will learn the mean and the variance of the model, its average behaviour and its spread. This is called moment matching, and it follows the SPINODE approach of O'Leary, Paulson and Mesbah. The network will first learn the temperature model, and then the temperature-driven mosquito model. **[CLICK]** The third is the stochastic mosquito model itself, for aquatic and adult female mosquitoes, driven by the random temperature and by random life events. **[CLICK]** And the fourth is the final result: the predicted mosquito population and dengue risk, and a measure of how much the temperature randomness changes them, by comparing against the same model with a smooth temperature curve.

**[CLICK]** If these four are finished in time, I would extend the work to a full dengue model and compare it with the hospital cases in Dhaka.

# 10. Justification (2:45)

A natural question at this point is: **why not just use a smooth temperature curve?** If the average is right, why does the randomness matter?

**[CLICK]** The answer is that mosquito rates follow curves, not straight lines. This graph shows the development rate from the aquatic stage to the adult, from the model of Vaidya and Wang. Temperature is on the horizontal axis, and the rate, per day, on the vertical axis. The curve rises, peaks in the low thirties, and then falls quickly as it approaches the upper limit the mosquito can tolerate.

**[CLICK]** At Dhaka's average temperature, 27.1 degrees, the rate is 0.124 per day. That is what a smooth model uses. **[CLICK]** Now suppose the temperature is not constant, but spends half the time at about 20 degrees and half the time at about 34, so the average is the same. Then the average rate is 0.108 per day, about thirteen percent lower. This is only an illustration, not a Dhaka result, but it shows the mechanism.

**[CLICK]** So the rate at the average temperature and the average of the rate are not the same. Laboratory studies by Lambrechts and by Carrington show the same effect in real mosquitoes. **[CLICK]** Mathematically, this is Jensen's inequality: for a curved function, the average of the function is, in general, not the function of the average. And this applies to every nonlinear rate in the mosquito model, not only to development. This means that a model with only a smooth temperature curve can give a biased mosquito population, and keeping the randomness will tell us how large that bias actually is.

*If asked: with a typical day–night swing of about ±3.9 °C the gap is smaller but still there (0.1195 vs 0.1238 per day).*

# 11. Importance (2:00)

Why does this matter? **[CLICK]** Bangladesh had its worst dengue year on record in 2023, with 321,179 reported cases and 1,705 deaths.

**[CLICK]** From a public-health point of view, a predicted mosquito population that comes with its range of uncertainty could help the city plan mosquito control before the cases rise. **[CLICK]** Scientifically, the work makes a new link. In my literature search I did not find a study in which a random temperature model drives a mosquito model. **[CLICK]** Methodologically, the MINN connects equation-based models with neural networks, and it will give fast predictions that stay consistent with the mathematics. **[CLICK]** And the approach is transferable: it needs only daily temperature data, so another city would need only its own temperature fit.

**[CLICK]** Taken together, this is a first step toward predicting dengue risk in Dhaka. It is not yet an early-warning system, but it builds the scientific basis that such a system would need.

# 12. Problem background (2:30)

Before going to my own work, let me place it in the literature. My plan builds on three bodies of earlier work. For each one I will give the starting point, its main drawback, and how this project addresses it.

**[CLICK]** The mosquito model comes from Vaidya and Wang, who give a temperature-dependent rate for each life stage of *Aedes aegypti*. **[CLICK]** Its drawback is that temperature is a smooth seasonal and day–night curve, and the model has no randomness. I will drive it with a random temperature model and add a random term for each life event, following Allen.

**[CLICK]** For the temperature, Alaton and colleagues, and Benth and Šaltytė-Benth, describe daily temperature as a seasonal pattern plus a random part that is pulled back toward it. **[CLICK]** These models were developed for finance and weather derivatives, and they have never been fitted to Dhaka or linked to mosquitoes. I have fitted such a model to Dhaka's daily data, and I will use it to drive the mosquito model.

**[CLICK]** And for the neural network, Lenz, Gan, Wang and Vaidya developed the MINN, a network trained with the model equations and the data. **[CLICK]** It has not yet been used for random temperature or mosquito models. I will train it by moment matching, following the SPINODE approach of O'Leary and colleagues.

**[CLICK]** So this work addresses each of these drawbacks within one temperature-driven mosquito model.

# 13. Data (1:30)

The data cover the same three years you saw in the film, 1 January 2022 to 31 December 2024, which is 1,096 days. **[CLICK]** The temperature data are the daily mean, maximum and minimum temperatures for Dhaka from historical weather records, with no missing days. These are used in all four steps. **[CLICK]** The dengue data are the daily hospital cases in Dhaka from the press releases of the Directorate General of Health Services. Eight days have no value. These are hospital cases, so they do not include every infection, but they do capture the timing and the size of the waves well. They will be used to check the predicted dengue risk, and later, if time allows, a full dengue model.

**[CLICK]** One limitation I want to state clearly: there are no mosquito counts for Dhaka. So the mosquito model will be checked against the same model with a smooth temperature, and its predicted peaks compared with published mosquito surveys and with the dengue data.

# 14. Preliminary result: the temperature model (3:00)

Now to my preliminary work. Of the four steps, the first is already fitted and checked; the strip at the top shows where we are.

**[CLICK]** The temperature is written as three parts: an average, T sub m; a seasonal part, A; and a day–night part, B. **[CLICK]** The seasonal part is a sine wave whose size is not fixed. It drifts, and it is pulled back toward its average of 4.54 degrees at a rate r sub m, while the term sigma sub m d W sub m adds the random day-to-day kicks. The last term in the drift simply moves the wave along with the season. Put simply, on any given day the temperature is pulled toward where the seasonal wave says it should be, but random kicks keep pushing it away, and the balance between that pull and those kicks determines how much the temperature wanders. **[CLICK]** The day–night part works the same way: its size is pulled back toward 3.86 degrees, with its own random kicks.

**[CLICK]** Where does this form come from? If we write A as epsilon m times sine theta m, let epsilon m revert to its average, apply the product rule and substitute epsilon m equals A over sine theta m, we obtain exactly this equation once the random term is added. So the model stays in the sine–cosine form of Vaidya and Wang, but its amplitude is now random.

This equation has two useful properties. First, it is linear in A, so it can be solved exactly, and the solution shows that, after a short start-up period, the average of the random model follows the smooth seasonal curve, apart from short periods around early April and early October. That matters for the comparison I want to make later: any difference between the smooth and the random version will come from the randomness itself, not from a different average climate. Second, near early April and early October, where the sine passes through zero, the equation has a division by a very small number. I will come back to this when we look at the results.

*If asked why 3 PM: there are no hourly data, so the day–night peak is assumed.*

# 15. Preliminary result: fitting the model to Dhaka (1:30)

All of these values were estimated from the Dhaka data. **[CLICK]** The average, T sub m, is simply the mean of the daily temperatures, 27.11 degrees. **[CLICK]** For the seasonal wave, I fitted a one-year sine wave to each year. The three sizes were 4.31, 4.26 and 5.06 degrees, with an average of 4.54. **[CLICK]** The pull-back rate and the noise come from a regression on the day-to-day changes, which gives r sub m equal to 0.111 per day and sigma sub m equal to 1.04. Days very close to early April and early October were left out, because there the equation divides by a number close to zero. **[CLICK]** For the day–night part, each day's size is half of the difference between its maximum and minimum, with an average of 3.86 degrees. **[CLICK]** The fitted values are summarized here. One way to read the two key numbers: a pull-back rate of 0.111 per day means that the size of the seasonal wave returns to its average on a time scale of about nine days, one over 0.111, so a warm or cold spell can last a week or more, which is what we saw in the data. And the noise of 1.04 sets how strong the day-to-day kicks are.

# 16. Preliminary result: three model runs (1:30)

What does the fitted model actually produce? On this graph, time runs along the horizontal axis and the daily mean temperature is on the vertical axis. The black line is the real temperature. **[CLICK]** Here is one run of the model. **[CLICK]** Here is a second, **[CLICK]** and a third.

Each run is one possible weather history for Dhaka. They were produced with the Euler–Maruyama method, which is the standard way to simulate a stochastic differential equation: at each step we move the temperature by the drift and add a small random kick, one day at a time. All three have the same seasons as the real data, but each has its own day-to-day swings, just as a real year would. **[CLICK]** On the next slide, I build a band from two hundred such runs.

# 17. Preliminary result: checking the model (2:00)

Instead of looking at runs one by one, we can look at all two hundred at once. For each day, I took the middle ninety-five percent of the two hundred runs, cutting off the lowest two and a half percent and the highest two and a half percent. That gives the gray band, the model's ninety-five percent band, and the black line is again the real temperature.

If the model is right, about ninety-five percent of the real days should fall inside this band. In fact, 93.2 percent do, averaged over twenty repetitions with different random numbers. That is close to the target, which tells us the size of the randomness in the model is about right. If the noise were too small, the band would be too narrow and many real days would fall outside. If it were too large, almost every day would fall inside, but the band would be uselessly wide.

I want to be careful about what this check does and does not show. It does not mean the model predicts the exact temperature of a given day; no stochastic model does that. It means the model predicts the range of likely temperatures correctly. That is exactly what we need, because the mosquito model will be run over many such temperature histories.

I should also point out a limitation. The band is wide, and it narrows and then widens around early April and early October. That is where the sine of theta m passes through zero, and it is a property of the equation itself.

# 18. Preliminary result: model versus observed (2:00)

Finally, here is the complete model, including the day–night part computed every hour, compared with what was actually observed. The gray band is the real daily range, from each day's minimum to its maximum, and the red band is one run of the model.

In the written proposal I also show a stricter test, in which the model is fitted only to 2022 and 2023 and then asked to predict the band for 2024, a year it has never seen. 87.8 percent of the 2024 days fall inside that band, and about half of the misses come from an unusually cold spell in January 2024.

On this slide, the model follows both the seasons and the size of the daily range. The numbers underneath make this precise. Averaged over the 1,096 days and two hundred runs, the model gives a daily mean of 27.09 degrees against 27.11 observed, a daily maximum of 31.01 against 31.28, a daily minimum of 23.15 against 23.56, and a day–night size of 3.93 against 3.86. So all four agree to within half a degree. So the model reproduces not only the average temperature, but also how hot the days get and how cool the nights get, which matters for the mosquito, because it lives through every hour of the day, not through the daily average. This is the temperature model that will drive the mosquito model in the next steps.

# 19. Software methodology (1:30)

All of the work is done in Python, and every result can be regenerated from the raw data. **[CLICK]** The data are read and cleaned with pandas. **[CLICK]** The temperature model is fitted and simulated with NumPy. **[CLICK]** The MINN will be built and trained in PyTorch, and tested with SciPy. **[CLICK]** The mosquito model will be simulated in NumPy, **[CLICK]** as will the final predictions of the mosquito population and the dengue risk. **[CLICK]** The figures are made with Matplotlib, and each step runs in Jupyter or Google Colab. **[CLICK]** Every change is tracked with Git and stored on GitHub. The computations run on my laptop, which has 32 gigabytes of memory and an RTX 5080 GPU.

The code itself is organized so that the work stays reproducible. Each step has its own folder with its code, its inputs, its outputs and its checks. All settings sit in one configuration file, and when anything changes, a single script reruns that step and every later step that depends on it. This means that if a data value or a setting is corrected, every figure and every number in the project is updated consistently.

# 20. Feasibility (1:30)

Is the plan feasible? I believe it is, for several reasons. **[CLICK]** The resources are in place: a laptop that is powerful enough for both the simulations and the neural-network training, and free, open-source tools. **[CLICK]** The remaining work fits into one semester, Spring 2027, with the week-by-week plan on the next slide. **[CLICK]** The data are already collected, and the model parameters come from published studies. **[CLICK]** Only public, aggregated data are used, so there are no ethical concerns about personal information. **[CLICK]** And I have regular guidance from my advisor, Professor Vaidya, and the support of San Diego State University. **[CLICK]** In terms of practical impact, the work will lay the groundwork for dengue risk prediction in Dhaka.

**[CLICK]** The main risk is that there are no mosquito counts for Dhaka. To handle it, I will compare the predicted mosquito peaks with published mosquito surveys of Dhaka, such as the larval indices studied by Islam and colleagues, and with the timing of the dengue cases. Because the dengue risk is taken as proportional to the mosquito population, the timing of the predicted peaks can be compared with the timing of the case waves, as an approximate check.

# 21. Time budget (1:30)

Here is the timeline. **[CLICK]** In Fall 2026 I completed the topic search, the background and literature review, and the temperature model. **[CLICK]** In Spring 2027 the tasks follow one after another at nine hours a week: first the MINN for the temperature model, four weeks; **[CLICK]** then preparation for the SDSU Student Symposium, two weeks; **[CLICK]** then the mosquito model, three weeks; **[CLICK]** then the final results, the predicted mosquito population and dengue risk, three weeks; **[CLICK]** and finally the paper, the report and the presentation, two weeks. **[CLICK]** That is fourteen weeks, or 126 hours, in the spring. The order matters: the MINN is developed first on the temperature model, where the exact mean and variance are known, so that the method can be tested before it is applied to the mosquito model, which has no exact solution. We also plan to publish this work as a paper. The full dengue model is included only if time allows. Each stage ends with a written description and a review with my advisor before the next one begins.

# 22. References: background (0:30)

These are the sources behind the introduction and the problem statement: the World Health Organization for the global numbers, Vasilakis on the origin of dengue, Lambrechts and Carrington on temperature fluctuations, Mordecai on the temperature range for transmission, and Sharmin and Islam for the statistical studies in Dhaka.

# 23. References: methods (0:30)

And these are the papers the four steps are built on, **[CLICK]** from the mosquito model of Vaidya and Wang, **[CLICK]** through the stochastic temperature models of Alaton **[CLICK]** and of Benth, **[CLICK]** and Allen's work on stochastic models, **[CLICK]** to the MINN of Lenz and colleagues **[CLICK]** and the moment-matching approach of O'Leary and colleagues. **[CLICK]**

# 24. Thank you (0:30)

To summarize: the temperature of Dhaka is random, both across seasons and from day to day; mosquito rates respond to temperature in a strongly nonlinear way; and so a smooth temperature curve can give a biased picture of the mosquito population. I have built and validated a stochastic temperature model for Dhaka, and in the coming semester I will use it to drive a stochastic mosquito model, train a MINN on these models, and measure how much the randomness changes the predicted mosquito population and dengue risk.

That concludes my presentation. Thank you, Professor Bailey and Professor Katira, for your time and attention, and thank you, Professor Vaidya, for your guidance throughout this work. I would be glad to answer the committee's questions, and I welcome your feedback on the plan.

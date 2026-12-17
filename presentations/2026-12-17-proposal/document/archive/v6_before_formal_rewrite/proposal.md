---
title: "Data-Driven Stochastic Mosquito Dynamic Model for Predicting Dengue Risk"
date: "17 December 2026"
toc: true
toc-depth: 2
---

\newpage\pagenumbering{arabic}

# Abstract {-}

Dengue is spread mainly by *Aedes aegypti* mosquitoes, whose development and survival depend strongly on temperature. Temperature in Dhaka, Bangladesh, varies at random across seasons and from day to day, yet mosquito population models usually drive the mosquito life cycle with a constant or a smooth seasonal temperature curve. We propose a Math-model Informed Neural Network (MINN) framework for data-driven stochastic modeling of temperature and mosquito dynamics in Dhaka, as a step toward predicting dengue risk. The framework has four steps. The first is a stochastic temperature model for Dhaka. The second is a MINN that learns the stochastic models by matching their mean and variance (moment matching). The third is a stochastic mosquito model for aquatic and adult female mosquitoes, whose rates follow the random temperature and whose life events add randomness of their own. The fourth predicts the mosquito population and the dengue risk, taken as proportional to the mosquito population, and shows how much random variation in temperature changes them. As preliminary work, the temperature model was fitted to the daily temperature of Dhaka from 1 January 2022 to 31 December 2024. The real daily mean temperature fell inside the model's 95% band on 93.2% of the days, and a model fitted on 2022 and 2023 alone covered 87.8% of the days of 2024. If time allows, the framework will be extended to a full dengue model.

# Introduction

Dengue is a viral disease spread mainly by *Aedes aegypti* mosquitoes (Mordecai et al., 2017). About half of the world's population is at risk of dengue, and an estimated 100–400 million infections happen each year. The cases reported to the World Health Organization rose from 505,430 in 2000 to 14.6 million in 2024, about 29 times as many, although part of this rise comes from better reporting. More than 12,000 dengue deaths were reported in 2024, and dengue is found in more than 100 countries (World Health Organization [WHO], 2025). The virus first spread in forests, between monkeys and forest mosquitoes, and later moved to people and took hold in cities (Vasilakis et al., 2011). A female mosquito takes in the virus when it bites an infected person. The virus grows inside the mosquito for 8–12 days at 25–28 °C (WHO, 2025), a time that changes with temperature and with daily temperature swings (Lambrechts et al., 2011; Carrington et al., 2013), and the mosquito then infects the healthy people it bites.

Across Bangladesh, dengue was reported every year from 2000 to 2022, with a rising trend (Hasan et al., 2024). In 2023 the country had its largest outbreak so far, with 321,179 reported cases and 1,705 deaths (Hasan et al., 2025). For Dhaka, the capital, the daily dengue press releases of the Directorate General of Health Services (DGHS) add up to 188,187 dengue hospital cases from 2022 to 2024, with the largest wave in 2023 and a peak of 8,059 cases in one 7-day period (22–28 July 2023).

Temperature sets the pace of the mosquito life cycle. It changes how many eggs a female lays, how fast eggs and larvae develop into adults, how long mosquitoes survive and how often they bite (Mordecai et al., 2017; Vaidya and Wang, 2022). In the rate formulas of the Vaidya and Wang (2022) model, development is fastest near 33 °C, aquatic survival is best near 17 °C, adult survival is best near 24 °C, and egg laying rises with warmth and levels off above 30 °C, so no single temperature is best for every stage. The temperature of Dhaka follows the seasons, but it also changes at random from one season to the next and from one day to the next. In 2022–2024 the daily mean temperature ranged from 14.1 °C (January 2024) to 33.8 °C (April 2024). An adult mosquito lives only a few weeks at Dhaka temperatures, so it meets the temperature of single days rather than a seasonal average. The dengue cases of Dhaka also do not rise and fall with temperature in a simple way. The link passes through the mosquito life cycle, with its delays and its randomness, so a nonlinear mosquito model is needed to study it.

# Problem statement and proposed solution

Mathematical models of the mosquito population describe temperature as a constant, a seasonal mean or a smooth periodic curve (Mordecai et al., 2017; Vaidya and Wang, 2022). The random part of real temperature, across seasons and from day to day, is left out. Statistical studies of dengue in Dhaka link weather to case counts, but they do not model the mosquito life cycle (Sharmin et al., 2015; Islam et al., 2021). We found no study that measures what this random variation in temperature does to the mosquito population of Dhaka.

**Problem statement.** Mosquito population models treat temperature as a constant or a smooth periodic curve, but the real temperature of Dhaka varies at random, across seasons and from day to day.

**Research question.** *How does random variation in temperature, across seasons and from day to day, change the mosquito population in Dhaka?*

**Proposed solution.** We will create a stochastic temperature model for Dhaka, fitted to its daily temperatures, that produces many possible temperature paths. This model will drive a stochastic mosquito model of aquatic and adult female mosquitoes. The mosquito rates already depend on temperature, so the randomness of temperature enters the mosquito model directly, and each mosquito life event (egg laying, development, death) adds randomness of its own. A Math-model Informed Neural Network (MINN) will learn these models by matching their mean and variance. The result will be the predicted mosquito population of Dhaka, with its mean and spread. The dengue risk will be taken as proportional to the predicted mosquito population, since more dengue-carrying mosquitoes mean a higher risk. Comparing these predictions with the same model under a smooth temperature curve will show the effect of the randomness. If time allows, a full dengue model will be added.

# Objectives (general and specific)

## General objective

To show how random variation in temperature, across seasons and from day to day, changes the predicted mosquito population and dengue risk in Dhaka.

## Specific objectives

1. *Temperature model.* Create a stochastic temperature model for Dhaka, fitted to daily data from 2022 to 2024. The model has a seasonal part in sin/cos form and random parts, and it is checked against the data.
2. *MINN.* Build a MINN that learns the temperature and mosquito models by moment matching. The network will first learn the temperature model and then the temperature-driven mosquito model.
3. *Mosquito model.* Build a stochastic mosquito model for aquatic and adult female mosquitoes, driven by the random temperature and by random life events, without dengue equations.
4. *Final results.* Predict the mosquito population and the dengue risk, and show how much the temperature randomness changes them, by comparison with a smooth temperature curve and by switching each source of randomness on and off.
5. *If time allows.* Build a full dengue model and compare it with the dengue hospital cases of Dhaka.

```{=latex}
\needspace{8\baselineskip}
```

# Justification and importance

## Justification

Why not simply use a smooth temperature curve? Because mosquito rates follow curves, not straight lines. For such a rate, the rate at the average temperature is not the same as the average rate when the temperature swings around that average. The development rate of aquatic mosquitoes into adults in the Vaidya and Wang (2022) model illustrates this:

$$
\theta(T)=\varepsilon_\theta+a_{0\theta}\,T\,(T-a_{1\theta})\sqrt{a_{2\theta}-T},
$$

with $a_{0\theta}=8.044\times10^{-5}$, $a_{1\theta}=11.386$, $a_{2\theta}=40.1461$ and $\varepsilon_\theta=10^{-6}$. At the mean temperature of Dhaka, 27.11 °C, the rate is $\theta=0.124$ per day. If the temperature were instead 20.11 °C for half the time and 34.11 °C for the other half, with the same mean, the rate would be 0.063 and 0.153 per day, and its average would be 0.108 per day, about 13% lower. In this example the swings lower the average rate. Laboratory studies agree. Daily temperature fluctuations change the survival, development and infection of *Aedes aegypti*, even when the mean temperature is the same (Lambrechts et al., 2011; Carrington et al., 2013). A model with only a smooth temperature curve can therefore give a biased mosquito population. A model that keeps the random variation will show how large this bias is, and how wide the range of likely mosquito numbers is.

## Importance

- *Burden of dengue.* In 2023, 321,179 people in Bangladesh were hospitalised with dengue and 1,705 died, the worst year on record (DGHS; Hasan et al., 2025).
- *Public health.* Predicted mosquito numbers and dengue risk, with their range, could help plan mosquito control in Dhaka before cases rise, and later support early warning.
- *A new link.* A random temperature model will drive a stochastic mosquito model. In my literature search I found no earlier work that makes this link.
- *Methods.* The MINN links equation-based models with neural networks. Trained by moment matching, it will give fast predictions of the mean and spread that stay consistent with the mathematics, which is useful when many random paths are needed.
- *Other cities.* The framework will need only daily temperature data, which are widely recorded, so it could be adapted to other cities. Each city would need its own temperature fit.

# Problem background

## What is known

Several statistical studies link climate and dengue in Bangladesh. Sharmin et al. (2015) found that the interaction of mean temperature and daily temperature fluctuation influences dengue incidence in Dhaka. Other studies related monthly temperature, rainfall and humidity to dengue cases (Islam et al., 2018; Rahman et al., 2020; Hasan et al., 2024), and one related climate to mosquito indices and then to cases (Islam et al., 2021). Laboratory and trait studies showed how temperature shapes mosquito biology. Transmission of dengue, Zika and chikungunya by *Aedes* mosquitoes is possible between about 18 and 34 °C and peaks at 26–29 °C (Mordecai et al., 2017), and daily temperature fluctuations change mosquito traits (Lambrechts et al., 2011; Carrington et al., 2013).

The statistical studies give associations but no mosquito mechanism, and the laboratory studies show the effect of fluctuations on single traits, not on the mosquito population of a city over years.

## Previous approaches and how this work overcomes them

The plan builds on three parts of earlier work.

- *Mosquito model.* Vaidya and Wang (2022) give temperature-dependent rates for each life stage of *Aedes aegypti* in a mosquito and dengue model. Other mechanistic models let temperature vary in space (Vaidya et al., 2019) or compare stage-structured models with temperature-dependent traits against mosquito abundance data (El Moustaid and Johnson, 2019). *Drawback.* Temperature enters as a smooth seasonal and day–night curve, and the model has no randomness. *How we overcome it.* We will drive the model with a random temperature model and add a random term for each life event, following Allen (2017).
- *Random temperature models.* Alaton et al. (2002) and Benth and Šaltytė-Benth (2005) model daily temperature as a seasonal pattern plus a random part that is pulled back to it. *Drawback.* These models were made for finance and weather studies. They have not been fitted to Dhaka or linked to mosquitoes. *How we overcome it.* We fit such a model to the daily data of Dhaka, in sin/cos form, and use it to drive the mosquito model.
- *Neural network (MINN).* Neural networks guided by equations, such as physics-informed neural networks, add the equations to the training loss (Raissi et al., 2019; Lu et al., 2021). Lenz et al. (2027) built the MINN, a network trained with the model equations and the data, for infectious disease models. *Drawback.* The MINN has not yet been used for random temperature or mosquito models, and the one equation-guided network for a mosquito model that I found was trained with smooth, deterministic inputs (Viet Cuong et al., 2024). For an equation with white noise, every run gives a different path, so a loss that forces the equation at every point has no single solution to match. *How we overcome it.* We will train the MINN by moment matching, as SPINODE learns stochastic equations through the mean and variance of their paths (O'Leary et al., 2022).

This work will address each drawback within one temperature-driven mosquito model.

## Data

Two data sources cover 1 January 2022 to 31 December 2024 (1,096 days).

- *Daily temperature.* Historical weather records for Dhaka give the daily mean, maximum and minimum temperature, with no missing days. These are used in steps 1–4.
- *Dengue hospital cases.* The DGHS Bangladesh press releases give the daily dengue hospital cases in Dhaka over the same days, with no value on 8 days (11 January 2023, 16 February 2023 and 18–23 July 2024). The cases are those reported by hospitals, not all infections. They will be used to check the predicted dengue risk and, if time allows, the full dengue model.

There are no mosquito counts for Dhaka, so the mosquito predictions will be checked by model comparisons and against the dengue data. The year 2024 is used as a test year. A model fitted on 2022 and 2023 is checked on 2024.

## Preliminary results: the stochastic temperature model

### The model

Time $t$ is in days, with $t=0$ on 1 January 2022. Extending the temperature profile of Vaidya and Wang (2022), the temperature is a mean $T_m$ plus a seasonal part $A(t)$ and a day–night part $B(t)$:

$$
T(t)=T_m+A(t)+B(t),\qquad A(t)=\varepsilon_m(t)\sin\theta_m(t),\qquad B(t)=\varepsilon_d(t)\sin\theta_d(t),
$$

with $\theta_m(t)=\frac{2\pi}{365}(t+\phi_m)$ and $\theta_d(t)=2\pi(t+\phi_d)$. The seasonal size $\varepsilon_m$ and the day–night size $\varepsilon_d$ are random and are pulled back to their averages $\bar\varepsilon_m$ and $\bar\varepsilon_d$. For the seasonal part this gives

$$
dA=\Big[r_m\bar\varepsilon_m\sin\theta_m-r_mA+\frac{2\pi}{365}\,A\,\frac{\cos\theta_m}{\sin\theta_m}\Big]dt+\sigma_m\,dW_m .
$$

The day–night part is simulated through its size,

$$
d\varepsilon_d=r_d(\bar\varepsilon_d-\varepsilon_d)\,dt+\sigma_d\,dW_d,\qquad B=\varepsilon_d\sin\theta_d ,
$$

where $W_m$ and $W_d$ are independent Wiener processes.

### Fitting the model to Dhaka

I estimated the values from the daily data. $T_m$ is the average daily mean temperature. For each year, I fitted a sine wave with a one-year period by least squares. $\bar\varepsilon_m$ is the average of the three yearly sizes (4.31, 4.26 and 5.06 °C), and $\phi_m$ is the timing of the wave fitted to all three years. I found $r_m$ and $\sigma_m$ by regression on the day-to-day changes (one-day steps), with $A_i=T_i-T_m$:

$$
Y_i=A_{i+1}-A_i-\frac{2\pi}{365}A_i\frac{\cos\theta_m(t_i)}{\sin\theta_m(t_i)},\qquad X_i=\bar\varepsilon_m\sin\theta_m(t_i)-A_i,\qquad r_m=\frac{\sum X_iY_i}{\sum X_i^2},\qquad \sigma_m=\mathrm{SD}(Y_i-r_mX_i).
$$

Days with $|\sin\theta_m|<0.1$, near early April and early October, were left out, because there the equation divides by almost zero. 1,026 of the 1,095 day-to-day pairs were used. The day–night size was taken as half the daily range, $\varepsilon_{d,i}=(T^{\max}_i-T^{\min}_i)/2$. $\bar\varepsilon_d$ is its average, and $r_d$ and $\sigma_d$ came from the same kind of regression. The data have no hourly values, so the day–night peak was set at 3 PM ($\phi_d=0.625$ day). The fitted values (all three years) are given in Table 1.

| Value | Meaning | Fitted value |
|:------------|:-------------------------------------------------------|-------------:|
| $T_m$ | mean temperature (°C) | 27.11 |
| $\bar\varepsilon_m$ | average size of the seasonal wave (°C) | 4.54 |
| $\phi_m$ | timing of the seasonal wave (days) | 268.4 |
| $r_m$ | seasonal pull-back rate (per day) | 0.111 |
| $\sigma_m$ | seasonal noise size (°C/$\sqrt{\text{day}}$) | 1.04 |
| $\bar\varepsilon_d$ | average day–night size (°C) | 3.86 |
| $r_d$ | day–night pull-back rate (per day) | 0.278 |
| $\sigma_d$ | day–night noise size (°C/$\sqrt{\text{day}}$) | 0.884 |
| $\phi_d$ | day–night timing (days, assumed) | 0.625 |

: Fitted values of the temperature model (2022–2024).

### Model runs

I simulated 200 random paths of the daily mean temperature $T_m+A$ (the day–night part averages out over a day) with the Euler–Maruyama method, a one-day step and a warm-up year. In the division, $|\sin\theta_m|$ was kept at 0.1 or more. Each path is one possible weather history. The paths show the same seasonal pattern as the data but different day-to-day swings, as in real weather.

### Checking the model against the data

For each day, the 2.5th and 97.5th percentiles of the 200 paths gave the model's 95% band. I repeated this for 20 random seeds. On average over the seeds, the real daily mean temperature was inside the band on 93.2% of the 1,096 days (standard deviation 0.34 percentage points), close to the expected 95%.

To test the model on data it had not seen, I fitted it again on 2022 and 2023 only and predicted the band for 2024 in the same way. On average over 20 seeds, 87.8% of the 366 days of 2024 fell inside the predicted band. About half of the missed days were in a cold spell in January 2024, when the daily mean fell to 14.1 °C.

The check also showed a limit. The band is wide, and it bulges near early April and early October, where $\sin\theta_m$ is close to zero.

## Planned methods for steps 2 to 4

**Step 2: MINN with moment matching.** The usual MINN loss forces the model equation at every point (Lenz et al., 2027). This works for an ordinary differential equation, which has one solution, but not for our stochastic equations, where every run gives a different path. We will therefore train the network by moment matching, following SPINODE (O'Leary et al., 2022), in four steps. (i) The mean $\mu(t_k)$ and the variance $\sigma^2(t_k)$ are estimated at times $t_k$. (ii) A neural network with parameters $\theta$ stands for the part of the model to be learned. (iii) The randomness is carried through the model equations, which gives the predicted mean $\hat\mu(t_k;\theta)$ and variance $\hat\sigma^2(t_k;\theta)$. (iv) The loss is the gap between the predicted and the estimated moments,

$$
\mathcal{L}(\theta)=\sum_{k}\Big[\big(\hat\mu(t_k;\theta)-\mu(t_k)\big)^2+\big(\hat\sigma^2(t_k;\theta)-\sigma^2(t_k)\big)^2\Big],
$$

and gradient descent updates the network until the gap is small. The network will first learn the temperature model and then the temperature-driven mosquito model. SPINODE estimates the moments from many repeated runs, while Dhaka has only one temperature series, so how to estimate the data moments, for example with a moving window over the days, is part of the work. Following the advisor's request, every step of the network will be written down, including where the equation and $dW$ are used. I will check the network with the root mean square error against the model's mean and the data, a best-fit line of the error against the true value (slope 0 and intercept 0 would be perfect), and a two-sample t-test.

**Step 3: the stochastic mosquito model.** We will use the mosquito part of the Vaidya and Wang (2022) model, with aquatic mosquitoes $A$ (eggs, larvae and pupae; here $A$ is a number of mosquitoes, not the seasonal temperature part) and adult female mosquitoes $M$, and no dengue. Four events change the numbers: new aquatic mosquitoes, aquatic to adult, aquatic death and adult death, with rates

$$
\lambda_1=k\,\delta(T)\Big(1-\frac{A}{C}\Big)M,\quad \lambda_2=\theta(T)A,\quad \lambda_3=\mu_a(T)A,\quad \lambda_4=\mu_m(T)M,
$$

where $\delta$, $\theta$, $\mu_a$ and $\mu_m$ are the temperature-dependent egg-laying, development and death rates of Vaidya and Wang (2022), $k=0.5$, and the carrying capacity is $C=10{,}000$ (advisor's value). The temperature $T$ comes from the stochastic temperature model of step 1, so its randomness enters every rate. Following Allen (2017), each event also gets its own random term:

$$
dA=(\lambda_1-\lambda_2-\lambda_3)\,dt+\sqrt{\lambda_1}\,dW_1-\sqrt{\lambda_2}\,dW_2-\sqrt{\lambda_3}\,dW_3,\qquad
dM=(\lambda_2-\lambda_4)\,dt+\sqrt{\lambda_2}\,dW_2-\sqrt{\lambda_4}\,dW_4 .
$$

The temperature and mosquito equations will be solved together with the Euler–Maruyama method, with a step of one hour.

**Step 4: final results.** I will run 200 random paths and report the predicted adult mosquito population with its 95%, 90% and 85% bands. The dengue risk will be taken as proportional to the predicted adult population, and it will be compared with the timing and size of the dengue hospital cases of Dhaka. This comparison is rough, since cases are not exactly proportional to mosquitoes, and it will be reported as such. To show the effect of the randomness, I will compare the predictions with the same model under the smooth temperature curve, switch each source of randomness on and off (daily mean temperature, day–night size, mosquito events), change one value at a time (noise sizes, wave sizes, carrying capacity) to see how the population responds, and check whether a smaller time step changes the answer.

## Research fields

The project lies where four fields meet. *Stochastic differential equations* give the random temperature and mosquito models, their estimation from data and their numerical solution. *Mathematical biology and population dynamics* give the temperature-dependent mosquito life-cycle model. *Scientific machine learning* gives the MINN, a neural network trained with the model in its loss. *Epidemiology and public health* give the setting, which is dengue in Dhaka, the reported hospital cases and the use of mosquito predictions for dengue risk.

# Software methodology

Every step is written in Python and can be rerun from the raw data. The tools follow the stages of the work.

- *Data* (daily Dhaka temperature and dengue data). pandas to read, clean and summarise the daily data, and Matplotlib to visualise the records.
- *Step 1, stochastic temperature model.* NumPy to fit the model and simulate many random paths.
- *Step 2, MINN.* PyTorch to build and train the neural network, and SciPy to test its predictions.
- *Step 3, temperature-driven stochastic mosquito model.* NumPy to simulate the aquatic and adult mosquito populations.
- *Step 4, final results.* NumPy to predict the mosquito population and estimate the dengue risk.
- *Results.* Matplotlib for the figures, and Jupyter notebooks in Google Colab to run each step.
- *Version control.* Git records every change, and GitHub hosts the project.

The computations run on a laptop (HP Omen 16 Max, 32 GB RAM, NVIDIA RTX 5080 laptop GPU) or in Google Colab. The work is organised in "step boxes", one folder per step, each with its code, a description, its inputs and outputs, and its checks. All settings are kept in one configuration file, and a run script reruns a changed step and every later step that uses it, so a change in the data or a setting reaches every result. Old results are moved to an archive and never deleted. Each step also has a Jupyter notebook, built automatically from the step code. Each result is checked by a separate verifier and a supervisor before it is saved, and a tracker lists every request of the advisor and its status.

The workflow for each step will be the same. Write the equations, fit or set the values from the data and the literature, simulate, check against the data or against an exact answer, record the result in the step box, and review it with the advisor.

# Feasibility

## Resources, data, ethics and research environment

- *Resources.* A laptop with 32 GB RAM and an RTX 5080 laptop GPU, and free, open-source Python tools.
- *Time constraints.* The remaining work fits in one semester, Spring 2027, with the week-by-week plan in the time budget below. Step 1 is fitted and checked, so the remaining work is to complete, check and document steps 2–4.
- *Data availability.* Daily Dhaka temperature and dengue case counts for 2022–2024 are in hand, and published studies give the model parameters.
- *Ethical considerations.* Only public, aggregated data are used, with no personal or patient information.
- *Research environment.* Guidance from the advisor, Prof. Naveen K. Vaidya, with regular meetings to review each step, and support from San Diego State University.
- *Practical impact.* The project will lay the groundwork for dengue risk prediction in Dhaka.

## Risks and how they will be handled

The main risk is that there are no mosquito count data for Dhaka. Besides the model comparisons of step 4, I will compare the predicted peaks with Dhaka mosquito surveys, such as the mosquito indices studied by Islam et al. (2021), and with the dengue data.

## Time budget

The plan covers Fall 2026 (completed) and Spring 2027 (planned). In Spring 2027 the tasks follow one after another, at 9 hours a week. We plan to publish the work as a paper.

| Task | Dates | Weeks | Hours |
|:----------------------------------------------|:-------------------------------|------:|------:|
| *Fall 2026, completed* | | | |
| Topic finding | 21 Aug – 20 Sep 2026 | 4 | |
| Background and literature review | 21 Sep – 1 Nov 2026 | 6 | |
| Step 1: temperature model | 2 Nov – 6 Dec 2026 | 5 | |
| *Spring 2027, planned* | | | |
| Step 2: MINN for temperature | 18 Jan – 14 Feb 2027 | 4 | 36 |
| SDSU Student Symposium preparation | 15 – 26 Feb 2027 | 2 | 18 |
| Step 3: mosquito model | 1 – 21 Mar 2027 | 3 | 27 |
| Step 4: final results | 22 – 28 Mar and 5 – 18 Apr 2027 | 3 | 27 |
| Paper, report and presentation | 19 Apr – 2 May 2027 | 2 | 18 |
| **Spring total (9 hours a week)** | | **14** | **126** |
| Step 5: dengue model, if time allows | | | |

: Time budget.

Spring break (29 March – 2 April 2027) falls inside step 4.

## Development stages

The stages follow the order of the steps, and each stage will start when the one before it is complete.

1. **Stochastic temperature model (completed in Fall 2026).** Fitted to the daily data of 2022–2024 and checked against the data with the model's 95% band and the 2024 test year.
2. **MINN with moment matching.** Complete when the network matches the mean and variance of the temperature model and its accuracy, best-fit lines and t-tests are recorded.
3. **Stochastic mosquito model.** Complete when the mosquito model runs with the random temperature of step 1 and its random terms are checked against the smooth model.
4. **Final results.** Complete when the predicted mosquito population, its bands, the dengue risk and the effect of each source of randomness are recorded.
5. **Dengue model (if time allows).** Complete when the dengue model is compared with the reported hospital cases, with 2024 as the test year.

Each stage will end with a written step description and a review with the advisor. The final report and the paper will collect all stages.

```{=latex}
\needspace{14\baselineskip}
```

## Gantt chart

| Task | Aug | Sep | Oct | Nov | Dec | Jan | Feb | Mar | Apr | May |
|:----------------------------------|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Topic finding | ■ | ■ | | | | | | | | |
| Background and literature review | | ■ | ■ | | | | | | | |
| Step 1: temperature model | | | | ■ | ■ | | | | | |
| Step 2: MINN for temperature | | | | | | ■ | ■ | | | |
| SDSU Student Symposium preparation | | | | | | | ■ | | | |
| Step 3: mosquito model | | | | | | | | ■ | | |
| Step 4: final results | | | | | | | | ■ | ■ | |
| Paper, report and presentation | | | | | | | | | ■ | ■ |

: Gantt chart, August 2026 to May 2027.

# References {-}

::: {.refs}
Alaton, P., Djehiche, B., & Stillberger, D. (2002). On modelling and pricing weather derivatives. *Applied Mathematical Finance*, 9(1), 1–20. https://doi.org/10.1080/13504860210132897

Allen, L. J. S. (2017). A primer on stochastic epidemic models: Formulation, numerical simulation, and analysis. *Infectious Disease Modelling*, 2(2), 128–142. https://doi.org/10.1016/j.idm.2017.03.001

Benth, F. E., & Šaltytė-Benth, J. (2005). Stochastic modelling of temperature variations with a view towards weather derivatives. *Applied Mathematical Finance*, 12(1), 53–85. https://doi.org/10.1080/1350486042000271638

Carrington, L. B., Armijos, M. V., Lambrechts, L., Barker, C. M., & Scott, T. W. (2013). Effects of fluctuating daily temperatures at critical thermal extremes on *Aedes aegypti* life-history traits. *PLoS ONE*, 8(3), e58824. https://doi.org/10.1371/journal.pone.0058824

El Moustaid, F., & Johnson, L. R. (2019). Modeling temperature effects on population density of the dengue mosquito *Aedes aegypti*. *Insects*, 10(11), 393. https://doi.org/10.3390/insects10110393

Hasan, M. N., Khalil, I., Chowdhury, M. A. B., et al. (2024). Two decades of endemic dengue in Bangladesh (2000–2022): Trends, seasonality, and impact of temperature and rainfall patterns on transmission dynamics. *Journal of Medical Entomology*, 61(2), 345–353. https://doi.org/10.1093/jme/tjae001

Hasan, M. N., Rahman, M., Uddin, M., et al. (2025). The 2023 fatal dengue outbreak in Bangladesh highlights a paradigm shift of geographical distribution of cases. *Epidemiology and Infection*, 153, e3. https://doi.org/10.1017/S0950268824001791

Islam, M. Z., Rutherford, S., Phung, D., et al. (2018). Correlates of climate variability and dengue fever in two metropolitan cities in Bangladesh. *Cureus*, 10(10), e3398. https://doi.org/10.7759/cureus.3398

Islam, S., Haque, C. E., Hossain, S., & Hanesiak, J. (2021). Climate variability, dengue vector abundance and dengue fever cases in Dhaka, Bangladesh: A time-series study. *Atmosphere*, 12(7), 905. https://doi.org/10.3390/atmos12070905

Lambrechts, L., Paaijmans, K. P., Fansiri, T., et al. (2011). Impact of daily temperature fluctuations on dengue virus transmission by *Aedes aegypti*. *Proceedings of the National Academy of Sciences*, 108(18), 7460–7465. https://doi.org/10.1073/pnas.1101377108

Lenz, P., Gan, G., Wang, F.-B., & Vaidya, N. K. (2027). Math-model informed neural network (MINN) for reproduction number of infectious diseases. *Journal of Computational and Applied Mathematics*, 493, 118135. https://doi.org/10.1016/j.cam.2026.118135

Lu, L., Meng, X., Mao, Z., & Karniadakis, G. E. (2021). DeepXDE: A deep learning library for solving differential equations. *SIAM Review*, 63(1), 208–228. https://doi.org/10.1137/19M1274067

Mordecai, E. A., Cohen, J. M., Evans, M. V., et al. (2017). Detecting the impact of temperature on transmission of Zika, dengue, and chikungunya using mechanistic models. *PLoS Neglected Tropical Diseases*, 11(4), e0005568. https://doi.org/10.1371/journal.pntd.0005568

O'Leary, J., Paulson, J. A., & Mesbah, A. (2022). Stochastic physics-informed neural ordinary differential equations. *Journal of Computational Physics*, 468, 111466. https://doi.org/10.1016/j.jcp.2022.111466

Rahman, K. M., Sharker, Y., Rumi, R. A., et al. (2020). An association between rainy days with clinical dengue fever in Dhaka, Bangladesh: Findings from a hospital based study. *International Journal of Environmental Research and Public Health*, 17(24), 9506. https://doi.org/10.3390/ijerph17249506

Raissi, M., Perdikaris, P., & Karniadakis, G. E. (2019). Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations. *Journal of Computational Physics*, 378, 686–707. https://doi.org/10.1016/j.jcp.2018.10.045

Sharmin, S., Glass, K., Viennet, E., & Harley, D. (2015). Interaction of mean temperature and daily fluctuation influences dengue incidence in Dhaka, Bangladesh. *PLoS Neglected Tropical Diseases*, 9(7), e0003901. https://doi.org/10.1371/journal.pntd.0003901

Vaidya, N. K., Li, X., & Wang, F.-B. (2019). Impact of spatially heterogeneous temperature on the dynamics of dengue epidemics. *Discrete and Continuous Dynamical Systems – Series B*, 24(1), 321–349. https://doi.org/10.3934/dcdsb.2018099

Vaidya, N. K., & Wang, F.-B. (2022). Persistence of mosquito vector and dengue: Impact of seasonal and diurnal temperature variations. *Discrete and Continuous Dynamical Systems – Series B*, 27(1), 393–420. https://doi.org/10.3934/dcdsb.2021048

Vasilakis, N., Cardosa, J., Hanley, K. A., Holmes, E. C., & Weaver, S. C. (2011). Fever from the forest: Prospects for the continued emergence of sylvatic dengue virus and its impact on public health. *Nature Reviews Microbiology*, 9(7), 532–541. https://doi.org/10.1038/nrmicro2595

Viet Cuong, D., Lalić, B., Petrić, M., Thanh Binh, N., & Roantree, M. (2024). Adapting physics-informed neural networks to improve ODE optimization in mosquito population dynamics. *PLoS ONE*, 19(12), e0315762. https://doi.org/10.1371/journal.pone.0315762

World Health Organization. (2025, August 21). *Dengue and severe dengue* [Fact sheet]. https://www.who.int/news-room/fact-sheets/detail/dengue-and-severe-dengue
:::

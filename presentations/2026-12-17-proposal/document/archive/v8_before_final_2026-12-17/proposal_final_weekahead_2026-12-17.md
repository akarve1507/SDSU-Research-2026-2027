---
title: "Data-Driven Stochastic Mosquito Dynamic Model for Predicting Dengue Risk"
date: "December 17, 2026"
toc: false
---

```{=latex}
\addcontentsline{toc}{section}{Abstract}
\begin{center}{\large\bfseries Abstract}\end{center}
```

Dengue is a growing public-health problem in Dhaka, Bangladesh, where more than 188,000 dengue hospital cases were reported between 2022 and 2024. The disease is spread by the mosquito *Aedes aegypti*, whose egg laying, development and mortality depend nonlinearly on temperature. Because of this nonlinearity, random fluctuations in temperature can change the size of the mosquito population even when the average temperature stays the same. Most mechanistic mosquito models, however, represent temperature by a constant or by a smooth seasonal curve, so the effect of these fluctuations is not known. This project will use models to predict that effect for Dhaka. A stochastic differential equation model of daily temperature, with random seasonal and day–night components, will be fitted to observed data and used to drive a stochastic model of aquatic and adult female mosquitoes in which egg laying, development and death also occur at random. The predicted mosquito population, with its mean and spread, will be compared with that of the same model driven by a smooth temperature curve, and dengue risk will be taken as proportional to the predicted number of adult mosquitoes. A Math-model Informed Neural Network (MINN), trained to match the mean and variance of the stochastic models, will give the mean and spread of the population one week ahead from any day. In preliminary work, the temperature model was fitted to daily data for 2022–2024. The observed daily mean temperature fell inside the model's 95% band on 93.2% of the days, and the model reproduced the average daily mean, maximum and minimum temperatures to within 0.5 °C. When the model was fitted to 2022 and 2023 only, its band covered 87.8% of the days in 2024. If time permits, the framework will be extended to a full dengue transmission model.

**Keywords:** dengue; *Aedes aegypti*; stochastic differential equations; temperature variability; mosquito population dynamics; neural networks; Dhaka

```{=latex}
\clearpage
\begingroup\setstretch{1.0}
\setcounter{tocdepth}{2}
\tableofcontents
\clearpage
\addcontentsline{toc}{section}{List of Figures}
\listoffigures
\vspace{1cm}
\addcontentsline{toc}{section}{List of Tables}
\listoftables
\endgroup
\clearpage
\pagenumbering{arabic}\pagestyle{main}
```

# Introduction

## Dengue as a global health problem

Dengue is a viral disease transmitted to humans by the bite of infected female *Aedes* mosquitoes, mainly *Aedes aegypti*, and it can progress to a severe, potentially fatal form (WHO, 2025). Cases reported worldwide rose from about 0.5 million in 2000 to 14.6 million in 2024, and more than 12,000 deaths were reported in 2024 (WHO, 2025). Roughly half of the world's population now lives where dengue can be transmitted, and although part of the rise reflects better reporting, the disease has also spread to new regions (WHO, 2025).

## Dengue in Dhaka

Bangladesh reported dengue in every year from 2000 to 2022, with a rising trend and a strong seasonal pattern (Hasan et al., 2024). The 2023 outbreak was the largest in the country's history, with 321,179 reported cases and 1,705 deaths (Hasan et al., 2025). In Dhaka, the capital, the daily press releases of the Directorate General of Health Services (DGHS, 2022–2024) record 188,187 dengue hospital cases from 1 January 2022 to 31 December 2024. Cases rose in the second half of every year, but the peak did not come at the same time. In 2022 and 2024 weekly cases peaked in late October or early November. In 2023 the peak came more than three months earlier, with 8,059 cases in the week of 22–28 July.

## Temperature and the mosquito life cycle

*Aedes aegypti* cannot regulate its body temperature, so its rates of egg laying, development and death all depend on the temperature of its surroundings (Mordecai et al., 2017; Vaidya & Wang, 2022). These relationships are nonlinear. Egg laying and development are fastest, and mortality is lowest, at intermediate temperatures; mortality rises toward both extremes. As a result, two places with the same average temperature but different amounts of variation can support different mosquito populations. Mosquitoes reared under fluctuating temperatures differed in survival, development time and virus transmission from mosquitoes reared at a constant temperature with the same mean (Lambrechts et al., 2011; Carrington et al., 2013).

## Temperature variation in Dhaka

Temperature in Dhaka varies in two ways. It follows a regular annual cycle, cool from December to February and warm from April to September. It also departs from that cycle irregularly, by different amounts each year and each day. Between 2022 and 2024 the daily mean temperature ranged from 14.1 °C to 33.8 °C. Mordecai et al. (2017) estimated that dengue transmission is possible between about 18 °C and 34 °C. The coldest days in Dhaka fell below the lower limit, and the warmest came close to the upper limit. Temperature-dependent mosquito and transmission models generally leave the irregular part out. For example, Mordecai et al. (2017) evaluated mosquito traits at constant temperatures, and Vaidya and Wang (2022) described temperature with smooth seasonal and daily sine waves. To our knowledge, how much the irregular departures change the mosquito population, and with it the risk of dengue, has not been quantified for Dhaka.

## Aim and structure of this proposal

We will use models to predict how random temperature variation changes the mosquito population of Dhaka and, through it, the risk of dengue. We will fit a stochastic model of daily temperature to observed data and use it to drive a stochastic model of the mosquito life cycle. The predicted mean and spread of the mosquito population will be compared with the single curve that the same mosquito model gives under a smooth temperature curve. We will also train a Math-model Informed Neural Network (MINN; Lenz et al., 2027), first on the temperature model, whose mean and variance are known exactly and so provide a check on the network, and then on the mosquito model. The mosquito model is nonlinear, so its mean and spread (variance) have no closed-form equations and must be estimated from many simulations. The MINN will be trained to match these moments (O'Leary et al., 2022) and will give the mean and spread of the mosquito population one week ahead from any day.

Section 2 states the problem and the proposed solution. Section 3 sets out the objectives, and Section 4 gives the justification for the study and its importance. Section 5 reviews the background, describes the data and presents the preliminary results and the planned methods. Sections 6 and 7 cover the software methodology and the feasibility of the study.

# Problem statement and proposed solution

## Gap in existing work

Statistical studies relate weather to dengue cases in Dhaka. Sharmin et al. (2015) analyzed monthly dengue counts together with daily temperature records and found that high mean temperatures combined with a small daily temperature range (daily maximum minus minimum) were associated with more dengue cases one month later. Islam et al. (2021) related temperature, rainfall and humidity to mosquito larval indices and to dengue cases. These studies identify associations, but they do not represent the mosquito life cycle, so they cannot show how temperature acts through it. The mechanistic studies discussed in Sections 1.3 and 1.4 describe how temperature affects each trait and life stage of the mosquito, but they generally leave out its irregular departures.

## Problem statement

::: {.keybox title="Problem statement"}
Mosquito population models generally represent temperature as a constant or a smooth periodic curve, whereas the temperature of Dhaka varies at random, across seasons and from day to day. As a result, the effect of this random variation on the mosquito population of Dhaka, and therefore on dengue risk, has not been quantified.
:::

## Research question

::: {.keybox title="Research question"}
How does random variation in temperature, across seasons and from day to day, change the predicted mosquito population and dengue risk in Dhaka?
:::

## Proposed solution

The proposed framework (Figure 1) has two stochastic models, a MINN that learns them, and two outputs.

- **Stochastic temperature model.** A model of temperature in Dhaka with a seasonal and a day–night cycle, fitted to daily observations from 2022 to 2024. Random terms in both cycles represent variation across seasons and from day to day, so that each simulated path is one possible temperature history.
- **Stochastic mosquito model.** A model of the aquatic stage (eggs, larvae and pupae, as one group) and of adult female mosquitoes, driven by these temperature paths. Every rate in the model depends on temperature, so random temperature makes the rates random, and each life event (egg laying, development and death) adds randomness of its own.
- **MINN.** A Math-model Informed Neural Network (Lenz et al., 2027) fitted by moment matching (O'Leary et al., 2022). It will be trained first on the temperature model, whose exact mean and variance provide a check, and then on the temperature-driven mosquito model. For the mosquito model, given the temperature and the numbers of aquatic and adult mosquitoes on any day, the trained network will give the mean and spread of the mosquito population over the following week. Its week-ahead predictions will be compared with the simulated mean and spread, to test whether a MINN can learn a stochastic, temperature-driven mosquito model.
- **Mosquito population.** The number of adult female mosquitoes, reported as a mean and a spread. Over 2022–2024 these will come from many simulated paths of the stochastic models; one week ahead from any day, they will come from the MINN.
- **Dengue risk.** Taken, as a first approximation, to be proportional to the predicted number of adult female mosquitoes. This leaves out the effect of temperature on transmission at each bite and on virus development inside the mosquito, which the dengue model, planned if time allows, will include.

![The proposed framework. Top: the stochastic models and their outputs; the MINN learns both models and gives week-ahead predictions. Bottom: the same mosquito model without randomness, driven by the smooth temperature curve. The two predicted populations are compared.](figures/fig1_framework.pdf){width=100%}

We will answer the research question by comparing two versions of the mosquito model. In the first, the stochastic mosquito model is driven by the stochastic temperature model. In the second, the same model, without any randomness, is driven by the smooth seasonal and day–night curve on which the stochastic temperature model is built. This curve is close to the long-run mean of the stochastic temperature model; the two differ only for about a month after early April and after early October (Section 5.4.1). Outside these two periods and the weeks that follow them, the difference between the simulated mean and the result of the model without randomness measures how far a smooth temperature curve biases the mosquito population, and the spread gives the range of likely mosquito numbers. Because dengue risk is taken as proportional to mosquito numbers, the same comparison gives the relative change in dengue risk.

Further runs will switch the temperature randomness and the randomness of life events on and off in turn, to separate the effect of random temperature variation from that of random life events. These runs, like the 2022–2024 comparison, will use direct simulation, because the MINN will predict only one week ahead and will be trained only on the fully random model. If time allows, a full dengue transmission model will replace the proportionality assumption above and will be compared with the dengue hospital cases of Dhaka.

# Objectives (general and specific)

## General objective

::: {.keybox title=""}
To predict how random variation in temperature, across seasons and from day to day, changes the mosquito population and dengue risk in Dhaka.
:::

## Specific objectives

The project is divided into five steps, each with one specific objective. The first step is complete.

1. **Temperature model (step 1, completed).** Fit a stochastic model of daily temperature, written in sine–cosine form with random seasonal and day–night components, to the observations of Dhaka for 2022–2024, and test how well it reproduces them.
2. **MINN (step 2).** Train a MINN by moment matching on the temperature model and check its week-ahead mean and variance against the exact values. The same network will be trained on the mosquito model in step 4.
3. **Mosquito model (step 3).** Construct a stochastic model of aquatic and adult female mosquitoes in which the temperature-dependent rates are driven by the temperature model and every life event is random.
4. **Final results (step 4).** Simulate the coupled model over 2022–2024, compare it with the model driven by a smooth temperature curve, separate the effects of temperature randomness and life-event randomness, express the result as a change in dengue risk, and test the week-ahead predictions of the MINN trained on the mosquito model.
5. **Dengue model (step 5, if time allows).** Add dengue transmission to the mosquito model and compare the predicted cases with the hospital cases of Dhaka.

## Expected outcomes

The project will deliver four results: a stochastic temperature model fitted to Dhaka and tested on a year it was not fitted to; a temperature-driven stochastic mosquito model; an estimate of how much temperature randomness and life-event randomness each change the predicted mosquito population and dengue risk; and an assessment of whether a MINN trained by moment matching can predict the week-ahead mean and spread of a stochastic mosquito model. The results will be written up as the final project report and prepared for submission to a journal.

```{=latex}
\needspace{8\baselineskip}
```

# Justification and importance

## Justification

The study rests on a property of nonlinear functions. Let $f(T)$ be a mosquito rate, such as the development rate, and let the temperature $T$ fluctuate. In general, the average of $f(T)$ is not equal to $f$ evaluated at the average temperature, $\mathbb{E}[f(T)]\neq f(\mathbb{E}[T])$; where $f$ is concave, the average rate is lower, and where it is convex, it is higher (Jensen's inequality). A model that uses only the average temperature therefore gives every nonlinear rate the wrong average value. In the model of Vaidya and Wang (2022), the rate at which aquatic mosquitoes develop into adults is

$$
\theta(T)=\varepsilon_\theta+a_{0\theta}\,T\,(T-a_{1\theta})\sqrt{a_{2\theta}-T},
\tag{1}
$$

with $a_{0\theta}=8.044\times10^{-5}$, $a_{1\theta}=11.386$, $a_{2\theta}=40.1461$ and $\varepsilon_\theta=10^{-6}$. At 27.11 °C, the mean temperature of Dhaka over 2022–2024, the rate is 0.124 per day. If instead the temperature spent half of the time at 20.11 °C and half at 34.11 °C (the same mean), the rate would be 0.063 and 0.153 per day at these two temperatures, and its average, 0.108 per day, would be about 13% lower. Similar errors arise for egg laying and mortality, and they pass from one stage of the life cycle to the next. Experiments confirm that such effects are real: daily temperature fluctuations change the survival, development and infection of *Aedes aegypti* at an unchanged mean (Lambrechts et al., 2011; Carrington et al., 2013), and the capacity of mosquitoes to transmit dengue depends on the daily temperature range as well as on the mean (Liu-Helmersson et al., 2014). A mosquito model driven by a smooth temperature curve can therefore misjudge both the size of the population and the uncertainty around it.

## Importance

For public health, Dhaka needs to know when the mosquito population will grow so that mosquito control can begin before cases rise. Predictions that come with a stated uncertainty are more useful for this purpose than a single curve, and the same framework could later support an early-warning system. Because the only input data are daily temperatures, which are recorded almost everywhere, the framework could be applied to other cities once their temperature model has been fitted.

For computational science, the project links three tools that have so far been used separately. Stochastic temperature models of the kind used to price weather derivatives have not been used to drive a biological population; mosquito models with temperature-dependent rates have not included random life events together with random temperature; and the MINN has so far been applied to deterministic disease models. Training a MINN by moment matching on a stochastic, temperature-driven model will show whether such a network can give fast predictions of the mean and spread of a random population.

# Problem background

## What is known

Three findings from earlier work frame this project. First, the life-history traits of *Aedes aegypti*, including egg laying, development, survival and biting, have been measured in the laboratory at constant temperatures, and each follows a curved thermal response (Mordecai et al., 2017). Combining these responses, Mordecai et al. (2017) estimated that dengue transmission is fastest between 26 °C and 29 °C. Second, the temperature fluctuation itself matters: at the same mean, a fluctuating temperature changes mosquito survival, development and infection (Lambrechts et al., 2011; Carrington et al., 2013), and a model of vectorial capacity depends on the daily temperature range (Liu-Helmersson et al., 2014). Third, in Bangladesh, dengue cases are associated with temperature, rainfall and humidity (Islam et al., 2018; Rahman et al., 2020; Hasan et al., 2024), and in Dhaka with the combination of mean temperature and daily temperature range (Sharmin et al., 2015). What is not known is how the random part of a real city's temperature, observed over several years, changes the size and timing of its mosquito population.

```{=latex}
\needspace{6\baselineskip}
```

## Previous approaches and how this work will overcome them

The work builds on four lines of research. Table 1 summarizes the three on which the models are built.

| **Component** | **Starting point** | **Limitation** | **How this work will address it** |
|:----------------|:-------------------------------|:-------------------------------|:-------------------------------|
| Mosquito model | Vaidya and Wang (2022): temperature-dependent rates for the life stages of *Aedes aegypti* | Temperature is a fixed seasonal and day–night curve, and births and deaths are not random | Drive the model with a stochastic temperature model and make each life event random (Allen, 2017) |
| Temperature model | Alaton et al. (2002); Benth and Šaltytė-Benth (2005): a seasonal mean plus a mean-reverting random part | Built for weather derivatives; not fitted to Dhaka or linked to a mosquito population | Fit the model to the daily data of Dhaka and use it to drive the mosquito model |
| Neural network | Lenz et al. (2027): the MINN, trained with the model equations and the data | Applied to deterministic disease models only | Train the MINN by moment matching (O'Leary et al., 2022) |

: Earlier approaches on which the models are built, their limitations, and how this work will address them.

**Temperature-driven mosquito models.** Vaidya and Wang (2022) built a model of *Aedes aegypti* and dengue in which every rate depends on temperature, with temperature written as the sum of a seasonal and a daily sine wave, and derived conditions under which the mosquito population persists. Related models let temperature vary in space (Vaidya et al., 2019) or compared stage-structured mosquito models with field abundance data (El Moustaid & Johnson, 2019). In all of them the temperature curve repeats exactly from year to year and the population changes without chance events.

**Stochastic temperature models.** In the weather-derivatives literature, daily temperature is modeled as a seasonal mean plus a random part that is pulled back toward that mean, an Ornstein–Uhlenbeck process (Alaton et al., 2002), with later extensions to seasonal variance (Benth & Šaltytė-Benth, 2005). These models reproduce the persistence and spread of observed temperatures, but they have not been used for Dhaka or to drive a population model.

**Stochastic population models.** Random births and deaths are usually described by a continuous-time Markov chain or by its diffusion approximation, a stochastic differential equation in which each event adds a noise term whose variance equals the event's rate (Gillespie, 2000; Allen, 2017). This approach is common in epidemic modeling but, as far as we know, has not been applied to a mosquito population driven by random temperature.

**Equation-informed neural networks.** Physics-informed neural networks include the governing differential equations in their training loss (Raissi et al., 2019; Lu et al., 2021), and the MINN of Lenz et al. (2027) applies this idea to infectious disease models. A network of this kind has been trained for a mosquito population with deterministic inputs (Viet Cuong et al., 2024). For a stochastic differential equation, however, each run gives a different path, so there is no single path for the network to follow. O'Leary et al. (2022) addressed this with SPINODE, which trains the network to match the mean and covariance of the random states instead.

```{=latex}
\needspace{8\baselineskip}
```

## Data

Two data sets cover the 1,096 days from 1 January 2022 to 31 December 2024 (Figure 2). Daily weather records for Dhaka give the daily mean, maximum and minimum temperature, with no missing days; I converted them from degrees Fahrenheit to degrees Celsius. They are used in steps 1–4. The DGHS press releases give the daily number of dengue hospital cases in Dhaka, with eight days missing (11 January 2023, 16 February 2023 and 18–23 July 2024). These counts are cases reported by hospitals rather than all infections; they will be used to compare the timing of the predicted dengue risk with the observed cases and, if time allows, to test the dengue model. No mosquito counts are available for Dhaka. To test the temperature model on data it was not fitted to, the year 2024 is also held out (Section 5.4.4).

![Daily temperature in Dhaka (top) and weekly dengue hospital cases (bottom), 1 January 2022 to 31 December 2024. Gray bars mark weeks with missing days. Sources: daily weather records for Dhaka and DGHS press releases.](figures/fig2_data.pdf){width=100%}

## Preliminary results: the stochastic temperature model

### Model formulation

Time $t$ is measured in days, with $t=0$ on 1 January 2022. Extending the temperature profile of Vaidya and Wang (2022), we write the temperature as the sum of a long-term mean $T_m$, a seasonal component $A(t)$ and a day–night component $B(t)$:

$$
T(t)=T_m+A(t)+B(t),\qquad A(t)=\varepsilon_m(t)\sin\theta_m(t),\qquad B(t)=\varepsilon_d(t)\sin\theta_d(t),
\tag{2}
$$

where $\theta_m(t)=\omega_m(t+\phi_m)$ with $\omega_m=2\pi/365$, and $\theta_d(t)=2\pi(t+\phi_d)$. Vaidya and Wang (2022) keep the amplitudes $\varepsilon_m$ and $\varepsilon_d$ constant. We let them change over time and return toward their averages, $d\varepsilon_m=r_m(\bar\varepsilon_m-\varepsilon_m)\,dt$. Differentiating $A=\varepsilon_m\sin\theta_m$, replacing $\varepsilon_m$ by $A/\sin\theta_m$ and adding a random forcing gives the equation for the seasonal component,

$$
dA=\Big[r_m\bar\varepsilon_m\sin\theta_m-r_mA+\omega_m\,A\,\frac{\cos\theta_m}{\sin\theta_m}\Big]dt+\sigma_m\,dW_m ,
\tag{3}
$$

where $W_m$ is a standard Wiener process. The day–night component is modeled through its amplitude,

$$
d\varepsilon_d=r_d(\bar\varepsilon_d-\varepsilon_d)\,dt+\sigma_d\,dW_d,\qquad B=\varepsilon_d\sin\theta_d ,
\tag{4}
$$

with $W_d$ independent of $W_m$. Equation (3) is linear in $A$ and can be solved with an integrating factor. Between consecutive zeros of $\sin\theta_m$,

$$
A(t)=\sin\theta_m(t)\Big[\frac{A(0)}{\sin\theta_m(0)}e^{-r_mt}+\bar\varepsilon_m\big(1-e^{-r_mt}\big)+\sigma_m\int_0^t\frac{e^{-r_m(t-s)}}{\sin\theta_m(s)}\,dW_m(s)\Big].
\tag{5}
$$

The solution has two consequences for the rest of the work. First, because the stochastic integral has mean zero, the mean of $A$ approaches $\bar\varepsilon_m\sin\theta_m(t)$, so the mean temperature of the model follows the smooth profile $T_m+\bar\varepsilon_m\sin\theta_m(t)+\bar\varepsilon_d\sin\theta_d(t)$. Differences between mosquito populations driven by the stochastic and the smooth temperature can then be attributed to randomness rather than to a different average climate. The exception is the period near each zero of $\sin\theta_m$, where the solution above does not hold and the simulations bound the drift (Section 5.4.3); in 20,000 simulated paths with the fitted values, the mean of the model is up to about 0.6 °C cooler than the smooth profile for about a month after early April and up to about 0.5 °C warmer for about a month after early October, and within 0.03 °C of it on average at other times. Second, the coefficient of $A$ in the drift, $a(t)=\omega_m\cos\theta_m/\sin\theta_m-r_m$, changes sign at each zero of $\sin\theta_m$. It is strongly negative just before a zero, which damps departures of $A$ from its mean, and strongly positive just after, which amplifies them. The spread of the model therefore narrows before early April and early October and widens after these dates.

### Parameter estimation

I estimated the parameters from the daily data. The mean temperature $T_m$ is the average of the daily mean temperatures. For each year I fitted a sine wave with a period of one year by least squares; $\bar\varepsilon_m$ is the average of the three yearly amplitudes (4.31, 4.26 and 5.06 °C), and $\phi_m$ is the phase of the wave fitted to all three years. The reversion rate $r_m$ and the noise intensity $\sigma_m$ were estimated by regression on the one-day changes of Eq. (3) written in discrete form, with $A_i=T_i-T_m$:

$$
\begin{aligned}
Y_i&=A_{i+1}-A_i-\omega_m A_i\frac{\cos\theta_m(t_i)}{\sin\theta_m(t_i)},\qquad X_i=\bar\varepsilon_m\sin\theta_m(t_i)-A_i,\\
r_m&=\frac{\sum_i X_iY_i}{\sum_i X_i^2},\qquad \sigma_m=\mathrm{SD}(Y_i-r_mX_i).
\end{aligned}
\tag{6}
$$

Days with $|\sin\theta_m|<0.1$ were left out because the drift is singular there, so 1,026 of the 1,095 one-day pairs were used. The day–night amplitude on day $i$ was taken as half the daily range, $\varepsilon_{d,i}=(T^{\max}_i-T^{\min}_i)/2$; its average is $\bar\varepsilon_d$, and $r_d$ and $\sigma_d$ were estimated by the same type of regression. Because the data have no hourly values, the daily maximum was assumed to occur at 3 p.m. ($\phi_d=0.625$ day). Table 2 lists the fitted values.

```{=latex}
\needspace{6\baselineskip}
```

| **Parameter** | **Meaning** | **Fitted value** |
|:-------------|:-----------------------------------------------------|-------------:|
| $T_m$ | mean temperature (°C) | 27.11 |
| $\bar\varepsilon_m$ | average seasonal amplitude (°C) | 4.54 |
| $\phi_m$ | phase of the seasonal wave (days) | 268.4 |
| $r_m$ | seasonal reversion rate (per day) | 0.111 |
| $\sigma_m$ | seasonal noise intensity (°C/$\sqrt{\text{day}}$) | 1.04 |
| $\bar\varepsilon_d$ | average day–night amplitude (°C) | 3.86 |
| $r_d$ | day–night reversion rate (per day) | 0.278 |
| $\sigma_d$ | day–night noise intensity (°C/$\sqrt{\text{day}}$) | 0.884 |
| $\phi_d$ | phase of the daily cycle (days, assumed) | 0.625 |

: Fitted parameters of the temperature model, 2022–2024.

### Numerical simulation

I solved the model with the Euler–Maruyama method (Kloeden & Platen, 1992; Higham, 2001). For an equation $dX=f(X,t)\,dt+g(X,t)\,dW$, the method advances the solution over a step $\Delta t$ by

$$
X_{n+1}=X_n+f(X_n,t_n)\,\Delta t+g(X_n,t_n)\sqrt{\Delta t}\;\xi_n,\qquad \xi_n\sim\mathcal{N}(0,1).
\tag{7}
$$

The daily mean temperature $T_m+A$ was simulated with a step of one day after a one-year warm-up; the day–night component averages to zero over a day and does not enter it. The day–night amplitude $\varepsilon_d$ was simulated with a step of one hour. In the drift of Eq. (3), $|\sin\theta_m|$ was bounded below by 0.1.

### Model validation

For each day, the 2.5th and 97.5th percentiles of 200 simulated paths form the model's 95% band (Figure 3). Averaged over 20 random seeds, the observed daily mean temperature lies inside the band on 93.2% of the 1,096 days (standard deviation 0.34 percentage points), close to the nominal 95%. As expected from Section 5.4.1, the band narrows before early April and early October and widens after.

![The model's 95% band (2.5th to 97.5th percentiles of 200 simulated paths, one random seed) and the observed daily mean temperature of Dhaka.](figures/fig3_band.pdf){width=100%}

Figure 4 compares the complete model, with the day–night component computed every hour, with the observed daily temperature range. The model follows both the seasonal cycle and the size of the daily range. Averaged over the 1,096 days and 200 simulated runs, its daily mean, maximum and minimum temperatures and its day–night amplitude are within 0.5 °C of the observed values (Table 3).

![The complete model (one simulated run, hourly values; the band spans the lowest to the highest hourly value of each day) and the observed daily range and daily mean temperature.](figures/fig4_observed.pdf){width=100%}

```{=latex}
\needspace{10\baselineskip}
```

| **Average over 1,096 days** | **Observed (°C)** | **Model (°C)** |
|:-----------------------------------------------------------|----------------:|----------------:|
| Daily mean temperature | 27.11 | 27.09 |
| Daily maximum temperature | 31.28 | 31.01 |
| Daily minimum temperature | 23.56 | 23.15 |
| Day–night amplitude (half the daily range) | 3.86 | 3.93 |

: Observed and modeled temperatures (model values: mean of 200 simulated runs).

To test the model on data it had not been fitted to, I refitted it to 2022 and 2023 only and computed its band for 2024 in the same way (Figure 5). Averaged over 20 seeds, 87.8% of the 366 days of 2024 fall inside the band. About half of the missed days fall in January 2024, the coldest period of the three years, when the model does not reach the observed low temperatures.

![Test year. Band of the model fitted to 2022 and 2023 only, over the fitting years (gray) and over 2024 (red), with the observed daily mean temperature.](figures/fig5_test_year.pdf){width=100%}

## Planned methods for steps 2 to 4

### Step 2: MINN trained by moment matching

The MINN of Lenz et al. (2027) is trained with a loss that combines the model equations with the data. For an ordinary differential equation this target is well defined, because the solution is unique for given starting values. For a stochastic differential equation it is not, because every run gives a different path. We will therefore train the network on the mean and variance of the model, following SPINODE (O'Leary et al., 2022).

The network will take as input a start day $t_0$, the state of the model on that day and a time $s$ between 0 and 7 days, and will return the predicted mean $\hat m(t_0,s;w)$ and variance $\hat v(t_0,s;w)$ of the state at $t_0+s$, where $w$ denotes the network's weights. Training will proceed in four stages:

1. Choose start days across 2022–2024 and, for each, the state of the model on that day.
2. From each start day, simulate many paths of the model with Eq. (7) and compute their sample mean $m$ and sample variance $v$ at each day $s=1,\dots,7$.
3. Evaluate the network at the same start days and times.
4. Adjust the weights $w$ by gradient descent to minimize the moment-matching loss, with each term scaled so that means and variances of different sizes count equally,

$$
\mathcal{L}(w)=\sum_{t_0}\sum_{s=1}^{7}\Big[\big(\hat m(t_0,s;w)-m(t_0,s)\big)^2+\big(\hat v(t_0,s;w)-v(t_0,s)\big)^2\Big].
\tag{8}
$$

The model equations and the noise $dW$ enter through the simulated paths of stage 2; where they enter will be documented for each version of the network. The temperature model will serve as the test case, because its mean and variance can be computed exactly. For a linear equation $dX=[a(t)X+b(t)]\,dt+\sigma\,dW$, Itô's formula gives

$$
\frac{dm}{dt}=a(t)\,m+b(t),\qquad \frac{dv}{dt}=2a(t)\,v+\sigma^2 ,
\tag{9}
$$

which holds for Eq. (3) with $a(t)=\omega_m\cos\theta_m/\sin\theta_m-r_m$ and $b(t)=r_m\bar\varepsilon_m\sin\theta_m$, and for the amplitude in Eq. (4) with $a=-r_d$ and $b=r_d\bar\varepsilon_d$. Solving Eq. (9) with the same bound on $|\sin\theta_m|$ as in the simulations gives exact values against which the network will be checked. The network will be evaluated by the root mean square error of its predicted mean and variance, by a regression of its error on the true value (a slope and intercept of zero indicate no bias), and by a two-sample t-test comparing its predictions with the reference values.

### Step 3: stochastic mosquito model

We will use the mosquito part of the model of Vaidya and Wang (2022), without dengue transmission. Its state consists of the number of aquatic mosquitoes $A$ (eggs, larvae and pupae) and the number of adult female mosquitoes $M$; in this subsection $A$ follows the notation of that paper and is not the seasonal temperature component of Eq. (2), and $\theta(T)$ is the development rate of Eq. (1), not the phase of the temperature waves. Four events change the population: new aquatic mosquitoes from egg laying, development from the aquatic to the adult stage, aquatic death and adult death. Their rates are

$$
\lambda_1=k\,\delta(T)\Big(1-\frac{A}{C}\Big)M,\qquad \lambda_2=\theta(T)A,\qquad \lambda_3=\mu_a(T)A,\qquad \lambda_4=\mu_m(T)M,
\tag{10}
$$

where $\delta$, $\theta$, $\mu_a$ and $\mu_m$ are the temperature-dependent egg-laying, development, aquatic death and adult death rates of Vaidya and Wang (2022), and $k=0.5$ (Vaidya & Wang, 2022). The carrying capacity $C$ is set to 10,000; because no mosquito counts exist to estimate it, results will also be reported relative to $C$. The temperature $T$ comes from the stochastic temperature model, so its randomness enters every rate. Random life events will be added with the diffusion approximation (Gillespie, 2000; Allen, 2017), in which each event has its own Wiener process and a noise term equal to the square root of its rate:

$$
\begin{aligned}
dA&=(\lambda_1-\lambda_2-\lambda_3)\,dt+\sqrt{\lambda_1}\,dW_1-\sqrt{\lambda_2}\,dW_2-\sqrt{\lambda_3}\,dW_3,\\
dM&=(\lambda_2-\lambda_4)\,dt+\sqrt{\lambda_2}\,dW_2-\sqrt{\lambda_4}\,dW_4 .
\end{aligned}
\tag{11}
$$

The development event uses the same Wiener process $W_2$ in both equations, because each aquatic mosquito that leaves the aquatic stage becomes an adult. The temperature equations (3)–(4) and the mosquito equations (11) will be solved together with the Euler–Maruyama method, Eq. (7), with a step of one hour. The stochastic model will be checked against the deterministic model of Vaidya and Wang (2022) by switching all random terms off.

### Step 4: final results

The coupled model will be simulated over 2022–2024 with 200 random paths, and the predicted number of adult mosquitoes will be reported with its mean and its 95%, 90% and 85% bands. The effect of temperature randomness will be quantified in three ways:

1. **Comparison with a smooth temperature curve.** The predicted mean will be compared with the single curve that the same model, without any randomness, gives under the smooth temperature profile of Section 5.4.1, outside the periods in which the two mean temperatures differ and the weeks that follow them.
2. **Switching sources of randomness.** The randomness of the daily mean temperature, of the day–night amplitude and of the life events will be switched on and off in turn, to find which source changes the population most.
3. **Sensitivity.** One parameter at a time, including the noise intensities, the temperature amplitudes and the carrying capacity, will be varied, and the time step will be halved to confirm that the results do not depend on it.

Dengue risk, taken as proportional to the number of adult mosquitoes, will be compared with the weekly dengue hospital cases of Dhaka through the timing of the yearly peaks and the correlation between the two series. Since cases depend on more than mosquito numbers, this comparison is approximate and will be reported as such. Finally, the MINN of step 2 will be trained on the coupled model, and its week-ahead predictions will be compared with the simulated mean and variance using the same measures as in step 2.

## Research fields

The project draws on four fields. *Stochastic differential equations* provide the temperature and mosquito models, their estimation and their numerical solution. *Mathematical biology and population dynamics* provide the temperature-dependent mosquito life cycle. *Scientific machine learning* provides the MINN. *Epidemiology and public health* provide the setting: dengue in Dhaka and the use of mosquito predictions to assess risk.

# Software methodology

All computations are written in Python and can be rerun from the raw data. Table 4 lists the main tools for each stage.

| **Stage** | **Task** | **Tools** |
|:------------------------------|:-------------------------------------------------|:--------------------------|
| Data | Read, clean, summarize and plot the temperature and dengue data | pandas, Matplotlib |
| Step 1: temperature model | Fit the model and simulate random paths | NumPy |
| Step 2: MINN | Build, train and test the network | PyTorch, SciPy |
| Step 3: mosquito model | Simulate the temperature-driven mosquito population | NumPy |
| Step 4: final results | Run the comparisons and train the MINN on the mosquito model | NumPy, PyTorch |
| Figures and notebooks | Produce figures and rerun each step | Matplotlib, Jupyter, Google Colab |
| Version control | Record every change and host the code | Git, GitHub |

: Software used at each stage.

The code is organized in one folder per step, each holding its code, a description, its inputs, outputs and checks. All settings are kept in one configuration file. Each model version is a separate module with a fixed interface, so a new temperature model, mosquito model or neural network can be added and selected in the settings without changing the steps. A run script reruns any step whose code, inputs or settings have changed, together with every later step that depends on it, and archives the previous results instead of deleting them. A Jupyter notebook is generated from the code of each step so that it can also be run in Google Colab. Each step follows the same cycle: derive the equations, set the parameters from the data and the literature, simulate, compare with the data or an exact solution, and review the result with the advisor.

# Feasibility

## Resources, data and ethics

The project can be completed with the resources available. All planned computations, including training the networks and simulating several hundred paths of the coupled model, run on a laptop with 32 GB of memory and an NVIDIA RTX 5080 laptop GPU, or in Google Colab, using free and open-source software. The temperature and dengue data for 2022–2024 have been collected and cleaned, and the mosquito parameters are published (Vaidya & Wang, 2022). Only public, aggregated data are used, so no personal or patient information is involved. Step 1 is complete, and the remaining steps are planned for Spring 2027 under the supervision of Prof. Naveen K. Vaidya, with regular meetings to review each step.

## Risks and limitations

The main risk is that no mosquito counts are available for Dhaka, so the predicted mosquito population cannot be compared with observed numbers. The model comparisons of step 4 do not need such data; in addition, the timing of the predicted mosquito peaks will be compared with published larval surveys of Dhaka (Islam et al., 2021) and with the dengue hospital cases.

The study also has four limitations. First, the seasonal drift in Eq. (3) is singular where $\sin\theta_m$ is zero, so it is bounded in the simulations; results for about a month after early April and early October will be interpreted with care. Second, the mosquito rates are taken from Vaidya and Wang (2022) and the carrying capacity is not estimated for Dhaka, so mosquito numbers will be interpreted in relative rather than absolute terms. Third, the temperature model underestimates unusually cold periods, such as January 2024. Fourth, dengue risk is taken as proportional to mosquito numbers, which leaves out the effect of temperature on the virus; the dengue model of step 5 would remove this limitation.

## Development stages

Each stage begins when the previous one is complete and ends with a written description and a review with the advisor.

1. **Stochastic temperature model (completed).** Fitted to the data for 2022–2024 and tested with the 95% band, the comparison with observed daily temperatures and the 2024 test year.
2. **MINN with moment matching.** Complete when the network reproduces the exact mean and variance of the temperature model, Eq. (9), and its error, regression and t-test results are recorded.
3. **Stochastic mosquito model.** Complete when the model runs with the stochastic temperature model and reduces to the deterministic model when all random terms are switched off.
4. **Final results.** Complete when the comparisons, the effect of each source of randomness, the dengue risk and the week-ahead predictions of the MINN for the mosquito model are recorded.
5. **Dengue model (if time allows).** Complete when the dengue model has been compared with the reported hospital cases.

The final report and the journal manuscript will bring the stages together.

## Time budget

Table 5 lists the work completed in Fall 2026 and the plan for Spring 2027, in which the tasks follow one another at 9 hours per week.

```{=latex}
\needspace{6\baselineskip}
```

| **Task** | **Dates** | **Weeks** | **Hours** |
|:----------------------------------------------|:-------------------------------|------:|------:|
| *Fall 2026 (completed)* | | | |
| Topic finding | 21 Aug – 20 Sep 2026 | 4 | — |
| Background and literature review | 21 Sep – 1 Nov 2026 | 6 | — |
| Step 1: temperature model | 2 Nov – 6 Dec 2026 | 5 | — |
| *Spring 2027 (planned)* | | | |
| Step 2: MINN for temperature | 18 Jan – 14 Feb 2027 | 4 | 36 |
| SDSU Student Research Symposium preparation | 15–26 Feb 2027 | 2 | 18 |
| Step 3: mosquito model | 1–21 Mar 2027 | 3 | 27 |
| Step 4: final results | 22–28 Mar and 5–18 Apr 2027 | 3 | 27 |
| Paper, report and presentation | 19 Apr – 2 May 2027 | 2 | 18 |
| **Spring 2027 total** | | **14** | **126** |
| Step 5: dengue model (if time allows) | — | — | — |

: Time budget. Spring break (29 March – 2 April 2027) falls within step 4.

```{=latex}
\needspace{16\baselineskip}
```

## Gantt chart

Table 6 shows the same plan month by month.

| **Task** | **Aug** | **Sep** | **Oct** | **Nov** | **Dec** | **Jan** | **Feb** | **Mar** | **Apr** | **May** |
|:----------------------------------|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Topic finding | ■ | ■ | | | | | | | | |
| Background and literature review | | ■ | ■ | | | | | | | |
| Step 1: temperature model | | | | ■ | ■ | | | | | |
| Step 2: MINN for temperature | | | | | | ■ | ■ | | | |
| Symposium preparation | | | | | | | ■ | | | |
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

Directorate General of Health Services (DGHS). (2022–2024). *Daily dengue situation press releases* [Press releases]. Ministry of Health and Family Welfare, Bangladesh. https://dghs.gov.bd

El Moustaid, F., & Johnson, L. R. (2019). Modeling temperature effects on population density of the dengue mosquito *Aedes aegypti*. *Insects*, 10(11), 393. https://doi.org/10.3390/insects10110393

Gillespie, D. T. (2000). The chemical Langevin equation. *The Journal of Chemical Physics*, 113(1), 297–306. https://doi.org/10.1063/1.481811

Hasan, M. N., Khalil, I., Chowdhury, M. A. B., et al. (2024). Two decades of endemic dengue in Bangladesh (2000–2022): Trends, seasonality, and impact of temperature and rainfall patterns on transmission dynamics. *Journal of Medical Entomology*, 61(2), 345–353. https://doi.org/10.1093/jme/tjae001

Hasan, M. N., Rahman, M., Uddin, M., et al. (2025). The 2023 fatal dengue outbreak in Bangladesh highlights a paradigm shift of geographical distribution of cases. *Epidemiology and Infection*, 153, e3. https://doi.org/10.1017/S0950268824001791

Higham, D. J. (2001). An algorithmic introduction to numerical simulation of stochastic differential equations. *SIAM Review*, 43(3), 525–546. https://doi.org/10.1137/S0036144500378302

Islam, M. Z., Rutherford, S., Phung, D., et al. (2018). Correlates of climate variability and dengue fever in two metropolitan cities in Bangladesh. *Cureus*, 10(10), e3398. https://doi.org/10.7759/cureus.3398

Islam, S., Haque, C. E., Hossain, S., & Hanesiak, J. (2021). Climate variability, dengue vector abundance and dengue fever cases in Dhaka, Bangladesh: A time-series study. *Atmosphere*, 12(7), 905. https://doi.org/10.3390/atmos12070905

Kloeden, P. E., & Platen, E. (1992). *Numerical solution of stochastic differential equations*. Springer. https://doi.org/10.1007/978-3-662-12616-5

Lambrechts, L., Paaijmans, K. P., Fansiri, T., et al. (2011). Impact of daily temperature fluctuations on dengue virus transmission by *Aedes aegypti*. *Proceedings of the National Academy of Sciences*, 108(18), 7460–7465. https://doi.org/10.1073/pnas.1101377108

Lenz, P., Gan, G., Wang, F.-B., & Vaidya, N. K. (2027). Math-model informed neural network (MINN) for reproduction number of infectious diseases. *Journal of Computational and Applied Mathematics*, 493, 118135. https://doi.org/10.1016/j.cam.2026.118135

Liu-Helmersson, J., Stenlund, H., Wilder-Smith, A., & Rocklöv, J. (2014). Vectorial capacity of *Aedes aegypti*: Effects of temperature and implications for global dengue epidemic potential. *PLoS ONE*, 9(3), e89783. https://doi.org/10.1371/journal.pone.0089783

Lu, L., Meng, X., Mao, Z., & Karniadakis, G. E. (2021). DeepXDE: A deep learning library for solving differential equations. *SIAM Review*, 63(1), 208–228. https://doi.org/10.1137/19M1274067

Mordecai, E. A., Cohen, J. M., Evans, M. V., et al. (2017). Detecting the impact of temperature on transmission of Zika, dengue, and chikungunya using mechanistic models. *PLoS Neglected Tropical Diseases*, 11(4), e0005568. https://doi.org/10.1371/journal.pntd.0005568

O'Leary, J., Paulson, J. A., & Mesbah, A. (2022). Stochastic physics-informed neural ordinary differential equations. *Journal of Computational Physics*, 468, 111466. https://doi.org/10.1016/j.jcp.2022.111466

Rahman, K. M., Sharker, Y., Rumi, R. A., et al. (2020). An association between rainy days with clinical dengue fever in Dhaka, Bangladesh: Findings from a hospital based study. *International Journal of Environmental Research and Public Health*, 17(24), 9506. https://doi.org/10.3390/ijerph17249506

Raissi, M., Perdikaris, P., & Karniadakis, G. E. (2019). Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations. *Journal of Computational Physics*, 378, 686–707. https://doi.org/10.1016/j.jcp.2018.10.045

Sharmin, S., Glass, K., Viennet, E., & Harley, D. (2015). Interaction of mean temperature and daily fluctuation influences dengue incidence in Dhaka, Bangladesh. *PLoS Neglected Tropical Diseases*, 9(7), e0003901. https://doi.org/10.1371/journal.pntd.0003901

Vaidya, N. K., Li, X., & Wang, F.-B. (2019). Impact of spatially heterogeneous temperature on the dynamics of dengue epidemics. *Discrete and Continuous Dynamical Systems – Series B*, 24(1), 321–349. https://doi.org/10.3934/dcdsb.2018099

Vaidya, N. K., & Wang, F.-B. (2022). Persistence of mosquito vector and dengue: Impact of seasonal and diurnal temperature variations. *Discrete and Continuous Dynamical Systems – Series B*, 27(1), 393–420. https://doi.org/10.3934/dcdsb.2021048

Viet Cuong, D., Lalić, B., Petrić, M., Thanh Binh, N., & Roantree, M. (2024). Adapting physics-informed neural networks to improve ODE optimization in mosquito population dynamics. *PLoS ONE*, 19(12), e0315762. https://doi.org/10.1371/journal.pone.0315762

World Health Organization. (2025, August 21). *Dengue and severe dengue* [Fact sheet]. https://www.who.int/news-room/fact-sheets/detail/dengue-and-severe-dengue
:::

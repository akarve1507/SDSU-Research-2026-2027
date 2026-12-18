---
title: "Data-Driven Stochastic Mosquito Dynamic Model for Predicting Dengue Risk"
date: "17 December 2026"
toc: true
toc-depth: 2
---

\newpage\pagenumbering{arabic}

# Abstract {-}

Dengue is transmitted mainly by *Aedes aegypti* mosquitoes, whose development, survival and reproduction depend nonlinearly on temperature. In Dhaka, Bangladesh, temperature varies at random both across seasons and from day to day, yet mechanistic mosquito models usually drive the life cycle with a constant or a smooth periodic temperature curve. Because the mosquito rates are nonlinear, the average of a rate over a fluctuating temperature differs from the rate at the average temperature, so a model without temperature randomness can give a biased mosquito population. We propose a Math-model Informed Neural Network (MINN) framework for data-driven stochastic modeling of temperature and mosquito dynamics in Dhaka, as a step toward predicting dengue risk. A stochastic differential equation model of daily temperature, fitted to observed data, will drive a stochastic model of aquatic and adult female mosquitoes in which every life event carries its own demographic noise. A MINN trained by moment matching will learn the mean and variance of these stochastic models, and the predicted mosquito population, taken as proportional to dengue risk, will be compared with predictions under a smooth temperature curve. As preliminary work, I fitted the temperature model to the daily temperature of Dhaka from 1 January 2022 to 31 December 2024. The observed daily mean temperature lies inside the model's 95% band on 93.2% of the days, and the complete model reproduces the observed average daily mean, maximum and minimum temperatures to within 0.5 °C. If time allows, the framework will be extended to a full dengue transmission model.

# Introduction

Mosquito-borne diseases are closely tied to climate. Their vectors are small ectotherms whose body temperature follows that of their surroundings, so the weather a mosquito experiences sets the pace of its development, its survival and its contact with people. Dengue, transmitted mainly by *Aedes aegypti* (Mordecai et al., 2017), is among the most widespread of these diseases. About half of the world's population now lives at risk of infection, and the number of cases reported to the World Health Organization rose from about half a million in 2000 to 14.6 million in 2024. Part of this rise reflects better surveillance, but the disease has also spread to more than 100 countries and caused more than 12,000 reported deaths in 2024 (World Health Organization [WHO], 2025). Its history is one of adaptation: the virus moved from a forest cycle among non-human primates into human populations and became established in cities (Vasilakis et al., 2011).

In Bangladesh the burden has grown rapidly. Dengue was reported there every year from 2000 to 2022, with a rising trend and a seasonal pattern tied to temperature and rainfall (Hasan et al., 2024). The outbreak of 2023, with 321,179 reported cases and 1,705 deaths, was the largest in the country's history (Hasan et al., 2025). Dhaka, its capital and one of the most densely populated cities in the world, provides the setting for this work. Over the three years from 2022 to 2024, the daily press releases of the Directorate General of Health Services (DGHS, 2022–2024) recorded 188,187 dengue hospital cases in the city, with a wave in the second half of each year and a peak of 8,059 cases in a single week of July 2023 (Figure 1).

![Daily temperature in Dhaka (top) and weekly dengue hospital cases (bottom), 1 January 2022 to 31 December 2024. Gray bars mark weeks with missing days. Sources: historical weather records for Dhaka and DGHS press releases.](figures/fig1_data.pdf){width=100%}

The connection between weather and these epidemics runs through the biology of the mosquito. Egg laying, development from egg to adult, survival at each stage and the time the virus needs to mature inside the mosquito all depend on temperature, and each of them responds in its own nonlinear way (Mordecai et al., 2017; Vaidya and Wang, 2022). Because these responses are curved rather than straight, the mosquito population depends not only on how warm a place is on average but also on how its temperature varies. Laboratory experiments have shown exactly this: mosquitoes reared under fluctuating temperatures differ in survival, development and infection from mosquitoes reared at the same constant mean (Lambrechts et al., 2011; Carrington et al., 2013). The temperature of a real city fluctuates in a way no laboratory schedule reproduces. In Dhaka it follows a clear seasonal cycle, yet it also departs from that cycle at random, by different amounts each year and each day; between 2022 and 2024 the daily mean ranged from 14.1 °C to 33.8 °C. Figure 1 also makes clear that dengue cases do not simply track temperature. The signal is filtered through the mosquito life cycle, with its delays and its own randomness.

Mathematical models are the natural tool for following this signal, but so far they have treated the mosquito life cycle and the randomness of temperature separately. Mechanistic mosquito models describe the life cycle in detail but drive it with a constant or smoothly periodic temperature, whereas stochastic models of daily temperature, developed for weather risk, describe the random fluctuations in detail but, to our knowledge, have not been connected to a biological population. In this proposal we bring the two together. We will fit a stochastic model of daily temperature to the data of Dhaka, use it to drive a stochastic model of the mosquito population that also carries the randomness of births and deaths, and train a Math-model Informed Neural Network on these models so that the mean and spread of the population can be predicted efficiently. Comparing the result with a model driven by a smooth temperature curve will show how much temperature randomness matters for the mosquito population, and hence for dengue risk, in a city where dengue is a major public-health problem.

The remainder of the proposal is organized as follows. Section 2 states the problem and the proposed solution, and Section 3 sets out the objectives. Section 4 explains why the work is needed. Section 5 reviews the literature, describes the data and presents the preliminary results and the planned methods. Sections 6 and 7 cover the software and the feasibility of the plan.

# Problem statement and proposed solution

Mechanistic models of mosquito populations represent temperature as a constant, a seasonal mean or a smooth periodic function (Mordecai et al., 2017; Vaidya and Wang, 2022). These representations capture the average seasonal cycle but leave out the random component of real temperature, both across seasons and from day to day. Statistical studies of dengue in Dhaka, on the other hand, relate weather variables to case counts through regression and time-series models, but they do not represent the mosquito life cycle (Sharmin et al., 2015; Islam et al., 2021). Between these two lines of work lies an unanswered question: how much does random variation in temperature change the mosquito population of a city such as Dhaka? To our knowledge, no study has addressed it.

::: {.keybox title="Problem statement"}
Current mosquito population models ignore the random variation of temperature across seasons and from day to day, so its effect on the mosquito population of Dhaka is unknown.
:::

::: {.keybox title="Research question"}
How does random variation in temperature, across seasons and from day to day, change the mosquito population in Dhaka?
:::

We propose to answer this question with the framework shown in Figure 2. Its first component is a stochastic differential equation (SDE) model of daily temperature, fitted to the observed temperatures of Dhaka, whose solutions are possible temperature histories with the same statistical properties as the data. These temperature paths will drive the second component, a stochastic model of aquatic and adult female mosquitoes. Because every mosquito rate is a function of temperature, the randomness of temperature enters the mosquito model directly; in addition, each life event (egg laying, development and death) contributes demographic noise of its own. The third component is a Math-model Informed Neural Network (MINN), which will learn these stochastic models by matching their mean and variance, so that predictions can be produced quickly while remaining consistent with the underlying equations. The output is the predicted mosquito population of Dhaka, with its mean and spread. Since more dengue-carrying mosquitoes imply a higher chance of transmission, we will take the dengue risk to be proportional to the predicted mosquito population. Comparing these predictions with those of the same model driven by a smooth temperature curve will isolate the effect of temperature randomness. If time allows, a full dengue transmission model will be added.

![The proposed framework. The stochastic temperature model drives the stochastic mosquito model, a MINN learns both models by moment matching, and the predicted mosquito population gives the dengue risk.](figures/fig2_framework.pdf){width=100%}

# Objectives (general and specific)

## General objective

::: {.keybox title=""}
To show how random variation in temperature, across seasons and from day to day, changes the predicted mosquito population and dengue risk in Dhaka.
:::

## Specific objectives

The work is organized in five steps, one for each specific objective.

1. **Temperature model.** Develop a stochastic temperature model for Dhaka, fitted to daily data from 2022 to 2024, with a seasonal component in sine–cosine form and random components, and validate it against the observed temperatures.
2. **MINN.** Build a MINN that learns the stochastic models by moment matching. It will first be trained on the temperature model (step 2) and then extended to the temperature-driven mosquito model once that model is built (step 4).
3. **Mosquito model.** Build a stochastic model of aquatic and adult female mosquitoes, driven by the random temperature and by random life events, without dengue transmission.
4. **Final results.** Predict the mosquito population and the dengue risk, and quantify how much the temperature randomness changes them, by comparison with a smooth temperature curve and by switching each source of randomness on and off.
5. **Extension, if time allows.** Build a full dengue transmission model and compare it with the dengue hospital cases of Dhaka.

The expected outcomes are a stochastic temperature model fitted and validated for Dhaka, a MINN trained by moment matching, a temperature-driven stochastic mosquito model, and a quantitative estimate of how much each source of randomness changes the predicted mosquito population and dengue risk. These outcomes will be reported in the final project report and prepared as a journal manuscript.

```{=latex}
\needspace{8\baselineskip}
```

# Justification and importance

## Justification

The case for including temperature randomness rests on a simple mathematical fact. If a rate $f(T)$ is a nonlinear function of temperature and $T$ fluctuates, then in general $\mathbb{E}[f(T)]\neq f(\mathbb{E}[T])$, an inequality that has a definite sign whenever $f$ is convex or concave (Jensen's inequality). A model driven by the average temperature therefore misestimates the average value of every nonlinear rate. The development rate of aquatic mosquitoes into adults in the model of Vaidya and Wang (2022) illustrates the size of the effect:

$$
\theta(T)=\varepsilon_\theta+a_{0\theta}\,T\,(T-a_{1\theta})\sqrt{a_{2\theta}-T},
\tag{1}
$$

with $a_{0\theta}=8.044\times10^{-5}$, $a_{1\theta}=11.386$, $a_{2\theta}=40.1461$ and $\varepsilon_\theta=10^{-6}$. At the mean temperature of Dhaka, 27.11 °C, Eq. (1) gives $\theta=0.124$ per day. If the temperature were instead 20.11 °C for half of the time and 34.11 °C for the other half, with the same mean, the rate would be 0.063 and 0.153 per day, with an average of 0.108 per day, about 13% lower. Laboratory studies show that such effects occur in practice: daily temperature fluctuations alter the survival, development and infection of *Aedes aegypti* even when the mean temperature is unchanged (Lambrechts et al., 2011; Carrington et al., 2013), and vectorial capacity depends on the daily temperature range as well as on the mean (Liu-Helmersson et al., 2014). A mosquito model driven only by a smooth temperature curve can therefore give a biased estimate of the mosquito population. A model that retains the random variation will show how large this bias is and how wide the range of likely mosquito numbers can be.

## Importance

The work matters first for public health. Bangladesh had its worst dengue year on record in 2023 (Hasan et al., 2025), and Dhaka carries a large share of its cases. Predictions of the mosquito population and of dengue risk that come with a quantified uncertainty could help the city plan mosquito control before cases rise, and could later support an early-warning system. Because the framework needs only daily temperature data, which are recorded almost everywhere, it could also be adapted to other cities after a city-specific temperature fit.

The work also matters for methods. To our knowledge, it will be the first to connect a stochastic temperature model, of the kind developed for weather derivatives, to a stochastic mosquito population model, so that both environmental and demographic randomness are represented explicitly. It will also extend the MINN, so far used for deterministic disease models, to stochastic models through moment matching. A trained network of this kind provides fast predictions of the mean and spread that remain consistent with the underlying mathematics, which is valuable whenever many random paths would otherwise be needed.

# Problem background

## What is known

The link between climate and dengue in Bangladesh has been studied mainly with statistical methods. Sharmin et al. (2015) showed with time-series regression that the interaction between mean temperature and daily temperature fluctuation influences dengue incidence in Dhaka, with high mean temperatures and small fluctuations associated with more cases about one month later. Other studies related monthly temperature, rainfall and humidity to dengue cases in Dhaka and nationally (Islam et al., 2018; Rahman et al., 2020; Hasan et al., 2024), and Islam et al. (2021) related climate to mosquito larval indices and then to dengue cases. These studies establish associations, but they do not represent the mosquito population or the mechanisms through which temperature acts.

Laboratory and trait-based studies supply these mechanisms. Mordecai et al. (2017) assembled thermal response curves for the traits of *Aedes* mosquitoes and showed that transmission of dengue, Zika and chikungunya is possible between about 18 and 34 °C and peaks at 26–29 °C. Experiments in which the temperature fluctuated around a fixed mean showed that the fluctuation itself changes mosquito survival, development and infection (Lambrechts et al., 2011; Carrington et al., 2013). These results concern individual traits under controlled conditions. They do not show how temperature fluctuations, as they occur in a real city over several years, change the size and timing of the mosquito population.

```{=latex}
\needspace{6\baselineskip}
```

## Previous approaches and how this work will overcome them

Our plan builds on three bodies of mechanistic and computational work, summarized in Table 1.

| **Part** | **Starting point** | **Drawback** | **How we will overcome it** |
|:----------------|:-------------------------------|:-------------------------------|:-------------------------------|
| Mosquito model | Vaidya and Wang (2022): temperature-dependent rates for each life stage of *Aedes aegypti* | Temperature is a deterministic seasonal and diurnal profile, and the population has no demographic noise | Drive the model with a stochastic temperature model and add demographic noise for each life event (Allen, 2017) |
| Random temperature | Alaton et al. (2002); Benth and Šaltytė-Benth (2005): a deterministic seasonal mean plus a mean-reverting (Ornstein–Uhlenbeck) component | Developed for weather derivatives; not fitted to Dhaka or linked to mosquito dynamics | Fit the model to the daily data of Dhaka in sine–cosine form and use it to drive the mosquito model |
| Neural network | Lenz et al. (2027): the MINN, trained with the model equations and the data | Not yet applied to stochastic temperature or mosquito models | Train the MINN by moment matching, as in SPINODE (O'Leary et al., 2022) |

: Previous approaches, their drawbacks and how this work will overcome them.

*Temperature-driven mosquito models.* Vaidya and Wang (2022) developed a mosquito and dengue model in which every rate depends on temperature, and represented temperature as the sum of a seasonal and a diurnal sine wave. They derived threshold conditions for the persistence of the mosquito population under these periodic conditions. Related work let temperature vary in space (Vaidya et al., 2019) or compared stage-structured mosquito models with field abundance data (El Moustaid and Johnson, 2019). In all of these models temperature is deterministic: the same temperature profile is repeated every year, and the population itself evolves without demographic noise.

*Stochastic temperature models.* In the finance and weather literature, daily temperature is commonly modeled as a deterministic seasonal mean plus a mean-reverting random component of Ornstein–Uhlenbeck type (Alaton et al., 2002), with extensions to seasonal volatility and non-Gaussian noise (Benth and Šaltytė-Benth, 2005). These models reproduce the persistence and variability of observed temperatures well, but they were designed for pricing weather derivatives and have not been fitted to Dhaka or used to drive a biological population model.

*Stochastic population models.* Demographic randomness in small or fluctuating populations is usually represented by continuous-time Markov chains or by their diffusion approximations, stochastic differential equations in which each event contributes a noise term whose variance equals its rate (Gillespie, 2000; Allen, 2017). This approach has been widely used for epidemic models but, as far as we know, not for a mosquito population driven by a random temperature.

*Equation-informed neural networks.* Physics-informed neural networks add the governing differential equations to the training loss of a neural network (Raissi et al., 2019; Lu et al., 2021), and Lenz et al. (2027) developed the MINN on this principle for infectious disease models. The only equation-guided network for a mosquito population that we found was trained with deterministic inputs (Viet Cuong et al., 2024). For an SDE, however, every realization is different, so a loss that enforces the equation along a single path has no unique target. O'Leary et al. (2022) resolved this difficulty with SPINODE, which trains the network by matching the mean and covariance of the stochastic states rather than individual paths.

This work will address each of the drawbacks above within one temperature-driven stochastic mosquito model.

## Data

I used two data sources covering 1 January 2022 to 31 December 2024 (1,096 days), shown in Figure 1. Historical daily weather records for Dhaka provide the daily mean, maximum and minimum temperature, with no missing days; I converted them from degrees Fahrenheit to degrees Celsius. These data are used in steps 1–4. The DGHS press releases provide the daily number of dengue hospital cases in Dhaka over the same period, with values missing on eight days (11 January 2023, 16 February 2023 and 18–23 July 2024). These are cases reported by hospitals, not all infections, and they will be used to check the predicted dengue risk and, if time allows, the full dengue model. No mosquito counts are available for Dhaka, so the mosquito predictions will be assessed through model comparisons and against the dengue data. The year 2024 is also held out as a test year for the temperature model (Section 5.4.4).

## Preliminary results: the stochastic temperature model

### Model formulation

Time $t$ is measured in days, with $t=0$ on 1 January 2022. Following and extending the temperature profile of Vaidya and Wang (2022), we write the temperature as the sum of a long-term mean $T_m$, a seasonal component $A(t)$ and a day–night component $B(t)$:

$$
T(t)=T_m+A(t)+B(t),\qquad A(t)=\varepsilon_m(t)\sin\theta_m(t),\qquad B(t)=\varepsilon_d(t)\sin\theta_d(t),
\tag{2}
$$

where $\theta_m(t)=\omega_m(t+\phi_m)$ with $\omega_m=2\pi/365$, and $\theta_d(t)=2\pi(t+\phi_d)$. In the deterministic profile of Vaidya and Wang (2022) the amplitudes $\varepsilon_m$ and $\varepsilon_d$ are constant. We instead let them vary and revert toward their averages, $d\varepsilon_m=r_m(\bar\varepsilon_m-\varepsilon_m)\,dt$. Applying the product rule to $A=\varepsilon_m\sin\theta_m$, substituting $\varepsilon_m=A/\sin\theta_m$ and adding a random forcing gives the SDE for the seasonal component,

$$
dA=\Big[r_m\bar\varepsilon_m\sin\theta_m-r_mA+\omega_m\,A\,\frac{\cos\theta_m}{\sin\theta_m}\Big]dt+\sigma_m\,dW_m ,
\tag{3}
$$

where $W_m$ is a standard Wiener process. The day–night component is simulated through its amplitude,

$$
d\varepsilon_d=r_d(\bar\varepsilon_d-\varepsilon_d)\,dt+\sigma_d\,dW_d,\qquad B=\varepsilon_d\sin\theta_d ,
\tag{4}
$$

with $W_d$ independent of $W_m$. Equation (3) is linear in $A$, so it can be solved with an integrating factor. Between consecutive zeros of $\sin\theta_m$,

$$
A(t)=\sin\theta_m(t)\Big[\frac{A(0)}{\sin\theta_m(0)}e^{-r_mt}+\bar\varepsilon_m\big(1-e^{-r_mt}\big)+\sigma_m\int_0^t\frac{e^{-r_m(t-s)}}{\sin\theta_m(s)}\,dW_m(s)\Big].
\tag{5}
$$

Two consequences of Eqs. (3) and (5) shape the rest of the work. First, the stochastic integral has zero mean, so after the initial transient $\mathbb{E}[A(t)]=\bar\varepsilon_m\sin\theta_m(t)$, and the mean temperature of the model equals the smooth profile of Vaidya and Wang (2022), $\mathbb{E}[T(t)]=T_m+\bar\varepsilon_m\sin\theta_m(t)+\bar\varepsilon_d\sin\theta_d(t)$. Differences between the mosquito populations produced by the stochastic and the smooth temperature models can therefore be attributed to the randomness rather than to a different average climate, apart from the short periods around the zeros of $\sin\theta_m$ discussed next. Second, the coefficient of $A$ in the drift, $a(t)=\omega_m\cot\theta_m-r_m$, changes sign at each zero of $\sin\theta_m$, near early April and early October. It is strongly negative just before a zero, which damps the deviations of $A$ from its mean, and strongly positive just after, which amplifies them. The variance of $A$ therefore shrinks before these dates and grows after them, and the drift becomes singular at the zeros themselves. This is why the drift is bounded in the simulations and why the model's band narrows and then widens around early April and early October.

### Parameter estimation

I estimated the parameters from the daily data. $T_m$ is the average of the daily mean temperatures. For each year I fitted a sine wave with a one-year period by least squares; $\bar\varepsilon_m$ is the average of the three yearly amplitudes (4.31, 4.26 and 5.06 °C), and $\phi_m$ is the phase of the wave fitted to all three years. The reversion rate $r_m$ and the noise intensity $\sigma_m$ were obtained by regression on the one-day increments of the discretized Eq. (3), with $A_i=T_i-T_m$:

$$
\begin{aligned}
Y_i&=A_{i+1}-A_i-\omega_m A_i\frac{\cos\theta_m(t_i)}{\sin\theta_m(t_i)},\qquad X_i=\bar\varepsilon_m\sin\theta_m(t_i)-A_i,\\
r_m&=\frac{\sum X_iY_i}{\sum X_i^2},\qquad \sigma_m=\mathrm{SD}(Y_i-r_mX_i).
\end{aligned}
\tag{6}
$$

Days with $|\sin\theta_m|<0.1$ were excluded because the drift is singular there; 1,026 of the 1,095 one-day pairs were used. The day–night amplitude was taken as half the daily range, $\varepsilon_{d,i}=(T^{\max}_i-T^{\min}_i)/2$; its average gives $\bar\varepsilon_d$, and $r_d$ and $\sigma_d$ were obtained by the same type of regression. Because the data contain no hourly values, the daily maximum was assumed to occur at 3 p.m. ($\phi_d=0.625$ day). Table 2 lists the fitted values.

```{=latex}
\needspace{13\baselineskip}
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

: Fitted parameters of the temperature model (2022–2024).

### Numerical simulation

I solved the model numerically with the Euler–Maruyama method (Kloeden and Platen, 1992; Higham, 2001). For an SDE $dX=f(X,t)\,dt+g(X,t)\,dW$ the scheme advances the solution by

$$
X_{n+1}=X_n+f(X_n,t_n)\,\Delta t+g(X_n,t_n)\sqrt{\Delta t}\;\xi_n,\qquad \xi_n\sim\mathcal{N}(0,1).
\tag{7}
$$

The daily mean temperature $T_m+A$ (the day–night component averages out over a day) was simulated with a step of one day after a one-year warm-up, and the day–night amplitude $\varepsilon_d$ with a step of one hour. In the drift of Eq. (3), $|\sin\theta_m|$ was bounded below by 0.1. Each simulated path is one possible weather history with the statistical properties of the fitted model.

### Model validation

For each day, the 2.5th and 97.5th percentiles of 200 simulated paths define the model's 95% band (Figure 3). I repeated the procedure with 20 random seeds. On average over the seeds, the observed daily mean temperature lies inside the band on 93.2% of the 1,096 days (standard deviation 0.34 percentage points), close to the nominal 95%. As explained in Section 5.4.1, the band narrows and then widens around early April and early October.

![The model's 95% band (2.5th to 97.5th percentiles of 200 simulated paths, one random seed) and the observed daily mean temperature of Dhaka.](figures/fig3_band.pdf){width=100%}

Figure 4 compares the complete model, including the day–night component computed every hour, with the observed daily temperature range. The model reproduces both the seasonal cycle and the size of the daily range. Averaged over the 1,096 days and over 200 random runs, the model's daily mean, maximum and minimum temperatures and its day–night amplitude are within 0.5 °C of the observed values (Table 3).

![The complete model (one random run, hourly values; the band spans the lowest to the highest hourly value of each day) against the observed daily range and daily mean temperature.](figures/fig4_observed.pdf){width=100%}

```{=latex}
\needspace{10\baselineskip}
```

| **Average over 1,096 days** | **Observed (°C)** | **Model (°C)** |
|:-----------------------------------------------------------|----------------:|----------------:|
| Daily mean temperature | 27.11 | 27.09 |
| Daily maximum temperature | 31.28 | 31.01 |
| Daily minimum temperature | 23.56 | 23.15 |
| Day–night amplitude (half the daily range) | 3.86 | 3.93 |

: Observed and modeled temperatures (model values: mean of 200 random runs).

Finally, to test the model on data it had not seen, I refitted it to 2022 and 2023 only and computed the band for 2024 in the same way (Figure 5). On average over 20 seeds, 87.8% of the 366 days of 2024 fall inside the predicted band. About half of the missed days occur during a cold spell in January 2024, the coldest period of the three years, which the model underestimates.

![Test year. Band of the model fitted to 2022 and 2023 only (gray) and the band it predicts for 2024 (red shading), with the observed daily mean temperature.](figures/fig5_test_year.pdf){width=100%}

## Planned methods for steps 2 to 4

### Step 2: MINN with moment matching

The standard MINN loss enforces the model equation at collocation points together with a fit to the data (Lenz et al., 2027). This is appropriate for an ordinary differential equation, which has a unique solution for given initial conditions, but not for an SDE, whose realizations differ from one another. We will therefore train the network on the statistical moments of the model rather than on individual paths, following SPINODE (O'Leary et al., 2022). The procedure has four stages. First, the mean $m(t_k)$ and variance $v(t_k)$ of the state are estimated at times $t_k$. Second, a neural network with parameters $w$ represents the part of the model to be learned. Third, the randomness is propagated through the model equations to obtain the predicted mean $\hat m(t_k;w)$ and variance $\hat v(t_k;w)$. Fourth, the parameters are found by gradient descent to minimize the moment-matching loss

$$
\mathcal{L}(w)=\sum_{k}\Big[\big(\hat m(t_k;w)-m(t_k)\big)^2+\big(\hat v(t_k;w)-v(t_k)\big)^2\Big].
\tag{8}
$$

The temperature model offers a natural test case. For a linear SDE $dX=[a(t)X+b(t)]\,dt+\sigma\,dW$, Itô's formula gives closed equations for the mean and variance,

$$
\frac{dm}{dt}=a(t)\,m+b(t),\qquad \frac{dv}{dt}=2a(t)\,v+\sigma^2 ,
\tag{9}
$$

which for Eq. (3) hold with $a(t)=\omega_m\cot\theta_m-r_m$ and $b(t)=r_m\bar\varepsilon_m\sin\theta_m$, and for Eq. (4) with $a=-r_d$ and $b=r_d\bar\varepsilon_d$. With the same lower bound on $|\sin\theta_m|$ as in the simulations, Eq. (9) provides exact reference moments against which the network can be checked. The mosquito model is nonlinear, and its moment equations do not close, so in step 4 the moments will be estimated from simulated paths, which is precisely the setting for which moment matching was designed. A further question concerns the data moments: SPINODE estimates them from many repeated trajectories, whereas Dhaka provides a single temperature series. We will estimate them over moving windows of days and test the sensitivity of the results to the window length. Every stage of the network, including where the model equations and the noise $dW$ enter, will be documented. The network will be evaluated by the root mean square error against the exact or simulated moments and against the data, by a regression of the error on the true value (a slope and intercept of zero indicate no bias), and by a two-sample t-test comparing the network's predictions with the simulated values.

### Step 3: the stochastic mosquito model

We will use the mosquito part of the model of Vaidya and Wang (2022), with aquatic mosquitoes $A$ (eggs, larvae and pupae) and adult female mosquitoes $M$, and without dengue transmission. Following the notation of that paper, in this subsection $A$ denotes a number of mosquitoes rather than the seasonal temperature component of Eq. (2). Four events change the population: recruitment of new aquatic mosquitoes, development from the aquatic to the adult stage, aquatic death and adult death. Their rates are

$$
\lambda_1=k\,\delta(T)\Big(1-\frac{A}{C}\Big)M,\qquad \lambda_2=\theta(T)A,\qquad \lambda_3=\mu_a(T)A,\qquad \lambda_4=\mu_m(T)M,
\tag{10}
$$

where $\delta$, $\theta$, $\mu_a$ and $\mu_m$ are the temperature-dependent egg-laying, development and death rates of Vaidya and Wang (2022) and $k=0.5$ (Vaidya and Wang, 2022). The carrying capacity is set to $C=10{,}000$; because no mosquito counts exist to fix it, results will also be reported relative to $C$. The temperature $T$ is supplied by the stochastic temperature model, so its randomness enters every rate. Demographic noise is added with the diffusion approximation of Allen (2017), in which each event receives an independent Wiener process and a noise term equal to the square root of its rate (Gillespie, 2000):

$$
\begin{aligned}
dA&=(\lambda_1-\lambda_2-\lambda_3)\,dt+\sqrt{\lambda_1}\,dW_1-\sqrt{\lambda_2}\,dW_2-\sqrt{\lambda_3}\,dW_3,\\
dM&=(\lambda_2-\lambda_4)\,dt+\sqrt{\lambda_2}\,dW_2-\sqrt{\lambda_4}\,dW_4 .
\end{aligned}
\tag{11}
$$

The development event appears in both equations with the same Wiener process, because one aquatic mosquito leaving the aquatic stage becomes one adult. The temperature equations (3)–(4) and the mosquito equations (11) will be solved together with the Euler–Maruyama method, Eq. (7), with a step of one hour.

### Step 4: final results

In step 4 the MINN of step 2 will be extended to the temperature-driven mosquito model, and 200 random paths of the full model will be simulated. We will report the predicted adult mosquito population with its 95%, 90% and 85% bands. The dengue risk will be taken as proportional to the predicted adult population and compared with the weekly dengue hospital cases of Dhaka, using the timing of the yearly peaks (in weeks) and the correlation between the predicted risk and the cases. Because cases are not exactly proportional to mosquitoes, this comparison is approximate, and it will be reported as such.

The effect of temperature randomness will be quantified in four ways. We will compare the predictions with those of the same model driven by the smooth temperature profile, which, by Eq. (5), has the same mean temperature outside the short periods around the zeros of $\sin\theta_m$. We will switch each source of randomness (the daily mean temperature, the day–night amplitude and the mosquito events) on and off to identify the most influential one. We will vary one parameter at a time, including the noise intensities, the wave amplitudes and the carrying capacity, to measure the sensitivity of the population. Finally, we will confirm that halving the time step does not change the results.

## Research fields

The project lies at the intersection of four fields. The random temperature and mosquito models, their estimation and their numerical solution draw on *stochastic differential equations*. The temperature-dependent life cycle comes from *mathematical biology and population dynamics*, and the MINN from *scientific machine learning*. *Epidemiology and public health* supply the setting: dengue in Dhaka, its reported hospital cases and the use of mosquito predictions to assess risk.

# Software methodology

All steps are implemented in Python and can be rerun from the raw data. Table 4 lists the tools used at each stage of the work.

| **Stage** | **Task** | **Tools** |
|:------------------------------|:-------------------------------------------------|:--------------------------|
| Data | Read, clean, summarize and visualize the daily temperature and dengue data | pandas, Matplotlib |
| Step 1: temperature model | Fit the model and simulate many random paths | NumPy |
| Step 2: MINN | Build and train the neural network and test its predictions | PyTorch, SciPy |
| Step 3: mosquito model | Simulate the temperature-driven aquatic and adult populations | NumPy |
| Step 4: final results | Extend the MINN, predict the mosquito population and estimate the dengue risk | NumPy, PyTorch |
| Figures and notebooks | Produce the figures and rerun each step | Matplotlib, Jupyter, Google Colab |
| Version control | Record every change and host the project | Git, GitHub |

: Software used at each stage of the work.

The computations run on a laptop (HP Omen 16 Max, 32 GB RAM, NVIDIA RTX 5080 laptop GPU) or in Google Colab. The code is organized in one folder per step, containing its code, a description, its inputs, outputs and checks. All settings are kept in a single configuration file, and a run script reruns any changed step together with every later step that depends on it, so that a change in the data or in a setting propagates to every result. Earlier results are archived rather than deleted, and a Jupyter notebook is generated from the code of each step. Every step follows the same cycle: derive the equations, set the parameters from the data and the literature, simulate, compare with the data or with an exact solution, and review the result with the advisor.

# Feasibility

## Resources, data, ethics and research environment

The project is feasible with the resources at hand. All planned computations, including the training of the neural networks and the simulation of several hundred random paths of the coupled model, run on a laptop with 32 GB of RAM and an RTX 5080 laptop GPU using free, open-source Python tools. The daily temperature and dengue case data for 2022–2024 have already been collected and cleaned, and the mosquito parameters are available in published studies. Only public, aggregated data are used, so no personal or patient information is involved. The remaining work fits in one semester, Spring 2027, following the plan in Table 5, and the temperature model of step 1 has already been fitted and validated. The work is supervised by Prof. Naveen K. Vaidya, with regular meetings to review each step, within the Computational Science program at San Diego State University.

## Risks and limitations

The main risk is the absence of mosquito count data for Dhaka. In addition to the model comparisons of step 4, we will compare the predicted mosquito peaks with published mosquito surveys of Dhaka, such as the larval indices studied by Islam et al. (2021), and with the dengue data.

The study also has limitations that we will state and address. The seasonal drift in Eq. (3) is singular where $\sin\theta_m$ vanishes, which forces a lower bound on $|\sin\theta_m|$ and widens the band near early April and early October; results in these periods will be compared with the smooth model and interpreted with care. Moment matching usually relies on many repeated trajectories, whereas Dhaka provides a single temperature series, so the choice of the window used to estimate the data moments will be tested explicitly. The mosquito rates come from Vaidya and Wang (2022) and the carrying capacity is not fitted to Dhaka, so mosquito numbers will be interpreted in relative rather than absolute terms. Finally, the temperature model underestimates unusually cold periods, such as January 2024, which will be kept in mind when interpreting winter results.

## Time budget

The plan covers Fall 2026 (completed) and Spring 2027 (planned). In Spring 2027 the tasks run one after another at 9 hours per week (Table 5), ending with a project report and a journal manuscript.

```{=latex}
\needspace{18\baselineskip}
```

| **Task** | **Dates** | **Weeks** | **Hours** |
|:----------------------------------------------|:-------------------------------|------:|------:|
| *Fall 2026, completed* | | | |
| Topic finding | 21 Aug – 20 Sep 2026 | 4 | — |
| Background and literature review | 21 Sep – 1 Nov 2026 | 6 | — |
| Step 1: temperature model | 2 Nov – 6 Dec 2026 | 5 | — |
| *Spring 2027, planned* | | | |
| Step 2: MINN for temperature | 18 Jan – 14 Feb 2027 | 4 | 36 |
| SDSU Student Research Symposium preparation | 15–26 Feb 2027 | 2 | 18 |
| Step 3: mosquito model | 1–21 Mar 2027 | 3 | 27 |
| Step 4: final results | 22–28 Mar and 5–18 Apr 2027 | 3 | 27 |
| Paper, report and presentation | 19 Apr – 2 May 2027 | 2 | 18 |
| **Spring total (9 hours per week)** | | **14** | **126** |
| Step 5: dengue model, if time allows | — | — | — |

: Time budget. Spring break (29 March – 2 April 2027) falls within step 4.

## Development stages

The stages follow the order of the steps, and each stage begins when the previous one is complete.

1. **Stochastic temperature model (completed in Fall 2026).** Fitted to the daily data of 2022–2024 and validated with the 95% band, the comparison of daily temperatures and the 2024 test year.
2. **MINN with moment matching.** Done once the network reproduces the exact mean and variance of the temperature model, Eq. (9), and its accuracy, regression and t-test results are recorded.
3. **Stochastic mosquito model.** Finished when the mosquito model runs with the random temperature of step 1 and its random terms have been checked against the smooth model.
4. **Final results.** Complete when the MINN has been extended to the mosquito model and the predicted mosquito population, its bands, the dengue risk and the effect of each source of randomness are recorded.
5. **Dengue model (if time allows).** Concludes with a comparison of the dengue model with the reported hospital cases, with 2024 as the test year.

Each stage will end with a written description and a review with the advisor. The final report and the journal manuscript will bring all stages together.

```{=latex}
\needspace{16\baselineskip}
```

## Gantt chart

| **Task** | **Aug** | **Sep** | **Oct** | **Nov** | **Dec** | **Jan** | **Feb** | **Mar** | **Apr** | **May** |
|:----------------------------------|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Topic finding | ■ | ■ | | | | | | | | |
| Background and literature review | | ■ | ■ | | | | | | | |
| Step 1: temperature model | | | | ■ | ■ | | | | | |
| Step 2: MINN for temperature | | | | | | ■ | ■ | | | |
| SDSU Student Research Symposium preparation | | | | | | | ■ | | | |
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

Vasilakis, N., Cardosa, J., Hanley, K. A., Holmes, E. C., & Weaver, S. C. (2011). Fever from the forest: Prospects for the continued emergence of sylvatic dengue virus and its impact on public health. *Nature Reviews Microbiology*, 9(7), 532–541. https://doi.org/10.1038/nrmicro2595

Viet Cuong, D., Lalić, B., Petrić, M., Thanh Binh, N., & Roantree, M. (2024). Adapting physics-informed neural networks to improve ODE optimization in mosquito population dynamics. *PLoS ONE*, 19(12), e0315762. https://doi.org/10.1371/journal.pone.0315762

World Health Organization. (2025, August 21). *Dengue and severe dengue* [Fact sheet]. https://www.who.int/news-room/fact-sheets/detail/dengue-and-severe-dengue
:::

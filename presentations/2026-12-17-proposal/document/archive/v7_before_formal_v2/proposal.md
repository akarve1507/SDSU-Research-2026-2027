---
title: "Data-Driven Stochastic Mosquito Dynamic Model for Predicting Dengue Risk"
date: "17 December 2026"
toc: true
toc-depth: 2
---

\newpage\pagenumbering{arabic}

# Abstract {-}

Dengue is transmitted mainly by *Aedes aegypti* mosquitoes, whose development and survival depend strongly on temperature. In Dhaka, Bangladesh, temperature varies at random both across seasons and from day to day, yet mosquito population models usually drive the mosquito life cycle with a constant or a smooth seasonal temperature curve. We propose a Math-model Informed Neural Network (MINN) framework for data-driven stochastic modeling of temperature and mosquito dynamics in Dhaka, as a step toward predicting dengue risk. The framework has four parts: a stochastic temperature model fitted to the daily temperature of Dhaka; a stochastic mosquito model of aquatic and adult female mosquitoes, whose rates follow the random temperature and whose life events add randomness of their own; a MINN trained on these models by matching their mean and variance (moment matching); and predictions of the mosquito population, with the dengue risk taken as proportional to it. Comparing these predictions with those obtained under a smooth temperature curve will show how much random variation in temperature changes the mosquito population. As preliminary work, we fitted the temperature model to the daily temperature of Dhaka from 1 January 2022 to 31 December 2024. The observed daily mean temperature lies inside the model's 95% band on 93.2% of the days, and the complete model reproduces the observed average daily mean, maximum and minimum temperatures to within 0.5 °C. If time allows, the framework will be extended to a full dengue transmission model.

# Introduction

Dengue is one of the fastest-growing mosquito-borne diseases in the world. The virus is transmitted mainly by *Aedes aegypti* mosquitoes (Mordecai et al., 2017), and about half of the world's population is at risk, and an estimated 100–400 million infections occur each year. The number of cases reported to the World Health Organization rose from 505,430 in 2000 to 14.6 million in 2024, about 29 times as many, although part of this increase reflects better reporting. More than 12,000 dengue deaths were reported in 2024, and the disease is now present in more than 100 countries (World Health Organization [WHO], 2025). A female mosquito acquires the virus when it feeds on an infected person. The virus then replicates inside the mosquito for 8–12 days at 25–28 °C (WHO, 2025), a period that depends on temperature and on its daily fluctuation (Lambrechts et al., 2011; Carrington et al., 2013), after which the mosquito can infect the people it bites. The virus first circulated in forests, between non-human primates and forest mosquitoes, before it became established in cities (Vasilakis et al., 2011).

Dengue was reported in Bangladesh every year from 2000 to 2022, with a rising trend (Hasan et al., 2024). In 2023 the country experienced its largest outbreak to date, with 321,179 reported cases and 1,705 deaths (Hasan et al., 2025). In Dhaka, the capital, the daily press releases of the Directorate General of Health Services (DGHS, 2022–2024) record 188,187 dengue hospital cases from 2022 to 2024. The largest wave occurred in 2023, with a peak of 8,059 cases in a single week (22–28 July 2023). Figure 1 shows these cases together with the daily temperature of the city.

![Daily temperature in Dhaka (top) and weekly dengue hospital cases (bottom), 1 January 2022 to 31 December 2024. Gray bars mark weeks with missing days. Sources: historical weather records for Dhaka and DGHS Bangladesh press releases.](figures/fig1_data.pdf){width=100%}

Temperature sets the pace of the mosquito life cycle. It affects how many eggs a female lays, how quickly eggs and larvae develop into adults, how long mosquitoes survive and how often they bite (Mordecai et al., 2017; Vaidya and Wang, 2022). In the rate functions of Vaidya and Wang (2022), development is fastest near 33 °C, aquatic survival is highest near 17 °C and adult survival is highest near 24 °C, while egg laying increases with temperature and levels off above 30 °C. No single temperature is therefore optimal for every life stage. The temperature of Dhaka follows a clear seasonal cycle, but it also varies at random from one season to the next and from one day to the next. Between 2022 and 2024 the daily mean temperature ranged from 14.1 °C (January 2024) to 33.8 °C (April 2024). Because an adult mosquito lives only a few weeks at these temperatures, it experiences the temperature of individual days rather than a seasonal average.

Figure 1 also shows that dengue cases do not rise and fall in step with temperature. The relationship passes through the mosquito life cycle, with its delays and its randomness. A nonlinear, stochastic mosquito model is therefore needed to understand how temperature shapes the mosquito population, and through it the risk of dengue.

# Problem statement and proposed solution

Mathematical models of mosquito populations usually represent temperature as a constant, a seasonal mean or a smooth periodic curve (Mordecai et al., 2017; Vaidya and Wang, 2022). The random component of real temperature, both across seasons and from day to day, is left out. Statistical studies of dengue in Dhaka relate weather to case counts, but they do not model the mosquito life cycle (Sharmin et al., 2015; Islam et al., 2021). To our knowledge, no study has measured how this random variation in temperature affects the mosquito population of Dhaka.

::: {.keybox title="Problem statement"}
Current mosquito population models ignore the random variation of temperature across seasons and from day to day, so its effect on the mosquito population of Dhaka is unknown.
:::

::: {.keybox title="Research question"}
How does random variation in temperature, across seasons and from day to day, change the mosquito population in Dhaka?
:::

To answer this question, we propose the framework shown in Figure 2. A stochastic temperature model, fitted to the daily temperature of Dhaka, will generate many possible temperature paths. These paths will drive a stochastic mosquito model of aquatic and adult female mosquitoes. The mosquito rates already depend on temperature, so the randomness of temperature enters the mosquito model directly. Each life event of the mosquito (egg laying, development and death) adds randomness of its own. A Math-model Informed Neural Network (MINN) will then learn these models by matching their mean and variance. The output will be the predicted mosquito population of Dhaka, with its mean and spread. Since more dengue-carrying mosquitoes mean a higher chance of transmission, we will take the dengue risk to be proportional to the predicted mosquito population. Comparing these predictions with those obtained under a smooth temperature curve will reveal the effect of the randomness. If time allows, a full dengue transmission model will be added.

![The proposed framework. The stochastic temperature model drives the stochastic mosquito model, a MINN learns both models by moment matching, and the predicted mosquito population gives the dengue risk.](figures/fig2_framework.pdf){width=100%}

# Objectives (general and specific)

## General objective

::: {.keybox title=""}
To show how random variation in temperature, across seasons and from day to day, changes the predicted mosquito population and dengue risk in Dhaka.
:::

## Specific objectives

The work is organized in five steps, one for each specific objective.

1. **Temperature model.** Develop a stochastic temperature model for Dhaka, fitted to daily data from 2022 to 2024. The model has a seasonal component in sine–cosine form and random components and is validated against the observed temperatures.
2. **MINN.** Build a MINN that learns the stochastic models by moment matching. It will first be trained on the temperature model (step 2) and then extended to the temperature-driven mosquito model once that model is built (step 4).
3. **Mosquito model.** Build a stochastic model of aquatic and adult female mosquitoes, driven by the random temperature and by random life events, without dengue transmission.
4. **Final results.** Predict the mosquito population and the dengue risk, and quantify how much the temperature randomness changes them, by comparison with a smooth temperature curve and by switching each source of randomness on and off.
5. **Extension, if time allows.** Build a full dengue transmission model and compare it with the dengue hospital cases of Dhaka.

The expected outcomes are a stochastic temperature model fitted and validated for Dhaka, a MINN trained by moment matching, a temperature-driven stochastic mosquito model, and an estimate of how much each source of randomness changes the predicted mosquito population and dengue risk. These will be reported in the final project report and in a journal manuscript.

```{=latex}
\needspace{8\baselineskip}
```

# Justification and importance

## Justification

A smooth temperature curve is not sufficient because mosquito rates are nonlinear functions of temperature. For a nonlinear rate, the rate evaluated at the average temperature differs from the average of the rate when the temperature fluctuates around that average. The development rate of aquatic mosquitoes into adults in the model of Vaidya and Wang (2022) illustrates this point:

$$
\theta(T)=\varepsilon_\theta+a_{0\theta}\,T\,(T-a_{1\theta})\sqrt{a_{2\theta}-T},
\tag{1}
$$

with $a_{0\theta}=8.044\times10^{-5}$, $a_{1\theta}=11.386$, $a_{2\theta}=40.1461$ and $\varepsilon_\theta=10^{-6}$. At the mean temperature of Dhaka, 27.11 °C, Eq. (1) gives $\theta=0.124$ per day. If, instead, the temperature were 20.11 °C for half of the time and 34.11 °C for the other half, keeping the same mean, the rate would be 0.063 and 0.153 per day, with an average of 0.108 per day, about 13% lower. Here the fluctuations slow development. Laboratory studies support this effect: daily temperature fluctuations alter the survival, development and infection of *Aedes aegypti* even when the mean temperature is unchanged (Lambrechts et al., 2011; Carrington et al., 2013). A model driven only by a smooth temperature curve can therefore give a biased estimate of the mosquito population. A model that retains the random variation will show how large this bias is and how wide the range of likely mosquito numbers can be.

## Importance

The work matters both for public health and for methods.

- **Burden of dengue.** Bangladesh had its worst dengue year on record in 2023 (Hasan et al., 2025), and Dhaka carries a large share of its cases.
- **Public health.** Predicted mosquito numbers and dengue risk, together with their uncertainty, could help plan mosquito control in Dhaka before cases rise and could later support an early-warning system.
- **A new link.** The framework connects a random temperature model to a stochastic mosquito model. Our literature search found no earlier work that makes this connection.
- **Methods.** The MINN joins equation-based models with neural networks. Trained by moment matching, it will provide fast predictions of the mean and spread that remain consistent with the underlying mathematics, which is valuable when many random paths are required.
- **Transferability.** The framework requires only daily temperature data, which are widely available, so it could be adapted to other cities after a city-specific temperature fit.

# Problem background

## What is known

Several statistical studies have linked climate and dengue in Bangladesh. Sharmin et al. (2015) showed that the interaction between mean temperature and daily temperature fluctuation influences dengue incidence in Dhaka. Other studies related monthly temperature, rainfall and humidity to dengue cases (Islam et al., 2018; Rahman et al., 2020; Hasan et al., 2024), and Islam et al. (2021) related climate to mosquito indices and then to cases. Laboratory and trait-based studies have shown how temperature shapes mosquito biology. Transmission of dengue, Zika and chikungunya by *Aedes* mosquitoes is possible between about 18 and 34 °C and peaks at 26–29 °C (Mordecai et al., 2017), and daily temperature fluctuations change several mosquito traits (Lambrechts et al., 2011; Carrington et al., 2013).

These studies leave a gap. The statistical studies establish associations but provide no mosquito mechanism, while the laboratory studies show the effect of fluctuations on individual traits rather than on the mosquito population of a city over several years.

```{=latex}
\needspace{14\baselineskip}
```

## Previous approaches and how this work will overcome them

Our plan builds on three bodies of earlier work, summarised in Table 1.

| **Part** | **Starting point** | **Drawback** | **How we will overcome it** |
|:----------------|:-------------------------------|:-------------------------------|:-------------------------------|
| Mosquito model | Vaidya and Wang (2022): temperature-dependent rates for each life stage of *Aedes aegypti* | Temperature is a smooth seasonal and day–night curve, and the model has no randomness | Drive the model with a random temperature model and add a random term for each life event (Allen, 2017) |
| Random temperature | Alaton et al. (2002); Benth and Šaltytė-Benth (2005): a seasonal pattern plus a random part pulled back to it | Built for finance and weather studies, never fitted to Dhaka or linked to mosquitoes | Fit the model to the daily data of Dhaka in sine–cosine form and use it to drive the mosquito model |
| Neural network | Lenz et al. (2027): the MINN, trained with the model equations and the data | Not yet used for random temperature or mosquito models | Train the MINN by moment matching, as in SPINODE (O'Leary et al., 2022) |

: Previous approaches, their drawbacks and how this work will overcome them.

For the mosquito model, other mechanistic studies let temperature vary in space (Vaidya et al., 2019) or compare stage-structured models with temperature-dependent traits against mosquito abundance data (El Moustaid and Johnson, 2019), but none of them includes random temperature. For the neural network, equation-guided networks such as physics-informed neural networks add the governing equations to the training loss (Raissi et al., 2019; Lu et al., 2021). The only equation-guided network for a mosquito model that we found was trained with smooth, deterministic inputs (Viet Cuong et al., 2024). For an equation with white noise, every simulation produces a different path, so a loss that enforces the equation at every point has no single solution to match. Moment matching avoids this difficulty by comparing the mean and variance of the paths instead (O'Leary et al., 2022). This work will address each of these drawbacks within one temperature-driven mosquito model.

## Data

We use two data sources covering 1 January 2022 to 31 December 2024 (1,096 days), shown in Figure 1.

- **Daily temperature.** Historical daily weather records for Dhaka provide the daily mean, maximum and minimum temperature, with no missing days. These data are used in steps 1–4.
- **Dengue hospital cases.** The DGHS Bangladesh press releases provide the daily dengue hospital cases in Dhaka over the same period, with values missing on eight days (11 January 2023, 16 February 2023 and 18–23 July 2024). These are cases reported by hospitals, not all infections. They will be used to check the predicted dengue risk and, if time allows, the full dengue model.

No mosquito counts exist for Dhaka, so the mosquito predictions will be assessed through model comparisons and against the dengue data. The year 2024 is also held out as a test year (Section 5.4.3).

```{=latex}
\needspace{8\baselineskip}
```

## Preliminary results: the stochastic temperature model

### The model

Time $t$ is measured in days, with $t=0$ on 1 January 2022. Extending the temperature profile of Vaidya and Wang (2022), we write the temperature as the sum of a mean $T_m$, a seasonal component $A(t)$ and a day–night component $B(t)$:

$$
T(t)=T_m+A(t)+B(t),\qquad A(t)=\varepsilon_m(t)\sin\theta_m(t),\qquad B(t)=\varepsilon_d(t)\sin\theta_d(t),
\tag{2}
$$

where $\theta_m(t)=\frac{2\pi}{365}(t+\phi_m)$ and $\theta_d(t)=2\pi(t+\phi_d)$. The seasonal amplitude $\varepsilon_m$ and the day–night amplitude $\varepsilon_d$ are random and revert to their averages $\bar\varepsilon_m$ and $\bar\varepsilon_d$. For the seasonal component this gives

$$
dA=\Big[r_m\bar\varepsilon_m\sin\theta_m-r_mA+\frac{2\pi}{365}\,A\,\frac{\cos\theta_m}{\sin\theta_m}\Big]dt+\sigma_m\,dW_m .
\tag{3}
$$

The day–night component is simulated through its amplitude,

$$
d\varepsilon_d=r_d(\bar\varepsilon_d-\varepsilon_d)\,dt+\sigma_d\,dW_d,\qquad B=\varepsilon_d\sin\theta_d ,
\tag{4}
$$

where $W_m$ and $W_d$ are independent Wiener processes.

### Fitting the model to Dhaka

We estimated the parameters from the daily data. $T_m$ is the average of the daily mean temperatures. For each year we fitted a sine wave with a one-year period by least squares; $\bar\varepsilon_m$ is the average of the three yearly amplitudes (4.31, 4.26 and 5.06 °C), and $\phi_m$ is the phase of the wave fitted to all three years. The reversion rate $r_m$ and the noise intensity $\sigma_m$ were obtained by regression on the one-day changes, with $A_i=T_i-T_m$:

$$
\begin{aligned}
Y_i&=A_{i+1}-A_i-\frac{2\pi}{365}A_i\frac{\cos\theta_m(t_i)}{\sin\theta_m(t_i)},\qquad X_i=\bar\varepsilon_m\sin\theta_m(t_i)-A_i,\\
r_m&=\frac{\sum X_iY_i}{\sum X_i^2},\qquad \sigma_m=\mathrm{SD}(Y_i-r_mX_i).
\end{aligned}
\tag{5}
$$

Days with $|\sin\theta_m|<0.1$, which fall near early April and early October, were excluded because the drift in Eq. (3) becomes singular there; 1,026 of the 1,095 one-day pairs were used. The day–night amplitude was taken as half the daily range, $\varepsilon_{d,i}=(T^{\max}_i-T^{\min}_i)/2$. Its average gives $\bar\varepsilon_d$, and $r_d$ and $\sigma_d$ were obtained by the same type of regression. Because the data contain no hourly values, the daily peak was set at 3 p.m. ($\phi_d=0.625$ day). Table 2 lists the fitted values.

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

### Checking the model against the data

We simulated 200 random paths of the daily mean temperature $T_m+A$ (the day–night component averages out over a day) with the Euler–Maruyama method, a one-day step and a one-year warm-up; in the drift, $|\sin\theta_m|$ was kept at 0.1 or more. Each path represents one possible weather history. For each day, the 2.5th and 97.5th percentiles of the paths define the model's 95% band (Figure 3). We repeated the procedure with 20 random seeds. On average over the seeds, the observed daily mean temperature lies inside the band on 93.2% of the 1,096 days (standard deviation 0.34 percentage points), close to the nominal 95%. The band is wide, however, and it widens further near early April and early October, where $\sin\theta_m$ approaches zero.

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

Finally, to test the model on data it had not seen, we refitted it to 2022 and 2023 only and computed the band for 2024 in the same way (Figure 5). On average over 20 seeds, 87.8% of the 366 days of 2024 fall inside the predicted band. About half of the missed days occur during a cold spell in January 2024, the coldest period of the three years.

![Test year. Band of the model fitted to 2022 and 2023 only (gray) and the band it predicts for 2024 (red shading), with the observed daily mean temperature.](figures/fig5_test_year.pdf){width=100%}

## Planned methods for steps 2 to 4

### Step 2: MINN with moment matching

The standard MINN loss enforces the model equation at every point (Lenz et al., 2027). This is appropriate for an ordinary differential equation, which has a single solution, but not for our stochastic equations, for which every simulation produces a different path. We will therefore train the network by moment matching, following SPINODE (O'Leary et al., 2022). The procedure has four stages. First, the mean $m(t_k)$ and the variance $v(t_k)$ are estimated at times $t_k$. Second, a neural network with parameters $w$ represents the part of the model to be learned. Third, the randomness is propagated through the model equations to obtain the predicted mean $\hat m(t_k;w)$ and variance $\hat v(t_k;w)$. Fourth, the network is trained by gradient descent to minimize the gap between the predicted and the estimated moments:

$$
\mathcal{L}(w)=\sum_{k}\Big[\big(\hat m(t_k;w)-m(t_k)\big)^2+\big(\hat v(t_k;w)-v(t_k)\big)^2\Big].
\tag{6}
$$
 The network will first learn the temperature model in step 2 and will then be extended to the temperature-driven mosquito model in step 4. SPINODE estimates the moments from many repeated trajectories, whereas Dhaka provides a single temperature series; estimating the data moments, for example with a moving window over the days, is therefore part of the work. Each stage of the network, including where the model equations and the noise $dW$ enter, will be documented. We will evaluate the network with the root mean square error against the model's mean and the data, with a regression of the error on the true value (a slope and intercept of zero would indicate no bias) and with a two-sample t-test comparing the network's predictions with the simulated values.

### Step 3: the stochastic mosquito model

We will use the mosquito part of the model of Vaidya and Wang (2022), with aquatic mosquitoes $A$ (eggs, larvae and pupae) and adult female mosquitoes $M$, following the notation of that paper (in this subsection $A$ is a number of mosquitoes, not the seasonal temperature component of Eq. (2)), without dengue transmission. Four events change the population: recruitment of new aquatic mosquitoes, development from aquatic to adult, aquatic death and adult death. Their rates are

$$
\lambda_1=k\,\delta(T)\Big(1-\frac{A}{C}\Big)M,\qquad \lambda_2=\theta(T)A,\qquad \lambda_3=\mu_a(T)A,\qquad \lambda_4=\mu_m(T)M,
\tag{7}
$$

where $\delta$, $\theta$, $\mu_a$ and $\mu_m$ are the temperature-dependent egg-laying, development and death rates of Vaidya and Wang (2022), $k=0.5$ (Vaidya and Wang, 2022), and the carrying capacity is set to $C=10{,}000$. Because no mosquito counts exist to fix $C$, results will also be reported relative to it. The temperature $T$ comes from the stochastic temperature model of step 1, so its randomness enters every rate. Following Allen (2017), each event also carries its own random term:

$$
\begin{aligned}
dA&=(\lambda_1-\lambda_2-\lambda_3)\,dt+\sqrt{\lambda_1}\,dW_1-\sqrt{\lambda_2}\,dW_2-\sqrt{\lambda_3}\,dW_3,\\
dM&=(\lambda_2-\lambda_4)\,dt+\sqrt{\lambda_2}\,dW_2-\sqrt{\lambda_4}\,dW_4 .
\end{aligned}
\tag{8}
$$

The temperature equations (3)–(4) and the mosquito equations (8) will be solved together with the Euler–Maruyama method and a step of one hour.

### Step 4: final results

In step 4 the MINN of step 2 will be extended to the temperature-driven mosquito model, and we will simulate 200 random paths of the full model. We will report the predicted adult mosquito population with its 95%, 90% and 85% bands. The dengue risk will be taken as proportional to the predicted adult population and compared with the weekly dengue hospital cases of Dhaka, by the timing of the yearly peaks (in weeks) and by the correlation between the predicted risk and the cases. Because cases are not exactly proportional to mosquitoes, this comparison is approximate, and we will report it as such. To quantify the effect of the randomness, we will:

- compare the predictions with those of the same model under a smooth temperature curve;
- switch each source of randomness (the daily mean temperature, the day–night amplitude and the mosquito events) on and off to identify the most influential one;
- vary one parameter at a time (noise intensities, wave amplitudes and carrying capacity); and
- check that a smaller time step does not change the results.

## Research fields

The project lies at the intersection of four fields. The random temperature and mosquito models, their estimation and their numerical solution draw on *stochastic differential equations*. The temperature-dependent life cycle comes from *mathematical biology and population dynamics*, and the MINN from *scientific machine learning*. *Epidemiology and public health* supply the setting: dengue in Dhaka, its reported hospital cases and the use of mosquito predictions to assess risk.

# Software methodology

All steps are implemented in Python and can be rerun from the raw data. Table 4 lists the tools used at each stage.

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

The computations run on a laptop (HP Omen 16 Max, 32 GB RAM, NVIDIA RTX 5080 laptop GPU) or in Google Colab. The work is organized in one folder per step, containing its code, a description, its inputs, outputs and checks. All settings are kept in a single configuration file, and a run script reruns any changed step together with every later step that depends on it, so that a change in the data or in a setting propagates to every result. Earlier results are archived rather than deleted, and a Jupyter notebook is generated from the code of each step. Every step follows the same cycle: derive the equations, set the parameters from the data and the literature, simulate, compare with the data or with an exact solution, and review the result with the advisor.

# Feasibility

## Resources, data, ethics and research environment

- **Resources.** A laptop with 32 GB RAM and an RTX 5080 laptop GPU, together with free, open-source Python tools, is sufficient for all planned computations.
- **Time.** The remaining work fits in one semester, Spring 2027, following the week-by-week plan in Table 5. The step 1 model has already been fitted and validated.
- **Data availability.** Daily temperature and dengue case data for Dhaka for 2022–2024 are already in hand, and the model parameters are available in published studies.
- **Ethical considerations.** Only public, aggregated data are used; no personal or patient information is involved.
- **Research environment.** The work is supervised by Prof. Naveen K. Vaidya, with regular meetings to review each step, within the Computational Science program at San Diego State University.

## Risks and limitations

The main risk is the absence of mosquito count data for Dhaka. In addition to the model comparisons of step 4, we will compare the predicted mosquito peaks with published mosquito surveys of Dhaka, such as the mosquito indices studied by Islam et al. (2021), and with the dengue data. The study also has known limitations, which we will state and address:

- **Singular drift.** The seasonal drift in Eq. (3) divides by $\sin\theta_m$, which forces the cut-off $|\sin\theta_m|\ge 0.1$ and widens the band near early April and early October. We will report results with this in mind and compare them with the smooth model in these periods.
- **One temperature series.** Moment matching usually relies on many repeated trajectories, whereas Dhaka has one. We will estimate the data moments over moving windows and test the choice of window.
- **Mosquito parameters.** The rates come from Vaidya and Wang (2022) and the carrying capacity is not fitted to Dhaka, so mosquito numbers will be read in relative rather than absolute terms.
- **Cold spells.** The temperature model underestimates unusually cold periods, such as January 2024 in the test year, which we will keep in mind when interpreting winter results.

## Time budget

The plan covers Fall 2026 (completed) and Spring 2027 (planned). In Spring 2027 the tasks run one after another at 9 hours per week (Table 5), ending with a project report and a journal manuscript.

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
2. **MINN with moment matching.** Done once the network reproduces the mean and variance of the temperature model and its accuracy, regression and t-test results are recorded.
3. **Stochastic mosquito model.** Finished when the mosquito model runs with the random temperature of step 1 and its random terms have been checked against the smooth model.
4. **Final results.** Complete when the MINN has been extended to the mosquito model and the predicted mosquito population, its bands, the dengue risk and the effect of each source of randomness are recorded.
5. **Dengue model (if time allows).** Concludes with a comparison of the dengue model with the reported hospital cases, with 2024 as the test year.

Each stage will end with a written description and a review with the advisor. The final report and the paper will bring all stages together.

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

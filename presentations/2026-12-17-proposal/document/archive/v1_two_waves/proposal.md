---
title: "Data-Driven Stochastic Mosquito Dynamic Model for Predicting Dengue Risk"
author:
  - "Anusha A. Karve"
  - "Advisor: Prof. Naveen K. Vaidya"
  - "Computational Science Research Center, San Diego State University"
  - "COMP 797 project proposal"
date: "17 December 2026"
---

# Abstract {-}

Dengue is a major public-health problem in Dhaka, Bangladesh, and the mosquitoes that spread it depend strongly on temperature. Mathematical mosquito models usually drive the mosquito life cycle with a smooth seasonal temperature curve, so the day-to-day randomness of real weather is left out, and its effect on the mosquito population of Dhaka has not been studied. We propose a data-driven stochastic modeling framework in four steps: (1) a stochastic temperature model for Dhaka; (2) a Math-model Informed Neural Network (MINN) for this temperature model, trained with a loss that combines the model and the data; (3) a stochastic mosquito model without dengue; and (4) the temperature and mosquito models combined to predict the mosquito population. If steps 1–4 are finished in time, we will extend the framework to dengue. As preliminary work, I fitted the step 1 model to daily temperatures of Dhaka from 1 January 2022 to 31 December 2024; the 95% band of its simulated daily mean temperatures contains 94.4% of the real days. The expected outcome is a tested framework that shows with models how day-to-day randomness in temperature changes the predicted mosquito population of Dhaka, with code that can be rerun on other data.

# Introduction

Dengue is a viral disease spread mainly by *Aedes aegypti* mosquitoes (Mordecai et al., 2017). Bangladesh has had dengue every year since 2000, with a rising trend (Hasan et al., 2024). In 2023 the country had its largest outbreak so far, with 321,179 reported cases and 1,705 deaths (Hasan et al., 2025). For Dhaka, the capital, the dengue press releases of the Directorate General of Health Services (DGHS) report 188,187 dengue hospital admissions in Dhaka from 2022 to 2024, with the largest wave in 2023 and a peak of 8,059 admissions in one week (July 2023).

Temperature sets the pace of the mosquito life cycle. It changes how many eggs a female lays, how fast eggs and larvae develop into adults, how long mosquitoes survive and how often they bite (Mordecai et al., 2017; Vaidya and Wang, 2021). The temperature of Dhaka follows the seasons, but it also changes from one day to the next. In 2022–2024 the daily mean temperature ranged from 14.1 °C (January 2024) to 33.8 °C (April 2024). An adult mosquito lives only a few weeks at Dhaka temperatures, so it meets the temperature of single days rather than a seasonal average.

# Problem statement and proposed solution

Mathematical models of the mosquito population describe temperature as a constant, a seasonal mean, or a smooth periodic curve (Mordecai et al., 2017; Vaidya and Wang, 2021). The random day-to-day part of real temperature is left out. Statistical studies of dengue in Dhaka link weather to case counts, but they do not model the mosquito life cycle (Sharmin et al., 2015; Islam et al., 2021). Therefore it is not known how much the day-to-day randomness in temperature changes the mosquito population of Dhaka. Our research question is: *how does day-to-day randomness in temperature change the mosquito population in Dhaka?*

We propose one linked framework of models. A stochastic temperature model, fitted to the daily temperatures of Dhaka, will produce many possible temperature paths. A MINN will learn this temperature model, guided by its equations and by the data. A stochastic mosquito model will turn temperature into the numbers of aquatic and adult mosquitoes. Finally, the temperature model will drive the mosquito model, and the combined model will predict the mosquito population of Dhaka, with its spread. Comparing these predictions with the same model under a smooth temperature curve will show the effect of the randomness. If time allows, the framework will be extended to dengue.

# Objectives (general and specific)

**General objective.** Predict the mosquito population of Dhaka from a data-driven stochastic temperature model, using a Math-model Informed Neural Network, and show with models how day-to-day randomness in temperature changes this population.

**Specific objectives.**

1. Complete a stochastic temperature model for Dhaka with a seasonal part in sin/cos form and a random part, fitted to the daily data of 2022–2024 and checked against the data.
2. Build a MINN for the temperature model, with a loss that combines the model equations and the data, and a moment version that learns the mean and the variance of the random temperature, as in SPINODE (O'Leary et al., 2022).
3. Build a stochastic mosquito model without dengue, for aquatic mosquitoes and adult female mosquitoes, with temperature-dependent rates and a random term for each event. No MINN is used in this step.
4. Combine the temperature and mosquito models to predict the mosquito population of Dhaka, and show how each source of randomness changes it.
5. If steps 1–4 are finished in time, extend the combined model to dengue and compare it with the reported dengue hospital admissions of Dhaka.

# Justification and importance

Mosquito traits respond to temperature in a curved, not straight-line, way. For such responses, the average result under a varying temperature is not the same as the result at the average temperature. Laboratory studies show that temperature fluctuations change infection, survival and development of *Aedes aegypti*, even when the mean temperature is the same (Lambrechts et al., 2011; Carrington et al., 2013). A model with only a smooth temperature curve can therefore give a biased mosquito population. A model that keeps the day-to-day randomness can show how large this bias is, and how wide the range of likely mosquito numbers is.

This matters for Dhaka. Dengue there is large and growing, and the mosquito is the link between weather and disease. A model that gives the likely range of mosquito numbers under real weather could support mosquito control and, later, early warning. The framework is built from daily temperature data, which are widely recorded, so it can be applied to other cities. Finally, the MINN connects equation-based models with neural networks. A network guided by the model equations gives fast predictions that stay consistent with the mathematics, which is useful when many random paths are needed.

# Problem background

**What is known.** Several statistical studies link climate and dengue in Bangladesh. Sharmin et al. (2015) found that the interaction of mean temperature and daily temperature fluctuation influences dengue incidence in Dhaka. Other studies related monthly temperature, rainfall and humidity to dengue cases or hospital admissions (Islam et al., 2018; Rahman et al., 2020; Hasan et al., 2024), and one related climate to mosquito indices and then to cases (Islam et al., 2021). Laboratory and trait studies showed how temperature shapes mosquito biology: transmission by *Aedes* mosquitoes is possible between about 18 and 34 °C and peaks at 26–29 °C (Mordecai et al., 2017), and daily temperature fluctuations change mosquito traits (Lambrechts et al., 2011; Carrington et al., 2013). Mechanistic models use temperature-dependent rates in mosquito and dengue equations; temperature enters as a smooth seasonal and day–night cycle (Vaidya and Wang, 2021) or varies in space (Vaidya et al., 2018), and stage-structured models with temperature-dependent traits have been compared with mosquito abundance data (El Moustaid and Johnson, 2019). Random daily temperature models exist in finance and weather studies, where daily temperature is a seasonal mean plus a mean-reverting random part (Alaton et al., 2002; Benth and Šaltytė-Benth, 2005). In epidemic models, randomness is usually placed in the population events (Allen, 2017). Neural networks guided by equations, such as physics-informed neural networks, add the equations to the training loss (Raissi et al., 2019; Lu et al., 2021). The MINN of our research group follows this idea for infectious disease models (Lenz et al., 2026), SPINODE learns stochastic equations through their moments (O'Leary et al., 2022), and a physics-informed network has been trained on a mosquito population model with simulated data (Viet Cuong et al., 2024).

**Previous approaches and what we do differently.** The statistical studies give associations but no mosquito mechanism. The laboratory studies show the effect of fluctuations on single traits, not on a city's mosquito population over years. The mechanistic models usually drive mosquitoes with a smooth temperature. The random temperature models have not been used to drive a mosquito model. The equation-guided network for a mosquito model that we found used deterministic inputs. In this project, a stochastic temperature model fitted to Dhaka drives a temperature-dependent stochastic mosquito model, and a MINN learns the random temperature model from its equations and the data.

**Data.** I used two data sources for 1 January 2022 to 31 December 2024 (1,096 days): historical weather data for Dhaka (daily mean, maximum and minimum temperature) and the DGHS dengue press releases (daily dengue hospital admissions in Dhaka). The temperature series has no missing days; 8 days have no dengue value. The data have no mosquito counts. Steps 1–4 use only the temperatures; the dengue admissions are used only in step 5. The year 2024 is kept as a test year: the model is also fitted without 2024 and then checked on it.

**Step 1: the stochastic temperature model (preliminary work).** Time $t$ is in days, with $t=0$ on 1 January 2022. The temperature has a mean $T_m$, a seasonal part and a day–night part $B(t)$. I fitted two versions, "one wave" and "two waves", which differ in the seasonal part. In the one-wave version (extending Vaidya and Wang, 2021), the seasonal part is $A(t)=\varepsilon_m(t)\sin\theta_m(t)$, with $\theta_m(t)=\frac{2\pi}{365}(t+\phi_m)$, and its random size gives

$$
dA=\Big[r_m\bar\varepsilon_m\sin\theta_m-r_mA+\frac{2\pi}{365}\,A\,\frac{\cos\theta_m}{\sin\theta_m}\Big]dt+\sigma_m\,dW_m .
$$

In the two-waves version, the seasonal part is a smooth curve with a yearly and a half-yearly wave, plus a random part $X(t)$ that is pulled back to zero:

$$
T(t)=T_m+\varepsilon_1\sin\theta_1(t)+\varepsilon_2\sin\theta_2(t)+X(t)+B(t),\qquad
\theta_1=\frac{2\pi}{365}(t+\phi_1),\quad \theta_2=\frac{4\pi}{365}(t+\phi_2),
$$

$$
dX=-r\,X\,dt+\sigma\,dW .
$$

In both versions the day–night part is a wave whose size $\varepsilon_d$ is random and pulled back to its average $\bar\varepsilon_d$:

$$
B(t)=\varepsilon_d(t)\sin\theta_d(t),\qquad \theta_d=2\pi(t+\phi_d),\qquad d\varepsilon_d=r_d(\bar\varepsilon_d-\varepsilon_d)\,dt+\sigma_d\,dW_d .
$$

Here $W$, $W_m$ and $W_d$ are independent Wiener processes. I estimated the values from the daily data. The seasonal waves were fitted by least squares. The pull-back rates and noise sizes were found by regression on day-to-day changes: for the two-waves version, with $X_i$ the gap between the data and the smooth curve, $\rho=\sum X_iX_{i+1}/\sum X_i^2$, $r=-\ln\rho$ and $\sigma=\mathrm{SD}(X_{i+1}-\rho X_i)\sqrt{2r/(1-\rho^2)}$. The day–night size was taken as half the daily range, $\varepsilon_{d,i}=(T^{\max}_i-T^{\min}_i)/2$. The data have no hourly values, so the day–night peak was set at 3 PM ($\phi_d=0.625$ day). The fitted values (all three years) are:

| Value | Meaning | One wave | Two waves |
|:------------|:----------------------------------------------|---------:|---------:|
| $T_m$ | mean temperature (°C) | 27.11 | 27.12 |
| $\bar\varepsilon_m$ / $\varepsilon_1$ | size of the yearly wave (°C) | 4.54 | 4.54 |
| $\phi_m$ / $\phi_1$ | timing of the yearly wave (days) | 268.4 | 268.4 |
| $\varepsilon_2$ | size of the half-yearly wave (°C) | – | 2.44 |
| $\phi_2$ | timing of the half-yearly wave (days) | – | 125.7 |
| $r_m$ / $r$ | pull-back rate of the random part (per day) | 0.111 | 0.238 |
| $\sigma_m$ / $\sigma$ | noise size of the random part (°C/$\sqrt{\text{day}}$) | 1.04 | 1.11 |
| $\bar\varepsilon_d$ | average day–night size (°C) | 3.86 | 3.86 |
| $r_d$ | day–night pull-back rate (per day) | 0.278 | 0.278 |
| $\sigma_d$ | day–night noise size (°C/$\sqrt{\text{day}}$) | 0.884 | 0.884 |
| $\phi_d$ | day–night timing (days, assumed) | 0.625 | 0.625 |

To check the two-waves version against the data, I simulated 200 random paths of the daily mean temperature (after a warm-up year) and took, for each day, the 2.5th and 97.5th percentiles of the paths as the model's 95% band. I repeated this for 20 random seeds. On average over the seeds, the real daily mean temperature lies inside the band on 94.4% of the 1,096 days (standard deviation 0.27 percentage points), close to the expected 95%. The check has a limit: when the model is fitted without 2024, its band contains 86.0% of the 2024 days. This check covers the daily mean only; the day–night part averages out over a day.

**Step 2: MINN for the temperature model (method).** The network will take a start day, the state of the temperature model on that day and a time ahead $s$, and it will give the state at time $s$. Its loss will have a model part, the squared difference between the network's rate of change and the right-hand side of the model equation at random times; a start part, which makes the network begin at the given state; and a data part, $\lambda$ times the squared difference from the real temperatures, using only days outside the test year. With $\lambda=0$ the network learns the model alone; with $\lambda=1$ it learns the model and the data. Because the equations are random, the same start can lead to many paths. The moment version will therefore learn the mean $m$ and the variance $v$ of the state: once by forcing the moment equations $dm/ds=a+km$ and $dv/ds=2kv+\sigma^2$, where $a+ky$ is the drift of the linear equation (for $X$: $a=0$, $k=-r$), and once by matching the mean and variance of random paths simulated with $dW$, as in SPINODE (O'Leary et al., 2022). The band $m\pm1.96\sqrt v$ will give the network's 95% band. Following the advisor's request, every step of the network will be written down, including where the equation and $dW$ are used. We will check the network with the root mean square error against the exact mean and the data, a best-fit line of the error against the true value (slope 0 and intercept 0 would be perfect), and a two-sample t-test.

**Step 3: the stochastic mosquito model (method).** We will use the mosquito part of the Vaidya and Wang (2021) model, with aquatic mosquitoes $A$ (eggs, larvae and pupae) and adult female mosquitoes $M$, and no dengue. Four events change the numbers: new aquatic mosquitoes, aquatic to adult, aquatic death and adult death, with rates

$$
\lambda_1=k\,\delta(T)\Big(1-\frac{A}{C}\Big)M,\quad \lambda_2=\theta(T)A,\quad \lambda_3=\mu_a(T)A,\quad \lambda_4=\mu_m(T)M,
$$

where $\delta$, $\theta$, $\mu_a$ and $\mu_m$ are the temperature-dependent egg-laying, development and death rates of Vaidya and Wang (2021), $k=0.5$, and the carrying capacity is $C=10{,}000$ (advisor's value). Following Allen (2017), each event gets its own random term:

$$
dA=(\lambda_1-\lambda_2-\lambda_3)\,dt+\sqrt{\lambda_1}\,dW_1-\sqrt{\lambda_2}\,dW_2-\sqrt{\lambda_3}\,dW_3,\qquad
dM=(\lambda_2-\lambda_4)\,dt+\sqrt{\lambda_2}\,dW_2-\sqrt{\lambda_4}\,dW_4 .
$$

The equations will be solved with the Euler–Maruyama method with a step of one hour.

**Step 4: temperature and mosquito models combined (method).** The temperature model of step 1 will give the temperature every hour, the temperature will set the four rates, and the mosquito model will give $A$ and $M$. We will run 200 random paths and report the predicted adult population with its 95%, 90% and 85% bands. The predictions cannot be compared with observed mosquitoes, so we will compare them with the same model under the smooth temperature curve; switch each source of randomness on and off (daily mean temperature, day–night size, mosquito events) to find which one matters; change one value at a time (noise sizes, wave sizes, carrying capacity) to see how the population responds; and check whether a smaller time step changes the answer.

## Research fields

The project lies where four fields meet. *Stochastic differential equations* give the random temperature and mosquito models, their estimation from data and their numerical solution. *Mathematical biology and population dynamics* give the temperature-dependent mosquito life-cycle model. *Scientific machine learning* gives the MINN, a neural network trained with the model equations in its loss. *Epidemiology and public health* give the setting: dengue in Dhaka, the reported hospital admissions, and the use of mosquito predictions for dengue risk.

# Software methodology

All code is written in Python, with NumPy and pandas for data and fitting, SciPy for statistical tests, PyTorch for the neural networks and Matplotlib for figures. The work is organized in "step boxes": one folder per step, each with its code, a description, its inputs and outputs, and its checks. All settings are kept in one configuration file, and a run script reruns a changed step and every later step that uses it, so a change in the data or a setting reaches every result. Old results are moved to an archive and never deleted. Each step also has a Jupyter notebook, built automatically from the step code, that runs in Google Colab. The whole project is kept under version control with Git and GitHub. Every result is checked by a separate verifier and a supervisor before it is saved, and a tracker lists every request of the advisor and its status.

The workflow for each step is the same: write the equations, fit or set the values from the data and the literature, simulate, check against the data or against an exact answer, record the result in the step box, and review it with the advisor.

# Feasibility

We expect the project to fit in one semester. The data are in hand. All computations run on a CPU, on a laptop or in Google Colab; an earlier version of the temperature network trained in about 20 seconds per run. Step 1 is fitted and checked, and first versions of steps 2–4 are already built in the step boxes, so the remaining work is to complete, check and document them. We meet regularly to review each step. The main risks and fallbacks are:

- The provider of the historical temperature data still has to be confirmed and cited; the analysis can be rerun at once if the source changes.
- The dengue data are hospital admissions, not all infections; this affects step 5 only.
- There are no mosquito counts, so steps 3 and 4 are checked by model comparisons, not by observed mosquitoes.
- If time is short, the project will stop after step 4, and step 5 will become future work.

## Time budget

The plan below covers the Spring 2027 semester (January to May 2027). It is a plan, to be agreed with the advisor.

| Task | Planned weeks | Planned hours |
|:--------------------------------------------------|--------------:|--------------:|
| Step 1: complete the temperature model | 2 | 18 |
| Step 2: MINN for the temperature model | 4 | 36 |
| Step 3: stochastic mosquito model | 3 | 27 |
| Step 4: combined temperature and mosquito model | 3 | 27 |
| Final report and presentation | 3 | 27 |
| **Total (steps 1–4)** | **15** | **135** |
| Step 5: dengue (if time allows) | remaining time | – |

## Development stages

The stages follow the order of the steps; each stage starts when the one before it is complete.

1. **Temperature model.** Complete when the version (one wave or two waves) is agreed with the advisor, the data source is cited, and the bands are checked on all years and on the test year.
2. **MINN for temperature.** Complete when both loss versions are trained and their accuracy, best-fit lines and t-tests are recorded.
3. **Mosquito model.** Complete when the stochastic model runs with the step 1 temperature and its random terms are checked against the smooth model.
4. **Combined model.** Complete when the predicted mosquito population, its bands and the effect of each source of randomness are recorded.
5. **Dengue (if time allows).** Complete when the dengue model is compared with the reported admissions, with 2024 as the test year.

Each stage ends with a written step description and a review with the advisor; the final report collects all stages.

```{=latex}
\needspace{14\baselineskip}
```

## Gantt chart

| Task | Jan | Feb | Mar | Apr | May |
|:--------------------------------------------|:-----:|:-----:|:-----:|:-----:|:-----:|
| Step 1: temperature model | ■ | | | | |
| Step 2: MINN for temperature | | ■ | | | |
| Step 3: mosquito model | | | ■ | | |
| Step 4: combined model | | | | ■ | |
| Final report and presentation | | | | ■ | ■ |
| Step 5: dengue (if time allows) | | | | □ | □ |

# References {-}

::: {.refs}
Alaton, P., Djehiche, B., & Stillberger, D. (2002). On modelling and pricing weather derivatives. *Applied Mathematical Finance*, 9(1), 1–20. https://doi.org/10.1080/13504860210132897

Allen, L. J. S. (2017). A primer on stochastic epidemic models: Formulation, numerical simulation, and analysis. *Infectious Disease Modelling*, 2(2), 128–142. https://doi.org/10.1016/j.idm.2017.03.001

Benth, F. E., & Šaltytė-Benth, J. (2005). Stochastic modelling of temperature variations with a view towards weather derivatives. *Applied Mathematical Finance*, 12(1), 53–85.

Carrington, L. B., Armijos, M. V., Lambrechts, L., Barker, C. M., & Scott, T. W. (2013). Effects of fluctuating daily temperatures at critical thermal extremes on *Aedes aegypti* life-history traits. *PLoS ONE*, 8(3), e58824. https://doi.org/10.1371/journal.pone.0058824

El Moustaid, F., & Johnson, L. R. (2019). Modeling temperature effects on population density of the dengue mosquito *Aedes aegypti*. *Insects*, 10(11), 393. https://doi.org/10.3390/insects10110393

Hasan, M. N., Khalil, I., Chowdhury, M. A. B., et al. (2024). Two decades of endemic dengue in Bangladesh (2000–2022): Trends, seasonality, and impact of temperature and rainfall patterns on transmission dynamics. *Journal of Medical Entomology*, 61(2), 345–353. https://doi.org/10.1093/jme/tjae001

Hasan, M. N., Rahman, M., Uddin, M., et al. (2025). The 2023 fatal dengue outbreak in Bangladesh highlights a paradigm shift of geographical distribution of cases. *Epidemiology and Infection*, 153, e3. https://doi.org/10.1017/S0950268824001791

Islam, M. Z., Rutherford, S., Phung, D., et al. (2018). Correlates of climate variability and dengue fever in two metropolitan cities in Bangladesh. *Cureus*, 10(10), e3398. https://doi.org/10.7759/cureus.3398

Islam, S., Haque, C. E., Hossain, S., & Hanesiak, J. (2021). Climate variability, dengue vector abundance and dengue fever cases in Dhaka, Bangladesh: A time-series study. *Atmosphere*, 12(7), 905. https://doi.org/10.3390/atmos12070905

Lambrechts, L., Paaijmans, K. P., Fansiri, T., et al. (2011). Impact of daily temperature fluctuations on dengue virus transmission by *Aedes aegypti*. *Proceedings of the National Academy of Sciences*, 108(18), 7460–7465. https://doi.org/10.1073/pnas.1101377108

Lenz, P., Gan, G., Wang, F.-B., & Vaidya, N. K. (2026). Math-model informed neural network (MINN) for reproduction number of infectious diseases. *Journal of Computational and Applied Mathematics*, 493, 118135. https://doi.org/10.1016/j.cam.2026.118135

Lu, L., Meng, X., Mao, Z., & Karniadakis, G. E. (2021). DeepXDE: A deep learning library for solving differential equations. *SIAM Review*, 63(1), 208–228. https://doi.org/10.1137/19M1274067

Mordecai, E. A., Cohen, J. M., Evans, M. V., et al. (2017). Detecting the impact of temperature on transmission of Zika, dengue, and chikungunya using mechanistic models. *PLoS Neglected Tropical Diseases*, 11(4), e0005568. https://doi.org/10.1371/journal.pntd.0005568

O'Leary, J., Paulson, J. A., & Mesbah, A. (2022). Stochastic physics-informed neural ordinary differential equations. arXiv:2109.01621.

Rahman, K. M., Sharker, Y., Rumi, R. A., et al. (2020). An association between rainy days with clinical dengue fever in Dhaka, Bangladesh: Findings from a hospital based study. *International Journal of Environmental Research and Public Health*, 17(24), 9506. https://doi.org/10.3390/ijerph17249506

Raissi, M., Perdikaris, P., & Karniadakis, G. E. (2019). Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations. *Journal of Computational Physics*, 378, 686–707. https://doi.org/10.1016/j.jcp.2018.10.045

Sharmin, S., Glass, K., Viennet, E., & Harley, D. (2015). Interaction of mean temperature and daily fluctuation influences dengue incidence in Dhaka, Bangladesh. *PLoS Neglected Tropical Diseases*, 9(7), e0003901. https://doi.org/10.1371/journal.pntd.0003901

Vaidya, N. K., Li, X., & Wang, F.-B. (2018). Impact of spatially heterogeneous temperature on the dynamics of dengue epidemics. *Discrete and Continuous Dynamical Systems – Series B*. https://doi.org/10.3934/dcdsb.2018099

Vaidya, N. K., & Wang, F.-B. (2021). Persistence of mosquito vector and dengue: Impact of seasonal and diurnal temperature variations. *Discrete and Continuous Dynamical Systems – Series B*. https://doi.org/10.3934/dcdsb.2021048

Viet Cuong, D., Lalić, B., Petrić, M., Thanh Binh, N., & Roantree, M. (2024). Adapting physics-informed neural networks to improve ODE optimization in mosquito population dynamics. *PLoS ONE*, 19(12), e0315762. https://doi.org/10.1371/journal.pone.0315762
:::

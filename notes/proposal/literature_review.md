# Literature review for the proposal (14 Dec 2026)

Search done 14 Dec 2026 (web search; each entry checked against at least one publisher, PubMed Central or repository record: title, authors, year, journal, DOI). "In repo" = PDF in `references/`. Entries marked "check" still need the full text read before a claim from them goes on a slide.

## A. Dengue and climate in Bangladesh / Dhaka (statistical studies)

| # | Paper | What they did | Relevance to us |
|---|---|---|---|
| A1 | Sharmin S, Glass K, Viennet E, Harley D (2015). Interaction of mean temperature and daily fluctuation influences dengue incidence in Dhaka, Bangladesh. *PLoS Negl Trop Dis* 9(7): e0003901. doi:10.1371/journal.pntd.0003901 | Time-series regression of dengue in Dhaka on mean temperature, daily temperature fluctuation (diurnal range) and ENSO. High mean temperature with low fluctuation raised dengue one month later. | Closest prior work: temperature variability matters for dengue in Dhaka. Statistical, not mechanistic; within-day range, not day-to-day randomness of the daily mean. |
| A2 | Islam MZ, Rutherford S, Phung D, et al. (2018). Correlates of climate variability and dengue fever in two metropolitan cities in Bangladesh. *Cureus* 10(10): e3398. doi:10.7759/cureus.3398 | Time series 2000–2009, Dhaka and Chittagong; climate from the Bangladesh Meteorological Department, cases from DGHS. Monthly mean temperature, rainfall and humidity associated with dengue in Dhaka. | Data sources like ours (DGHS); monthly statistical associations. |
| A3 | Rahman KM, Sharker Y, Rumi RA, et al. (2020). An association between rainy days with clinical dengue fever in Dhaka, Bangladesh: findings from a hospital based study. *Int J Environ Res Public Health* 17(24): 9506. doi:10.3390/ijerph17249506 | ARIMA models of monthly dengue hospitalisations in one Dhaka zone against temperature, rainfall, humidity. | Hospital-admission data (like ours); statistical forecasting. |
| A4 | Islam S, Haque CE, Hossain S, Hanesiak J (2021). Climate variability, dengue vector abundance and dengue fever cases in Dhaka, Bangladesh: a time-series study. *Atmosphere* 12(7): 905. doi:10.3390/atmos12070905 | GLM/GAM linking climate to Aedes indices (Breteau, container) 2002–2013, then to dengue cases. | Only Dhaka study found that uses mosquito (vector index) data; statistical. |
| A5 | Hasan MN, Khalil I, Chowdhury MAB, et al. (2024). Two decades of endemic dengue in Bangladesh (2000–2022): trends, seasonality, and impact of temperature and rainfall patterns on transmission dynamics. *J Med Entomol* 61(2): 345–353. doi:10.1093/jme/tjae001 | National cases 2000–2022; Poisson regression on temperature and rainfall; ARIMA forecast. 244,246 cases over 23 years. | Context for the burden and the rising trend; statistical. |

## B. The 2023 outbreak (context)

| # | Paper | What they did | Relevance |
|---|---|---|---|
| B1 | Sharif N, Sharif N, Khan A, Dey SK (2024). The epidemiologic and clinical characteristics of the 2023 dengue outbreak in Bangladesh. *Open Forum Infect Dis* 11(2): ofae066. doi:10.1093/ofid/ofae066 | Descriptive epidemiology of the 2023 outbreak ("the worst ever" in Bangladesh). | Context: 2023 is the largest wave, as in our data. Check the counts before quoting. |
| B2 | Hasan MN, Rahman M, Uddin M, et al. (2025). The 2023 fatal dengue outbreak in Bangladesh highlights a paradigm shift of geographical distribution of cases. *Epidemiol Infect* 153: e3. doi:10.1017/S0950268824001791 | Daily 2023 cases and deaths from the Ministry's daily press releases (MIS); 321,179 cases in 2023; shift from Dhaka to other districts. | Uses the same kind of source as ours (daily press releases). Context for "largest outbreak". |

## C. Temperature and the mosquito (laboratory and trait models)

| # | Paper | What they did | Relevance |
|---|---|---|---|
| C1 | Mordecai EA, Cohen JM, Evans MV, et al. (2017). Detecting the impact of temperature on transmission of Zika, dengue, and chikungunya using mechanistic models. *PLoS Negl Trop Dis* 11(4): e0005568. doi:10.1371/journal.pntd.0005568 | Thermal response curves for Aedes traits; transmission between 18–34 °C, peak 26–29 °C. | Our temperature-dependent rates (used in S09c); uses mean temperature only. |
| C2 | Lambrechts L, Paaijmans KP, Fansiri T, et al. (2011). Impact of daily temperature fluctuations on dengue virus transmission by Aedes aegypti. *PNAS* 108(18): 7460–7465. | Experiments: larger daily temperature range lowered infection and survival around the same mean. | Temperature fluctuation (within a day) changes mosquito biology: motivates studying variability, not just the mean. |
| C3 | Carrington LB, Armijos MV, Lambrechts L, Barker CM, Scott TW (2013). Effects of fluctuating daily temperatures at critical thermal extremes on Aedes aegypti life-history traits. *PLoS ONE* 8(3): e58824. doi:10.1371/journal.pone.0058824 | Development, survival and reproduction depend on mean and fluctuation size; a structured model predicts fluctuations change population growth. | Directly supports "fluctuations change the mosquito population". |
| C4 | Liu-Helmersson J, Stenlund H, Wilder-Smith A, Rocklöv J (2014). Vectorial capacity of Aedes aegypti: effects of temperature and implications for global dengue epidemic potential. *PLoS ONE* 9(3): e89783. doi:10.1371/journal.pone.0089783 | Vectorial capacity with mean temperature and diurnal range; "most dengue models only take mean temperature values into account". | States the gap in the literature in their own words (check exact sentence before quoting). |

## D. Temperature-driven mosquito and dengue models (mechanistic)

| # | Paper | What they did | Relevance |
|---|---|---|---|
| D1 | Vaidya NK, Wang F-B (2021). Persistence of mosquito vector and dengue: impact of seasonal and diurnal temperature variations. *Discrete Contin Dyn Syst Ser B*. doi:10.3934/dcdsb.2021048. In repo. | Periodic model with seasonal and diurnal temperature as smooth cycles; mosquito reproduction number and threshold dynamics. | Our mosquito model is based on it. Temperature is deterministic and periodic; no random day-to-day part. |
| D2 | Vaidya NK, Li X, Wang F-B (2018). Impact of spatially heterogeneous temperature on the dynamics of dengue epidemics. *Discrete Contin Dyn Syst Ser B*. doi:10.3934/dcdsb.2018099 | Dengue model with temperature varying in space; reproduction numbers. | Same group; temperature heterogeneity in space, not random in time. |
| D3 | El Moustaid F, Johnson LR (2019). Modeling temperature effects on population density of the dengue mosquito Aedes aegypti. *Insects* 10(11): 393. doi:10.3390/insects10110393 | Stage-structured mosquito model with temperature-dependent traits; compared with abundance data in Vitória, Brazil. | Temperature-driven mosquito density model; checks against mosquito counts (which we do not have). |
| D4 | Taghikhani R, Gumel AB (2018). Mathematics of dengue transmission dynamics: roles of vector vertical transmission and temperature fluctuations. *Infect Dis Model*. (PMC6326238; check volume/DOI) | Non-autonomous model with seasonal temperature and immature mosquito stages. | Temperature as a deterministic periodic forcing. |

## E. Random (stochastic) temperature models

| # | Paper | What they did | Relevance |
|---|---|---|---|
| E1 | Alaton P, Djehiche B, Stillberger D (2002). On modelling and pricing weather derivatives. *Applied Mathematical Finance* 9(1): 1–20. | Daily temperature = seasonal mean + mean-reverting Ornstein–Uhlenbeck noise. | The standard form our step 1 model follows (sin/cos seasonal part + mean-reverting random part). |
| E2 | Benth FE, Šaltytė-Benth J (2005). Stochastic modelling of temperature variations with a view towards weather derivatives. *Applied Mathematical Finance* 12(1): 53–85. | Mean-reverting OU model with seasonal mean and volatility (Lévy noise). | Extensions (seasonal volatility) we can cite for our seasonal-spread version. |
| E3 | Allen LJS (2017). A primer on stochastic epidemic models: formulation, numerical simulation, and analysis. *Infect Dis Model* 2(2): 128–142. In repo. | Stochastic epidemic models (randomness in the population process). | Background: randomness usually sits in the population, not in the temperature driver. |

## F. Neural networks guided by equations

| # | Paper | What they did | Relevance |
|---|---|---|---|
| F1 | Raissi M, Perdikaris P, Karniadakis GE (2019). Physics-informed neural networks: a deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations. *J Comput Phys* 378: 686–707. doi:10.1016/j.jcp.2018.10.045 | Introduced PINNs: the loss includes the equations. | Foundation of our MINN loss (model + data). |
| F2 | Lu L, Meng X, Mao Z, Karniadakis GE (2021). DeepXDE: a deep learning library for solving differential equations. *SIAM Review*. In repo. | PINN library and review. | Background. |
| F3 | Lenz, Gan, Wang, Vaidya (2026). MINN and reproduction number. *J Comput Appl Math*. In repo (`LenzGanWangVaidya_MINN_R0_JCAM2026.pdf`; reading note in notes/reading). | Math-model Informed Neural Network from the advisor's group. | The MINN we use. |
| F4 | Viet Cuong D, Lalić B, Petrić M, Thanh Binh N, Roantree M (2024). Adapting physics-informed neural networks to improve ODE optimization in mosquito population dynamics. *PLoS ONE* 19(12): e0315762. | PINN trained on an ODE mosquito population model (simulated data). | Closest ML-for-mosquito work: deterministic temperature, not a random temperature driver. |
| F5 | Leary and Mesbah, SPINODE (arXiv 2022); neural SDE papers (Shen and Cheng 2025; Oh and Kim, ICLR 2024; Vaisband and Hasenauer, npj 2025). In repo. | Learning stochastic dynamics with neural networks. | Methods for the random part. |

## Previous approaches and what we do differently

1. **Statistical climate–dengue studies in Dhaka** (A1–A5): link weather to dengue counts by regression or ARIMA; no mosquito mechanism.
2. **Temperature–mosquito biology** (C1–C4): fluctuations change mosquito traits in the lab and in trait models; mostly constant or mean temperature in models.
3. **Temperature-driven mechanistic models** (D1–D4): temperature enters as a smooth seasonal (and diurnal) cycle; no random day-to-day part.
4. **Stochastic temperature models** (E1–E2): random daily temperature for finance and weather; not used to drive a mosquito model.
5. **Neural networks with equations** (F1–F5): PINN/MINN methods, applied to mosquitoes only with deterministic inputs.

**Ours:** a stochastic (random) daily temperature model for Dhaka drives a temperature-driven mosquito model, and a MINN predicts temperature and mosquitoes; we measure how much the day-to-day randomness changes the mosquito population.

## Gaps still open
- Temperature data provider (audit B17).
- Whether the DGHS "Dhaka" figure is Dhaka city or the wider area.
- Read full texts of C4, D4, B1 before quoting numbers or sentences from them.

# SDSU Research 2026–2027

**Data-driven stochastic temperature model for Dhaka, Bangladesh, coupled with a temperature-dependent mosquito population model, and a Math Model Neural Network (MMNN) prediction method.**

Anusha A. Karve · San Diego State University · Supervisor: Prof. Naveen K. Vaidya

> 👉 **New here, or resuming in a new chat? Read [`START_HERE.md`](START_HERE.md) first.**

## The project in one picture

```
Dhaka daily temperature data (2022–2024)
        │  estimate parameters
        ▼
Stochastic temperature model   T(t) = T_m + A(t) + B(t)
        │  temperature drives the 4 mosquito rates (δ, θ, μ_a, μ_m)
        ▼
Mosquito population model      A_aq(t) (aquatic), M_s(t) (adult females)
        │
        ▼
MMNN prediction (neural network) of temperature and mosquitoes 1 & 7 days ahead
  → compared with Monte Carlo + data · error tables · regression line · t-test
```

## Key documents

| File | Purpose |
|---|---|
| [`START_HERE.md`](START_HERE.md) | Starter file: context, working rules, status, prompt for a new chat |
| [`DECISIONS.md`](DECISIONS.md) | All decisions and why |
| [`PROGRESS.md`](PROGRESS.md) | Done / open questions / next steps / meeting log |
| [`docs/`](docs/) | Full write-up: equations, parameters, methods, all results |

## Docs (read in order)

1. [Temperature model: equations & solution](docs/01_temperature_model.md)
2. [Parameter estimation, simulation, temperature results](docs/02_parameter_estimation_and_simulation.md)
3. [MMNN prediction: temperature](docs/03_mmnn_temperature.md)
4. [Mosquito model & combined model](docs/04_mosquito_model.md)
5. [MMNN prediction: mosquitoes](docs/05_mmnn_mosquito.md)
6. [Glossary in simple words](docs/06_glossary_simple.md)
7. [Project timeline](docs/07_project_timeline.md)
8. [How to run the code](docs/08_how_to_run.md)
9. [MINN prediction for temperature, residual loss](docs/09_minn_residual_temperature.md)

## Repository layout

```
.
├── START_HERE.md  DECISIONS.md  PROGRESS.md  README.md  CLAUDE.md
├── docs/                    full documentation (01–08)
├── data/                    Dhaka dataset (xlsx)
├── references/              Vaidya & Wang 2021, Allen 2017, Han–Jentzen–E 2018
├── paper/
│   ├── latest/              current paper draft (v18 .tex + .pdf)
│   ├── sections/            separate section .tex files
│   └── archive/             older versions (v5–v17)
├── notebooks/               Colab notebooks WITH outputs
│   ├── 01_temperature/
│   ├── 02_mmnn_temperature/
│   ├── 03_mosquito_combined/
│   ├── 04_mmnn_mosquito/
│   └── archive/             earlier notebook versions
├── src/                     same code as plain Python
├── figures/                 all plots (PNG) by topic
├── presentations/           handout + speaking-notes PDFs and LaTeX sources
└── notes/                   professor's handwritten notes, screenshots, chat excerpts
```

## Naming rule

The neural-network method is called **MMNN prediction** everywhere. Files in `*/archive/` folders come from before the rename and are kept only so that nothing is lost.

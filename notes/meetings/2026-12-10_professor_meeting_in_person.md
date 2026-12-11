# Meeting with Prof. Vaidya, 2026-12-10 (in person)

Source: audio recording `Changes_required.mp4` (40 min, audio only; not stored in the repo because of its size), Anusha's transcript `2026-12-10_meeting_transcript.txt`, and a second, timestamped transcript made from the audio with Whisper (`2026-12-10_meeting_transcript_timestamped.txt`, base.en model; covers the whole recording, 00:00–39:49). The two transcripts agree. Both are automatic, so some words are wrong ("dinghy/denji" = dengue, "istochastic/sarcastic" = stochastic, "Vedivan" = Vaidya–Wang).

## 1. Overall goal of the research

- **Ultimate goal:** the **stochastic dengue risk**, with all the randomness coming from temperature.
- Dengue spreads through mosquitoes, and mosquitoes depend on temperature. So we build it step by step:
  1. **Temperature with randomness** (done).
  2. **Mosquito population (aquatic A + adult M) with randomness**, from two sources:
     - from temperature (already set up), and
     - from the population events themselves (egg laying, maturation, deaths: each event is random).
  3. **Dengue** — maybe; the professor is not sure we can reach it.
- **One paper can stop after step 2**: nobody has done this before, so it is already new. The full dengue model (susceptible/infected humans and mosquitoes, about 8–9 equations) can come later, maybe in a second paper.
- Even if dengue is not modelled, the paper can say the ultimate goal is dengue risk: we model **dengue-carrying mosquitoes**, so more mosquitoes means more risk ("indirect risk").

## 2. Dengue part and data

- **Dengue stays out of the equations for now** (no β term). It is added at the end, if time permits.
- **No mosquito counts exist** for Dhaka (counting mosquitoes is very hard; Taiwan used traps in households). So our model **"creates" the mosquito data**: it predicts the mosquito population.
- **Validation idea (rough, to try later):** assume **dengue cases = α × M** (a fixed fraction of the mosquito population), and match this with the Dhaka daily dengue cases in our data file. It is not exact, and we must say so as a drawback, but it gives something to compare with.
- Open: does this α link need its own randomness? The professor will get back to us.
- **Order:** first make sure the mosquito model works; only then think about the dengue validation.

## 3. MINN loss: the professor takes back part of the 7 Dec idea

- The 7 Dec loss (dX/dt − f(X))² works for an **ODE** (no randomness): there is one solution.
- For a **stochastic** equation there is no single solution: dW is different every time. So forcing the equation directly may not work.
- **His suggestion:** **moment matching**, as in the papers he posted (5–6 references; one in particular: stochastic physics-informed neural ODEs).
  - Run the neural stochastic model many times and make the loss = the difference in the **moments** (1st = mean, 2nd = variance) between the model and the data.
  - Problem to think about: those papers have many realizations of data; we have **only one** data series (Dhaka 2022–2024).
- If equation-forcing can be made to work with randomness, that is fantastic too. **Anusha will try both** and report.
- **Fact from our repo (docs/09, line 34):** our current residual-loss MINN uses only the drift, **no σ dW**, so it learns the **average** temperature path, not the randomness. This is exactly the professor's concern.

## 4. What the neural network should do

- **Not now: 1-day / 7-day forecasting.** First **"solve"**: a neural network trained by our stochastic model.
- Once it is trained, any weather input gives the output (mosquito population, later maybe dengue cases).
- Forecasting (7 days, 2 weeks ahead) can be a later section.
- **No black box.** A reviewer of the lab's recent model + neural-network paper liked it but asked: *"your result comes from a neural network; how do you know it is correct?"* (31:28–33:09 in the timestamped transcript). So the professor asked several times: *where exactly does the network use the differential equation, the dW?* Anusha must write down exactly what the network does and explain it to him step by step.
- **Read:** the paper by the professor's former student (master's thesis; name unclear in the audio) on a math-model informed neural network for the **reproduction number**. Possible idea: a stochastic reproduction number for mosquitoes (how many mosquitoes one mosquito produces). "Another point", not now.

## 5. Mosquito model

- **No separate "mosquito only" section** and no mosquito model without temperature: mosquito dynamics always depend on temperature.
- Use the **Vaidya–Wang paper**, only the **aquatic A and adult M equations**, with the dengue part removed.
- The rates are functions of temperature; temperature comes from our stochastic temperature model.
- **Build a stochastic differential equation for each event** (about 4–5 events: egg laying, maturation, aquatic death, adult death, …), each with **its own Wiener process**, like the stochastic malaria model in the references.
- Solve the whole system together (temperature + A + M).

## 6. Carrying capacity C

- 1,000 is too small. Use **10,000 or more**.

## 7. Results for the combined model

- Predict the mosquito population.
- **Effect of the randomness:** change the temperature parameters (seasonal amplitude, daily amplitude, …) from the fitted values and show how much the mosquito population changes.
- Graphs or an interactive visual: both are fine.

## 8. Paper

- Format depends on the journal: write it now, change the format later.
- Anusha plans a draft in January and will upload drafts as she goes.
- Most important: a clear **theme/story**. **4–5 results** is ideal:
  1. Temperature: seasonal and daily parts, how much randomness (descriptive; nothing to change).
  2. Mosquito population dynamics.
  3. Impact of the randomness on mosquitoes.
  4. Connection to dengue risk.
  - (Prediction 7 days / 2 weeks ahead could be another.)

## Anusha's to-do after the meeting

1. Explain in writing exactly what the current neural network does (where the equation and dW are used).
2. Read the posted references (moment matching, stochastic neural ODE) and the reproduction-number paper.
3. Try both: (a) equation-forcing with randomness; (b) moment matching.
4. Build the stochastic mosquito model (A, M; one Wiener process per event; C ≥ 10,000) coupled with temperature.
5. Later: dengue cases = α × M validation; paper draft in January.

# Step 04: Paper 1 experiments (2026-12-13)

**Question:** what controls the drop in mosquitoes when temperature is random? And do C and the time step change the answer?

**What we did:** 200 runs per setting; random vs smooth temperature; changed one thing at a time.

**Result:**
- **Seasonal noise σm controls it:** drop of 0.65% without it, 7.15% at the fitted value, 22.76% at twice the value.
- **Day–night noise σd matters less:** 6.33% to 9.49%.
- **Wave sizes barely matter:** 6.89% to 7.45% for ±50%.
- **C only scales the numbers:** C = 10,000 / 20,000 / 50,000 all give about −7.14%.
- **Step size:** 30-minute steps give −7.06%, the same as 1-hour steps within the confidence interval.

**Figure:** `01_sweeps_noise_and_waves.png`. x-axis: noise level or wave size (times the fitted value); y-axis: change in mean adult mosquitoes, random vs smooth (%). Bars: 95% confidence intervals.

**Code:** `notebooks/08_paper1_experiments/Paper1_experiments.ipynb`. Details: `docs/12_paper1_experiments.md`.

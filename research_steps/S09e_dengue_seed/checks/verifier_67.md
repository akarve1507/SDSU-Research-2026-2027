# Verifier 67: S09e_dengue_seed (step 5 part c), changes since a53742a

The verifier only checked; nothing was changed in the repo. There are throwaway test scripts in /tmp/v67.

## What was checked and found correct
- **The patch (code).** The seed line is added with an exact-text replacement that is asserted to happen once (count == 1). It sits inside S09c's `elif np.isnan(s_at0[0])` block, so it runs once, at t = 0.0. That is right after the update of the first hourly step of 1 Jan 2022, and right after `s_at0` is recorded, so `start_share_check.csv` really is the share "before the I0 people are moved".
  - A probe copy confirmed it runs **once** in both the version without randomness and the random version. In the probe run (I0 = 30,000) Hi went from 0.04 to 30,000.04 and Hs went down by exactly 30,000.
- **SEED_I as an array or a number.** An array [0, 30000] gives exactly the same columns as the numbers 0 and 30000 run one at a time (difference 0.0).
- **I0 = 0 is the same as S09d.**
  - Direct simulate() runs: difference 0.0 without randomness, and 0.0 in the random version with the same rng.
  - Saved outputs: the I0 = 0 rows of `seed_comparison.csv` equal the 2-year row of S09d's `immunity_comparison.csv` exactly, in every shared column, on both tracks.
- **Seeded people are not counted as cases.** On day 0 the output is 1.0 (the import only) whether I0 is 0 or 30,000. This is stated in README §3.4. Correct: those people would have been reported in Dec 2021, which is before the data starts.
- **S09d outputs.** They are the same, byte for byte, as the archived 13:46/13:48 runs (`archive/2026-12-14_140435_*`, `_140548_*`); only manifest.json differs (fingerprint and time), as expected. S09 and S09c code, outputs and notebooks are unchanged since a53742a. Nothing was deleted, and the old outputs were archived.
- **No 2024 data used.** The data runs 2022-01-01 to 2024-12-31. Training weeks are the full weeks whose end date is not in 2024, temperature uses `params_without_test_year`, and I0 is chosen with the loss on the training weeks only. **Grid edge:** the widening (best value at the old edge of 10,000, range widened to 100,000) is recorded in README §9 and in the tracks.yaml comment. It was driven by the training loss, so it is fair. The best I0 (30,000) is now inside the range.
- **Numbers.** Every number in README §6 and §8.2–8.5, P29, R-E4, Q21, PROGRESS row 9e, docs/07 item 72 and the flowchart matches the saved CSVs and results.json. This includes:
  - 2022 sums 19,776/23,396 vs 2,025/4,017 (real 39,194);
  - no-randomness sums 20,135/22,968; random sums 7,021/11,577;
  - Jan–Jul 2024 random means 578–1,622 (one_wave) and 385–1,098 (two_waves), real max 194;
  - band coverage 19.6–32% and 49–52%;
  - S09d comparison values 0.957/0.077, 0.766/0.310 and 0.89–0.94;
  - not-immune shares 0.537–0.582 and 0.225–0.300;
  - the first real week = 21;
  - 28,429 hospitalisations in 2021 (Financial Express, 1 Jan 2022, confirmed).
- **run.py** (RESEARCH_QUICK unset): every step is up to date on both tracks, and the READMEs did not change.
- **Notebooks.** They were rebuilt at full settings. The S09e notebook output reproduces the repo numbers (I0 30,000; 2024 values 0.818/0.321 and 0.874/0.554). `verify_notebooks.py` gives "ALL NOTEBOOKS OK" (S09d 189 s, S09e 256 s, fast mode). No error cells.
- **Figures** (both tracks): the axes are labelled, the legends are right, and they match §8.
- **Rules:** no old four-letter method name, no "guess" and no `nn` variable in the new or changed files or the notebooks. The only hits are rule-mention lines in earlier check files and files that were already there before this work.

## Problems

### Must
1. **The headline "2022 and 2024 better" (P29, R-E4, PROGRESS 9e, docs/07 item 72, flowchart) holds only at the I0 values the README itself calls not realistic.** The README's §8.5 says this softly ("part of the better fit may come from a start that is not realistic"), but `seed_comparison.csv` shows that almost all of the gain comes from those large I0 values:
   - At the realistic I0 values (1,000–3,000), 2024 R² without randomness is −0.01 to 0.10. S09d gives 0.02–0.09 here. So there is no 2024 gain.
   - At I0 = 1,000–3,000, 2022 is 6,000–13,500 predicted, against 39,194 real (Dhaka column). It is still far too small.
   - 2024 R² rises only at I0 ≥ 30,000 (0.32–0.53), and rises further at 100,000 (0.40–0.65).
   - **Suggested fix:** state this plainly in §8 and in the records, for example: "with a start that matches the late-2021 reports (I0 about 1,000–3,000), 2022 stays far too small and 2024 is not better than S09d."

### Should
2. **The not-immune share grid edge (0.2) is reached in the I0 comparison.**
   - Where it happens: at I0 = 30,000 on two_waves (0.20 for both columns), and at I0 = 100,000 on one_wave (0.20 for both columns).
   - Why it matters: the rise of the loss at 100,000, and so "30,000 is the best", partly depends on that lower limit (the Salje et al. bound).
   - Also: the I0 grid is coarse (×3.3 between 10,000, 30,000 and 100,000). So the best I0 lies "somewhere between 10,000 and 100,000", not exactly 30,000.
   - **Suggested fix:** state both points in §8.1 and §8.6.
   - Side point (an S09d issue already there before this work): with fading immunity, "not immune" now means "can be infected now". The Salje et al. figure (more than 80% have antibodies) does not directly bound that share.
3. **§8.5's rough check is fair but has no numbers behind it; please add them.**
   - The README's own figures: 30,000 × reported share 0.017–0.020 ≈ 520–610 reported cases. This is right ("several hundred").
   - Late-2021 Dhaka reports found by the verifier:
     - Dec 2021: 580 dengue hospitalisations in Dhaka (Financial Express, 29 Dec 2021);
     - 27 Dec 2021: 7 new patients in Dhaka hospitals in 24 hours, and 51 patients in hospital in Dhaka (Dhaka Tribune);
     - 31 Dec 2021: 31 patients in Dhaka city hospitals (Financial Express, 1 Jan 2022).
   - With a reported share of about 0.0185 and 10 days infectious (α_h = 0.1), the number of infectious people these reports suggest is:
     - from 7 cases a day in late December: about 3,800;
     - from 21 cases in the first week of January: about 1,600;
     - from 31 people in hospital: about 1,700.
   - So "a few thousand" is fair (about 1,500–4,000), and 30,000 is about 8–20 times too large.
   - **Suggested fix:** add these sources and numbers, and keep the wording "rough check".

### Low
4. The seed puts people only into Hi: no exposed people and no infected mosquitoes. The pulse fades in about 10 days (α_h = 0.1), so I0 acts as a stand-in for "the amount of infection at the start" rather than a real count. A sentence in §3 or §8 would help.
5. The words "at the first step of 1 Jan 2022" are right: the seed is applied after the first hourly step, at t = 0.0. P29 could also say that the I0 people are not counted as cases (only §3.4 says it).
6. The first run's `seed_comparison.csv` already had 2024 columns when the range was widened. Nothing shows they were used: widening because the best value was at the edge is decided by the training loss. This is only worth knowing.
7. The notebook check reports "0 figures" in fast mode for both notebooks. This seems to be normal for this tool, but the PNGs themselves were checked only from the run.py outputs.

## Memory items
None.

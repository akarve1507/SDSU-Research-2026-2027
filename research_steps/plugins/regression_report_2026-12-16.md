# Regression report: plug-in architecture, 16 Dec 2026 (DECISIONS P41)

**Question:** after the change to plug-ins, are all step results the same as before?
**Answer:** yes. Every value in every `results.json` and every cell of every CSV of S01–S10, both tracks, is the same as
before the change. They are not only within 1e-12: all 25 step-and-track folders are **equal bit for bit**
(the same check with tolerance 0 also passes).

**How it was checked**
1. Before any code was changed, `results.json`, `manifest.json` and all CSVs of `figures/S*/<track>/` were copied
   (main branch, commit a5d2cfa).
2. After the change, the whole pipeline was rerun from the start with the full settings:
   `env -u RESEARCH_QUICK python research_steps/run.py --force S01_data` (16 Dec 2026, 21:09–23:28, 8,319 s
   ≈ 2 h 19 min on 2 CPUs; the step notebooks were rebuilt at the same time, which slowed S07).
3. `python tools/compare_results.py <copy> figures` compared them value by value. Left out: timing values (any key or
   column with "seconds" in its name, they are clock times) and fingerprints. The settings stored in each `manifest.json`
   were compared too and are the same.
4. Before the full rerun, the old code (main branch) and the new code were also run side by side with the reduced
   notebook settings (`RESEARCH_QUICK=1`, separate output folders): 25 of 25 folders equal bit for bit.

**Result (full settings)**

| Step | Track | results.json values | CSV files | CSV cells | Result |
|---|---|---|---|---|---|
| S01_data | common | 9 | 1 | 7,672 | PASS |
| S02_temperature_fit | one_wave | 51 | 0 | 0 | PASS |
| S02_temperature_fit | two_waves | 46 | 0 | 0 | PASS |
| S03_temperature_check | one_wave | 79 | 2 | 96 | PASS |
| S03_temperature_check | two_waves | 82 | 2 | 96 | PASS |
| S04_mosquito | one_wave | 46 | 3 | 10,995 | PASS |
| S04_mosquito | two_waves | 46 | 3 | 10,995 | PASS |
| S05_noise_split | one_wave | 135 | 1 | 128 | PASS |
| S05_noise_split | two_waves | 135 | 1 | 128 | PASS |
| S06_experiments | one_wave | 311 | 1 | 300 | PASS |
| S06_experiments | two_waves | 373 | 1 | 360 | PASS |
| S07_minn_temperature | one_wave | 49 | 4 | 42,262 | PASS |
| S07_minn_temperature | two_waves | 49 | 4 | 42,262 | PASS |
| S08_minn_mosquito | one_wave | 27 | 6 | 2,215 | PASS |
| S08_minn_mosquito | two_waves | 27 | 6 | 2,215 | PASS |
| S09_dengue_model | one_wave | 37 | 7 | 16,053 | PASS |
| S09_dengue_model | two_waves | 37 | 7 | 16,053 | PASS |
| S09c_dengue_mordecai | one_wave | 46 | 11 | 16,464 | PASS |
| S09c_dengue_mordecai | two_waves | 46 | 11 | 16,464 | PASS |
| S09d_dengue_waning | one_wave | 58 | 9 | 16,255 | PASS |
| S09d_dengue_waning | two_waves | 58 | 9 | 16,255 | PASS |
| S09e_dengue_seed | one_wave | 63 | 9 | 16,459 | PASS |
| S09e_dengue_seed | two_waves | 63 | 9 | 16,459 | PASS |
| S10_dengue_vs_data | one_wave | 64 | 2 | 6,630 | PASS |
| S10_dengue_vs_data | two_waves | 64 | 2 | 6,630 | PASS |

**25 of 25 PASS**

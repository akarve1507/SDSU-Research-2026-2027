# Regression report, 17 Dec 2026 (plug-in fixes after checks 87 and 88)

Full rerun after the fixes (every step except S01, whose output from a run stopped a minute earlier was already up to date) (plug-in names in the fingerprint; each step gets only the preparation plug-ins it needs; misspelt names give a clear message; standard names in `plugins/names.py`; temperature `fit()` checks MODEL_ID; `vaidya_wang_smooth` own ADDED/SOURCE). Compared with the snapshot of the results from before the plug-in change (`tools/compare_results.py`):

Old: `/tmp/pre_plugin_snapshot`  New: `/home/claude/sdsu-research-2026-2027/figures`  (numbers equal or within 1e-12 relative; timing values left out)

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

Figures: all 50 PNG files in `figures/S*/<track>/` are byte-identical to the previous run (committed on branch `plugin-architecture`). `research_steps/plugins/test_contracts.py`: 417 of 417 checks PASS.

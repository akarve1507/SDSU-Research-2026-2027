"""The standard names (DECISIONS P41): the "language" between steps and plug-ins. A new name is added here with one line.
This file is NOT part of any step's fingerprint (it only feeds the check of REQUIRES), so adding a name reruns nothing."""

NAMES = {
    'daily_data': 'clean daily table: date, T_mean, T_max, T_min (°C), eps_d_obs, dengue columns (S01)',
    'temperature_model': 'the temperature plug-in chosen for the track (S02)',
    'temperature_params': 'fitted temperature values, all years (S02 results.json params_all_years)',
    'temperature_params_train': 'fitted temperature values without the test year (S02 params_without_test_year)',
    'temperature_bands': 'model band coverage table 95/90/85% (S03 bands.csv)',
    'mosquito_model': 'the mosquito plug-in chosen for the track (S04)',
    'mosquito_daily_adults': 'daily adult mosquitoes: smooth run, mean and percentiles of the random runs (S04 daily_adults.csv)',
    'mosquito_runs': 'mean A and M of the smooth run and of each seed (S04 runs.csv)',
    'noise_split': 'which randomness matters (S05 noise_split.csv)',
    'experiments': 'noise, wave, C and step-size sweeps (S06 experiments.csv)',
    'minn_problem': 'MINN start states, days, horizon and the temperature model in linear form (made inside S07)',
    'moment_reference': 'exact mean and variance and the Monte Carlo mean for each start day (made inside S07)',
    'minn_temperature_predictions': 'MINN predictions table (S07 predictions.csv)',
    'mosquito_start_states': 'start points for the mosquito MINN: features, A0, M0, training points (made inside S08)',
    'path_bank': 'sample mean and variance of random model paths from each start point (made inside S08)',
    'minn_mosquito_check': 'mosquito MINN against a large Monte Carlo (S08 check_vs_monte_carlo.csv)',
    'dengue_model_base': 'the dengue model of S09 (made from the dengue plug-in chosen for S09)',
    'dengue_weekly_cases': 'weekly real and predicted dengue cases with bands (S09 weekly_cases.csv)',
    'dengue_fitted_values': 'fitted C / N_H, not-immune share and reported share (S09 fitted_values.csv)',
    'alpha_check': 'cases = alpha x M check (S10 alpha_check.csv)',
    'weekly_cases': 'real dengue cases per week, both columns (preparation plug-in weekly_cases)',
    'temperature_paths': 'random daily mean temperature paths of the track model (preparation plug-in temperature_paths)',
    # what plug-ins give back (output contracts in each slot's base.py)
    'predicted_state': 'learner output: expected (y1, eps_d) at t0 + h for every start day',
    'predicted_mean': 'learner output: predicted mean at the requested horizons',
    'predicted_variance': 'learner output: predicted variance at the requested horizons',
    'daily_new_infections': 'dengue model output: daily new infectious people, shape (days, parameter sets)',
}

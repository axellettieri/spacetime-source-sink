# Monte Carlo chains: intervals (ivacst_catena)

8 independent chains, 99372 rows after discarding the first 30% of each (rows per chain: 12254, 12569, 12255, 12617, 12127, 12718, 12455, 12377); acceptance 0.58. Written 2026-12-24 19:21.

**Convergence: usable as PRELIMINARY (worst R-1 0.074: means known to about 0.10 sigma); not converged to 0.02.** Worst parameter: S8_today, R-1 = 0.038; discarding the first half: omega_b, 0.074. Cobaya's joint criterion on the sampled cosmological parameters: 0.090. R-1 = variance of the chain means / mean variance; the standard error of a mean is about sqrt((R-1) / 8) sigma; with 8 chains R-1 itself is known to about 53%.

| Parameter | Mean | Sigma | Median | 68% interval | 95% interval | R-1 | R-1 (half) | Best fit (search) |
|---|---|---|---|---|---|---|---|---|
| logA | 3.0503 | 0.01 | 3.0501 | 3.0402 – 3.0604 | 3.0314 – 3.0705 | 0.021 | 0.019 | 3.0498 |
| n_s | 0.96468 | 0.0033 | 0.96466 | 0.96138 – 0.96793 | 0.9579 – 0.97132 | 0.022 | 0.032 | 0.96353 |
| omega_b | 0.0222 | 0.00012 | 0.022194 | 0.022082 – 0.02232 | 0.021977 – 0.022452 | 0.037 | 0.074 | 0.022174 |
| omega_cdm | 0.11928 | 0.00052 | 0.11928 | 0.11877 – 0.1198 | 0.11829 – 0.12036 | 0.032 | 0.063 | 0.11937 |
| tau_reio | 0.058679 | 0.0054 | 0.058339 | 0.053676 – 0.063933 | 0.048799 – 0.070112 | 0.011 | 0.006 | 0.058367 |
| H0 | 67.761 | 0.58 | 67.746 | 67.182 – 68.334 | 66.615 – 68.917 | 0.030 | 0.042 | 67.557 |
| logalpha | -2.3923 | 0.028 | -2.391 | -2.419 – -2.3639 | -2.4542 – -2.3426 | 0.028 | 0.058 | -2.3899 |
| loggamma | -0.0031863 | 0.25 | 0.033804 | -0.22248 – 0.2273 | -0.63561 – 0.38265 | 0.026 | 0.050 | 0.077436 |
| ivac_alpha | 0.091456 | 0.0026 | 0.091537 | 0.089011 – 0.094052 | 0.085935 – 0.096078 | 0.028 | 0.058 | 0.091635 |
| ivac_gamma | 1.0264 | 0.23 | 1.0344 | 0.80053 – 1.2552 | 0.52961 – 1.4662 | 0.027 | 0.045 | 1.0805 |
| Omega_m_today | 0.39294 | 0.03 | 0.39321 | 0.36352 – 0.42229 | 0.33039 – 0.45391 | 0.027 | 0.041 | 0.40093 |
| Omega_ivac | 0.60698 | 0.03 | 0.60672 | 0.57763 – 0.63641 | 0.54601 – 0.66953 | 0.027 | 0.041 | 0.59899 |
| sigma8 | 0.64705 | 0.04 | 0.64375 | 0.60945 – 0.68398 | 0.57855 – 0.73819 | 0.030 | 0.052 | 0.6354 |
| S8_today | 0.73823 | 0.017 | 0.73679 | 0.72197 – 0.75384 | 0.71051 – 0.77613 | 0.038 | 0.068 | 0.73455 |
| rdrag | 147.46 | 0.18 | 147.47 | 147.29 – 147.63 | 147.1 – 147.79 | 0.031 | 0.048 | 147.47 |
| log10T_heat_hmcode | 7.6465 | 0.24 | 7.6113 | 7.392 – 7.9054 | 7.3162 – 8.165 | 0.028 | 0.038 | 7.3369 |

-log posterior in the chains: lowest 6442.001, mean 6455.988 (best fit of the search: 6434.143). Mean chi2: 12839.92.

The nuisance parameters are in `risultati_catena.json`. Equal-weight sample of 400 rows: `catene/ivacst_catena.campioni.txt`.

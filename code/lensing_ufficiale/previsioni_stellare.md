# Predictions of the source–sink model with the stellar clock for full DESI and Euclid

**Frozen on 24 December 2026**, before the cosmological results of the full five-year DESI survey and of Euclid DR1. Deposited in the repository with the date of the commit; not to be changed afterwards (any later recomputation goes in a separate file).

**What.** The source–sink model with the stellar clock (Madau & Dickinson 2014 star-formation history; no tuned parameter; one parameter more than ΛCDM), fitted to Planck (low-ℓ TT and EE, NPIPE CamSpec high-ℓ), ACT DR6 + Planck CMB lensing, DESI DR2 BAO, Pantheon+, KiDS-Legacy and DES Y6 cosmic shear, with the non-linear spectrum from HMcode and the N-body correction (`protocollo_stellare.md`, reference row). Medians and 68% intervals over an equal-weight sample of the Monte Carlo chains (`catena_stellare.py`, 99372 rows after burn-in), each point run through the modified CLASS (`predizioni_stellare.py`). ΛCDM and w0wa: their best fits to the same data (single points; no chains were run for them).

**Chains.** Convergence: usable as PRELIMINARY (worst R-1 0.074: means known to about 0.10 sigma); not converged to 0.02.** Worst parameter: S8_today, R-1 = 0.038; discarding the first half: omega_b, 0.074. Cobaya's joint criterion on the sampled cosmological parameters: 0.090. R-1 = variance of the chain means / mean variance; the standard error of a mean is about sqrt((R-1) / 8) sigma; with 8 chains R-1 itself is known to about 53%.

**Relation to the predictions of 17 November 2026.** Those were made with the emergent clock and are not changed; the last column of the first table repeats them for comparison.

## 1. BAO distances (DESI)

| Sample | Quantity | z | Stellar clock | ΛCDM | Model − ΛCDM | w0wa | DESI DR2 measured | 17 Nov (emergent) |
|---|---|---|---|---|---|---|---|---|
| BGS | D\_V/r\_d | 0.295 | 7.910 (7.879 – 7.940) | 7.960 | -0.64% | 7.915 | 7.942 ± 0.076 | 7.915 |
| LRG1 | D\_M/r\_d | 0.510 | 13.260 (13.213 – 13.307) | 13.349 | -0.67% | 13.272 | 13.588 ± 0.168 | 13.271 |
| LRG1 | D\_H/r\_d | 0.510 | 22.375 (22.322 – 22.424) | 22.574 | -0.89% | 22.405 | 21.863 ± 0.429 | 22.400 |
| LRG2 | D\_M/r\_d | 0.706 | 17.407 (17.358 – 17.456) | 17.523 | -0.66% | 17.424 | 17.351 ± 0.180 | 17.420 |
| LRG2 | D\_H/r\_d | 0.706 | 19.981 (19.936 – 20.022) | 20.068 | -0.43% | 20.004 | 19.455 ± 0.334 | 19.979 |
| LRG3+ELG1 | D\_M/r\_d | 0.934 | 21.677 (21.624 – 21.728) | 21.800 | -0.57% | 21.697 | 21.576 ± 0.162 | 21.688 |
| LRG3+ELG1 | D\_H/r\_d | 0.934 | 17.535 (17.502 – 17.566) | 17.515 | +0.11% | 17.538 | 17.641 ± 0.201 | 17.514 |
| ELG2 | D\_M/r\_d | 1.321 | 27.778 (27.727 – 27.831) | 27.875 | -0.35% | 27.795 | 27.601 ± 0.325 | 27.781 |
| ELG2 | D\_H/r\_d | 1.321 | 14.158 (14.143 – 14.173) | 14.054 | +0.74% | 14.133 | 14.176 ± 0.225 | 14.130 |
| QSO | D\_M/r\_d | 1.484 | 29.989 (29.939 – 30.041) | 30.069 | -0.26% | 30.001 | 30.512 ± 0.764 | 29.987 |
| QSO | D\_H/r\_d | 1.484 | 12.991 (12.980 – 13.004) | 12.878 | +0.88% | 12.961 | 12.817 ± 0.518 | 12.967 |
| Lya | D\_M/r\_d | 2.330 | 38.991 (38.944 – 39.038) | 38.984 | +0.02% | 38.975 | 38.989 ± 0.532 | 38.980 |
| Lya | D\_H/r\_d | 2.330 | 8.709 (8.702 – 8.717) | 8.631 | +0.90% | 8.684 | 8.632 ± 0.101 | 8.709 |

## 2. Expansion rate H(z) [km/s/Mpc]

| z | Stellar clock | ΛCDM | Model − ΛCDM | w0wa |
|---|---|---|---|---|
| 0.00 | 67.71 (67.20 – 68.33) | 68.09 | -0.56% | 67.55 |
| 0.25 | 78.23 (78.05 – 78.48) | 77.32 | +1.18% | 78.15 |
| 0.50 | 90.33 (90.16 – 90.55) | 89.33 | +1.11% | 90.15 |
| 0.75 | 104.35 (104.16 – 104.57) | 103.80 | +0.53% | 104.18 |
| 1.00 | 120.34 (120.14 – 120.55) | 120.39 | -0.04% | 120.28 |
| 1.50 | 157.79 (157.56 – 158.01) | 158.85 | -0.67% | 158.06 |
| 2.00 | 201.57 (201.27 – 201.87) | 203.13 | -0.77% | 202.05 |
| 2.50 | 250.66 (250.26 – 251.05) | 252.25 | -0.63% | 251.16 |
| 3.00 | 304.28 (303.77 – 304.80) | 305.62 | -0.44% | 304.65 |

## 3. Growth rate fσ8 (redshift-space distortions)

The velocity growth, which redshift-space distortions measure (code/finali/README.md).

| z | Stellar clock | ΛCDM | Model − ΛCDM | w0wa |
|---|---|---|---|---|
| 0.10 | 0.442 (0.439 – 0.445) | 0.440 | +0.61% | 0.440 |
| 0.30 | 0.463 (0.460 – 0.467) | 0.465 | -0.35% | 0.462 |
| 0.50 | 0.468 (0.464 – 0.473) | 0.468 | -0.07% | 0.467 |
| 0.70 | 0.460 (0.457 – 0.465) | 0.458 | +0.52% | 0.459 |
| 0.90 | 0.445 (0.441 – 0.449) | 0.440 | +1.13% | 0.443 |
| 1.10 | 0.425 (0.422 – 0.429) | 0.418 | +1.63% | 0.422 |
| 1.40 | 0.393 (0.390 – 0.396) | 0.385 | +2.04% | 0.389 |
| 1.80 | 0.351 (0.348 – 0.353) | 0.343 | +2.13% | 0.347 |

## 4. Lensing against velocities: E_G

E_G compares the lensing signal with the galaxy velocities around the same overdensities. Lensing responds to the excess mass ρ̄δ, which the uniformly created matter does not change: the model gives nearly the same E_G as ΛCDM (within 1–2%), well below the precision of current measurements (10–15%). **E_G is not expected to distinguish the models.** (The density contrast δ itself, and with it σ8, is diluted in the model; that dilution is not seen by lensing or by redshift-space distortions separately.)

| z | Stellar clock | ΛCDM | w0wa |
|---|---|---|---|
| 0.32 | 0.452 (0.444 – 0.459) | 0.446 | 0.459 |
| 0.57 | 0.397 (0.389 – 0.404) | 0.393 | 0.403 |
| 0.70 | 0.378 (0.371 – 0.385) | 0.376 | 0.384 |
| 1.00 | 0.350 (0.344 – 0.357) | 0.350 | 0.355 |

## 5. Amplitudes

| Quantity | Stellar clock | ΛCDM | w0wa |
|---|---|---|---|
| σ8·Ωm (amplitude of the weak-lensing signal) | 0.253 (0.248 – 0.259) | 0.245 | 0.251 |
| σ8 | 0.643 (0.612 – 0.683) | 0.808 | 0.810 |
| Ωm today | 0.394 (0.364 – 0.421) | 0.304 | 0.310 |
| S8 = σ8 (Ωm/0.3)^0.5 | 0.736 (0.723 – 0.753) | 0.813 | 0.824 |

σ8, Ωm and S8 of the model are defined with today's matter, which has grown by about a quarter since early times; they cannot be compared directly with the S8 that surveys derive assuming ΛCDM. The fit to the weak-lensing data is in the χ² of the analysis.

## 6. What can decide

- **The radial BAO distance at high redshift.** The model predicts D_H/r_d larger than ΛCDM by +0.74% at z = 1.32, +0.88% at z = 1.48 and +0.90% at z = 2.33 (Lyman-α forest), and by +0.18% / +0.24% / +0.29% than w0wa, with a 68% band of about ±0.1%. This is the sharpest prediction. The final DESI data contain DR2, already used in the fit: the independent part is the new DESI data and Euclid.
- **Below z ≈ 1** the model predicts distances different from ΛCDM by -0.89% to +0.11%, close to w0wa.
- **Growth (fσ8, E_G)**: within 1–2% of ΛCDM and w0wa; not decisive with the expected errors.
- **Criterion, fixed now:** the model is disfavoured if the full-DESI or Euclid value of D_H/r_d at z = 2.33 or z = 1.48 lies outside the 95% band of the model by more than twice its own measurement error; it is supported (not confirmed) if both values lie within the 68% band of the model plus one measurement error, while the ΛCDM best fit lies more than two measurement errors away.

## 7. Limits

- The intervals are those of the model given its assumptions; they do not include the numerical noise of CLASS (about ±0.4 in χ², `revisione_v19/`) or the modelling choices (uniform exchange, created matter following the local flow, N-body correction).
- ΛCDM and w0wa are single best fits: their own spread is not shown.
- Equal-weight sample of 400 points: medians are known to about 0.05σ, the 68% limits to about 0.1σ.

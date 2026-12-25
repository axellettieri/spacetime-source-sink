# Final run with the stellar clock: protocol fixed before the run

Written on 19 December 2026, before any run of the final analysis (modified CLASS and cobaya, full likelihoods)
with the stellar clock. It is not a blind test: section 6 lists what was already known.

## 1. Questions

1. How does the model compare with ΛCDM and with w0wa when the event clock is the observed cosmic star-formation
   history? This is the clock of the original hypothesis and has no tuned parameter. The final analysis so far
   (since v1.2) used the clock from the N-body simulation, whose threshold was tuned.
2. What are the true best fits of ΛCDM, w0wa and the model with Union3, DES-Dovekie and DESY5? In v1.5 those
   minimizations did not move from their starting point (note on version 1.8 of the article).

## 2. What is fixed

**Model and code.** As in the final analysis: CLASS v3.4.3 with `code/class_ivac.patch`, cobaya 3.6.2, the theory
wrapper `code/cobaya/ivac_theory.py` (H0 from the closure, no cosmological constant). The only change for the stellar
runs is the clock table.

**Stellar clock.** `code/cobaya/clock_stellare.dat`, written by `code/cobaya/orologio_stellare.py`
(sha256 `d18be4f356134e29f3e0b909c011c28b8cd195e2b81969eacc9abbfbf753ce15`, checked by the launcher).

- Star-formation rate per comoving volume: ψ(z) = (1+z)^2.7 / (1 + ((1+z)/2.9)^5.6), Madau & Dickinson (2014),
  equation 15. It is the function used since v1.0 in the quick comparison (`code/fit3.py`).
- Events per unit ln a: ψ / E(z), with E(z) = sqrt(0.3 (1+z)³ + 0.7), the cosmology assumed by Madau & Dickinson.
  (The quick comparison uses the expansion rate of the model itself; a table needs a fixed one.)
- The clock starts at z = 30 and its integral is normalised to 1 today; the normalisation is absorbed by α and γ.
- Same grid as the emergent clock (4000 rows in ln a).

These choices were made once, before any fit with the table, and are not varied. No parameter of the clock is free.

**Data.** Those of the final analysis: Planck 2018 low-ℓ TT and EE (SRoll2), Planck NPIPE CamSpec TTTEEE, ACT DR6
lensing, DESI DR2 BAO, one supernova sample (Pantheon+, Union3, DES-Dovekie or DESY5), and, in the runs with weak
lensing, KiDS-Legacy and DES Y6 cosmic shear (`shear_like.py`). The inputs are the stored cobaya files of the
published runs; only the supernova likelihood and the clock table are replaced.

**Non-linear spectrum of the model.** HMcode with the correction measured on the paired N-body simulations of the
emergent clock, with the settings of the published runs (`IVAC_NBODY_KMAX=2`). The correction is reused for the
stellar clock; it has not been measured again. As a bracket, the stellar clock is also run with HMcode alone. Both
are reported; the reference is the run with the correction, as for the emergent clock.

**Runs** (`lancia_stellare.py`, 33 searches):

| Stage | Data | Models | Starts |
|---|---|---|---|
| nl | no weak lensing, Pantheon+ | ΛCDM, w0wa, emergent clock, stellar clock | 1 |
| pp | weak lensing, Pantheon+ | ΛCDM, w0wa, emergent clock, stellar clock, stellar clock with HMcode alone | 1 |
| sn | weak lensing, Union3 / DES-Dovekie / DESY5 | ΛCDM, w0wa, emergent clock, stellar clock | 2 |

**Starting points.** Stages nl and pp: the published minima (the lower of the minimizer's and the chain's); the
stellar clock starts from the quick fit of section 6. Stage sn: every model is started twice, from its own result of
stage pp and from that point moved by the shift that the quick fit (section 6) finds between Pantheon+ and the new
sample. The degeneracies (α–γ, w0–wa) are curved and the optimum moves along them when the supernova sample changes;
the second start puts the search near the new optimum, and the two results check each other. The lower of the two is
used; their difference is reported. ΛCDM is treated like the other models, although its shifts are negligible.

**Minimizer.** `cerca_minimo.py`, the same for every model, with the settings in the file. The parameters are moved
along axes taken from the posterior covariance of the earlier chains: every axis is probed at ±2σ (and at ±1σ where
the two sides differ), the steps are applied together, and Py-BOBYQA is then run on the axes of the cosmological
parameters (radius from 1σ to 0.05σ), with the nuisance parameters following by regression. This is repeated until a
sweep and the BOBYQA step after it each gain less than 0.25 in −log posterior (0.5 in χ²). A search that does not
reach this is continued from its best point up to two more times; if it still has not converged it is reported as
not converged, with what its last step gained. The minimizer was tested on a synthetic function with noise and
narrow valleys (`prova_ricerca.py`) and on a reduced version of the whole run (BAO, supernovae and priors in place
of the CMB), where it was compared with cobaya's BOBYQA.

## 3. Statistic

As in v1.6 and v1.8: Δ = [2 × (−log posterior at the best fit) − constants of the uniform priors] of the model, minus
the same for ΛCDM. The Gaussian priors of the nuisance parameters stay in. Number of extra parameters with respect to
ΛCDM: w0wa 2; emergent clock 2 (α and γ replace Λ, and the tuned threshold is counted); stellar clock 1. The
significance quoted is the two-sided Gaussian equivalent of the χ² probability of −Δ with that number of degrees of
freedom.

## 4. What is reported, whatever the result

- The whole table written by `lancia_stellare.py riassunto`: every stage, every model, both runs of the stellar
  clock, the convergence of every search, and the difference between the two starts of every search of stage sn.
- The reference row is: weak lensing, Pantheon+, stellar clock with the N-body correction. No other row is promoted
  to the headline after the fact.
- Best-fit parameters (α, γ, H0, w0, wa, Planck calibration) for every run.
- Any deviation from this protocol, listed with the results.

## 5. How the result will be read

- **Against w0wa.** "As good as w0wa" if the stellar clock is within 2 of w0wa in Δ on the reference row. If it is
  worse by more than 2, the statement is "w0wa fits better", even though w0wa has one parameter more.
- **Against ΛCDM.** The significance with one extra parameter is quoted as it comes. Below 2σ: no preference. Between
  2σ and 3σ: weak indication. Above 3σ: an indication at the level of the published w0wa results, not a detection.
- **Against the emergent clock.** If the stellar clock is worse than the emergent clock by more than 2 on the
  reference row, it will be said that the published result owed part of its fit to the tuned threshold.
- **In no case** is the result presented as a confirmation of the hypothesis. The same data prefer w0wa by a similar
  amount, and the clock-peak scan of v1.8 shows that an event rate peaking anywhere between redshift 1.4 and 2.6
  fits within about 2 in χ² of the best one. What can tell the model from an empirical curve are the data of full
  DESI and Euclid (predictions in the article, section 4.10).

## 6. What was already known (the test is not blind)

- The final analysis with the emergent clock (v1.6, v1.8): without weak lensing and Pantheon+, Δ = −8.77 for the
  model and −8.82 for w0wa; with weak lensing and Pantheon+, −6.78 and −8.81 (lowest minima).
- The quick comparison (DESI DR2 BAO, supernovae, compressed Planck priors; no weak lensing, no CMB spectra) with the
  stellar clock, since v1.0.
- On 19 December 2026 the stellar-clock table was fitted to the data of the quick comparison with the expansion
  history computed by the modified CLASS (`controllo_rapido_stellare.py`). Result, Δχ² with respect to ΛCDM
  (calibrated acoustic scale, see `../revisione_v18/calibrazione_19dic.md`):

  | Model | Pantheon+ | Union3 | DES-Dovekie | DESY5 |
  |---|---|---|---|---|
  | w0wa | −7.86 | −14.17 | −11.15 | −18.42 |
  | Stellar clock, quick code (`fit3.py`) | −8.82 | −13.96 | −11.55 | −18.64 |
  | Stellar clock, table through the modified CLASS | −8.92 | −13.99 | −11.62 | −18.69 |
  | Emergent clock, table through the modified CLASS | −9.31 | −13.49 | −11.67 | −18.48 |

  The starting point of the stellar runs is the Pantheon+ optimum of this fit: ω_b = 0.02240, ω_cdm = 0.11950,
  ln α = −2.3824, ln γ = 0.1087. There CLASS gives 100 θ_s = 1.04187, the same value as at the published best fit
  of the emergent clock. The shifts of the second starts of stage sn are the differences between the optima of
  this fit (and of the quick fits of ΛCDM and w0wa) for each supernova sample and for Pantheon+.
- Expectation written before the run: on the reference row a Δ between about −5 and −9, that is within about 2 of
  w0wa and between 2σ and 3σ with one extra parameter.

## 7. Known limits

- The N-body correction of the non-linear spectrum was measured for the emergent clock (section 2).
- The stellar clock is a fixed table computed with the Madau–Dickinson cosmology, not with the expansion of the
  model itself.
- The posterior of the stellar clock is searched with axes taken from the chain of the emergent clock; no chain is
  run for the stellar clock, so there are best fits but no credible intervals.
- The minimizer and its test were written for this run, with the assistance of an AI model (Claude, Anthropic), and
  have not been verified independently.

## 8. Additions after the run

Proposed on 22 December 2026 in the review of v1.9 (`../revisione_v19/revisione_fable.md`, section 7), before the
results of the refined minima, of the N-body correction for the stellar clock and of the chains were known; copied
into this file on 25 December 2026, unchanged except for the first sentence of item (3), which now names where the
new values are.

(1) A review found that five stored minima are not the lowest values known (cross-sample check) and that every Δ has
a numerical uncertainty of about ±0.5 (two numerical states of CLASS). The table of 21 December stays as run; a
second table gives the lowest value known for every model, after third starts from the points found by the check
(stage rf). (2) Monte Carlo chains are run for the reference row only, to give intervals; they are called converged
when every cosmological parameter has R−1 < 0.02 across the chains, preliminary below 0.1, and are not used to change
any best fit. (3) The N-body correction is measured for the stellar clock and the best fits are repeated with it
(stage nb; column "own N-body correction" of `risultati_stellare/risultati_stellare.md`). The reference row stays
the one fixed above; the new values are reported next to it. If they differ from the reference by less than 1, the
borrowed correction is confirmed as adequate; if by more, both are quoted and the reason is looked for.

Outcome, for the record: (1) the refined searches are in the table (the lowest result of each model is used); the
cross-sample table is in `../revisione_v19/controllo_incrociato.md`. (2) After four runs of the chains the worst R−1
is 0.074: preliminary. (3) The reference row moves from −12.22 to −12.34: the borrowed correction is adequate.

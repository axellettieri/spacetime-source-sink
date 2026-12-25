# Space created by events instead of dark energy: a source–sink model confronted with the data

**Pasquale Axel Lettieri** ([ORCID 0009-0001-0756-6467](https://orcid.org/0009-0001-0756-6467)) · Independent researcher, Novedrate (CO), Italy · [axellettieri83@gmail.com](mailto:axellettieri83@gmail.com) · 25 December 2026 · draft v1.9.1 · DOI [10.5281/zenodo.24250555](https://doi.org/10.5281/zenodo.24250555)

## Abstract

A model that explains the accelerated expansion without dark energy as a separate substance: in its place there is space created by matter events and reabsorbed by masses. With the original event clock of the hypothesis, the observed star-formation history, the model has only one parameter more than ΛCDM and no parameter tuned on the data. In the final analysis (full Planck likelihoods, ACT DR6 lensing, DESI DR2, Pantheon+ and KiDS-Legacy and DES Y6 weak lensing), carried out under a protocol fixed before the calculation and with the nuisance-parameter priors included, the model improves the χ² of ΛCDM by 11.8–12.3, that is 3.4–3.5 nominal sigma; w0wa, with two extra parameters, improves it by 10.0–10.4 (2.7–2.8 sigma). The model therefore describes the data as well as w0wa, with one parameter fewer: the difference between the two, 1.8, is below the threshold of 2 fixed in the protocol. Under the protocol the preference over ΛCDM is an indication, not a detection. The sigmas are nominal, because the models are not nested; many variants of the model were tried during the work; the DESI and supernova distances had already been used to choose its form; and the result exceeded the expectation written before the calculation (an improvement between 5 and 9). Every value has a numerical uncertainty of about ±0.5. Without weak lensing the model improves the χ² by 8.6 (2.9 sigma) and w0wa by 9.7 (2.7 sigma). With the emergent clock of the simulations, whose threshold is chosen on the data, the improvement with lensing is smaller (7.7–8.2). Versions 1.3–1.5 reported wrong values, because they left out the nuisance-parameter priors and did not count the threshold (note on version 1.6), and versions 1.6–1.8 values that were not minima for the other supernova samples (note on version 1.8). The DESI structure-growth measurements do not distinguish the models.

The event rate was taken in two independent ways: from the observed star-formation history, and from the gravitational collapse of matter, computed with N-body simulations and with Press–Schechter theory. Without weak lensing the two clocks give the same fit; with lensing the stellar clock, which has no parameters, does better than the emergent one, but much of the difference lies in the term most affected by the numerical noise and should not be read as a preference (section 4.0.5).

If masses keep absorbing space after the space created by recent events is used up, the model predicts that the expansion stops in about 30 billion years and that the universe recollapses in about 45–50 billion years. This depends on the form of the sink: in the model the absorption per unit mass grows with the expansion; with a sink that dilutes like matter, which fits the reference data equally well in a quick comparison (section 4.0.4), there is no recollapse. The model does not explain the Hubble tension, and its local version is excluded by the data.

A series of exploratory numerical experiments on graphs shows that a local creation rule can produce a diffuse effect; that a closed energy budget yields cycles of expansion and collapse; and that a moving object made of internal signals slows its own time and contracts, as in relativity, with deviations that shrink as the object grows relative to the graph's grain. These experiments are two-dimensional toys and are not a derivation of the model.

The model makes numerical predictions for the full DESI data and for Euclid, deposited before their release: with the emergent clock on 17 November 2026 and with the stellar clock on 24 December 2026 (section 4.10). The sharpest prediction concerns the radial distance of the acoustic oscillations at high redshift: longer than in ΛCDM by 0.7–0.9% between redshift 1.3 and 2.3, and longer than in w0wa by 0.2–0.3%. The decision criterion is fixed in advance. The analysis has not been independently verified by a cosmologist; three critical reviews, the last made by a second artificial intelligence model, found the errors corrected in versions 1.6, 1.8 and 1.9.

### Note on version 1.9 (new calculations and corrections)

This version contains the calculations announced in version 1.8, made between 19 and 24 December 2026, and two corrections.

1. **Stellar clock in the final analysis.** The model with the observed star-formation history as clock (one parameter more than ΛCDM, no threshold) has been run with the final analysis. The calculation follows a protocol written on 19 December, before any run (`code/lensing_ufficiale/protocollo_stellare.md`): the same data, code and minimizer for every model, with the reference row and the reading rules fixed in advance. With weak lensing and Pantheon+ the model improves the χ² of ΛCDM by 11.8–12.3 (3.4–3.5 nominal sigma), w0wa by 10.0–10.4 (2.7–2.8 sigma). Under the protocol the model is "as good as w0wa", and the preference over ΛCDM is "an indication at the level of the published w0wa results, not a detection" (section 4.0.5).
2. **True minima for every supernova sample.** Every model was minimized with every sample, from two starting points for those other than Pantheon+. The values of version 1.6 for Union3, DES-Dovekie and DESY5, which were not minima, are replaced. The new minimizer also finds lower minima with Pantheon+, for every model. A cross-check between the samples found five minima higher than the lowest value known; they were refined, and the table gives both values.
3. **The numerical noise, explained.** At the precision used, CLASS returns the CMB spectra in two numerical states, which a change of a parameter by one part in a billion, or even less, swaps. In the χ² of the high-multipole Planck likelihood the difference between the two states reaches 0.7–0.8. This is the origin of the noise of about ±0.5 on every difference already quoted in earlier versions, and of the fact that some stored minima are not reproduced when their files are read back. The best points are now stored with 17 digits.
4. **Own N-body correction.** The correction of the non-linear spectrum was borrowed from the emergent clock; it has now been measured for the stellar clock with eight new paired simulations. It differs from the old one by 2% at most, and the reference row changes by 0.1.
5. **Monte Carlo chains.** Eight independent chains for the reference row (about 99,000 points after burn-in) give preliminary intervals. The convergence between the chains is R−1 ≤ 0.07, above the threshold of 0.02 of version 1.4.
6. **Frozen predictions.** From the chains, the predictions of the stellar clock for full DESI and Euclid were computed, with a decision criterion. They were deposited on 24 December 2026, before those data (section 4.10; DOI [10.5281/zenodo.25617863](https://doi.org/10.5281/zenodo.25617863)).
7. **Correction: density growth and the E_G statistic.** Versions 1.5–1.8 pointed to the separation between density growth and velocity growth, measurable with the E_G statistic, as what could distinguish the model. That was wrong. Gravitational lensing responds to the excess mass, the product of the mean density and the contrast, which uniformly created matter does not change. Computed on the chain sample, the model's E_G stays within 1–2% of ΛCDM's, far below the precision of current measurements (10–15%). The slow growth of the density contrast depends largely on how the contrast is defined, relative to a growing mean density. For the same reason the model's σ8 and S8 are not comparable with survey values (section 4.0.2).
8. **Correction: calibration of the quick comparison.** In the quick comparison (compressed Planck priors) the constraint on the acoustic scale l_A was applied 10 standard deviations (0.3%) away from the value measured by Planck: the approximate sound-horizon formula used by the code had never been calibrated. With the scale calibrated, every model with a decreasing dark energy gains between 1.3 and 2.4 relative to ΛCDM, w0wa as much as the model, and the comparisons among them change by 0.25 at most: no conclusion changes. The numbers of section 4.0.4 are now the calibrated ones; those of sections 4.1–4.9 are the old ones (`code/revisione_v18/calibrazione_19dic.md`). The final analysis is not affected.

The material of this version was reviewed by a second artificial intelligence model (Claude Fable 5.2, Anthropic). The review found the two numerical states of item 3, the minima that were not the lowest of item 2, and a memory defect in the simulation code; its report (in Italian) is in `code/revisione_v19/`. It is not an independent verification.

### Note on version 1.8 (corrections)

A second review of the whole work (18 December 2026) found further errors in the published material and ran two checks never done before. This version corrects the text; it contains no new calculation with the final analysis.

1. **Supernova samples.** The minimizations with Union3, DES-Dovekie and DESY5 (version 1.5, reused in the corrected table of version 1.6) did not move from their starting point, the Pantheon+ minimum: the best-fit parameters are the same to the third digit for all samples (w0 = −0.861, wa = −0.553 or −0.554; α = 0.1139). Those rows are therefore not minima and underestimate the improvement of both models. In the quick comparison, where the minimization works, a model held at the Pantheon+ minimum loses 2–4 in χ² with Union3 and DESY5 (up to 1 more for w0wa than for the model) and 0.1–0.3 with DES-Dovekie. The probable cause is the numerical noise of the calculation (about ±0.5 in χ²), which hides slopes of a few units from the minimizer. The rows stay in the tables, marked as not minimized, until they are recomputed.
2. **Where the difference with weak lensing comes from.** Version 1.6 attributed the difference between the model and w0wa to the lensing nuisance parameters. That was wrong: their priors cost the same for the three models (about 2.8 in χ²). The difference comes from the absolute calibration of Planck: with weak lensing, ΛCDM and the model push it to 2.3–2.5 sigma from its nominal value (prior χ² 5.35 and 6.18), while w0wa does not (0.48). The comparison with weak lensing hinges on this single parameter and must be read with caution.
3. **Which minima.** The row "with weak lensing, Pantheon+" of version 1.6 mixed minima from different runs. With the lowest minimum of each model the values are −8.8 for w0wa and −6.8 for the model, instead of −9.2 and −6.3: the difference is within the numerical noise, and both are now reported.
4. **The clock.** The note that closed the fixed-clock test of version 1.7 (repository only) said that the model's preference depends on a clock "tuned to late events". That was misleading. The observed star-formation history, the original clock of the hypothesis, is a late clock with no tuned parameter. The atomic-cooling clock proposed for that test counts matter entering haloes, not events that dissipate energy, and was a poor substitute. In the quick comparison, moving the peak of the event rate, the best fit falls between redshift 1.4 and 2.2 depending on the supernova sample; the observed star-formation peak, at 1.9, loses at most 0.3 in χ² (section 4.0.4). The stellar clock, which gives the model one parameter more than ΛCDM and no threshold, has not been run with the final analysis.
5. **The form of the sink.** A sink that dilutes like matter (each unit of mass absorbs at a fixed rate) had never been tested. In the quick comparison it fits Pantheon+ like the sink of this article (−7.55 against −7.31) and the other samples worse by 1–3, and the expansion never stops. The recollapse is a consequence of the form chosen for the sink, not a prediction of the hypothesis.

The numbers of these checks are in section 4.0.4, where since version 1.9 they are replaced by the calibrated ones (note on version 1.9, item 8); scripts and tables are in `code/revisione_v18/`. The stellar clock was then run with the final analysis in version 1.9.

### Note on version 1.6 (corrections)

A critical review of the work (December 2026) found errors that change the conclusions of versions 1.3–1.5. This version corrects them:

1. **Statistics.** The models were compared on the likelihood χ² only, removing all prior terms. But the Gaussian priors on the nuisance parameters (Planck calibrations, KiDS and DES redshift distributions, intrinsic alignments and shear calibration) are external information, identical for all models, and must be included; only the normalisation constants of the uniform priors, which differ between models, should be removed. With this correction w0wa gains more than the model, and with weak lensing it comes out ahead (for the supernova samples other than Pantheon+ the values are not minima: note on version 1.8).
2. **Parameters.** The final analysis uses the emergent clock of the 250 Mpc simulation with density threshold 10, chosen among six thresholds by comparing them with the same data. The threshold is therefore a fitted parameter: the model has two parameters more than ΛCDM, like w0wa, not one. Many variants (clocks, sink forms, thresholds) were tried before the final form; the significance must be read as obtained a posteriori.
3. **The sink.** In the code the sink is a constant comoving density times the collapsed matter fraction: it is not diluted by the expansion, and the absorption per unit mass grows as a³. The description "proportional to the absorbing mass" was inaccurate. The future recollapse depends on this choice: with a sink that dilutes like matter, at the same present strength, there is no recollapse.
4. **The emergent clock** comes from a ΛCDM simulation without exchange, held fixed in all chains: it is not the model's own structure-formation history.
5. **Weak lensing.** The statement that lensing is neutral for the model and penalizes w0wa falls with correction 1. The non-linear part was changed three times during the work, and the agreement between seeds and boxes of the simulations is worse than stated (0.002 in the large box, up to 0.009 in the small one; 1–1.5% between the boxes).
6. **Claims toned down.** Recomputing the predictions with the final analysis measures the stability of the calculation, it is not a confirmation; the "line" in the (w0, wa) plane was derived with the stellar clock of the preliminary analyses and is really a band.
7. **Literature and reproducibility.** The model belongs to the family of geodesic interacting vacuum models (Wands, De-Santiago and Wang 2012; Borges and Wands 2017), where the separation between density and velocity growth is already known. References to these works and to the tools and data used have been added, and the minima files are now in the repository.

The corrected numbers are in the table of section 4.0.3; the calculation is in `code/lensing_ufficiale/confronto_con_priori.py`.

## 1. Introduction

The starting hypothesis is that spacetime is not a given container but the product of physical events: every event that dissipates energy creates space, and masses reabsorb it. In this reading dark energy is not a substance: it is the balance of space created and not yet reabsorbed.

The hypothesis arose qualitatively from the picture of the universe as a causal graph, whose nodes are events and whose links are cause–effect relations (Bombelli, Lee, Meyer and Sorkin, 1987). This work translates it into a minimal cosmological model, testable against data, within general relativity.

The observational context favours models of this kind. In 2025 the DESI collaboration reported a preference for time-varying dark energy, between 2.8 and 4.2 sigma depending on the supernova sample, described with the w0wa parametrization. The form preferred by the data is a dark energy that first grows and then declines. A model with a source that runs out and an absorption that continues produces exactly this form.

There were three initial goals: explain the accelerated expansion, explain the Hubble tension through locally non-uniform expansion, and obtain a recollapsing universe. The first is supported, under the conditions discussed in the text; the second is not; the third is obtained only with one form of the sink, which the reference data do not prefer to a form without recollapse (section 4.0.4).

## 2. The model

The model is an interacting vacuum that exchanges energy with matter, in a flat universe described by general relativity. The created space has energy density ρx and behaves as vacuum energy; matter has density ρm. The exchange Q conserves total energy:

```latex
\dot\rho_x = Q, \qquad \dot\rho_m + 3H\rho_m = -Q, \qquad H^2 = \frac{8\pi G}{3}\,(\rho_m+\rho_r+\rho_x)
```

The exchange is the difference between a source, proportional to the event rate, and a sink, proportional to the absorbing mass:

```latex
Q = \alpha\,\psi(z)\,(1+z)^3 \;-\; \gamma\,M(z), \qquad M(z)=\int \psi\,dt
```

Here ψ is the event rate per comoving volume, α the space created per event and γ the sink strength. In the implementation the sink is a constant comoving density times the collapsed matter fraction: it is not diluted by the expansion, so the absorption per unit mass grows as a³ (note on version 1.6). Initially ρx is zero: all of it is created by events. There are two free parameters for this component (α and γ), against one for ΛCDM and three for w0wa: with the stellar clock, which has no parameters, the model has one parameter more than ΛCDM. With the emergent clock the collapse threshold, chosen on the data, is added, for a total of two parameters more than ΛCDM, like w0wa. The normalisation of the clock is absorbed by α and γ, so their values are not comparable from one clock to the other.

**Two event clocks.** The rate ψ was taken in two independent ways.

| Clock | What counts as an event | Where it comes from |
| --- | --- | --- |
| Stellar | Star formation | Observed history (Madau and Dickinson 2014) |
| Emergent | Matter entering a collapsed region for the first time | N-body simulations of this work and Press–Schechter theory |

With the emergent clock, the source is proportional to the matter collapsing per unit time and the sink to the fraction of matter already collapsed.

**Variants tested.** A source not diluted by the expansion is excluded by the data. Three forms of the sink were tested (proportional to the created space, constant, proportional to the accumulated mass): they fit today's data equally well but lead to different fates. The form proportional to the created space gives eternal expansion; the other two lead to collapse.

**Perturbations.** The exchange is treated as diffuse: matter loses or gains energy uniformly, with no momentum exchange in its own rest frame. Structure growth follows the corresponding equation; in the cosmic microwave background spectrum the model enters as an effective fluid, with a correction to the lensing amplitude computed from the growth equations (about 0.98).

## 3. Data and method

The model is compared with three families of data: supernovae, baryon acoustic oscillations and the cosmic microwave background.

| Data | Detail |
| --- | --- |
| Pantheon+ supernovae | 1590 supernova light curves with the official selection (redshift above 0.01), full covariance matrix |
| Union3 and DES-Dovekie supernovae | Alternative samples, used as a check |
| DESI DR2 | 13 baryon acoustic oscillation measurements |
| Planck 2018 | Full TT, TE, EE spectrum (plik-lite likelihood) with a prior on the optical depth; alternatively the compressed distance priors for quick comparisons |
| Structure growth | 7 fσ8 measurements (6dFGS, SDSS MGS, BOSS DR12, eBOSS DR16), from the compilation of Alam et al. 2021, used as a check |

**Two levels of comparison.** The quick comparison uses the compressed Planck priors and takes seconds; it is used to explore variants. The full comparison computes the CMB spectrum with CAMB and uses the sound horizon computed by CAMB; the main results refer to it.

**Statistics.** For each model the χ² minimum is found and compared with that of ΛCDM on the same data. The difference is converted into nominal sigma for the number of extra parameters. The models are not exactly nested, so the sigma values are indicative. For the stellar-clock model a full Markov chain (32 walkers, 3000 steps) was also run to derive the uncertainties on the future.

**Simulations.** The emergent clock comes from particle-mesh N-body simulations: 512³ particles, boxes from 125 to 1000 Mpc, on a GPU. Without events, large-scale structure growth reproduces linear theory to within 2%.

**Final analysis.** The results of section 4.0 come from a more complete analysis, carried out after the first versions of the article. The energy exchange was implemented in the Boltzmann code CLASS (v3.4.3, patch published with the code), which computes the CMB, lensing and distances exactly, with the non-linear part from HMcode. Sampling uses cobaya with the full likelihoods: Planck 2018 low multipoles (TT and EE), Planck NPIPE CamSpec high multipoles (TT, TE, EE), ACT DR6 + Planck CMB lensing, DESI DR2 and Pantheon+. The same data and code are used for ΛCDM, w0wa and the model. For each model four Monte Carlo chains were run to a convergence R−1 ≈ 0.015, and the best fit was found with a minimizer started from the chains. Models were compared on the sum of the likelihood χ² values, without the prior terms. This is right for the normalisation constants of the uniform priors, which differ between models, but not for the Gaussian priors on the nuisance parameters, identical for all: the correct comparison, which includes them, is in section 4.0.3.

**Galaxy weak lensing.** In version 1.3 the final analysis also includes the cosmic shear of two surveys, with their official data, covariances and nuisance parameters, rewritten as cobaya modules:

| Data | Details |
| --- | --- |
| KiDS-Legacy | COSEBIs E_n (n = 1–6), 6 redshift bins, angles 2–300′, 126 points; intrinsic alignments depending on galaxy mass and correlated shifts of the redshift distributions, with the official priors |
| DES Y6 | ξ± correlation functions, 4 bins, the official scale cuts of the NLA analysis (267 points); redshift-distribution uncertainty modes and multiplicative shear calibration with the official joint prior; full-sky projection |

Baryonic effects are described with HMcode 2020 with free heating temperature. The lensing kernel uses the matter density computed by CLASS, because matter is not conserved in the model. The modules were validated against the official chains: for KiDS-Legacy the χ² at the reference point is 127.2 against 127.3 from the official code; for DES Y6 the χ² at points of the official chain agree within 0.05–0.8.

**HMcode fixes for the model.** Implementing the model in HMcode (inside CLASS) revealed two errors in the previous version: HMcode did not see the model's vacuum density, and so assumed a matter-only universe in its growth history, and the baryon fraction used the initial dark matter instead of the present one, which in the model has changed. In versions 1.0–1.2 these errors affected only the approximate weak-lensing comparison; the main results use the non-linear part only in CMB lensing, where its weight is small. Both are fixed in the patch published with the code; the growth is now taken from the CLASS linear spectrum.

**Paired simulations for the non-linear part.** HMcode is calibrated on ΛCDM. To test it on the model, paired N-body simulations were run, ΛCDM and the model with the same initial conditions, each at its own best fit: 512³ particles, 640³ grid, boxes of 1000 and 250 Mpc, two seeds per box, starting at z = 49. The energy exchange is reproduced by adding particles of positive or negative mass distributed uniformly, with the local mean velocity. We measure the ratio R between the non-linear growth of the model and that of ΛCDM at equal linear spectrum; most resolution errors cancel in R. The result corrects the model's non-linear spectrum in the lensing likelihood (section 4.0.1).

## 4. Results

### 4.0 Final results (full analysis, December 2026)

**The reference result of version 1.9 is in section 4.0.5**: the stellar clock and new minima for every model. This section and the three that follow report the analysis with the emergent clock of versions 1.2–1.8; their minima are superseded by those of section 4.0.5.

With modified CLASS and the full likelihoods (section 3, Final analysis) the model improves the fit as much as w0wa. The clock used is the emergent one of the 250 Mpc simulation with threshold 10, chosen on the data: counting the threshold, the model has two parameters more than ΛCDM, like w0wa. The table reports the likelihood χ² only; the correct comparison, with the nuisance-parameter priors, is in section 4.0.3.

| Data | w0wa − ΛCDM | Model − ΛCDM |
| --- | --- | --- |
| Planck low multipoles, TT | +0.6 | +1.7 |
| Planck low multipoles, EE | −0.9 | −0.2 |
| Planck NPIPE CamSpec, TT TE EE | −2.4 | −2.5 |
| ACT DR6 + Planck lensing | −0.5 | −0.1 |
| DESI DR2 | −2.2 | −4.2 |
| Pantheon+ | −2.4 | −2.6 |
| **Total Δχ²** | **−7.7** (2 extra parameters) | **−8.0** (1 extra parameter) |
| Nominal significance | 2.3 sigma | 2.8 sigma |

The improvement comes mainly from the DESI distances and the supernovae, with a contribution from the high-multipole CMB. Compared with w0wa the model fits DESI better and low-multipole Planck slightly worse. The difference between the two, 0.3, is within the numerical noise of the calculation (about ±0.5 in χ²).

The exchange parameters are α = 0.113 ± 0.004 and γ = 1.4 ± 0.4. Otherwise: H0 = 67.7 ± 0.6 km/s/Mpc (ΛCDM 68.1 ± 0.3; w0wa 67.5 ± 0.6), Ωm today = 0.38 ± 0.03 (ΛCDM 0.303 ± 0.004), σ8 = 0.67 ± 0.05 and S8 = 0.75 ± 0.02 (ΛCDM 0.810 and 0.814). For w0wa we get w0 = −0.84 ± 0.05 and wa = −0.59 ± 0.20, as DESI does. The high Ωm and the low σ8 are the same thing seen from two sides: the matter returned by the sink is diffuse, raises the mean density and dilutes the contrasts. Weak-lensing measurements, which are derived assuming ΛCDM, must be compared with the model in an equivalent way (section 4.11).

Sections 4.1–4.9 report the preliminary analyses, faster and more approximate (compressed Planck or plik-lite, simplified background code). They remain useful to compare variants and supernova samples, but the reference numbers are those of the final analysis. The numbers of the quick comparison in those sections were computed before the calibration of the acoustic scale (note on version 1.9, item 8): with the calibration the models with a decreasing dark energy gain 1.3–2.4 more relative to ΛCDM, and the comparisons among them change by 0.25 at most.

### 4.0.1 With galaxy weak lensing (version 1.3)

Adding KiDS-Legacy and DES Y6 (section 3), all models were re-minimized three times, each time restarting from the previous minimum, until χ² stabilized.

| Data | w0wa − ΛCDM | Model − ΛCDM |
| --- | --- | --- |
| Planck low multipoles, TT | −0.2 | +1.1 |
| Planck low multipoles, EE | −0.4 | −1.1 |
| Planck NPIPE CamSpec, TT TE EE | +0.2 | −1.2 |
| ACT DR6 + Planck lensing | −0.4 | −0.3 |
| DESI DR2 | −2.4 | −3.7 |
| Pantheon+ | −2.5 | −2.7 |
| KiDS-Legacy | +0.4 | −1.1 |
| DES Y6 | +1.2 | +1.0 |
| **Total Δχ²** | **−4.2** (2 extra parameters) | **−7.9** (1 extra parameter; −7.7 restarting from the chains) |
| Nominal significance | 1.5 sigma | 2.8 sigma |

The model column uses the non-linear spectrum corrected with the simulations. On the likelihood χ² alone weak lensing looks neutral for the model (−0.1) and penalizing for w0wa (+1.5); including the Gaussian priors, above all the one on the absolute calibration of Planck, reverses the picture, and w0wa comes out ahead (section 4.0.3). At the best fit H0 = 67.4 km/s/Mpc, Ωm = 0.395, σ8 = 0.647, S8 = 0.743, α = 0.114 and γ = 1.53; the baryon heating goes to the lower edge of the allowed range (log T = 7.3–7.35, weak baryonic effect), as for ΛCDM.

**Effect of the non-linear part.**

| Model non-linear spectrum | Total Δχ² | of which weak lensing |
| --- | --- | --- |
| HMcode with constant-vacuum growth (superseded approximation) | −2.5 | +5.0 |
| HMcode with the model's true growth | −7.2 | +0.5 |
| Corrected with the simulations, correction held beyond k ≈ 3/Mpc | −7.7 | +0.3 |
| Corrected with the simulations, correction taken to 1 beyond k = 2–4/Mpc | −7.9 | −0.1 |

The simulations show that at redshift 0.5 and above the non-linear growth of the model is that of ΛCDM within 1–3%, and HMcode with the true growth reproduces it within 2–4% up to k ≈ 1/Mpc. Close to today, however, HMcode fails: at z = 0 and k ≈ 0.5/Mpc the simulated ratio is 0.98, HMcode with the true growth gives 0.84 and the constant-growth version 0.79. The +5 penalty of the approximate version was therefore a flaw of HMcode, not of the data. Different seeds give R equal within 0.002 in the large box and within 0.009 in the small one, and the two boxes differ by 1–1.5% where they overlap; the simulations are reliable up to k ≈ 2/Mpc, and the difference between the last two rows (0.2) measures the uncertainty due to the smallest scales.

**Comparison with the literature.** In the collaborations' own analyses weak lensing does not strengthen w0wa either: for KiDS-Legacy w0wa does not improve significantly on ΛCDM with lensing alone (cosmic shear plus CMB lensing), and combining all probes the tension is 2.6 sigma (Reischke et al. 2025, [arXiv:2512.11041](https://arxiv.org/abs/2512.11041)); with all DES probes plus DESI and the CMB the preference for w0wa is 3.0 sigma, with w0 = −0.82 ± 0.05 and wa = −0.63 (+0.21, −0.18) (DES Collaboration 2026, [arXiv:2605.27221](https://arxiv.org/abs/2605.27221)), close to the point predicted by the model (section 4.10). Those analyses use data and combinations different from ours, so the numbers are not directly comparable.

**Full chains (version 1.4).** For ΛCDM and the model, full Monte Carlo chains with lensing were run, with all 43–44 parameters free: 4 chains per model, about 135,000 accepted points each. Discarding the first 30%, the Gelman–Rubin convergence of every cosmological parameter is R−1 < 0.02 (almost all below 0.005); cobaya's global criterion, which combines all parameters, stays at 0.05 for ΛCDM and 0.12 for the model, slowed by a few nuisance parameters (Planck and DES calibrations). 68% intervals:

| Parameter | Model | ΛCDM |
| --- | --- | --- |
| H0 (km/s/Mpc) | 67.7 ± 0.6 | 68.15 ± 0.24 |
| Ωm | 0.382 ± 0.030 | — |
| σ8 | 0.666 ± 0.040 | 0.810 ± 0.004 |
| S8 | 0.749 ± 0.017 | — |
| α | 0.1131 ± 0.0035 | — |
| γ | 1.39 ± 0.37 | — |
| n_s | 0.9646 ± 0.0033 | 0.9690 ± 0.0032 |

The difference of the chains' mean χ² is −7.6, and the minimizers restarted from the best chain points give −7.7 (12822.1 against 12829.8): the three estimates (−7.9, −7.7, −7.6) agree within the numerical noise, and the reference value is the most cautious of those at the minima, −7.7. The source α is measured to 3%; the sink γ much less well (27%): the data require a sink but do not pin down its strength. This is to be read within the model: if the model is right, the data require γ ≈ 1.4 ± 0.4; the underlying signal, a dark energy that seems to change with time, also admits other interpretations, such as w0wa.

**Limitations.** The simulation correction is measured only at the best-fit cosmology (which moves very little) and is applied as a multiplicative factor also on top of baryonic effects; the simulations are particle-mesh, without baryons. ΛCDM and w0wa keep HMcode, calibrated on ΛCDM. For w0wa with lensing there are only χ² minima.

### 4.0.2 Other supernova samples and structure growth (version 1.5)

**Warning (version 1.8).** The minimizations of this section with Union3, DES-Dovekie and DESY5 did not move from the Pantheon+ minimum: the values in the table are not minima and underestimate the improvement of both models (note on version 1.8).

**Supernova samples.** The final analysis with lensing was redone replacing Pantheon+ with Union3, with DES-Dovekie (DES-SN5YR recalibrated, [arXiv:2511.07517](https://arxiv.org/abs/2511.07517)) and, for comparison, with DES-SN5YR in its original calibration (DESY5), later superseded by Dovekie. For each sample the three models were re-minimized with all the other data.

| Supernovae | w0wa − ΛCDM (2 parameters) | Model − ΛCDM (1 parameter) |
| --- | --- | --- |
| Pantheon+ (reference) | −4.2 (1.5 sigma) | −7.7 (2.8 sigma) |
| Union3 | −6.2 (2.0 sigma) | −10.2 (3.2 sigma) |
| DES-Dovekie | −7.2 (2.2 sigma) | −9.9 (3.1 sigma) |
| DESY5, original calibration (superseded) | −10.6 (2.8 sigma) | −14.8 (3.8 sigma) |

With the three current samples the significance of the model ranges from 2.8 to 3.2 sigma; the 3.8 sigma value is obtained only with the original calibration of DES-SN5YR, superseded by the recalibration, and is reported for comparison only. On the likelihood χ² alone the model does better than w0wa by 2.7–4.2 in all cases; including the nuisance-parameter priors and counting the clock threshold reverses the comparison (section 4.0.3). The samples share many supernovae, especially at low redshift: they are not independent and must not be combined. The reference remains Pantheon+, the most cautious.

**Structure growth.** The DESI DR1 fσ8 measurements (ShapeFit full-shape analysis, 6 redshift bins between 0.3 and 1.5; [arXiv:2411.12021](https://arxiv.org/abs/2411.12021)) were compared with the three models, with diagonal errors only.

| Model | χ² (6 points) |
| --- | --- |
| ΛCDM | 4.77 |
| w0wa | 4.54 |
| Model | 4.79 |

The three models are indistinguishable. In the model, however, density growth and velocity growth separate: uniformly created matter dilutes the contrasts, and at z ≈ 0.3 the density grows with f = 0.25 against 0.67 in ΛCDM (σ8 decreases slightly from z = 0.3 to today); the added matter follows the flow, though, and the velocities, which are what the distortions measure, grow as in ΛCDM. Without this term the model would have χ² = 25. The result depends on the assumption, the same as in the simulations, that the exchange is uniform and that created matter follows the local flow.

**Correction (version 1.9).** Versions 1.5–1.8 added that a comparison of density growth (gravitational lensing) and velocity growth, for example with the E_G statistic, could distinguish the model. It cannot. Lensing responds to the excess mass, the product of the mean density and the contrast, which uniformly created matter does not change (section 4.7). In the model E_G stays within 1–2% of ΛCDM (section 4.10), far below the precision of current measurements. The slow growth of the contrast depends largely on how the contrast is defined, relative to a growing mean density. The calculation is in `code/lensing_ufficiale/fsigma8.py`.

### 4.0.3 Corrected comparison, with the nuisance-parameter priors (version 1.6)

The tables of sections 4.0–4.0.2 report the likelihood χ² only. The correct comparison includes the Gaussian priors on the nuisance parameters, identical for all models, and removes only the normalisation constants of the uniform priors (note on version 1.6). Values at the minima, Δ relative to ΛCDM:

| Data | w0wa (2 parameters) | Model (2 parameters, counting the threshold) |
| --- | --- | --- |
| Without weak lensing, Pantheon+ | −8.8 (2.5 sigma) | −8.8 (2.5 sigma) |
| With weak lensing, Pantheon+ (as in version 1.6) | −9.2 (2.6 sigma) | −6.3 (2.0 sigma) |
| With weak lensing, Pantheon+ (lowest minimum of each model) | −8.8 (2.5 sigma) | −6.8 (2.1 sigma) |
| With weak lensing, Union3 (not minimized) | −10.8 (2.8 sigma) | −9.5 (2.6 sigma) |
| With weak lensing, DES-Dovekie (not minimized) | −11.7 (3.0 sigma) | −9.0 (2.5 sigma) |
| With weak lensing, DESY5 (superseded calibration; not minimized) | −15.3 (3.5 sigma) | −14.2 (3.3 sigma) |

The model and w0wa are equivalent without weak lensing; with lensing and Pantheon+ w0wa is ahead by 2.0–2.9 in χ². The rows for Union3, DES-Dovekie and DESY5 are not minima: the minimizers did not move from the Pantheon+ minimum, and both models are underestimated there, by an estimated 2–4 for Union3 and DESY5 and 0.1–0.3 for DES-Dovekie (note on version 1.8). The difference with weak lensing does not come from the lensing nuisance parameters, as version 1.6 said: their priors cost 2.75, 2.78 and 2.80 for ΛCDM, w0wa and the model. It comes from the absolute calibration of Planck, which ΛCDM and the model push to 1.0058 and 1.0062 (prior χ² 5.35 and 6.18, at 2.3–2.5 sigma from the nominal value), while w0wa leaves it at 1.0017 (0.48). The comparison with weak lensing therefore hinges on a single calibration parameter. The numerical noise of the minima is about ±0.5–1.

**Superseded (version 1.9).** The minimizer of section 4.0.5 finds lower minima for every model: with lensing and Pantheon+ w0wa improves on ΛCDM by 10.44 instead of 8.8 and the emergent clock by 8.16 instead of 6.8, and there are now true minima for the other samples. The rows of this table are kept for the record. With the stellar clock, which has no threshold, the model has one parameter fewer and reaches 3.4–3.5 nominal sigma (section 4.0.5).

### 4.0.4 Checks of the second review (version 1.8)

These checks use the quick comparison (compressed Planck priors, DESI DR2 and supernovae, stellar clock; no weak lensing and no full CMB spectra): they are indications and do not replace the final analysis. Since version 1.9 the values are those with the acoustic scale calibrated (note on version 1.9, item 8). Δχ² relative to ΛCDM:

| Variant | Pantheon+ | Union3 | DES-Dovekie | DESY5 |
| --- | --- | --- | --- | --- |
| w0wa (2 extra parameters) | −7.86 | −14.17 | −11.15 | −18.42 |
| Sink on the accumulated mass, not diluted (this article) | −8.82 | −13.96 | −11.55 | −18.64 |
| Sink diluted like matter (fixed absorption per unit mass) | −9.11 | −10.90 | −10.44 | −16.03 |
| Source only, no sink | +9.73 | +7.53 | +12.80 | +16.14 |

**Sink.** With the sink diluted like matter the fit is the same with Pantheon+ and worse by 1–3 with the other samples, and the expansion never stops (no turnaround within 250 billion years). With the sink of this article the expansion stops in about 29 billion years and the collapse comes in about 47 (30 and 48 before the calibration). With the reference sample the data do not choose between the two forms: the recollapse is not a prediction of the hypothesis. The source alone is worse than ΛCDM by 7.5–16, as found before (section 4.2).

**Peak of the clock.** Same model, moving the redshift at which the event rate peaks:

| Peak redshift | Pantheon+ | Union3 | DES-Dovekie |
| --- | --- | --- | --- |
| 0.58 | +7.85 | −6.78 | +0.40 |
| 0.97 | −1.81 | −12.24 | −6.91 |
| 1.37 | −6.74 | −14.20 | −10.42 |
| 1.86 (observed star formation) | −8.82 | −13.96 | −11.55 |
| 2.16 | −9.03 | −13.27 | −11.42 |
| 2.56 | −8.79 | −12.16 | −10.88 |
| 3.15 | −7.99 | −10.54 | −9.81 |
| 5.42 | −5.22 | −6.54 | −6.65 |
| 12.00 | −2.78 | −3.54 | −4.02 |

The best fit falls between 1.4 and 2.2 depending on the sample; the observed peak of star formation loses at most 0.25 relative to the best, in all three. Early clocks give less: with the peak at redshift 5.4 the gain is between −5.2 and −6.7, close to the value of about −4 estimated for the atomic-cooling clock of the test closed in version 1.7 (an estimate made without the calibration). A peak below redshift 1 worsens the fit. With the observed clock there is no threshold to tune.

**A minimizer that does not move.** Keeping each model at its Pantheon+ minimum and changing the supernova sample, w0wa loses 3.96 (Union3), 0.32 (DES-Dovekie) and 2.62 (DESY5) relative to its true minimum, the model 2.85, 0.11 and 2.09. This is the estimate, quoted in the note on version 1.8, of how much the rows of section 4.0.3 for those samples underestimate the two models. In the final analysis of version 1.9 the true minima have been computed (section 4.0.5).

The scripts (`quick.py`, `quick_clock.py`, `quick_calibrato.py`) and the full tables, calibrated and not, are in `code/revisione_v18/`.

### 4.0.5 The stellar clock in the final analysis (version 1.9)

The calculation follows a protocol written on 19 December 2026, before any run (`code/lensing_ufficiale/protocollo_stellare.md`). The clock is the star-formation history of Madau and Dickinson (2014), read from a table fixed in advance and with no free parameter: the model has one parameter more than ΛCDM. Data, code and treatment of the non-linear part are those of the final analysis. Every model is minimized with the same minimizer (`cerca_minimo.py`), with every supernova sample, from two starting points for the samples other than Pantheon+. The statistic is that of section 4.0.3. The protocol fixes the reference row (weak lensing, Pantheon+, stellar clock with the N-body correction) and the reading rules:

- "as good as w0wa" if the difference from w0wa on the reference row is within 2;
- above 3 sigma over ΛCDM, "an indication at the level of the published w0wa results, not a detection";
- in no case a confirmation of the hypothesis.

The test is not blind: the quick comparison with the same clock was already known (section 4.0.4).

The 33 searches were made on 21 December 2026 and refined on 22 and 23 December (see below). The table gives the Δ relative to ΛCDM (χ² plus the Gaussian nuisance priors) at the lowest of the starting points. In brackets the nominal sigma for the extra parameters: 2 for w0wa, 2 for the emergent clock (counting the threshold), 1 for the stellar clock.

| Data | w0wa | Emergent clock | Stellar clock | Stellar clock, HMcode only | Stellar clock, own N-body correction |
| --- | --- | --- | --- | --- | --- |
| Without weak lensing, Pantheon+ | −9.73 (2.7) | −9.10 (2.6) | −8.63 (2.9) | | |
| **With weak lensing, Pantheon+ (reference)** | −10.44 (2.8) | −8.16 (2.4) | **−12.22 (3.5)** | −11.21 (3.3) | −12.34 (3.5) |
| With weak lensing, Union3 | −16.38 (3.6) | −11.01 (2.9) | −15.84 (4.0) | | −15.77 (4.0) |
| With weak lensing, DES-Dovekie | −13.25 (3.2) | −10.07 (2.7) | −14.40 (3.8) | | −14.76 (3.8) |
| With weak lensing, DESY5 (superseded calibration) | −20.07 (4.1) | −15.58 (3.5) | −20.53 (4.5) | | −21.04 (4.6) |

Every Δ has a numerical uncertainty of about ±0.5 (see below): the two decimals are not significant. The full table, with every search and its parameters, is in `code/lensing_ufficiale/risultati_stellare/risultati_stellare.md`.

**Reading under the protocol.** On the reference row the stellar clock is ahead of w0wa by 1.8: below the threshold of 2, so the model is as good as w0wa, with one parameter fewer. It is not "better than w0wa". On the other rows with lensing the difference ranges from −1.2 to +0.5. The preference over ΛCDM is 3.5 nominal sigma: an indication, not a detection. The stellar clock does not do worse than the emergent one: the tuned threshold of the emergent clock had not bought a better fit.

**Lowest minima known.** The runs with different supernova samples differ only in the supernova likelihood, which depends only on the expansion history. The posterior of each model for each sample can therefore be evaluated at every point found for that model with any sample. This cross-check (`code/revisione_v19/controllo_incrociato.py`) found five stored minima higher than the lowest value known, by 0.14–0.88 in χ². Five new searches started from those points (22 December) and are already included in the table. After them differences of up to 0.43 remain, almost all for ΛCDM. With the lowest value known for every model, ΛCDM included, the reference row becomes:

| Reference row | w0wa | Emergent clock | Stellar clock |
| --- | --- | --- | --- |
| Minima of the searches | −10.44 (2.8) | −8.16 (2.4) | −12.22 (3.5) |
| Lowest known for every model | −10.00 (2.7) | −7.73 (2.3) | −11.79 (3.4) |
| ΔAIC, minima of the searches (lowest known) | −6.4 (−6.0) | −4.2 (−3.7) | −10.2 (−9.8) |

The difference between the first two rows is a measure of the uncertainty of the minima; the reading does not change. The Akaike criterion (ΔAIC = Δ plus 2 for every extra parameter) does not require nested models and gives the same order. To fall below 3 sigma the ΛCDM minimum would have to be lower by about 2.8 in χ²: far more than anything seen.

**The numerical noise.** At the precision used, CLASS returns the CMB spectra in two numerical states. The same point always gives the same spectrum, but a change of a parameter by one part in 10⁹, or even 10¹⁵, moves it from one state to the other about half of the time (`code/revisione_v19/rumore_class.txt`). In the high-multipole Planck χ² the difference reaches 0.7–0.8. The minimizer ends in the low state; a point stored with few digits can fall into the other, which is why some minima were not reproduced when their files were read back. Earlier this had been wrongly attributed to something else. It follows that every −log posterior is defined to ±0.2–0.4 and every Δ to about ±0.5, and that differences between models below 1 cannot be decided. A direct test on the server evaluated every minimum also at eight points moved by 10⁻⁹. With the mean of those points in place of the minimum, the Δ of the searches of 21 December become −12.20 for the stellar clock, −10.91 for w0wa and −8.47 for the emergent clock, instead of −11.88, −10.44 and −8.16: they change by 0.3–0.5 and the reading does not change (`code/lensing_ufficiale/risultati_stellare/rumore/`, added in version 1.9.1).

**Where the gain comes from.** At the search of 21 December (Δ = −11.88) the terms are: DESI −3.7, supernovae −2.5, high-multipole Planck −3.0, Gaussian priors −1.9 (almost all the absolute calibration of Planck), ACT lensing −0.9, KiDS-Legacy −1.3, DES Y6 +1.4, low-multipole Planck 0.0. Half of the gain comes from the DESI and supernova distances, already used to choose the form of the model in the quick comparison.

**Caveats.** The number must be read with these qualifications.

- *Nominal sigma.* The model does not contain ΛCDM as a special case (α and γ replace Λ): turning the Δ into sigma with the χ² distribution is a convention, not a theorem.
- *Expectation exceeded.* The protocol expected a Δ between −5 and −9 on the reference row, that is between 2 and 3 sigma. It came out at −12.2. Part of this comes from the new minimizer: with the same data w0wa went from −8.8 to −10.4 and the emergent clock from −6.8 to −8.2. The minima of versions 1.2–1.8 therefore underestimated every model.
- *Variants tried.* During the work twelve positions of the clock peak, several sink forms, six thresholds of the emergent clock, two clocks and several treatments of the non-linear spectrum were tried. The stellar clock is that of the original hypothesis and was fixed before the run, but a trials factor cannot be computed, and the 3.5 sigma does not include it.
- *Samples not independent.* The four rows with lensing share DESI, the CMB and many supernovae: the values from 3.5 to 4.6 sigma are not four confirmations. The DESY5 row uses a calibration already replaced by DES-Dovekie.
- *N-body correction.* With HMcode alone the Δ is −11.21 (3.3 sigma): the correction moves it by 1.0, little more than the numerical uncertainty.
- *Stellar against emergent.* Without weak lensing the two clocks are even (−8.63 and −9.10). With lensing the difference (4.1) lies largely in the high-multipole Planck term, the one of the two numerical states. It is not a preference for star formation.

**Own N-body correction.** Eight paired simulations (512³ particles, 1000 and 250 Mpc boxes, two seeds) were run on four V100 cards with a rewritten version of the code (`code/nbody/nbody_ivac_v2.py`): the first version never released the card's memory, and a first attempt ended with a crash of the machine whose cause was not established. In the test on the card the two versions give the same spectra to within 3.4·10⁻⁷. The correction C(k, z) of the stellar clock differs from the borrowed one by 2% at most: at z = 0 it is 1.181 against 1.158 at k = 0.5/Mpc and 1.135 against 1.111 at k = 1/Mpc; elsewhere it differs by 1% or less. With its own correction the reference row moves from −12.22 to −12.34: less than 1, so under the rule written beforehand the borrowed correction was adequate. Both corrections are 0.97 at k = 0.1/Mpc and z = 0, where on large scales a value close to 1 would be expected: this is not yet understood (`code/lensing_ufficiale/risultati_stellare/nbody_st/`).

**Monte Carlo chains.** For the reference row eight independent chains, with the borrowed N-body correction, gave about 99,000 points after discarding the first 30% of each. The convergence between the chains is R−1 ≤ 0.04 on every parameter, ≤ 0.07 discarding the first half: the means are known to about 0.1 sigma, but the threshold of 0.02 of version 1.4 is not reached. The intervals are therefore preliminary. 68% intervals (`code/lensing_ufficiale/risultati_catena/`):

| Parameter | Stellar clock | Best fit |
| --- | --- | --- |
| H0 (km/s/Mpc) | 67.76 ± 0.58 | 67.56 |
| Ωm today | 0.393 ± 0.030 | 0.401 |
| σ8 | 0.647 ± 0.040 | 0.635 |
| S8 | 0.738 ± 0.017 | 0.735 |
| α | 0.0915 ± 0.0026 | 0.0916 |
| γ | 1.03 ± 0.23 | 1.08 |
| n_s | 0.9647 ± 0.0033 | 0.9635 |
| r_drag (Mpc) | 147.46 ± 0.18 | 147.47 |

α and γ are not comparable with those of the emergent clock, because the normalisation of the clock is different (section 2). As with the emergent clock, the source is well measured (3%) and the sink much less (22%): the data require a sink, but do not fix its strength well.

**Additions to the protocol.** The protocol did not foresee the cross-check, the new searches of 22 December, the own N-body correction and the chains. They were added after the run of 21 December. Their reading rules were written on 22 December in the review report, before their results were seen: the table of 21 December stays as computed, next to the one with the lowest minima known; the chains serve only for intervals and change no minimum; if the own correction changes the reference row by less than 1, the borrowed one is adequate. The text is copied at the end of the protocol, with its dates.

### 4.1 Main comparison

With full Planck, DESI DR2 and Pantheon+, the source–sink model improves the ΛCDM χ² by 8.3–8.8 points, as much as w0wa, with one parameter fewer.

| Model | Extra parameters vs ΛCDM | χ² | Difference from ΛCDM |
| --- | --- | --- | --- |
| ΛCDM | 0 | 2008.70 | 0 |
| w0wa | 2 | 2000.01 | −8.7 |
| Source–sink, stellar clock, sink on accumulated mass | 1 | 2000.36 | −8.3 |
| Source–sink, stellar clock, sink on created space | 1 | 1999.94 | −8.8 |
| Source–sink, emergent clock (simulation) | 1, plus the clock threshold | 2000.03 | −8.7 |
| Source–sink, emergent clock (theory) | 1, plus the minimum mass | 2000.31 | −8.4 |

The model's expansion history matches that of the best-fit w0wa to within 0.2% up to redshift 5. The resulting Hubble constant is 67.7 km/s/Mpc.

### 4.2 Both ingredients are needed

In the quick comparison the source alone worsens the fit (+9.1) and the sink alone improves it only slightly (from −1.4 to −2.1); together they give −7.3 to −7.7. The exact shape of the clock is not decisive: a generic source that declines with expansion gives −6.7.

### 4.3 The emergent clock

The clock computed from the collapse of matter works as well as the observed one, provided events start early: between 7 and 11% of matter collapsed at redshift 3 and between 55 and 61% today. With Press–Schechter theory this corresponds to halos above 10^10–10^11 solar masses, i.e. those hosting galaxies; with minimum masses of 10^12 or more the fit is lost. In the simulations the result holds at all resolutions and seeds tested, but the density threshold that produces it changes with resolution: the particle-mesh method is not enough to fix the minimum mass.

### 4.4 Other supernova samples

| Supernovae | Stellar clock | Emergent clock | Nominal sigma |
| --- | --- | --- | --- |
| Pantheon+ | −8.3 | −8.7 | 2.9 |
| Union3 | −13.0 | −12.7 | 3.6 |
| DES-Dovekie | −10.9 | −11.0 | 3.3 |

Counting the emergent-clock threshold as a parameter too, the sigma values drop to 2.5, 3.1 and 2.9.

### 4.5 Negative results

- **Hubble tension.** Not explained: the model gives H0 = 67.7, like ΛCDM.
- **Faster local expansion.** The velocity data of nearby galaxies show no sign of faster local expansion, to within 1%; the 8% needed for the tension is excluded at more than 15 sigma. No environmental dependence (−0.6 ± 0.6%), measured with the 2M++ density and velocity map (Carrick et al. 2015).
- **Local version in simulation.** If created space stays near the events, local expansion increases, but by at most 3.6 percentage points within 75 Mpc and 0.2 within 300 Mpc: at least ten times less than needed.
- **Local exchange.** Local absorption of space by masses is excluded; local return of energy to all matter is excluded by the limits on the Sun's mass variation; return to dark matter alone is disfavoured at about 3 sigma.
- **Average of events instead of accumulation.** A component proportional to the average event density in the visible past worsens the fit by 104 points.

### 4.6 Energy budget

The source converts about 9% of matter into space, about 4.5 kg for every kg of stars formed. This is about 3000 times the energy that stars dissipate: the event acts as a trigger, not as the energy source, and the model does not explain this factor.

### 4.7 Matter, gravitational lensing and structure growth

The model predicts that matter today is 39–40% of the total, against 30% in ΛCDM, but this does not conflict with independent lensing and growth measurements. The matter returned by the sink is distributed uniformly: it raises the mean density and dilutes the contrasts in the same proportion, so their product, which is what lensing measures, stays that of ΛCDM.

| Redshift | Matter relative to ΛCDM | Contrast relative to ΛCDM | Lensing source relative to ΛCDM |
| --- | --- | --- | --- |
| 0 | 1.31 | 0.78 | 1.03 |
| 0.2 | 1.10 | 0.92 | 1.01 |
| 0.5 | 0.99 | 1.01 | 1.00 |
| 1 | 0.97 | 1.04 | 1.01 |
| 2 | 0.99 | 1.03 | 1.01 |

Values for the stellar clock; with the emergent clock they differ by less than 0.5% in the last column. Weighted over the typical weak-lensing distances, the signal amplitude is 1.004 times that of ΛCDM (w0wa: 1.017).

| Measurement | Observed value | Where the model stands |
| --- | --- | --- |
| Weak lensing, KiDS-Legacy ([arXiv:2503.19441](https://arxiv.org/abs/2503.19441)) | S8 = 0.815 (+0.016, −0.021) | Like ΛCDM with Planck parameters (about 0.81–0.82): consistent |
| Weak lensing and clustering, DES Year 6 ([arXiv:2601.14559](https://arxiv.org/abs/2601.14559)) | S8 = 0.789 ± 0.012 | Like ΛCDM: about 2 sigma above, the same mild tension as the standard model |
| Growth rate, 7 fσ8 measurements | — | χ² = 5.8 against 6.3 for ΛCDM |

Two consequences. First, the check is passed: the higher matter fraction is not a problem. Second, the model is nearly indistinguishable from w0wa in these measurements too: lensing, galaxy clustering and growth rate all see the same combination of matter and contrast. Cluster counts were not computed; they are expected to change little, because the added matter is diffuse and recent, but this remains to be checked.

### 4.8 A testable prediction: the line in the (w0, wa) plane

In plain words: dark-energy measurements are published as two numbers, w0 (what it is like today) and wa (how different it was in the past). Here the model is not replaced by w0wa, but translated into those two numbers to compare it with published measurements. Translated, it says that the effect grew in the past and is declining today.

In the preliminary analyses with the stellar clock the model has a single free parameter more than ΛCDM, the sink strength (with the emergent clock the threshold is added and the line becomes a band; note on version 1.6). As it varies, the (w0, wa) point moves along a line, like a train on its track, while w0wa can occupy the whole plane. If future measurements fall off that line, the model is ruled out.

Since the model has one parameter fewer than w0wa, its points lie on a line. For each sink strength the (w0, wa) pair reproducing the model's expansion history was found (to within 0.5% up to redshift 2.5). With the stellar clock and the sink on accumulated mass, the line is:

```latex
w_a \simeq -0.41 \;-\; 1.61\,(1+w_0)
```

With the other two sink forms the slope is −1.46 (constant sink) and −1.23 (sink on created space); the starting point is the same. The line does not pass through ΛCDM (w0 = −1, wa = 0): without the sink the model gives w0 = −0.97 and wa = −0.46, and is excluded by the data.

| Supernovae | Model: w0, wa | Free w0wa on the same data: w0, wa |
| --- | --- | --- |
| Pantheon+ | −0.82, −0.70 | −0.86, −0.51 |
| DES-Dovekie | −0.81, −0.72 | −0.83, −0.63 |
| DES Year 5 (earlier version) | −0.76, −0.79 | −0.77, −0.77 |
| Union3 | −0.72, −0.85 | −0.70, −0.98 |

Quick comparison (compressed Planck). In all four samples the point preferred by free w0wa lies within 0.2 in wa of the model's line, i.e. within the current uncertainty on wa (about ±0.2). With Pantheon+ the model fixes wa between −0.75 and −0.65, a range about four times narrower than that of free w0wa.

This is the prediction that upcoming data can falsify: when the uncertainty on wa drops below 0.1, the measured point must lie on the line. The direction along which current data are uncertain has a different slope (about −2.9), so the two lines diverge away from their crossing point, near w0 = −0.78.

### 4.9 Uncertainties with the emergent clock

A full Markov chain (emcee, 32 walkers, 7 parameters, 5040 steps) with the emergent clock from the fine-resolution simulation (250 Mpc box, threshold 10), the full Planck spectrum, DESI DR2 and Pantheon+ gives these intervals:

| Quantity | Central value | 68% interval | 95% interval |
| --- | --- | --- | --- |
| χ² improvement over ΛCDM | −8.48 |  |  |
| H0 (km/s/Mpc) | 67.9 | 67.3 – 68.6 | 66.7 – 69.4 |
| Matter today (fraction) | 0.38 | 0.34 – 0.41 | 0.30 – 0.44 |
| Equivalent w0 | −0.84 | −0.88 – −0.80 | −0.94 – −0.76 |
| Equivalent wa | −0.61 | −0.67 – −0.54 | −0.73 – −0.46 |
| ln γ (sink strength) | 0.32 | −0.10 – 0.58 | −1.33 – 0.78 |

The model fixes wa with an uncertainty of about ±0.065, against about ±0.2 for free w0wa on the same data. The central point lies close to the line of section 4.8, which for w0 = −0.84 gives wa ≈ −0.67. Extending the chain from 3000 to 5040 steps changed the values by less than 0.01: the results are stable. The kept steps are 24 times the autocorrelation time, slightly fewer than the recommended 30–50; the central values are solid, the ends of the 95% intervals should be taken as indicative.

### 4.10 Predictions for upcoming data: full DESI and Euclid

The following predictions were computed on 17 November 2026, before the release of the cosmological results of the full five-year DESI survey and of Euclid DR1 (expected between late 2026 and 2027), and deposited with a certified date on Zenodo. They come from 400 parameter combinations drawn from the chain of section 4.9; for comparison, the ΛCDM model that best describes the same current data is shown.

**The (w0, wa) point.** The model predicts w0 = −0.84 (−0.88 – −0.80) and wa = −0.61 (−0.67 – −0.54), on the line of section 4.8. A combined measurement that places wa outside this interval by more than twice its own uncertainty, or that brings the point back to ΛCDM (w0 = −1, wa = 0), rules the model out.

**Baryon acoustic oscillation distances (DESI).** Ratios between distance and sound horizon r\_d at the redshifts of the DESI samples. 68% intervals.

| Sample | Quantity | Model | ΛCDM | Model − ΛCDM | DESI DR2 measured |
| --- | --- | --- | --- | --- | --- |
| BGS (z = 0.295) | DV/r\_d | 7.915 (7.878 – 7.954) | 7.949 | −0.43% | 7.942 ± 0.076 |
| LRG1 (z = 0.510) | DM/r\_d | 13.271 (13.214 – 13.327) | 13.331 | −0.45% | 13.588 ± 0.168 |
| LRG1 (z = 0.510) | DH/r\_d | 22.400 (22.321 – 22.479) | 22.559 | −0.70% | 21.863 ± 0.429 |
| LRG2 (z = 0.706) | DM/r\_d | 17.420 (17.361 – 17.479) | 17.504 | −0.48% | 17.351 ± 0.180 |
| LRG2 (z = 0.706) | DH/r\_d | 19.979 (19.913 – 20.045) | 20.061 | −0.41% | 19.455 ± 0.334 |
| LRG3+ELG1 (z = 0.934) | DM/r\_d | 21.688 (21.627 – 21.751) | 21.780 | −0.42% | 21.576 ± 0.162 |
| LRG3+ELG1 (z = 0.934) | DH/r\_d | 17.514 (17.467 – 17.563) | 17.515 | −0.01% | 17.641 ± 0.201 |
| ELG2 (z = 1.321) | DM/r\_d | 27.781 (27.717 – 27.844) | 27.856 | −0.27% | 27.601 ± 0.325 |
| ELG2 (z = 1.321) | DH/r\_d | 14.130 (14.107 – 14.155) | 14.059 | +0.51% | 14.176 ± 0.225 |
| QSO (z = 1.484) | DM/r\_d | 29.987 (29.923 – 30.053) | 30.050 | −0.21% | 30.512 ± 0.764 |
| QSO (z = 1.484) | DH/r\_d | 12.967 (12.950 – 12.985) | 12.884 | +0.65% | 12.817 ± 0.518 |
| Lya (z = 2.330) | DM/r\_d | 38.980 (38.916 – 39.042) | 38.971 | +0.02% | 38.989 ± 0.532 |
| Lya (z = 2.330) | DH/r\_d | 8.709 (8.701 – 8.718) | 8.637 | +0.83% | 8.632 ± 0.101 |

The model predicts shorter distances than ΛCDM up to z ≈ 1 (between −0.3 and −0.7%) and a longer radial distance DH at high redshift (+0.5% at z = 1.3, +0.8% at z = 2.3, in the Lyman-α forest of quasars).

**Growth rate of structure, fσ8 (DESI and Euclid).**

| Redshift | Model | ΛCDM | Model − ΛCDM |
| --- | --- | --- | --- |
| 0.29 | 0.464 (0.457 – 0.471) | 0.464 | −0.2% |
| 0.51 | 0.469 (0.462 – 0.476) | 0.468 | +0.2% |
| 0.71 | 0.461 (0.454 – 0.468) | 0.458 | +0.7% |
| 0.93 | 0.442 (0.436 – 0.449) | 0.437 | +1.2% |
| 1.00 | 0.436 (0.430 – 0.442) | 0.430 | +1.4% |
| 1.20 | 0.415 (0.409 – 0.421) | 0.408 | +1.8% |
| 1.40 | 0.393 (0.388 – 0.399) | 0.385 | +2.0% |
| 1.65 | 0.367 (0.362 – 0.371) | 0.359 | +2.1% |

The model predicts the same growth as ΛCDM up to z ≈ 0.5 and increasingly higher growth beyond, up to +2% at z = 1.65, in the range covered by Euclid.

**Gravitational lensing.** The product σ8·Ωm, which sets the amplitude of the weak-lensing signal, is 0.251 (0.245 – 0.258) against 0.244 for ΛCDM (+3%). The amplitude σ8 of matter alone, instead, is much lower: 0.67 (0.62 – 0.73) against 0.81, because the matter returned by the sink is diffuse and dilutes the contrasts. The S8 value published by surveys is derived assuming ΛCDM, so it should not be compared directly with this σ8.

**What can decide.** The differences from ΛCDM are small: less than 1% in the distances and up to 2% in the growth, comparable to the error of a single measured point. The decision will come from the combination of all points, i.e. the (w0, wa) point, and above all from full DESI and Euclid together. The final DESI data also include those of DR2, already used to fit the model: the fully independent test is Euclid, together with the new part of the DESI data.

**Recomputation with the final analysis (a stability check, not a test).** The tables above are those deposited on 17 November and are not changed. Recomputed on 40 samples from the final chains of section 4.0, the same quantities change by at most 0.3% (for example DV/r\_d at z = 0.295: 7.930 instead of 7.915; DH/r\_d at z = 2.33: 8.704 instead of 8.709; fσ8 at z = 1.5: 0.381 instead of 0.384), much less than the width of the intervals. The same holds for σ8 = 0.66 ± 0.04, S8 = 0.75 ± 0.02 and Ωm = 0.39 ± 0.03. The calculation is in `code/finali/` of the repository.

**Predictions with the stellar clock (24 December 2026).** From the chains of section 4.0.5 the predictions of the stellar clock were computed with the same method, with weak lensing among the data. They were frozen on 24 December 2026 and deposited on Zenodo on 25 December, before the data (DOI [10.5281/zenodo.25617863](https://doi.org/10.5281/zenodo.25617863)). The full document, with distances, H(z), fσ8, E_G and amplitudes, is `code/lensing_ufficiale/previsioni_stellare.md` and is not changed. The predictions agree with those of 17 November to within about 0.2%. The sharpest concerns the radial distance at high redshift (68% intervals; ΛCDM and w0wa at their best fit to the same data):

| Sample | z | DH/r\_d, stellar clock | ΛCDM | w0wa | DESI DR2 measured |
| --- | --- | --- | --- | --- | --- |
| ELG2 | 1.321 | 14.158 (14.143 – 14.173) | 14.054 | 14.133 | 14.176 ± 0.225 |
| QSO | 1.484 | 12.991 (12.980 – 13.004) | 12.878 | 12.961 | 12.817 ± 0.518 |
| Lya | 2.330 | 8.709 (8.702 – 8.717) | 8.631 | 8.684 | 8.632 ± 0.101 |

The model predicts DH/r\_d longer than in ΛCDM by 0.7–0.9% and longer than in w0wa by 0.2–0.3%, with a 68% band of about ±0.1%. The criterion is fixed in the document: the model is disfavoured if the full-DESI or Euclid value at z = 2.33 or z = 1.48 lies outside the 95% band of the model by more than twice its own measurement error; it is supported, not confirmed, if both values lie within the 68% band plus one measurement error while the ΛCDM best fit lies more than two errors away. Growth (fσ8, E_G) stays within 1–2% of ΛCDM and w0wa and is not decisive. The intervals include neither the numerical noise nor the modelling choices (uniform exchange, created matter following the flow, N-body correction).

### 4.11 Additional checks: CMB lensing, integrated Sachs–Wolfe effect, black holes

Computed on 200 parameter combinations drawn from the chain of section 4.9 and compared with the ΛCDM model that best describes the same data.

| Check | Model relative to ΛCDM (68%) | Measurement | Outcome |
| --- | --- | --- | --- |
| CMB lensing amplitude, multipoles 40–400 | 1.018 (1.004 – 1.036) | 1.025 ± 0.017, ACT + SPT + Planck ([arXiv:2504.20038](https://arxiv.org/abs/2504.20038)) | consistent |
| Integrated Sachs–Wolfe–galaxy correlation, z ≈ 0.6 | 0.96 (0.91 – 1.02) | 0.96 ± 0.30, unWISE and Planck ([arXiv:2110.13959](https://arxiv.org/abs/2110.13959)) | consistent |
| Same correlation, z ≈ 1.1 | 1.11 (1.09 – 1.13) |  | consistent |
| Same correlation, z ≈ 1.5 | 1.18 (1.16 – 1.19) |  | consistent |
| Energy returned to matter by the sink (fraction of today's critical density) | 0.091 (0.060 – 0.119) | mass of all black holes: about 4×10⁻⁴ ([arXiv:2110.15607](https://arxiv.org/abs/2110.15607)) | return to black holes alone excluded |

**CMB lensing.** The model predicts a signal 1.8% higher than ΛCDM: within the uncertainty of current measurements (1.7%) and in the same direction as the measured offset.

**Integrated Sachs–Wolfe effect.** The model predicts a slightly weaker effect than ΛCDM for nearby galaxies and a stronger one for distant galaxies (+11% at z ≈ 1.1, +18% at z ≈ 1.5). Current measurements have 30% errors and cannot distinguish the two models.

**Black holes.** If the energy absorbed by the sink ended up in black holes, as in models of black holes coupled to the expansion, their total mass today would be more than 200 times the estimated one. At most 0.5% of that energy can end up in black holes: the return must be diffuse, as the model assumes.

These checks use the same approximations as section 2 (effective fluid with the correction for the diffuse exchange) and, for the Sachs–Wolfe effect, a fixed relation between galaxies and matter. They do not replace a full analysis with the likelihoods of the individual measurements.

**Galaxy weak lensing (DES Y6, KiDS-Legacy).** The model's S8 = 0.75 cannot be compared with the value published by the surveys, which is derived assuming ΛCDM. For a fair comparison we computed the galaxy shear spectra predicted by the best-fit model in the redshift bins of the two surveys, and fitted them with ΛCDM as a survey would. The result is a ΛCDM-equivalent S8 of 0.79 for DES Y6 and 0.79 for KiDS-Legacy: in agreement with DES Y6 (0.789 ± 0.012, 3×2pt) and within about one sigma of KiDS-Legacy (0.815). The model is therefore not in tension with weak lensing. The shape of the spectra, however, is not identical to ΛCDM (a mismatch equivalent to a χ² of about 11 for DES and 5 for KiDS), and this difference may become a test. The comparison is approximate: simplified redshift distributions, no nuisance parameters (intrinsic alignments, photometric-redshift errors, baryonic effects), Gaussian covariance and non-linear part from HMcode, which is calibrated on ΛCDM. The calculation is in `code/lensing/`.

This approximate comparison is superseded by the analysis with the official likelihoods in section 4.0.1, which confirms its conclusion.

## 5. The future of the expansion

With the sink proportional to the accumulated mass, the model predicts that the expansion stops in about 30 billion years and that the universe recollapses. The recollapse depends on the fact that in the model the sink is not diluted by the expansion (the absorption per unit mass grows as a³); with a sink that dilutes like matter, at the same present strength, the expansion does not stop. In the quick comparison the diluted sink fits the reference data equally well (section 4.0.4). Two independent clocks give the same dates.

|  | Stellar clock (full chain) | Emergent clock (simulation) |
| --- | --- | --- |
| Created space used up | in 17 billion years (13–26) | in 16 |
| Expansion stops | in 31 (26–41) | in 29 |
| Maximum size | 3.2 times today's (2.6–4.7) | 3.0 |
| Collapse | in 49 (42–62) | in 45, end of simulation at one tenth of today's size |

68% intervals in parentheses. These values replace the rougher ones from the quick comparison; with the calibration of the acoustic scale, the times in the quick comparison shorten by 1–2 billion years (section 4.0.4). The future has not been recomputed with the chains of the stellar clock of the final analysis.

**The prediction is conditional.** The expansion stops because the energy of created space drops below zero: masses keep absorbing after the space created by the events counted in the model is used up. If absorption stopped at zero, a matter-only universe expanding forever would remain. Today's data do not distinguish the two cases. In the starting hypothesis all space, including that of the primordial expansion, is born from events, and absorption beyond zero is natural; but the model does not count primordial events, and this part remains an assumption.

**The simulated collapse.** In the N-body simulation carried past the turnaround, 99.9% of matter has collapsed by the end. Matter grows by about 80 times during the cycle, because the sink keeps returning energy to matter while the space deficit grows. No bounce appears: the model describes the collapse, not the restart.

## 6. Exploratory experiments on graphs

The model's equations are not derived from the causal graph. Eight numerical experiments explore whether the qualitative ideas of the hypothesis hold on graphs without coordinates. They are toys, almost all two-dimensional, with hand-chosen rules: they show that a behaviour is possible, not that it is the real one.

| Experiment | Question | Result |
| --- | --- | --- |
| 1. Growth of a causal set with source and sink | What separates events? | The graph width follows the link probability; the graph collapses to a chain only if the sink is present |
| 2. Gas on a ring | Does the rule "events create space, masses absorb it" produce expansion? | Expansion, halt and collapse without imposed equations; non-uniform expansion that averages out over large regions |
| 3. Triangle network without coordinates | Does space created at a point stay there? | Without relaxation new vertices create no distance; with weak relaxation space stays local; with strong relaxation it spreads everywhere (93%) |
| 4. Matter and events on the network, energy conserved | Are the two singularities equal? | From 4 vertices to about 11,000 and back to 4; identical mass and energy at start and end, but 300 particles at the start and a single object at the end |
| 5. Decay | What restarts a cycle? | Unstable singularity: cycles with the same maximum within 2%. Critical mass: cycles without singularity, maxima varying by 15%. Decay of every hot object: irregular equilibrium, no collapse |
| 6. Signals on the network | Is the maximum speed the same in every direction? What does space creation do? | Regular network: 10% difference between directions; random network: 2.4%, consistent with noise. Space creation delays signals and produces a horizon |
| 7. Moving clock | Does a moving object perform fewer internal events? | Yes: the slowdown approaches the relativistic factor as the object grows (2.03 against 2.29 at nine tenths of the maximum speed) |
| 8. Object held together by signals | Does a moving object contract? | Yes, if its length along the motion is set by signals rather than imposed. At eight tenths of the maximum speed the factor is 0.631 for a 97-link object, against 0.600 in relativity; the deviation shrinks with size (12.5%, 9.0%, 5.1% for 25, 49, 97 links) |

Four useful indications for the hypothesis.

- **Local rule, diffuse effect.** The data exclude a component concentrated near events. On the graph, creation can be local and the effect diffuse, if the geometry relaxes much faster than space is created. The experiment does not say why this should be so.
- **Cycles.** With a closed energy budget the universe returns to the minimal state with the same mass and the same energy. To restart, an instability is needed that triggers only in the extreme state, or when a critical mass is exceeded.
- **Time and motion.** Even on a graph with a single global step, the time of an object made of internal signals slows down when the object moves. Length contraction also appears, if the object's length along the motion is set by signals rather than imposed (experiment 8). Both effects approach the relativistic ones the larger the object is compared with the graph's grain. The graph, however, has a preferred frame, its own: a theorem by Bombelli, Henson and Sorkin shows that a network with a finite number of neighbours per node cannot represent a discrete spacetime without picking one, whereas causal sets sprinkled at random into spacetime avoid this.
- **When the sink switches on.** Can the graph fix α and γ? No: it has knobs of its own (heat dissipated per event, merging probability, absorption rate), and changing them changes the numbers. The comparison does give a qualitative indication. In the continuum model, when the created space reaches its maximum (z ≈ 1.1), only 5% of the space created until then has been reabsorbed: the sink switches on late, together with structures. In the graph with the original rule, where every particle absorbs from the start, the same fraction is 29–45% across eight variants of the rules. If only merged masses absorb (objects of mass at least 2), it drops to 12–37% and the cycles remain (three maxima equal within 2.2%). This rule goes in the direction of the data and we adopt it as a variant (parameter MMIN of experiment 5), but the 5% is not yet reproduced. Moreover, α ≈ 0.11 means that collapsing matter gives about 11% of its energy to space, far more than the gravitational energy released when structures form (about one part in a million): the energy exchange with dark matter remains a postulate, not a known mechanism.

## 7. Discussion

### 7.1 Strengths

- **Few parameters with a physical meaning.** Space created per event and space absorbed per mass, against the two descriptive parameters of w0wa.
- **A clock with no tuned parameters.** With the observed star formation the model has one parameter fewer than w0wa and fits the data as well as w0wa (section 4.0.5). The computed gravitational collapse, an independent clock, gives a similar fit without weak lensing.
- **A protocol and predictions fixed beforehand.** The analysis with the stellar clock follows a protocol written before the calculation, and the predictions for full DESI and Euclid are deposited before the data (sections 4.0.5 and 4.10).
- **A distinguishing prediction, with the sink of this article.** A created-space energy that becomes negative and an expansion that stops, unlike ΛCDM. With a sink diluted like matter the expansion does not stop (section 4.0.4).

### 7.2 Limitations

- **The signal is not new.** The statistical preference is largely the same that DESI reports for w0wa. The model offers a physical interpretation of it with one parameter fewer; it does not discover it.
- **The model is not preferred over w0wa.** With the stellar clock it is as good as w0wa: 1.8 in χ² on the reference row, below the threshold of 2 fixed in the protocol, and 1.1 in favour of w0wa without weak lensing. With the emergent clock, which has two extra parameters like w0wa, it is behind by 2.3 (section 4.0.5). Versions 1.3–1.5 overstated the result.
- **Nominal significance.** The 3.4–3.5 sigma over ΛCDM are nominal: the models are not nested, the result exceeded the expectation written before the calculation, and half of the gain comes from distances already used to choose the form of the model (section 4.0.5).
- **Choices made on the data.** Many variants (clocks, sink forms, thresholds, treatments of the non-linear part) were tried before the final form; the sigmas must be read as obtained a posteriori.
- **Numerical noise and minima.** CLASS returns the spectra in two numerical states, which give every Δ an uncertainty of about ±0.5 (section 4.0.5). Differences below about 1 cannot be decided. The minimizers of versions 1.5–1.8 had not moved from their starting point with the other supernova samples; the new one moves, but a cross-check found minima lower by up to 0.9, and the true minima may be lower still.
- **The mechanism is missing.** There is no theory saying why an event should create space, nor justifying a created energy about 3000 times larger than the dissipated one.
- **The clocks are taken from outside.** The emergent clock has a parameter chosen on the data (the collapse threshold), which must be counted, and comes from a ΛCDM simulation. The stellar clock is a table computed with the cosmology used by Madau and Dickinson, not with the model's own expansion.
- **Perturbations are treated approximately.** The effective fluid and the lensing correction hold for the diffuse exchange; CMB lensing and the integrated Sachs–Wolfe effect have been compared with data only in simplified form (section 4.11), cluster counts not yet.
- **Numerical limits of the final analysis.** The chains of the stellar clock are preliminary (R−1 up to 0.07); for ΛCDM and w0wa with lensing there are only minima. The model's non-linear part is calibrated with particle-mesh simulations, reliable up to k ≈ 2/Mpc and without baryons, and the correction on large scales near today (0.97 at k = 0.1/Mpc) is not yet understood.
- **The link with the causal graph is qualitative.** The experiments of section 6 do not derive the equations of section 2.
- **Few distinguishing predictions.** Expansion, lensing and growth coincide with those of w0wa to within 1–2%, and the E_G statistic with that of ΛCDM (note on version 1.9, item 7). What distinguishes the model is the radial distance at high redshift (0.2–0.3% longer than in w0wa, section 4.10), the band in the (w0, wa) plane of section 4.8, the link with the history of structures, and the future, which is not observable.
- **No independent verification.** Analysis and code were produced in work sessions assisted by an artificial intelligence model; several errors were found and corrected along the way, and others may remain. The review of version 1.9 was made by a second artificial intelligence model: it does not replace an independent verification.

### 7.3 Relation to the literature

| Work | Relation to this model |
| --- | --- |
| Geodesic interacting vacuum (Wands, De-Santiago and Wang 2012; Borges and Wands 2017; Martinelli et al. 2019) | The model belongs to this family: a vacuum exchanging energy with matter with no momentum exchange in its rest frame. The separation between density and velocity growth, and the care needed in interpreting redshift-space distortions in the presence of exchange (Kaeonikhom et al. 2023), are already discussed there. What is specific to this work is the form of the exchange, tied to the event rate. |
| DESI DR2 (arXiv:2503.14738) | Source of the preference for evolving dark energy; our w0wa values reproduce theirs |
| Interacting vacuum (broad literature) | The model is a special case, with the exchange tied to an astrophysical clock |
| Croker et al., cosmologically coupled black holes (arXiv:2405.12282); Ahlen et al. (2025) | Same idea of a source tied to star formation, without a sink; our source-only variant reproduces their H0 near 70. With DESI DR2 and the Madau star-formation history their model is disfavoured at about 2 sigma relative to ΛCDM (Ahlen et al. 2025); our source-only variant is also worse than ΛCDM (section 4.0.4) |
| Li and Zhang, cosmic sign reversal (arXiv:2506.18477) | They reconstruct from DESI DR2 data, without assuming a form, the energy exchange between dark matter and dark energy: the exchange reverses direction over time, from matter to dark energy in the past and the opposite today. This is the behaviour of our model, in which the source prevails first and the sink later |
| Luu, Qiu and Tye, lifespan of the universe (arXiv:2506.24011) | Collapse predicted by a different model (a light field plus a negative cosmological constant), with a total age of about 33 billion years |
| Sorkin, everpresent cosmological constant | Dark energy from causal sets, from random fluctuations instead of matter events |
| Bombelli, Henson and Sorkin, discreteness without symmetry breaking (arXiv:gr-qc/0605006) | Explains why the networks of section 6, with few neighbours per node, necessarily have a preferred frame, and why causal sets sprinkled at random into spacetime do not |

Proposals of a varying ratio between space and time in the early universe (varying speed of light, Hořava–Lifshitz gravity, causal dynamical triangulations) are close to the qualitative ideas discussed in section 6, but were not used in the calculations.

## 8. Conclusions and future work

Space created by matter events and reabsorbed by masses, instead of dark energy as a separate substance, describes current cosmological data as well as the w0wa parametrization. With the original clock of the hypothesis, the observed star-formation history, it does so with one parameter fewer than w0wa and with no tuned parameters. In the final analysis, carried out under a protocol fixed before the calculation, the preference over the standard model is 3.4–3.5 nominal sigma with weak lensing, against 2.7–2.8 for w0wa, and 2.9 without, against 2.7. It is an indication at the level of those published for w0wa, not a detection, and it is not a confirmation of the hypothesis. The same data prefer w0wa by similar amounts; the sigmas are nominal; many variants were tried; and in the quick comparison a clock peaking anywhere between redshift 1.4 and 2.6 fits within about 2 in χ² of the best one. The underlying signal is the one DESI describes with w0wa; the model offers a physical reading of it with one parameter fewer. If the model is right, the data require a sink (γ = 1.0 ± 0.2 with the stellar clock), but they do not fix its form: with a sink that dilutes like matter there is no recollapse. The structure-growth measurements are as compatible with the model as with ΛCDM, and the E_G statistic does not distinguish it (note on version 1.9, item 7). What can distinguish it is the radial distance at high redshift that full DESI and Euclid will measure, predicted and deposited before those data (section 4.10). Versions 1.3–1.5 reported wrong values, and versions 1.6–1.8 values that were not minima; every number in this article has a numerical uncertainty of about ±0.5 in χ².

The starting hypothesis comes out partly confirmed and partly refuted. The confirmed part is accumulation: created space persists, and the data accept this form while rejecting the alternatives tested. The refuted part is the locality of the effect: expansion is not faster where there are more events, and the Hubble tension remains unexplained.

Future work, in order of priority:

1. Independent verification of the main calculations by a cosmologist.
2. Comparison of the predictions deposited on 17 November and 24 December 2026 (section 4.10) with the full DESI data and with Euclid, as soon as they are released (the Euclid lensing measurements are expected in June 2027; Euclid Collaboration 2026), under the criterion fixed.
3. Chains of the stellar clock down to R−1 < 0.02, and chains for ΛCDM and w0wa with the same data; a higher numerical precision of CLASS, removing the two numerical states.
4. A full-shape analysis of DESI for a model in which matter is not conserved; higher-resolution simulations with baryons for the non-linear part, and an explanation of the correction on large scales; analysis of the integrated Sachs–Wolfe effect and cluster counts.
5. Emergent clock with a real halo finder, to fix the minimum mass without looking at the data.
6. A causal set growing event by event in more dimensions, with matter made of chains of events: the step that would link the equations to the graph, and an open problem in research too.

## Acknowledgements and use of artificial intelligence

Thanks to SuperTeox, who made his server with four V100 graphics cards available: the minimum searches, the simulations and the chains of version 1.9 were run on it.

The analysis code and the text were developed with the assistance of an artificial intelligence model (Claude, Anthropic). The hypothesis, the research direction and all choices are the author's, who takes responsibility for the content. The material of version 1.9 was reviewed by a second model (Claude Fable 5.2, Anthropic); the report is in `code/revisione_v19/`. None of these reviews is an independent verification.

## Glossary

| Term | Meaning |
| --- | --- |
| Dark energy | Whatever makes the expansion of the universe accelerate. Its nature is unknown; only its effect is measured. |
| ΛCDM | The standard model of cosmology: dark energy constant in time (Λ) plus cold dark matter (CDM). |
| w0wa | Not a theory but a description: it lets dark energy change in time and uses two numbers to say how. w0 says what it is like today, wa how much it changes going into the past. With w0 = −1 and wa = 0 one recovers ΛCDM. |
| Free parameter | A number the theory does not fix and that is derived from the data. For an equal fit, fewer parameters is better. |
| χ² (chi-squared) | A measure of how far a model is from the data: the lower, the better the fit. What matters here is the difference from ΛCDM. |
| Sigma | How unlikely it is that a difference is due to chance. At 3 sigma one speaks of a hint, at 5 of a discovery. |
| Nominal sigma | Sigma computed with the rule that holds when one model contains the other as a special case. Here it does not, and the number is indicative. |
| Akaike criterion (AIC) | Another way to compare models: it adds 2 to the χ² for every extra parameter and does not require one model to contain the other. |
| Protocol | A document written before a calculation, fixing what is computed and how the result will be read, so that the most convenient reading is not chosen afterwards. |
| Redshift (z) | A measure of how far back in time what we observe is: z = 0 is today, z = 1 about 8 billion years ago, z = 3 about 11.5. |
| Source | In the model, the creation of space by events. |
| Sink | In the model, the reabsorption of space by masses. |
| Created space | The space produced by events and not yet reabsorbed. In the model it takes the place of dark energy: it produces the same effect without being a separate substance. |
| Event | A physical occurrence that dissipates energy. In the calculations: the birth of stars, or matter falling into an already dense region. |
| Event clock | The curve giving how many events occur at each epoch. Stellar: from observations of stars. Emergent: computed from the clustering of matter. |
| Diluted, undiluted source | Two ways of counting events as the universe expands. Diluted: counts events per physical volume, which grows with the expansion. Undiluted: counts them per volume that follows the expansion. The data accept only the first. |
| Interacting vacuum | The mathematical form of the model: created space takes energy from matter when it is born and returns it when reabsorbed. |
| Diffuse, local exchange | Diffuse: energy is taken from and returned to matter uniformly everywhere. Local: only near events or masses. The data exclude the local version. |
| Collapsed matter, halo | Matter that gravity has gathered into a stable clump. A halo is one such clump; large ones host galaxies. |
| Collapse threshold | In the simulations, the density above which a region is considered collapsed. |
| N-body simulation | A calculation following millions of particles attracting each other by gravity, to see how structures form. |
| Hubble constant (H0) | The expansion rate of the universe today. |
| Hubble tension | The disagreement between H0 measured nearby (about 73) and that inferred from the early universe (about 67.5). |
| Planck | Satellite that measured the oldest light in the universe (cosmic microwave background). |
| DESI | Instrument that measures the distance of millions of galaxies using an imprint left by sound in the early universe (baryon acoustic oscillations). |
| Supernovae | Stellar explosions of known luminosity, used to measure distances. Pantheon+, Union3 and DES are three different compilations. |
| Weak gravitational lensing, S8 | Matter slightly distorts the images of distant galaxies. S8 is the number summarizing how much matter there is and how clustered it is. |
| Contrast | How much denser than average a region is. |
| Mpc (megaparsec) | Unit of distance: about 3.3 million light years. |
| Turnaround, collapse | Turnaround: the moment the expansion stops. Collapse: the contraction that follows. |
| Causal graph, causal set | Representation of the universe as a network: nodes are events, links say which event can influence which. |
| Vertex, link | On the experiment graphs: a vertex is an atom of space, a link connects two neighbouring vertices. |
| Relaxation | In the graph experiments, the network settling into a regular shape after vertices have been added. |

## 9. Reproducibility and references

All results can be reproduced with the code in the archive modello\_sorgente\_pozzo\_v18.zip; graph experiments 4 to 7 were rerun on a second machine with identical numbers. The full work log, with the corrections made along the way, is in the (Italian) document [Ipotesi dello spaziotempo generato dagli eventi: modello e primi test](https://claude.ai/artifact/GV7Jv498RhJAm2CC1UGV5w). The Italian version of this article is [here](https://claude.ai/artifact/126wiDnnojvWR1KB54Yksy).

| Part | Scripts |
| --- | --- |
| Model and quick comparison | fit3.py |
| Full Planck, stellar clock | cmb\_full.py, mcmc\_cmb.py |
| Full Planck, emergent clock | cmb\_orologio.py |
| N-body simulations | universo3d.py, adatta3d.py, corsa3d.sh, collasso.sh, scala\_fine.sh |
| Graph experiments | grafo/percolazione.py, grafo/esperimento1.py … esperimento8.py |
| Uncertainty chain, emergent clock | mcmc\_orologio.py, analizza\_orologio.py, catena\_orologio.sh |
| Weak lensing with the official likelihoods (KiDS-Legacy, DES Y6) | code/lensing\_ufficiale/ (shear\_like.py, prepara\_dati.py, verifica.py, verifica\_des.py, hmcode\_ivac.patch) |
| Paired simulations for the non-linear part | code/nbody/ (nbody\_ivac.py, prepara\_nbody.py, analizza\_nbody.py, risultati/) |
| Checks of the second review (version 1.8) and calibration of the quick comparison | code/revisione\_v18/ (quick.py, quick\_clock.py, quick\_calibrato.py, controlli\_revisione.md, calibrazione\_19dic.md) |
| Stellar clock in the final analysis (version 1.9) | code/lensing\_ufficiale/ (protocollo\_stellare.md, lancia\_stellare.py, cerca\_minimo.py, ivac.sh, risultati\_stellare/) |
| Chains and predictions of the stellar clock | code/lensing\_ufficiale/ (catena\_stellare.py, intervalli\_catena.py, predizioni\_stellare.py, scrivi\_previsioni.py, risultati\_catena/, previsioni\_stellare.md) |
| N-body correction for the stellar clock | code/nbody/ (nbody\_ivac\_v2.py, nbody\_stellare.sh, prepara\_nbody\_stellare.py) |
| Review of version 1.9 | code/revisione\_v19/ (revisione\_fable.md, controllo\_incrociato.py, rumore\_class.py) |

**References**

- Ahlen et al. (2025), Positive neutrino masses with DESI DR2 via matter conversion to dark energy, Physical Review Letters 135, 081003, [arXiv:2504.20338](https://arxiv.org/abs/2504.20338).
- Ahmed, Dodelson, Greene, Sorkin (2004), Everpresent Λ, Physical Review D 69, 103523, [arXiv:astro-ph/0209274](https://arxiv.org/abs/astro-ph/0209274).
- Alam et al., eBOSS Collaboration (2021), Completed SDSS-IV extended Baryon Oscillation Spectroscopic Survey: cosmological implications from two decades of spectroscopic surveys at the Apache Point Observatory, Physical Review D 103, 083533, [arXiv:2007.08991](https://arxiv.org/abs/2007.08991). Source of the fσ8 compilation.
- Beutler et al. (2012), The 6dF Galaxy Survey: z ≈ 0 measurements of the growth rate and σ8, Monthly Notices of the Royal Astronomical Society 423, 3430, [arXiv:1204.4725](https://arxiv.org/abs/1204.4725).
- Blas, Lesgourgues, Tram (2011), The Cosmic Linear Anisotropy Solving System (CLASS) II: approximation schemes, Journal of Cosmology and Astroparticle Physics 07, 034, [arXiv:1104.2933](https://arxiv.org/abs/1104.2933).
- Bombelli, Henson, Sorkin (2009), Discreteness without symmetry breaking: a theorem, Modern Physics Letters A 24, 2579, [arXiv:gr-qc/0605006](https://arxiv.org/abs/gr-qc/0605006).
- Bombelli, Lee, Meyer, Sorkin (1987), Space-time as a causal set, Physical Review Letters 59, 521.
- Borges, Wands (2017), Growth of structure in interacting vacuum cosmologies, [arXiv:1709.08933](https://arxiv.org/abs/1709.08933).
- Carrick, Turnbull, Lavaux, Hudson (2015), Cosmological parameters from the comparison of peculiar velocities with predictions from the 2M++ density field, Monthly Notices of the Royal Astronomical Society 450, 317, [arXiv:1504.04627](https://arxiv.org/abs/1504.04627). Map used in the version distributed by [pvhub](https://github.com/KSaid-1/pvhub).
- Croker et al. (2024), DESI dark energy time evolution is recovered by cosmologically coupled black holes, JCAP 10 (2024) 094, [arXiv:2405.12282](https://arxiv.org/abs/2405.12282).
- DES Collaboration (2026), Constraints on dynamical dark energy from multiple probes in the full Dark Energy Survey, [arXiv:2605.27221](https://arxiv.org/abs/2605.27221).
- DES Collaboration (2026), Dark Energy Survey Year 6 results: cosmological constraints from galaxy clustering and weak lensing, accepted by Physical Review D, [arXiv:2601.14559](https://arxiv.org/abs/2601.14559).
- DESI Collaboration (2024), DESI 2024 V: full-shape galaxy clustering from galaxies and quasars, Journal of Cosmology and Astroparticle Physics 09 (2025), [arXiv:2411.12021](https://arxiv.org/abs/2411.12021).
- DESI Collaboration (2025), DESI DR2 results II: measurements of baryon acoustic oscillations and cosmological constraints, Physical Review D 112, [arXiv:2503.14738](https://arxiv.org/abs/2503.14738).
- Eisenstein, Hu (1998), Baryonic features in the matter transfer function, Astrophysical Journal 496, 605, [arXiv:astro-ph/9709112](https://arxiv.org/abs/astro-ph/9709112).
- Euclid Collaboration (2026), Euclid First Data Release 1 (DR1): data release overview, [arXiv:2611.16510](https://arxiv.org/abs/2611.16510).
- Foreman-Mackey, Hogg, Lang, Goodman (2013), emcee: the MCMC hammer, PASP 125, 306, [arXiv:1202.3665](https://arxiv.org/abs/1202.3665).
- Kaeonikhom, Assadullahi, Schewtschenko, Wands (2023), Observational constraints on interacting vacuum energy with linear interactions, [arXiv:2210.05363](https://arxiv.org/abs/2210.05363).
- Lewis, Challinor, Lasenby (2000), Efficient computation of CMB anisotropies in closed FRW models (CAMB), Astrophysical Journal 538, 473, [arXiv:astro-ph/9911177](https://arxiv.org/abs/astro-ph/9911177).
- Li, Zhang (2025), Cosmic sign-reversal: non-parametric reconstruction of interacting dark energy with DESI DR2, [arXiv:2506.18477](https://arxiv.org/abs/2506.18477).
- Luu, Qiu, Tye (2025), The lifespan of our universe, JCAP (2025), [arXiv:2506.24011](https://arxiv.org/abs/2506.24011).
- Madau, Dickinson (2014), Cosmic star-formation history, Annual Review of Astronomy and Astrophysics 52, 415, [arXiv:1403.0007](https://arxiv.org/abs/1403.0007).
- Madhavacheril et al. (2024), The Atacama Cosmology Telescope: DR6 gravitational lensing map and cosmological parameters, The Astrophysical Journal 962, 113, [arXiv:2304.05203](https://arxiv.org/abs/2304.05203).
- Martinelli, Hogg, Peirone, Bruni, Wands (2019), Constraints on the interacting vacuum–geodesic CDM scenario, Monthly Notices of the Royal Astronomical Society 488, 3423.
- Mead, Brieden, Tröster, Heymans (2021), HMcode-2020: improved modelling of non-linear cosmological power spectra with baryonic feedback, Monthly Notices of the Royal Astronomical Society 502, 1401, [arXiv:2009.01858](https://arxiv.org/abs/2009.01858).
- Pagano et al. (2020), Reionization optical depth determination from Planck HFI data with ten percent accuracy, Astronomy & Astrophysics 635, A99, [arXiv:1908.09856](https://arxiv.org/abs/1908.09856).
- Planck Collaboration (2020), Planck 2018 results. VI. Cosmological parameters, Astronomy & Astrophysics 641, A6, [arXiv:1807.06209](https://arxiv.org/abs/1807.06209).
- Popovic et al. (2025), The Dark Energy Survey supernova program: a reanalysis of cosmology results and evidence for evolving dark energy with an updated Type Ia supernova calibration (DES-Dovekie), [arXiv:2511.07517](https://arxiv.org/abs/2511.07517).
- Press, Schechter (1974), Formation of galaxies and clusters of galaxies by self-similar gravitational condensation, Astrophysical Journal 187, 425.
- Prince, Dunkley (2019), Data compression in cosmology: a compressed likelihood for Planck data (planck-lite-py), Physical Review D 100, 083502, [arXiv:1909.05869](https://arxiv.org/abs/1909.05869).
- Reischke et al. (2025), KiDS-Legacy: constraining dark energy, neutrino mass, and curvature, Astronomy & Astrophysics 709, A82 (2026), [arXiv:2512.11041](https://arxiv.org/abs/2512.11041).
- Rideout, Sorkin (2000), A classical sequential growth dynamics for causal sets, Physical Review D 61, 024002, [arXiv:gr-qc/9904062](https://arxiv.org/abs/gr-qc/9904062).
- Rosenberg, Gratton, Efstathiou (2022), CMB power spectra and cosmological parameters from Planck PR4 with CamSpec, Monthly Notices of the Royal Astronomical Society 517, 4620, [arXiv:2205.10869](https://arxiv.org/abs/2205.10869).
- Rubin et al. (2025), Union through UNITY: cosmology with 2,000 SNe using a unified Bayesian framework (Union3), Astrophysical Journal, [arXiv:2311.12098](https://arxiv.org/abs/2311.12098).
- Scolnic et al. (2022), The Pantheon+ analysis: the full data set and light-curve release, Astrophysical Journal 938, 113, [arXiv:2112.03863](https://arxiv.org/abs/2112.03863).
- Torrado, Lewis (2021), Cobaya: code for Bayesian analysis of hierarchical physical models, Journal of Cosmology and Astroparticle Physics 05, 057, [arXiv:2005.05290](https://arxiv.org/abs/2005.05290).
- Wands, De-Santiago, Wang (2012), Inhomogeneous vacuum energy, Classical and Quantum Gravity 29, 145017, [arXiv:1203.6776](https://arxiv.org/abs/1203.6776).
- Wright et al. (2025), KiDS-Legacy: cosmological constraints from cosmic shear with the complete Kilo-Degree Survey, Astronomy & Astrophysics 703, A158, [arXiv:2503.19441](https://arxiv.org/abs/2503.19441).

References checked on 15 November 2026 (those added in versions 1.3, 1.6 and 1.8 on 2, 8 and 18 December 2026) against arXiv, NASA ADS or the journal pages. The 7 fσ8 measurements are those summarized by Alam et al. (2021): 6dFGS (Beutler et al. 2012), SDSS MGS, BOSS DR12 and the three eBOSS DR16 samples (luminous red galaxies, emission-line galaxies, quasars).

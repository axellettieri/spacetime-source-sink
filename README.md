# Space created by events instead of dark energy

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24250555.svg)](https://doi.org/10.5281/zenodo.24250555)

**A source–sink cosmological model, tested against Planck, DESI DR2, supernova and weak-lensing data**

https://github.com/user-attachments/assets/6d67d64c-ee3d-48f8-9f8c-95ca485e37e0

*Visualization of the toy graph model (experiment 5). The bounce is a hypothesis, not a result. Full-resolution file: [`media/space_from_events.mp4`](media/space_from_events.mp4).*

Pasquale Axel Lettieri ([ORCID 0009-0001-0756-6467](https://orcid.org/0009-0001-0756-6467)) · Independent researcher, Novedrate (CO), Italy · [axellettieri83@gmail.com](mailto:axellettieri83@gmail.com)

## The idea

Spacetime is treated as a causal graph of events. Every event that dissipates energy creates space, and masses reabsorb it. What we call dark energy is then not a substance. It is the balance of space created and not yet reabsorbed.

The model turns this idea into two terms inside general relativity:

- a **source**, proportional to the rate of events (star formation, or matter collapsing into halos)
- a **sink**, proportional to the fraction of collapsed matter (in the implementation it is not diluted by the expansion: the absorption per unit mass grows as a³, and the predicted recollapse depends on this; a diluted sink fits the reference data equally well in a quick comparison, see the v1.8 correction)

## Main results

**Stellar clock in the final analysis (v1.9, 25 December 2026).** With the observed star-formation history (Madau & Dickinson 2014) as event clock the model has one parameter more than ΛCDM and no parameter tuned on the data. It was run with the final analysis under a protocol fixed before the run ([`code/lensing_ufficiale/protocollo_stellare.md`](code/lensing_ufficiale/protocollo_stellare.md)), with new minimizations of every model and every supernova sample. Δ relative to ΛCDM (χ² plus the Gaussian nuisance priors), nominal sigma in brackets:

| Data | w0wa (2 extra par.) | Emergent clock (2, counting the threshold) | Stellar clock (1) |
|---|---|---|---|
| without weak lensing, Pantheon+ | −9.73 (2.7σ) | −9.10 (2.6σ) | −8.63 (2.9σ) |
| **with weak lensing, Pantheon+ (reference)** | −10.44 (2.8σ) | −8.16 (2.4σ) | **−12.22 (3.5σ)** |
| same, lowest value known for every model | −10.00 (2.7σ) | −7.73 (2.3σ) | −11.79 (3.4σ) |
| with weak lensing, Union3 | −16.38 (3.6σ) | −11.01 (2.9σ) | −15.84 (4.0σ) |
| with weak lensing, DES-Dovekie | −13.25 (3.2σ) | −10.07 (2.7σ) | −14.40 (3.8σ) |

- **Reading fixed in the protocol.** The model is as good as w0wa, with one parameter fewer (difference 1.8, below the threshold of 2). The preference over ΛCDM is an indication at the level of the published w0wa results, not a detection, and not a confirmation of the hypothesis.
- **Caveats.** The sigmas are nominal (the models are not nested; ΔAIC: −10.2 stellar, −6.4 w0wa, −4.2 emergent). Many variants were tried during the work. Half of the gain comes from DESI and supernova distances already used to choose the model's form. The result exceeded the expectation written before the run (−5 to −9). The supernova samples are not independent.
- **Numerical noise.** CLASS returns the CMB spectra in two numerical states that a change of one part in 10⁹ swaps; every Δ is uncertain by about ±0.5 (test output in [`code/lensing_ufficiale/risultati_stellare/rumore/`](code/lensing_ufficiale/risultati_stellare/rumore/), added in v1.9.1).
- **Own N-body correction, chains.** The N-body correction measured for the stellar clock moves the reference row by 0.1. Eight Monte Carlo chains give preliminary intervals (R−1 ≤ 0.07): H0 = 67.8 ± 0.6, Ωm = 0.39 ± 0.03, S8 = 0.738 ± 0.017, γ = 1.03 ± 0.23.
- **Frozen predictions (24 December 2026)**, before full DESI and Euclid: the radial BAO distance D_H/r_d is larger than in ΛCDM by 0.7–0.9% at z = 1.3–2.3 and than in w0wa by 0.2–0.3%, with a decision criterion fixed in advance ([`code/lensing_ufficiale/previsioni_stellare.md`](code/lensing_ufficiale/previsioni_stellare.md), DOI [10.5281/zenodo.25617863](https://doi.org/10.5281/zenodo.25617863)).
- **Corrections.** (1) Versions 1.5–1.8 said that the E_G statistic (lensing against velocities) could distinguish the model: it cannot, because lensing responds to the excess mass, which the uniformly created matter does not change; the model's E_G is within 1–2% of ΛCDM. (2) In the quick comparison the acoustic-scale prior was applied 10 standard deviations away from the Planck value; with it calibrated, all models with a decreasing dark energy gain 1.3–2.4 over ΛCDM and no conclusion changes ([`code/revisione_v18/calibrazione_19dic.md`](code/revisione_v18/calibrazione_19dic.md)).
- **Review.** The material was reviewed by a second AI model (Claude Fable 5.2); report (Italian) in [`code/revisione_v19/`](code/revisione_v19/). Not an independent verification.

Details: article, note on version 1.9 and section 4.0.5.

**Correction (v1.8).** A second review of the whole work (18 December 2026) found further errors in the published material. This version corrects the text only; it contains no new calculation with the final analysis.

- **Supernova samples.** The minimizations with Union3, DES-Dovekie and DESY5 (v1.5, reused in the v1.6 table) did not move from the Pantheon+ minimum: the best-fit parameters are the same to the third digit for all samples. Those rows are not minima and underestimate the improvement of both models, by an estimated 2–4 in χ² for Union3 and DESY5 and 0.1–0.3 for DES-Dovekie.
- **Weak lensing.** The difference between the model and w0wa with weak lensing does not come from the lensing nuisance parameters, as v1.6 said (their priors cost about 2.8 for all three models). It comes from the absolute calibration of Planck, which ΛCDM and the model push to 2.3–2.5σ from its nominal value and w0wa does not. The comparison with weak lensing hinges on that single parameter.
- **Clock.** The closing note of v1.7 ("a clock tuned to late events") was misleading. The observed star-formation history, the original clock of the hypothesis, is a late clock with no tuned parameter, and in a quick comparison its peak (redshift 1.9) is within 0.3 in χ² of the best one. With it the model has one parameter more than ΛCDM; this case has not been run with the final analysis.
- **Recollapse.** A sink diluted like matter, never tested before, fits Pantheon+ like the sink of the article in the quick comparison (−7.55 against −7.31; worse by 1–3 with the other samples) and the expansion never stops. The recollapse follows from the form chosen for the sink; it is not a prediction of the hypothesis.

Details: article, note on version 1.8 and section 4.0.4; scripts and tables in [`code/revisione_v18/`](code/revisione_v18/).

**Correction (v1.6).** Versions 1.3–1.5 overstated the result. A critical review found that the comparison left out the Gaussian priors on the nuisance parameters (identical for all models) and that the threshold of the event clock, chosen on the data, was not counted as a parameter. Corrected comparison at the minima (Δ relative to ΛCDM, χ² of the likelihoods plus the Gaussian nuisance priors; script `code/lensing_ufficiale/confronto_con_priori.py`, all minima in `code/lensing_ufficiale/minimi/`):

| Data | w0wa (2 extra par.) | Source–sink (2 extra par., counting the threshold) |
|---|---|---|
| without weak lensing, Pantheon+ | −8.8 (2.5σ) | −8.8 (2.5σ) |
| with weak lensing, Pantheon+ (as in v1.6) | −9.2 (2.6σ) | −6.3 (2.0σ) |
| with weak lensing, Pantheon+ (lowest minimum of each model, v1.8) | −8.8 (2.5σ) | −6.8 (2.1σ) |
| with weak lensing, Union3 (not minimized, see v1.8) | −10.8 (2.8σ) | −9.5 (2.6σ) |
| with weak lensing, DES-Dovekie (not minimized, see v1.8) | −11.7 (3.0σ) | −9.0 (2.5σ) |

The model fits the data as well as w0wa, not better. The sections below keep the earlier tables (likelihood χ² only) for the record; their claims of an advantage over w0wa are withdrawn.

**Clock fixed in advance (v1.7, closed without execution).** A test with a parameter-free event clock (haloes above the atomic-cooling mass, Sheth–Tormen) was pre-registered and reviewed, then closed before running: three independent estimates agree on Δχ² ≈ −4 vs ΛCDM, about 2σ nominal with one extra parameter, roughly equal to ΛCDM and behind w0wa by the Akaike criterion. The preference needs a late clock (best peak at redshift 1.4–2.2 in a quick comparison). The observed star-formation history is such a clock with no tuned parameter; the atomic-cooling clock was a poor substitute for it (v1.8 correction: the earlier wording, "a clock tuned to late events", was misleading). Protocol and review: `preregistration/`.


**With weak lensing (v1.3).** Adding the official KiDS-Legacy (COSEBIs) and DES Y6 (ξ±) cosmic-shear likelihoods, with all their nuisance parameters, and correcting the model's non-linear power spectrum with paired N-body simulations:

| | w0wa − ΛCDM | Source–sink − ΛCDM |
|---|---|---|
| Δχ² (all data) | −4.2 | −7.7 (−7.9 earlier minimum, −7.6 chain mean) |
| of which KiDS + DES | +1.5 | −0.1 |
| Extra parameters | 2 | 1 |
| Nominal significance | 1.5 σ | 2.8 σ |

- Weak lensing is neutral for the model and penalizes w0wa. Best fit: H0 = 67.4 km/s/Mpc, Ωm = 0.395, σ8 = 0.647, S8 = 0.743.
- **Non-linear modelling.** HMcode is calibrated on ΛCDM. Paired particle-mesh simulations (512³ particles, 1000 and 250 Mpc boxes, two seeds) show that near z = 0 HMcode underestimates the model's non-linear power by up to ~15% at k ≈ 0.5/Mpc. With the measured correction the result is stable (−7.7 to −7.9 for two small-scale extrapolations). Two errors in the model's HMcode implementation were also fixed.
- Full Monte Carlo chains (v1.4, every cosmological parameter R−1 < 0.02): H0 = 67.7 ± 0.6, Ωm = 0.382 ± 0.030, σ8 = 0.666 ± 0.040, S8 = 0.749 ± 0.017, α = 0.1131 ± 0.0035, γ = 1.39 ± 0.37 (the sink is required by the data within the model but poorly constrained). Details: article section 4.0.1, `code/lensing_ufficiale/risultati_minimi.md`, `code/nbody/risultati/`.

**Supernova samples and structure growth (v1.5).** *Superseded: likelihood χ² only (v1.6) and, for Union3, DES-Dovekie and DESY5, not true minima (v1.8).* With the three current supernova samples the gain ranges from 2.8σ (Pantheon+, Δχ² = −7.7) to 3.1σ (DES-Dovekie, −9.9) and 3.2σ (Union3, −10.2), always larger than w0wa's (−4.2 to −7.2, with two parameters); the original DES-SN5YR calibration, now superseded, gives 3.8σ (reported for comparison only). The samples share many supernovae and are not combined. The DESI DR1 fσ8 measurements do not distinguish the models (χ² 4.8, 4.5, 4.8 for ΛCDM, w0wa and the model on 6 points): in the model density growth slows near today while velocity growth follows ΛCDM.

**Final analysis without galaxy lensing (v1.2).** Modified CLASS + cobaya, with the full Planck 2018 / NPIPE likelihoods, ACT DR6 lensing, DESI DR2 and Pantheon+:

| | w0wa − ΛCDM | Source–sink − ΛCDM |
|---|---|---|
| Δχ² | −7.7 | −8.0 |
| Extra parameters | 2 | 1 |
| Nominal significance | 2.3 σ | 2.8 σ |

- The model fits the data as well as w0wa, with one parameter fewer. The difference between the two (0.3) is within the numerical noise (±0.5). The gain comes mostly from DESI and the supernovae.
- Parameters: α = 0.113 ± 0.004, γ = 1.4 ± 0.4, H0 = 67.7 ± 0.6 km/s/Mpc, Ωm = 0.38 ± 0.03, σ8 = 0.67 ± 0.05.
- **Weak lensing.** The model's own S8 (0.75) is not comparable with survey values, which assume ΛCDM. Fitting the model's shear spectra with ΛCDM, as a survey would, gives an equivalent S8 ≈ 0.79: consistent with DES Y6 (0.789 ± 0.012) and within about 1σ of KiDS-Legacy (0.815). This check is approximate (see section 4.11).
- **Predictions for full DESI and Euclid** were deposited on 17 November 2026, before those data were released (section 4.10, `code/results/`). The final chains reproduce them to within 0.3% (`code/finali/`).
- **Testable prediction.** The model is forced onto a line in the (w0, wa) plane: wa ≈ −0.41 − 1.61 (1 + w0).
- **Future.** With the sink as implemented (not diluted), expansion stops in about 30 billion years and the universe recollapses. With a sink diluted like matter, which fits the reference data equally well in a quick comparison, it never does (v1.8).
- **Negative results.** The model does not explain the Hubble tension, and its local version is excluded.
- **Graph experiments.** Exploratory two-dimensional toys show expansion–collapse cycles with conserved energy, and emergent time dilation and length contraction.
- The preliminary analyses (sections 4.1–4.9: compressed Planck / plik-lite, three supernova samples, two event clocks) gave 2.9–3.6 σ. They are kept for comparing variants; the reference numbers are the final ones.

## Contents

| Folder | Content |
|---|---|
| `paper/article_en.md` | The article (English) |
| [`paper/article_en.pdf`](paper/article_en.pdf) | The article (English) as PDF, built by `paper/build_pdf.sh` |
| `paper/articolo_it.md` | The article (Italian, original version) |
| `code/` | All scripts: data fits, full Planck with CAMB, MCMC, GPU N-body simulations, graph experiments (`code/grafo/`) |
| `code/cobaya/`, `code/class_ivac.patch` | Final analysis: modified CLASS and cobaya set-up |
| `code/finali/` | Final chains, best fits, logs and recomputed predictions |
| `code/lensing/` | Approximate weak-lensing check (ΛCDM-equivalent S8, v1.2) |
| `code/lensing_ufficiale/` | Official KiDS-Legacy and DES Y6 likelihoods as cobaya modules, HMcode patch, run scripts, χ² at the minima; stellar-clock run (protocol, launcher, minimizer, results, chains, frozen predictions) |
| `code/nbody/` | Paired ΛCDM / source–sink N-body simulations (CuPy, GPU) calibrating the non-linear spectrum, with results |
| `code/revisione_v18/` | Checks of the second review (v1.8): quick comparison with four supernova samples and sink variants, clock-peak scan, tables; calibration of the quick comparison |
| `code/revisione_v19/` | Review of the v1.9 material: cross-sample check of the minima, numerical states of CLASS, memory of the N-body code |
| `preregistration/` | Protocol of the fixed-clock test (v1.7, closed without execution) and its review |
| `media/` | Animation and video of the toy graph model |

How to run the code is described in [`code/README.md`](code/README.md) (English) and `code/LEGGIMI.txt` (Italian). Comments and screen output are in English; file and variable names are in Italian, with a glossary in `code/README.md`.

Quick start:

```
pip install -r requirements.txt
cd code
python scarica_dati.py    # downloads public data, about 210 MB
python fit3.py            # main fit: supernovae + DESI + compressed Planck, about 30 s
```

## Status

This is a draft (v1.9.1). It has not been peer reviewed, and the calculations have not yet been verified independently.

## Acknowledgements

Thanks to SuperTeox, who lent a server with four V100 GPUs, on which the minimum searches, simulations and chains of v1.9 were run.

## Use of AI

The analysis code and the text were developed with the assistance of an AI model (Claude, Anthropic). The hypothesis, the research direction and all choices are the author's. The author takes responsibility for the content. The material of v1.9 was also reviewed by a second model (Claude Fable 5.2, Anthropic; report in `code/revisione_v19/`); this is not an independent verification. Several errors were found and corrected during the work, and others may remain.

## License

- Code: [MIT](LICENSE)
- Article text and figures (`paper/`): [CC BY 4.0](LICENSE-CC-BY-4.0.md)

## Contact

Questions, comments and criticism are welcome: [axellettieri83@gmail.com](mailto:axellettieri83@gmail.com), or open an issue on this repository.

## How to cite

Lettieri, P. A. (2026). *Space created by events instead of dark energy: a source–sink cosmological model confronted with the data*. Zenodo. https://doi.org/10.5281/zenodo.24250555 (all versions; v1.0: https://doi.org/10.5281/zenodo.24250556)

See also [CITATION.cff](CITATION.cff).

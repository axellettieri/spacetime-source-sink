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
- a **sink**, proportional to the fraction of collapsed matter (in the implementation it is not diluted by the expansion: the absorption per unit mass grows as a³, and the predicted recollapse depends on this)

## Main results

**Correction (v1.6).** Versions 1.3–1.5 overstated the result. A critical review found that the comparison left out the Gaussian priors on the nuisance parameters (identical for all models) and that the threshold of the event clock, chosen on the data, was not counted as a parameter. Corrected comparison at the minima (Δ relative to ΛCDM, χ² of the likelihoods plus the Gaussian nuisance priors; script `code/lensing_ufficiale/confronto_con_priori.py`, all minima in `code/lensing_ufficiale/minimi/`):

| Data | w0wa (2 extra par.) | Source–sink (2 extra par., counting the threshold) |
|---|---|---|
| without weak lensing, Pantheon+ | −8.8 (2.5σ) | −8.8 (2.5σ) |
| with weak lensing, Pantheon+ | −9.2 (2.6σ) | −6.3 (2.0σ) |
| with weak lensing, Union3 | −10.8 (2.8σ) | −9.5 (2.6σ) |
| with weak lensing, DES-Dovekie | −11.7 (3.0σ) | −9.0 (2.5σ) |

The model fits the data as well as w0wa, not better. The sections below keep the earlier tables (likelihood χ² only) for the record; their claims of an advantage over w0wa are withdrawn.

**Clock fixed in advance (v1.7, closed without execution).** A test with a parameter-free event clock (haloes above the atomic-cooling mass, Sheth–Tormen) was pre-registered and reviewed, then closed before running: three independent estimates agree on Δχ² ≈ −4 vs ΛCDM, about 2σ nominal with one extra parameter, roughly equal to ΛCDM and behind w0wa by the Akaike criterion. The model's preference depends on a clock tuned to late events (haloes of 10¹⁰–10¹¹ solar masses). Protocol and review: `preregistration/`.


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

**Supernova samples and structure growth (v1.5).** With the three current supernova samples the gain ranges from 2.8σ (Pantheon+, Δχ² = −7.7) to 3.1σ (DES-Dovekie, −9.9) and 3.2σ (Union3, −10.2), always larger than w0wa's (−4.2 to −7.2, with two parameters); the original DES-SN5YR calibration, now superseded, gives 3.8σ (reported for comparison only). The samples share many supernovae and are not combined. The DESI DR1 fσ8 measurements do not distinguish the models (χ² 4.8, 4.5, 4.8 for ΛCDM, w0wa and the model on 6 points): in the model density growth slows near today while velocity growth follows ΛCDM.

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
- **Future.** If absorption continues, expansion stops in about 30 billion years and the universe recollapses.
- **Negative results.** The model does not explain the Hubble tension, and its local version is excluded.
- **Graph experiments.** Exploratory two-dimensional toys show expansion–collapse cycles with conserved energy, and emergent time dilation and length contraction.
- The preliminary analyses (sections 4.1–4.9: compressed Planck / plik-lite, three supernova samples, two event clocks) gave 2.9–3.6 σ. They are kept for comparing variants; the reference numbers are the final ones.

## Contents

| Folder | Content |
|---|---|
| `paper/article_en.md` | The article (English) |
| `paper/articolo_it.md` | The article (Italian, original version) |
| `code/` | All scripts: data fits, full Planck with CAMB, MCMC, GPU N-body simulations, graph experiments (`code/grafo/`) |
| `code/cobaya/`, `code/class_ivac.patch` | Final analysis: modified CLASS and cobaya set-up |
| `code/finali/` | Final chains, best fits, logs and recomputed predictions |
| `code/lensing/` | Approximate weak-lensing check (ΛCDM-equivalent S8, v1.2) |
| `code/lensing_ufficiale/` | Official KiDS-Legacy and DES Y6 likelihoods as cobaya modules, HMcode patch, run scripts, χ² at the minima |
| `code/nbody/` | Paired ΛCDM / source–sink N-body simulations (CuPy, GPU) calibrating the non-linear spectrum, with results |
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

This is a draft (v1.6). It has not been peer reviewed, and the calculations have not yet been verified independently.

## Use of AI

The analysis code and the text were developed with the assistance of an AI model (Claude, Anthropic). The hypothesis, the research direction and all choices are the author's. The author takes responsibility for the content. Several errors were found and corrected during the work, and others may remain.

## License

- Code: [MIT](LICENSE)
- Article text and figures (`paper/`): [CC BY 4.0](LICENSE-CC-BY-4.0.md)

## Contact

Questions, comments and criticism are welcome: [axellettieri83@gmail.com](mailto:axellettieri83@gmail.com), or open an issue on this repository.

## How to cite

Lettieri, P. A. (2026). *Space created by events instead of dark energy: a source–sink cosmological model confronted with the data*. Zenodo. https://doi.org/10.5281/zenodo.24250555 (all versions; v1.0: https://doi.org/10.5281/zenodo.24250556)

See also [CITATION.cff](CITATION.cff).

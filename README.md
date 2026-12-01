# Space created by events instead of dark energy

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24250555.svg)](https://doi.org/10.5281/zenodo.24250555)

**A source–sink cosmological model, tested against Planck, DESI DR2 and supernova data**

![Toy graph model: space created by events and absorbed by masses](media/big_bang.gif)

*Visualization of the toy graph model (experiment 5). The bounce is a hypothesis, not a result. Full video with sound: [`media/space_from_events.mp4`](media/space_from_events.mp4).*

<!-- VIDEO: drag the mp4 here in the GitHub web editor to get an inline player -->

Pasquale Axel Lettieri ([ORCID 0009-0001-0756-6467](https://orcid.org/0009-0001-0756-6467)) · Independent researcher, Novedrate (CO), Italy · [axellettieri83@gmail.com](mailto:axellettieri83@gmail.com)

## The idea

Spacetime is treated as a causal graph of events. Every event that dissipates energy creates space, and masses reabsorb it. What we call dark energy is then not a substance. It is the balance of space created and not yet reabsorbed.

The model turns this idea into two terms inside general relativity:

- a **source**, proportional to the rate of events (star formation, or matter collapsing into halos)
- a **sink**, proportional to the absorbing mass

## Main results

**Final analysis (v1.2).** Modified CLASS + cobaya, with the full Planck 2018 / NPIPE likelihoods, ACT DR6 lensing, DESI DR2 and Pantheon+:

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
| `code/lensing/` | Weak-lensing check (ΛCDM-equivalent S8) |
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

This is a draft (v1.2). It has not been peer reviewed, and the calculations have not yet been verified independently.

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

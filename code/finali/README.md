# Final analysis (v1.2, December 2026)

Full-likelihood comparison of ΛCDM, w0wa and the source–sink model (`ivac`), run with modified CLASS v3.4.3
(`code/class_ivac.patch`) and cobaya (`code/cobaya/`).

Data: Planck 2018 low-ℓ TT and EE (SRoll2), Planck NPIPE CamSpec high-ℓ TTTEEE, ACT DR6 + Planck CMB lensing,
DESI DR2 BAO, Pantheon+. Non-linear power from HMcode.

| Folder / file | Content |
|---|---|
| `catene/<model>.1-4.txt.gz` | The four MCMC chains per model (cobaya format, gzipped). Converged at R−1 ≈ 0.015 |
| `catene/<model>.minimum*` | Best fit from the cobaya minimizer (BOBYQA), with χ² per likelihood |
| `catene/<model>.updated.yaml` | Full input as run |
| `log/` | Run logs |
| `previsioni_finali.py`, `.json`, `_output.txt` | Predictions (BAO distances, fσ8, σ8, S8) recomputed from 40 samples of the final chains, to check the predictions deposited on 17 November 2026 |

Models are compared on the sum of the likelihood χ² values at the minimum, not on −2 ln P, because the prior
normalisation differs between models.

| | w0wa − ΛCDM | ivac − ΛCDM |
|---|---|---|
| Δχ² total | −7.7 (2 extra parameters) | −8.0 (1 extra parameter) |
| Nominal significance | 2.3 σ | 2.8 σ |

The numerical noise of the likelihood is about ±0.5 in χ², so the difference between w0wa and ivac is not significant.

fσ8 note: in the model the matter density contrast is diluted by the smooth energy exchange, so the velocity
growth that redshift-space distortions measure is d σ8 / d ln a minus (Q / H ρm) σ8. The output contains both
(`fs8@z` and `dsdlna@z`).

To read the chains: `gunzip catene/*.gz`, then for example
`getdist.loadMCSamples('catene/ivac', settings={'ignore_rows': 0.3})`.

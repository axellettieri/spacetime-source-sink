# χ² at the minima with weak lensing (version 1.3)

Minima found by BOBYQA (cobaya), each restarted from the previous round until stable. Values copied from
`catene/<run>.minimum` on the analysis machine. Totals = BAO + CMB (Planck low-ℓ TT, EE, NPIPE CamSpec) + SN + ACT DR6 lensing + KiDS-Legacy + DES Y6.

| Run | DESI BAO | Planck low TT | Planck low EE | CamSpec | ACT lens | Pantheon+ | KiDS | DES | Total | Δ vs ΛCDM |
|---|---|---|---|---|---|---|---|---|---|---|
| lcdm_giro3 | 12.779 | 23.510 | 391.035 | 10545.850 | 19.952 | 1405.440 | 129.841 | 301.056 | 12829.46 | 0 |
| w0wa_giro3 | 10.406 | 23.331 | 390.616 | 10546.003 | 19.583 | 1402.913 | 130.211 | 302.235 | 12825.30 | −4.16 |
| ivac_giro3 (HMcode, true growth) | 9.143 | 24.512 | 389.944 | 10544.691 | 19.705 | 1402.799 | 129.718 | 301.712 | 12822.22 | −7.24 |
| ivac_const (HMcode, constant-vacuum growth) | 9.302 | 24.479 | 389.944 | 10544.751 | 19.715 | 1402.876 | 133.620 | 302.307 | 12826.99 | −2.47 |
| ivac_nb (N-body correction, held beyond k≈3) | 9.071 | 24.567 | 389.915 | 10544.604 | 19.696 | 1402.787 | 129.028 | 302.114 | 12821.78 | −7.68 |
| ivac_nbk2 (N-body correction, →1 beyond k=2–4) | 9.112 | 24.578 | 389.921 | 10544.694 | 19.699 | 1402.774 | 128.745 | 302.027 | 12821.55 | −7.91 |

Extra parameters with respect to ΛCDM: w0wa 2, source–sink model 1. Nominal significance: w0wa 1.5σ, model 2.8σ (nbk2).

Run scripts: `giro2.sh`, `giro3.sh`, `giro_const.sh`, `giro_nbody.sh` (`IVAC_NBODY_CORR`, `IVAC_NBODY_KMAX`).
N-body correction: `../nbody/risultati/correzione_nbody.npz`, comparison table `../nbody/risultati/confronto_nbody.txt`.

## Full chains with weak lensing (v1.4)

`lancia_catene.sh` (4 MPI chains per model, R−1 stop 0.02, stopped at ~135,000 accepted points per model).
Per-parameter Gelman–Rubin (first 30% discarded, `analisi_catene.py`): every cosmological parameter < 0.02;
cobaya's global criterion 0.05 (ΛCDM) and 0.12 (model), driven by Planck/DES nuisance parameters.

| | ΛCDM | Source–sink model |
|---|---|---|
| mean χ² | 12846.97 | 12839.38 (Δ = −7.6) |
| H0 | 68.15 ± 0.24 | 67.7 ± 0.6 |
| σ8 | 0.810 ± 0.004 | 0.666 ± 0.040 |
| Ωm | | 0.382 ± 0.030 |
| S8 | | 0.749 ± 0.017 |
| α | | 0.1131 ± 0.0035 |
| γ | | 1.39 ± 0.37 |

Minimizers restarted from the best chain points (`prepara_min_catene.py`, runs `*_mincat`): ΛCDM χ² 12829.78
(−log posterior 6441.21), model 12822.10 (6438.39), Δχ² = −7.68. The earlier minima (6437.98 for the model) remain
slightly better in posterior; all estimates agree within the ±0.5 numerical noise.

## Supernova-sample check with weak lensing (v1.5 draft)

**Warning (v1.8).** The runs with Union3, DES-Dovekie and DESY5 did not move from their starting point, the Pantheon+
minimum (w0 = −0.861, wa = −0.553 or −0.554 and α = 0.1139 for every sample): the values in the table below for those
samples are not minima and underestimate the improvement of both models. In the quick comparison a model held at the
Pantheon+ minimum loses 2–4 in χ² with Union3 and DESY5 and 0.1–0.3 with DES-Dovekie (`../revisione_v18/`). The χ²
values are also likelihood-only, without the Gaussian nuisance priors (see the v1.6 correction).

`lancia_sn.sh`: Pantheon+ replaced by Union3, DES-Dovekie (DES-SN5YR recalibrated, arXiv:2511.07517) or DESY5
(original calibration, superseded by Dovekie). Minima started from lcdm/w0wa giro3 and ivac nbk2 (N-body correction).
Total χ² = BAO + CMB + SN + ACT lensing + KiDS + DES.

| SN sample | ΛCDM χ² | w0wa χ² (Δ, σ for 2 extra par.) | Model χ² (Δ, σ for 1 extra par.) |
|---|---|---|---|
| Pantheon+ | 12829.46 | 12825.30 (−4.2, 1.5σ) | 12821.55 (−7.9; −7.7 from the chains, 2.8σ) |
| Union3 | 11452.25 | 11446.04 (−6.2, 2.0σ) | 11442.01 (−10.2, 3.2σ) |
| DES-Dovekie | 13058.30 | 13051.10 (−7.2, 2.2σ) | 13048.45 (−9.9, 3.1σ) |
| DESY5 (original) | 13072.61 | 13061.98 (−10.6, 2.8σ) | 13057.82 (−14.8, 3.8σ) |

The samples share many supernovae (especially at low redshift): they are not independent and are not combined.
Weak lensing (KiDS + DES) relative to ΛCDM with Union3/Dovekie/DESY5: model +0.4/+0.3/+0.5, w0wa +2.0/+1.7/+2.1.

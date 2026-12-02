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

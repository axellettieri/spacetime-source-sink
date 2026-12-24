# Stellar clock and true minima: comparison at the best fits

Delta relative to LCDM of chi2 plus the Gaussian nuisance priors (2 x -log posterior minus the constants of the uniform priors), from `catene/<run>.best.txt`; where a model was started more than once, the lowest result (_b: second start of stage sn; _c: third start of stage rf, from the best point of another sample). Sigma for the number of extra parameters in brackets: w0wa 2; emergent clock 2 (the tuned threshold is counted); stellar clock 1.

| Data | w0wa | Emergent clock | Stellar clock | Stellar clock, HMcode only | Stellar clock, own N-body correction |
|---|---|---|---|---|---|
| without weak lensing, Pantheon+ | -9.73 (2.7σ) | -9.10 (2.6σ) | -8.63 (2.9σ) |  |  |
| with weak lensing, Pantheon+ | -10.44 (2.8σ) | -8.16 (2.4σ) | -12.22 (3.5σ) | -11.21 (3.3σ) | -12.34 (3.5σ) |
| with weak lensing, union3 | -16.38 (3.6σ) | -11.01 (2.9σ) | -15.84 (4.0σ) |  | -15.77 (4.0σ) |
| with weak lensing, desdovekie | -13.25 (3.2σ) | -10.07 (2.7σ) | -14.40 (3.8σ) |  | -14.76 (3.8σ) |
| with weak lensing, desy5 | -20.07 (4.1σ) | -15.58 (3.5σ) | -20.53 (4.5σ) |  | -21.04 (4.6σ) |

## Every search

| Run | Used | chi2 | -log posterior | H0 | A_planck | w0 or alpha | wa or gamma | Converged |
|---|---|---|---|---|---|---|---|---|
| lcdm_nl | yes | 12397.56 | 6195.14 | 68.16 | 1.0027 |  |  | yes |
| w0wa_nl | yes | 12388.85 | 6192.58 | 67.49 | 1.0010 | -0.8460 | -0.573 | yes |
| ivac_nl | yes | 12389.03 | 6190.92 | 67.29 | 1.0017 | 0.1149 | 1.642 | yes |
| ivacst_nl | yes | 12389.30 | 6191.15 | 67.49 | 1.0020 | 0.0917 | 1.101 | yes |
| lcdm_pp | yes | 12829.92 | 6439.75 | 68.09 | 1.0039 |  |  | yes |
| lcdm_pp_c |  | 12831.03 | 6439.82 | 68.04 | 1.0031 |  |  | yes |
| w0wa_pp | yes | 12821.58 | 6436.83 | 67.55 | 1.0021 | -0.8564 | -0.522 | yes |
| ivac_pp | yes | 12822.85 | 6436.00 | 67.38 | 1.0027 | 0.1142 | 1.566 | yes |
| ivacst_pp |  | 12819.90 | 6434.14 | 67.56 | 1.0020 | 0.0916 | 1.081 | yes |
| ivacst_pp_c | yes | 12819.64 | 6433.97 | 67.42 | 1.0020 | 0.0923 | 1.149 | yes |
| ivacsth_pp | yes | 12820.89 | 6434.48 | 67.67 | 1.0015 | 0.0906 | 1.000 | yes |
| ivacstn_pp | yes | 12819.29 | 6433.92 | 67.63 | 1.0022 | 0.0917 | 1.071 | yes |
| lcdm_union3 | yes | 11453.22 | 5750.89 | 68.13 | 1.0031 |  |  | yes |
| lcdm_union3_b |  | 11452.62 | 5750.92 | 68.08 | 1.0037 |  |  | yes |
| w0wa_union3 |  | 11438.31 | 5745.16 | 66.36 | 1.0019 | -0.7282 | -0.863 | yes |
| w0wa_union3_b | yes | 11438.01 | 5745.00 | 66.16 | 1.0018 | -0.7043 | -0.940 | yes |
| ivac_union3 |  | 11443.06 | 5746.15 | 67.37 | 1.0028 | 0.1142 | 1.574 | yes |
| ivac_union3_b |  | 11442.56 | 5746.35 | 66.21 | 1.0033 | 0.1210 | 2.376 | yes |
| ivac_union3_c | yes | 11442.24 | 5745.72 | 66.66 | 1.0028 | 0.1180 | 2.040 | yes |
| ivacst_union3 |  | 11439.74 | 5744.01 | 67.35 | 1.0020 | 0.0922 | 1.154 | yes |
| ivacst_union3_b |  | 11438.89 | 5743.79 | 66.13 | 1.0017 | 0.0974 | 1.699 | yes |
| ivacst_union3_c | yes | 11438.11 | 5743.30 | 66.73 | 1.0019 | 0.0950 | 1.437 | yes |
| ivacstn_union3 | yes | 11437.96 | 5743.34 | 66.18 | 1.0020 | 0.0971 | 1.673 | yes |
| lcdm_desdovekie | yes | 13059.55 | 6554.20 | 68.10 | 1.0033 |  |  | yes |
| lcdm_desdovekie_b |  | 13059.57 | 6554.47 | 68.04 | 1.0038 |  |  | yes |
| lcdm_desdovekie_c |  | 13059.97 | 6554.34 | 68.04 | 1.0032 |  |  | yes |
| w0wa_desdovekie |  | 13047.75 | 6549.93 | 67.40 | 1.0021 | -0.8403 | -0.559 | yes |
| w0wa_desdovekie_b | yes | 13047.57 | 6549.88 | 67.30 | 1.0021 | -0.8153 | -0.652 | yes |
| ivac_desdovekie | yes | 13049.87 | 6549.50 | 67.38 | 1.0027 | 0.1142 | 1.570 | yes |
| ivac_desdovekie_b |  | 13049.85 | 6549.52 | 67.34 | 1.0027 | 0.1149 | 1.628 | yes |
| ivacst_desdovekie |  | 13046.42 | 6547.39 | 67.46 | 1.0021 | 0.0920 | 1.122 | yes |
| ivacst_desdovekie_b | yes | 13046.34 | 6547.33 | 67.42 | 1.0020 | 0.0923 | 1.149 | yes |
| ivacstn_desdovekie | yes | 13046.06 | 6547.15 | 67.43 | 1.0019 | 0.0923 | 1.144 | yes |
| lcdm_desy5 | yes | 13073.74 | 6561.23 | 68.04 | 1.0032 |  |  | yes |
| lcdm_desy5_b |  | 13074.02 | 6561.58 | 67.97 | 1.0036 |  |  | yes |
| w0wa_desy5 |  | 13055.06 | 6553.51 | 66.81 | 1.0018 | -0.7788 | -0.724 | yes |
| w0wa_desy5_b | yes | 13054.72 | 6553.50 | 66.77 | 1.0022 | -0.7682 | -0.763 | yes |
| ivac_desy5 |  | 13058.70 | 6553.92 | 67.24 | 1.0027 | 0.1145 | 1.631 | yes |
| ivac_desy5_b | yes | 13058.35 | 6553.78 | 66.72 | 1.0029 | 0.1183 | 2.042 | yes |
| ivacst_desy5 |  | 13054.95 | 6551.60 | 67.22 | 1.0019 | 0.0926 | 1.208 | yes |
| ivacst_desy5_b | yes | 13054.08 | 6551.30 | 66.75 | 1.0020 | 0.0950 | 1.436 | yes |
| ivacstn_desy5 | yes | 13053.57 | 6551.05 | 66.86 | 1.0020 | 0.0949 | 1.405 | yes |

## Searches started twice (stage sn)

Second start (_b) minus first start, in -log posterior. The search tolerance is 0.25.

| Model | union3 | desdovekie | desy5 |
|---|---|---|---|
| lcdm | +0.03 | +0.27 | +0.34 |
| w0wa | -0.17 | -0.06 | -0.01 |
| ivac | +0.20 | +0.03 | -0.14 |
| ivacst | -0.22 | -0.06 | -0.29 |

# Cross-sample check of the minima of 21 December 2026

Made by `controllo_incrociato.py` (review of v1.9). Supernova and BAO chi2 of all the 33 stored best points recomputed here: largest difference from the stored values 0.0007.

## Lowest value of 2 x (-log posterior) for each model and sample

"Stored": the lower of the two starts (the value used in `risultati_stellare.md`). "Cross": the lowest value among the best points found for the same model with any sample.

| Sample | Model | Stored | Cross | Difference | Lowest at the point of |
|---|---|---|---|---|---|
| Pantheon+ | lcdm | 12879.494 | 12879.062 | -0.432 | lcdm_desy5 |
| Pantheon+ | w0wa | 12873.664 | 12873.664 | -0.000 | its own search |
| Pantheon+ | ivac | 12872.007 | 12872.002 | -0.004 | ivac_desdovekie |
| Pantheon+ | ivacst | 12868.286 | 12868.019 | -0.267 | ivacst_desdovekie_b |
| Union3 | lcdm | 11501.773 | 11501.740 | -0.032 | lcdm_desy5 |
| Union3 | w0wa | 11489.994 | 11489.994 | +0.000 | its own search |
| Union3 | ivac | 11492.302 | 11491.691 | -0.611 | ivac_desy5_b |
| Union3 | ivacst | 11487.577 | 11486.693 | -0.884 | ivacst_desy5_b |
| DES-Dovekie | lcdm | 13108.394 | 13108.252 | -0.142 | lcdm_desy5 |
| DES-Dovekie | w0wa | 13099.751 | 13099.751 | +0.000 | its own search |
| DES-Dovekie | ivac | 13098.998 | 13098.998 | -0.000 | its own search |
| DES-Dovekie | ivacst | 13094.666 | 13094.666 | -0.000 | its own search |
| DESY5 | lcdm | 13122.466 | 13122.466 | +0.000 | its own search |
| DESY5 | w0wa | 13107.001 | 13107.001 | -0.000 | its own search |
| DESY5 | ivac | 13107.559 | 13107.559 | +0.000 | its own search |
| DESY5 | ivacst | 13102.607 | 13102.607 | -0.000 | its own search |

## The comparison table with the cross-sample minima

Delta against LCDM and Gaussian equivalent for 2, 2 and 1 extra parameters: as published, and with the lowest value known for every model, LCDM included.

| Data (with weak lensing) | w0wa | Emergent clock | Stellar clock | w0wa, cross | Emergent, cross | Stellar, cross |
|---|---|---|---|---|---|---|
| Pantheon+ | -10.44 (2.8σ) | -8.16 (2.4σ) | -11.88 (3.4σ) | -10.00 (2.7σ) | -7.73 (2.3σ) | -11.72 (3.4σ) |
| Union3 | -16.38 (3.6σ) | -10.14 (2.7σ) | -14.87 (3.9σ) | -16.35 (3.6σ) | -10.72 (2.8σ) | -15.72 (4.0σ) |
| DES-Dovekie | -13.25 (3.2σ) | -10.07 (2.7σ) | -14.40 (3.8σ) | -13.11 (3.2σ) | -9.93 (2.7σ) | -14.26 (3.8σ) |
| DESY5 | -20.07 (4.1σ) | -15.58 (3.5σ) | -20.53 (4.5σ) | -20.07 (4.1σ) | -15.58 (3.5σ) | -20.53 (4.5σ) |

## Pantheon+ (reference row): 2 x (-log posterior) at every point

- lcdm: desy5 12879.06, union3 12879.11, desdovekie 12879.16, union3_b 12879.16, pp 12879.49, desdovekie_b 12879.75, desy5_b 12879.96
- w0wa: pp 12873.66, desdovekie 12873.67, desdovekie_b 12874.07, desy5 12875.71, desy5_b 12876.21, union3 12879.35, union3_b 12881.44
- ivac: desdovekie 12872.00, pp 12872.01, union3 12872.02, desdovekie_b 12872.13, desy5 12872.25, desy5_b 12874.88, union3_b 12879.52
- ivacst: desdovekie_b 12868.02, desdovekie 12868.07, union3 12868.27, pp 12868.29, desy5 12868.47, desy5_b 12870.48, union3_b 12876.18

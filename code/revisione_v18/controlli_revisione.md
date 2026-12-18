# Controlli della revisione del 18 dicembre 2026

Numeri ricalcolati durante la revisione complessiva del progetto. Le tabelle 1–3 leggono i file dei minimi del repository (`code/lensing_ufficiale/minimi/`). Le tabelle 4–7 vengono dal confronto rapido: stesse equazioni e stessi dati di `code/fit3.py` (DESI DR2, supernovae, Planck compresso), senza lente debole e senza spettro completo del fondo cosmico. Valgono come indicazione, non sostituiscono l'analisi finale.

## 1. Confronto corretto, ricalcolato

Δ rispetto a ΛCDM di χ² più priori gaussiani, tolte solo le costanti dei priori uniformi.

| Caso | w0wa | Modello | Sigma w0wa (2 par.) | Sigma modello (1 par.) | Sigma modello (2 par.) |
| --- | --- | --- | --- | --- | --- |
| senza lente, Pantheon+ | −8,82 | −8,77 | 2,51 | 2,96 | 2,50 |
| con lente, Pantheon+ (riga dell'articolo) | −9,17 | −6,32 | 2,57 | 2,51 | 2,03 |
| con lente, Pantheon+ (minimi migliori) | −8,81 | −6,78 | 2,51 | 2,60 | 2,12 |
| con lente, Union3 | −10,78 | −9,47 | 2,84 | 3,08 | 2,62 |
| con lente, DES-Dovekie | −11,66 | −9,00 | 2,97 | 3,00 | 2,54 |
| con lente, DESY5 | −15,34 | −14,20 | 3,50 | 3,77 | 3,34 |

## 2. Punti di minimo per campione di supernovae (analisi finale con lente)

I parametri non cambiano al cambiare del campione: i minimizzatori sono rimasti al punto di partenza (il minimo di Pantheon+).

| Campione | w0wa: w0 | w0wa: wa | w0wa: H0 | Modello: α | Modello: γ | Modello: H0 |
| --- | --- | --- | --- | --- | --- | --- |
| Pantheon+ | −0,861 | −0,553 | 67,79 | 0,1139 | 1,535 | 67,41 |
| Union3 | −0,861 | −0,554 | 67,78 | 0,1139 | 1,537 | 67,40 |
| DES-Dovekie | −0,861 | −0,554 | 67,79 | 0,1139 | 1,531 | 67,43 |
| DESY5 | −0,861 | −0,553 | 67,78 | 0,1139 | 1,544 | 67,39 |

Nel confronto rapido, dove la minimizzazione funziona, il minimo di w0wa si sposta invece così:

| Campione | w0 | wa |
| --- | --- | --- |
| Pantheon+ | −0,862 | −0,507 |
| Union3 | −0,696 | −0,981 |
| DES-Dovekie | −0,829 | −0,631 |
| DESY5 | −0,774 | −0,770 |

## 3. Da dove viene la differenza nei priori (con lente, Pantheon+)

χ² dei priori gaussiani ai minimi, per gruppo di parametri.

| Modello | Parametri di disturbo della lente | Calibrazione assoluta di Planck | Calibrazioni TE ed EE | Totale |
| --- | --- | --- | --- | --- |
| ΛCDM | 2,75 | 5,35 (A = 1,0058) | 0,37 | 8,46 |
| w0wa | 2,78 | 0,48 (A = 1,0017) | 0,56 | 3,82 |
| Modello | 2,80 | 6,18 (A = 1,0062) | 0,62 | 9,60 |

## 4. Confronto rapido: forme del pozzo e campioni di supernovae

Δχ² rispetto a ΛCDM, orologio stellare.

| Variante | Pantheon+ | Union3 | DES-Dovekie | DESY5 |
| --- | --- | --- | --- | --- |
| w0wa (2 parametri in più) | −6,60 | −12,57 | −9,53 | −16,26 |
| Pozzo sulla massa accumulata, non diluito (forma dell'articolo) | −7,31 | −12,26 | −9,70 | −16,28 |
| Pozzo proporzionale allo spazio creato | −7,68 | −11,37 | −9,58 | −15,72 |
| Pozzo costante | −7,55 | −11,90 | −9,67 | −16,08 |
| Pozzo diluito come la materia (assorbimento fisso per unità di massa) | −7,55 | −9,39 | −8,63 | −13,79 |
| Solo sorgente, senza pozzo | +9,09 | +7,24 | +11,84 | +15,27 |
| Forma dell'articolo, senza togliere energia alla materia | −6,69 | −8,88 | −7,95 | −13,46 |

## 5. Quanto si perde se il minimizzatore non si muove

Δχ² rispetto a ΛCDM con ogni modello tenuto al minimo di Pantheon+ («fermo») e dopo la minimizzazione sul campione giusto («minimizzato»). Confronto rapido.

| Modello | Campione | Fermo | Minimizzato | Perdita |
| --- | --- | --- | --- | --- |
| w0wa | Union3 | −8,84 | −12,57 | 3,73 |
| w0wa | DES-Dovekie | −9,21 | −9,53 | 0,31 |
| w0wa | DESY5 | −13,66 | −16,26 | 2,60 |
| Modello (forma dell'articolo) | Union3 | −9,54 | −12,26 | 2,72 |
| Modello (forma dell'articolo) | DES-Dovekie | −9,60 | −9,70 | 0,10 |
| Modello (forma dell'articolo) | DESY5 | −14,22 | −16,28 | 2,06 |

## 6. Quando deve cadere il picco dell'orologio

Stesso modello, ma con il picco del tasso di eventi spostato. Il picco della storia di formazione stellare osservata è a redshift 1,86. Δχ² rispetto a ΛCDM.

| Redshift del picco | Pantheon+ | Union3 | DES-Dovekie |
| --- | --- | --- | --- |
| 0,29 | +16,99 | −0,31 | +7,90 |
| 0,58 | +8,31 | −5,75 | +1,28 |
| 0,97 | −0,77 | −10,80 | −5,49 |
| 1,37 | −5,37 | −12,54 | −8,69 |
| 1,86 (formazione stellare osservata) | −7,31 | −12,26 | −9,70 |
| 2,16 | −7,50 | −11,59 | −9,57 |
| 2,56 | −7,28 | −10,55 | −9,05 |
| 3,15 | −6,56 | −9,06 | −8,08 |
| 3,94 | −5,54 | −7,43 | −6,86 |
| 5,42 | −4,12 | −5,47 | −5,27 |
| 7,88 | −2,91 | −3,92 | −3,95 |
| 12,00 | −2,08 | −2,89 | −3,05 |

## 7. Futuro dell'espansione secondo la forma del pozzo (Pantheon+)

| Forma del pozzo | L'espansione si ferma | Collasso |
| --- | --- | --- |
| Massa accumulata, non diluito (articolo) | fra 30 miliardi di anni | fra 48 miliardi di anni |
| Costante | fra 36 miliardi di anni | fra 55 miliardi di anni |
| Proporzionale allo spazio creato | mai (entro 250 miliardi di anni) | no |
| Diluito come la materia | mai (entro 250 miliardi di anni) | no |

## Nota sulla ragnatela cosmica

Una galassia che si muove a 400 km/s per 13,8 miliardi di anni percorre circa 5,6 Mpc. I filamenti della ragnatela cosmica sono lunghi decine di Mpc.

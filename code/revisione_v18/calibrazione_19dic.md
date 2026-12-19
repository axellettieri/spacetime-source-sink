# Calibrazione del confronto rapido (19 dicembre 2026)

Errore trovato il 19 dicembre 2026, dopo la versione 1.8, preparando l'analisi finale con l'orologio stellare. Riguarda solo il confronto rapido (Planck compresso); l'analisi finale, con gli spettri completi di Planck, non ne è toccata.

## Che cosa non andava

Il confronto rapido (`code/fit3.py`, e da lì `quick.py` e `quick_clock.py`) usa i priori compressi di Planck (R, l_A, ω_b) = (1,7502; 301,471; 0,02236). Il valore di l_A, la scala acustica, veniva confrontato con quello calcolato da una formula approssimata propria per l'orizzonte sonoro (redshift di disaccoppiamento di Hu e Sugiyama, densità di radiazione 4,184·10⁻⁵, massa dei neutrini contata anche come materia), senza mai verificare che quella formula riproducesse il valore pubblicato.

Per ΛCDM ai valori di Planck 2018 (ω_b = 0,02236, ω_cdm = 0,1202, h = 0,6727) la formula dà R = 1,7502, come pubblicato, ma l_A = 302,39. L'incertezza pubblicata su l_A è 0,090: il vincolo era applicato a 10 deviazioni standard (0,3%) da ciò che Planck misura. Da solo dava a ΛCDM ai valori di Planck un χ² di 132.

Tre controlli:

1. CLASS agli stessi valori dà 100 θ_s = 1,04182, il valore misurato da Planck: il punto di riferimento è giusto, è la formula a essere spostata.
2. Al minimo dell'analisi finale con l'orologio emergente (spettri completi di Planck, 100 θ_s = 1,04187) il vincolo compresso non calibrato dà χ² = 137.
3. Al minimo del confronto rapido non calibrato, CLASS dà 100 θ_s = 1,04498: circa 10 deviazioni standard dal valore di Planck.

Tutti i modelli del confronto rapido erano adattati con lo stesso vincolo spostato.

## La correzione

Il valore bersaglio di l_A diventa quello che la formula stessa dà per ΛCDM al punto di riferimento di Planck (302,388); incertezze e correlazioni restano quelle pubblicate. Così ΛCDM ai valori di Planck ha χ² = 0 dal vincolo, come deve. L'universo primordiale è identico in tutti i modelli confrontati (lo scambio comincia a redshift 30), quindi la stessa calibrazione vale per tutti.

`quick_calibrato.py` importa `quick.py` o `quick_clock.py`, sostituisce il bersaglio e ne esegue il blocco principale senza altre modifiche:

```
python revisione_v18/quick_calibrato.py revisione_v18/quick.py data quick_cal.json
python revisione_v18/quick_calibrato.py revisione_v18/quick_clock.py data clock_cal.json
python revisione_v18/tabelle_calibrazione.py <cartella dei file JSON>
```

Verifica della correzione: con il vincolo calibrato ΛCDM torna, nel confronto rapido, a ω_m = 0,1409 e H0 = 68,4; l'analisi finale dà ω_m = 0,1409 e H0 = 68,2. Con il vincolo non calibrato dava ω_m = 0,1432.

## Effetto, in breve

- ΛCDM si adatta peggio di circa 3 in χ² (il vincolo giusto di Planck la mette più in tensione con DESI).
- Tutti i modelli con energia oscura che cala guadagnano fra 1,3 e 2,4 in χ² rispetto a ΛCDM, w0wa come il modello. Con Pantheon+: w0wa passa da −6,60 a −7,86, il modello da −7,31 a −8,82.
- I confronti fra i modelli che si adattano bene cambiano poco: il modello guadagna su w0wa fra 0,1 e 0,25 in più; le forme del pozzo si spostano fra loro di 0,2 al massimo.
- Le varianti che si adattano male guadagnano meno o nulla, perché somigliano a ΛCDM: il modello con la sola sorgente peggiora di 0,3–1,0 rispetto a ΛCDM; i picchi dell'orologio molto tardi o molto presto guadagnano meno di 1.
- Il picco migliore dell'orologio resta dov'era; l'orologio stellare resta entro 0,25 dal migliore.
- I tempi del futuro si accorciano di 1–2 miliardi di anni (arresto fra 29 invece di 30, collasso fra 47 invece di 48).
- Nessuna conclusione della versione 1.8 cambia. I numeri del confronto rapido citati nell'articolo (sezione 4.0.4, sezioni 4.1–4.9, nota sulla versione 1.8) e nel README vanno aggiornati con quelli calibrati nella prossima versione.

## A. Forme del pozzo e campioni di supernovae (tabella 4 della v1.8)

Δχ² rispetto a ΛCDM, orologio stellare, confronto rapido: valore calibrato (fra parentesi quello pubblicato).

| Variante | Pantheon+ | Union3 | DES-Dovekie | DESY5 |
| --- | --- | --- | --- | --- |
| χ² di ΛCDM | 1421,58 (1418,76) | 44,20 (41,45) | 1650,93 (1647,90) | 1665,38 (1661,88) |
| w0wa (2 parametri in più) | −7,86 (−6,60) | −14,17 (−12,57) | −11,15 (−9,53) | −18,42 (−16,26) |
| Pozzo sulla massa accumulata, non diluito (forma dell'articolo) | −8,82 (−7,31) | −13,96 (−12,26) | −11,55 (−9,70) | −18,64 (−16,28) |
| Pozzo proporzionale allo spazio creato | −9,27 (−7,68) | −13,02 (−11,37) | −11,45 (−9,58) | −18,07 (−15,72) |
| Pozzo costante | −9,10 (−7,55) | −13,60 (−11,90) | −11,55 (−9,67) | −18,45 (−16,08) |
| Pozzo diluito come la materia (assorbimento fisso per unità di massa) | −9,11 (−7,55) | −10,90 (−9,39) | −10,44 (−8,63) | −16,03 (−13,79) |
| Solo sorgente, senza pozzo | +9,73 (+9,09) | +7,53 (+7,24) | +12,80 (+11,84) | +16,14 (+15,27) |
| Forma dell'articolo, senza togliere energia alla materia | −8,22 (−6,69) | −10,44 (−8,88) | −9,77 (−7,95) | −15,75 (−13,46) |

Parametri di ΛCDM e del modello con Pantheon+ (materia iniziale ω_m, H0):

| | ω_m pubblicato | ω_m calibrato | H0 pubblicato | H0 calibrato |
| --- | --- | --- | --- | --- |
| ΛCDM | 0,1432 | 0,1409 | 68,55 | 68,38 |
| w0wa | 0,1443 | 0,1420 | 67,89 | 67,60 |
| Modello (forma dell'articolo) | 0,1449 | 0,1425 | 67,98 | 67,70 |

## B. Quanto si perde se il minimizzatore non si muove (tabella 5)

Quanto cala il vantaggio su ΛCDM (in χ²) se ogni modello, ΛCDM compresa, resta al minimo di Pantheon+ invece di essere minimizzato sul campione giusto: calibrato (pubblicato).

| Modello | Union3 | DES-Dovekie | DESY5 |
| --- | --- | --- | --- |
| w0wa | 3,96 (3,73) | 0,32 (0,31) | 2,62 (2,60) |
| Modello (forma dell'articolo) | 2,85 (2,72) | 0,11 (0,10) | 2,09 (2,06) |

## C. Quando deve cadere il picco dell'orologio (tabella 6)

Δχ² rispetto a ΛCDM con il picco del tasso di eventi spostato: calibrato (pubblicato).

| Redshift del picco | Pantheon+ | Union3 | DES-Dovekie |
| --- | --- | --- | --- |
| 0,29 | +17,03 (+16,99) | −0,95 (−0,31) | +7,50 (+7,90) |
| 0,58 | +7,85 (+8,31) | −6,78 (−5,75) | +0,40 (+1,28) |
| 0,97 | −1,81 (−0,77) | −12,24 (−10,80) | −6,91 (−5,49) |
| 1,37 | −6,74 (−5,37) | −14,20 (−12,54) | −10,42 (−8,69) |
| 1,86 (formazione stellare osservata) | −8,82 (−7,31) | −13,96 (−12,26) | −11,55 (−9,70) |
| 2,16 | −9,03 (−7,50) | −13,27 (−11,59) | −11,42 (−9,57) |
| 2,56 | −8,79 (−7,28) | −12,16 (−10,55) | −10,88 (−9,05) |
| 3,15 | −7,99 (−6,56) | −10,54 (−9,06) | −9,81 (−8,08) |
| 3,94 | −6,85 (−5,54) | −8,75 (−7,43) | −8,46 (−6,86) |
| 5,42 | −5,22 (−4,12) | −6,54 (−5,47) | −6,65 (−5,27) |
| 7,88 | −3,79 (−2,91) | −4,75 (−3,92) | −5,09 (−3,95) |
| 12,00 | −2,78 (−2,08) | −3,54 (−2,89) | −4,02 (−3,05) |

## D. Futuro dell'espansione secondo la forma del pozzo (tabella 7, Pantheon+)

| Forma del pozzo | L'espansione si ferma: calibrato (pubblicato) | Collasso: calibrato (pubblicato) |
| --- | --- | --- |
| Massa accumulata, non diluito (articolo) | fra 29 miliardi di anni (fra 30 miliardi di anni) | fra 47 miliardi di anni (fra 48 miliardi di anni) |
| Costante | fra 34 miliardi di anni (fra 36 miliardi di anni) | fra 54 miliardi di anni (fra 55 miliardi di anni) |
| Proporzionale allo spazio creato | mai (entro 250 miliardi di anni) (mai (entro 250 miliardi di anni)) | no (no) |
| Diluito come la materia | mai (entro 250 miliardi di anni) (mai (entro 250 miliardi di anni)) | no (no) |

## E. Le tabelle dell'orologio attraverso CLASS modificato (controllo_rapido_stellare.py)

Stessi dati del confronto rapido, ma con l'espansione calcolata dal CLASS modificato dell'analisi finale e l'orologio letto da una tabella. Δχ² rispetto a ΛCDM: calibrato (con il valore pubblicato di l_A).

| Modello | Pantheon+ | Union3 | DES-Dovekie | DESY5 |
| --- | --- | --- | --- | --- |
| w0wa | −7,86 (−6,60) | −14,17 (−12,57) | −11,15 (−9,53) | −18,42 (−16,26) |
| Orologio stellare, codice rapido (fit3.py) | −8,82 (−7,31) | −13,96 (−12,26) | −11,55 (−9,70) | −18,64 (−16,28) |
| Orologio stellare, tabella in CLASS | −8,92 (−7,35) | −13,99 (−12,24) | −11,62 (−9,72) | −18,69 (−16,28) |
| Orologio emergente, tabella in CLASS | −9,31 (−7,56) | −13,49 (−11,59) | −11,67 (−9,59) | −18,48 (−15,90) |

Punto di minimo con Pantheon+ (calibrato) e angolo acustico calcolato da CLASS in quel punto (al minimo dell'analisi finale con l'orologio emergente vale 1,04187):

| Orologio | ω_m iniziale | ω_b | ln α | ln γ | H0 | Ω_m oggi | 100 θ_s (CLASS) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Stellare | 0,14255 | 0,02240 | −2,3824 | +0,1087 | 67,70 | 0,4035 | 1,04187 |
| Emergente | 0,14243 | 0,02241 | −2,1670 | +0,4262 | 67,69 | 0,3919 | 1,04190 |

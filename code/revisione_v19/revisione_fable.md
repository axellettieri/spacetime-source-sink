# Revisione del materiale per la versione 1.9 (22 dicembre 2026)

Revisione critica di quanto fatto dopo la v1.8: calibrazione del confronto rapido, protocollo e corsa con l'orologio
stellare (21 dicembre), tentativo di simulazioni N-body su nexus. Fatta da un modello di IA (Claude, Anthropic) nel
contenitore di lavoro (2 core, nessuna GPU, CLASS modificato e cobaya, senza Planck, ACT, KiDS e DES): non è una
verifica indipendente. Niente è stato eseguito sulle macchine remote, niente è stato committato.

## 0. In breve

1. **La tabella del 21 dicembre è calcolata giusta** (ricalcolata in modo indipendente dai 33 file: identica), ma
   **cinque dei suoi minimi non sono i valori più bassi noti**: lo mostrano i punti trovati dalle altre ricerche
   dello stesso modello. Sulla riga di riferimento ΛCDM è almeno 0,43 troppo alta e l'orologio stellare 0,27; con i
   minimi corretti la riga diventa w0wa −10,00, emergente −7,73, **stellare −11,72 (3,4σ)** invece di −10,44, −8,16,
   −11,88 (3,4σ). La lettura del protocollo non cambia.
2. **I valori di −log posterior non si riproducono rileggendo i file**: CLASS, alla precisione standard, restituisce
   gli spettri in due stati numerici che un cambio dell'ultima cifra di un parametro scambia (verificato qui fino a
   una parte su 10¹⁵); nella verosimiglianza vale fino a 0,76 in χ² di Planck. È questa la «rugosità di qualche
   decimo», ed è la causa dei tre minimi di cobaya non riprodotti: l'attribuzione alle correzioni di HMcode era
   sbagliata. Ogni Δ della tabella ha un'incertezza numerica di circa ±0,5.
3. **La lettura «alla pari con w0wa con un parametro in meno; 3,4σ su ΛCDM = indicazione, non rivelazione» regge**,
   con tre precisazioni da scrivere: i σ sono nominali (modelli non annidati), l'attesa scritta prima della corsa
   (−5…−9) è stata superata, e la differenza fra orologio stellare ed emergente (3,7) non va letta come preferenza.
4. **`quick_calibrato.py` con Python 3.14 perde la calibrazione in silenzio** (i risultati pubblicati sono giusti,
   fatti con il metodo di avvio di Python fino al 3.13). Corretto.
5. **Catena**: scritto `catena_stellare.py` (catene indipendenti senza MPI, ripresa, stato, arresto, R−1 fra le
   catene) con `intervalli_catena.py` e i comandi `catena…` in `ivac.sh`; provato qui dall'inizio alla fine con una
   verosimiglianza ridotta. Una notte dà intervalli preliminari, non la convergenza della v1.4.
6. **N-body**: trovata nel codice la causa del riempimento della memoria (in modalità MANAGED la memoria non veniva
   mai restituita, e nelle corse del modello cresceva a ogni passo); scritta `nbody_ivac_v2.py`, che sta in circa
   11 dei 16 GB di una V100 senza memoria unificata e dà gli stessi spettri della versione 1 (provato su CPU).
   La causa del kernel panic resta non dimostrata.

## 1. Che cosa ho verificato, e come

| Cosa | Come | Esito |
|---|---|---|
| Tabella `risultati_stellare.md` | `ricalcolo_tabella.py`: Δ da χ² e priori gaussiani ricostruiti dai yaml, senza le costanti scritte a mano | identica in tutte le celle; costanti 2 ln 10 e 2 ln 1,4 giuste; i 33 file coerenti al loro interno |
| Fondo, chiusura, tabelle degli orologi, χ² di supernovae e BAO | ricalcolati qui per tutti i 33 punti con CLASS modificato e `ivac_theory.py` | uguali ai valori salvati entro 0,0007 |
| `clock_stellare.dat` | rigenerata con `orologio_stellare.py` | identica byte per byte (sha256 registrato) |
| Calibrazione del confronto rapido | formula ricalcolata (l_A = 302,388, 10,2σ dal valore pubblicato); CLASS allo stesso punto: 100 θ_s = 1,04182; `quick_calibrato.py` rieseguito (36 adattamenti); tabelle rigenerate dai JSON; valori dei due orologi ricalcolati agli ottimi salvati (8 su 8) | tutto riprodotto esattamente |
| Costanti `QUICK` e punto di partenza nel lanciatore, tabella del protocollo (sez. 6) | confronto con i JSON | coincidono (arrotondamento) |
| `prova_ricerca.py` | rieseguito | riproduce le righe del README |
| Minimi fra campioni diversi | `controllo_incrociato.py` | cinque minimi non sono i più bassi (§2, E1) |
| Riproducibilità del valore dei minimi | file della corsa; CLASS qui | due stati numerici (§2, E2) |
| Script della catena | corse vere con verosimiglianza ridotta (BAO, supernovae, priore sull'angolo acustico; 4–7 parametri, fino a 3 blocchi): prova, avvio, stato, arresto, uccisione improvvisa, ripresa, arresto a tempo e per convergenza, tabella, comandi di `ivac.sh` | funziona |
| `nbody_ivac_v2.py` contro `nbody_ivac.py` | CPU, 32³/40³ e 64³/80³ fino a 120 passi, ΛCDM e modello | stessi P(k): 3·10⁻⁷ (ΛCDM), 6·10⁻⁶ (modello) |
| `nbody_stellare.sh` nuovo | giro completo con `docker`, `nvidia-smi` e GPU finti, griglie minuscole su CPU | funziona (tabelle, 8 simulazioni, analisi, llama fermato e riavviato) |

**Non ho potuto verificare**: nulla su GPU (CuPy, memoria di lavoro di cuFFT, tempi), quindi la versione 2 va
provata su nexus con il comando `prova` prima di lanciare; la verosimiglianza completa (tempi, memoria e accettazione
delle catene vere; l'effetto dei due stati numerici misurato direttamente: per questo c'è `prova_rumore.py`); la
causa del kernel panic; il comportamento di docker e llama sulla macchina vera; ai-one.

## 2. Risultati, per gravità

### Errori

**E1. Cinque minimi salvati non sono i valori più bassi noti.**
`lensing_ufficiale/lancia_stellare.py:158` (`best_of`: guarda solo gli avvii della stessa riga),
`lensing_ufficiale/cerca_minimo.py:307-323` (criterio di arresto).
Le corse con campioni di supernovae diversi differiscono solo per la verosimiglianza delle supernovae. Quindi il
posterior di un modello per il campione S si può valutare, senza Planck e lensing, in ogni punto trovato per quel
modello con qualunque campione: [2 × (−log posterior) − χ²_SN] salvato, più χ²_SN,S ricalcolato (serve solo il fondo).
Risultato (`controllo_incrociato.md`), in 2 × (−log posterior):

| Campione | Modello | Minimo salvato | Più basso noto | Differenza | Trovato dalla ricerca |
|---|---|---|---|---|---|
| Pantheon+ | ΛCDM | 12879,49 | 12879,06 | −0,43 | lcdm_desy5 |
| Pantheon+ | stellare | 12868,29 | 12868,02 | −0,27 | ivacst_desdovekie_b |
| Union3 | emergente | 11492,30 | 11491,69 | −0,61 | ivac_desy5_b |
| Union3 | stellare | 11487,58 | 11486,69 | −0,88 | ivacst_desy5_b |
| DES-Dovekie | ΛCDM | 13108,39 | 13108,25 | −0,14 | lcdm_desy5 |

Gli altri undici sono i più bassi noti (w0wa sempre). Con Union3 i due avvii dei due orologi sono finiti alle due
estremità della valle α–γ (H0 = 67,4 e 66,2) a 0,2 in −log posterior l'uno dall'altro, e il punto più basso sta in
mezzo (H0 = 66,7): l'accordo dei due avvii era necessario, non sufficiente. Con Union3, DES-Dovekie e DESY5 il primo
avvio dell'orologio emergente non si è quasi mosso dal punto di Pantheon+ (guadagni 0,02, 0,004 e 0,17).
Le differenze (da 0,14 a 0,88) sono dello stesso ordine del rumore numerico descritto in E2: la tabella corretta non è
«il valore vero», è l'applicazione coerente della regola «il più basso noto», e la distanza fra le due tabelle dà la
misura dell'incertezza.
Effetto sulla tabella (Δ rispetto a ΛCDM; fra parentesi σ per 2, 2, 1 parametri):

| Dati (con lensing debole) | w0wa | Emergente | Stellare | w0wa, corretto | Emergente, corretto | Stellare, corretto |
|---|---|---|---|---|---|---|
| Pantheon+ (riferimento) | −10,44 (2,8σ) | −8,16 (2,4σ) | −11,88 (3,4σ) | −10,00 (2,7σ) | −7,73 (2,3σ) | −11,72 (3,4σ) |
| Union3 | −16,38 (3,6σ) | −10,14 (2,7σ) | −14,87 (3,9σ) | −16,35 (3,6σ) | −10,72 (2,8σ) | −15,72 (4,0σ) |
| DES-Dovekie | −13,25 (3,2σ) | −10,07 (2,7σ) | −14,40 (3,8σ) | −13,11 (3,2σ) | −9,93 (2,7σ) | −14,26 (3,8σ) |
| DESY5 | −20,07 (4,1σ) | −15,58 (3,5σ) | −20,53 (4,5σ) | invariato | invariato | invariato |

Sono limiti superiori: i minimi veri possono essere ancora più bassi. *Correzione*: (a) pubblicare nella v1.9 anche
la tabella con i minimi incrociati, dichiarandola come aggiunta al protocollo; (b) meglio, rifinire: ho aggiunto al
lanciatore lo stadio facoltativo `rf` (cinque terzi avvii `_c` dai punti qui sopra; `bash ~/ivac/ivac.sh lancia rf`,
una o due ore), dopo il quale `riassunto` usa il più basso dei tre e `controllo_incrociato.py` va rieseguito;
(c) scrivere accanto alla tabella che ogni Δ ha un'incertezza numerica di circa ±0,5 (vedi E2).

**E2. I valori dei minimi non si riproducono dai file; la spiegazione data (correzioni di HMcode) era sbagliata.**
`lensing_ufficiale/lancia_stellare.py:319-328, 372-386` (prima: commento e tolleranza speciale per `ivac_nl`),
`lensing_ufficiale/cerca_minimo.py:334` (prima: 10 cifre).
Fatti, dai file della corsa (`rumore_class.txt`, parte 1):
- i punti migliori di `lcdm_pp` e `ivacst_pp`, riletti dal `.best.txt` all'inizio dello stadio sn (stessa macchina,
  stesso codice, 40–70 minuti dopo), danno un χ² di Planck ad alti ℓ più alto di **0,76** e **0,74**; quelli di
  `w0wa_pp` e `ivac_pp` danno lo stesso valore;
- dei sei minimi salvati da cobaya, tre non si riproducono: orologio emergente senza lensing +0,72 in χ² (il caso
  noto), **ΛCDM con lensing +0,47, w0wa senza lensing +0,22** (non erano fra i punti controllati da `prova`); gli
  altri tre si riproducono a 0,001. Sempre e solo nel termine di Planck ad alti ℓ, sempre verso l'alto.
Le correzioni di HMcode agiscono solo quando `has_ivac` è vero: non possono spiegare ΛCDM e w0wa, né i due casi
dello stesso giorno. Fatti, con CLASS qui (`rumore_class.txt`, parte 2): lo stesso punto dà sempre gli stessi
spettri (stesso oggetto, oggetto nuovo, 1 o 2 thread: differenza zero); cambiando ω_b, ω_cdm o H0 di una parte su
10⁹, e anche su 10¹⁵, il TT lensato salta di 1,5·10⁻⁴ (rms; EE 3,7·10⁻⁴) in circa metà dei casi, fra due stati;
la tolleranza dell'integrazione delle perturbazioni non c'entra. Un salto di quella forma vale alcuni decimi di χ²
sul Planck ad alti ℓ. Dunque: cobaya salva 8 cifre, `cerca_minimo.py` ne salvava 10, e l'arrotondamento basta a
cambiare stato; il minimizzatore finisce sempre nello stato basso, quindi il valore riletto può solo salire.
Conseguenze: (1) ogni −log posterior salvato è definito a ±0,2–0,4, ogni Δ a circa ±0,5 (anche dalle coppie di
avvii: rms 0,37, massimo 0,69 in 2 × −log posterior); le due cifre decimali della tabella non sono significative;
(2) sulla riga di riferimento ΛCDM e orologio stellare sono entrambi nello stato basso, per quantità quasi uguali:
il loro Δ non ne risente; (3) i confronti fra modelli a meno di 1 non si possono decidere.
*Correzioni fatte*: `.best.txt` con 17 cifre (ora il file riproduce il proprio valore, e una ricerca ripresa riparte
dal valore giusto); `prova` controlla tutti e sei i minimi, con la regola «ogni termine diverso da Planck ad alti ℓ
entro 0,05, il totale entro 0,5» e il commento corretto. *Da fare su nexus* (15 minuti, quando le catene non
girano): `bash ~/ivac/ivac.sh rumore`, che valuta ogni punto migliore con tutte le cifre, come scritto nel file e in
otto punti spostati di 10⁻⁹, e stampa il Δ con il minimo, con il più basso e con la media: è la verifica diretta di
questa spiegazione e dà Δ che non dipendono dallo stato. *Per una versione futura*: capire quale tabella interna di
CLASS cambia dimensione (non l'ho cercato) o alzare la precisione di CLASS.

**E3. `quick_calibrato.py` con Python 3.14 o successivo adatta con il bersaglio non calibrato, in silenzio.**
`revisione_v18/quick_calibrato.py:69-74`, `lensing_ufficiale/controllo_rapido_stellare.py:164-165`.
Lo script cambia il bersaglio nel modulo importato e poi avvia i processi di lavoro. Da Python 3.14 su Linux il
metodo di avvio predefinito è `forkserver`: i processi reimportano lo script e usano il valore pubblicato, mentre il
processo principale stampa il messaggio di calibrazione. Provato (`prova_forkserver.py`): con `forkserver` i 36
adattamenti «calibrati» escono identici a quelli non calibrati. I risultati in `risultati_calibrazione/` sono
giusti (rifatti qui: identici), ma chi rieseguisse i comandi del README con Python 3.14 (quello di nexus e di
`ivac.sh installa`) otterrebbe numeri sbagliati senza avviso. *Corretto*: metodo `fork` imposto nei due script;
riprovato partendo da `forkserver`: risultati calibrati.

**E4. `nbody_ivac.py` in modalità MANAGED non restituisce mai la memoria.** `nbody/nbody_ivac.py:33-34, 44-46`.
`free()` svuota la riserva predefinita di CuPy, ma con `MANAGED=1` gli array vengono da un'altra riserva (quella a
memoria unificata, installata come allocatore e di cui non si conserva il riferimento): tutti i blocchi usati
restano occupati fino alla fine. In più, nelle corse del modello gli array lunghi quanto il numero di particelle
crescono a ogni passo, e un blocco del passo prima non basta per lo stesso array al passo dopo. Dettagli e
conseguenze in §5. Il file non è stato toccato (come richiesto): lo sostituisce `nbody_ivac_v2.py`.

### Da correggere

**S1. «Converged» significa «l'ultimo giro ha guadagnato poco», non «è un minimo».**
`lensing_ufficiale/cerca_minimo.py:53, 307-323`. Il criterio (fissato nel protocollo) chiede che l'ultimo giro lungo
gli assi e l'ultimo passo di BOBYQA guadagnino *ciascuno* meno di 0,25: la somma può arrivare a 0,5, e dopo l'ultimo
passo non c'è un giro di controllo. Nei fatti: 10 ricerche su 33 si sono fermate dopo un solo giro; `ivacst_pp` (la
riga di riferimento) con 0,178 + 0,072 = 0,2499; `w0wa_desdovekie_b` (usata in tabella) con 0,329 e `w0wa_union3`
con 0,286 in tutto; `lcdm_union3_b` subito dopo un giro che aveva guadagnato 0,24. È coerente con il protocollo, ma
spiega i decimi lasciati (E1). *Proposta*: nella tabella chiamare la colonna «arresto regolare» o spiegare la
parola; per il futuro chiedere un giro finale sotto 0,1, oppure adottare come regola fissa il terzo avvio dal
miglior punto incrociato.

**S2. La significatività è nominale e va detta tale.** `lensing_ufficiale/protocollo_stellare.md:69-73, 84-95`.
Il calcolo è giusto: Δ = −11,88 con un grado di libertà dà 3,45σ (−11,72: 3,42σ). Ma il modello non contiene ΛCDM
come caso particolare (α e γ sostituiscono Λ), quindi la distribuzione χ² con un grado di libertà è una convenzione,
non un teorema. *Proposta*: scrivere «3,4σ nominali» e affiancare il criterio di Akaike, che non richiede modelli
annidati: sulla riga di riferimento ΔAIC = −9,9 (stellare), −6,4 (w0wa), −4,2 (emergente); con i minimi corretti
−9,7, −6,0, −3,7. Altre cautele da scrivere accanto al numero:
- *Dati già visti.* Il protocollo protegge dalle scelte fatte dopo (definizione dell'orologio, riga di riferimento,
  statistica), non dal fatto che BAO, supernovae e scala acustica fossero già stati adattati con questo stesso
  orologio nel confronto rapido. Metà del Δ viene da lì: BAO −3,7, supernovae −2,5. Il resto: Planck ad alti ℓ
  −3,0, priori gaussiani −1,9 (di cui −1,8 la calibrazione di Planck, che ΛCDM vuole a 1,6σ dal suo priore),
  lensing di ACT −0,9, KiDS −1,3, DES +1,4, bassi ℓ 0,0.
- *Attesa mancata.* Il protocollo (riga 118) prevedeva un Δ fra −5 e −9, cioè fra 2σ e 3σ; è uscito −11,9. Va
  scritto. Una parte è il minimizzatore nuovo: con gli stessi dati w0wa è passato da −8,81 a −10,44 e l'orologio
  emergente da −6,78 a −8,16.
- *Varianti provate.* Lungo il progetto sono state provate dodici posizioni del picco dell'orologio, più forme del
  pozzo, sei soglie dell'orologio emergente, due orologi, più trattamenti dello spettro non lineare. L'orologio
  stellare è quello dell'ipotesi originale ed è stato fissato prima della corsa, ma un fattore di prova non è
  calcolabile e il 3,4σ non lo contiene.
- *Campioni non indipendenti.* Le quattro righe condividono supernovae, BAO e CMB: da 3,4σ a 4,5σ non sono quattro
  conferme. La riga a 4,5σ usa DESY5, già sostituito dalla ricalibrazione DES-Dovekie.
- *Correzione N-body in prestito.* Con il solo HMcode il Δ è −11,21: la correzione sposta 0,67, dentro l'incertezza
  numerica. La correzione propria è un controllo di coerenza, non può cambiare la lettura.
- *Stellare contro emergente.* Il protocollo non prevede il caso uscito (stellare migliore di 3,7, con un parametro
  in meno). Non è una preferenza per la formazione stellare: senza lensing i due orologi sono pari (−9,10 e −8,63),
  e con il lensing 2,2 dei 3,7 stanno nel termine di Planck ad alti ℓ, quello dei due stati numerici. La frase
  onesta è: «la soglia aggiustata dell'orologio emergente non ha comprato un adattamento migliore».

**S3. Protocollo: aggiunte da dichiarare prima delle prossime corse.** Il protocollo dice che non ci sono catene né
correzione N-body propria (sezioni 2 e 7). Catena, stadio `nb`, stadio `rf` e tabella incrociata sono aggiunte
successive: vanno elencate come tali (sezione 4: «any deviation… listed with the results»), con la regola di lettura
scritta prima di vedere il numero. Testo proposto in §7.

**S4. `ivac.sh ferma` uccideva ogni processo Python dell'ambiente.** `lensing_ufficiale/ivac.sh:109-113`. Dopo dieci
secondi faceva `pkill -KILL -f $B/venv/bin/python`: avrebbe ucciso anche le catene e lo stadio `nb`. *Corretto*:
termina solo il gruppo di processi del lanciatore. `running()` ora controlla anche che il pid sia davvero del
lanciatore (dopo un riavvio della macchina un pid può essere riusato).

**S5. `nbody_stellare.sh`: llama poteva restare fermo, nessuna guardia sulla memoria.** `nbody/nbody_stellare.sh`.
(a) Se dopo aver fermato llama una GPU risultava occupata, lo script usciva lasciandolo fermo; (b) se la catena di
calcolo falliva (simulazioni mancanti, errore, panic) llama non veniva riavviato; (c) dopo una simulazione uccisa
per mancanza di memoria ne partiva subito un'altra; (d) niente controllava la memoria di sistema, e il processo
ucciso dal kernel poteva non essere il nostro; (e) la cache di CUDA finiva in `~/.nv`, fuori dalla cartella; (f) lo
stadio `nb` partiva da solo anche con le catene in corso. *Corretto*, vedi §5 e §6. **Da controllare subito su
nexus**: dopo il panic llama potrebbe essere ancora fermo (`bash ~/ivac/nbody_stellare.sh stato` lo dice,
`… llama` lo riavvia).

**S6. `prova` non controllava due dei punti di partenza.** `lensing_ufficiale/lancia_stellare.py:326-328`.
`lcdm_pp` e `w0wa_nl` non erano nell'elenco: con la tolleranza di 0,2 il primo avrebbe fatto fallire i controlli
(+0,24) e portato a E2 prima della corsa. *Corretto* (E2).

### Minori

- **M1.** `risultati_stellare.md`: «The search tolerance is 0.25» accanto a differenze fino a 0,34 fa pensare a una
  violazione. È la soglia di arresto, non la precisione: scrivere «le differenze misurano la precisione delle
  ricerche, circa 0,3».
- **M2.** `lancia_stellare.py:267-272` (`pack`): avrebbe messo nell'archivio dei risultati
  `nbody_st/llama_fermati.txt` (nomi dei contenitori della macchina ospite). Escluso.
- **M3.** `lancia_stellare.py:123-125`: lo stadio `nb` senza lo stadio `sn` finiva su `catene/None.best.txt`. Ora
  dà un messaggio. Lo stadio `nb` ha un solo avvio per riga, a differenza dello stadio `sn`: dirlo nella tabella.
- **M4.** `lancia_stellare.py:49-54`: `STELLARE_PARALLEL` accetta in silenzio nomi di stadio inesistenti.
- **M5.** `cerca_minimo.py:54`: `MIN_PRED = 0,02` è molto sotto il rumore numerico (0,4): lungo gli assi della
  cosmologia i passi piccoli sono rumore. Non tocca la correttezza (ogni passo è verificato), solo l'efficienza.
- **M6.** `ivac.sh:42`: ogni `prova` o `lancia` fa `git pull` e ricopia gli script: una corsa ripresa può usare
  codice diverso. Ora la versione usata viene annotata in `log/versioni.log`. `ivac.sh:65`: `uv` viene scaricato
  come «latest», senza versione fissata. I percorsi negli script non sono fra virgolette: la cartella non deve
  contenere spazi.
- **M7.** `lancia_stellare.py:204-216, 239-242`: una ricerca ripresa con un nuovo `lancia` ricomincia il conteggio
  dei tre tentativi e riscrive il log della ricerca interrotta.
- **M8.** `README.md:27`, `code/README.md:155` e `code/LEGGIMI.txt:94` dicono ancora che la corsa stellare è
  «prepared, not yet run», e non elencano i file nuovi (non li ho toccati).
- **M9.** `calibrazione_19dic.md`: nessuna affermazione oltre i numeri. Una precisazione utile: il bersaglio
  calibrato corregge la formula al primo ordine; il controllo che conta è l'angolo acustico di CLASS agli ottimi
  (1,04187 e 1,04190 contro 1,04182), entro 0,3σ di Planck.

## 3. La lettura del risultato

- **«Alla pari con w0wa con un parametro in meno»**: calcolato bene e formulato bene. Sulla riga di riferimento la
  differenza è 1,44 a favore dell'orologio stellare (1,72 con i minimi corretti), sotto la soglia di 2 del protocollo
  e meno di tre volte l'incertezza numerica (±0,5); sulle altre righe la differenza stellare − w0wa va da −1,2 a
  +1,5 (da −1,2 a +0,6 con i minimi corretti). Non scrivere «meglio di w0wa».
- **«3,4σ su ΛCDM: indicazione, non rivelazione»**: calcolato bene; aggiungere «nominali» e le cautele di S2. Il
  numero regge alle correzioni: −11,72 (3,4σ); servirebbe un errore di 1,4 in −log posterior sul minimo di ΛCDM
  per scendere sotto 3σ, contro i 0,2–0,4 visti.
- **ΛCDM DESY5, due avvii a 0,34** (e DES-Dovekie a 0,27), sopra la soglia di 0,25: non è una violazione (M1).
  I due avvii di ΛCDM partono quasi dallo stesso punto, quindi quelle differenze misurano proprio il rumore.

## 4. La catena (compito B)

**File.** `lensing_ufficiale/catena_stellare.py` (controlli, avvio e sorveglianza, stato, arresto),
`lensing_ufficiale/intervalli_catena.py` (R−1 e tabella degli intervalli), comandi `catena-prova`, `catena [ore]`,
`catena-stato`, `catena-ferma`, `catena-analisi` in `ivac.sh`.

**Scelte.**
- *Catene indipendenti, niente MPI.* Ogni catena è un processo di cobaya con la propria uscita
  (`catene/ivacst_catena_<i>.1.txt`); se una cade le altre continuano, e ognuna si riprende da sola. Installare un
  MPI da pip nella cartella si potrebbe, ma su una macchina in prestito aggiunge un rischio che non posso provare
  da qui; il prezzo della rinuncia è che la proposta non si impara dall'insieme delle catene, quindi resta fissa.
- *Stesso ingresso dello stadio pp*: si parte da `ivacst_pp.yaml` scritto dal lanciatore (teoria, verosimiglianze,
  priori, tabella dell'orologio) e dall'ambiente di `spec('ivacst_pp')` (`IVAC_NBODY_CORR`, `IVAC_NBODY_KMAX=2`);
  cambia solo il campionatore. Proposta: `catene/ivac_lente.covmat`, scala 1,9 come nella v1.4, senza apprendimento
  e senza trascinamento dei parametri veloci (la v1.4 lo usava; qui lo schema più semplice, quello che ho potuto
  provare).
- *Partenze disperse*: ogni catena parte da un punto estratto dalla gaussiana della covarianza attorno al minimo
  di `ivacst_pp` (semi fissi), così R−1 non è artificialmente piccolo all'inizio; il primo 30% si scarta comunque.
- *Blocchi* ricavati da cobaya (teoria; KiDS; DES; calibrazione di Planck; primi piani di Planck); i blocchi che non
  richiedono CLASS sono visitati 2 e 4 volte più spesso (costano poco rispetto a CLASS: `catena-prova` misura i
  tempi veri di ogni blocco e li stampa).
- *Arresto*: ogni dieci minuti R−1 fra le catene; ci si ferma quando tutti i parametri d'interesse sono sotto 0,02
  (il livello della v1.4) sia scartando il 30% sia la metà, per due controlli di seguito, oppure allo scadere delle
  ore. Rilanciando, le catene riprendono e si allungano: le notti si sommano.
- *Robustezza*: righe troncate e file di blocco lasciati da un'uccisione vengono sistemati alla ripresa (è successo
  davvero durante le prove: il contenitore ha ucciso tutto, e la ripresa ha funzionato); una catena che cade viene
  ripresa fino a tre volte; i controlli rifiutano di partire se la memoria non basta o i thread superano i
  processori.

**Che cosa aspettarsi in una notte.** Un passo che muove la cosmologia costa una corsa di CLASS (20–35 s): 8 catene
da 3 thread ne fanno circa 10.000 in dieci ore, 1.300 per catena. Le catene pubblicate della v1.4 (MPI, proposta
appresa, R−1 < 0,02) si erano fermate a circa 135.000 punti accettati per modello: molte volte di più. Le sonde
della ricerca del 21 dicembre dicono che lungo due assi della cosmologia il posterior è largo la metà della
covarianza usata come proposta (valle curva α–γ), e catene giocattolo con quella forma hanno un tempo di
autocorrelazione di 50–300 passi (`efficienza_proposta.txt`): da 4 a 25 punti indipendenti per catena, da 35 a 200
in tutto. Quindi dopo una notte: R−1 fra 0,04 e 0,25 sui parametri della valle (α, γ, H0); medie buone a 0,1–0,2σ,
larghezze al 5–15%. **Intervalli preliminari**, da confermare con altre notti; per usarli nelle previsioni conviene
aspettare almeno R−1 < 0,05. È una stima fatta con un modello giocattolo: il numero vero lo dà `catena-stato`.
Lo script non chiama «convergente» niente che non lo sia e scrive il verdetto nella tabella.

**Comandi su nexus** (dopo che i file nuovi sono sul repository; `ivac.sh` e `nbody_stellare.sh` in `~/ivac` sono
copie a mano e vanno aggiornate; eventuali copie vecchie di `lancia_stellare.py` in `~/ivac` vanno tolte, perché
vincono su quelle del repository):

```bash
git -C ~/ivac/repo pull --ff-only && cp ~/ivac/repo/code/lensing_ufficiale/ivac.sh ~/ivac/repo/code/nbody/nbody_stellare.sh ~/ivac/ && bash ~/ivac/ivac.sh catena 10
```

Il comando fa prima i controlli (qualche minuto: minimo riprodotto, tempo e memoria per catena, stima di quanto si
ottiene) e parte solo se passano. Il minimo conta come riprodotto se ogni termine del χ² diverso da Planck ad alti ℓ
torna entro 0,05 e il totale entro 0,02, oppure entro 0,6 quando cambia solo lo stato numerico di CLASS (E2): un
ingresso sbagliato (correzione N-body, tabella dell'orologio) sposta gli altri termini e viene fermato.
Poi: `bash ~/ivac/ivac.sh catena-stato` (avanzamento e R−1), `bash ~/ivac/ivac.sh catena-ferma`, di nuovo
`bash ~/ivac/ivac.sh catena 10` per un'altra notte. A ogni arresto, se le catene sono abbastanza lunghe, scrive
`risultati_catena.md`, `risultati_catena.json`, `catene/ivacst_catena.campioni.txt` (400 punti di peso uguale, per
le previsioni) e `risultati_catena.tgz`. Più catene con meno thread rendono di più in totale
(`CATENA_PARALLEL=12x2`, da scegliere al primo avvio), ma ogni catena è più corta; 8x3 è il compromesso scelto.

## 5. N-body (compito C)

**Diagnosi.** Tre fatti, due certi e uno probabile.
1. *Certo (lettura del codice).* Con `MANAGED=1` la versione 1 non restituisce mai memoria (E4). Già una corsa ΛCDM
   occupa così molto più del picco reale: i circa 27 GB di sistema per simulazione, oltre ai 16 della GPU.
2. *Certo (lettura del codice e tabelle).* Nelle corse del modello il numero di particelle cresce: pochi per passo
   fino al passo 60, più di 43 per passo (quanto basta a cambiare la taglia dei blocchi a ogni passo) dal passo 65
   circa, 100 al passo 80. Da lì a ogni passo almeno un blocco da 1,6 GB va chiesto ex novo, e quelli vecchi restano.
3. *Probabile, non provato.* Aggiungendo 1,6 GB o più a ogni passo, la memoria di sistema rimasta si esaurisce in
   una o due decine di passi: un crollo fra il passo 70 e il passo 80, cioè dopo circa 8 minuti a 10 passi al
   minuto, è quanto osservato. Che il kernel panic sia l'esito dell'esaurimento dentro il driver della memoria
   unificata è coerente ma resta un'ipotesi. **Controllo facile**:
   `tail -n 2 ~/ivac/calcoli_finali/nbody_st/log_sim_*.txt` deve mostrare che la simulazione in corso al momento
   del panic era una del modello (`ivac`) ferma a «step 60» o «step 80». Se era una ΛCDM, questa spiegazione cade.
   Per le cause fisiche vale la pena chiedere al proprietario della macchina il registro degli eventi della scheda
   di gestione del server all'ora del panic, e guardare gli errori di memoria delle GPU
   (`nvidia-smi -q | grep -i -A3 ecc`).

**Bilancio di memoria** a 512³ particelle e 640³ celle, modello con orologio stellare (capacità 187 milioni di
particelle, calcolata qui dalle tabelle vere: |ΔM|/M = 0,377), in GB = 10⁹ byte; W è l'area di lavoro di cuFFT
(circa 2,1; non misurabile qui):

| | Versione 1 | Versione 2 |
|---|---|---|
| Posizioni, momenti | 2,25 + 2,25 | 2,25 + 2,25 |
| Masse | 0,75 | 0,19 (un byte per particella) |
| Funzione di Green | 0,53 | 0,53 |
| Accelerazioni (vecchie e nuove) | 2,22 + 1,48 | non conservate |
| Potenziale, gradiente e sua copia | 1,05 + 1,05 + 1,05 | 1,05 + 1,05 |
| Gradiente nello spazio reale | 1,05 | 1,05 |
| **Picco** | **13,7 + W ≈ 15,8** | **8,4 + W ≈ 10,5** |

Una V100 ha 16,9 GB, circa 16,5 utilizzabili: la versione 1 era al limite anche senza frammentazione (più i due
temporanei da 2,2 GB della deriva), la versione 2 lascia circa 6 GB. Su CPU a 1/64 della taglia i conti tornano
con la misura (`memoria_nbody.txt`), tranne la trasformata, che su GPU è diversa.

**Versione 2** (`nbody/nbody_ivac_v2.py`): stessa fisica, stesse condizioni iniziali (stesso generatore, stesse
chiamate), stesse uscite; le operazioni su ogni particella e cella sono le stesse nello stesso ordine. Cambia: le
accelerazioni non si conservano (i due mezzi calci con la stessa forza si applicano mentre la si interpola, a
blocchi); masse come segno; deriva, deposito e interpolazione a blocchi di 8 milioni con indici a 32 bit; la
trasformata inversa può sovrascrivere l'ingresso; lo spettro si raccoglie a fette; i quattro depositi del campo di
momento condividono gli indici. Niente memoria unificata: se non ci sta, errore pulito di CuPy e il processo esce.
All'avvio controlla la memoria libera della GPU e stampa quella occupata; `--memory 3` fa tre passi a piena taglia
e uno spettro, per leggere il picco vero prima di una corsa lunga. Non ho usato due GPU con accesso fra pari: CuPy
non ha array distribuiti né una trasformata 3D reale su più GPU, e con 6 GB di margine non serve.
Due differenze volute rispetto alla versione 1: la massa totale è contata esattamente (la versione 1 sommava 1,3·10⁸
numeri in singola precisione a ogni passo, e nelle corse ΛCDM creava per questo 29 particelle spurie; la versione 2
nessuna); con blocchi più piccoli le masse arrivano alle celle in ordine diverso (arrotondamento).

**Prova** (`nbody/prova_nbody_v2.py`, su CPU): a 64³ particelle, 80³ celle e 120 passi gli spettri delle due versioni
differiscono al più di 3·10⁻⁷ (ΛCDM) e 6·10⁻⁶ (modello), con lo stesso numero di particelle finali; a blocchi piccoli
lo stesso. Sono differenze di arrotondamento, molto sotto la precisione che serve alla correzione N-body (la prova
su GPU del lanciatore accetta fino a 10⁻³).

**`nbody_stellare.sh`** ora: usa la versione 2 senza MANAGED; ha il comando `prova` (su una GPU: simulazioni piccole
con le due versioni, che devono dare gli stessi spettri, poi tre passi a piena taglia con la memoria); una
simulazione alla volta per impostazione (`NBODY_GPUS=4` per quattro); non parte se la memoria di sistema libera è
sotto 8 GB e rende le simulazioni le prime vittime in caso di esaurimento; dopo un fallimento non lancia altro su
quella GPU; riavvia llama comunque finisca (se docker non chiede la password; altrimenti lo scrive in `stato`);
non avvia lo stadio `nb` se le catene girano. Le simulazioni già finite con la versione 1 andrebbero messe da
parte, perché le otto vengano dallo stesso codice:

```bash
cp ~/ivac/repo/code/nbody/nbody_stellare.sh ~/ivac/ && mkdir -p ~/ivac/calcoli_finali/nbody_st/v1 && mv ~/ivac/calcoli_finali/nbody_st/sim_* ~/ivac/calcoli_finali/nbody_st/log_sim_* ~/ivac/calcoli_finali/nbody_st/v1/ 2>/dev/null; bash ~/ivac/nbody_stellare.sh prova
```

e solo se finisce con «test passed»: `bash ~/ivac/nbody_stellare.sh lancia`. Consiglio di non farlo la stessa notte
delle catene finché non si è vista almeno una simulazione arrivare in fondo. In alternativa le otto simulazioni
si possono fare su ai-one come per l'orologio emergente (3–5 ore), anche lì con la versione 2.

## 6. Modifiche ai file esistenti (tutte, non committate)

| File | Modifica |
|---|---|
| `lensing_ufficiale/cerca_minimo.py` | `.best.txt` scritto con 17 cifre invece di 10 (riga 334); descrizione dell'uscita |
| `lensing_ufficiale/lancia_stellare.py` | `prova`: controllati tutti e sei i minimi salvati, nuova regola (`reproduced`, `TOL`, `TOL_TERM`), commento corretto; stadio facoltativo `rf` (dizionario `RF`, terzo avvio `_c` in `spec`, `best_of` e `summary`); messaggio se manca il punto di partenza dello stadio `nb`; `pack` esclude il file dei contenitori di llama |
| `lensing_ufficiale/ivac.sh` | comandi `catena-prova`, `catena`, `catena-stato`, `catena-ferma`, `catena-analisi`, `rumore`; `ferma` termina solo il gruppo del lanciatore; `running` verifica il processo; copia anche gli script nuovi (una copia accanto a `ivac.sh` vince); `log/versioni.log` |
| `nbody/nbody_stellare.sh` | versione 2 senza MANAGED; comando `prova`; una simulazione alla volta; guardie su memoria di sistema e GPU; arresto della coda dopo un fallimento; llama riavviato in ogni uscita e mostrato in `stato`; `CUDA_CACHE_PATH` nella cartella; stadio `nb` non avviato con le catene in corso |
| `revisione_v18/quick_calibrato.py` | metodo di avvio `fork` imposto (E3) |
| `lensing_ufficiale/controllo_rapido_stellare.py` | idem |

Non toccati: `nbody_ivac.py`, i file dei risultati, il protocollo, i README, l'articolo.

**File nuovi**: `lensing_ufficiale/catena_stellare.py`, `intervalli_catena.py`, `prova_rumore.py`;
`nbody/nbody_ivac_v2.py`, `prova_nbody_v2.py`; `revisione_v19/` (questo rapporto, `README.md`, e gli script dei
controlli con le loro uscite: `ricalcolo_tabella`, `controllo_incrociato`, `rumore_class`, `efficienza_proposta`,
`memoria_nbody`, `prova_forkserver`).

## 7. Testo proposto per l'aggiunta al protocollo (da datare prima delle corse)

> **Additions after the run (22 December 2026).** (1) A review found that five stored minima are not the lowest
> values known (cross-sample check) and that every Δ has a numerical uncertainty of about ±0.5 (two numerical states
> of CLASS). The table of 21 December stays as run; a second table gives the lowest value known for every model,
> after third starts from the points found by the check (stage rf). (2) Monte Carlo chains are run for the reference
> row only, to give intervals; they are called converged when every cosmological parameter has R−1 < 0.02 across the
> chains, preliminary below 0.1, and are not used to change any best fit. (3) The N-body correction is measured for
> the stellar clock and the best fits are repeated with it (stage nb). The reference row stays the one fixed above;
> the new values are reported next to it. If they differ from the reference by less than 1, the borrowed correction
> is confirmed as adequate; if by more, both are quoted and the reason is looked for.

## 8. Ordine consigliato dei prossimi passi

1. Committare e pubblicare i file; su nexus aggiornare `ivac.sh` e `nbody_stellare.sh`; controllare llama.
2. Stanotte: catene (`catena 10`). Niente GPU, niente memoria unificata.
3. Di giorno, a catene ferme: `ivac.sh rumore` (15 minuti) e `ivac.sh lancia rf` (una o due ore), poi `riassunto`
   e `controllo_incrociato.py`.
4. N-body: guardare i log del panic (§5), poi `nbody_stellare.sh prova`; se passa, `lancia`; poi lo stadio `nb`.
5. Nella v1.9: tabella con i minimi rifiniti e l'incertezza numerica, σ «nominali» con ΔAIC, cautele di S2,
   aggiunta al protocollo, spiegazione corretta dei minimi non riprodotti, numeri calibrati del confronto rapido.

# Spazio creato dagli eventi al posto dell'energia oscura: un modello sorgente–pozzo e il confronto con i dati

**Pasquale Axel Lettieri** ([ORCID 0009-0001-0756-6467](https://orcid.org/0009-0001-0756-6467)) · Ricercatore indipendente, Novedrate (CO), Italia · [axellettieri83@gmail.com](mailto:axellettieri83@gmail.com) · 25 dicembre 2026 · bozza v1.9.1 · DOI [10.5281/zenodo.24250555](https://doi.org/10.5281/zenodo.24250555)

## Riassunto

Un modello che spiega l'accelerazione dell'espansione senza un'energia oscura come sostanza a sé: al suo posto c'è spazio creato dagli eventi della materia e riassorbito dalle masse. Con l'orologio degli eventi originale dell'ipotesi, la storia osservata della formazione stellare, il modello ha un solo parametro in più di ΛCDM e nessun parametro tarato sui dati. Nell'analisi finale (verosimiglianze complete di Planck, lente di ACT DR6, DESI DR2, Pantheon+ e lente debole di KiDS-Legacy e DES Y6), condotta secondo un protocollo fissato prima del calcolo e con i priori dei parametri di disturbo inclusi, il modello migliora il χ² di ΛCDM di 11,8–12,3, cioè 3,4–3,5 sigma nominali; w0wa, con due parametri in più, lo migliora di 10,0–10,4 (2,7–2,8 sigma). Il modello descrive quindi i dati quanto w0wa, con un parametro in meno: la differenza fra i due, 1,8, è sotto la soglia di 2 fissata nel protocollo. Secondo il protocollo la preferenza su ΛCDM è un'indicazione, non una rivelazione: i sigma sono nominali, perché i modelli non sono annidati; molte varianti del modello sono state provate lungo il lavoro; le distanze di DESI e delle supernovae erano già state usate per sceglierne la forma; e il risultato ha superato l'attesa scritta prima del calcolo (un miglioramento fra 5 e 9). Ogni valore ha un'incertezza numerica di circa ±0,5. Senza la lente debole il modello migliora il χ² di 8,6 (2,9 sigma) e w0wa di 9,7 (2,7 sigma). Con l'orologio emergente delle simulazioni, la cui soglia è scelta sui dati, il miglioramento con la lente è minore (7,7–8,2). Le versioni 1.3–1.5 riportavano valori sbagliati, perché escludevano i priori dei parametri di disturbo e non contavano la soglia (nota sulla versione 1.6), e le versioni 1.6–1.8 valori non minimizzati per gli altri campioni di supernovae (nota sulla versione 1.8). Le misure di crescita delle strutture di DESI non distinguono i modelli.

Il ritmo degli eventi è stato preso in due modi indipendenti: dalla storia osservata della formazione stellare e dal collasso gravitazionale della materia, calcolato con simulazioni a N corpi e con la teoria di Press e Schechter. Senza la lente debole i due orologi danno lo stesso accordo; con la lente l'orologio stellare, che non ha parametri, fa meglio di quello emergente, ma buona parte della differenza sta nel termine più toccato dal rumore numerico, e non va letta come una preferenza (sezione 4.0.5).

Se le masse continuano ad assorbire spazio anche dopo aver esaurito quello creato dagli eventi recenti, il modello prevede che l'espansione si fermi fra circa 30 miliardi di anni e che l'universo ricollassi fra circa 45–50 miliardi di anni. Questo dipende dalla forma del pozzo: nel modello l'assorbimento per unità di massa cresce con l'espansione; con un pozzo che si diluisce come la materia, che in un confronto rapido si accorda con i dati di riferimento altrettanto bene (sezione 4.0.4), il ricollasso non avviene. Il modello non spiega la tensione di Hubble, e la sua versione locale è esclusa dai dati.

Una serie di esperimenti numerici esplorativi su grafi mostra che una regola locale di creazione può dare un effetto diffuso, che con un bilancio chiuso dell'energia si ottengono cicli di espansione e collasso, e che un oggetto in moto fatto di segnali interni rallenta il proprio tempo e si accorcia, come nella relatività, con scarti che calano al crescere dell'oggetto rispetto alla grana del grafo. Questi esperimenti sono giocattoli a due dimensioni e non costituiscono una derivazione del modello.

Il modello fa previsioni numeriche per i dati completi di DESI e per Euclid, depositate prima della loro pubblicazione: con l'orologio emergente il 17 novembre 2026 e con l'orologio stellare il 24 dicembre 2026 (sezione 4.10). La previsione più netta riguarda la distanza radiale delle oscillazioni acustiche ad alto redshift: più lunga di quella di ΛCDM dello 0,7–0,9% fra redshift 1,3 e 2,3, e di quella di w0wa dello 0,2–0,3%. Il criterio di decisione è fissato in anticipo. L'analisi non è stata verificata in modo indipendente da un cosmologo; tre revisioni critiche, l'ultima fatta da un secondo modello di intelligenza artificiale, hanno trovato gli errori corretti nelle versioni 1.6, 1.8 e 1.9.

### Nota sulla versione 1.9 (nuovi calcoli e correzioni)

Questa versione contiene i calcoli annunciati nella versione 1.8, fatti fra il 19 e il 24 dicembre 2026, e due correzioni.

1. **Orologio stellare nell'analisi finale.** Il modello con la storia osservata della formazione stellare come orologio (un parametro in più di ΛCDM, nessuna soglia) è stato calcolato con l'analisi finale. Il calcolo segue un protocollo scritto il 19 dicembre, prima di ogni corsa (`code/lensing_ufficiale/protocollo_stellare.md`): stessi dati, codice e minimizzatore per tutti i modelli, con riga di riferimento e regole di lettura fissate in anticipo. Con la lente debole e Pantheon+ il modello migliora il χ² di ΛCDM di 11,8–12,3 (3,4–3,5 sigma nominali), w0wa di 10,0–10,4 (2,7–2,8 sigma). Secondo il protocollo il modello è «alla pari con w0wa», e la preferenza su ΛCDM è «un'indicazione al livello dei risultati pubblicati per w0wa, non una rivelazione» (sezione 4.0.5).
2. **Veri minimi per tutti i campioni di supernovae.** Ogni modello è stato minimizzato con ogni campione, da due punti di partenza per quelli diversi da Pantheon+. I valori della versione 1.6 per Union3, DES-Dovekie e DESY5, che non erano minimi, sono sostituiti. Il nuovo minimizzatore trova minimi più bassi anche con Pantheon+, per tutti i modelli. Un controllo incrociato fra i campioni ha trovato cinque minimi più alti del più basso noto; sono stati rifiniti, e la tabella dà entrambi i valori.
3. **Il rumore numerico, spiegato.** CLASS, alla precisione usata, restituisce gli spettri del fondo cosmico in due stati numerici, che una variazione di un parametro di una parte su un miliardo, o anche meno, scambia fra loro. Nel χ² di Planck ad alti multipoli la differenza fra i due stati arriva a 0,7–0,8. È l'origine del rumore di circa ±0,5 su ogni differenza già citato nelle versioni precedenti, e del fatto che alcuni minimi salvati non si riproducono rileggendo i file. I punti migliori sono ora salvati con 17 cifre.
4. **Correzione N-body propria.** La correzione dello spettro non lineare era presa in prestito dall'orologio emergente; ora è stata misurata per l'orologio stellare con otto nuove simulazioni accoppiate. Differisce dalla vecchia al più del 2%, e la riga di riferimento cambia di 0,1.
5. **Catene Monte Carlo.** Otto catene indipendenti per la riga di riferimento (circa 99 000 punti dopo il riscaldamento) danno intervalli preliminari. La convergenza fra le catene è R−1 ≤ 0,07, sopra la soglia di 0,02 della versione 1.4.
6. **Previsioni congelate.** Dalle catene sono state calcolate le previsioni dell'orologio stellare per DESI completo ed Euclid, con un criterio di decisione. Sono state depositate il 24 dicembre 2026, prima di quei dati (sezione 4.10; DOI [10.5281/zenodo.25617863](https://doi.org/10.5281/zenodo.25617863)).
7. **Correzione: crescita della densità e statistica E_G.** Le versioni 1.5–1.8 indicavano la separazione fra crescita della densità e crescita delle velocità, misurabile con la statistica E_G, come ciò che potrebbe distinguere il modello. Era sbagliato. La lente gravitazionale risponde all'eccesso di massa, cioè al prodotto fra densità media e contrasto, che la materia creata in modo uniforme non cambia. Calcolato sul campione delle catene, E_G del modello resta entro l'1–2% da quello di ΛCDM, molto sotto la precisione delle misure attuali (10–15%). La crescita lenta del contrasto di densità dipende in buona parte da come il contrasto è definito, rispetto a una densità media che cresce. Per lo stesso motivo σ8 e S8 del modello non si confrontano con i valori dei rilevamenti (sezione 4.0.2).
8. **Correzione: calibrazione del confronto rapido.** Nel confronto rapido (priori compressi di Planck) il vincolo sulla scala acustica l_A era applicato a 10 deviazioni standard (0,3%) dal valore misurato da Planck: la formula approssimata dell'orizzonte sonoro usata dal codice non era mai stata calibrata. Con la scala calibrata tutti i modelli con un'energia oscura che cala guadagnano fra 1,3 e 2,4 rispetto a ΛCDM, w0wa come il modello, e i confronti fra loro cambiano al più di 0,25: nessuna conclusione cambia. I numeri della sezione 4.0.4 sono ora quelli calibrati; quelli delle sezioni 4.1–4.9 restano i vecchi (`code/revisione_v18/calibrazione_19dic.md`). L'analisi finale non ne è toccata.

Il materiale di questa versione è stato rivisto da un secondo modello di intelligenza artificiale (Claude Fable 5.2, Anthropic). La revisione ha trovato i due stati numerici del punto 3, i minimi non più bassi del punto 2 e un difetto di memoria nel codice delle simulazioni; il suo rapporto è in `code/revisione_v19/`. Non è una verifica indipendente.

### Nota sulla versione 1.8 (correzioni)

Una seconda revisione dell'intero lavoro (18 dicembre 2026) ha trovato altri errori nel materiale pubblicato e ha fatto due controlli mai eseguiti prima. Questa versione corregge il testo; non contiene nuovi calcoli con l'analisi finale.

1. **Campioni di supernovae.** Le minimizzazioni con Union3, DES-Dovekie e DESY5 (versione 1.5, riprese nella tabella corretta della versione 1.6) non si sono mosse dal punto di partenza, il minimo di Pantheon+: i parametri al minimo sono uguali fino alla terza cifra per tutti i campioni (w0 = −0,861, wa = −0,553 o −0,554; α = 0,1139). Quelle righe quindi non sono minimi e sottostimano il guadagno di entrambi i modelli. Nel confronto rapido, dove la minimizzazione funziona, un modello tenuto fermo al minimo di Pantheon+ perde 2–4 in χ² con Union3 e DESY5 (fino a 1 in più per w0wa che per il modello) e 0,1–0,3 con DES-Dovekie. La causa probabile è il rumore numerico del calcolo (circa ±0,5 in χ²), che nasconde al minimizzatore pendenze di pochi punti. Le righe restano nelle tabelle, segnate come non minimizzate, finché non saranno ricalcolate.
2. **Da dove viene la differenza con la lente debole.** La versione 1.6 attribuiva la differenza fra il modello e w0wa ai parametri di disturbo della lente. Era sbagliato: i loro priori costano uguale ai tre modelli (circa 2,8 in χ²). La differenza viene dalla calibrazione assoluta di Planck: con la lente debole ΛCDM e il modello la spingono a 2,3–2,5 sigma dal valore nominale (χ² del priore 5,35 e 6,18), w0wa no (0,48). Il confronto con la lente debole dipende da questo solo parametro e va letto con cautela.
3. **Quali minimi.** La riga «con lente debole, Pantheon+» della versione 1.6 mescolava minimi di corse diverse. Con il minimo più basso di ciascun modello i valori sono −8,8 per w0wa e −6,8 per il modello, invece di −9,2 e −6,3: la differenza è dentro il rumore numerico, e ora sono riportati entrambi.
4. **L'orologio.** La nota che chiudeva il test con l'orologio fissato in anticipo (versione 1.7, solo nel repository) diceva che la preferenza per il modello dipende da un orologio «tarato sugli eventi tardivi». Era fuorviante. La storia osservata della formazione stellare, l'orologio originale dell'ipotesi, è un orologio tardivo senza alcun parametro tarato. L'orologio del raffreddamento atomico proposto per quel test conta la materia che entra negli aloni, non gli eventi che dissipano energia, ed era un cattivo sostituto. Nel confronto rapido, spostando il picco del ritmo degli eventi, l'accordo migliore cade fra redshift 1,4 e 2,2 secondo il campione di supernovae; il picco osservato della formazione stellare, a 1,9, perde al massimo 0,3 in χ² (sezione 4.0.4). L'orologio stellare, che dà al modello un solo parametro in più di ΛCDM e nessuna soglia, non è stato calcolato con l'analisi finale.
5. **La forma del pozzo.** Un pozzo che si diluisce come la materia (ogni unità di massa assorbe a ritmo fisso) non era mai stato provato. Nel confronto rapido si accorda con Pantheon+ come il pozzo di questo articolo (−7,55 contro −7,31) e con gli altri campioni peggio di 1–3, e l'espansione non si ferma mai. Il ricollasso è una conseguenza della forma scelta per il pozzo, non una previsione dell'ipotesi.

I numeri di questi controlli sono nella sezione 4.0.4, dove dalla versione 1.9 sono sostituiti da quelli calibrati (nota sulla versione 1.9, punto 8); script e tabelle sono in `code/revisione_v18/`. L'orologio stellare è stato poi calcolato con l'analisi finale nella versione 1.9.

### Nota sulla versione 1.6 (correzioni)

Una revisione critica del lavoro (dicembre 2026) ha trovato errori che cambiano le conclusioni delle versioni 1.3–1.5. Questa versione li corregge:

1. **Statistica.** I modelli erano confrontati con il solo χ² delle verosimiglianze, togliendo tutti i termini dei priori. Ma i priori gaussiani dei parametri di disturbo (calibrazioni di Planck, distribuzioni in redshift, allineamenti intrinseci e calibrazione della distorsione di KiDS e DES) sono informazioni esterne, uguali per tutti i modelli, e vanno inclusi; vanno tolte solo le costanti dei priori uniformi, che cambiano da modello a modello. Con questa correzione w0wa guadagna più del modello, e con la lente debole risulta avanti (per i campioni di supernovae diversi da Pantheon+ i valori non sono minimi: nota sulla versione 1.8).
2. **Parametri.** L'analisi finale usa l'orologio emergente della simulazione di 250 Mpc con soglia di densità 10, scelta fra sei soglie confrontandole con gli stessi dati. La soglia è quindi un parametro adattato: il modello ha due parametri in più di ΛCDM, come w0wa, non uno. Prima della forma finale sono state provate molte varianti (orologi, forme del pozzo, soglie); la significatività va letta come ottenuta a posteriori.
3. **Il pozzo.** Nel codice il pozzo è una densità comovente costante moltiplicata per la frazione di materia collassata: non si diluisce con l'espansione, e l'assorbimento per unità di massa cresce come a³. La descrizione «proporzionale alla massa che assorbe» era inesatta. Il ricollasso futuro dipende da questa scelta: con un pozzo che si diluisce come la materia, alla stessa intensità di oggi, il ricollasso non avviene.
4. **L'orologio emergente** viene da una simulazione ΛCDM senza scambio, tenuta fissa in tutte le catene: non è la storia di formazione delle strutture del modello stesso.
5. **Lente debole.** L'affermazione che la lente sia neutra per il modello e penalizzi w0wa cade con la correzione 1. La parte non lineare è stata cambiata tre volte durante il lavoro, e l'accordo fra semi e fra scatole delle simulazioni è peggiore di quanto scritto (0,002 nella scatola grande, fino a 0,009 in quella piccola; 1–1,5% fra le scatole).
6. **Affermazioni ridimensionate.** Il ricalcolo delle previsioni con l'analisi finale misura la stabilità del calcolo, non è una conferma; la «linea» nel piano (w0, wa) è stata ricavata con l'orologio stellare delle analisi preliminari, ed è in realtà una banda.
7. **Letteratura e riproducibilità.** Il modello appartiene alla famiglia del vuoto interagente geodetico (Wands, De-Santiago e Wang 2012; Borges e Wands 2017): la separazione fra crescita della densità e delle velocità vi è già nota. Sono stati aggiunti i riferimenti a questi lavori e agli strumenti e dati usati, e i file dei minimi sono ora nel repository.

I numeri corretti sono nella tabella della sezione 4.0.3; il calcolo è in `code/lensing_ufficiale/confronto_con_priori.py`.

## 1. Introduzione

L'ipotesi di partenza è che lo spaziotempo non sia un contenitore dato ma il prodotto degli eventi fisici: ogni evento che dissipa energia crea spazio, e le masse lo riassorbono. In questa lettura l'energia oscura non è una sostanza: è il conto dello spazio creato e non ancora riassorbito.

L'ipotesi nasce in forma qualitativa dall'immagine dell'universo come grafo causale, in cui i nodi sono eventi e gli archi relazioni di causa ed effetto (Bombelli, Lee, Meyer e Sorkin, 1987). Questo lavoro la traduce in un modello cosmologico minimo, confrontabile con i dati, all'interno della relatività generale.

Il contesto osservativo è favorevole a modelli di questo tipo. Nel 2025 la collaborazione DESI ha riportato una preferenza per un'energia oscura che varia nel tempo, fra 2,8 e 4,2 sigma secondo il campione di supernovae usato, descritta con la parametrizzazione w0wa. La forma preferita dai dati è un'energia oscura che prima cresce e poi cala. Un modello con una sorgente che si esaurisce e un assorbimento che continua produce proprio questa forma.

Gli obiettivi iniziali erano tre: spiegare l'accelerazione dell'espansione, spiegare la tensione di Hubble con un'espansione localmente non uniforme, e ottenere un universo che ricollassa. Il primo trova riscontro, con le condizioni discusse nel testo; il secondo no; il terzo si ottiene solo con una forma del pozzo, che i dati di riferimento non preferiscono a una forma senza ricollasso (sezione 4.0.4).

## 2. Il modello

Il modello è un vuoto che scambia energia con la materia, in un universo piatto descritto dalla relatività generale. Lo spazio creato ha densità di energia ρx e si comporta come energia del vuoto; la materia ha densità ρm. Lo scambio Q conserva l'energia totale:

```latex
\dot\rho_x = Q, \qquad \dot\rho_m + 3H\rho_m = -Q, \qquad H^2 = \frac{8\pi G}{3}\,(\rho_m+\rho_r+\rho_x)
```

Lo scambio è la differenza fra una sorgente, proporzionale al ritmo degli eventi, e un pozzo, proporzionale alla massa che assorbe:

```latex
Q = \alpha\,\psi(z)\,(1+z)^3 \;-\; \gamma\,M(z), \qquad M(z)=\int \psi\,dt
```

Qui ψ è il ritmo degli eventi per volume comovente, α lo spazio creato per evento e γ l'intensità del pozzo. Nell'implementazione il pozzo è una densità comovente costante moltiplicata per la frazione di materia collassata: non si diluisce con l'espansione, quindi l'assorbimento per unità di massa cresce come a³ (nota sulla versione 1.6). All'inizio ρx è zero: tutta l'energia oscura è creata dagli eventi. I parametri liberi dell'energia oscura sono due (α e γ), contro uno di ΛCDM e tre di w0wa: con l'orologio stellare, che non ha parametri, il modello ha un parametro in più di ΛCDM. Con l'orologio emergente si aggiunge la soglia di collasso, scelta sui dati, per un totale di due parametri in più di ΛCDM, come w0wa. La normalizzazione dell'orologio è assorbita da α e γ, quindi i loro valori non si confrontano fra un orologio e l'altro.

**Due orologi degli eventi.** Il ritmo ψ è stato preso in due modi indipendenti.

| Orologio | Che cosa conta come evento | Da dove viene |
| --- | --- | --- |
| Stellare | La formazione delle stelle | Storia osservata (Madau e Dickinson 2014) |
| Emergente | La materia che entra per la prima volta in una regione collassata | Simulazioni a N corpi di questo lavoro e teoria di Press e Schechter |

Con l'orologio emergente la sorgente è proporzionale alla materia che collassa nell'unità di tempo e il pozzo alla frazione di materia già collassata.

**Varianti provate.** Una sorgente non diluita dall'espansione è esclusa dai dati. Per il pozzo sono state provate tre forme (proporzionale allo spazio creato, costante, proporzionale alla massa accumulata): danno accordi equivalenti con i dati di oggi ma destini diversi. La forma proporzionale allo spazio creato dà espansione eterna; le altre due portano al collasso.

**Perturbazioni.** Lo scambio è trattato come diffuso: la materia perde o riceve energia in modo uniforme, senza scambio di quantità di moto nel proprio sistema di riferimento. La crescita delle strutture segue l'equazione corrispondente; nello spettro del fondo cosmico il modello entra come fluido efficace, con una correzione all'ampiezza della lente gravitazionale calcolata dalle equazioni di crescita (circa 0,98).

## 3. Dati e metodo

Il modello è confrontato con tre famiglie di dati: supernovae, oscillazioni acustiche dei barioni e fondo cosmico a microonde.

| Dati | Dettaglio |
| --- | --- |
| Supernovae Pantheon+ | 1590 curve di luce di supernovae con la selezione ufficiale (redshift sopra 0,01), matrice di covarianza completa |
| Supernovae Union3 e DES-Dovekie | Campioni alternativi, usati come controllo |
| DESI DR2 | 13 misure di oscillazioni acustiche dei barioni |
| Planck 2018 | Spettro completo TT, TE, EE (verosimiglianza plik-lite) con vincolo sulla profondità ottica; in alternativa i vincoli compressi sulle distanze per i confronti rapidi |
| Crescita delle strutture | 7 misure di fσ8 (6dFGS, SDSS MGS, BOSS DR12, eBOSS DR16), dalla compilazione di Alam e altri 2021, usate come controllo |

**Due livelli di confronto.** Il confronto rapido usa i vincoli compressi di Planck e richiede secondi; serve a esplorare le varianti. Il confronto completo calcola lo spettro del fondo cosmico con CAMB e usa l'orizzonte sonoro calcolato da CAMB; è quello a cui si riferiscono i risultati principali.

**Statistica.** Per ogni modello si cerca il minimo del χ² e lo si confronta con quello di ΛCDM sugli stessi dati. La differenza è tradotta in sigma nominali per il numero di parametri in più. I modelli non sono annidati in modo esatto, quindi i sigma sono indicativi. Per il modello con orologio stellare è stata fatta anche una catena di Markov completa (32 catene per 3000 passi) per ricavare le incertezze sul futuro.

**Simulazioni.** L'orologio emergente viene da simulazioni a N corpi con metodo a griglia: 512³ particelle, scatole da 125 a 1000 Mpc, su una scheda grafica. Senza eventi, la crescita delle strutture a grande scala riproduce la teoria lineare entro il 2%.

**Analisi finale.** I risultati della sezione 4.0 vengono da un'analisi più completa, condotta dopo le prime versioni dell'articolo. Lo scambio di energia è stato inserito nel codice di Boltzmann CLASS (v3.4.3, modifica pubblicata con il codice), che calcola esattamente fondo cosmico, lente e distanze, con la parte non lineare data da HMcode. Il campionamento usa cobaya con le verosimiglianze complete: Planck 2018 a bassi multipoli (TT ed EE), Planck NPIPE CamSpec ad alti multipoli (TT, TE, EE), lente del fondo cosmico di ACT DR6 con Planck, DESI DR2 e Pantheon+. Gli stessi dati e lo stesso codice sono usati per ΛCDM, per w0wa e per il modello. Per ogni modello quattro catene Monte Carlo sono state portate a una convergenza R−1 ≈ 0,015, e il miglior accordo è stato cercato con un minimizzatore partito dalle catene. I modelli erano confrontati con la somma dei χ² delle verosimiglianze, senza i termini dei priori. Questo è corretto per le costanti dei priori uniformi, che cambiano da modello a modello, ma non per i priori gaussiani dei parametri di disturbo, uguali per tutti: il confronto corretto, che li include, è nella sezione 4.0.3.

**Lente debole delle galassie.** Nella versione 1.3 l'analisi finale include anche la distorsione delle immagini delle galassie (cosmic shear) di due rilevamenti, con i loro dati, covarianze e parametri di disturbo ufficiali, riscritti come moduli di cobaya:

| Dati | Dettaglio |
| --- | --- |
| KiDS-Legacy | Statistiche COSEBIs E_n (n = 1–6), 6 bande di redshift, angoli 2–300′, 126 punti; allineamenti intrinseci dipendenti dalla massa delle galassie e spostamenti correlati delle distribuzioni in redshift, con i priori ufficiali |
| DES Y6 | Funzioni di correlazione ξ±, 4 bande, i tagli di scala ufficiali dell'analisi con allineamenti NLA (267 punti); modi di incertezza delle distribuzioni in redshift e calibrazione moltiplicativa della distorsione, con il prior congiunto ufficiale; proiezione a cielo pieno |

Gli effetti dei barioni sono descritti con HMcode 2020 con la temperatura di riscaldamento libera. Il kernel della lente usa la densità di materia calcolata da CLASS, perché nel modello la materia non si conserva. I moduli sono stati validati contro le catene ufficiali: per KiDS-Legacy il χ² nel punto di riferimento è 127,2 contro 127,3 del codice ufficiale, per DES Y6 i χ² in punti della catena ufficiale coincidono entro 0,05–0,8.

**Correzioni a HMcode per il modello.** Inserendo il modello in HMcode (dentro CLASS) sono emersi due errori della versione precedente: HMcode non vedeva la densità del vuoto del modello, e assumeva quindi un universo di sola materia nella sua storia di crescita, e la frazione dei barioni usava la materia oscura iniziale invece di quella attuale, che nel modello è cambiata. Nelle versioni 1.0–1.2 questi errori toccavano solo il confronto approssimato con la lente debole; i risultati principali non usano la parte non lineare se non nella lente del fondo cosmico, dove il suo peso è piccolo. Entrambi sono corretti nella modifica pubblicata con il codice; la crescita viene ora presa dallo spettro lineare di CLASS.

**Simulazioni accoppiate per la parte non lineare.** HMcode è tarato su ΛCDM. Per verificarlo sul modello sono state fatte simulazioni a N corpi accoppiate, ΛCDM e modello con le stesse condizioni iniziali, ciascuna nel proprio miglior accordo: 512³ particelle, griglia 640³, scatole da 1000 e 250 Mpc, due semi per scatola, partenza a z = 49. Lo scambio di energia è riprodotto aggiungendo particelle di massa positiva o negativa distribuite in modo uniforme, con la velocità media locale. Si misura il rapporto R fra la crescita non lineare del modello e quella di ΛCDM, a parità di spettro lineare; in R gran parte degli errori di risoluzione si cancella. Il risultato corregge lo spettro non lineare del modello nella verosimiglianza della lente (sezione 4.0.1).

## 4. Risultati

### 4.0 Risultati finali (analisi completa, dicembre 2026)

**Il risultato di riferimento della versione 1.9 è nella sezione 4.0.5**: orologio stellare e nuovi minimi per tutti i modelli. Questa sezione e le tre seguenti riportano l'analisi con l'orologio emergente delle versioni 1.2–1.8; i loro minimi sono superati da quelli della sezione 4.0.5.

Con CLASS modificato e le verosimiglianze complete (sezione 3, Analisi finale) il modello migliora l'accordo con i dati quanto w0wa. L'orologio usato è quello emergente della simulazione di 250 Mpc con soglia 10, scelta sui dati: contando la soglia, il modello ha due parametri in più di ΛCDM, come w0wa. La tabella riporta il solo χ² delle verosimiglianze; il confronto corretto, con i priori dei parametri di disturbo, è nella sezione 4.0.3.

| Dati | w0wa − ΛCDM | Modello − ΛCDM |
| --- | --- | --- |
| Planck bassi multipoli, TT | +0,6 | +1,7 |
| Planck bassi multipoli, EE | −0,9 | −0,2 |
| Planck NPIPE CamSpec, TT TE EE | −2,4 | −2,5 |
| Lente ACT DR6 + Planck | −0,5 | −0,1 |
| DESI DR2 | −2,2 | −4,2 |
| Pantheon+ | −2,4 | −2,6 |
| **Totale Δχ²** | **−7,7** (2 parametri in più) | **−8,0** (1 parametro in più) |
| Significatività nominale | 2,3 sigma | 2,8 sigma |

Il miglioramento viene soprattutto dalle distanze di DESI e dalle supernovae, con un contributo del fondo cosmico ad alti multipoli. Rispetto a w0wa il modello si accorda meglio con DESI e un po' peggio con Planck a bassi multipoli. La differenza fra i due, 0,3, è dentro il rumore numerico del calcolo (circa ±0,5 su χ²).

I parametri dello scambio valgono α = 0,113 ± 0,004 e γ = 1,4 ± 0,4. Per il resto: H0 = 67,7 ± 0,6 km/s/Mpc (ΛCDM 68,1 ± 0,3; w0wa 67,5 ± 0,6), Ωm oggi = 0,38 ± 0,03 (ΛCDM 0,303 ± 0,004), σ8 = 0,67 ± 0,05 e S8 = 0,75 ± 0,02 (ΛCDM 0,810 e 0,814). Per w0wa si ottiene w0 = −0,84 ± 0,05 e wa = −0,59 ± 0,20, come DESI. L'Ωm alto e il σ8 basso sono la stessa cosa vista da due lati: la materia restituita dal pozzo è diffusa, aumenta la densità media e diluisce i contrasti. Le misure di lente debole, che si ricavano assumendo ΛCDM, vanno confrontate con il modello in modo equivalente (sezione 4.11).

Le sezioni 4.1–4.9 riportano le analisi preliminari, più rapide e approssimate (Planck compresso o plik-lite, codice di fondo semplificato). Restano utili per confrontare varianti e campioni di supernovae, ma i numeri di riferimento sono quelli dell'analisi finale. I numeri del confronto rapido in quelle sezioni sono stati calcolati prima della calibrazione della scala acustica (nota sulla versione 1.9, punto 8): con la calibrazione i modelli con un'energia oscura che cala guadagnano 1,3–2,4 in più rispetto a ΛCDM, e i confronti fra loro cambiano al più di 0,25.

### 4.0.1 Con la lente debole delle galassie (versione 1.3)

Aggiungendo KiDS-Legacy e DES Y6 (sezione 3), tutti i modelli sono stati riminimizzati tre volte, ogni volta ripartendo dal minimo precedente, finché il χ² si è stabilizzato.

| Dati | w0wa − ΛCDM | Modello − ΛCDM |
| --- | --- | --- |
| Planck bassi multipoli, TT | −0,2 | +1,1 |
| Planck bassi multipoli, EE | −0,4 | −1,1 |
| Planck NPIPE CamSpec, TT TE EE | +0,2 | −1,2 |
| Lente ACT DR6 + Planck | −0,4 | −0,3 |
| DESI DR2 | −2,4 | −3,7 |
| Pantheon+ | −2,5 | −2,7 |
| KiDS-Legacy | +0,4 | −1,1 |
| DES Y6 | +1,2 | +1,0 |
| **Totale Δχ²** | **−4,2** (2 parametri in più) | **−7,9** (1 parametro in più; −7,7 ripartendo dalle catene) |
| Significatività nominale | 1,5 sigma | 2,8 sigma |

La colonna del modello usa lo spettro non lineare corretto con le simulazioni. Nel solo χ² delle verosimiglianze la lente debole sembra neutra per il modello (−0,1) e penalizzante per w0wa (+1,5); includendo i priori gaussiani, soprattutto quello sulla calibrazione assoluta di Planck, il quadro si rovescia, e w0wa risulta avanti (sezione 4.0.3). Nel miglior accordo H0 = 67,4 km/s/Mpc, Ωm = 0,395, σ8 = 0,647, S8 = 0,743, α = 0,114 e γ = 1,53; il riscaldamento dei barioni va al bordo inferiore dell'intervallo ammesso (log T = 7,3–7,35, effetto dei barioni debole), come per ΛCDM.

**Effetto della parte non lineare.**

| Spettro non lineare del modello | Δχ² totale | di cui lente debole |
| --- | --- | --- |
| HMcode con crescita costante del vuoto (approssimazione superata) | −2,5 | +5,0 |
| HMcode con la crescita vera del modello | −7,2 | +0,5 |
| Corretto con le simulazioni, correzione tenuta oltre k ≈ 3/Mpc | −7,7 | +0,3 |
| Corretto con le simulazioni, correzione riportata a 1 oltre k = 2–4/Mpc | −7,9 | −0,1 |

Le simulazioni mostrano che a redshift 0,5 e oltre la crescita non lineare del modello è quella di ΛCDM entro l'1–3%, e HMcode con la crescita vera la riproduce entro il 2–4% fino a k ≈ 1/Mpc. Vicino a oggi, invece, HMcode sbaglia: a z = 0 e k ≈ 0,5/Mpc il rapporto simulato è 0,98, HMcode con la crescita vera dà 0,84 e la versione con crescita costante 0,79. La penalità di +5 della versione approssimata era quindi un difetto di HMcode, non dei dati. Semi diversi danno R uguale entro 0,002 nella scatola grande e entro 0,009 in quella piccola, e le due scatole differiscono dell'1–1,5% dove si sovrappongono; le simulazioni sono affidabili fino a k ≈ 2/Mpc, e la differenza fra le due ultime righe (0,2) misura l'incertezza dovuta alle scale più piccole.

**Confronto con la letteratura.** Anche nelle analisi delle collaborazioni la lente debole non rafforza w0wa: per KiDS-Legacy w0wa non migliora significativamente su ΛCDM con la sola lente (distorsione delle galassie più lente del fondo cosmico), e combinando tutte le sonde la tensione è di 2,6 sigma (Reischke e altri 2025, [arXiv:2512.11041](https://arxiv.org/abs/2512.11041)); con tutte le sonde DES più DESI e il fondo cosmico la preferenza per w0wa è di 3,0 sigma, con w0 = −0,82 ± 0,05 e wa = −0,63 (+0,21, −0,18) (DES Collaboration 2026, [arXiv:2605.27221](https://arxiv.org/abs/2605.27221)), vicino al punto previsto dal modello (sezione 4.10). Quelle analisi usano dati e combinazioni diversi dai nostri, quindi i numeri non sono direttamente confrontabili.

**Catene complete (versione 1.4).** Per ΛCDM e il modello sono state fatte catene Monte Carlo complete con la lente, con tutti i 43–44 parametri liberi: 4 catene per modello, circa 135 000 punti accettati ciascuno. Escluso il primo 30%, la convergenza di Gelman–Rubin di ogni parametro cosmologico è R−1 < 0,02 (quasi tutti sotto 0,005); il criterio globale di cobaya, che combina tutti i parametri, resta a 0,05 per ΛCDM e 0,12 per il modello, frenato da alcuni parametri di disturbo (calibrazioni di Planck e di DES). Intervalli al 68%:

| Parametro | Modello | ΛCDM |
| --- | --- | --- |
| H0 (km/s/Mpc) | 67,7 ± 0,6 | 68,15 ± 0,24 |
| Ωm | 0,382 ± 0,030 | — |
| σ8 | 0,666 ± 0,040 | 0,810 ± 0,004 |
| S8 | 0,749 ± 0,017 | — |
| α | 0,1131 ± 0,0035 | — |
| γ | 1,39 ± 0,37 | — |
| n_s | 0,9646 ± 0,0033 | 0,9690 ± 0,0032 |

La differenza dei χ² medi delle catene è −7,6, e i minimizzatori ripartiti dai punti migliori delle catene danno −7,7 (12822,1 contro 12829,8): le tre stime (−7,9, −7,7, −7,6) coincidono entro il rumore numerico, e come riferimento si usa la più prudente fra quelle ai minimi, −7,7. La sorgente α è misurata al 3%; il pozzo γ molto meno (27%): i dati richiedono un pozzo, ma non ne fissano bene l'intensità. Questo va letto dentro il modello: se il modello è giusto, i dati richiedono γ ≈ 1,4 ± 0,4; il segnale di fondo, un'energia oscura che sembra cambiare nel tempo, ammette anche altre interpretazioni, come w0wa.

**Limiti.** La correzione delle simulazioni è misurata nella sola cosmologia del miglior accordo (che si sposta pochissimo) ed è applicata come fattore moltiplicativo anche agli effetti dei barioni; le simulazioni sono a griglia, senza barioni. Per ΛCDM e w0wa resta HMcode, tarato su ΛCDM. Per w0wa con la lente ci sono solo minimi del χ².

### 4.0.2 Altri campioni di supernovae e crescita delle strutture (versione 1.5)

**Avvertenza (versione 1.8).** Le minimizzazioni di questa sezione con Union3, DES-Dovekie e DESY5 non si sono mosse dal minimo di Pantheon+: i valori della tabella non sono minimi e sottostimano il guadagno di entrambi i modelli (nota sulla versione 1.8).

**Campioni di supernovae.** L'analisi finale con la lente è stata rifatta sostituendo Pantheon+ con Union3, con DES-Dovekie (DES-SN5YR ricalibrato, [arXiv:2511.07517](https://arxiv.org/abs/2511.07517)) e, per confronto, con DES-SN5YR nella calibrazione originale (DESY5), poi sostituita da Dovekie. Per ogni campione i tre modelli sono stati riminimizzati con tutti gli altri dati.

| Supernovae | w0wa − ΛCDM (2 parametri) | Modello − ΛCDM (1 parametro) |
| --- | --- | --- |
| Pantheon+ (riferimento) | −4,2 (1,5 sigma) | −7,7 (2,8 sigma) |
| Union3 | −6,2 (2,0 sigma) | −10,2 (3,2 sigma) |
| DES-Dovekie | −7,2 (2,2 sigma) | −9,9 (3,1 sigma) |
| DESY5, calibrazione originale (superata) | −10,6 (2,8 sigma) | −14,8 (3,8 sigma) |

Con i tre campioni attuali la significatività del modello va da 2,8 a 3,2 sigma; il valore di 3,8 sigma si ottiene solo con la calibrazione originale di DES-SN5YR, superata dalla ricalibrazione, ed è riportato solo per confronto. Nel solo χ² delle verosimiglianze il modello fa meglio di w0wa di 2,7–4,2 in tutti i casi; includendo i priori dei parametri di disturbo e contando la soglia dell'orologio il confronto si rovescia (sezione 4.0.3). I campioni hanno molte supernovae in comune, soprattutto a basso redshift: non sono indipendenti e non vanno combinati. Il riferimento resta Pantheon+, il più prudente.

**Crescita delle strutture.** Le misure di fσ8 di DESI DR1 (analisi a forma completa ShapeFit, 6 intervalli di redshift fra 0,3 e 1,5; [arXiv:2411.12021](https://arxiv.org/abs/2411.12021)) sono state confrontate con i tre modelli, con i soli errori diagonali.

| Modello | χ² (6 punti) |
| --- | --- |
| ΛCDM | 4,77 |
| w0wa | 4,54 |
| Modello | 4,79 |

I tre modelli sono indistinguibili. Nel modello, però, crescita della densità e crescita delle velocità si separano: la materia creata uniformemente diluisce i contrasti, e a z ≈ 0,3 la densità cresce con f = 0,25 contro 0,67 di ΛCDM (σ8 scende leggermente da z = 0,3 a oggi); la materia aggiunta segue però il flusso, e le velocità, che sono ciò che le distorsioni misurano, crescono come in ΛCDM. Senza questo termine il modello avrebbe χ² = 25. Il risultato dipende dall'ipotesi, la stessa delle simulazioni, che lo scambio sia uniforme e che la materia creata segua il flusso locale.

**Correzione (versione 1.9).** Le versioni 1.5–1.8 aggiungevano che un confronto fra crescita della densità (lente gravitazionale) e crescita delle velocità, per esempio con la statistica E_G, potrebbe distinguere il modello. Non è così. La lente risponde all'eccesso di massa, il prodotto fra densità media e contrasto, che la materia creata in modo uniforme non cambia (sezione 4.7). Nel modello E_G resta entro l'1–2% da ΛCDM (sezione 4.10), molto sotto la precisione delle misure attuali. La crescita lenta del contrasto dipende in buona parte da come il contrasto è definito, rispetto a una densità media che cresce. Il calcolo è in `code/lensing_ufficiale/fsigma8.py`.

### 4.0.3 Confronto corretto, con i priori dei parametri di disturbo (versione 1.6)

Le tabelle delle sezioni 4.0–4.0.2 riportano il solo χ² delle verosimiglianze. Il confronto corretto include i priori gaussiani dei parametri di disturbo, uguali per tutti i modelli, e toglie solo le costanti dei priori uniformi (nota sulla versione 1.6). Valori ai minimi, Δ rispetto a ΛCDM:

| Dati | w0wa (2 parametri) | Modello (2 parametri, contando la soglia) |
| --- | --- | --- |
| Senza lente debole, Pantheon+ | −8,8 (2,5 sigma) | −8,8 (2,5 sigma) |
| Con lente debole, Pantheon+ (come nella versione 1.6) | −9,2 (2,6 sigma) | −6,3 (2,0 sigma) |
| Con lente debole, Pantheon+ (minimo più basso di ciascun modello) | −8,8 (2,5 sigma) | −6,8 (2,1 sigma) |
| Con lente debole, Union3 (non minimizzato) | −10,8 (2,8 sigma) | −9,5 (2,6 sigma) |
| Con lente debole, DES-Dovekie (non minimizzato) | −11,7 (3,0 sigma) | −9,0 (2,5 sigma) |
| Con lente debole, DESY5 (calibrazione superata; non minimizzato) | −15,3 (3,5 sigma) | −14,2 (3,3 sigma) |

Il modello e w0wa sono equivalenti senza la lente debole; con la lente e Pantheon+ w0wa è avanti di 2,0–2,9 in χ². Le righe di Union3, DES-Dovekie e DESY5 non sono minimi: i minimizzatori non si sono mossi dal minimo di Pantheon+, e lì entrambi i modelli sono sottostimati, secondo la stima di 2–4 per Union3 e DESY5 e di 0,1–0,3 per DES-Dovekie (nota sulla versione 1.8). La differenza con la lente debole non viene dai parametri di disturbo della lente, come diceva la versione 1.6: i loro priori costano 2,75, 2,78 e 2,80 a ΛCDM, w0wa e modello. Viene dalla calibrazione assoluta di Planck, che ΛCDM e il modello spingono a 1,0058 e 1,0062 (χ² del priore 5,35 e 6,18, a 2,3–2,5 sigma dal valore nominale), mentre w0wa la lascia a 1,0017 (0,48). Il confronto con la lente debole dipende quindi da un solo parametro di calibrazione. Il rumore numerico dei minimi è di circa ±0,5–1.

**Superata (versione 1.9).** Il minimizzatore della sezione 4.0.5 trova minimi più bassi per tutti i modelli: con la lente e Pantheon+ w0wa migliora ΛCDM di 10,44 invece di 8,8 e l'orologio emergente di 8,16 invece di 6,8, e per gli altri campioni ci sono ora veri minimi. Le righe di questa tabella restano come documentazione. Con l'orologio stellare, che non ha soglia, il modello ha un parametro in meno e raggiunge 3,4–3,5 sigma nominali (sezione 4.0.5).

### 4.0.4 Controlli della seconda revisione (versione 1.8)

Questi controlli usano il confronto rapido (priori compressi di Planck, DESI DR2 e supernovae, orologio stellare; senza lente debole e senza spettri completi del fondo cosmico): sono indicazioni, non sostituiscono l'analisi finale. Dalla versione 1.9 i valori sono quelli con la scala acustica calibrata (nota sulla versione 1.9, punto 8). Δχ² rispetto a ΛCDM:

| Variante | Pantheon+ | Union3 | DES-Dovekie | DESY5 |
| --- | --- | --- | --- | --- |
| w0wa (2 parametri in più) | −7,86 | −14,17 | −11,15 | −18,42 |
| Pozzo sulla massa accumulata, non diluito (questo articolo) | −8,82 | −13,96 | −11,55 | −18,64 |
| Pozzo diluito come la materia (assorbimento fisso per unità di massa) | −9,11 | −10,90 | −10,44 | −16,03 |
| Sola sorgente, senza pozzo | +9,73 | +7,53 | +12,80 | +16,14 |

**Pozzo.** Con il pozzo diluito come la materia l'accordo è lo stesso con Pantheon+ e peggiore di 1–3 con gli altri campioni, e l'espansione non si ferma mai (nessuna inversione entro 250 miliardi di anni). Con il pozzo di questo articolo l'espansione si ferma fra circa 29 miliardi di anni e il collasso arriva fra circa 47 (30 e 48 prima della calibrazione). Con il campione di riferimento i dati non scelgono fra le due forme: il ricollasso non è una previsione dell'ipotesi. La sola sorgente è peggiore di ΛCDM di 7,5–16, come già trovato (sezione 4.2).

**Picco dell'orologio.** Stesso modello, spostando il redshift a cui il ritmo degli eventi è massimo:

| Redshift del picco | Pantheon+ | Union3 | DES-Dovekie |
| --- | --- | --- | --- |
| 0,58 | +7,85 | −6,78 | +0,40 |
| 0,97 | −1,81 | −12,24 | −6,91 |
| 1,37 | −6,74 | −14,20 | −10,42 |
| 1,86 (formazione stellare osservata) | −8,82 | −13,96 | −11,55 |
| 2,16 | −9,03 | −13,27 | −11,42 |
| 2,56 | −8,79 | −12,16 | −10,88 |
| 3,15 | −7,99 | −10,54 | −9,81 |
| 5,42 | −5,22 | −6,54 | −6,65 |
| 12,00 | −2,78 | −3,54 | −4,02 |

L'accordo migliore cade fra 1,4 e 2,2 secondo il campione; il picco osservato della formazione stellare perde al massimo 0,25 rispetto al migliore, in tutti e tre. Gli orologi precoci danno meno: con il picco a redshift 5,4 il guadagno è fra −5,2 e −6,7, vicino al valore di circa −4 stimato per l'orologio del raffreddamento atomico del test chiuso nella versione 1.7 (stima fatta senza calibrazione). Un picco sotto redshift 1 peggiora l'accordo. Con l'orologio osservato non c'è una soglia da tarare.

**Un minimizzatore che non si muove.** Tenendo ogni modello fermo al suo minimo di Pantheon+ e cambiando il campione di supernovae, w0wa perde 3,96 (Union3), 0,32 (DES-Dovekie) e 2,62 (DESY5) rispetto al suo vero minimo, il modello 2,85, 0,11 e 2,09. È la stima, citata nella nota sulla versione 1.8, di quanto le righe della sezione 4.0.3 per quei campioni sottostimino i due modelli. Nell'analisi finale della versione 1.9 i veri minimi sono stati calcolati (sezione 4.0.5).

Gli script (`quick.py`, `quick_clock.py`, `quick_calibrato.py`) e le tabelle complete, calibrate e non, sono in `code/revisione_v18/`.

### 4.0.5 L'orologio stellare nell'analisi finale (versione 1.9)

Il calcolo segue un protocollo scritto il 19 dicembre 2026, prima di ogni corsa (`code/lensing_ufficiale/protocollo_stellare.md`). L'orologio è la storia della formazione stellare di Madau e Dickinson (2014), letta da una tabella fissata in anticipo e senza alcun parametro libero: il modello ha un solo parametro in più di ΛCDM. Dati, codice e trattamento della parte non lineare sono quelli dell'analisi finale. Tutti i modelli sono minimizzati con lo stesso minimizzatore (`cerca_minimo.py`), con ogni campione di supernovae, da due punti di partenza per i campioni diversi da Pantheon+. La statistica è quella della sezione 4.0.3. Il protocollo fissa la riga di riferimento (lente debole, Pantheon+, orologio stellare con la correzione N-body) e le regole di lettura:

- «alla pari con w0wa» se la differenza con w0wa sulla riga di riferimento è entro 2;
- sopra 3 sigma su ΛCDM, «un'indicazione al livello dei risultati pubblicati per w0wa, non una rivelazione»;
- in nessun caso una conferma dell'ipotesi.

Il test non è cieco: il confronto rapido con lo stesso orologio era già noto (sezione 4.0.4).

Le 33 ricerche sono state fatte il 21 dicembre 2026 e rifinite il 22 e 23 dicembre (vedi sotto). La tabella dà il Δ rispetto a ΛCDM (χ² più priori gaussiani dei parametri di disturbo) al più basso fra i punti di partenza. Fra parentesi i sigma nominali per i parametri in più: 2 per w0wa, 2 per l'orologio emergente (contando la soglia), 1 per l'orologio stellare.

| Dati | w0wa | Orologio emergente | Orologio stellare | Orologio stellare, solo HMcode | Orologio stellare, correzione N-body propria |
| --- | --- | --- | --- | --- | --- |
| Senza lente debole, Pantheon+ | −9,73 (2,7) | −9,10 (2,6) | −8,63 (2,9) | | |
| **Con lente debole, Pantheon+ (riferimento)** | −10,44 (2,8) | −8,16 (2,4) | **−12,22 (3,5)** | −11,21 (3,3) | −12,34 (3,5) |
| Con lente debole, Union3 | −16,38 (3,6) | −11,01 (2,9) | −15,84 (4,0) | | −15,77 (4,0) |
| Con lente debole, DES-Dovekie | −13,25 (3,2) | −10,07 (2,7) | −14,40 (3,8) | | −14,76 (3,8) |
| Con lente debole, DESY5 (calibrazione superata) | −20,07 (4,1) | −15,58 (3,5) | −20,53 (4,5) | | −21,04 (4,6) |

Ogni Δ ha un'incertezza numerica di circa ±0,5 (vedi sotto): le due cifre decimali non sono significative. La tabella completa, con tutte le ricerche e i loro parametri, è in `code/lensing_ufficiale/risultati_stellare/risultati_stellare.md`.

**Lettura secondo il protocollo.** Sulla riga di riferimento l'orologio stellare supera w0wa di 1,8: è sotto la soglia di 2, quindi il modello è alla pari con w0wa, con un parametro in meno. Non è «meglio di w0wa». Sulle altre righe con la lente la differenza va da −1,2 a +0,5. La preferenza su ΛCDM è di 3,5 sigma nominali: un'indicazione, non una rivelazione. L'orologio stellare non fa peggio di quello emergente: la soglia aggiustata dell'orologio emergente non aveva comprato un accordo migliore.

**Minimi più bassi noti.** Le corse con campioni di supernovae diversi differiscono solo nella verosimiglianza delle supernovae, che dipende soltanto dalla storia dell'espansione. Si può quindi valutare il posterior di ogni modello, per ogni campione, in tutti i punti trovati per quel modello con qualunque campione. Questo controllo incrociato (`code/revisione_v19/controllo_incrociato.py`) ha trovato cinque minimi salvati più alti del più basso noto, di 0,14–0,88 in χ². Da quei punti sono partite cinque nuove ricerche (22 dicembre), già incluse nella tabella. Dopo di esse restano differenze fino a 0,43, quasi tutte per ΛCDM. Con il valore più basso noto per ogni modello, ΛCDM compresa, la riga di riferimento diventa:

| Riga di riferimento | w0wa | Orologio emergente | Orologio stellare |
| --- | --- | --- | --- |
| Minimi delle ricerche | −10,44 (2,8) | −8,16 (2,4) | −12,22 (3,5) |
| Più basso noto per ogni modello | −10,00 (2,7) | −7,73 (2,3) | −11,79 (3,4) |
| ΔAIC, minimi delle ricerche (più basso noto) | −6,4 (−6,0) | −4,2 (−3,7) | −10,2 (−9,8) |

La differenza fra le prime due righe dà una misura dell'incertezza dei minimi; la lettura non cambia. Il criterio di Akaike (ΔAIC = Δ più 2 per ogni parametro in più) non richiede che i modelli siano annidati, e dà lo stesso ordine. Per scendere sotto 3 sigma servirebbe un minimo di ΛCDM più basso di circa 2,8 in χ²: molto più di quanto visto.

**Il rumore numerico.** CLASS, alla precisione usata, restituisce gli spettri del fondo cosmico in due stati numerici. Lo stesso punto dà sempre lo stesso spettro, ma una variazione di un parametro di una parte su 10⁹, o anche su 10¹⁵, fa passare circa metà delle volte da uno stato all'altro (`code/revisione_v19/rumore_class.txt`). Nel χ² di Planck ad alti multipoli la differenza arriva a 0,7–0,8. Il minimizzatore finisce nello stato basso; un punto salvato con poche cifre può cadere nell'altro, per cui alcuni minimi non si riproducevano rileggendo i file. Nelle versioni precedenti questo era stato attribuito per errore ad altro. Ne segue che ogni −log posterior è definito a ±0,2–0,4 e ogni Δ a circa ±0,5, e che le differenze fra modelli sotto 1 non si possono decidere. Una prova diretta, sul server, ha valutato ogni minimo anche in otto punti spostati di 10⁻⁹. Con la media di quei punti, al posto del minimo, i Δ delle ricerche del 21 dicembre diventano −12,20 per l'orologio stellare, −10,91 per w0wa e −8,47 per l'orologio emergente, invece di −11,88, −10,44 e −8,16: cambiano di 0,3–0,5 e la lettura non cambia (`code/lensing_ufficiale/risultati_stellare/rumore/`, aggiunto nella versione 1.9.1).

**Da dove viene il guadagno.** Alla ricerca del 21 dicembre (Δ = −11,88) i termini sono: DESI −3,7, supernovae −2,5, Planck ad alti multipoli −3,0, priori gaussiani −1,9 (quasi tutto la calibrazione assoluta di Planck), lente di ACT −0,9, KiDS-Legacy −1,3, DES Y6 +1,4, Planck a bassi multipoli 0,0. Metà del guadagno viene dalle distanze di DESI e delle supernovae, già usate per scegliere la forma del modello nel confronto rapido.

**Cautele.** Il numero va letto con queste precisazioni.

- *Sigma nominali.* Il modello non contiene ΛCDM come caso particolare (α e γ sostituiscono Λ): tradurre il Δ in sigma con la distribuzione χ² è una convenzione, non un teorema.
- *Attesa superata.* Il protocollo prevedeva sulla riga di riferimento un Δ fra −5 e −9, cioè fra 2 e 3 sigma. È uscito −12,2. Una parte viene dal minimizzatore nuovo: con gli stessi dati w0wa è passato da −8,8 a −10,4 e l'orologio emergente da −6,8 a −8,2. I minimi delle versioni 1.2–1.8 sottostimavano quindi tutti i modelli.
- *Varianti provate.* Lungo il lavoro sono state provate dodici posizioni del picco dell'orologio, più forme del pozzo, sei soglie dell'orologio emergente, due orologi e più trattamenti dello spettro non lineare. L'orologio stellare è quello dell'ipotesi originale ed è stato fissato prima della corsa, ma un fattore di prova non si può calcolare, e i 3,5 sigma non lo contengono.
- *Campioni non indipendenti.* Le quattro righe con la lente condividono DESI, il fondo cosmico e molte supernovae: i valori da 3,5 a 4,6 sigma non sono quattro conferme. La riga di DESY5 usa una calibrazione già sostituita da DES-Dovekie.
- *Correzione N-body.* Con il solo HMcode il Δ è −11,21 (3,3 sigma): la correzione sposta 1,0, poco più dell'incertezza numerica.
- *Stellare contro emergente.* Senza la lente debole i due orologi sono pari (−8,63 e −9,10). Con la lente la differenza (4,1) sta per buona parte nel termine di Planck ad alti multipoli, quello dei due stati numerici. Non è una preferenza per la formazione stellare.

**Correzione N-body propria.** Otto simulazioni accoppiate (512³ particelle, scatole da 1000 e 250 Mpc, due semi), fatte su quattro schede V100 con una versione riscritta del codice (`code/nbody/nbody_ivac_v2.py`): la prima versione non restituiva mai la memoria della scheda, e un primo tentativo si è fermato con un blocco della macchina, la cui causa non è stata dimostrata. Nella prova sulla scheda le due versioni danno gli stessi spettri entro 3,4·10⁻⁷. La correzione C(k, z) dell'orologio stellare differisce da quella presa in prestito al più del 2%: a z = 0 vale 1,181 contro 1,158 a k = 0,5/Mpc e 1,135 contro 1,111 a k = 1/Mpc; altrove differisce dell'1% o meno. Con la correzione propria la riga di riferimento passa da −12,22 a −12,34: meno di 1, quindi, secondo la regola scritta prima, la correzione presa in prestito era adeguata. Entrambe le correzioni valgono 0,97 a k = 0,1/Mpc e z = 0, dove a grandi scale ci si aspetterebbe un valore vicino a 1: non è ancora capito (`code/lensing_ufficiale/risultati_stellare/nbody_st/`).

**Catene Monte Carlo.** Per la riga di riferimento otto catene indipendenti, con la correzione N-body presa in prestito, hanno dato circa 99 000 punti dopo aver scartato il primo 30% di ciascuna. La convergenza fra le catene è R−1 ≤ 0,04 su tutti i parametri, ≤ 0,07 scartando la prima metà: le medie sono note a circa 0,1 sigma, ma la soglia di 0,02 della versione 1.4 non è raggiunta. Gli intervalli sono quindi preliminari. Intervalli al 68% (`code/lensing_ufficiale/risultati_catena/`):

| Parametro | Orologio stellare | Miglior accordo |
| --- | --- | --- |
| H0 (km/s/Mpc) | 67,76 ± 0,58 | 67,56 |
| Ωm oggi | 0,393 ± 0,030 | 0,401 |
| σ8 | 0,647 ± 0,040 | 0,635 |
| S8 | 0,738 ± 0,017 | 0,735 |
| α | 0,0915 ± 0,0026 | 0,0916 |
| γ | 1,03 ± 0,23 | 1,08 |
| n_s | 0,9647 ± 0,0033 | 0,9635 |
| r_drag (Mpc) | 147,46 ± 0,18 | 147,47 |

α e γ non si confrontano con quelli dell'orologio emergente, perché la normalizzazione dell'orologio è diversa (sezione 2). Come con l'orologio emergente, la sorgente è misurata bene (3%) e il pozzo molto meno (22%): i dati richiedono un pozzo, ma non ne fissano bene l'intensità.

**Aggiunte al protocollo.** Il protocollo non prevedeva il controllo incrociato, le nuove ricerche del 22 dicembre, la correzione N-body propria e le catene. Sono state aggiunte dopo la corsa del 21 dicembre. Le loro regole di lettura sono state scritte il 22 dicembre nel rapporto di revisione, prima di vederne i risultati: la tabella del 21 dicembre resta come calcolata, accanto a quella con i minimi più bassi noti; le catene servono solo per gli intervalli e non cambiano alcun minimo; se la correzione propria cambia la riga di riferimento di meno di 1, quella presa in prestito è adeguata. Il testo è riportato in fondo al protocollo, con le sue date.

### 4.1 Confronto principale

Con Planck completo, DESI DR2 e Pantheon+ il modello sorgente–pozzo migliora il χ² di ΛCDM di 8,3–8,8 punti, quanto w0wa, con un parametro in meno di quest'ultimo.

| Modello | Parametri in più di ΛCDM | χ² | Differenza da ΛCDM |
| --- | --- | --- | --- |
| ΛCDM | 0 | 2008,70 | 0 |
| w0wa | 2 | 2000,01 | −8,7 |
| Sorgente–pozzo, orologio stellare, pozzo sulla massa accumulata | 1 | 2000,36 | −8,3 |
| Sorgente–pozzo, orologio stellare, pozzo sullo spazio creato | 1 | 1999,94 | −8,8 |
| Sorgente–pozzo, orologio emergente (simulazione) | 1, più la soglia dell'orologio | 2000,03 | −8,7 |
| Sorgente–pozzo, orologio emergente (teoria) | 1, più la massa minima | 2000,31 | −8,4 |

La storia dell'espansione del modello coincide con quella del miglior w0wa entro lo 0,2% fino a redshift 5. La costante di Hubble risultante è 67,7 km/s/Mpc.

### 4.2 Servono entrambi gli ingredienti

Nel confronto rapido la sola sorgente peggiora l'accordo (+9,1) e il solo pozzo lo migliora poco (da −1,4 a −2,1); insieme danno da −7,3 a −7,7. La forma esatta dell'orologio non è determinante: una sorgente generica che cala con l'espansione dà −6,7.

### 4.3 L'orologio emergente

L'orologio calcolato dal collasso della materia vale quanto quello osservato, a condizione che gli eventi comincino presto: fra il 7 e l'11% della materia collassata a redshift 3 e fra il 55 e il 61% oggi. Con la teoria di Press e Schechter questo corrisponde ad aloni sopra 10^10–10^11 masse solari, cioè quelli che ospitano le galassie; con masse minime di 10^12 o più l'accordo si perde. Nelle simulazioni il risultato si ritrova a tutte le risoluzioni provate e con semi diversi, ma la soglia di densità che lo produce cambia con la risoluzione: il metodo a griglia non basta a fissare la massa minima.

### 4.4 Altri campioni di supernovae

| Supernovae | Orologio stellare | Orologio emergente | Sigma nominali |
| --- | --- | --- | --- |
| Pantheon+ | −8,3 | −8,7 | 2,9 |
| Union3 | −13,0 | −12,7 | 3,6 |
| DES-Dovekie | −10,9 | −11,0 | 3,3 |

Contando come parametro anche la soglia dell'orologio emergente, i sigma scendono a 2,5, 3,1 e 2,9.

### 4.5 Risultati negativi

- **Tensione di Hubble.** Non è spiegata: il modello dà H0 = 67,7, come ΛCDM.
- **Espansione locale più veloce.** Nei dati delle velocità delle galassie vicine non c'è traccia di un'espansione locale maggiore, entro l'1%; l'8% necessario per la tensione è escluso a oltre 15 sigma. Nessuna dipendenza dall'ambiente (−0,6 ± 0,6%), misurato con la mappa di densità e velocità 2M++ (Carrick e altri 2015).
- **Versione locale in simulazione.** Se lo spazio creato resta vicino agli eventi, l'espansione locale aumenta, ma al massimo di 3,6 punti percentuali entro 75 Mpc e 0,2 entro 300 Mpc: almeno dieci volte meno del necessario.
- **Scambio locale.** L'assorbimento locale di spazio da parte delle masse è escluso; la restituzione locale di energia a tutta la materia è esclusa dai limiti sulla variazione di massa del Sole; quella alla sola materia oscura è sfavorita a circa 3 sigma.
- **Media degli eventi invece dell'accumulo.** Un'energia oscura proporzionale alla densità media di eventi nel passato visibile peggiora l'accordo di 104 punti.

### 4.6 Bilancio dell'energia

La sorgente converte circa il 9% della materia in spazio, pari a circa 4,5 kg per ogni kg di stelle formate. È circa 3000 volte l'energia che le stelle dissipano: l'evento agisce da innesco, non da fonte dell'energia, e il modello non spiega questo fattore.

### 4.7 Materia, lenti gravitazionali e crescita delle strutture

Il modello prevede che oggi la materia sia il 39–40% del totale, contro il 30% di ΛCDM, ma questo non entra in conflitto con le misure indipendenti di lente gravitazionale e di crescita. La materia restituita dal pozzo è distribuita in modo uniforme: aumenta la densità media e diluisce i contrasti nella stessa proporzione, così il prodotto dei due, che è ciò che la lente misura, resta quello di ΛCDM.

| Redshift | Materia rispetto a ΛCDM | Contrasto rispetto a ΛCDM | Sorgente della lente rispetto a ΛCDM |
| --- | --- | --- | --- |
| 0 | 1,31 | 0,78 | 1,03 |
| 0,2 | 1,10 | 0,92 | 1,01 |
| 0,5 | 0,99 | 1,01 | 1,00 |
| 1 | 0,97 | 1,04 | 1,01 |
| 2 | 0,99 | 1,03 | 1,01 |

Valori per l'orologio stellare; con l'orologio emergente differiscono di meno dello 0,5% nell'ultima colonna. Pesata sulle distanze tipiche della lente debole, l'ampiezza del segnale è 1,004 volte quella di ΛCDM (w0wa: 1,017).

| Misura | Valore osservato | Posizione del modello |
| --- | --- | --- |
| Lente debole, KiDS-Legacy ([arXiv:2503.19441](https://arxiv.org/abs/2503.19441)) | S8 = 0,815 (+0,016, −0,021) | Come ΛCDM con i parametri di Planck (circa 0,81–0,82): in accordo |
| Lente debole e raggruppamento, DES anno 6 ([arXiv:2601.14559](https://arxiv.org/abs/2601.14559)) | S8 = 0,789 ± 0,012 | Come ΛCDM: circa 2 sigma sopra, la stessa lieve tensione del modello standard |
| Velocità di crescita, 7 misure di fσ8 |  | χ² = 5,8 contro 6,3 di ΛCDM |

Due conseguenze. La prima è che il controllo è superato: l'aumento di materia non è un problema. La seconda è che il modello risulta quasi indistinguibile da w0wa anche in queste misure: lente, raggruppamento delle galassie e velocità di crescita vedono tutte la stessa combinazione di materia e contrasto. Il conteggio degli ammassi di galassie non è stato calcolato; ci si aspetta che cambi poco, perché la materia aggiunta è diffusa e recente, ma resta da verificare.

### 4.8 Una previsione verificabile: la linea nel piano (w0, wa)

In parole semplici: chi misura l'energia oscura pubblica i risultati con due numeri, w0 (com'è oggi) e wa (quanto era diversa nel passato). Qui il modello non viene sostituito da w0wa, ma tradotto in quei due numeri per confrontarlo con le misure pubblicate. Tradotto, dice che l'energia oscura è cresciuta nel passato ed è in calo oggi.

Nelle analisi preliminari con l'orologio stellare il modello ha un solo parametro libero in più di ΛCDM, l'intensità del pozzo (con l'orologio emergente si aggiunge la soglia, e la linea diventa una banda; nota sulla versione 1.6). Variandolo, il punto (w0, wa) si muove lungo una linea, come un treno sul binario, mentre w0wa può occupare tutto il piano. Se le misure future cadranno fuori da quella linea, il modello sarà smentito.

Il modello ha un parametro in meno di w0wa, quindi non può occupare tutto il piano (w0, wa): i suoi punti stanno su una linea. Per ogni intensità del pozzo si è cercata la coppia (w0, wa) che riproduce la storia di espansione del modello (entro lo 0,5% fino a redshift 2,5). Con l'orologio stellare e il pozzo sulla massa accumulata la linea è:

```latex
w_a \simeq -0{,}41 \;-\; 1{,}61\,(1+w_0)
```

Con le altre due forme del pozzo la pendenza è −1,46 (pozzo costante) e −1,23 (pozzo sullo spazio creato); il punto di partenza è lo stesso. La linea non passa per ΛCDM (w0 = −1, wa = 0): senza pozzo il modello dà w0 = −0,97 e wa = −0,46, ed è escluso dai dati.

| Supernovae | Modello: w0, wa | w0wa libero sugli stessi dati: w0, wa |
| --- | --- | --- |
| Pantheon+ | −0,82, −0,70 | −0,86, −0,51 |
| DES-Dovekie | −0,81, −0,72 | −0,83, −0,63 |
| DES anno 5 (versione precedente) | −0,76, −0,79 | −0,77, −0,77 |
| Union3 | −0,72, −0,85 | −0,70, −0,98 |

Confronto rapido (Planck compresso). In tutti e quattro i campioni il punto preferito da w0wa libero cade entro 0,2 in wa dalla linea del modello, cioè dentro l'incertezza attuale su wa (circa ±0,2). Con Pantheon+ il modello fissa wa fra −0,75 e −0,65, un intervallo circa quattro volte più stretto di quello di w0wa libero.

Questa è la previsione che i prossimi dati possono smentire: quando l'incertezza su wa scenderà sotto 0,1, il punto misurato dovrà trovarsi sulla linea. La direzione lungo cui i dati attuali sono incerti ha pendenza diversa (circa −2,9), quindi le due linee si separano allontanandosi dal punto di incrocio, vicino a w0 = −0,78.

### 4.9 Margini di errore con l'orologio emergente

Una catena di Markov completa (emcee, 32 camminatori, 7 parametri, 5040 passi) con l'orologio emergente della simulazione fine (scatola da 250 Mpc, soglia 10), lo spettro completo di Planck, DESI DR2 e Pantheon+ dà questi intervalli:

| Grandezza | Valore centrale | Intervallo al 68% | Intervallo al 95% |
| --- | --- | --- | --- |
| Miglioramento del χ² rispetto a ΛCDM | −8,48 |  |  |
| H0 (km/s/Mpc) | 67,9 | 67,3 – 68,6 | 66,7 – 69,4 |
| Materia oggi (frazione) | 0,38 | 0,34 – 0,41 | 0,30 – 0,44 |
| w0 equivalente | −0,84 | −0,88 – −0,80 | −0,94 – −0,76 |
| wa equivalente | −0,61 | −0,67 – −0,54 | −0,73 – −0,46 |
| ln γ (forza del pozzo) | 0,32 | −0,10 – 0,58 | −1,33 – 0,78 |

Il modello fissa wa con un'incertezza di circa ±0,065, contro circa ±0,2 di w0wa libero sugli stessi dati. Il punto centrale cade vicino alla linea della sezione 4.8, che per w0 = −0,84 dà wa ≈ −0,67. Allungando la catena da 3000 a 5040 passi i valori sono cambiati di meno di 0,01: i risultati sono stabili. I passi tenuti sono 24 volte il tempo di autocorrelazione, un po' meno dei 30–50 consigliati; i valori centrali sono solidi, gli estremi degli intervalli al 95% vanno presi come indicativi.

### 4.10 Previsioni per i prossimi dati: DESI completo ed Euclid

Le previsioni seguenti sono state calcolate il 17 novembre 2026, prima della pubblicazione dei risultati cosmologici di DESI sui cinque anni completi e di Euclid DR1 (attesi fra fine 2026 e il 2027), e depositate con data certa su Zenodo. Vengono da 400 combinazioni di parametri estratte dalla catena della sezione 4.9; per confronto è indicato il modello ΛCDM che meglio descrive gli stessi dati attuali.

**Il punto (w0, wa).** Il modello prevede w0 = −0,84 (−0,88 – −0,80) e wa = −0,61 (−0,67 – −0,54), sulla linea della sezione 4.8. Una misura combinata che porti wa fuori da questo intervallo di più di due volte la propria incertezza, o che riporti il punto su ΛCDM (w0 = −1, wa = 0), smentisce il modello.

**Distanze delle oscillazioni acustiche (DESI).** Rapporti fra distanza e orizzonte sonoro r\_d alle distanze cosmiche dei campioni DESI. Intervalli al 68%.

| Campione | Grandezza | Modello | ΛCDM | Modello − ΛCDM | DESI DR2 misurato |
| --- | --- | --- | --- | --- | --- |
| BGS (z = 0,295) | DV/r\_d | 7,915 (7,878 – 7,954) | 7,949 | −0,43% | 7,942 ± 0,076 |
| LRG1 (z = 0,510) | DM/r\_d | 13,271 (13,214 – 13,327) | 13,331 | −0,45% | 13,588 ± 0,168 |
| LRG1 (z = 0,510) | DH/r\_d | 22,400 (22,321 – 22,479) | 22,559 | −0,70% | 21,863 ± 0,429 |
| LRG2 (z = 0,706) | DM/r\_d | 17,420 (17,361 – 17,479) | 17,504 | −0,48% | 17,351 ± 0,180 |
| LRG2 (z = 0,706) | DH/r\_d | 19,979 (19,913 – 20,045) | 20,061 | −0,41% | 19,455 ± 0,334 |
| LRG3+ELG1 (z = 0,934) | DM/r\_d | 21,688 (21,627 – 21,751) | 21,780 | −0,42% | 21,576 ± 0,162 |
| LRG3+ELG1 (z = 0,934) | DH/r\_d | 17,514 (17,467 – 17,563) | 17,515 | −0,01% | 17,641 ± 0,201 |
| ELG2 (z = 1,321) | DM/r\_d | 27,781 (27,717 – 27,844) | 27,856 | −0,27% | 27,601 ± 0,325 |
| ELG2 (z = 1,321) | DH/r\_d | 14,130 (14,107 – 14,155) | 14,059 | +0,51% | 14,176 ± 0,225 |
| QSO (z = 1,484) | DM/r\_d | 29,987 (29,923 – 30,053) | 30,050 | −0,21% | 30,512 ± 0,764 |
| QSO (z = 1,484) | DH/r\_d | 12,967 (12,950 – 12,985) | 12,884 | +0,65% | 12,817 ± 0,518 |
| Lya (z = 2,330) | DM/r\_d | 38,980 (38,916 – 39,042) | 38,971 | +0,02% | 38,989 ± 0,532 |
| Lya (z = 2,330) | DH/r\_d | 8,709 (8,701 – 8,718) | 8,637 | +0,83% | 8,632 ± 0,101 |

Il modello prevede distanze più corte di ΛCDM fino a z ≈ 1 (fra −0,3 e −0,7%) e una distanza radiale DH più lunga ad alto redshift (+0,5% a z = 1,3, +0,8% a z = 2,3, nella foresta Lyman-α dei quasar).

**Velocità di crescita delle strutture, fσ8 (DESI ed Euclid).**

| Redshift | Modello | ΛCDM | Modello − ΛCDM |
| --- | --- | --- | --- |
| 0,29 | 0,464 (0,457 – 0,471) | 0,464 | −0,2% |
| 0,51 | 0,469 (0,462 – 0,476) | 0,468 | +0,2% |
| 0,71 | 0,461 (0,454 – 0,468) | 0,458 | +0,7% |
| 0,93 | 0,442 (0,436 – 0,449) | 0,437 | +1,2% |
| 1,00 | 0,436 (0,430 – 0,442) | 0,430 | +1,4% |
| 1,20 | 0,415 (0,409 – 0,421) | 0,408 | +1,8% |
| 1,40 | 0,393 (0,388 – 0,399) | 0,385 | +2,0% |
| 1,65 | 0,367 (0,362 – 0,371) | 0,359 | +2,1% |

Il modello prevede una crescita uguale a ΛCDM fino a z ≈ 0,5 e via via più alta oltre, fino al +2% a z = 1,65, nell'intervallo coperto da Euclid.

**Lente gravitazionale.** Il prodotto σ8·Ωm, che regola l'ampiezza del segnale di lente debole, vale 0,251 (0,245 – 0,258) contro 0,244 di ΛCDM (+3%). L'ampiezza σ8 della sola materia, invece, è molto più bassa: 0,67 (0,62 – 0,73) contro 0,81, perché la materia restituita dal pozzo è diffusa e diluisce i contrasti. Il valore di S8 che i rilevamenti pubblicano è ricavato assumendo ΛCDM, quindi non va confrontato direttamente con questo σ8.

**Che cosa può decidere.** Le differenze da ΛCDM sono piccole: meno dell'1% sulle distanze e fino al 2% sulla crescita, valori paragonabili agli errori di un singolo punto misurato. A decidere sarà la combinazione di tutti i punti, cioè il punto (w0, wa), e soprattutto l'insieme di DESI completo ed Euclid. I dati finali di DESI includono anche quelli di DR2, già usati per adattare il modello: la prova del tutto indipendente è Euclid, insieme alla parte nuova dei dati DESI.

**Ricalcolo con l'analisi finale (un controllo di stabilità, non una verifica).** Le tabelle precedenti restano quelle depositate il 17 novembre e non vengono modificate. Ricalcolate su 40 combinazioni estratte dalle catene finali della sezione 4.0, le stesse grandezze cambiano al massimo dello 0,3% (per esempio DV/r\_d a z = 0,295: 7,930 invece di 7,915; DH/r\_d a z = 2,33: 8,704 invece di 8,709; fσ8 a z = 1,5: 0,381 invece di 0,384), cioè molto meno dell'ampiezza degli intervalli. Lo stesso per σ8 = 0,66 ± 0,04, S8 = 0,75 ± 0,02 e Ωm = 0,39 ± 0,03. Il calcolo è in `code/finali/` del repository.

**Previsioni con l'orologio stellare (24 dicembre 2026).** Dalle catene della sezione 4.0.5 sono state calcolate con lo stesso metodo le previsioni dell'orologio stellare, con la lente debole fra i dati. Sono state congelate il 24 dicembre 2026 e depositate su Zenodo il 25 dicembre, prima dei dati (DOI [10.5281/zenodo.25617863](https://doi.org/10.5281/zenodo.25617863)). Il documento completo, con distanze, H(z), fσ8, E_G e ampiezze, è `code/lensing_ufficiale/previsioni_stellare.md` e non viene modificato. Le previsioni coincidono con quelle del 17 novembre entro circa lo 0,2%. La più netta riguarda la distanza radiale ad alto redshift (intervalli al 68%; ΛCDM e w0wa al loro miglior accordo con gli stessi dati):

| Campione | z | DH/r\_d, orologio stellare | ΛCDM | w0wa | DESI DR2 misurato |
| --- | --- | --- | --- | --- | --- |
| ELG2 | 1,321 | 14,158 (14,143 – 14,173) | 14,054 | 14,133 | 14,176 ± 0,225 |
| QSO | 1,484 | 12,991 (12,980 – 13,004) | 12,878 | 12,961 | 12,817 ± 0,518 |
| Lya | 2,330 | 8,709 (8,702 – 8,717) | 8,631 | 8,684 | 8,632 ± 0,101 |

Il modello prevede DH/r\_d più lungo di quello di ΛCDM dello 0,7–0,9% e di quello di w0wa dello 0,2–0,3%, con una banda al 68% di circa ±0,1%. Il criterio è fissato nel documento: il modello è sfavorito se il valore di DESI completo o di Euclid a z = 2,33 o z = 1,48 cade fuori dalla banda al 95% del modello per più di due volte il proprio errore di misura; è sostenuto, non confermato, se entrambi i valori cadono entro la banda al 68% più un errore di misura mentre il miglior ΛCDM ne dista più di due errori. La crescita (fσ8, E_G) resta entro l'1–2% di ΛCDM e w0wa e non è decisiva. Gli intervalli non comprendono il rumore numerico né le scelte del modello (scambio uniforme, materia creata che segue il flusso, correzione N-body).

### 4.11 Controlli aggiuntivi: lente del fondo cosmico, effetto Sachs–Wolfe integrato, buchi neri

Calcolati su 200 combinazioni di parametri estratte dalla catena della sezione 4.9 e confrontati con il modello ΛCDM che meglio descrive gli stessi dati.

| Controllo | Modello rispetto a ΛCDM (68%) | Misura | Esito |
| --- | --- | --- | --- |
| Ampiezza della lente del fondo cosmico, multipoli 40–400 | 1,018 (1,004 – 1,036) | 1,025 ± 0,017, ACT + SPT + Planck ([arXiv:2504.20038](https://arxiv.org/abs/2504.20038)) | compatibile |
| Correlazione fra effetto Sachs–Wolfe integrato e galassie, z ≈ 0,6 | 0,96 (0,91 – 1,02) | 0,96 ± 0,30, unWISE e Planck ([arXiv:2110.13959](https://arxiv.org/abs/2110.13959)) | compatibile |
| La stessa correlazione, z ≈ 1,1 | 1,11 (1,09 – 1,13) |  | compatibile |
| La stessa correlazione, z ≈ 1,5 | 1,18 (1,16 – 1,19) |  | compatibile |
| Energia restituita alla materia dal pozzo (frazione della densità critica oggi) | 0,091 (0,060 – 0,119) | massa di tutti i buchi neri: circa 4×10⁻⁴ ([arXiv:2110.15607](https://arxiv.org/abs/2110.15607)) | esclusa la restituzione ai soli buchi neri |

**Lente del fondo cosmico.** Il modello prevede un segnale dell'1,8% più alto di ΛCDM: è dentro l'incertezza delle misure attuali (1,7%) e va nella stessa direzione dello scarto misurato.

**Effetto Sachs–Wolfe integrato.** Il modello prevede un effetto un po' più debole di ΛCDM per le galassie vicine e più forte per quelle lontane (+11% a z ≈ 1,1, +18% a z ≈ 1,5). Le misure attuali hanno errori del 30% e non distinguono i due modelli.

**Buchi neri.** Se l'energia assorbita dal pozzo finisse nei buchi neri, come nei modelli di buchi neri accoppiati all'espansione, la loro massa totale sarebbe oggi più di 200 volte quella stimata. Al massimo lo 0,5% di quell'energia può finire nei buchi neri: la restituzione deve essere diffusa, come assume il modello.

Questi controlli usano le stesse approssimazioni della sezione 2 (fluido efficace con la correzione per lo scambio diffuso) e, per l'effetto Sachs–Wolfe, una relazione fissa fra galassie e materia. Non sostituiscono un'analisi completa con le verosimiglianze delle singole misure.

**Lente debole delle galassie (DES Y6, KiDS-Legacy).** Il valore S8 = 0,75 del modello non è confrontabile con quello pubblicato dai rilevamenti, ricavato assumendo ΛCDM. Per un confronto equo abbiamo calcolato gli spettri di distorsione delle galassie previsti dal modello nel miglior accordo, nelle bande di redshift dei due rilevamenti, e li abbiamo adattati con ΛCDM come farebbe un rilevamento. Il risultato è un S8 equivalente in ΛCDM di 0,79 per DES Y6 e di 0,79 per KiDS-Legacy: in accordo con DES Y6 (0,789 ± 0,012, lente e posizioni delle galassie) ed entro circa un sigma da KiDS-Legacy (0,815). Il modello quindi non è in tensione con la lente debole. La forma degli spettri però non è identica a quella di ΛCDM (scarto equivalente a un χ² di circa 11 per DES e 5 per KiDS), e questa differenza può diventare un test. Il confronto è approssimato: distribuzioni in redshift semplificate, nessun parametro di disturbo (allineamenti intrinseci, errori sui redshift fotometrici, effetti dei barioni), covarianza gaussiana e parte non lineare da HMcode, che è tarato su ΛCDM. Il calcolo è in `code/lensing/`.

Questo confronto approssimato è superato dall'analisi con le verosimiglianze ufficiali della sezione 4.0.1, che ne conferma la conclusione.

## 5. Il futuro dell'espansione

Con il pozzo proporzionale alla massa accumulata il modello prevede che l'espansione si fermi fra circa 30 miliardi di anni e che l'universo ricollassi. Il ricollasso dipende dal fatto che nel modello il pozzo non si diluisce con l'espansione (l'assorbimento per unità di massa cresce come a³); con un pozzo che si diluisce come la materia, alla stessa intensità di oggi, l'espansione non si ferma. Nel confronto rapido il pozzo diluito si accorda con i dati di riferimento altrettanto bene (sezione 4.0.4). Due orologi indipendenti danno le stesse date.

|  | Orologio stellare (catena completa) | Orologio emergente (simulazione) |
| --- | --- | --- |
| Spazio creato esaurito | fra 17 miliardi di anni (13–26) | fra 16 |
| Espansione ferma | fra 31 (26–41) | fra 29 |
| Dimensione massima | 3,2 volte l'attuale (2,6–4,7) | 3,0 |
| Collasso | fra 49 (42–62) | fra 45, fine della simulazione a un decimo della dimensione attuale |

Fra parentesi l'intervallo al 68%. Questi valori sostituiscono quelli più approssimati del confronto rapido; con la calibrazione della scala acustica, nel confronto rapido i tempi si accorciano di 1–2 miliardi di anni (sezione 4.0.4). Il futuro non è stato ricalcolato con le catene dell'orologio stellare dell'analisi finale.

**La previsione è condizionata.** L'espansione si ferma perché l'energia dello spazio creato scende sotto zero: le masse continuano ad assorbire dopo aver esaurito lo spazio creato dagli eventi contati dal modello. Se l'assorbimento si fermasse a zero, resterebbe un universo di sola materia che si espande per sempre. I dati di oggi non distinguono i due casi. Nell'ipotesi di partenza tutto lo spazio, anche quello dell'espansione primordiale, nasce da eventi, e l'assorbimento oltre lo zero è naturale; ma il modello non conta gli eventi primordiali, e questa parte resta un'assunzione.

**Il collasso simulato.** Nella simulazione a N corpi portata oltre l'inversione, alla fine il 99,9% della materia è collassato. La materia cresce di circa 80 volte durante il ciclo, perché il pozzo continua a restituire energia alla materia mentre il debito di spazio aumenta. Non compare alcun rimbalzo: il modello descrive il collasso, non la ripartenza.

## 6. Esperimenti esplorativi su grafi

Le equazioni del modello non sono derivate dal grafo causale. Otto esperimenti numerici esplorano se le idee qualitative dell'ipotesi reggono su grafi senza coordinate. Sono giocattoli, quasi tutti a due dimensioni, con regole scelte a mano: mostrano che un comportamento è possibile, non che sia quello vero.

| Esperimento | Domanda | Risultato |
| --- | --- | --- |
| 1. Crescita di un insieme causale con sorgente e pozzo | Che cosa separa gli eventi? | La larghezza del grafo segue la probabilità di legame; il grafo collassa a una catena solo se c'è il pozzo |
| 2. Gas su un anello | La regola "gli eventi creano spazio, le masse lo assorbono" produce un'espansione? | Espansione, arresto e collasso senza equazioni imposte; espansione non uniforme, che si media su zone grandi |
| 3. Rete di triangoli senza coordinate | Lo spazio creato in un punto resta lì? | Senza rilassamento i vertici nuovi non creano distanza; con poco rilassamento lo spazio resta locale; con rilassamento forte si sparge ovunque (93%) |
| 4. Materia ed eventi sulla rete, energia conservata | Le due singolarità sono uguali? | Da 4 vertici a circa 11.000 e ritorno a 4; massa ed energia identiche all'inizio e alla fine, ma 300 particelle all'inizio e un solo oggetto alla fine |
| 5. Decadimento | Che cosa fa ripartire un ciclo? | Singolarità instabile: cicli con lo stesso massimo entro il 2%. Massa critica: cicli senza singolarità, massimi variabili del 15%. Decadimento di ogni oggetto caldo: equilibrio irregolare, nessun collasso |
| 6. Segnali sulla rete | La velocità massima è uguale in ogni direzione? Che cosa fa la creazione di spazio? | Rete regolare: 10% di differenza fra direzioni; rete casuale: 2,4%, compatibile con il rumore. La creazione di spazio ritarda i segnali e fa comparire un orizzonte |
| 7. Orologio in moto | Un oggetto in moto compie meno eventi interni? | Sì: il rallentamento si avvicina al fattore della relatività al crescere della dimensione dell'oggetto (2,03 contro 2,29 a nove decimi della velocità massima) |
| 8. Oggetto tenuto insieme da segnali | Un oggetto in moto si accorcia? | Sì, se la sua lunghezza lungo il moto è fissata da segnali invece che imposta. A otto decimi della velocità massima il fattore è 0,631 per un oggetto di 97 legami, contro 0,600 della relatività; lo scarto cala con la dimensione (12,5%, 9,0%, 5,1% per 25, 49, 97 legami) |

Quattro indicazioni utili per l'ipotesi.

- **Località della regola, diffusione dell'effetto.** I dati escludono un'energia oscura concentrata vicino agli eventi. Sul grafo la creazione può essere locale e l'effetto diffuso, se la geometria si rilassa molto più in fretta di quanto lo spazio venga creato. L'esperimento non dice perché dovrebbe essere così.
- **Cicli.** Con un bilancio chiuso dell'energia l'universo torna allo stato minimo con la stessa massa e la stessa energia. Per ripartire serve un'instabilità che scatti solo nello stato estremo, o al superamento di una massa critica.
- **Tempo e moto.** Anche su un grafo con un passo unico per tutti, il tempo di un oggetto fatto di segnali interni rallenta quando l'oggetto si muove. Anche la contrazione delle lunghezze compare, se la lunghezza dell'oggetto lungo il moto è fissata da segnali invece che imposta (esperimento 8). Entrambi gli effetti si avvicinano a quelli della relatività quanto più l'oggetto è grande rispetto alla grana del grafo. Il grafo però ha un sistema di riferimento privilegiato, il proprio: un teorema di Bombelli, Henson e Sorkin mostra che una rete con un numero finito di vicini per nodo non può rappresentare uno spaziotempo discreto senza sceglierne uno, mentre gli insiemi causali costruiti a caso nello spaziotempo lo evitano.
- **Quando si accende il pozzo.** Il grafo può fissare α e γ? No: ha le sue manopole (calore dissipato per evento, probabilità di fusione, ritmo di assorbimento) e cambiandole cambiano anche i numeri. Il confronto dà però un'indicazione qualitativa. Nel modello continuo, quando lo spazio creato tocca il massimo (z ≈ 1,1), è stato riassorbito solo il 5% dello spazio creato fino ad allora: il pozzo si accende tardi, insieme alle strutture. Nel grafo con la regola originale, in cui ogni particella assorbe fin dall'inizio, la stessa frazione vale 29–45% in otto varianti delle regole. Se assorbono solo le masse aggregate (oggetti di massa almeno 2), scende a 12–37% e i cicli restano (tre massimi uguali entro il 2,2%). Questa regola va nella direzione dei dati e la adottiamo come variante (parametro MMIN dell'esperimento 5), ma il 5% non è ancora riprodotto. Inoltre α ≈ 0,11 significa che la materia che si aggrega cede in spazio circa l'11% della propria energia, molto più dell'energia gravitazionale liberata quando si formano le strutture (circa una parte su un milione): lo scambio di energia con la materia oscura resta un postulato, non un meccanismo noto.

## 7. Discussione

### 7.1 Punti di forza

- **Pochi parametri con un significato fisico.** Spazio creato per evento e spazio assorbito per massa, contro i due parametri descrittivi di w0wa.
- **Un orologio senza parametri tarati.** Con la formazione stellare osservata il modello ha un parametro in meno di w0wa e si accorda con i dati quanto w0wa (sezione 4.0.5). Il collasso gravitazionale calcolato, un orologio indipendente, dà un accordo simile senza la lente debole.
- **Un protocollo e previsioni fissati prima.** L'analisi con l'orologio stellare segue un protocollo scritto prima del calcolo, e le previsioni per DESI completo ed Euclid sono depositate prima dei dati (sezioni 4.0.5 e 4.10).
- **Una previsione che distingue, con il pozzo di questo articolo.** Un'energia oscura che diventa negativa e un'espansione che si ferma, a differenza di ΛCDM. Con un pozzo diluito come la materia l'espansione non si ferma (sezione 4.0.4).

### 7.2 Limiti

- **Il segnale non è nuovo.** La preferenza statistica è in buona parte la stessa che DESI riporta per w0wa. Il modello ne offre un'interpretazione fisica con un parametro in meno; non la scopre.
- **Il modello non è preferito a w0wa.** Con l'orologio stellare è alla pari con w0wa: 1,8 in χ² sulla riga di riferimento, sotto la soglia di 2 fissata nel protocollo, e 1,1 a favore di w0wa senza la lente debole. Con l'orologio emergente, che ha due parametri in più come w0wa, resta dietro di 2,3 (sezione 4.0.5). Le versioni 1.3–1.5 sovrastimavano il risultato.
- **Significatività nominale.** I 3,4–3,5 sigma su ΛCDM sono nominali: i modelli non sono annidati, il risultato ha superato l'attesa scritta prima del calcolo, e metà del guadagno viene da distanze già usate per scegliere la forma del modello (sezione 4.0.5).
- **Scelte fatte sui dati.** Prima della forma finale sono state provate molte varianti (orologi, forme del pozzo, soglie, trattamenti della parte non lineare); i sigma vanno letti come ottenuti a posteriori.
- **Rumore numerico e minimi.** CLASS restituisce gli spettri in due stati numerici, che danno a ogni Δ un'incertezza di circa ±0,5 (sezione 4.0.5). Le differenze sotto circa 1 non si possono decidere. I minimizzatori delle versioni 1.5–1.8 non si erano mossi dal punto di partenza con gli altri campioni di supernovae; quello nuovo si muove, ma un controllo incrociato ha trovato minimi più bassi fino a 0,9, e i minimi veri possono essere ancora più bassi.
- **Manca il meccanismo.** Non c'è una teoria che dica perché un evento dovrebbe creare spazio, né che giustifichi un'energia creata circa 3000 volte superiore a quella dissipata.
- **Gli orologi sono presi da fuori.** L'orologio emergente ha un parametro scelto sui dati (la soglia di collasso), che va contato, e viene da una simulazione ΛCDM. L'orologio stellare è una tabella calcolata con la cosmologia usata da Madau e Dickinson, non con l'espansione del modello stesso.
- **Le perturbazioni sono trattate in modo approssimato.** Il fluido efficace e la correzione di lente valgono per lo scambio diffuso; lente del fondo cosmico ed effetto Sachs–Wolfe integrato sono stati confrontati con i dati solo in forma semplificata (sezione 4.11), il conteggio degli ammassi non ancora.
- **Limiti numerici dell'analisi finale.** Le catene dell'orologio stellare sono preliminari (R−1 fino a 0,07); per ΛCDM e w0wa con la lente ci sono solo minimi. La parte non lineare del modello è tarata con simulazioni a griglia, affidabili fino a k ≈ 2/Mpc e senza barioni, e la correzione a grandi scale vicino a oggi (0,97 a k = 0,1/Mpc) non è ancora capita.
- **Il legame con il grafo causale è qualitativo.** Gli esperimenti della sezione 6 non derivano le equazioni della sezione 2.
- **Poche previsioni che lo distinguano.** Espansione, lente e crescita coincidono con quelle di w0wa entro l'1–2%, e la statistica E_G con quella di ΛCDM (nota sulla versione 1.9, punto 7). Ciò che distingue il modello è la distanza radiale ad alto redshift (0,2–0,3% più lunga che in w0wa, sezione 4.10), la banda nel piano (w0, wa) della sezione 4.8, il legame con la storia delle strutture e il futuro, che non è osservabile.
- **Nessuna verifica indipendente.** Analisi e codice sono stati prodotti in sessioni di lavoro assistite da un modello di intelligenza artificiale; durante il lavoro sono stati trovati e corretti diversi errori, e altri possono essere rimasti. La revisione della versione 1.9 è stata fatta da un secondo modello di intelligenza artificiale: non sostituisce una verifica indipendente.

### 7.3 Relazione con la letteratura

| Lavoro | Relazione con questo modello |
| --- | --- |
| Vuoto interagente geodetico (Wands, De-Santiago e Wang 2012; Borges e Wands 2017; Martinelli e altri 2019) | Il modello appartiene a questa famiglia: un vuoto che scambia energia con la materia senza scambio di quantità di moto nel suo sistema di riferimento. La separazione fra crescita della densità e delle velocità, e la cautela nell'interpretare le distorsioni nello spazio dei redshift in presenza di scambio (Kaeonikhom e altri 2023), vi sono già discusse. Ciò che è proprio di questo lavoro è la forma dello scambio, legata al ritmo degli eventi. |
| DESI DR2 (arXiv:2503.14738) | Fonte della preferenza per un'energia oscura variabile; i nostri valori per w0wa riproducono i loro |
| Vuoto interagente (letteratura ampia) | Il modello ne è un caso particolare, con lo scambio legato a un orologio astrofisico |
| Croker e altri, buchi neri accoppiati alla cosmologia (arXiv:2405.12282); Ahlen e altri (2025) | Stessa idea di una sorgente legata alla formazione stellare, senza pozzo; la nostra variante con sola sorgente riproduce il loro H0 vicino a 70. Con DESI DR2 e la storia stellare di Madau il loro modello è sfavorito a circa 2 sigma rispetto a ΛCDM (Ahlen e altri 2025); anche la nostra variante con sola sorgente è peggiore di ΛCDM (sezione 4.0.4) |
| Li e Zhang, inversione di segno cosmica (arXiv:2506.18477) | Ricostruiscono dai dati DESI DR2, senza assumere una forma, lo scambio di energia fra materia oscura ed energia oscura: lo scambio cambia verso nel tempo, dalla materia all'energia oscura nel passato e al contrario oggi. È il comportamento del nostro modello, in cui prima prevale la sorgente e poi il pozzo |
| Luu, Qiu e Tye, durata dell'universo (arXiv:2506.24011) | Collasso previsto da un modello diverso (un campo leggero più una costante cosmologica negativa), con un'età totale di circa 33 miliardi di anni |
| Sorkin, costante cosmologica sempre presente | Energia oscura dagli insiemi causali, da fluttuazioni casuali invece che da eventi della materia |
| Bombelli, Henson e Sorkin, discretezza senza rottura di simmetria (arXiv:gr-qc/0605006) | Spiega perché le reti degli esperimenti della sezione 6, con pochi vicini per nodo, hanno per forza un sistema di riferimento privilegiato, e perché gli insiemi causali costruiti a caso nello spaziotempo no |

Le proposte di una proporzione variabile fra spazio e tempo nell'universo primordiale (velocità della luce variabile, gravità di Hořava–Lifshitz, triangolazioni dinamiche causali) sono vicine alle idee qualitative discusse nella sezione 6, ma non sono state usate nei calcoli.

## 8. Conclusioni e lavoro futuro

Spazio creato dagli eventi della materia e riassorbito dalle masse, al posto di un'energia oscura come sostanza a sé, descrive i dati cosmologici attuali quanto la parametrizzazione w0wa. Con l'orologio originale dell'ipotesi, la storia osservata della formazione stellare, lo fa con un parametro in meno di w0wa e senza parametri tarati. Nell'analisi finale, condotta secondo un protocollo fissato prima del calcolo, la preferenza rispetto al modello standard è di 3,4–3,5 sigma nominali con la lente debole, contro 2,7–2,8 di w0wa, e di 2,9 senza, contro 2,7. È un'indicazione al livello di quelle pubblicate per w0wa, non una rivelazione, e non è una conferma dell'ipotesi. Gli stessi dati preferiscono w0wa di quantità simili; i sigma sono nominali; molte varianti sono state provate; e nel confronto rapido un orologio con il picco ovunque fra redshift 1,4 e 2,6 si accorda entro circa 2 in χ² dal migliore. Il segnale di fondo è quello che DESI descrive con w0wa; il modello ne offre una lettura fisica con un parametro in meno. Se il modello è giusto, i dati richiedono un pozzo (γ = 1,0 ± 0,2 con l'orologio stellare), ma non ne fissano la forma: con un pozzo che si diluisce come la materia il ricollasso non avviene. Le misure di crescita delle strutture sono compatibili con il modello quanto con ΛCDM, e la statistica E_G non lo distingue (nota sulla versione 1.9, punto 7). Ciò che lo può distinguere è la distanza radiale ad alto redshift che DESI completo ed Euclid misureranno, prevista e depositata prima di quei dati (sezione 4.10). Le versioni 1.3–1.5 riportavano valori sbagliati, e le versioni 1.6–1.8 valori che non erano minimi; ogni numero di questo articolo ha un'incertezza numerica di circa ±0,5 in χ².

L'ipotesi di partenza ne esce confermata in una parte e smentita in un'altra. La parte confermata è l'accumulo: lo spazio creato resta, e i dati accettano questa forma mentre rifiutano le alternative provate. La parte smentita è la località dell'effetto: l'espansione non è più veloce dove ci sono più eventi, e la tensione di Hubble resta inspiegata.

Lavoro futuro, in ordine di priorità:

1. Verifica indipendente dei calcoli principali da parte di un cosmologo.
2. Confronto delle previsioni depositate il 17 novembre e il 24 dicembre 2026 (sezione 4.10) con i dati completi di DESI e con Euclid, appena pubblicati (le misure di lente di Euclid sono attese per giugno 2027; Euclid Collaboration 2026), secondo il criterio fissato.
3. Catene dell'orologio stellare fino a R−1 < 0,02, e catene per ΛCDM e w0wa con gli stessi dati; una precisione numerica di CLASS più alta, che elimini i due stati numerici.
4. Analisi completa della forma dello spettro di DESI per un modello in cui la materia non si conserva; simulazioni a più alta risoluzione, con barioni, per la parte non lineare, e la spiegazione della correzione a grandi scale; analisi dell'effetto Sachs–Wolfe integrato e del conteggio degli ammassi.
5. Orologio emergente con un vero cercatore di aloni, per fissare la massa minima senza guardare i dati.
6. Un insieme causale che cresce evento per evento in più dimensioni, con la materia fatta di catene di eventi: è il passo che legherebbe le equazioni al grafo, ed è un problema aperto anche nella ricerca.

## Ringraziamenti e uso dell'intelligenza artificiale

Grazie a SuperTeox, che ha messo a disposizione il suo server con quattro schede grafiche V100: vi sono state fatte le ricerche dei minimi, le simulazioni e le catene della versione 1.9.

Il codice di analisi e il testo sono stati sviluppati con l'assistenza di un modello di intelligenza artificiale (Claude, Anthropic). L'ipotesi, la direzione della ricerca e tutte le scelte sono dell'autore, che è responsabile del contenuto. Il materiale della versione 1.9 è stato rivisto da un secondo modello (Claude Fable 5.2, Anthropic); il rapporto è in `code/revisione_v19/`. Nessuna di queste revisioni è una verifica indipendente.

## Glossario

| Termine | Significato |
| --- | --- |
| Energia oscura | Ciò che fa accelerare l'espansione dell'universo. Non si sa che cosa sia; se ne misura solo l'effetto. |
| ΛCDM | Il modello standard della cosmologia: energia oscura costante nel tempo (Λ) più materia oscura fredda (CDM). |
| w0wa | Non una teoria ma una descrizione: lascia che l'energia oscura cambi nel tempo e usa due numeri per dire come. w0 dice com'è oggi, wa quanto cambia andando nel passato. Con w0 = −1 e wa = 0 si ritrova ΛCDM. |
| Parametro libero | Un numero che la teoria non fissa e che si ricava dai dati. A parità di accordo con i dati, meno parametri è meglio. |
| χ² (chi quadro) | Misura di quanto un modello si discosta dai dati: più è basso, migliore è l'accordo. Qui conta la differenza rispetto a ΛCDM. |
| Sigma | Quanto è improbabile che una differenza sia dovuta al caso. A 3 sigma si parla di indizio, a 5 di scoperta. |
| Sigma nominali | Sigma calcolati con la regola valida quando un modello contiene l'altro come caso particolare. Qui non è così, e il numero è indicativo. |
| Criterio di Akaike (AIC) | Un altro modo di confrontare i modelli: aggiunge al χ² 2 per ogni parametro in più e non richiede che un modello contenga l'altro. |
| Protocollo | Un documento scritto prima di un calcolo, che fissa che cosa si calcola e come si leggerà il risultato, per non scegliere dopo la lettura più comoda. |
| Redshift (z) | Misura di quanto è lontano nel tempo ciò che si osserva: z = 0 è oggi, z = 1 circa 8 miliardi di anni fa, z = 3 circa 11,5. |
| Sorgente | Nel modello, la creazione di spazio da parte degli eventi. |
| Pozzo | Nel modello, il riassorbimento di spazio da parte delle masse. |
| Spazio creato | Lo spazio prodotto dagli eventi e non ancora riassorbito. Nel modello prende il posto dell'energia oscura: produce lo stesso effetto senza essere una sostanza a sé. |
| Evento | Un fatto fisico che dissipa energia. Nei calcoli: la nascita di stelle, oppure materia che cade in una regione già addensata. |
| Orologio degli eventi | La curva che dice quanti eventi avvengono in ogni epoca. Stellare: dalle osservazioni delle stelle. Emergente: calcolato dall'addensarsi della materia. |
| Sorgente diluita, non diluita | Due modi di contare gli eventi mentre l'universo si espande. Diluita: conta gli eventi per volume reale, che cresce con l'espansione. Non diluita: li conta per volume che segue l'espansione. I dati accettano solo la prima. |
| Vuoto che scambia energia | La forma matematica del modello: lo spazio creato prende energia dalla materia quando nasce e la restituisce quando è riassorbito. |
| Scambio diffuso, locale | Diffuso: l'energia è tolta e restituita alla materia in modo uniforme ovunque. Locale: solo vicino agli eventi o alle masse. I dati escludono la versione locale. |
| Materia collassata, alone | Materia che la gravità ha raccolto in un grumo stabile. Un alone è uno di questi grumi; quelli grandi ospitano le galassie. |
| Soglia di collasso | Nelle simulazioni, la densità oltre la quale una regione è considerata collassata. |
| Simulazione a N corpi | Calcolo che segue milioni di particelle che si attraggono per gravità, per vedere come si formano le strutture. |
| Costante di Hubble (H0) | La velocità di espansione dell'universo oggi. |
| Tensione di Hubble | Il disaccordo fra H0 misurato vicino a noi (circa 73) e quello dedotto dall'universo primordiale (circa 67,5). |
| Planck | Satellite che ha misurato la luce più antica dell'universo (fondo cosmico a microonde). |
| DESI | Strumento che misura la distanza di milioni di galassie usando un'impronta lasciata dal suono nell'universo primordiale (oscillazioni acustiche dei barioni). |
| Supernovae | Esplosioni stellari di luminosità nota, usate per misurare le distanze. Pantheon+, Union3 e DES sono tre raccolte diverse. |
| Lente gravitazionale debole, S8 | La materia deforma leggermente le immagini delle galassie lontane. S8 è il numero che riassume quanta materia c'è e quanto è raggruppata. |
| Contrasto | Quanto una zona è più densa della media. |
| Mpc (megaparsec) | Unità di distanza: circa 3,3 milioni di anni luce. |
| Inversione, collasso | Inversione: il momento in cui l'espansione si ferma. Collasso: la contrazione che segue. |
| Grafo causale, insieme causale | Rappresentazione dell'universo come rete: i nodi sono eventi, i legami dicono quale evento può influenzare quale. |
| Vertice, legame | Sui grafi degli esperimenti: un vertice è un atomo di spazio, un legame collega due vertici vicini. |
| Rilassamento | Negli esperimenti sui grafi, il riassestarsi della rete verso una forma regolare dopo che sono stati aggiunti vertici. |

## 9. Riproducibilità e riferimenti

Tutti i risultati si rifanno con il codice dell'archivio modello\_sorgente\_pozzo\_v18.zip; gli esperimenti sui grafi dal 4 al 7 sono stati rieseguiti su una seconda macchina con numeri identici. Il diario completo del lavoro, con le correzioni fatte in corso d'opera, è nel documento [Ipotesi dello spaziotempo generato dagli eventi: modello e primi test](https://claude.ai/artifact/GV7Jv498RhJAm2CC1UGV5w).

| Parte | Script |
| --- | --- |
| Modello e confronto rapido | fit3.py |
| Planck completo, orologio stellare | cmb\_full.py, mcmc\_cmb.py |
| Planck completo, orologio emergente | cmb\_orologio.py |
| Simulazioni a N corpi | universo3d.py, adatta3d.py, corsa3d.sh, collasso.sh, scala\_fine.sh |
| Esperimenti sui grafi | grafo/percolazione.py, grafo/esperimento1.py … esperimento8.py |
| Catena delle incertezze, orologio emergente | mcmc\_orologio.py, analizza\_orologio.py, catena\_orologio.sh |
| Lente debole con le verosimiglianze ufficiali (KiDS-Legacy, DES Y6) | code/lensing\_ufficiale/ (shear\_like.py, prepara\_dati.py, verifica.py, verifica\_des.py, hmcode\_ivac.patch) |
| Simulazioni accoppiate per la parte non lineare | code/nbody/ (nbody\_ivac.py, prepara\_nbody.py, analizza\_nbody.py, risultati/) |
| Controlli della seconda revisione (versione 1.8) e calibrazione del confronto rapido | code/revisione\_v18/ (quick.py, quick\_clock.py, quick\_calibrato.py, controlli\_revisione.md, calibrazione\_19dic.md) |
| Orologio stellare nell'analisi finale (versione 1.9) | code/lensing\_ufficiale/ (protocollo\_stellare.md, lancia\_stellare.py, cerca\_minimo.py, ivac.sh, risultati\_stellare/) |
| Catene e previsioni dell'orologio stellare | code/lensing\_ufficiale/ (catena\_stellare.py, intervalli\_catena.py, predizioni\_stellare.py, scrivi\_previsioni.py, risultati\_catena/, previsioni\_stellare.md) |
| Correzione N-body per l'orologio stellare | code/nbody/ (nbody\_ivac\_v2.py, nbody\_stellare.sh, prepara\_nbody\_stellare.py) |
| Revisione della versione 1.9 | code/revisione\_v19/ (revisione\_fable.md, controllo\_incrociato.py, rumore\_class.py) |

**Riferimenti**

- Ahlen e altri (2025), Positive neutrino masses with DESI DR2 via matter conversion to dark energy, Physical Review Letters 135, 081003, [arXiv:2504.20338](https://arxiv.org/abs/2504.20338).
- Ahmed, Dodelson, Greene, Sorkin (2004), Everpresent Λ, Physical Review D 69, 103523, [arXiv:astro-ph/0209274](https://arxiv.org/abs/astro-ph/0209274).
- Alam e altri, eBOSS Collaboration (2021), Completed SDSS-IV extended Baryon Oscillation Spectroscopic Survey: cosmological implications from two decades of spectroscopic surveys at the Apache Point Observatory, Physical Review D 103, 083533, [arXiv:2007.08991](https://arxiv.org/abs/2007.08991). Fonte della compilazione delle misure di fσ8.
- Beutler e altri (2012), The 6dF Galaxy Survey: z ≈ 0 measurements of the growth rate and σ8, Monthly Notices of the Royal Astronomical Society 423, 3430, [arXiv:1204.4725](https://arxiv.org/abs/1204.4725).
- Blas, Lesgourgues, Tram (2011), The Cosmic Linear Anisotropy Solving System (CLASS) II: approximation schemes, Journal of Cosmology and Astroparticle Physics 07, 034, [arXiv:1104.2933](https://arxiv.org/abs/1104.2933).
- Bombelli, Henson, Sorkin (2009), Discreteness without symmetry breaking: a theorem, Modern Physics Letters A 24, 2579, [arXiv:gr-qc/0605006](https://arxiv.org/abs/gr-qc/0605006).
- Bombelli, Lee, Meyer, Sorkin (1987), Space-time as a causal set, Physical Review Letters 59, 521.
- Borges, Wands (2017), Growth of structure in interacting vacuum cosmologies, [arXiv:1709.08933](https://arxiv.org/abs/1709.08933).
- Carrick, Turnbull, Lavaux, Hudson (2015), Cosmological parameters from the comparison of peculiar velocities with predictions from the 2M++ density field, Monthly Notices of the Royal Astronomical Society 450, 317, [arXiv:1504.04627](https://arxiv.org/abs/1504.04627). Mappa usata nella versione distribuita da [pvhub](https://github.com/KSaid-1/pvhub).
- Croker e altri (2024), DESI dark energy time evolution is recovered by cosmologically coupled black holes, JCAP 10 (2024) 094, [arXiv:2405.12282](https://arxiv.org/abs/2405.12282).
- DES Collaboration (2026), Constraints on dynamical dark energy from multiple probes in the full Dark Energy Survey, [arXiv:2605.27221](https://arxiv.org/abs/2605.27221).
- DES Collaboration (2026), Dark Energy Survey Year 6 results: cosmological constraints from galaxy clustering and weak lensing, accettato da Physical Review D, [arXiv:2601.14559](https://arxiv.org/abs/2601.14559).
- DESI Collaboration (2024), DESI 2024 V: full-shape galaxy clustering from galaxies and quasars, Journal of Cosmology and Astroparticle Physics 09 (2025), [arXiv:2411.12021](https://arxiv.org/abs/2411.12021).
- DESI Collaboration (2025), DESI DR2 results II: measurements of baryon acoustic oscillations and cosmological constraints, Physical Review D 112, [arXiv:2503.14738](https://arxiv.org/abs/2503.14738).
- Eisenstein, Hu (1998), Baryonic features in the matter transfer function, Astrophysical Journal 496, 605, [arXiv:astro-ph/9709112](https://arxiv.org/abs/astro-ph/9709112).
- Euclid Collaboration (2026), Euclid First Data Release 1 (DR1): data release overview, [arXiv:2611.16510](https://arxiv.org/abs/2611.16510).
- Foreman-Mackey, Hogg, Lang, Goodman (2013), emcee: the MCMC hammer, PASP 125, 306, [arXiv:1202.3665](https://arxiv.org/abs/1202.3665).
- Kaeonikhom, Assadullahi, Schewtschenko, Wands (2023), Observational constraints on interacting vacuum energy with linear interactions, [arXiv:2210.05363](https://arxiv.org/abs/2210.05363).
- Lewis, Challinor, Lasenby (2000), Efficient computation of CMB anisotropies in closed FRW models (CAMB), Astrophysical Journal 538, 473, [arXiv:astro-ph/9911177](https://arxiv.org/abs/astro-ph/9911177).
- Li, Zhang (2025), Cosmic sign-reversal: non-parametric reconstruction of interacting dark energy with DESI DR2, [arXiv:2506.18477](https://arxiv.org/abs/2506.18477).
- Luu, Qiu, Tye (2025), The lifespan of our universe, JCAP (2025), [arXiv:2506.24011](https://arxiv.org/abs/2506.24011).
- Madau, Dickinson (2014), Cosmic star-formation history, Annual Review of Astronomy and Astrophysics 52, 415, [arXiv:1403.0007](https://arxiv.org/abs/1403.0007).
- Madhavacheril e altri (2024), The Atacama Cosmology Telescope: DR6 gravitational lensing map and cosmological parameters, The Astrophysical Journal 962, 113, [arXiv:2304.05203](https://arxiv.org/abs/2304.05203).
- Martinelli, Hogg, Peirone, Bruni, Wands (2019), Constraints on the interacting vacuum–geodesic CDM scenario, Monthly Notices of the Royal Astronomical Society 488, 3423.
- Mead, Brieden, Tröster, Heymans (2021), HMcode-2020: improved modelling of non-linear cosmological power spectra with baryonic feedback, Monthly Notices of the Royal Astronomical Society 502, 1401, [arXiv:2009.01858](https://arxiv.org/abs/2009.01858).
- Pagano e altri (2020), Reionization optical depth determination from Planck HFI data with ten percent accuracy, Astronomy & Astrophysics 635, A99, [arXiv:1908.09856](https://arxiv.org/abs/1908.09856).
- Planck Collaboration (2020), Planck 2018 results. VI. Cosmological parameters, Astronomy & Astrophysics 641, A6, [arXiv:1807.06209](https://arxiv.org/abs/1807.06209).
- Popovic e altri (2025), The Dark Energy Survey supernova program: a reanalysis of cosmology results and evidence for evolving dark energy with an updated Type Ia supernova calibration (DES-Dovekie), [arXiv:2511.07517](https://arxiv.org/abs/2511.07517).
- Press, Schechter (1974), Formation of galaxies and clusters of galaxies by self-similar gravitational condensation, Astrophysical Journal 187, 425.
- Prince, Dunkley (2019), Data compression in cosmology: a compressed likelihood for Planck data (planck-lite-py), Physical Review D 100, 083502, [arXiv:1909.05869](https://arxiv.org/abs/1909.05869).
- Reischke e altri (2025), KiDS-Legacy: constraining dark energy, neutrino mass, and curvature, Astronomy & Astrophysics 709, A82 (2026), [arXiv:2512.11041](https://arxiv.org/abs/2512.11041).
- Rideout, Sorkin (2000), A classical sequential growth dynamics for causal sets, Physical Review D 61, 024002, [arXiv:gr-qc/9904062](https://arxiv.org/abs/gr-qc/9904062).
- Rosenberg, Gratton, Efstathiou (2022), CMB power spectra and cosmological parameters from Planck PR4 with CamSpec, Monthly Notices of the Royal Astronomical Society 517, 4620, [arXiv:2205.10869](https://arxiv.org/abs/2205.10869).
- Rubin e altri (2025), Union through UNITY: cosmology with 2,000 SNe using a unified Bayesian framework (Union3), Astrophysical Journal, [arXiv:2311.12098](https://arxiv.org/abs/2311.12098).
- Scolnic e altri (2022), The Pantheon+ analysis: the full data set and light-curve release, Astrophysical Journal 938, 113, [arXiv:2112.03863](https://arxiv.org/abs/2112.03863).
- Torrado, Lewis (2021), Cobaya: code for Bayesian analysis of hierarchical physical models, Journal of Cosmology and Astroparticle Physics 05, 057, [arXiv:2005.05290](https://arxiv.org/abs/2005.05290).
- Wands, De-Santiago, Wang (2012), Inhomogeneous vacuum energy, Classical and Quantum Gravity 29, 145017, [arXiv:1203.6776](https://arxiv.org/abs/1203.6776).
- Wright e altri (2025), KiDS-Legacy: cosmological constraints from cosmic shear with the complete Kilo-Degree Survey, Astronomy & Astrophysics 703, A158, [arXiv:2503.19441](https://arxiv.org/abs/2503.19441).

Riferimenti verificati il 15 novembre 2026 (quelli aggiunti nelle versioni 1.3, 1.6 e 1.8 il 2, l'8 e il 18 dicembre 2026) sulle pagine di arXiv, NASA ADS o delle riviste. Le 7 misure di fσ8 sono quelle riassunte da Alam e altri (2021): 6dFGS (Beutler e altri 2012), SDSS MGS, BOSS DR12 e i tre campioni eBOSS DR16 (galassie rosse, galassie a righe di emissione, quasar).

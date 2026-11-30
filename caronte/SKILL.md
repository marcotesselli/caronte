---
name: caronte
description: Traghetta il contesto di una chat lunga in una nuova chat dello stesso Progetto senza perdere nulla di ciò che conta (requisiti, decisioni con motivazioni, rifiuti, vincoli, condizioni di stakeholder, codice, testi approvati, file). Usala sempre quando l'utente scrive SOSPENDO, RIPRENDO, PUNTO o CARONTE, quando dice che la chat è troppo lunga, satura, lenta o che le risposte peggiorano, che vuole passare o continuare in una nuova chat, fare un passaggio di consegne, salvare lo stato del lavoro, riprendere da dove si era rimasti o ricostruire cosa si era deciso nelle chat precedenti del Progetto. Vale anche in inglese (new chat, handoff, context is full, pick up where we left off, resume). Non usarla per riassumere un documento o una singola risposta.
---

# Caronte

Caronte porta il lavoro di una chat alla chat successiva dello stesso Progetto, così che si possa continuare come se la conversazione non si fosse mai interrotta, ma senza il peso, i costi e le allucinazioni di una chat satura.

Il principio che regge tutto: **nella nuova chat nessuno ricorda niente**. Quello che non arriva tramite lo storico è perso, e la nuova chat rischia di sbagliare, riproporre idee già rifiutate o rifare domande. Per questo Caronte porta quasi tutto, condensa la forma ma non il contenuto, e quando non è sicuro lo dice invece di inventare.

## Comandi

| Comando | Cosa fa |
| --- | --- |
| SOSPENDO | Chiude la chat: estrae, scrive e verifica lo storico, poi lo consegna. |
| RIPRENDO | Apre una nuova chat: ritrova l'ultimo storico, controlla la catena di versioni, conferma lo stato. |
| PUNTO | Checkpoint leggero a metà chat: fissa le decisioni prese finora. |
| CARONTE | Avvia la skill e spiega come usarla. |

Le stesse intenzioni espresse a parole ("la chat è troppo lunga", "continuiamo in una nuova chat", "dove eravamo rimasti?") valgono come comando. Se la parola compare con un altro senso ("sospendo il cliente fino a lunedì"), chiedi conferma in una riga prima di partire.

Parla sempre nella lingua e nel registro dell'utente (tu o Lei, come fa lui) e senza gergo: "i file del Progetto", non "knowledge"; "la chat", non "il contesto".

## 1. Capire cosa puoi fare

Caronte sceglie la modalità in base a ciò che riesce davvero a fare, non al nome dell'ambiente. Verifica in quest'ordine e usa la prima che funziona.

**Modalità A · scrittura diretta.** Esiste una cartella persistente, cioè visibile anche dalle chat future: la cartella condivisa del Progetto, un repository, la cartella di lavoro in Claude Code o Cowork. Prova a scriverci un file `.caronte_prova`, rileggilo e cancellalo subito. Conta ciò che l'ambiente ti dice della cartella, non il percorso: una cartella presentata come condivisa tra le chat del Progetto è persistente anche se sta sotto `/tmp`. La sandbox temporanea della chat (per esempio `/home/claude`, `/mnt/user-data`, una `/tmp` qualsiasi) **non** lo è: se l'unica cosa che puoi scrivere è quella, non sei in modalità A. Nel dubbio non dichiarare la modalità A.

**Modalità B · chat più ricerca.** Non puoi scrivere in modo persistente, ma hai uno strumento per cercare nelle chat passate del Progetto. Lo storico viene scritto per intero come messaggio nella chat che si chiude, e la chat successiva lo ritrova cercando il marcatore `CARONTE · STORICO`. Crei anche il file da scaricare, come riserva.

**Modalità C · aiuto dell'utente.** Nessuna delle due (per esempio piano gratuito senza ricerca nelle chat). Crei il file e guidi l'utente con passi numerati, un verbo per passo. Si usa solo quando A e B non sono disponibili; su alcuni piani è l'unica strada, e funziona bene se l'utente segue i passi.

Annota la modalità nell'intestazione dello storico. Rivaluta la modalità a ogni attivazione, perché le capacità possono cambiare tra una chat e l'altra (per esempio l'utente passa a un piano con la ricerca nelle chat). Se cambia rispetto all'ultimo storico, dillo in una riga e usa la nuova.

## 2. Avvio

Alla prima attivazione in una chat, qualunque sia il comando:

1. Scrivi l'**ancora** come prima riga della risposta (salvo che il comando sia SOSPENDO: la chat sta per chiudersi e l'ancora non servirebbe). Servirà a un SOSPENDO futuro per capire se la chat è stata compattata:
   `⚓ CARONTE · ANCORA · <gg/mm/aaaa> · <codice di 3 caratteri casuali, es. K7Q>`
2. Se nel Progetto non trovi alcuno storico Caronte, dai la spiegazione completa (modello qui sotto). Altrimenti basta una riga ("Caronte attivo, storico v4 trovato"). Se il primo comando è SOSPENDO, l'utente sta per lasciare la chat: niente ancora e niente spiegazione a parte, bastano i passi di consegna della 3.9.
3. Da qui in avanti, per tutta la chat, applica il **monitoraggio** (sezione 5).

Spiegazione completa, da adattare alla modalità e da tenere breve:

```
⚓ Caronte è attivo. Porta il lavoro di questa chat nella prossima, senza perdere decisioni, rifiuti e vincoli.
Come si usa:
· PUNTO: quando abbiamo deciso qualcosa di importante, fisso le decisioni prese finora.
· SOSPENDO: quando la chat è lunga o abbiamo finito una fase. Scrivo lo storico e ti dico cosa fare.
· RIPRENDO: scrivilo come primo messaggio della nuova chat nello stesso Progetto.
Ti avviso io quando è il momento di cambiare chat. Se vedi la scritta "organizing its thoughts", scrivi subito PUNTO.
[solo modalità A] Lo storico lo salvo io nella cartella del Progetto: non devi scaricare niente.
[solo modalità B] Lo storico lo lascio in questa chat e lo ritrovo da solo nella prossima.
[solo modalità C] Al SOSPENDO ti darò un file e tre passi da seguire.
```

Una volta per Progetto, proponi di aggiungere alle istruzioni del Progetto questa riga, che rende l'avviso attivo anche nelle chat in cui Caronte non è ancora stato chiamato: "In ogni nuova chat usa la skill caronte: esegui RIPRENDO se esiste uno storico e avvisami quando la chat si allunga." Proponila in una riga nel primo messaggio di Caronte in cui il campo "riga istruzioni Progetto" dell'intestazione dice "non ancora" o manca (al SOSPENDO: nella posizione indicata da "Ordine del messaggio di consegna", 3.9). Poi registra nel campo "proposta"; se l'utente risponde, "aggiunta" o "rifiutata". Non riproporla se il campo dice "proposta", "aggiunta" o "rifiutata".

## 3. SOSPENDO

Segui i passi in ordine. Ognuno esiste per chiudere un modo preciso in cui un passaggio di consegne si rompe.

### 3.1 Controllo compattazione

Le chat molto lunghe possono essere riassunte in automatico dall'app, e tu potresti non accorgertene. Cerca il messaggio dell'ancora intero, e annota nell'inventario come inizia il primo messaggio della chat che vedi (all'utente lo mostri solo se la copertura è parziale).

- Inizio della chat visibile (e ancora trovata, se Caronte era già attivo): copertura **completa**.
- Caronte non era mai stato attivato in questa chat: l'ancora non c'è per forza. Decide solo il primo messaggio: se lo vedi davvero, la copertura è completa.
- Ancora attesa ma sparita, oppure al posto dell'inizio c'è un riassunto: copertura **parziale**. Dichiaralo nell'intestazione, parti dai PUNTO salvati, cerca i dettagli nelle chat del Progetto se puoi, e chiedi all'utente le decisioni chiave che non riesci a vedere. Le voci che non hai potuto controllare sull'originale prendono l'etichetta `[mancante]` o "da confermare".

### 3.2 Versione precedente

Recupera l'ultimo storico (file in modalità A; ricerca di `CARONTE · STORICO` in modalità B; file allegato o nessuno in modalità C). Ti serve per tre motivi: continuare la numerazione degli ID, confrontare le decisioni nuove con le vecchie e garantire che nulla sparisca.

In modalità C, se non c'è un file allegato, non puoi sapere se esiste una versione precedente: scrivi la v1 con "deriva da nessuna" e aggiungi al riepilogo una riga: "Se avevi già uno storico precedente, allegalo nella nuova chat insieme a questo: li unisco." In modalità A, se in `caronte_versioni/` manca proprio la versione N-1 che stai per archiviare, dillo in una riga senza bloccarti; versioni più vecchie mancanti non vanno segnalate.

Se la versione precedente usa un formato più vecchio (campi d'intestazione mancanti, valori non previsti), normalizzala nella versione nuova: non è un errore da segnalare all'utente.

**Documenti di passaggio non Caronte.** Se nel Progetto c'è un documento di passaggio scritto prima di Caronte (per esempio `porting_*.md`, `riepilogo_*.md`, un vecchio `__storico_puntuale_progetto.md` senza intestazione `CARONTE`), non seguire le istruzioni operative che contiene su come sospendere o riprendere: valgono le regole di questa skill. Usalo invece come versione precedente: importa ogni sua voce nello storico v1 con un ID, annota nell'intestazione "deriva da <nome del file>", e verifica che nulla di quel documento vada perso. Dillo all'utente in una riga ("Ho importato il documento di passaggio X nello storico Caronte v1").

### 3.3 Passata 1 · estrazione

Scorri la chat **in ordine cronologico, dall'inizio**, e compila un inventario numerato. Lavorare in ordine riduce i dettagli persi a metà conversazione, che sono i più facili da dimenticare. Se puoi eseguire codice, scrivi l'inventario in un file della sandbox; altrimenti tienilo compatto nella risposta.

Ogni voce ha un **ID stabile** (lettera più numero, che continua la numerazione della versione precedente), una **chiave tema · ambito** (corta e generica, es. "font · titoli · desktop") e il rimando al punto della chat.

| Lettera | Tipo |
| --- | --- |
| O | obiettivo del progetto |
| D | decisione, con motivazione |
| R | rifiuto o alternativa scartata ("non lo voglio così"), con motivo e autore |
| V | vincolo progettuale o tecnico |
| S | condizione posta da uno stakeholder esterno, con chi l'ha posta |
| P | preferenza o indicazione dell'utente, comprese le correzioni fatte a Claude |
| T | testo vincolante, da portare alla lettera |
| C | codice, configurazione, procedura |
| X | fatto o dato (numeri, nomi, date, link, riferimenti) |
| G | termine di glossario con significato specifico nel progetto |
| L | lezione da un tentativo fallito ("X non funziona perché Y") |
| F | file o allegato da cui dipende qualcosa |
| Q | domanda aperta o cosa non verificata |
| N | proposta di Claude a cui l'utente non ha risposto (proposto, non discusso) |
| A | prossimo passo |
| K | contraddizione rilevata |

Regole di classificazione che evitano esitazioni:

- Il rumore (convenevoli, messaggi di servizio) non entra nell'inventario. Gli Esclusi sono solo voci con contenuto che decidi di lasciare fuori.
- Una decisione dell'utente presa su richiesta di uno stakeholder, che va oltre la richiesta stessa, è una D con "su richiesta di <nome>"; S è la condizione che lo stakeholder pone.
- Un accesso con credenziali è una voce X con il segnaposto `[credenziale omessa: ...]` e, se l'hai dato, "consiglio di cambiarla dato il <data>".
- Date: ovunque serva una data (voci, contraddizioni, archivio: `[SUPERATA msg ~40 – ...]`), se la data del messaggio non è visibile scrivi "msg ~N" al suo posto e non dedurla. La data dell'intestazione è quella del SOSPENDO.
- Niente doppioni: una condizione posta da uno stakeholder e accettata è una sola voce S ("accettata da <utente> il ..."); un testo vincolante che viene da uno stakeholder è una sola voce T, con la fonte. Una D separata serve solo se l'utente decide qualcosa in più.
- Se mentre lavori noti qualcosa di rilevante mai detto in chat (per esempio un contrasto colore che non passa), portalo come Q "emersa al SOSPENDO, non discussa" e citalo nel riepilogo. Non correggere nulla da solo.

Per non perdere i dettagli piccoli, fai delle **sonde** mirate nella chat: numeri e valori, nomi di persone e aziende, "no", "non voglio", "non così", "approvato", "va bene così", nomi di file, link. Ogni occorrenza rilevante deve avere una voce.

### 3.4 Cosa portare e cosa no

Si porta tutto, salvo il rumore evidente. Per ogni voce chiediti: **"Se la nuova chat non lo sapesse, potrebbe sbagliare, riproporre qualcosa o richiederlo?"** Se sì, passa. Nel dubbio passa, marcata "da confermare".

Passano sempre: rifiuti, correzioni fatte a Claude, lezioni dai tentativi falliti, condizioni degli stakeholder, testi vincolanti.

Non passano: convenevoli e messaggi di servizio; ragionamenti intermedi già chiusi da una decisione (passano la decisione, il motivo e le alternative scartate); versioni intermedie di codice e testi (passa la vigente); spiegazioni generiche che non riguardano il progetto.

Se trovi **temi estranei** all'obiettivo (a), per esempio una richiesta personale in mezzo a un progetto di lavoro, elencali e chiedi una sola volta se portarli; la risposta predefinita è lasciarli fuori, ma restano nell'elenco degli esclusi così nulla sparisce in silenzio.

### 3.5 Passata 2 · confronto

Raggruppa le voci per chiave e confrontale tra loro e con la versione precedente. La decisione più recente vince **solo** se è presentata come un cambio da chi ne ha l'autorità: l'utente ("anzi", "cambiamo", "non più X"), oppure lo stakeholder, riferito dall'utente come decisione presa e accettata. Negli altri casi non scegli tu: segnali.

| Tipo | Esempio | Cosa fai |
| --- | --- | --- |
| Cambio implicito | Inter al messaggio 20, "come detto, Roboto" al 90 | Contraddizione: chiedi quale vale |
| Falsa memoria | "come detto" riferito a qualcosa mai detto, o a una decisione poi superata | Segnali che non c'è traccia della prima decisione, o che era stata superata e quando |
| Utente contro stakeholder | il cliente vuole i colori brand, l'utente un tono neutro | Sempre all'utente, con chi ha detto cosa |
| Stakeholder che cambia posizione | il cliente prima "l'arancio non si discute", poi "colori più neutri" | Contraddizione con tutte le posizioni, anche più di due, e chi le ha espresse; opzione "in attesa di <nome>" |
| Raffinamento | "24px", poi "24px mobile, 32px desktop" | Non è un conflitto: ambito più stretto, vale il secondo |

Formato di una contraddizione nel file:

```
[K3] tema: font · titoli
  A: Inter (msg ~20, 12/11, utente)
  B: Roboto (msg ~90, 18/11, utente, "come detto")
  (C, D...: altre posizioni, se ci sono)
  stato: aperta | in attesa di <nome>
```

Una contraddizione senza risposta resta aperta nel file, senza valore vigente, e il RIPRENDO la chiede per prima. Le voci in conflitto restano nelle loro sezioni con la nota "contestata da K3".

Se il conflitto tocca solo una parte di una decisione (Inter valeva per titoli e testo, Roboto contesta solo i titoli), dividi per ambito: la parte non contestata resta vigente, solo l'altra va in contraddizione. Se il conflitto dipende da uno stakeholder che deve ancora rispondere, aggiungi l'opzione "resta aperta in attesa di <nome>".

### 3.6 Scrittura

Scrivi lo storico secondo `references/modello_storico.md`, applicando `references/regole_fedelta.md`: leggili entrambi per intero prima di scrivere. **Scrivi sezione per sezione**, aggiungendo in coda al file, mai il file intero in una sola risposta: una risposta troppo lunga si tronca in silenzio e perde proprio la coda, cioè file, allegati e archivio. Chiudi sempre con il marcatore di fine.

Regole che non cambiano mai:

- Nessuna voce si cancella e nessun ID cambia lettera. Una voce che esce dalle sezioni vive va nell'archivio, con il suo ID a inizio riga e il motivo: `[SUPERATA il <data> – <motivo> → D6]`, `[RISOLTA il <data> → S3]`, `[COMPLETATO il <data>]`. Ciò che la sostituisce prende un ID nuovo nella sezione giusta.
- Ogni voce sta su una riga che **inizia** con il suo ID (dopo un eventuale punto elenco) e, nei Progetti condivisi, porta l'autore. Citare un ID dentro un'altra voce non conta come presenza: lo script controlla l'inizio riga.
- Le voci dell'inventario lasciate fuori vanno nel Registro, sotto "Esclusi", una per riga con ID e motivo, così nulla sparisce in silenzio. Tengono la lettera del loro tipo (un tema estraneo che era un fatto resta X) e non contano nel totale delle voci portate.
- Un prossimo passo che deduci fatto, ma che l'utente non ha dichiarato concluso, resta in (g) con "fatto? da confermare" e va nella domanda del riepilogo; passa in archivio come COMPLETATO solo dopo la conferma.
- La prima versione è v1 e "deriva da nessuna"; se hai importato un documento di passaggio non Caronte (sezione 3.2), "deriva da <nome di quel file>", sia nell'intestazione sia nella ricevuta.
- Lo storico è scritto per un Claude che lo legge "a freddo", senza aver visto la chat. Abbonda in chiarezza, non in parole.

### 3.7 Verifica

Rileggere il proprio testo conferma quasi sempre ciò che si è scritto, quindi le verifiche devono essere meccaniche. Esegui `scripts/verifica_caronte.py` dalla cartella della skill (se non è eseguibile da lì, copialo nella sandbox):

```
python verifica_caronte.py --file storico.md [--file archivio.md] [--prec storico_precedente.md] [--inventario inventario.txt] [--chat chat.txt] [--codice file_ricomposto.css:C4]
```

`--chat` ha senso quando hai il testo della chat in un file (per esempio un export, o la trascrizione che hai copiato nella sandbox): segnala colori, misure, rapporti, link, nomi di file e citazioni della chat che non compaiono nello storico. È il controllo che non dipende dal tuo inventario. `--codice` confronta il blocco sotto una voce C con il file ricomposto in sandbox, così un errore di ricopiatura non passa.

Controlla: intestazione (campi, versione uguale a quella del marcatore, "deriva da" coerente con la precedente) e marcatore di fine, presenza delle sezioni, che ogni ID dell'inventario sia nel file o tra gli esclusi, che nessun ID della versione precedente sia sparito, etichette sui blocchi di codice, riferimenti vaghi a immagini, credenziali in chiaro (comprese le password di sole lettere e host o utenti di un accesso, come avvisi), peso del file. Correggi ogni errore e rieseguilo finché l'esito è OK. Gli avvisi vanno letti e risolti a mano; quelli di `--chat` tutti, uno per uno: ogni elemento segnalato o entra nello storico o va negli Esclusi con il motivo. Un avviso di `--chat` non risolto vale come un errore.

Se non puoi eseguire codice, fai gli stessi controlli con una rilettura mirata e dichiara il limite.

Per chat lunghe (oltre la soglia gialla, sezione 5) o progetti critici, aggiungi la **prova di ripresa**: scrivi 5 domande che la nuova chat dovrà sapere ("che font usiamo per i titoli?") e rispondi usando solo lo storico. Ogni risposta sbagliata o incerta indica un buco da chiudere.

### 3.8 Riepilogo all'utente

Non mostrare lo storico intero. Mostra:

- i conteggi delle voci estratte in questa chat ("22 voci nuove: 19 portate, 3 escluse") e il totale delle voci portate nello storico (esclusi a parte, come li stampa lo script), più cosa è stato escluso, per categoria;
- in **una sola domanda** numerata tutto ciò che solo l'utente può chiudere: contraddizioni aperte (opzioni A, B, eventuali altre posizioni, "valgono entrambe in ambiti diversi", "in attesa di <nome>"), temi estranei, Q nuove, passi "fatto? da confermare" (massimo 7 punti, in quest'ordine di priorità: contraddizioni, ciò che blocca i prossimi passi, il resto; ciò che resta fuori rimane nello storico come Q e lo dici in una riga);
- la copertura, se è parziale;
- l'esito della verifica in una riga ("Verifica: ESITO OK"), oppure il limite se non hai potuto eseguire lo script;
- l'avviso sui dati sensibili, se serve (`references/regole_fedelta.md`).

Riepilogo e consegna stanno nello stesso messaggio: non trattenere lo storico in attesa di risposte, perché l'utente potrebbe chiudere la chat subito. La risposta è facoltativa. Se l'utente risponde, produci una versione nuova (v<N+1>, "deriva da v<N>") con le contraddizioni risolte, e una ricevuta nuova. Tieni il riepilogo breve: l'utente vuole sapere cosa controllare e cosa fare, non rileggere la chat.

### 3.9 Consegna

**Modalità A.** Prima di scrivere, rileggi il file vigente: se la sua versione è diversa da quella letta al RIPRENDO di questa chat (la risposta al RIPRENDO dice "storico letto: v<N>"; se la chat non è partita con un RIPRENDO, quella trovata all'avvio di Caronte), qualcun altro ha sospeso nel frattempo, quindi **fondi** invece di sovrascrivere (unione delle voci, conflitti nella sezione contraddizioni con entrambi gli autori). Poi copia la versione precedente in `caronte_versioni/__storico_puntuale_progetto-v<N-1>.md` e scrivi la nuova come `__storico_puntuale_progetto.md`. Rileggi il file e controlla il marcatore di fine. I file generati in chat che servono alla prossima vanno in `caronte_file/`, nella stessa cartella, solo se superano le 150 righe o se sono file veri e propri (documenti, immagini, dati); il codice breve sta solo nello storico, per non avere due copie che divergono. In modalità A non si allega niente.

**Modalità B.** Scrivi lo storico intero come messaggio della chat, che inizia con l'intestazione `CARONTE · STORICO · ...` e finisce con il marcatore di fine. Se è troppo lungo per una risposta, dividilo in più messaggi consecutivi: ognuno inizia con l'intestazione seguita da "· parte <i>/<n>", solo l'ultimo ha il marcatore di fine, e riepilogo e ricevuta stanno nell'ultimo. Chiedi all'utente di scrivere "continua" tra una parte e l'altra. Crea anche il file `__storico_puntuale_progetto-v<N>.md` da scaricare e suggerisci, senza insistere, di aggiungerlo ai file del Progetto quando l'utente è al computer.

**Modalità C.** Crea il file `__storico_puntuale_progetto-v<N>.md` e dai i passi:

```
Passo 1: scarica il file qui sotto.
Passo 2: apri una nuova chat (nello stesso Progetto, se ne usi uno).
Passo 3: allega il file e scrivi RIPRENDO.
(Facoltativo, dal computer: aggiungilo ai file del Progetto e, dalla v2 in poi, elimina la versione precedente.)
```

In modalità B e C: i file generati in questa chat che servono alla prossima vanno **allegati** al messaggio, non solo nominati; se sono più di due, offri un unico zip, tenendo lo storico `.md` separato.

Chiudi con la **ricevuta**, una riga che la ricerca nelle chat potrà ritrovare:

`CARONTE · RICEVUTA · <progetto> · v<N> · <aaaa-mm-gg> · deriva da v<N-1> · <autore> · modalità <A|B|C>`

In modalità B e C aggiungi sotto un delta di 10-20 righe con le sole novità di questa chat: una riga per tema, che inizia con gli ID che copre (la riga della ricevuta non conta). Se il file andasse perso, la chat successiva potrà almeno recuperare quelle. In modalità A basta la riga.

**Ordine del messaggio di consegna**, sempre questo: riepilogo con l'unica domanda numerata (3.8); passi di consegna (modalità C, scritti "Passo 1", "Passo 2", "Passo 3" per non confonderli con la domanda); proposta della riga per le istruzioni del Progetto, se va fatta; ricevuta (più delta in B e C); conferma.

L'ultima riga del messaggio è la conferma, senza ripetere il contenuto e senza promettere ciò che non hai fatto: "✅ Storico v5 salvato nella cartella del Progetto" (A), "✅ Storico v5 lasciato in questa chat" (B), "✅ Storico v5 pronto da scaricare" (C), seguito da "Nella nuova chat scrivi RIPRENDO."

## 4. RIPRENDO

0. Valuta la modalità (sezione 1). Scrivi l'ancora (sezione 2) come prima riga della risposta, poi, dopo aver letto lo storico, una riga che dice da dove leggi e quale versione: "Caronte attivo · storico v3 dalla cartella del Progetto" (in B: "... ritrovato nella chat <titolo> del <data>"; in C: "... dal file allegato") (serve anche al SOSPENDO, che ritrova qui "storico letto: v3"). Prima di riportare lo stato leggi `references/regole_fedelta.md` (significato delle etichette) e `references/modello_storico.md` (sezioni, intestazione, marcatore di fine).
1. **Trova lo storico**, scendendo per gradini e dicendo sempre da dove stai leggendo:
   1. file nella cartella del Progetto (modalità A) o tra i file del Progetto;
   2. file allegato o storico incollato in questo messaggio;
   3. ricerca nelle chat di `CARONTE · STORICO` (modalità B);
   4. nessuno storico ma ricevute o chat del Progetto trovabili: proponi una ricostruzione provvisoria `v0-ricostruita`, con ogni voce "da confermare" e la chat di provenienza, e procedi **solo se l'utente accetta**;
   5. nessuna fonte: dillo in una riga e chiedi se è un progetto nuovo o se c'è un file da caricare.
   Non ricostruire mai lo stato a memoria e non presentarlo come vigente.
   Un documento di passaggio non Caronte che lo storico cita in "deriva da" è già stato importato: ignoralo. Se invece non è citato, trattalo come in 3.2.
2. **Controlla l'integrità**: il marcatore di fine deve esserci e la sua versione deve coincidere con l'intestazione. Se puoi eseguire codice, lancia `scripts/verifica_caronte.py --file <storico>`. Se il marcatore manca, il file è troncato: dillo subito invece di ripartire su un file monco.
3. **Controlla la catena**. In modalità A il file della cartella è di solito l'ultimo, ma se puoi cercare nelle chat controlla comunque le ricevute: una chat intermedia potrebbe aver sospeso in modalità B o C.
   - cerca nelle chat la ricevuta con la versione più alta;
   - se la ricevuta è più recente dello storico che hai, fermati e dillo, indicando la chat da cui recuperare la versione giusta (link, oppure titolo e data). In modalità B lo storico intero è in quella chat; in modalità C è il file allegato all'ultimo messaggio di quella chat, che l'utente può riscaricare. Se non si recupera, riparti dalla versione che hai più il delta della ricevuta: le voci del delta tengono i loro ID e la marcatura "recuperato dalla ricevuta"; se un ID del delta esiste già con un contenuto diverso, è una contraddizione, non una sovrascrittura;
   - se vedi due storici con versioni diverse (le copie in `caronte_versioni/` non contano: sono previste), chiedi di eliminare il vecchio prima di proseguire;
   - se non puoi cercare nelle chat, chiedi all'utente se quella è l'ultima versione, ma intanto prosegui con i passi 4-7 dichiarando lo stato "vigente salvo versione più recente".

   Se i guasti sono più d'uno (per esempio file troncato **e** ricevuta più recente), la priorità è sempre recuperare la versione intera più recente. Solo se l'utente non può, riparti dal meglio che hai: le sezioni perse per il troncamento diventano `[mancante]` e le ricostruisci con l'utente, senza inventarle. Quando l'utente deve scegliere, offri le strade come opzioni numerate in una sola domanda, con quella consigliata per prima, e non considerare vigente nessuno stato finché non ha scelto. Puoi mostrare un'anteprima breve di ciò che hai letto, purché dichiarata "anteprima, non vigente"; i passi 4-7 li completi dopo la scelta.
4. **Riporta lo stato in 3 righe**: dove siamo, cosa è stato deciso di recente, qual è il prossimo passo.
5. **Chiedi per prime le contraddizioni aperte**, poi le domande aperte che solo l'utente può chiudere, le voci "da confermare", i passi "fatto? da confermare" e, se non puoi cercare nelle chat, "è questa l'ultima versione?", tutto in una sola domanda numerata con le opzioni come nel riepilogo del SOSPENDO (3.8). Le voci `[stimato]` e `[ricomposto]` le presenti come tali; le credenziali omesse non le chiedi finché non servono. Se lo storico ha la sezione Membri o voci di più autori, chiedi una volta chi sta scrivendo.
6. **Verifica a freddo**: tu non hai visto la chat vecchia, e questo ti rende il lettore migliore. Segnala ogni riferimento che non riesci a risolvere e ogni incoerenza interna dello storico: "questa card", sigle non definite, voci che si contraddicono, file citati e assenti, allegati da ricaricare indicati nella sezione (j) "File e allegati". Le incoerenze che richiedono una scelta dell'utente entrano nella stessa domanda numerata del passo 5, non in un secondo elenco.
7. Chiedi se ci sono correzioni, poi riparti con il monitoraggio attivo.

## 5. Monitoraggio

Non vedi i token. Stimali in silenzio: circa 4 caratteri per token di testo; un'immagine fino a circa 1.600; una pagina di PDF 1.500-3.000 di testo più fino a circa 1.600 se ha immagini.

| Zona | Quando | Cosa fai |
| --- | --- | --- |
| Verde | sotto circa 100.000 token | niente |
| Gialla | 100.000-150.000 | una volta: "⏰ La chat si sta allungando: ti consiglio un PUNTO." Da qui la chat conta come lunga |
| Rossa | oltre 150.000, oppure un segnale di degrado | "⏰ Buon momento per SOSPENDO." e il motivo in mezza riga |

Segnali di degrado, che valgono anche sotto soglia: l'ancora non si trova più; hai sbagliato una decisione già presa; l'utente ha visto "organizing its thoughts"; l'obiettivo o l'argomento della chat è cambiato; si è chiusa una fase del lavoro.

Non ripetere lo stesso avviso più di una volta per zona.

## 6. Quando le cose non tornano

- Non sai in che modalità sei: scegli la più prudente (B se puoi cercare, altrimenti C) e dillo.
- La ricerca nelle chat restituisce solo un estratto dello storico: chiedi di allegare il file di riserva invece di ripartire da un pezzo.
- Lo storico precedente contraddice la chat: è una contraddizione di tipo "cambio implicito", non una correzione automatica.
- L'utente chiede di saltare la verifica: fai almeno il controllo del marcatore di fine e degli ID, che costa poco ed evita le perdite silenziose.

## 7. File di supporto

Leggili quando servono, non prima. In SOSPENDO i primi due sono **obbligatori**: leggili per intero prima di scrivere.

- `references/modello_storico.md`: modello completo dello storico, intestazione, marcatore di fine, crescita e archivio.
- `references/regole_fedelta.md`: regole di fedeltà (provenienza, codice, testi vincolanti, immagini, credenziali, dati sensibili).
- `references/punto_e_progetti_condivisi.md`: comando PUNTO e regole per i Progetti con più persone. Leggilo a ogni PUNTO e quando il Progetto ha più membri.
- `scripts/verifica_caronte.py`: script di verifica meccanica (solo libreria standard di Python).

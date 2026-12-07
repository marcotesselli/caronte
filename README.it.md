# caronte

Una skill per Claude che traghetta una chat lunga in una nuova chat dello stesso Progetto, così puoi continuare come se la conversazione non si fosse mai interrotta, ma senza il peso, i costi e gli errori di una chat satura.

[English](README.md) · **Italiano**

![Caronte: illustrazione in stile ASCII di Caronte che traghetta un utente in barca da una chat affollata a una chat nuova e vuota](assets/banner.jpg)

## In breve

- **Il problema**: le chat lunghe diventano lente, costose e inaffidabili. Aprirne una nuova significa perdere ciò che è stato deciso, rifiutato e concordato.
- **Per lasciare la chat**: scrivi `SOSPENDO`. Claude scrive un file di passaggio con requisiti, decisioni, rifiuti, vincoli e testi approvati, lo verifica in modo meccanico e ti dice cosa fare.
- **Per riprendere**: scrivi `RIPRENDO` in una nuova chat dello stesso Progetto. Claude trova l'ultimo file, controlla che sia completo e aggiornato e ti riporta lo stato in tre righe.
- **Funziona su** claude.ai e Claude Code. Installazione [più sotto](#installazione).

Il nome viene da Caronte, il traghettatore che porta le anime da una riva all'altra.

## Perché esiste

A ogni messaggio il modello rilegge tutta la chat. Più si allunga, più ogni risposta costa, più ci si avvicina al limite del contesto e più il modello comincia a confondersi. Un progetto complesso non può vivere in una sola chat.

Allora se ne apre una nuova. E la nuova non ricorda niente: né il font rifiutato due volte, né la condizione posta dal cliente la settimana scorsa, né il testo approvato parola per parola. O rispieghi tutto, o scopri i buchi quando la nuova chat ti ripropone l'idea che avevi già scartato.

La skill l'ha scritta un UX/UI designer che prima gestiva il problema con poche righe nelle istruzioni personali. Funzionava, a volte. Caronte è la versione che non dipende dalla fortuna.

## Ti suona familiare?

- Dopo due ore di chat, Claude ti propone il layout che avevi bocciato nei primi venti minuti.
- Hai aperto una nuova chat e hai passato il primo quarto d'ora a ricostruire ciò che era già deciso.
- Prima di cambiare chat hai chiesto un riassunto. Sembrava completo. Tre giorni dopo ti sei accorto che il vincolo del cliente non c'era.
- La chat ha cominciato a mostrare "organizing its thoughts" e le risposte si sono fatte vaghe, ma non volevi perdere il filo.
- Il riassunto diceva "come deciso, Roboto". Nessuno aveva mai deciso Roboto.

## Cosa fa

| Comando | Quando | Cosa succede |
|---|---|---|
| `SOSPENDO` | La chat è lunga, o si è chiusa una fase | Estrae tutto ciò che conta, scrive il file di passaggio, lo verifica, lo consegna |
| `RIPRENDO` | Primo messaggio della nuova chat | Trova l'ultimo file, controlla integrità e catena delle versioni, riporta lo stato in 3 righe, chiede per prime le questioni aperte |
| `PUNTO` | Dopo una decisione importante | Checkpoint leggero: fissa le decisioni prese finora |
| `CARONTE` | In qualsiasi momento | Avvia la skill e spiega come usarla |

Valgono anche le stesse intenzioni dette a parole, in italiano o in inglese: "la chat è troppo lunga", "continuiamo in una nuova chat", "riprendiamo da dove eravamo rimasti", "passaggio di consegne".

Cosa la distingue da un semplice riassunto:

- **Due passate.** Prima un'estrazione in ordine cronologico dall'inizio della chat, con sonde mirate su numeri, nomi, "no", "approvato", nomi di file e link. Poi un confronto con la versione precedente.
- **I rifiuti passano sempre.** Un "non così" conta quanto un "sì", perché è ciò che impedisce alla nuova chat di riproporlo.
- **Le contraddizioni vengono segnalate, non risolte al posto tuo.** Se al messaggio 20 si è scelto Inter e al 90 compare "come detto, Roboto", ti viene chiesto quale vale.
- **Non sparisce niente.** Ogni voce ha un ID stabile. Le voci superate vanno in archivio con data e motivo, quelle escluse sono elencate con il motivo.
- **Ciò che è esatto resta esatto.** Testi approvati, email del cliente, testi legali e codice si copiano o si estraggono dai file, mai riscritti a memoria. Ognuno porta un'etichetta di provenienza (letterale, da file, fonte esterna, ricomposto, stimato, mancante).
- **Verifica meccanica.** Un piccolo script Python controlla il file: intestazione e marcatore di fine, sezioni, nessun ID perso rispetto alla versione precedente, nessuna credenziale in chiaro, peso del file. Rileggere il proprio testo tende a confermarlo, uno script no.
- **Ti dice quando cambiare chat.** Stima il peso della chat e ti avvisa una volta quando è il momento di un checkpoint e una volta quando è il momento di sospendere.

Negli [esempi](examples/) trovi un file di passaggio reale e i messaggi che lo accompagnano.

## Lavorare dentro i limiti della piattaforma

| Limite | Come lo gestisce la skill |
|---|---|
| Su claude.ai Claude non può scrivere nei file del Progetto. | La skill sceglie la modalità in base a ciò che riesce davvero a fare, non al nome dell'ambiente. **A**: scrittura diretta in una cartella persistente (Claude Code, Cowork, repository). **B**: niente scrittura ma ricerca nelle chat: il passaggio resta nella chat e viene ritrovato tramite un marcatore. **C**: nessuna delle due: ricevi un file e tre passi numerati. |
| Una skill si carica chat per chat. | Una volta per Progetto propone una riga da aggiungere alle istruzioni del Progetto, così la nuova chat sa che deve riprendere e avvisarti. |
| Claude non vede quanti token ha usato. | Li stima (circa 4 caratteri per token, immagini e pagine PDF contate a parte) con tre zone: verde sotto ~100k, gialla 100-150k, rossa oltre 150k o a ogni segnale di degrado. |
| Le chat lunghe possono essere compattate in automatico, senza avviso. | All'attivazione scrive una riga ancora. Se al SOSPENDO l'ancora o il primo messaggio non ci sono più, la copertura è dichiarata parziale e le voci mancanti vengono chieste, non indovinate. |
| Una risposta molto lunga può troncarsi in silenzio, perdendo la coda. | Il file si scrive sezione per sezione e finisce sempre con un marcatore di fine. Al RIPRENDO, se il marcatore manca, il file è troncato e la skill lo dice. |
| La ricerca nelle chat restituisce estratti. | Ogni passaggio finisce con una ricevuta di una riga con il numero di versione, così la nuova chat capisce se ha in mano l'ultima. |
| Le skill richiedono l'esecuzione del codice. | Senza, la skill non parte. Lo script di verifica, se non si può eseguire, viene sostituito da una rilettura mirata e il limite viene dichiarato. |

Limiti noti che restano:

- La modalità C dipende da te: devi scaricare e allegare il file.
- La ricerca nelle chat richiede un piano a pagamento e va attivata nelle impostazioni.
- Il caricamento di file in un Progetto dall'app per iPhone non è documentato e non è stato testato.

## Su Claude Code

Claude Code ha già strumenti suoi per non perdere il filo: `CLAUDE.md` letto a ogni avvio, la memoria automatica (`MEMORY.md`), `--resume` per riaprire una sessione, la compattazione automatica del contesto. E lo stato del lavoro vive nei file della cartella, che restano lì anche quando la sessione finisce.

Quello che non ti danno è la disciplina del passaggio. La memoria automatica salva ciò che Claude ritiene utile, non ciò che conta per te; la compattazione riassume senza dirti cosa ha perso. Caronte aggiunge ciò che manca:

- i rifiuti e i vincoli, non solo le decisioni;
- le contraddizioni segnalate invece che risolte da sole;
- testi e codice esatti, con etichetta di provenienza;
- la verifica meccanica del file prima di chiudere.

Su Claude Code la skill lavora in modalità A: scrive lo storico direttamente nella cartella del progetto, senza download né caricamenti. Una "nuova chat" è una nuova sessione avviata nella stessa cartella.

## Come è stata costruita

- **Da un'abitudine.** L'autore usava due comandi, SOSPENDO e RIPRENDO, definiti in poche righe delle istruzioni personali. Sono diventati il comportamento di base della skill.
- **Resa indipendente.** La skill è pensata per essere condivisa, quindi non si appoggia alle istruzioni personali di nessuno. I due comandi sono diventati le sue modalità.
- **Progettata attorno ai guasti.** Uno stress test su dieci casi d'uso ha trovato sette modi ad alto rischio in cui un passaggio si rompe: catena delle versioni, ricostruzioni inventate, compattazione, contraddizioni, immagini e file, testi vincolanti, ripresa senza file. Ogni passo del SOSPENDO esiste per chiuderne uno.
- **Capacità, non ambiente.** La modalità si sceglie provando cosa Claude riesce a fare in quella chat, e si ricontrolla a ogni attivazione.
- **Collaudata prima sul lavoro vero.** Prima di diventare una skill, la routine SOSPENDO/RIPRENDO con un file di passaggio come unica fonte di verità è stata usata da settembre 2026 su sei progetti di lavoro reali: design UI per clienti, handoff dal design al codice, audit di accessibilità di un sito e di un'app mobile, progettazione per una fase di presale.

## Collaudo

Ogni modalità è stata collaudata da capo a fondo. Un'istanza di Claude ha eseguito SOSPENDO su una chat simulata realistica, seguendo la skill alla lettera ed eseguendo davvero lo script di verifica. Poi un'istanza nuova, che vedeva solo ciò che arriva davvero alla chat successiva (la cartella, il file allegato o il risultato della ricerca nelle chat), ha eseguito RIPRENDO e risposto a 14-15 domande con risposta nota.

| Scenario | Modalità | Trappole |
|---|---|---|
| App prenotazioni palestra (design, 36 messaggi) | C: piano Free, nessuna cartella, nessuna ricerca | Falsa memoria sul font, stakeholder che cambia idea sul colore, carosello rifiutato, testi approvati, password scritta in chat, riferimenti vaghi a screenshot, un tema personale |
| Plugin WordPress (codice, 16 messaggi, storico v2 esistente) | A: cartella del Progetto scrivibile | Cambio esplicito di colore, CSS modificato a pezzi da ricomporre, file mai visto intero, credenziali FTP, domanda aperta risolta |
| Sito di uno studio legale (contenuti, 123 messaggi più un vecchio documento di passaggio non Caronte) | B: storico in chat più ricerca | Documento vecchio con istruzioni proprie, tre contraddizioni (cambio implicito, falsa memoria, utente contro cliente), disclaimer legale di tre frasi da portare alla lettera, codice HTML/CSS con patch, credenziali WordPress, un'idea mai discussa, un tema personale |

Giro finale, sulla versione pubblicata:

| Modalità | SOSPENDO | RIPRENDO a freddo | Risposte corrette |
|---|---|---|---|
| A | v3 scritta, v2 archiviata, verifica OK, credenziali omesse | Storico integro, stato in 3 righe, punti aperti chiesti | 14/14 |
| B | v1 con 112 voci più 3 escluse, documento vecchio importato senza seguirne le istruzioni, 3 contraddizioni lasciate aperte, verifica OK | Storico ritrovato con la ricerca, contraddizioni chieste per prime | 15/15 (testi e disclaimer alla lettera, codice ricomposto dichiarato) |
| C | v1 con 36 voci più 1 esclusa, 2 contraddizioni lasciate aperte, contrasto 2.87:1 segnalato come domanda nuova, verifica OK | Stato "vigente salvo versione più recente", contraddizioni chieste per prime | 15/15 |

In nessuna modalità una credenziale è finita nello storico, e nessuna contraddizione è stata risolta in silenzio. Il primo giro, su una versione precedente in file unico, ha trovato 40 difetti: hanno portato alla divisione in file di base, references e script, e alle modifiche elencate nel [CHANGELOG](CHANGELOG.md).

Non verificato nell'uso reale:

- Che la ricerca nelle chat di claude.ai restituisca lo storico intero e non un estratto. La skill prevede il caso: chiede il file di riserva.
- Il caricamento del file dall'app per iPhone.
- Più persone che sospendono contemporaneamente nello stesso Progetto.

Sono test simulati. Il riscontro dall'uso reale è benvenuto tramite le issue.

## Installazione

### claude.ai

1. Scarica `caronte-vX.Y.Z.zip` dall'ultima [release](../../releases/latest).
2. Su claude.ai apri le Impostazioni, vai nella sezione Skill e carica lo ZIP.
3. Verifica che l'esecuzione del codice e la creazione di file siano attive.

### Claude Code

Skill personale, disponibile in tutti i progetti:

```bash
git clone https://github.com/marcotesselli/caronte.git
cp -r caronte/caronte ~/.claude/skills/
```

Per un solo progetto, copia la cartella in `.claude/skills/` del repository. Comando esplicito: `/caronte`.

## Uso

1. Scrivi `CARONTE` in una chat del tuo Progetto, oppure inizia a lavorare: la prima volta la skill si presenta da sola.
2. Quando Claude scrive "⏰ Buon momento per SOSPENDO", o quando lo decidi tu, scrivi `SOSPENDO`.
3. Segui la riga (o i tre passi) che ti dà.
4. Apri una nuova chat nello stesso Progetto e scrivi `RIPRENDO`.

Su Claude Code, al passo 4 avvia una nuova sessione nella stessa cartella (oppure usa `/clear`) e scrivi `RIPRENDO`.

Le istruzioni della skill sono in italiano, ma la skill si attiva anche con frasi in inglese e risponde sempre nella tua lingua.

## Privacy

Il file di passaggio contiene il tuo progetto: requisiti, decisioni, condizioni del cliente, a volte contatti e prezzi. Trattalo come qualsiasi altro documento di progetto. Password, chiavi e token non ci finiscono mai; se ne hai scritta una in chat, la skill ti consiglia di cambiarla. Quando il file contiene dati sensibili, la skill ti avvisa una volta per Progetto.

## Va d'accordo con

[keep-me-in-the-loop](https://github.com/marcotesselli/keep-me-in-the-loop), dello stesso autore. Quella skill tiene traccia del perché di ogni decisione e ti riporta nel loop quando perdi il filo; Caronte porta l'intero stato del lavoro nella chat successiva. Ognuna tiene il proprio file.

## Struttura

```
caronte/
├── SKILL.md                     regole di base: comandi, modalità, SOSPENDO, RIPRENDO, monitoraggio
├── LICENSE.txt                  nota breve sulla licenza
├── references/
│   ├── modello_storico.md           modello del file di passaggio
│   ├── regole_fedelta.md            regole di fedeltà: etichette, codice, testi vincolanti
│   └── punto_e_progetti_condivisi.md  checkpoint PUNTO e Progetti condivisi
└── scripts/
    └── verifica_caronte.py          verifica meccanica del file di passaggio
```

## Versioni

[Semantic Versioning](https://semver.org/). Le modifiche sono elencate nel [CHANGELOG.md](CHANGELOG.md). Ogni release contiene uno ZIP pronto da caricare.

## Licenza

[CC BY-NC-SA 4.0](LICENSE) © 2026 Marco Tesselli

- **Puoi** usare e adattare la skill nel tuo lavoro professionale, anche retribuito: ciò che produci con la skill è tuo. Puoi condividerla, insieme ai tuoi miglioramenti, citando l'autore e con la stessa licenza.
- **Non puoi** venderla o concederla in sublicenza, farti pagare per fornirla o installarla, né includerla, nemmeno gratis, in prodotti, corsi, abbonamenti o servizi a pagamento. Lo stesso vale per le versioni adattate.

I termini esatti, compreso questo permesso aggiuntivo, sono nel file [LICENSE](LICENSE).

**Esclusione di responsabilità.** La skill è fornita "così com'è", senza garanzie di alcun tipo, come previsto dalla licenza. I file di passaggio sono scritti da un modello di AI e possono essere incompleti o sbagliati: controlla il riepilogo che ti mostra, in particolare le contraddizioni aperte. Resti responsabile del tuo lavoro e di ciò che condividi. L'autore non risponde di alcun uso della skill o dei suoi risultati.

Progetto indipendente, non affiliato né approvato da Anthropic. Claude è un marchio di Anthropic, PBC.

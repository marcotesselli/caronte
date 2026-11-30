# Regole di fedeltà (Caronte)

Il principio: **ciò che deve arrivare identico non si riscrive a memoria**. Si copia, si estrae da un file con il codice, oppure si rimanda alla fonte reale. Se nessuna delle tre è possibile, lo si dichiara. Ogni contenuto non condensato porta un'etichetta di provenienza, così la nuova chat sa quanto fidarsi.

| Etichetta | Significato |
| --- | --- |
| `[letterale]` | copiato da un messaggio della chat, con data |
| `[da file]` | estratto con il codice da un file caricato o generato |
| `[fonte esterna]` | vive fuori (repository, Figma, cartella): passa solo il riferimento |
| `[ricomposto]` | ottenuto applicando modifiche in modo meccanico, da verificare |
| `[stimato]` | dedotto (per esempio letto da un'immagine, o una posizione descritta a parole come "quella a destra" e tradotta da te), mai dichiarato |
| `[mancante]` | esisteva ma non è più visibile: va chiesto |

**Codice.** Classifica ogni file di codice della chat:

| Situazione | Cosa fai | Etichetta |
| --- | --- | --- |
| Vive fuori dalla chat (repository, WordPress, file che l'utente modifica altrove) | Solo riferimento: nome, percorso, cosa è cambiato. In (j): "carica la versione attuale di X" | `[fonte esterna]` |
| Esiste intero nella sandbox | Esportalo come file, non ritrascriverlo | `[da file]` |
| Apparso intero in un messaggio, mai modificato dopo | Copialo da quel messaggio | `[letterale]` |
| Apparso intero, poi modificato a pezzi | Scrivi in sandbox l'ultima versione intera e applica le modifiche una per una come sostituzioni esatte di testo. Al primo testo che non si trova, fermati: passa ultima versione intera più modifiche residue e segnala quale non si applica | `[ricomposto]` |
| Mai apparso intero | Nessun codice: descrivi cosa fa e cosa è cambiato, chiedi il file reale in (j) | `[mancante]` |

Due casi frequenti: una modifica proposta in chat per un file che vive fuori (per esempio una riga da aggiungere) si copia `[letterale]` come modifica, con il nome del file a cui si applica; un file nato in chat che l'utente ha poi copiato sul suo computer si porta nella versione vigente e si annota dove vive ora.

Oltre 150 righe di codice in totale, il codice esce dallo storico e va in un file a parte, citato in (d).

**Testi vincolanti.** Un testo è vincolante se vale almeno una condizione: è stato approvato esplicitamente; viene da terzi ed è citato (email del cliente, clausola, norma, feedback di uno stakeholder); è destinato a uscire così com'è (copy, microcopy, label, alt text, messaggi di errore, testo legale); l'utente ha detto che non si tocca. Nel dubbio, alla lettera. Va in (k) tra virgolette, con fonte, data, stato (approvato, proposto, in negoziazione). Passano alla lettera anche le versioni rifiutate; le altre intermedie vanno in archivio in forma condensata.

**Decisioni visive.** La nuova chat non vede le immagini della chat vecchia, e non capisce "questa card" o "quello a destra": sostituiscili con il nome del componente (lo script li segnala, salvo dentro le citazioni `[letterale]`). Ogni decisione visiva deve reggersi da sola: schermata o componente, proprietà, valore scelto, valore rifiutato, motivo. Esempio: "Dashboard, card KPI: padding interno 24px (non 16px, rifiutato il 12/11 perché troppo denso)." Valori letti da uno screenshot sono `[stimato]`; se esiste un link a Figma, cita link e nome del frame. In (j) elenca solo le immagini da cui dipende una decisione vigente o un rifiuto, con cosa mostravano.

**File e dati generati.** I file della sandbox non sopravvivono alla chat: allegali al SOSPENDO. I numeri chiave passano con valore, unità, fonte (file, colonna, filtro) e metodo in una riga, copiati dall'output del calcolo. I file caricati dall'utente non si esportano: si elencano in (j) come da ricaricare, con il nome esatto.

**Credenziali.** Password, chiavi, token e codici di accesso non entrano mai nello storico, e con loro l'intero accesso (host, utente, password). Al loro posto: `[credenziale omessa: accesso FTP del sito X]`. Se l'utente ha scritto una password in chat, consiglia una volta di cambiarla.

**Dati sensibili.** Se lo storico contiene contatti personali di terzi (email, telefoni, indirizzi), codici fiscali, IBAN, clausole contrattuali, prezzi o offerte riservate, dati sanitari, avvisa una volta per Progetto. Il solo nome e ruolo di un referente non basta a far scattare l'avviso. Testo: "Lo storico contiene dati riservati: è visibile a chi accede al Progetto e resta sui dispositivi dove lo scarichi." Registra l'avviso nell'intestazione, così non si ripete.

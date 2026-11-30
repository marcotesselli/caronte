CARONTE · STORICO · App prenotazioni Palestra Fit&Go · v1 · 2026-11-29 · deriva da nessuna · Giulia · modalità C · copertura completa · avviso dati sensibili: dato · archivio: interno

# Storico puntuale · App prenotazioni Palestra Fit&Go

Nota per chi legge: storico scritto per una chat che non ha visto la chat originale. I riferimenti "msg N" indicano la posizione nella chat del 10/11-29/11/2026. Date note: msg 1 = 10/11/2026, msg 25 = 18/11/2026; i messaggi 2-24 stanno tra le due date, i messaggi 26-36 dopo il 18/11.

## (a) Obiettivo del progetto
- [O1] obiettivo · progetto: progettare l'app mobile di prenotazione corsi della palestra Fit&Go, per ridurre le chiamate in reception per prenotare di almeno -40% entro marzo 2027. (msg 1, Giulia)

## (b) Stato attuale
Fase di design UX/UI dell'MVP. Definiti: flussi dell'MVP, struttura della home (lista verticale per giorno con striscia di 7 giorni), card corso, tab bar, copy del bottone principale e del messaggio di corso pieno, regola di cancellazione. Restano aperti il font dei titoli (K1) e il colore primario (K2), più la questione notifiche push (Q1). Il riferimento visivo vigente è il frame Figma "Home v3" (F2).

Fatti e dati
- [X1] cliente · referente: Fit&Go srl; referente Paolo Ferri, marketing. Le condizioni del cliente arrivano da lui (mail e call). (msg 1)
- [X2] team · ruolo: Giulia, UX designer, conduce il progetto e scrive in chat. (intestazione chat)
- [X3] badge "Pochi posti" · contrasto: testo bianco 12px su #D32F2F ha rapporto 4.98:1, quindi supera AA (soglia 4.5:1 per testo normale). Fonte: calcolo di Claude al msg 13, ricalcolato in sandbox con la formula WCAG della luminanza relativa (4.979:1).
- [X4] staging · accesso: esiste un ambiente di staging; Giulia ha dato in chat il proprio accesso (msg 16). [credenziale omessa: accesso all'ambiente di staging di Giulia]. Se serve, chiederlo di nuovo a Giulia, senza scriverlo nello storico.

Glossario: nessuna voce.

## (c) Decisioni vigenti
- [D1] flussi · MVP: tre flussi: prenotazione corso, cancellazione, lista d'attesa. Proposta di Claude, approvata da Giulia ("Ok ai 3 flussi"). (msg 2-3, tra 10/11 e 18/11, Giulia)
- [D2] lista d'attesa · priorità: priorità bassa, fuori dall'MVP, si fa dopo. Ribadito al msg 18 (per questo il messaggio di corso pieno non la cita, vedi T3 e R2). (msg 3 e 18, Giulia)
- [D3] font · testo: Inter per il testo. Approvato "per ora", quindi provvisorio. Il font dei titoli è conteso, vedi K1. (msg 4-5, Giulia)
- [D4] home · struttura: lista verticale dei corsi filtrabile per giorno, al posto del carosello (rifiutato, R1). (msg 8, Giulia)
- [D5] card corso · padding interno: 24px. Valore precedente 16px [stimato] (letto da Claude sullo screenshot home_v1.png, F1), rifiutato perché troppo stretto. (msg 10-12, Giulia: "Perfetto")
- [D6] card corso · badge "Pochi posti": colore rosso #D32F2F, testo bianco 12px (contrasto ok, X3). Posizione: lato destro della card corso [stimato] (Giulia lo indicava sullo screenshot home_v1.png). Colore precedente non dichiarato. (msg 12-13, Giulia)
- [D7] navigazione · tab bar: 4 voci, in quest'ordine: Home, Prenotazioni, Profilo, Avvisi. (msg 21-22, Giulia)
- [D8] home · filtro giorno: striscia orizzontale di 7 giorni, al posto del date picker nativo iOS (vedi L1). (msg 27-28, dopo il 18/11, Giulia)

## (d) Codice, configurazioni, procedure
Nessuna voce: in questa chat non c'è codice.

## (e) Preferenze e indicazioni
Di progetto
- [P1] colori · preferenza di Giulia: tenere l'arancio del brand, contro la nuova richiesta di colori neutri di Paolo. Non è una decisione: vedi K2. (msg 33, Giulia)

Correzioni fatte a Claude: nessuna.

## (f) Domande aperte e non verificato
Contraddizioni aperte (da chiedere per prime al RIPRENDO)
[K1] tema: font · titoli
  A: Inter (msg 4-5, tra 10/11 e 18/11, proposto da Claude, "va bene per ora" di Giulia)
  B: Roboto (msg 29, dopo il 18/11, Giulia, "come detto")
  nota: nessuna traccia precedente di Roboto nella chat: il "come detto" non trova riscontro (possibile falsa memoria). Claude ha risposto solo "Ok" (msg 30).
  stato: aperta, nessun valore vigente per i titoli
[K2] tema: colore primario · brand
  A: arancio #FF6A13, "non si discute" (msg 6, Paolo via mail, vedi S2 e T1)
  B: colori più neutri, grigio e bianco, "per sembrare più premium" (msg 33, Paolo, vedi S4)
  Giulia preferisce A (P1). Claude ha segnalato la tensione (msg 34); Giulia: "Esatto, vediamo" (msg 35).
  tipo: utente contro stakeholder, e stakeholder che cambia idea
  stato: aperta, nessun valore vigente; va risolta con Paolo

Domande aperte
- [Q1] notifiche push · promemoria: Paolo non ha ancora detto se servono le notifiche push per i promemoria. Da chiedere a Paolo. (msg 31, Giulia)

Proposte di Claude non discusse
- [N1] home · filtri tipo corso: filtri per tipo di corso (yoga, spinning, funzionale) nella lista della home. Aggiunti da Claude (msg 9), Giulia non li ha né confermati né rifiutati. Da confermare.
- [N2] prenotazione ricorrente settimanale: proposta di Claude (msg 20), nessuna risposta di Giulia.

## (g) Prossimi passi in ordine
- [A1] wireframe del flusso di cancellazione (rispettando S3: fino a 2 ore prima). (msg 35, Giulia)
- [A2] test di usabilità della home con 5 utenti, il 03/12/2026. (msg 35, Giulia)
- [A3] consegna del UI kit, a dicembre 2026. (msg 35, Giulia)

## (h) Rifiuti, alternative scartate, lezioni
- [R1] home · carosello corsi in evidenza: proposto da Claude (msg 7), rifiutato da Giulia (msg 8): "Gli utenti non scorrono i caroselli, e rallenta." Non riproporlo.
- [R2] errore corso pieno · versione scartata [letterale] (msg 18, Giulia): "Corso al completo. Vuoi entrare in lista d'attesa?" Scartata da Giulia perché la lista d'attesa non è nell'MVP (D2). Vigente: T3.
- [L1] filtro giorno · date picker nativo iOS: provato in test con 5 utenti, 3 si sono persi. Per questo si è tornati alla striscia orizzontale di 7 giorni (D8). (msg 27, Giulia)

## (i) Vincoli e condizioni di stakeholder
Vincoli progettuali: nessuna voce oltre a quelle sotto.

Condizioni di Paolo Ferri (Fit&Go)
- [S1] logo · posizione: il logo sta sempre in alto a sinistra. (msg 6, Paolo via mail, testo in T1)
- [S2] colore primario · brand: arancio #FF6A13, "non si discute". In conflitto con S4: non vigente finché K2 non è risolta. (msg 6, Paolo via mail, testo in T1)
- [S3] cancellazione · limite: la cancellazione è consentita fino a 2 ore prima dell'inizio del corso. Confermato da Paolo in call il 18/11/2026. (msg 25-26, riportato da Giulia)
- [S4] colori · tono: Paolo ora vorrebbe colori più neutri, grigio e bianco, per sembrare più premium. In conflitto con S2: non vigente finché K2 non è risolta. (msg 33, dopo il 18/11, riportato da Giulia)

## (j) File e allegati
- [F1] home_v1.png: screenshot della home caricato da Giulia (msg 10). Mostrava la card corso con padding interno stretto (circa 16px [stimato]) e, sul lato destro della card, il badge "pochi posti". Da qui dipendono D5 e D6. Da ricaricare: utile (le decisioni sono già descritte per intero; serve solo per controllare la posizione del badge).
- [F2] Figma · file di riferimento [fonte esterna]: https://figma.com/design/AbC123/FitGo-App, frame "Home v3". Vive fuori dalla chat: per lavorare sulla home aprire quel frame o caricarne uno screenshot aggiornato. (msg 32, Giulia)

Nessun file generato in questa chat.

## (k) Testi vincolanti
- [T1] email di Paolo · logo e colore [letterale] (msg 6, tra 10/11 e 18/11, riportata da Giulia), stato: condizione del cliente, ora contestata per il colore (K2):
  "Il logo deve stare sempre in alto a sinistra e il colore primario è il nostro arancio #FF6A13, non si discute."
- [T2] bottone principale · copy [letterale] (msg 14, Giulia), stato: approvato da Paolo, "Non va cambiato":
  "Prenota il tuo posto"
- [T3] messaggio di errore · corso pieno [letterale] (msg 18-19, Giulia), stato: approvato da Giulia (vale per l'MVP, senza lista d'attesa):
  "Corso al completo. Scegli un altro orario."
  Versione rifiutata: vedi R2.

## Registro delle chat
- 10/11/2026 → 29/11/2026 · Giulia · chat 1: impostazione MVP (flussi, home, card corso, tab bar, copy, regola di cancellazione); emerse due contraddizioni (font titoli, colore primario); SOSPENDO e storico v1 in modalità C.

### Esclusi
- [X5] escluso: tema estraneo al progetto (richiesta personale di Giulia di un libro sul design system, msg 23-24). Lasciato fuori in attesa di risposta; si porta solo se Giulia lo chiede.

## Archivio
Nessuna voce.

CARONTE · STORICO · App prenotazioni Palestra Fit&Go · v1 · 2026-11-29 · deriva da nessuna · Giulia · modalità C · copertura completa · avviso dati sensibili: dato · archivio: interno
FINE FILE · CARONTE · v1 · sezioni a-k

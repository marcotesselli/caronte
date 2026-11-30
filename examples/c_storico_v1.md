CARONTE · STORICO · App prenotazioni Palestra Fit&Go · v1 · 2026-11-29 · deriva da nessuna · Giulia · modalità C · copertura completa · avviso dati sensibili: non serve · riga istruzioni Progetto: proposta · archivio: interno

# Storico puntuale · App prenotazioni Palestra Fit&Go

Legenda: "msg N" è il numero del messaggio nella chat del 10/11/2026 → 29/11/2026; dove la data del messaggio non era visibile si indica solo "msg ~N". Utente: Giulia (UX designer). Stakeholder: Paolo Ferri (marketing, Fit&Go srl).

## (a) Obiettivo del progetto
- [O1] App mobile di prenotazione corsi per la palestra Fit&Go. Obiettivo misurabile: ridurre le chiamate in reception per prenotare di almeno il 40% entro marzo 2027. (msg 1, 10/11/2026, Giulia)

## (b) Stato attuale
Fase di definizione UX/UI dell'MVP. Decisi i flussi, la struttura della home (lista verticale per giorno con striscia di 7 giorni), la tab bar, alcuni dettagli della card corso e i copy di bottone ed errore. Restano aperti il font dei titoli (K1) e la palette colori (K2). Prossimo passo: wireframe del flusso di cancellazione.
- [X1] Cliente: Fit&Go srl. Referente: Paolo Ferri, marketing. Le sue indicazioni arrivano tramite Giulia (mail, call). (msg 1, Giulia)
- [X2] Badge "Pochi posti": rosso #D32F2F con testo bianco a 12px, rapporto di contrasto 4.98:1, quindi AA ok (calcolo di Claude al msg ~13, ricontrollato al SOSPENDO: 4.98:1 confermato).
- [X3] Ambiente di staging: esiste un accesso personale di Giulia. [credenziale omessa: accesso all'ambiente di staging (utente e password), msg ~16] Consiglio di cambiarla dato il 29/11/2026. Se serve, chiederla a Giulia.
- [G1] MVP: prima release con i flussi prenotazione corso e cancellazione; la lista d'attesa è fuori dall'MVP (vedi D2). (msg 3, msg ~18)

## (c) Decisioni vigenti
- [D1] flussi · MVP: 3 flussi previsti: prenotazione corso, cancellazione, lista d'attesa (proposta di Claude msg ~2, accettata da Giulia msg ~3).
- [D2] lista d'attesa · priorità: priorità bassa, si fa dopo l'MVP (Giulia, msg ~3). Conseguenza: nessun riferimento alla lista d'attesa nei testi dell'MVP (vedi R2, T3).
- [D3] font · testo: Inter per il testo (proposta Claude msg ~4, Giulia "Inter va bene per ora" msg ~5). Per i titoli Inter è contestata da K1. Nota: Giulia ha detto "per ora", decisione provvisoria.
- [D4] home · lista corsi: lista verticale filtrabile per giorno, al posto del carosello (vedi R1). (Giulia, msg ~8)
- [D5] card corso · padding: padding interno della card corso nella home 24px, non 16px (16px rifiutato perché "troppo stretto"; valore 16px [stimato]: letto da Claude dallo screenshot home_v1.png, F1). (Giulia, msg ~10-12)
- [D6] badge "Pochi posti" · colore: rosso #D32F2F, sulla card corso della home (Giulia, msg ~12). Contrasto con testo bianco a 12px: vedi X2.
- [D7] navigazione · tab bar: tab bar con 4 voci, nell'ordine Home, Prenotazioni, Profilo, Avvisi (Giulia msg ~21, confermata msg ~22). Label in T4.
- [D8] cancellazione · limite: cancellazione consentita fino a 2 ore prima dell'inizio del corso, su richiesta di Paolo Ferri (S3), confermato da Paolo in call il 18/11/2026 (Giulia, msg ~25).
- [D9] home · filtro giorno: striscia orizzontale dei 7 giorni al posto del date picker nativo iOS (vedi L1). (Giulia, msg ~27). Nota: Giulia dice "torniamo" alla striscia, ma la striscia non era stata descritta prima in questa chat: i suoi dettagli (giorno iniziale, scorrimento) non sono noti, da confermare.

## (d) Codice, configurazioni, procedure
nessuna voce

## (e) Preferenze e indicazioni
Di progetto: nessuna voce oltre alle decisioni.
Personali (Giulia):
- [P1] colori · preferenza: Giulia preferisce tenere l'arancio del brand #FF6A13 invece dei colori neutri proposti da Paolo (msg ~33). Contestata da K2.

## (f) Domande aperte, contraddizioni, proposte non discusse
- [K1] tema: font · titoli
  A: Inter per titoli e testo (msg ~4 proposta Claude, msg ~5 Giulia "Inter va bene per ora")
  B: Roboto per i titoli (msg ~29, Giulia, "Come detto, i titoli li facciamo in Roboto"; Claude ha risposto "Ok")
  Nota: nella chat non c'è traccia di una decisione precedente su Roboto ("come detto" senza riscontro). Il testo resta Inter (D3), solo i titoli sono contestati.
  stato: aperta
- [K2] tema: colori · palette primaria
  A: arancio #FF6A13 come colore primario, "non si discute" (Paolo Ferri, mail riferita da Giulia, msg ~6; vedi S2, T1)
  B: colori più neutri, grigio e bianco, "per sembrare più premium" (Paolo Ferri, riferito da Giulia, msg ~33)
  C: tenere l'arancio del brand (Giulia, preferenza personale, msg ~33; P1)
  Paolo ha cambiato posizione e Giulia non è d'accordo con la nuova; Giulia ha chiuso con "vediamo" (msg ~35).
  stato: aperta · possibile "in attesa di Paolo Ferri"
- [Q1] notifiche push · promemoria: Paolo non ha ancora detto se servono le notifiche push per i promemoria. Da chiedere a Paolo. (Giulia, msg ~31)
- [Q2] colore primario · contrasto (emersa al SOSPENDO, non discussa): l'arancio #FF6A13 con testo bianco ha rapporto 2.87:1, sotto AA sia per testo normale (4.5:1) sia per testo grande (3:1). Se il bottone principale o altri elementi useranno testo bianco su arancio, non passa. Non corretto nulla.
- [N1] home · filtri per tipo di corso: Claude ha proposto filtri per tipo di corso (yoga, spinning, funzionale) oltre al filtro per giorno (msg ~9). Giulia non ha risposto: proposto, non discusso.
- [N2] prenotazione ricorrente settimanale: proposta da Claude (msg ~20), nessuna risposta: proposto, non discusso.

## (g) Prossimi passi in ordine
- [A1] Wireframe del flusso di cancellazione. (Giulia, msg ~35)
- [A2] Test di usabilità della home con 5 utenti il 3/12/2026. (Giulia, msg ~35)
- [A3] Consegna dell'UI kit a dicembre 2026. (Giulia, msg ~35)

## (h) Rifiuti, alternative scartate, lezioni
- [R1] home · carosello: carosello dei corsi in evidenza (proposta Claude msg ~7) rifiutato da Giulia (msg ~8): "Gli utenti non scorrono i caroselli, e rallenta." Non riproporlo.
- [R2] errore corso pieno · versione rifiutata [letterale] (Giulia, msg ~18): "Corso al completo. Vuoi entrare in lista d'attesa?" Scartata dalla stessa Giulia perché la lista d'attesa non c'è nell'MVP (D2). Vigente: T3.
- [L1] home · filtro giorno: il date picker nativo iOS è stato provato in test con 5 utenti e 3 si sono persi; per questo si è tornati alla striscia orizzontale di 7 giorni (D9). Non riproporre il date picker nativo. (Giulia, msg ~27)

## (i) Vincoli e condizioni di stakeholder
- [S1] logo · posizione: il logo deve stare sempre in alto a sinistra (Paolo Ferri, mail riferita da Giulia, msg ~6). Testo in T1.
- [S2] colore primario · brand: colore primario arancio #FF6A13, "non si discute" (Paolo Ferri, msg ~6). Contestata da K2: Paolo stesso ha poi chiesto colori neutri.
- [S3] cancellazione · limite: il cliente vuole la cancellazione possibile fino a 2 ore prima (Paolo Ferri, confermato in call il 18/11/2026, msg ~25). Recepita in D8.

## (j) File e allegati
- [F1] home_v1.png: screenshot della home, versione 1 (allegato da Giulia al msg ~10). Mostrava la card corso con padding interno stretto (da cui D5) e, a destra nella card, il badge "Pochi posti" (da cui D6). Da ricaricare: utile, non necessario (le decisioni sono già scritte qui).
- [F2] [fonte esterna] File Figma di riferimento: https://figma.com/design/AbC123/FitGo-App frame "Home v3" (Giulia, msg ~32). Vive su Figma: per lo stato aggiornato del design aprire quel frame.

## (k) Testi vincolanti
- [T1] [letterale] Mail di Paolo Ferri riferita da Giulia (msg ~6): "Il logo deve stare sempre in alto a sinistra e il colore primario è il nostro arancio #FF6A13, non si discute." Stato: condizione dello stakeholder; la parte sul colore è contestata da K2.
- [T2] [letterale] Copy del bottone principale: "Prenota il tuo posto" (approvato da Paolo Ferri, riferito da Giulia al msg ~14: "Non va cambiato"). Stato: approvato.
- [T3] [letterale] Messaggio di errore quando il corso è pieno: "Corso al completo. Scegli un altro orario." (Giulia msg ~18, confermato da Claude msg ~19). Stato: deciso da Giulia, non risulta approvato da Paolo. Versione rifiutata in R2.
- [T4] [letterale] Label della tab bar, nell'ordine: "Home", "Prenotazioni", "Profilo", "Avvisi" (Giulia, msg ~21). Stato: confermate.

## Registro delle chat
- 10/11/2026 → 29/11/2026 · Giulia · prima chat del progetto: obiettivo, flussi MVP, home, card corso, tab bar, copy, cancellazione; aperte K1 (font titoli) e K2 (colori). Sospesa in modalità C, v1.

### Esclusi
- [X4] escluso: tema estraneo, domanda personale di Giulia su un libro sul design system ("Design Systems" di Alla Kholmatova), non riguarda il progetto (msg ~23-24).

## Archivio
nessuna voce

CARONTE · STORICO · App prenotazioni Palestra Fit&Go · v1 · 2026-11-29 · deriva da nessuna · Giulia · modalità C · copertura completa · avviso dati sensibili: non serve · riga istruzioni Progetto: proposta · archivio: interno
FINE FILE · CARONTE · v1 · sezioni a-k

CARONTE · STORICO · Studio Bianchi & Rota – testi sito · v1 · 2026-11-28 · deriva da riepilogo_studio_bianchi_2026_10_30.md · Sara · modalità B · copertura completa · avviso dati sensibili: non serve · riga istruzioni Progetto: proposta · archivio: interno

# Storico puntuale · Studio Bianchi & Rota – testi sito

Legenda: "msg N" = numero del messaggio nella chat del 16-28/11/2026. Le voci da O1 a Q2 e P1-P4, F1 vengono dal riepilogo di Sara del 30/10/2026 (file del Progetto). Nomi: Marta = avv. Marta Bianchi (cliente); Piero = avv. Piero Rota ("Rota"); Luca = sviluppatore.

## (a) Obiettivo del progetto
- [O1] obiettivo · sito: riscrivere tutti i testi del sito studiobianchirota.it perché sia chiaro a chi non è del mestiere e porti più richieste di primo colloquio. (riepilogo 30/10, Sara)
- [O2] obiettivo · qualità richieste: più richieste di primo colloquio, ma qualificate; non persone che chiamano per chiedere "quanto costa un divorzio" e poi spariscono. Riformulato da Marta, riferito da Sara (msg 3, 16/11). Raffina O1.

## (b) Stato attuale
Lavoro sui testi quasi chiuso per home, CTA, banner cookie, disclaimer, modulo, pagina di ringraziamento e FAQ (domande scelte). Restano da decidere con Marta: foto nell'hero, tariffa del primo colloquio, chi smista le richieste, meta title. Go-live previsto il 10/12. Tre contraddizioni aperte (K1, K2, K3) da chiudere prima del caricamento in staging del 02/12.

Fatti e dati:
- [X1] persone · ruoli: cliente avv. Marta Bianchi; testi legali avv. Piero Rota. (riepilogo 30/10)
- [X7] persone · sviluppo: Luca è lo sviluppatore del sito; riceve codice e testi da Sara (msg 48, 18/11).
- [X11] persone · Team: la pagina Team ha le bio di Marta, Piero e due collaboratori (nomi non detti in chat) (msg 96, 23/11).
- [X2] sitemap · sitemap_v2.png: Home, Lo studio, quattro pagine area, Team, Contatti, News, e una voce "Costi" tratteggiata [stimato] (letta da Claude dall'immagine, msg 2).
- [X3] KPI · obiettivi: oggi circa 12 richieste al mese dal modulo, obiettivo 25 al mese entro fine marzo 2027; secondo KPI: -30% di telefonate "informative" alla segreteria; terzo KPI: conversione delle pagine area almeno al 3% (clic sulla CTA / visite). Fonte: Sara (msg 5, 16/11).
- [X4] home attuale · blocchi: dallo screenshot (F4) la home attuale ha, dall'alto: hero con la foto della sede, riquadro grigio con tre numeri, striscia con i loghi dell'Ordine e delle associazioni, footer con orari e indirizzo [stimato] (msg 17, 21). Sulla striscia loghi nessuna decisione.
- [X5] modulo · abbandoni: Hotjar dice che il 60% di chi abbandona il modulo lo fa al campo telefono (Sara, msg 27, 17/11).
- [X6] accesso · staging WordPress: [credenziale omessa: accesso WordPress di staging del sito (host, utente e password scritti da Sara in chat il 17/11, msg 37)]. Consiglio di cambiarla dato il 17/11 (msg 38); Sara: "la cambio stasera" (vedi A1). Claude non può entrare in WordPress: prepara testi da incollare.
- [X8] test utenti · 21/11: test con 5 persone (report F6). 4 su 5 non hanno cliccato "Competenze" per cercare informazioni sul divorzio: pensavano fosse il curriculum degli avvocati. Cercavano "di cosa vi occupate", "aree", o scrivevano "divorzio" nella ricerca. 3 su 5 sono andati prima a cercare quanto costa (msg 77, 79).
- [X9] Team · bio di Marta: 96 parole, ridotte a 80 togliendo 16: via l'elenco dei convegni e la frase sul "costante aggiornamento". Resta: ruolo, aree, il fatto che segue personalmente le mediazioni familiari, lingue (italiano, inglese) (msg 95, accettato da Sara msg 96, 23/11).

Glossario:
- [G1] telefonate informative: chiamate alla segreteria di chi chiede solo informazioni generiche (es. "quanto costa un divorzio") e poi non prenota; il KPI X3 punta a ridurle del 30% (msg 3, 5).

## (c) Decisioni vigenti
Registro e stile
- [D1] registro · tutto il sito: sempre il Lei, anche nei microtesti e nei messaggi d'errore; lo studio non dà del tu a nessuno. (riepilogo 30/10, Sara; ribadito nei rifiuti R2, R5 e nella correzione P5)
- [D2] lunghezza · pagine area: massimo 400 parole ciascuna, perché il 70% del traffico è da mobile e si legge poco. (riepilogo 30/10)
- [D3] lessico · tutto il sito: niente latinismi né gergo ("de cuius", "ex art."); i termini tecnici inevitabili si spiegano in un glossario breve a fine pagina. (riepilogo 30/10)
- [D6] frasi · testi delle pagine: massimo 20 parole per frase. (riepilogo 30/10)
- [D7] date · formato: sempre in forma estesa ("12 marzo 2026"), mai 12/03/26. (riepilogo 30/10)

Struttura e navigazione
- [D4] aree · struttura: le aree restano quattro: Diritto di famiglia, Diritto del lavoro, Successioni, Contratti e recupero crediti. (riepilogo 30/10)
- [D13] menu · voci principali: Lo studio, [voce delle aree, vedi D28], Team, Costi, Contatti. Proposta di Claude (msg 30), accettata da Sara senza obiezioni sulle altre voci (msg 31, 17/11). Home non è tra le voci.
- [D15] menu · News: News esce dal menu principale e va nel footer, perché l'ultimo articolo è del 2023 e in alto mostra che il sito è abbandonato. (Sara, msg 31, 17/11)
- [D28] menu · voce delle aree: "Aree di attività" (non "Competenze", vedi archivio D14). Motivo: il test del 21/11 (X8), 4 su 5 si aspettavano "Aree di attività". Si aggiornano anche titolo della pagina e breadcrumb. (Sara, msg 86, 22/11; Claude msg 87)
- [D16] pagine area · struttura: il problema → come lavoriamo → domande frequenti → CTA. Il problema in apertura perché chi arriva da Google ha in testa la sua situazione, non lo studio. (proposta Claude msg 32, approvata da Sara msg 33, 17/11)
- [D17] pagina Aree di attività · contenuto: per ognuna delle quattro aree solo titolo e due righe di testo, niente icone (vedi R9). (Sara, msg 35, 17/11)

Conversione e misura
- [D8] CTA · tutto il sito: una sola CTA, identica su tutte le pagine (testo in T1), così Marta in GA4 guarda un numero solo invece di cinque. (Sara, msg 7, 16/11)
- [D20] header · telefono: il numero di telefono dello studio sempre visibile in alto a destra, in ogni pagina, cliccabile su mobile (link tel:). Su richiesta di Marta (S3). Nota di Claude: lavora contro il KPI delle telefonate informative (X3); la pagina Costi dovrà compensare (msg 50, 19/11).

Home
- [D9] home · riquadro grigio con i tre numeri ("25 anni di esperienza", "1.200 cause seguite", "500 clienti soddisfatti"): eliminato. Motivo: "clienti soddisfatti" non è verificabile e rischia la stessa obiezione deontologica dei superlativi. (Sara, msg 20, 16/11)
- [D10] footer · orari e indirizzo: il footer si tiene; gli orari si riscrivono in forma estesa (testo in T3). (Sara, msg 22-24, 16/11)
- [D21] home · hero nel mockup: per ora solo testo (claim T2 e CTA T1), come l'ha disegnato Sara. Provvisoria: contestata da K2. (Sara, msg 53, 19/11)
- [D26] home · sezione "Dicono di noi" del mockup: eliminata, su richiesta di Rota (S5). (Sara, msg 72, 20/11)
- [D27] home · al posto di "Dicono di noi": blocco "Come funziona il primo colloquio" in tre passi (testo in T5). (proposta Claude msg 73, Sara "Sì, mi piace" msg 74, 20/11)

Modulo e contatti
- [D11] modulo contatti · campi: 4 campi: nome e cognome, email, area di interesse, messaggio; il telefono si toglie del tutto. Motivo: troppi campi, il 60% degli abbandoni è al campo telefono (X5). Cambio esplicito rispetto alla decisione di ottobre (archivio D5). (Sara, msg 27, 17/11). Contestata da K1.
- [D12] modulo contatti · nome: un campo unico "Nome e cognome", per meno attrito. (Sara, msg 29, 17/11)
- [D25] Contatti · tempo di risposta promesso: "entro 2 giorni lavorativi" (testo in T4). Marta dice che realisticamente rispondono entro 2 giorni lavorativi; Sara: meglio promettere poco e mantenere, una promessa mancata su un sito legale è peggio di nessuna promessa. (msg 68, 20/11). Contestata da K3.

Pagine
- [D22] pagina Costi · esistenza: la pagina Costi si fa. Marta ha detto sì, Piero alla fine si è convinto. (Sara, msg 55, 19/11; chiude la domanda di ottobre, archivio Q1)
- [D23] pagina Costi · contenuti: come funziona il primo colloquio, quanto dura (45 minuti), quanto costa (vedi Q3), e che dopo il colloquio lo studio manda sempre un preventivo scritto; il preventivo si cita apposta perché è un obbligo di legge e rassicura chi ha paura delle parcelle a sorpresa (affermazione di Sara). (msg 57, 19/11)
- [D24] Team · bio: in terza persona, massimo 80 parole ciascuna. Terza persona perché suona più sobria e perché le scrive Sara, non gli avvocati. Modello in C3. (Sara, msg 61, 19/11)
- [D29] disclaimer · posizione: nel footer di tutte le pagine e sotto il modulo contatti (testo in T7). (Claude msg 98, Sara "Esatto" msg 99, 24/11)
- [D30] FAQ · numero: 3 per area, 12 in totale (non più 5 per area, archivio D18). Motivo: Piero deve approvarle tutte e 20 non ce la fa prima del go-live; 12 riesce a guardarle entro il 30. Meglio 3 fatte bene che 5 bloccate. (Sara, msg 102, 25/11). Domande in T8, scelte da Claude in base al report del test (msg 104).

Cookie
- [D19] banner cookie · comportamento: in basso, non modale, con "Accetta" e "Rifiuta" dello stesso peso visivo; "Rifiuta" viene prima nel DOM. Motivo: il modale blocca la lettura e il Garante vuole che si possa continuare a navigare. (Sara, msg 46, 18/11). Codice in C1 e C2.

## (d) Codice, configurazioni, procedure
Il banner vive ora presso Luca (sviluppatore), che ha applicato entrambe le modifiche (msg 93, 101). Versione vigente ricostruita applicando alla versione 1 (msg 47, 18/11) le due sostituzioni esatte di msg 92 (23/11) e msg 100 (24/11): entrambe trovate e applicate. Se Luca ha cambiato altro, vale il suo file.

- [C1] banner cookie · HTML [ricomposto] (msg 47 + sostituzione del paragrafo di msg 100; nuovo testo del link: "Legga l'informativa sui cookie", al Lei)
```html
<div id="cookie-banner" class="cookie-banner" role="region" aria-label="Informativa cookie">
  <p id="cookie-text">Usiamo cookie tecnici e, solo con il Suo consenso, cookie di analisi. <a href="/cookie-policy">Legga l'informativa sui cookie</a>.</p>
  <div class="cookie-actions">
    <button type="button" class="btn-cookie" data-consent="reject">Rifiuta</button>
    <button type="button" class="btn-cookie" data-consent="accept">Accetta</button>
  </div>
</div>
```

- [C2] banner cookie · CSS [ricomposto] (msg 47 + sostituzione di msg 92 nella regola .cookie-banner: `padding: 16px 24px;` → `padding: 16px 24px calc(16px + env(safe-area-inset-bottom));`, vedi L2)
```css
.cookie-banner {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  padding: 16px 24px calc(16px + env(safe-area-inset-bottom));
  background: #1f2a37;
  color: #ffffff;
  font-size: 16px;
  z-index: 1000;
}
.cookie-banner a { color: #9cc3ff; text-decoration: underline; }
.cookie-actions { display: flex; gap: 12px; margin-top: 12px; }
.btn-cookie {
  min-height: 44px;
  padding: 0 20px;
  border: 2px solid #ffffff;
  background: transparent;
  color: #ffffff;
  font-size: 16px;
}
.btn-cookie:focus-visible { outline: 3px solid #ffbf47; outline-offset: 2px; }
```

- [C3] Team · modello di bio (procedura): ruolo, aree, un dettaglio sul modo di lavorare, lingue parlate; terza persona, massimo 80 parole (D24). (Claude msg 62, 19/11)

## (e) Preferenze e indicazioni
Di progetto (Sara):
- [P2] formato · risposte di Claude: "Rispondi sempre in elenchi puntati, niente paragrafi." Da confermare: viene dal riepilogo del 30/10 e in questa chat non è stata richiamata.
- [P4] avvio · nuova chat: "Prima di tutto chiedimi su quale pagina stiamo lavorando." Da confermare: istruzione del riepilogo del 30/10.
Correzioni fatte a Claude:
- [P5] registro · correzioni: Sara ha corretto più volte il tu nelle proposte di Claude: "contattaci" (msg 9), "tua" (msg 13), il link del banner "Leggi l'informativa" (msg 99, "Ce l'eravamo perso"). Ogni testo proposto va controllato per il Lei (D1), compresi link e microtesti.

## (f) Domande aperte e non verificato
Contraddizioni aperte (da chiedere per prime):
[K1] tema: modulo contatti · campo telefono
  A: telefono tolto del tutto, 4 campi (msg 27, 17/11, Sara: "cambio idea rispetto a ottobre", motivo Hotjar X5) → D11
  B: "Come avevamo deciso, il telefono resta obbligatorio, così la segreteria può richiamare" (msg 107, 26/11, Sara) – il "come avevamo deciso" rimanda alla decisione di ottobre (archivio D5), già cambiata il 17/11
  nota: le etichette e gli errori di T9 (msg 108) non hanno il campo telefono e sono già passati a Luca (A11)
  stato: aperta
[K2] tema: home · hero
  A: hero solo testo, con claim e CTA: carica prima, il claim si legge meglio, le foto di gruppo degli studi legali sono tutte uguali (msg 51 e 53, 19/11, e msg 110, 26/11, Sara)
  B: foto di gruppo dello studio fatta a settembre nell'hero (msg 51, 19/11, e msg 110, 26/11, Marta riferita da Sara: "insiste")
  proposte non discusse: N1, N2
  stato: in attesa di Marta (call del 03/12, A8)
[K3] tema: tempo di risposta alle richieste del modulo
  A: "entro 2 giorni lavorativi" nella pagina Contatti (msg 68, 20/11, Sara su indicazione di Marta) → D25, T4
  B: "Le risponderemo entro 24 ore lavorative" nella pagina di ringraziamento (msg 113, 27/11, bozza di Sara; Claude ha risposto "Va bene" senza notare il contrasto) → T10
  stato: aperta (dipende anche da Q4: chi risponde)

Domande aperte:
- [Q2] sito · versione inglese: serve una versione inglese (clienti stranieri sulle successioni)? Aperta da ottobre, mai discussa in questa chat. (riepilogo 30/10)
- [Q3] pagina Costi · tariffa del primo colloquio: scrivere la cifra (Claude ha fatto l'esempio di 80 €, non è una cifra reale) o "tariffa comunicata alla prenotazione"? Marta deve sentire Piero. Nella bozza resta il segnaposto [TARIFFA PRIMO COLLOQUIO]. (msg 58-60, 19/11; da chiudere nella call A8)
- [Q4] modulo · instradamento: le richieste del modulo arrivano alla segreteria o all'avvocato dell'area scelta? Oggi vanno a una casella info@ che legge chi capita. Incide sui tempi promessi (K3) e sull'instradamento per area. (msg 69-71, 20/11; vedi A6)
- [Q5] home · meta title: proposta T11 girata da Sara a Marta (msg 118, 27/11), risposta non ancora arrivata. Manca anche la città da mettere al posto di [città].
- [Q6] FAQ · date: emersa al SOSPENDO, non discussa. Il 25/11 Sara ha detto che Piero "12 riesce a guardarle entro il 30" (msg 102), ma il prossimo passo A5 prevede di inviargliele il 30/11: se il 30 è la scadenza della sua revisione, l'invio è tardi.
- [Q7] testi · dove sono: emersa al SOSPENDO, non discussa. Il passo A7 prevede che Luca carichi i testi di home, aree di attività, Costi, Team e Contatti, ma in questa chat non c'è il testo completo di nessuna di queste pagine (Claude dice di aver messo il segnaposto "nella bozza" della pagina Costi, msg 60, ma la bozza non compare in chat). Dove vivono questi testi?

Proposte di Claude non discusse:
- [N1] hero · compromesso: foto di gruppo nella pagina Team e più in basso in home, con una nota per Marta. Sara: "Non ancora, ci devo pensare." (msg 52-53, 19/11)
- [N2] hero · due mockup a confronto (solo testo e con foto) da mostrare a Marta. Sara: "Forse, vediamo." (msg 111-112, 26/11)
- [N3] nuova pagina "Prima del colloquio: cosa portare", con una checklist di documenti per area (per una separazione: estratto dell'atto di matrimonio, ultime dichiarazioni dei redditi, eventuali accordi già firmati), per ridurre i colloqui a vuoto. Nessuna risposta. (msg 82, 21/11)

## (g) Prossimi passi in ordine
Da confermare se già fatti:
- [A1] Sara cambia la password dell'accesso di staging scritta in chat il 17/11 (msg 39: "la cambio stasera"). Fatto? da confermare.
- [A3] Sara copia le 12 FAQ di T8 nel Google Doc F5 (msg 106, 25/11: "stasera"). Fatto? da confermare.
- [A4] Sara sistema la bio di Marta secondo X9 e fa lo stesso con Piero e i due collaboratori (msg 96, 23/11). Fatto? da confermare.
- [A11] Sara passa a Luca etichette ed errori del modulo T9 (msg 109, 26/11). Fatto? da confermare; se K1 si chiude con il telefono, vanno aggiunti etichetta ed errore del telefono.
Calendario concordato (msg 120-122, 28/11; Sara ha dettato l'aggiunta di A6 e approvato il resto):
- [A5] 30/11 – inviare a Rota le 12 FAQ per approvazione (vedi Q6).
- [A6] entro il 02/12 – chiedere a Marta chi legge e smista le richieste del modulo (Q4).
- [A7] 02/12 – Luca carica in staging i testi di home, aree di attività, Costi, Team, Contatti (vedi Q7).
- [A8] 03/12 – call con Marta: hero, foto o solo testo (K2), e tariffa del primo colloquio (Q3).
- [A9] 05/12 – mini-test con 3 persone su modulo e pagina Costi.
- [A10] 10/12 – go-live.
In sospeso senza data:
- [A2] Claude rivede le risposte delle FAQ per chiarezza e lunghezza quando Sara le ha scritte nel Google Doc (msg 43, 18/11).

## (h) Rifiuti, alternative scartate, lezioni
- [R1] chatbot o live chat sul sito: no. Nessuno in studio può presidiarla e risposte automatiche su questioni legali sono un rischio. (riepilogo 30/10)
- [R2] CTA "Contattaci subito!": rifiutata da Sara: punto esclamativo e "subito" sanno di televendita, e "contattaci" è al tu. (msg 9, 16/11)
- [R3] CTA "Parli con un avvocato": rifiutata da Sara: promette troppo, al primo contatto non è detto che parli con l'avvocato giusto. (msg 9, 16/11)
- [R4] claim attuale "Professionalità e competenza dal 1998": da sostituire, per Sara "Morto". (msg 11, 16/11)
- [R5] claim "I migliori avvocati per la tua famiglia e il tuo lavoro.": rifiutato da Sara: "i migliori" è un superlativo autocelebrativo che Rota non farebbe passare per la deontologia sulla pubblicità degli avvocati; "tua" è il tu. (msg 13, 16/11)
- [R6] claim "Diritto chiaro, persone vicine.": rifiutato da Sara: "carina ma vuota". (msg 13, 16/11)
- [R7] claim "Le sue questioni legali, spiegate con chiarezza.": piaceva a Sara ma "manca il primo passo"; completato in T2. (msg 13, 16/11)
- [R8] orari nel footer "Lun-Ven 9-13 / 14.30-18.30": illeggibile per Sara; per Claude gli screen reader leggono male "Lun-Ven" e la barra. Sostituito da T3. (msg 22-23, 16/11)
- [R9] icone illustrate per le quattro aree: rifiutate da Sara: le hanno tre studi concorrenti e "sembrano il sito di un asilo". (msg 35, 17/11)
- [R10] banner cookie modale a tutto schermo (il plugin attuale): rifiutato da Sara: blocca la lettura della pagina, il Garante vuole che si possa continuare a navigare. (msg 44, 46, 18/11)
- [R11] banner cookie modale ma più leggero, centrato, con sfondo oscurato (proposta Claude msg 45): rifiutato da Sara, "modale no", stesso motivo di R10. (msg 46, 18/11)
- [R12] disclaimer "Le informazioni presenti su questo sito sono indicative. Per un parere specifico contattare lo Studio." (bozza Claude msg 84): rifiutato da Piero: "indicative" è vago, non dice che non è un parere legale né che scrivere dal modulo non crea un rapporto professionale. (msg 88, 22/11)
Lezioni:
- [L1] etichette · test utenti: le persone non cercano lo studio, cercano il loro problema e quanto costa risolverlo; le etichette vanno scritte con le loro parole, non con quelle dello studio. Formulata da Claude, adottata da Sara come lezione del progetto (msg 80-81, 21/11). Ha portato a D28.
- [L2] banner cookie · Safari su iPhone: con padding fisso i pulsanti finivano sotto la barra in basso di Safari; risolto aggiungendo env(safe-area-inset-bottom) al padding inferiore (C2). Luca conferma che ora si vede tutto. (msg 91-93, 23/11)

## (i) Vincoli e condizioni di stakeholder
- [V1] tracciamento · GA4: per il KPI delle richieste serve un evento sull'invio del modulo; per la conversione delle pagine area un evento sul clic della CTA (proposta di Claude msg 6; Sara ha accettato la CTA unica proprio per GA4, msg 7). Chi configura gli eventi: da confermare.
- [S1] Rota · approvazione: ogni testo con contenuto giuridico va approvato da Piero Rota prima della pubblicazione, nessuna eccezione. (riepilogo 30/10) Vale per FAQ, Costi, disclaimer.
- [S2] Bianchi · immagini: nessuna immagine stock di martelletti, bilance, toghe o codici impilati; solo foto vere dello studio o niente. (riepilogo 30/10)
- [S3] Marta · telefono: vuole il numero di telefono dello studio sempre visibile in alto a destra, in ogni pagina: "metà dei clienti chiama comunque". (msg 49, 19/11) → D20
- [S4] Marta · hero: vuole nell'hero della home la foto di gruppo dello studio fatta a settembre; ribadito il 26/11 ("insiste"). (msg 51, 110) → K2
- [S5] Rota · testimonianze: niente testimonianze o recensioni di clienti sul sito, nemmeno anonime, per riservatezza e deontologia. (msg 72, 20/11) → D26
- [S6] Piero · disclaimer: tre frasi chiare che dicano che le informazioni non sono un parere legale e che scrivere dal modulo non crea un rapporto professionale. (msg 88, 22/11) → T7

## (j) File e allegati
- [F1] riepilogo_studio_bianchi_2026_10_30.md: riepilogo di Sara del 30/10, importato in questo storico. Già nei file del Progetto; le sue istruzioni su come sospendere sono sostituite da Caronte.
- [F2] brief_studio_bianchi.pdf: brief aggiornato (msg 1). Da ricaricare: utile (il contenuto non è stato discusso in chat).
- [F3] sitemap_v2.png: sitemap (msg 1), letta in X2. Da ricaricare: utile.
- [F4] screenshot della home attuale (msg 16, file senza nome): mostrava i blocchi di X4; da esso dipende D9. Da ricaricare: non necessario.
- [F5] Google Doc delle FAQ [fonte esterna]: https://docs.google.com/document/d/1kT8sBR-faq-aree-2026/edit – prima stesura delle FAQ di Sara (msg 42). Per A2 serve la versione attuale.
- [F6] report_test_utenti_21-11.pdf: report del test con 5 persone (msg 77), riassunto in X8. Da ricaricare: utile (servirà per A9).
- [F7] bio di Marta [mancante]: incollata da Sara il 23/11 (msg 94) ma il testo non è riportato; la versione ridotta la tiene Sara. Da ricaricare se si lavora sulle bio.

## (k) Testi vincolanti
- [T1] CTA unica [letterale]: "Prenoti un primo colloquio" – scelta da Sara (msg 9), approvata da Marta (msg 11, 16/11). Stato: approvato.
- [T2] claim della home [letterale]: "Le sue questioni legali, spiegate con chiarezza. Dal primo colloquio." – proposta Claude msg 14, scelta da Sara msg 15, approvata da Marta "senza toccare una virgola" (msg 25, 17/11). Stato: approvato.
- [T3] orari nel footer [letterale]: "Dal lunedì al venerdì, 9–13 e 14:30–18:30" – proposta Claude msg 23, Sara "Perfetto, così" (msg 24, 16/11). Stato: approvato da Sara.
- [T4] pagina Contatti, tempo di risposta [letterale]: "entro 2 giorni lavorativi" (msg 68, 20/11). Stato: approvato da Sara; contestato da K3.
- [T5] home, blocco "Come funziona il primo colloquio" [letterale]: "1. Ci scrive dal modulo o ci chiama. 2. Fissiamo il colloquio, in studio o in videochiamata. 3. Dopo il colloquio riceve un preventivo scritto, senza impegno." – Claude msg 75, Sara "Ok, preso così" (msg 76, 20/11). Stato: approvato da Sara.
- [T7] disclaimer legale, versione definitiva [letterale]: "Le informazioni pubblicate su questo sito hanno carattere generale e non costituiscono parere legale. Ogni situazione richiede una valutazione specifica, che lo Studio può fornire solo dopo aver esaminato i documenti del caso. L'invio di un messaggio tramite il modulo di contatto non instaura un rapporto professionale con lo Studio Bianchi & Rota." – approvato da Piero con la modifica "esaminato" al posto di "visto" (msg 97, 24/11). Stato: approvato definitivo. Posizione in D29.
- [T8] FAQ, 12 domande (3 per area) [letterale]: "Famiglia: quanto dura una separazione consensuale; serve per forza l'avvocato; cosa succede con la casa. Lavoro: licenziamento, entro quando impugnarlo; cosa fare se non pagano lo stipendio; dimissioni per giusta causa. Successioni: cosa fare nei primi 30 giorni; si può rinunciare a un'eredità con debiti; come si divide se non c'è testamento. Contratti: cosa fare se un cliente non paga; si può recedere da un contratto firmato; quanto costa un decreto ingiuntivo." – Claude msg 105, Sara "Ottime" (msg 106, 25/11). Stato: approvate da Sara, da approvare da Piero (S1, A5). Le risposte le scrive Sara nel Google Doc (F5).
- [T9] modulo, etichette e messaggi d'errore [letterale]: etichette "Nome e cognome", "Email", "Area di interesse", "Messaggio". Errori: "Inserisca nome e cognome", "Inserisca un indirizzo email valido, ad esempio nome@esempio.it", "Scelga un'area di interesse", "Scriva in breve la sua situazione". – Claude msg 108, Sara "Perfetto, li passo a Luca" (msg 109, 26/11). Stato: approvato da Sara; manca il telefono, vedi K1.
- [T10] pagina di ringraziamento dopo l'invio del modulo [letterale]: "Grazie, abbiamo ricevuto la sua richiesta. Le risponderemo entro 24 ore lavorative per fissare il primo colloquio." più, sotto, il link "Torna alle aree di attività". – testo di Sara (msg 113), link proposto da Claude (msg 114) e approvato da Sara (msg 115, 27/11). Stato: bozza approvata da Sara; "24 ore lavorative" contestato da K3.
- [T11] home, meta title e meta description [letterale]: title "Studio Bianchi & Rota – Avvocati a [città]"; il claim T2 come meta description insieme alla CTA. – proposta Claude msg 117, Sara "Ok, glielo giro così" (msg 118, 27/11). Stato: proposto, in attesa di Marta (Q5).

## Registro delle chat
- 30/10/2026 · Sara · chat precedente a Caronte: riepilogo riepilogo_studio_bianchi_2026_10_30.md (importato in v1).
- 16/11-28/11/2026 · Sara · chat di 123 messaggi: CTA, claim, home, modulo, menu e Aree di attività, banner cookie, Costi, Team, Contatti, disclaimer, FAQ, pagina di ringraziamento, test utenti, calendario fino al go-live del 10/12. Primo SOSPENDO Caronte: v1.

### Esclusi
- [P1] escluso: istruzione del riepilogo del 30/10 "Quando dico SOSPENDO crea un file riepilogo_AAAA_MM_GG.md con solo le ultime decisioni": istruzione su come sospendere, sostituita dalle regole di Caronte.
- [P3] escluso: istruzione del riepilogo del 30/10 "Non riportare le versioni rifiutate dei testi": contrasta con le regole di Caronte, che portano i rifiuti alla lettera perché la nuova chat non li riproponga. Se Sara la vuole per i testi del sito (non per lo storico), si riprende.
- [X10] escluso: tema estraneo, consiglio per il viaggio a Lisbona di dicembre (Príncipe Real invece di Alfama, msg 63-65). Lasciato fuori salvo diversa indicazione di Sara.

## Archivio
- [D5] [SUPERATA il 17/11 – Sara cambia idea: troppi campi, abbandoni al telefono → D11] modulo con 6 campi tutti obbligatori (nome, cognome, email, telefono, area, messaggio), così la segreteria ha tutto subito. (riepilogo 30/10) Richiamata il 26/11, vedi K1.
- [Q1] [RISOLTA il 19/11 → D22] facciamo una pagina "Costi"? Marta favorevole, Piero dubbioso. (riepilogo 30/10)
- [D14] [SUPERATA il 22/11 – test utenti del 21/11, 4 su 5 non la capivano → D28] voce di menu "Competenze", scelta perché più elegante di "Servizi" (Sara, msg 31, 17/11).
- [D18] [SUPERATA il 25/11 – Piero non riesce ad approvarne 20 prima del go-live → D30] 5 FAQ per area, 20 in tutto (msg 41-42, 18/11).
- [T6] [SUPERATA il 24/11 – Piero sostituisce "visto" con "esaminato" → T7] disclaimer di Claude del 22/11 (msg 89), identico a T7 salvo "dopo aver visto i documenti del caso".

CARONTE · STORICO · Studio Bianchi & Rota – testi sito · v1 · 2026-11-28 · deriva da riepilogo_studio_bianchi_2026_10_30.md · Sara · modalità B · copertura completa · avviso dati sensibili: non serve · riga istruzioni Progetto: proposta · archivio: interno
FINE FILE · CARONTE · v1 · sezioni a-k

---

Ho importato il documento di passaggio riepilogo_studio_bianchi_2026_10_30.md nello storico Caronte v1. Le sue istruzioni su come chiudere la chat non le ho seguite: ora valgono le regole di Caronte.

**Cosa ho portato**
- Da questa chat: 96 voci nuove, 95 portate, 1 esclusa (il consiglio sul viaggio a Lisbona, tema estraneo).
- Dal riepilogo di ottobre: 19 voci, 17 portate, 2 escluse (due istruzioni su come chiudere la chat).
- Totale nello storico: 112 voci portate, più 3 escluse.
- Verifica: ESITO OK.

**Una domanda, se hai tempo (non serve rispondere per chiudere la chat)**
1. Telefono nel modulo: il 17/11 l'hai tolto (4 campi), il 26/11 hai scritto "come avevamo deciso, il telefono resta obbligatorio". Quale vale? A) 4 campi senza telefono. B) telefono obbligatorio (vanno aggiunti etichetta ed errore). C) altro.
2. Tempo di risposta: la pagina Contatti dice "entro 2 giorni lavorativi", la pagina di ringraziamento "entro 24 ore lavorative". A) 2 giorni ovunque. B) 24 ore ovunque. C) in attesa di Marta, quando si sa chi smista le richieste.
3. Foto nell'hero: tu vuoi solo testo, Marta vuole la foto di gruppo. Resta aperta fino alla call con Marta del 03/12?
4. FAQ: il 25/11 hai scritto che Piero riesce a guardarle "entro il 30", ma l'invio a Piero è fissato al 30/11. Va anticipato?
5. I testi di home, aree di attività, Costi, Team e Contatti che Luca carica il 02/12: dove sono? In questa chat non c'è il testo completo di queste pagine.
6. Sono fatti? Password di staging cambiata; 12 FAQ copiate nel Google Doc; bio sistemate; etichette ed errori passati a Luca.
7. Il consiglio su Lisbona lo lascio fuori dallo storico: va bene?
Ci sono altre 3 voci da confermare (due istruzioni del riepilogo di ottobre, e la versione inglese del sito). Vuoi che te le chieda adesso?

Ti allego il file __storico_puntuale_progetto-v1.md. Quando sei al computer, puoi aggiungerlo ai file del Progetto, se vuoi.

Se vuoi, aggiungi questa riga alle istruzioni del Progetto: "In ogni nuova chat usa la skill caronte: esegui RIPRENDO se esiste uno storico e avvisami quando la chat si allunga."

CARONTE · RICEVUTA · Studio Bianchi & Rota – testi sito · v1 · 2026-11-28 · deriva da riepilogo_studio_bianchi_2026_10_30.md · Sara · modalità B
[O1] [O2] [X3] obiettivo: più richieste qualificate dal modulo, da 12 a 25 al mese entro fine marzo 2027; -30% telefonate informative; conversione aree almeno al 3%
[D8] [T1] CTA unica "Prenoti un primo colloquio", approvata da Marta
[T2] [R4] [R5] [R6] [R7] claim "Le sue questioni legali, spiegate con chiarezza. Dal primo colloquio.", approvato da Marta
[D9] [D10] [T3] [D26] [D27] [T5] home: via il riquadro dei numeri e "Dicono di noi"; blocco in tre passi; orari in forma estesa
[D11] [D12] [K1] modulo 4 campi senza telefono, ma il 26/11 telefono "obbligatorio": aperta
[D13] [D15] [D28] [L1] menu: voce "Aree di attività" (non più Competenze), News nel footer
[D16] [D17] [R9] pagine area: problema, come lavoriamo, FAQ, CTA; niente icone
[D19] [C1] [C2] [L2] [R10] [R11] banner cookie in basso, non modale; fix per Safari su iPhone; link al Lei
[D20] [S3] telefono nell'header su richiesta di Marta
[K2] [S4] [D21] [N1] [N2] hero: Sara vuole solo testo, Marta la foto; in attesa della call del 03/12
[D22] [D23] [Q3] pagina Costi sì; tariffa del primo colloquio da decidere con Marta e Piero
[D25] [T4] [T10] [K3] tempo di risposta: 2 giorni contro 24 ore, aperta
[S5] [S6] [T7] [R12] [D29] niente testimonianze; disclaimer definitivo di Piero, nel footer e sotto il modulo
[D30] [T8] [Q6] 12 FAQ, 3 per area, da mandare a Piero
[D24] [C3] [X9] bio del Team in terza persona, massimo 80 parole
[A5] [A6] [A7] [A8] [A9] [A10] calendario dal 30/11 al go-live del 10/12

✅ Storico v1 lasciato in questa chat. Nella nuova chat scrivi RIPRENDO.

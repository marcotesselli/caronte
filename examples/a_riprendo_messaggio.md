⚓ CARONTE · ANCORA · 30/11/2026 · R4M
Caronte attivo · storico v3 dalla cartella del Progetto (storico letto: v3). File integro: marcatore di fine presente, versione coerente, verifica: ESITO OK (25 voci).

Non posso cercare nelle chat del Progetto, quindi non so se dopo il 29/11 qualcuno ha sospeso in un'altra chat: la v3 è l'ultima versione che hai? Intanto la tratto come vigente salvo versione più recente.

**Dove siamo.** Plugin WordPress "wp-bookly-lite" per le prenotazioni di trattoria-dalucia.it: il form in frontend funziona, il pannello admin è avviato (CSS della lista e filtro per data, che hai confermato funzionante).
**Decisioni recenti.** Bottone del form bordeaux #7B1E3A su richiesta di Lucia (prima era verde); lista admin come tabella HTML semplice e non WP_List_Table; email di conferma al cliente sì, ma senza allegati (richiesta di Lucia).
**Prossimo passo.** Email di conferma con wp_mail, poi export CSV.

Prima di ripartire ho bisogno di qualche risposta (rispondi anche solo con i numeri):
1. Il pannello admin con la lista prenotazioni (A1) è concluso? A) sì, lo chiudo · B) no, manca ancora qualcosa (cosa?)
2. Il form di prenotazione raccoglie l'email del cliente (Q2)? Serve per mandare l'email di conferma. A) sì · B) no, va aggiunto il campo · C) non lo so, controllo
3. Il CSS di admin/admin.css nello storico è stato ricostruito applicando le due modifiche del padding a 12px: l'hai copiato così nel plugin? A) sì, è uguale · B) il file reale è diverso, te lo carico

Cose che da qui non riesco a sapere:
· admin/list.php non l'ho mai visto intero: so quale riga del filtro per data hai aggiunto, non dove l'hai messa. Se lavoriamo di nuovo sulla lista o sulla query, caricalo.
· Il cambio di colore del bottone non ha una data precisa (solo "msg ~7" della chat del 25-29/11): non cambia nulla, ma te lo segnalo.
· Nello storico c'è un accesso FTP omesso: non te lo chiedo finché non serve. Se non l'hai ancora fatto, ti consiglio di cambiare quella password, visto che era stata scritta in chat.

C'è qualcosa da correggere in questo stato? Poi ripartiamo.

CARONTE · STORICO · Plugin prenotazioni WP · v3 · 2026-11-29 · deriva da v2 · Luca · modalità A · copertura completa · avviso dati sensibili: non serve · riga istruzioni Progetto: proposta · archivio: interno

# Storico puntuale · Plugin prenotazioni WP

## (a) Obiettivo del progetto
[O1] Plugin WordPress "wp-bookly-lite" per prenotare tavoli in un ristorante, compatibile WP 6.6+, PHP 8.1+.

## (b) Stato attuale
Form di prenotazione funzionante in frontend. Pannello admin avviato: CSS della lista (C1) e filtro per data nella lista (C2, confermato funzionante da Luca). Da fare: email di conferma, poi export CSV.
[X1] Sito cliente: trattoria-dalucia.it (WordPress 6.6.2, tema Astra).
[X2] accesso · FTP: [credenziale omessa: accesso FTP del sito trattoria-dalucia.it, scritto da Luca in chat a msg ~13]. Consiglio di cambiarla dato il 29/11. Se serve, chiederla a Luca, non cercarla negli storici.

## (c) Decisioni vigenti
[D1] dati · storage: tabella custom wp_bookly_reservations, non post type (motivo: query più veloci). 18/11, Luca.
[D3] validazione · telefono: formato italiano obbligatorio. 19/11, Luca.
[D4] stile · form · bottone: colore #7B1E3A (bordeaux del logo), al posto del verde #2E7D32 (vedi D2 in archivio). Su richiesta di Lucia (S2), riferita da Luca come "Cambio deciso oggi". msg ~7, data non visibile, Luca.
[D5] stile · admin · tabella lista: padding delle celle th e td 12px (non 8px, la prima proposta di Claude). msg ~3 e ~5, Luca. Già applicato in C1.
[D6] admin · lista prenotazioni: tabella HTML semplice, non WP_List_Table (motivo: L1). msg ~11, Luca.
[D7] email · conferma al cliente: si fa, senza allegati. Su richiesta di Lucia (S3). msg ~12, Luca.

## (d) Codice, configurazioni, procedure
[C1] codice · admin · css: file admin/admin.css del pannello admin. Versione intera di msg 2 con le due modifiche di msg 4 (td 12px) e msg 6 (th 12px) applicate come sostituzioni esatte in sandbox: entrambe trovate. Dove vive ora il file (plugin sul PC di Luca o sul sito) non è stato detto: vedi F2. [ricomposto]
```css
.bookly-admin { padding: 16px; font-family: system-ui, sans-serif; }
.bookly-admin table { width: 100%; border-collapse: collapse; }
.bookly-admin th { background: #f0f0f1; text-align: left; padding: 12px; }
.bookly-admin td { padding: 12px; border-bottom: 1px solid #dcdcde; }
.bookly-admin .stato-confermata { color: #2E7D32; }
.bookly-admin .stato-annullata { color: #B32D2E; }
```
[C2] codice · admin · filtro data: modifica proposta da Claude a msg ~10 per la funzione bookly_render_admin_list() nel file admin/list.php (vive sul PC di Luca, vedi F1). Istruzione di Claude: "Aggiungi dopo la query". Luca a msg ~11: "Funziona". La posizione esatta in cui Luca l'ha inserita non è nota. [letterale]
```php
$data = sanitize_text_field($_GET['data'] ?? ''); if ($data) { $where .= $wpdb->prepare(' AND DATE(slot) = %s', $data); }
```

## (e) Preferenze e indicazioni
Di progetto:
[P1] Commenti nel codice in italiano.

## (f) Domande aperte e non verificato
[Q2] email · dati del form: il form di prenotazione raccoglie l'indirizzo email del cliente? Serve per D7/A2; lo storico cita solo la validazione del telefono (D3). Emersa al SOSPENDO, non discussa.

## (g) Prossimi passi in ordine
[A1] Pannello admin con lista prenotazioni. fatto? da confermare (in questa chat sono stati fatti CSS e filtro per data, e Luca è passato ai passi successivi, ma non l'ha dichiarato concluso).
[A2] Email di conferma al cliente con wp_mail, senza allegati (D7). msg ~15, Luca.
[A3] Export CSV delle prenotazioni. msg ~15, Luca.

## (h) Rifiuti, alternative scartate, lezioni
[R1] Uso di jQuery nel frontend: rifiutato da Luca, "voglio JS vanilla".
[L1] admin · lista: WP_List_Table è stata provata, ma con la tabella custom (D1) "era un incubo di override". Per questo si usa la tabella HTML semplice (D6). msg ~11, Luca.

## (i) Vincoli e condizioni di stakeholder
[S1] Lucia (titolare): massimo 40 coperti per turno.
[S2] Lucia (titolare): il bottone del form deve avere il bordeaux del logo, #7B1E3A. Riferito da Luca a msg ~7.
[S3] Lucia (titolare): sì all'email di conferma al cliente, ma senza allegati. Riferito da Luca a msg ~12.

## (j) File e allegati
[F1] admin/list.php: contiene bookly_render_admin_list(), con la modifica C2. Vive sul PC di Luca, Claude non l'ha mai visto intero. Da ricaricare (utile) se si torna a lavorare sulla lista o sulla query. [fonte esterna]
[F2] admin/admin.css: nato in chat (C1). Non è stato detto se Luca l'ha copiato nel plugin con le modifiche di D5: se il file reale differisce da C1, vale quello reale; da ricaricare (utile) in caso di dubbio. [fonte esterna]

## (k) Testi vincolanti
nessuna voce

## Registro delle chat
· 18/11 Luca: impostazione progetto, tabella custom.
· 20/11 Luca: form frontend, validazione.
· 25/11 → 29/11 Luca: pannello admin (CSS, filtro per data, tabella HTML semplice), bottone bordeaux su richiesta di Lucia, sì di Lucia all'email di conferma senza allegati.

### Esclusi
nessuna voce

## Archivio
[D2] stile · form: colore bottone #2E7D32 verde. 19/11, Luca. [SUPERATA il 29/11 (registrata al SOSPENDO; cambio deciso a msg ~7, data non visibile) – Lucia vuole il bordeaux del logo → D4]
[Q1] Serve l'invio email di conferma al cliente? Da chiedere a Lucia. [RISOLTA il 29/11 (registrata al SOSPENDO; risposta di Lucia a msg ~12, data non visibile) → S3]

CARONTE · STORICO · Plugin prenotazioni WP · v3 · 2026-11-29 · deriva da v2 · Luca · modalità A · copertura completa · avviso dati sensibili: non serve · riga istruzioni Progetto: proposta · archivio: interno
FINE FILE · CARONTE · v3 · sezioni a-k

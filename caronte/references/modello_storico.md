# Modello dello storico (Caronte)

```
CARONTE · STORICO · <progetto> · v<N> · <aaaa-mm-gg> · deriva da <v<N-1>|nessuna> · <autore/i> · modalità <A|B|C> · copertura <completa|parziale> · avviso dati sensibili: <dato|non serve> · riga istruzioni Progetto: <proposta|non ancora> · archivio: <interno|nome del file d'archivio>

# Storico puntuale · <progetto>

## Membri  (solo Progetti condivisi: nome con cui ognuno firma; con una sola persona ometti la sezione)

## (a) Obiettivo del progetto
## (b) Stato attuale            prosa breve, poi fatti e dati [X], glossario [G]
## (c) Decisioni vigenti        [D] con motivazione, data, autore, chiave tema · ambito
## (d) Codice, configurazioni, procedure   [C] con etichetta di provenienza
## (e) Preferenze e indicazioni [P] divise in "di progetto" e "personali (nome)"; correzioni fatte a Claude
## (f) Domande aperte e non verificato     [Q], contraddizioni aperte [K], proposte non discusse [N]
## (g) Prossimi passi in ordine [A]
## (h) Rifiuti, alternative scartate, lezioni   [R] cosa, perché, chi; [L]
## (i) Vincoli e condizioni di stakeholder      [V], [S] con chi le ha poste
## (j) File e allegati          [F] nome, cosa contiene, da ricaricare (necessario/utile) o già nei file del Progetto
## (k) Testi vincolanti         [T] alla lettera, con fonte, data, stato

## Registro delle chat         una riga per chat: data, autore, cosa si è fatto
### Esclusi                    [ID] escluso: motivo, una riga ciascuno
## Archivio                    voci uscite dalle sezioni vive: [ID] [SUPERATA|RISOLTA|COMPLETATO il <data> ...]

CARONTE · STORICO · <progetto> · v<N> · ...   (l'intestazione della prima riga, ripetuta identica)
FINE FILE · CARONTE · v<N> · sezioni a-k
```

L'intestazione si ripete identica subito prima del marcatore di fine: se il file viene letto a pezzi, aumenta la probabilità che la versione si veda.

Campi dell'intestazione:

- `<progetto>`: il nome del Progetto Claude; se non c'è un Progetto, il nome del lavoro.
- `<aaaa-mm-gg>`: la data del SOSPENDO.
- `deriva da`: `v<N-1>`, `nessuna` per la prima, il nome del documento di passaggio importato, oppure `v<N-1> + chat attuale` dopo una fusione.
- `<autore/i>`: chi ha sospeso; nei Progetti condivisi tutti gli autori delle voci nuove.
- `riga istruzioni Progetto`: `non ancora`, `proposta`, `aggiunta` o `rifiutata`.
- `archivio`: `interno` finché Registro e Archivio stanno in questo file, altrimenti il nome del file d'archivio.
- Sezioni vuote: scrivi "nessuna voce", non toglierle.

**Crescita.** Finché il file resta sotto circa 15.000 token (circa 60.000 caratteri), tutto sta in un file. Oltre, sposta il Registro e l'Archivio in `__archivio_progetto.md` (modalità A) o `__archivio_progetto-a<M>.md` (modalità B e C): si aggiorna solo in aggiunta, e lo storico indica nell'intestazione quale archivio è vigente. Lo storico principale deve restare abbastanza corto da essere letto per intero.

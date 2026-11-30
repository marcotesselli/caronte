#!/usr/bin/env python3
"""Verifiche meccaniche di uno storico Caronte. Esito: OK, oppure ERRORI da correggere."""
import argparse, re, sys

FENCE = "`" * 3  # tre apici inversi, scritti così per non chiudere il blocco markdown
LETTERE = "ODRVSPTCXGLFQNAK"
ID_RIGA = re.compile(r"^\s*(?:[-*·•]\s*|\d+[.)]\s*)?\[([" + LETTERE + r"])(\d+)\]", re.M)  # ID a inizio riga = voce
ID_OVUNQUE = re.compile(r"\[([" + LETTERE + r"])(\d+)\]")
SEZ = re.compile(r"^##\s*\(([a-k])\)", re.M)
ETICHETTE = ("[letterale]", "[da file]", "[fonte esterna]", "[ricomposto]", "[stimato]", "[mancante]")
VAGHI = re.compile(r"\b((questa|quella|questo|quello) (card|schermata|immagine|icona|bottone|box|sezione) (qui|lì|li)\b|"
                   r"(quella|quello|questa|questo) (a|in) (sinistra|destra|alto|basso)|"
                   r"come (nello|nel) (screenshot|mockup)|come nell'immagine|nell'immagine (sopra|sotto)|vedi (immagine|screenshot)|"
                   r"this one|that one|in the screenshot|as shown (above|below)|in the image)\b", re.I)
# parola chiave (anche "la password è ...") + valore di almeno 6 caratteri che contiene una cifra o un simbolo
CHIAVI = r"(pass(word|wd)?|pwd|psw|api[_ -]?key|secret|token|bearer|chiave)"
SEGRETI = re.compile(r"(?i)\b" + CHIAVI + r"\b\s*(?:[:=]|è|e'|is)?\s*"
                     r"(?!\[credenziale)(?=\S*[\d!@#$%^&*_])\S{6,}"
                     r"|\bsk-[A-Za-z0-9_-]{8,}|\bAKIA[0-9A-Z]{16}\b|\bgh[pousr]_[A-Za-z0-9]{20,}")
# password di sole lettere: probabile, va controllata a mano
SEGRETI_DUBBI = re.compile(r"(?i)\b(password|pwd|psw)\b\s*(?:[:=]|è|e'|is)\s*(?!\[credenziale)[A-Za-z][A-Za-z-]{7,}")
# host o utente di un accesso: l'intero accesso va omesso
ACCESSI = re.compile(r"(?i)\b(host|server ftp|ftp host|utente|user(name)?|login)\s*[:=]?\s*(?!\[credenziale)(?=\S*[._@\d])\S+")
# elementi concreti della chat da ritrovare nello storico (--chat)
CONCRETI = [re.compile(r"#[0-9A-Fa-f]{6}\b|#[0-9A-Fa-f]{3}\b"),
            re.compile(r"\b\d+(?:[.,]\d+)?\s?(?:px|rem|em|%|ms|s|pt|€|euro|kb|mb|gb)\b", re.I),
            re.compile(r"\b\d+(?:[.,]\d+)?:1\b"),
            re.compile(r"https?://[^\s)\]>\"']+"),
            re.compile(r"\b[\w-]+\.(?:pdf|png|jpe?g|svg|docx?|xlsx?|pptx?|csv|md|fig|zip|css|js|php|html)\b", re.I),
            re.compile(r"“([^”\n]{12,200})”"), re.compile(r"«([^»\n]{12,200})»")]

def citazioni_dritte(testo):
    """Testi tra virgolette dritte, accoppiate in ordine su ogni riga (1ª-2ª, 3ª-4ª...)."""
    for riga in testo.splitlines():
        pezzi = riga.split('"')
        for k in range(1, len(pezzi) - 1, 2):
            if 12 <= len(pezzi[k]) <= 200:
                yield pezzi[k]
CAMPI = ["deriva da", "modalità", "copertura", "avviso dati sensibili", "riga istruzioni Progetto", "archivio"]
VERS = re.compile(r"·\s*v(\d+)\s*·")

def sezione_esclusi(testo):
    m = re.search(r"^###\s*Esclusi.*?$(.*?)(?=^##\s|\Z)", testo, re.M | re.S)
    return m.group(1) if m else ""

def norm(x):
    return re.sub(r"\s+", " ", x.lower()).strip(" .,;:")

def voci(testo):
    return {f"{l}{n}" for l, n in ID_RIGA.findall(testo)}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", action="append", required=True, help="storico (e archivio) della nuova versione; il primo è lo storico")
    ap.add_argument("--prec", action="append", default=[], help="storico (e archivio) della versione precedente")
    ap.add_argument("--inventario", help="inventario della passata 1, una voce per riga con il suo [ID]")
    ap.add_argument("--chat", help="trascrizione o export della chat: segnala valori, link, file e citazioni assenti dallo storico")
    ap.add_argument("--codice", action="append", default=[], help="FILE:ID · il blocco sotto la voce ID deve essere identico al FILE ricomposto in sandbox")
    a = ap.parse_args()
    errori, avvisi = [], []
    testi = {p: open(p, encoding="utf-8").read() for p in a.file}
    principale, tutto = a.file[0], "\n".join(testi.values())
    t = testi[principale]
    righe = [r.strip() for r in t.splitlines() if r.strip()]

    if not righe or not righe[0].startswith("CARONTE · STORICO"):
        errori.append("Manca l'intestazione 'CARONTE · STORICO' in prima riga.")
    if not righe or not righe[-1].startswith("FINE FILE · CARONTE"):
        errori.append("Manca il marcatore di fine: il file potrebbe essere troncato.")
    elif len(righe) < 2 or righe[-2] != righe[0]:
        errori.append("L'intestazione non è ripetuta identica subito prima del marcatore di fine.")
    if righe and righe[0].startswith("CARONTE · STORICO"):
        assenti = [c for c in CAMPI if c + ":" not in righe[0] and c + " " not in righe[0]]
        if assenti:
            errori.append("Intestazione senza i campi: " + ", ".join(assenti) + ".")
        vi = VERS.search(righe[0]); vf = re.search(r"FINE FILE · CARONTE · v(\d+)", righe[-1]) if righe else None
        if vi and vf and vi.group(1) != vf.group(1):
            errori.append(f"Versione dell'intestazione (v{vi.group(1)}) diversa da quella del marcatore di fine (v{vf.group(1)}).")
        if a.prec and vi:
            pr = open(a.prec[0], encoding="utf-8").read().strip().splitlines()
            vp = VERS.search(pr[0]) if pr else None
            if vp and int(vi.group(1)) != int(vp.group(1)) + 1:
                avvisi.append(f"La versione nuova è v{vi.group(1)} ma la precedente è v{vp.group(1)}: atteso v{int(vp.group(1))+1}, salvo fusione.")
            if vp and f"deriva da v{vp.group(1)}" not in righe[0]:
                avvisi.append(f"L'intestazione non dice 'deriva da v{vp.group(1)}'.")
    mancanti = [s for s in "abcdefghijk" if s not in set(SEZ.findall(t))]
    if mancanti:
        errori.append("Sezioni assenti: " + ", ".join(f"({s})" for s in mancanti) + " (se vuote, scrivi 'nessuna voce').")

    presenti = voci(tutto)
    if a.inventario:
        inv = open(a.inventario, encoding="utf-8").read()
        persi = sorted({f"{l}{n}" for l, n in ID_OVUNQUE.findall(inv)} - presenti)
        if persi:
            errori.append("Voci dell'inventario senza una riga propria nello storico, nell'archivio o negli esclusi: " + ", ".join(persi))
    if a.prec:
        vecchi = voci("\n".join(open(p, encoding="utf-8").read() for p in a.prec))
        spariti = sorted(vecchi - presenti)
        if spariti:
            errori.append("Voci della versione precedente sparite (vanno tenute o spostate in archivio): " + ", ".join(spariti))

    for p, testo in testi.items():
        linee = testo.splitlines()
        dentro = False
        for i, r in enumerate(linee):
            if r.strip().startswith(FENCE):
                if not dentro:
                    prima = " ".join(linee[max(0, i - 3):i])
                    if not any(e in prima for e in ETICHETTE):
                        errori.append(f"{p}:{i+1} blocco di codice senza etichetta di provenienza nelle 3 righe sopra.")
                dentro = not dentro
            if VAGHI.search(r) and "[letterale]" not in r:
                avvisi.append(f"{p}:{i+1} riferimento a qualcosa che la nuova chat non vede: {r.strip()[:80]}")
            if SEGRETI.search(r):
                errori.append(f"{p}:{i+1} possibile credenziale in chiaro: sostituiscila con [credenziale omessa: ...].")
            elif SEGRETI_DUBBI.search(r):
                avvisi.append(f"{p}:{i+1} forse una password di sole lettere: controlla a mano.")
            if ACCESSI.search(r):
                avvisi.append(f"{p}:{i+1} host o utente di un accesso: se fa parte di credenziali, ometti l'intero accesso.")

    for spec in a.codice:
        fpath, _, cid = spec.rpartition(":")
        atteso = open(fpath, encoding="utf-8").read().strip()
        linee = t.splitlines()
        pos = next((i for i, r in enumerate(linee) if re.match(r"^\s*(?:[-*·•]\s*)?\[" + re.escape(cid) + r"\]", r)), None)
        if pos is None:
            errori.append(f"--codice: nessuna voce [{cid}] a inizio riga.")
            continue
        ini = next((i for i in range(pos, min(pos + 8, len(linee))) if linee[i].strip().startswith(FENCE)), None)
        fin = next((i for i in range(ini + 1, len(linee)) if linee[i].strip().startswith(FENCE)), None) if ini is not None else None
        if ini is None or fin is None:
            errori.append(f"--codice: nessun blocco di codice sotto [{cid}].")
        elif "\n".join(linee[ini + 1:fin]).strip() != atteso:
            errori.append(f"--codice: il blocco sotto [{cid}] non è identico a {fpath} (errore di ricopiatura).")

    if a.chat:
        chat = open(a.chat, encoding="utf-8").read()
        nt = norm(tutto)
        assenti = []
        trovati = []
        for rx in CONCRETI:
            for m in rx.finditer(chat):
                x = m.group(1) if rx.groups else m.group(0)
                ini = chat.rfind("\n", 0, m.start()) + 1
                fine = chat.find("\n", m.end()); fine = len(chat) if fine < 0 else fine
                riga = chat[ini:fine]
                if not (SEGRETI.search(riga) or SEGRETI_DUBBI.search(riga) or ACCESSI.search(riga)):
                    trovati.append(x)
        trovati += [x for riga in chat.splitlines() if not (SEGRETI.search(riga) or ACCESSI.search(riga))
                    for x in citazioni_dritte(riga)]
        for x in trovati:
            if norm(x) not in nt and x not in assenti and not ACCESSI.search(x):
                assenti.append(x)
        if assenti:
            avvisi.append(f"{len(assenti)} elementi concreti della chat non compaiono nello storico (portali o mettili tra gli Esclusi se non servono): "
                          + " | ".join(a_[:60] for a_ in assenti[:40]) + (" ..." if len(assenti) > 40 else ""))

    token = len(t) // 4
    if token > 15000:
        avvisi.append(f"Storico di circa {token} token: oltre la soglia, sposta Registro e Archivio nel file d'archivio.")
    righe_codice, dentro = 0, False
    for r in t.splitlines():
        if r.strip().startswith(FENCE):
            dentro = not dentro
        elif dentro:
            righe_codice += 1
    if righe_codice > 150:
        avvisi.append(f"{righe_codice} righe di codice nello storico: oltre 150, spostale in un file a parte citato in (d).")

    escluse = voci(sezione_esclusi(t))
    m_arch = re.search(r"^##\s*Archivio.*?$(.*?)(?=^##\s|^CARONTE · STORICO|\Z)", tutto, re.M | re.S)
    archivio = voci(m_arch.group(1)) if m_arch else set()
    vive = presenti - escluse - archivio
    print(f"Voci con ID: {len(presenti)} (vive {len(vive)}, in archivio {len(archivio)}, escluse {len(escluse)}) · token stimati storico: {token}")
    for e in errori: print("ERRORE ·", e)
    for v in avvisi: print("AVVISO ·", v)
    print("ESITO: OK" if not errori else f"ESITO: {len(errori)} ERRORI")
    sys.exit(1 if errori else 0)

if __name__ == "__main__":
    main()

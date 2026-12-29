#!/usr/bin/env python3
"""Unisce export keyword (CSV/TSV) di strumenti diversi in una sola tabella.

Uso:
  python3 unisci_keyword.py semrush=a.csv seozoom=b.csv gsc=c.csv -o keyword.csv
  python3 unisci_keyword.py sistrix@concorrente.it=d.csv semrush=a.csv -o gap.csv

I valori di ogni fonte restano in colonne separate: nessuna media, nessuna stima.
Se una colonna non viene riconosciuta: --colonna seozoom:volume="Nome colonna"
"""
import argparse
import csv
import io
import re
import sys
import unicodedata

FONTI = ("semrush", "seozoom", "sistrix", "ahrefs", "openseo", "ubersuggest",
         "gsc", "planner", "altro")

ALIAS = {
    "keyword": ["keyword", "keywords", "parola chiave", "parole chiave", "query",
                "top queries", "query piu frequenti", "query principali",
                "search term", "termine di ricerca"],
    "volume": ["volume", "search volume", "volume di ricerca", "volume medio",
               "avg monthly searches", "media ricerche mensili", "searches"],
    "difficolta": ["keyword difficulty", "difficulty", "kd", "kd %", "seo difficulty",
                   "difficolta", "keyword difficulty index", "difficolta keyword"],
    "cpc": ["cpc", "cpc usd", "cpc eur", "cost per click"],
    "intento": ["intent", "intents", "search intent", "intento", "intento di ricerca",
                "keyword intents"],
    "posizione": ["position", "posizione", "current position", "posizione media",
                  "average position"],
    "url": ["url", "current url", "landing page", "pagina"],
    "clic": ["clicks", "clic"],
    "impressioni": ["impressions", "impressioni"],
}
# In SISTRIX "Competition" e' la concorrenza organica. Altrove (Planner, Semrush)
# riguarda gli annunci: non va letta come difficolta'.
ALIAS_FONTE = {"sistrix": {"difficolta": ["competition", "concorrenza", "competizione"]}}
NUMERICI = ("volume", "difficolta", "cpc", "posizione", "clic", "impressioni")


def avviso(testo):
    print("AVVISO: " + testo, file=sys.stderr)


def norm_testata(s):
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return " ".join(re.sub(r"[^a-z0-9%]+", " ", s).split())


def norm_keyword(s):
    # Gli accenti restano: "pero" e "però" sono ricerche diverse.
    return " ".join(unicodedata.normalize("NFC", s or "").casefold().split())


def numero(s, intero=False):
    """Numero, intervallo testuale (Planner) oppure None."""
    s = (s or "").replace("\u00a0", " ").strip()
    if not s or s in {"-", "--", "–", "—"} or s.lower() in {"n/a", "na", "null", "none"}:
        return None
    if re.search(r"\d.*\s*[-–—]\s*\d", s):
        return s
    p = re.sub(r"[€$£%\s]", "", s).lower()
    molt = 1
    m = re.fullmatch(r"([\d.,]+)(k|m|mln|mila)", p)
    if m:
        p, molt = m.group(1), 1000 if m.group(2) in ("k", "mila") else 1000000
    if molt == 1 and intero and re.fullmatch(r"\d{1,3}([.,]\d{3})+", p):
        p = re.sub(r"[.,]", "", p)
    elif "," in p and "." in p:
        dec = "," if p.rfind(",") > p.rfind(".") else "."
        p = p.replace("." if dec == "," else ",", "").replace(dec, ".")
    else:
        p = p.replace(",", ".")
    try:
        v = float(p) * molt
    except ValueError:
        return None
    return int(round(v)) if v == int(v) else round(v, 2)


def leggi_testo(percorso):
    with open(percorso, "rb") as f:
        grezzo = f.read()
    if grezzo[:2] == b"PK":
        raise SystemExit(percorso + ": sembra un file Excel. Esportalo in CSV.")
    if grezzo[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return grezzo.decode("utf-16")
    for enc in ("utf-8-sig", "cp1252"):
        try:
            return grezzo.decode(enc)
        except UnicodeDecodeError:
            pass
    return grezzo.decode("latin-1")


def mappa_colonne(riga, fonte, manuali):
    teste = [norm_testata(c) for c in riga]
    trovate = {}
    for campo, alias in ALIAS.items():
        extra = ALIAS_FONTE.get(fonte, {}).get(campo, [])
        voluti = [norm_testata(manuali[campo])] if campo in manuali else alias + extra
        for a in voluti:
            if a in teste:
                trovate[campo] = teste.index(a)
                break
    return trovate


def leggi_export(percorso, fonte, manuali):
    testo = leggi_testo(percorso)
    migliore = None
    for sep in (",", ";", "\t"):
        righe = list(csv.reader(io.StringIO(testo, newline=""), delimiter=sep))
        # Alcuni export (Planner) hanno righe di titolo prima della testata.
        for i, riga in enumerate(righe[:15]):
            col = mappa_colonne(riga, fonte, manuali)
            if "keyword" in col and (migliore is None or len(col) > len(migliore[2])):
                migliore = (righe, i, col)
    if migliore is None:
        raise SystemExit("%s: colonna delle keyword non trovata. Usa "
                         "--colonna %s:keyword=\"Nome colonna\"" % (percorso, fonte))
    righe, i, col = migliore
    for campo in manuali:
        if campo not in col:
            raise SystemExit("%s: colonna \"%s\" non trovata" % (percorso, manuali[campo]))
    ignorate = [c for j, c in enumerate(righe[i]) if c.strip() and j not in col.values()]
    if ignorate:
        avviso("%s: colonne non usate: %s" % (percorso, ", ".join(ignorate)))
    if fonte != "gsc" and "volume" not in col:
        avviso(percorso + ": nessuna colonna volume riconosciuta")
    for riga in righe[i + 1:]:
        dati = {c: riga[j].strip() for c, j in col.items() if j < len(riga)}
        if dati.get("keyword"):
            yield dati


def sicura(v):
    """Evita che Excel esegua come formula un testo proveniente dall'export."""
    return "'" + v if isinstance(v, str) and v[:1] in "=+-@\t\r" and v else v


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("export", nargs="+", metavar="FONTE[@DOMINIO]=FILE")
    ap.add_argument("-o", "--output", required=True)
    ap.add_argument("--colonna", action="append", default=[], metavar="FONTE:CAMPO=NOME")
    ap.add_argument("--principale", help="fonte del volume usata per ordinare")
    a = ap.parse_args()

    manuali = {}
    for c in a.colonna:
        m = re.fullmatch(r"(\w+):(\w+)=(.+)", c)
        if not m or m.group(1) not in FONTI or m.group(2) not in ALIAS:
            ap.error("--colonna non valida: " + c)
        manuali.setdefault(m.group(1), {})[m.group(2)] = m.group(3)

    tabella, colonne, fonti_volume = {}, [], []
    for voce in a.export:
        etichetta, sep, percorso = voce.partition("=")
        fonte, _, dominio = etichetta.lower().partition("@")
        if not sep or not percorso or fonte not in FONTI:
            ap.error("usa FONTE[@DOMINIO]=FILE, con FONTE fra: " + ", ".join(FONTI))
        lette, discordi = 0, 0
        for dati in leggi_export(percorso, fonte, manuali.get(fonte, {})):
            lette += 1
            r = tabella.setdefault(norm_keyword(dati["keyword"]),
                                   {"keyword": dati["keyword"], "_fonti": []})
            if etichetta.lower() not in r["_fonti"]:
                r["_fonti"].append(etichetta.lower())
            for campo, valore in dati.items():
                if campo == "keyword":
                    continue
                if campo in NUMERICI:
                    valore = numero(valore, campo in ("volume", "clic", "impressioni"))
                if valore in (None, ""):
                    continue
                # Posizione e URL dipendono dal sito, le altre metriche dalla fonte.
                del_sito = campo in ("posizione", "url", "clic", "impressioni")
                nome = campo + "_" + (etichetta.lower() if del_sito else fonte)
                if nome not in colonne:
                    colonne.append(nome)
                if campo == "volume" and fonte not in fonti_volume:
                    fonti_volume.append(fonte)
                if nome not in r:
                    r[nome] = valore
                elif campo == "posizione" and isinstance(valore, (int, float)) \
                        and isinstance(r[nome], (int, float)) and valore < r[nome]:
                    r[nome] = valore
                    if dati.get("url"):
                        r["url_" + etichetta.lower()] = dati["url"]
                elif campo == "volume" and r[nome] != valore:
                    discordi += 1
        print("%s: %d righe lette" % (voce, lette))
        if discordi:
            avviso("%s: %d volumi diversi da un altro export della stessa fonte. "
                   "Tenuto il primo: controlla area e data." % (percorso, discordi))

    if a.principale and a.principale not in fonti_volume:
        ap.error("--principale: nessun volume dalla fonte " + a.principale)
    principale = a.principale or (fonti_volume[0] if fonti_volume else None)

    for r in tabella.values():
        vol = [r["volume_" + f] for f in fonti_volume
               if isinstance(r.get("volume_" + f), (int, float))]
        note = []
        if len(vol) > 1 and max(vol) > 0 and max(vol) >= 3 * min(vol):
            note.append("volumi discordanti")
        if fonti_volume and not any(("volume_" + f) in r for f in fonti_volume):
            note.append("volume non disponibile")
        r["fonti"], r["note"] = " + ".join(r["_fonti"]), "; ".join(note)

    def ordine(r):
        v = r.get("volume_" + principale) if principale else None
        return (-v if isinstance(v, (int, float)) else 1, norm_keyword(r["keyword"]))

    testate = ["keyword"] + sorted(colonne, key=lambda c: list(ALIAS).index(c.split("_")[0])) \
        + ["fonti", "note"]
    with open(a.output, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(testate)
        for r in sorted(tabella.values(), key=ordine):
            w.writerow([sicura(r.get(c, "")) for c in testate])
    print("%d keyword uniche in %s" % (len(tabella), a.output))
    if principale:
        print("Ordinate per volume di: " + principale)


if __name__ == "__main__":
    main()

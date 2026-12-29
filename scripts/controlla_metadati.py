#!/usr/bin/env python3
"""Conta i caratteri e segnala vuoti e duplicati in un CSV di metadati.

Uso: python3 controlla_metadati.py metadati.csv [-o controllo.csv]
Colonne: url, title, description; facoltative: h1, keyword.
Le lunghezze sono riferimenti editoriali, non limiti di Google.
"""
import argparse
import csv
import sys
from collections import Counter

RIFERIMENTI = {"title": (50, 60), "description": (140, 160)}


def pulito(s):
    return " ".join((s or "").split())


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("-o", "--output")
    a = ap.parse_args()

    with open(a.file, encoding="utf-8-sig", newline="") as f:
        testata = f.readline()
        f.seek(0)
        sep = max(",;\t", key=testata.count)
        lettore = csv.DictReader(f, delimiter=sep)
        lettore.fieldnames = [(c or "").strip().lower() for c in lettore.fieldnames or []]
        mancano = {"url", "title", "description"} - set(lettore.fieldnames)
        if mancano:
            sys.exit("Colonne mancanti: " + ", ".join(sorted(mancano)))
        righe = [{k: pulito(v) for k, v in r.items() if isinstance(v, str)} for r in lettore]

    conteggi = {c: Counter(r.get(c, "").casefold() for r in righe) for c in RIFERIMENTI}
    esito = []
    for r in righe:
        note = []
        for campo, (minimo, massimo) in RIFERIMENTI.items():
            testo = r.get(campo, "")
            if not testo:
                note.append(campo + " vuoto")
                continue
            if len(testo) < minimo:
                note.append("%s breve" % campo)
            elif len(testo) > massimo:
                note.append("%s lungo" % campo)
            if conteggi[campo][testo.casefold()] > 1:
                note.append("%s duplicato" % campo)
        if "h1" in r and not r["h1"]:
            note.append("h1 vuoto")
        chiave = r.get("keyword", "").casefold()
        if chiave and r.get("title", "").casefold().count(chiave) > 1:
            note.append("keyword ripetuta nel title")
        esito.append([r.get("url", ""), len(r.get("title", "")),
                      len(r.get("description", "")), "; ".join(note) or "ok"])

    testate = ["url", "caratteri_title", "caratteri_description", "note"]
    if a.output:
        with open(a.output, "w", encoding="utf-8-sig", newline="") as f:
            csv.writer(f, delimiter=";").writerows([testate] + esito)
    for r in [testate] + esito:
        print(" | ".join(str(x) for x in r))


if __name__ == "__main__":
    main()

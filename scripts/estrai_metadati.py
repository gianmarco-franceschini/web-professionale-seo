#!/usr/bin/env python3
"""Legge title, description, H1, canonical e robots da pagine pubbliche.

Uso:
  python3 estrai_metadati.py https://sito.it/ https://sito.it/servizi -o metadati.csv
  python3 estrai_metadati.py --sitemap https://sito.it/sitemap.xml -o metadati.csv

Il CSV si passa a controlla_metadati.py. Legge l'HTML originale: non esegue
JavaScript. Usalo sui siti tuoi o dei clienti che te lo hanno chiesto.
"""
import argparse
import csv
import sys
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from html.parser import HTMLParser

AGENTE = "controllo-metadati/1.0"
COLONNE = ["url", "status", "url_finale", "title", "description", "h1",
           "canonical", "robots", "note"]


class Pagina(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title, self.h1, self.robots = [], [], []
        self.description = self.canonical = ""
        self.dentro = None
        self.svg = 0
        self.title_letto = False

    def handle_starttag(self, tag, attrs):
        a = {k: v or "" for k, v in attrs}
        if tag == "svg":
            self.svg += 1
        elif tag == "title" and not self.svg and not self.title_letto:
            self.dentro = "title"
        elif tag == "h1":
            self.dentro = "h1"
            self.h1.append("")
        elif tag == "meta":
            nome = a.get("name", "").lower()
            if nome == "description" and not self.description:
                self.description = a.get("content", "")
            elif nome in ("robots", "googlebot"):
                self.robots.append(a.get("content", ""))
        elif tag == "link" and "canonical" in a.get("rel", "").lower().split():
            self.canonical = a.get("href", "")
        elif tag == "img" and self.dentro == "h1":
            self.h1[-1] += " " + a.get("alt", "")

    def handle_endtag(self, tag):
        if tag == "svg" and self.svg:
            self.svg -= 1
        elif tag == self.dentro:
            self.title_letto = self.title_letto or tag == "title"
            self.dentro = None

    def handle_data(self, data):
        if self.dentro == "title":
            self.title.append(data)
        elif self.dentro == "h1":
            self.h1[-1] += data


def pulito(s):
    return " ".join((s or "").split())


def scarica(url):
    if not url.lower().startswith(("http://", "https://")):
        raise ValueError("solo indirizzi http o https")
    richiesta = urllib.request.Request(url, headers={"User-Agent": AGENTE})
    with urllib.request.urlopen(richiesta, timeout=20) as r:
        return (r.status, r.geturl(), r.headers, r.read(5_000_000))


def da_sitemap(url, massimo, livello=0):
    radice = ET.fromstring(scarica(url)[3])
    voci = [e.text.strip() for e in radice.iter()
            if e.tag.split("}")[-1] == "loc" and e.text]
    if radice.tag.split("}")[-1] != "sitemapindex":
        return voci[:massimo]
    pagine = []
    for figlia in voci:
        if livello or len(pagine) >= massimo:
            break
        pagine += da_sitemap(figlia, massimo - len(pagine), livello + 1)
    return pagine


def leggi(url):
    riga = dict.fromkeys(COLONNE, "")
    riga["url"] = url
    try:
        status, finale, testate, corpo = scarica(url)
    except urllib.error.HTTPError as e:
        riga.update(status=e.code, note="errore HTTP")
        return riga
    except Exception as e:
        riga["note"] = "non letta: %s" % e
        return riga
    riga.update(status=status, url_finale=finale)
    if "html" not in testate.get("Content-Type", ""):
        riga["note"] = "non è una pagina HTML"
        return riga
    p = Pagina()
    try:
        testo = corpo.decode(testate.get_content_charset() or "utf-8", "replace")
    except LookupError:
        testo = corpo.decode("utf-8", "replace")
    p.feed(testo)
    robots = p.robots + [testate.get("X-Robots-Tag", "")]
    note = []
    if len(p.h1) > 1:
        note.append("%d H1" % len(p.h1))
    if "noindex" in " ".join(robots).lower():
        note.append("noindex")
    if finale != url:
        note.append("reindirizzata")
    riga.update(title=pulito("".join(p.title)), description=pulito(p.description),
                h1=pulito(p.h1[0]) if p.h1 else "", canonical=p.canonical,
                robots=", ".join(x for x in robots if x), note="; ".join(note))
    return riga


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("url", nargs="*")
    ap.add_argument("--sitemap")
    ap.add_argument("--max", type=int, default=50, help="pagine massime (predefinito 50)")
    ap.add_argument("-o", "--output", default="metadati.csv")
    a = ap.parse_args()

    elenco = list(a.url)
    if a.sitemap:
        try:
            elenco += da_sitemap(a.sitemap, a.max)
        except Exception as e:
            sys.exit("Sitemap non letta: %s" % e)
    elenco = list(dict.fromkeys(elenco))
    if not elenco:
        ap.error("indica almeno un URL o --sitemap")

    righe = []
    for i, url in enumerate(elenco[:a.max]):
        if i:
            time.sleep(0.5)
        righe.append(leggi(url))
    with open(a.output, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, COLONNE, delimiter=";")
        w.writeheader()
        w.writerows(righe)
    print("Pagine lette: %d, salvate in %s" % (len(righe), a.output))
    if len(elenco) > a.max:
        print("Attenzione: %d pagine escluse dal limite --max" % (len(elenco) - a.max))


if __name__ == "__main__":
    main()

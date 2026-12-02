#!/usr/bin/env python3
"""Liest die Spenderzahl der foodsharing-Kampagne aus der öffentlichen Spenden-API und erzeugt
drei kleine Bilder für die Kampagnenseite: Zahl, Stand-Datum und Balken. Satz, Rahmen und
Beschriftung stehen als normales HTML auf der Seite (gleiches Design wie V12).
Bei Fehlern bleiben die alten Bilder stehen."""
import json, os, sys, urllib.request, datetime, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import teile

API = "https://foodsharing.de/api/donation-data"
DOCS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs")

def hole_zahl(projekt=None):
    req = urllib.request.Request(API, headers={"User-Agent": "foodsharing-kampagne-balken"})
    with urllib.request.urlopen(req, timeout=20) as r:
        d = json.load(r)
    cid = projekt or d.get("campaignId")
    for p in d.get("donationInformation", []):
        if p.get("projectId") == cid:
            return int(p["donationProjectStatus"]["donators"])
    raise ValueError("Projekt nicht in den Spendendaten gefunden")

def schreibe(n, praefix, heute):
    for name, inhalt in (("zahl", teile.zahl_svg(n)), ("stand", teile.stand_svg(heute)), ("linie", teile.balken_svg(n))):
        with open(os.path.join(DOCS, f"{praefix}{name}.svg"), "w", encoding="utf-8") as f:
            f.write(inhalt)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("zahl", nargs="?", type=int, help="Testzahl statt Abruf")
    ap.add_argument("--projekt", type=int, help="andere Twingle-Projekt-ID (Test)")
    ap.add_argument("--praefix", default="", help="Dateinamen-Präfix, z. B. test-")
    a = ap.parse_args()
    heute = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=1))).date()
    if a.zahl is not None:
        n = a.zahl
    else:
        try:
            n = hole_zahl(a.projekt)
        except Exception as e:
            print("Abruf fehlgeschlagen, alte Bilder bleiben:", e)
            return
    schreibe(n, a.praefix, heute)
    print("Spender:innen:", n, "Präfix:", a.praefix or "(keins)")

if __name__ == "__main__":
    main()

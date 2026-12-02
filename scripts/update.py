#!/usr/bin/env python3
"""Liest die Spenderzahl der foodsharing-Kampagne aus der öffentlichen Spenden-API
und zeichnet daraus den Fortschrittsbalken als SVG (docs/balken.svg).
Bei Fehlern bleibt die alte Grafik stehen."""
import json, sys, urllib.request, datetime, os

API = "https://foodsharing.de/api/donation-data"
ZIEL = 300
ETAPPE = 150
HOEHE = 66
FONTS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts.css")).read()
OUT = os.path.join(os.path.dirname(__file__), "..", "docs", "balken.svg")
MONATE = ["Januar","Februar","März","April","Mai","Juni","Juli","August",
          "September","Oktober","November","Dezember"]

def hole_zahl(projekt=None):
    req = urllib.request.Request(API, headers={"User-Agent": "foodsharing-kampagne-balken"})
    with urllib.request.urlopen(req, timeout=20) as r:
        d = json.load(r)
    cid = projekt or d.get("campaignId")
    for p in d.get("donationInformation", []):
        if p.get("projectId") == cid:
            return int(p["donationProjectStatus"]["donators"])
    raise ValueError("Kampagne nicht in den Spendendaten gefunden")

def svg(n, heute):
    pct = round(max(0.0, min(1.0, n / ZIEL)) * 100, 2)
    nf = f"{n:,}".replace(",", ".")
    stand = f"STAND {heute.day}. {MONATE[heute.month-1].upper()}"
    if n >= ZIEL:
        satz = f'Ziel erreicht: <tspan class="zahl">{nf}</tspan> Menschen dabei!'
    elif n > 0:
        satz = f'Schon <tspan class="zahl">{nf}</tspan> von {ZIEL} Menschen dabei'
    else:
        satz = f'Sei eine:r der ersten von <tspan class="zahl">{ZIEL}</tspan> Menschen!'
    fill = f'<rect x="0" y="50" width="{pct}%" height="16" fill="#64ae24"/>' if pct > 0 else ""
    titel = f'{"Schon " + nf if n else "Noch 0"} von {ZIEL} Menschen dabei (Stand {heute.day}. {MONATE[heute.month-1]})'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="{HOEHE}" role="img" aria-labelledby="titel">'
        f'<title id="titel">{titel}</title>'
        '<style>' + FONTS +
        'text{font-family:FSBody,Poppins,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}'
        '.s{fill:#8a8a8a;font-size:12px;letter-spacing:0.72px}'
        '.satz{fill:#4f9419;font-size:16.8px;font-weight:600}.zahl{fill:#64ae24;font-size:20px;font-weight:700}'
        '@media (max-width:360px){.satz{font-size:15px}.zahl{font-size:17.5px}}'
        '@media (max-width:300px){.satz{font-size:13px}.zahl{font-size:15.5px}}'
        '@media (max-width:265px){.satz{font-size:12px}.zahl{font-size:14px}}'
        '@media (max-width:240px){.satz{font-size:10.5px}.zahl{font-size:12.5px}}'
        '</style>'
        f'<text x="0" y="11" class="s">{stand}</text>'
        f'<text x="0" y="38" class="satz">{satz}</text>'
        '<rect x="0" y="50" width="100%" height="16" fill="#7f7f7f" fill-opacity="0.25"/>' + fill +
        '</svg>')

def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("zahl", nargs="?", type=int, help="Testzahl statt Abruf")
    ap.add_argument("--projekt", type=int, help="andere Twingle-Projekt-ID (Test)")
    ap.add_argument("--datei", default=OUT, help="Ausgabedatei")
    a = ap.parse_args()
    heute = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=1))).date()
    if a.zahl is not None:
        n = a.zahl
    else:
        try:
            n = hole_zahl(a.projekt)
        except Exception as e:
            print("Abruf fehlgeschlagen, alte Grafik bleibt:", e)
            return
    with open(a.datei, "w", encoding="utf-8") as f:
        f.write(svg(n, heute))
    print("Spender:innen:", n, "->", a.datei)

if __name__ == "__main__":
    main()

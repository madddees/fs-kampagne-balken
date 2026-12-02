#!/usr/bin/env python3
"""Liest die Spenderzahl der foodsharing-Kampagne aus der öffentlichen Spenden-API
und zeichnet daraus den Fortschrittsbalken als SVG (docs/balken.svg).
Bei Fehlern bleibt die alte Grafik stehen."""
import json, sys, urllib.request, datetime, os

API = "https://foodsharing.de/api/donation-data"
ZIEL = 300
ETAPPE = 150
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
    pct = max(0.0, min(1.0, n / ZIEL))
    W, X0, BW = 360, 0, 360
    fill = round(BW * pct, 1)
    nf = f"{n:,}".replace(",", ".")
    stand = f"STAND {heute.day}. {MONATE[heute.month-1].upper()}"
    if n >= ZIEL:
        satz = (f'<tspan class="t">Ziel erreicht: </tspan><tspan class="g">{nf}</tspan>'
                f'<tspan class="t"> Menschen dabei!</tspan>')
    elif n > 0:
        satz = (f'<tspan class="t">Schon </tspan><tspan class="g">{nf}</tspan>'
                f'<tspan class="t"> von {ZIEL} Menschen dabei</tspan>')
    else:
        satz = (f'<tspan class="t">Sei eine:r der ersten von </tspan><tspan class="g">{ZIEL}</tspan>'
                f'<tspan class="t"> Menschen!</tspan>')
    bar = f'<rect x="{X0}" y="46" width="{fill}" height="14" fill="#64ae24"/>' if fill > 0 else ""
    mid = X0 + BW * ETAPPE / ZIEL
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W+28} 130" width="{W+28}" height="130" role="img" aria-labelledby="titel">
<title id="titel">{("Schon " + nf) if n else "Noch 0"} von {ZIEL} Menschen dabei (Stand {heute.day}. {MONATE[heute.month-1]})</title>
<style>
text{{font-family:Poppins,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}}
.t{{fill:#383b42}} .s{{fill:#6b6b6b}} .g{{fill:#4f9419;font-weight:800}}
</style>
<rect x="0.5" y="0.5" width="{W+27}" height="129" fill="#f3f8ee" stroke="#64ae24" stroke-opacity="0.55"/>
<g transform="translate(14,12)">
<text x="0" y="11" font-size="10.5" letter-spacing="0.6" class="s">{stand}</text>
<text x="0" y="35" font-size="{17 if n > 0 else 16}" font-weight="600">{satz}</text>
<rect x="{X0}" y="46" width="{BW}" height="14" fill="#dcdfd8"/>
{bar}
<rect x="{mid-0.75}" y="42" width="1.5" height="22" fill="#8a8a8a"/>
<text x="0" y="81" font-size="12.5" class="s">0</text>
<text x="{mid}" y="81" font-size="12.5" text-anchor="middle" font-weight="700" class="t">{ETAPPE}</text>
<text x="{mid}" y="97" font-size="12.5" text-anchor="middle" class="s">Minijob</text>
<text x="{W}" y="81" font-size="12.5" text-anchor="end" font-weight="700" class="t">{ZIEL}</text>
<text x="{W}" y="97" font-size="12.5" text-anchor="end" class="s">Teilzeitstelle</text>
</g>
</svg>
'''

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

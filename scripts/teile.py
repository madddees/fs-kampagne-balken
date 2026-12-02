import json, os, datetime
HIER = os.path.dirname(os.path.abspath(__file__))
F = json.load(open(os.path.join(HIER, "fonts_small.json")))
W = json.load(open(os.path.join(HIER, "widths.json")), )
ZIEL = 300
MONATE = ["Januar","Februar","März","April","Mai","Juni","Juli","August","September","Oktober","November","Dezember"]
FAM = "font-family:FS,Poppins,'Segoe UI',Roboto,Helvetica,Arial,sans-serif"

def _breite(text, wt, size, spacing=0.0):
    return sum(W[wt].get(c, 600) for c in text) * size / 1000 + spacing * len(text)

def zahl_svg(n):
    t = f"{n:,}".replace(",", ".")
    w = round(_breite(t, "700", 20) + 0.5, 1)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="15" viewBox="0 0 {w} 15">'
            f'<title>{t}</title><style>@font-face{{font-family:FS;font-weight:700;src:url(data:font/woff2;base64,{F["zahl700"]}) format("woff2")}}</style>'
            f'<text x="0" y="15" style="{FAM};font-size:20px;font-weight:700" fill="#64ae24">{t}</text></svg>')

def stand_svg(heute):
    t = f"STAND {heute.day}. {MONATE[heute.month-1].upper()}"
    w = round(_breite(t, "400", 12, 0.72) + 1, 1)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="9" viewBox="0 0 {w} 9">'
            f'<title>Stand {heute.day}. {MONATE[heute.month-1]}</title><style>@font-face{{font-family:FS;font-weight:400;src:url(data:font/woff2;base64,{F["stand400"]}) format("woff2")}}</style>'
            f'<text x="0" y="9" style="{FAM};font-size:12px;letter-spacing:0.72px" fill="#767676">{t}</text></svg>')

def balken_svg(n):
    pct = 0 if n <= 0 else min(100, max(1, round(n / ZIEL * 100, 2)))
    fill = f'<rect x="0" y="0" width="{pct}%" height="16" fill="#64ae24"/>' if pct else ""
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="16">'
            f'<title>{n} von {ZIEL}</title><rect x="0" y="0" width="100%" height="16" fill="#7f7f7f" fill-opacity="0.25"/>{fill}</svg>')

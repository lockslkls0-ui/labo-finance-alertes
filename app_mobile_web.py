import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from modules.data_bourse import serie_propre
import time
#!/usr/bin/env python3
import os, io, json, socket, urllib.parse
from http.server import HTTPServer, BaseHTTPRequestHandler
import yfinance as yf


ROOT = os.path.dirname(os.path.abspath(__file__))
WL_PATH = os.path.join(ROOT, "donnees", "watchlist.json")

def ip_locale():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]; s.close()
        return ip
    except Exception:
        return "127.0.0.1"

def charger_wl():
    if os.path.exists(WL_PATH):
        try: return json.load(open(WL_PATH, encoding="utf-8"))
        except Exception: pass
    return [["TTE.PA", "TotalEnergies"], ["ERA.PA", "Eramet (Nickel NC)"], ["AAPL", "Apple"]]

def generer_png_6m(sym):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    cl = serie_propre(sym, "6mo")
    fig, ax = plt.subplots(figsize=(7, 3.6), dpi=120)
    fig.patch.set_facecolor("#0d1117")
    ax.set_facecolor("#161b22")
    if len(cl) >= 2:
        p_min, p_max = float(cl.min()), float(cl.max())
        mm20 = cl.rolling(20).mean().bfill()
        ax.axhline(p_max, color="#f85149", linestyle="--", linewidth=1.1, label=f"Résistance ({p_max:.2f})")
        ax.axhline(p_min, color="#3fb950", linestyle="--", linewidth=1.1, label=f"Support ({p_min:.2f})")
        ax.plot(cl.index, mm20.values, color="#d29922", linewidth=1.5, label="MM 20j")
        ax.plot(cl.index, cl.values, color="#58a6ff", linewidth=2.3, label=f"Prix ({float(cl.iloc[-1]):.2f})")
        ax.set_title(f"{sym} — Graphique Technique 6 Mois", color="#f0f6fc", fontsize=11)
        ax.legend(loc="upper left", fontsize=7, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#c9d1d9")
    else:
        ax.text(0.5, 0.5, f"Aucune donnée pour {sym}", color="#ff7b72", ha="center")
    ax.tick_params(colors="#8b949e", labelsize=8)
    ax.grid(True, color="#30363d", linestyle="--", alpha=0.4)
    plt.tight_layout()
    buf = io.BytesIO()
    plt.savefig(buf, format="png", facecolor=fig.get_facecolor())
    plt.close(fig)
    return buf.getvalue()

class MobileHandler(BaseHTTPRequestHandler):
    def log_message(self, *args): pass

    def do_GET(self):
        u = urllib.parse.urlparse(self.path)
        q = urllib.parse.parse_qs(u.query)
        wl = charger_wl()
        sym = q.get("sym", [wl[0][0] if wl else "TTE.PA"])[0].strip().upper()

        if u.path == "/chart.png":
            png = generer_png_6m(sym)
            self.send_response(200)
            self.send_header("Content-Type", "image/png")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(png)
            return

        prix_txt, var_txt, col_v = "N/A", "", "#8b949e"
        try:
            hist = yf.Ticker(sym).history(period="5d")
            if len(hist) >= 2:
                p0, p1 = float(hist["Close"].dropna().iloc[-2]), float(hist["Close"].dropna().iloc[-1])
                pct = ((p1 - p0) / p0) * 100.0
                prix_txt = f"{p1:,.2f}"
                var_txt = f"{pct:+.2f} %"
                col_v = "#3fb950" if pct >= 0 else "#f85149"
        except Exception:
            pass

        opts = "".join(f'<option value="{s}" {"selected" if s==sym else ""}>{s} — {n}</option>' for s, n in wl)
        html = f"""<!doctype html><html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Labo Finance Mobile</title>
<style>
body{{background:#0d1117;color:#c9d1d9;font-family:sans-serif;margin:0;padding:16px}}
.card{{background:#161b22;border:1px solid #30363d;border-radius:12px;padding:16px;margin-bottom:14px}}
select,input,button{{width:100%;padding:12px;margin-top:8px;border-radius:8px;border:1px solid #30363d;background:#0d1117;color:#fff;font-size:16px;box-sizing:border-box}}
button{{background:#238636;border:none;font-weight:bold;cursor:pointer}}
img{{width:100%;border-radius:10px;margin-top:10px;border:1px solid #30363d}}
</style></head><body>
<div class="card"><h2 style="margin:0 0 8px">📊 Labo Finance Mobile</h2>
<form method="get"><select name="sym" onchange="this.form.submit()">{opts}</select>
<input name="sym" placeholder="Ou tape un symbole (ex: BTC-USD, ERA.PA)...">
<button type="submit">📈 Afficher Cours & Graphique 6 Mois</button></form></div>
<div class="card"><div style="font-size:14px;color:#8b949e">Valeur sélectionnée : <b>{sym}</b></div>
<div style="font-size:30px;font-weight:bold;margin:6px 0">{prix_txt} <span style="font-size:18px;color:{col_v}">({var_txt})</span></div>
<img src="/chart.png?sym={urllib.parse.quote(sym)}&t={int(time.time())}" alt="Graphique 6 mois"></div>
</body></html>"""
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(html.encode("utf-8"))

if __name__ == "__main__":
    port = 8505
    while port < 8520:
        try:
            srv = HTTPServer(("0.0.0.0", port), MobileHandler)
            break
        except OSError:
            port += 1
    url = f"http://{ip_locale()}:{port}"
    print(f"\n📱 LABO FINANCE MOBILE ACTIF SUR : {url}\n")
    try:
        import qrcode
        qr = qrcode.QRCode(border=1)
        qr.add_data(url)
        qr.print_ascii(invert=True)
    except Exception:
        print("(Astuce : installe 'python3-qrcode' pour afficher le QR Code dans le terminal)")
    srv.serve_forever()

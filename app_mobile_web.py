import http.server, socketserver, subprocess, socket, os, urllib.parse

ROOT = os.path.expanduser("~/labo_finance")
PORT = 8080

def get_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

class MobileHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        params = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        action = params.get("action", ["etat"])[0]
        sym = params.get("sym", ["TTE.PA"])[0].upper()
        qte = params.get("qte", ["1"])[0]
        code = params.get("code", [""])[0].lower()

        cmds = {
            "sonde": ["python3", f"{ROOT}/modules/sonde_entreprise.py", sym],
            "scanner": ["python3", f"{ROOT}/modules/scanner_marche.py"],
            "etat": ["python3", f"{ROOT}/modules/jeu_tycoon.py", "etat"],
            "travailler": ["python3", f"{ROOT}/modules/jeu_tycoon.py", "travailler"],
            "acheter": ["python3", f"{ROOT}/modules/jeu_tycoon.py", "acheter_action", sym, qte],
            "vendre": ["python3", f"{ROOT}/modules/jeu_tycoon.py", "vendre_action", sym, qte],
            "bien": ["python3", f"{ROOT}/modules/jeu_tycoon.py", "acheter_bien", code]
        }
        res = subprocess.run(cmds.get(action, cmds["etat"]), capture_output=True, text=True)
        resultat = res.stdout

        html = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>Labo Finance & Tycoon Mobile</title>
        <style>
        body {{ font-family: sans-serif; background: #0d1117; color: #e6edf3; margin: 0; padding: 12px; }}
        h2 {{ color: #58a6ff; text-align: center; margin: 6px 0 12px; }}
        .card {{ background: #161b22; padding: 12px; border-radius: 10px; border: 1px solid #30363d; margin-bottom: 12px; }}
        input, button {{ width: 100%; padding: 11px; margin: 4px 0; border-radius: 8px; border: none; font-size: 15px; box-sizing: border-box; }}
        input {{ background: #21262d; color: white; border: 1px solid #30363d; }}
        .b-green {{ background: #238636; color: white; font-weight: bold; }}
        .b-blue {{ background: #1f6feb; color: white; font-weight: bold; }}
        .b-red {{ background: #da3633; color: white; font-weight: bold; }}
        .b-purp {{ background: #8957e5; color: white; font-weight: bold; }}
        pre {{ white-space: pre-wrap; font-size: 12px; line-height: 1.4; color: #c9d1d9; overflow-x: auto; }}
        </style></head><body>
        <h2>📊 Labo Finance & Jeu Mobile</h2>
        <div class="card"><form method="GET">
            <input type="text" name="sym" value="{sym}" placeholder="Symbole (ex: TTE.PA, AIR.PA, AAPL)">
            <input type="number" name="qte" value="{qte}" min="1" placeholder="Quantité d'actions">
            <button class="b-green" type="submit" name="action" value="travailler">💼 Travailler (+1 Mois Salaire/Rentes)</button>
            <button class="b-blue" type="submit" name="action" value="acheter">🟢 Acheter Actions</button>
            <button class="b-red" type="submit" name="action" value="vendre">🔴 Vendre Actions</button>
            <button class="b-purp" type="submit" name="action" value="scanner">📡 Scanner Top 10</button>
            <button class="b-blue" type="submit" name="action" value="sonde">🔍 Analyser Santé Entreprise</button>
            <input type="text" name="code" placeholder="Code boutique (velo, clio, hilux, appart, bateau, villa)">
            <button class="b-purp" type="submit" name="action" value="bien">🏠 Acheter Bien / Véhicule</button>
        </form></div>
        <div class="card"><pre>{resultat}</pre></div>
        </body></html>"""

        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(html.encode("utf-8"))

print(f"\n📱 SERVEUR JEU & FINANCE MOBILE : http://{get_ip()}:{PORT}\n")
with socketserver.TCPServer(("", PORT), MobileHandler) as httpd:
    httpd.serve_forever()

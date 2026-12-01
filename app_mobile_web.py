import http.server, socketserver, subprocess, socket, os, urllib.parse, json

ROOT = os.path.expanduser("~/labo_finance")

def get_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = next(iter(s.getsockname()))
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

class MobileHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        params = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        action = params.get("action", ["etat"]).pop(0)
        sym = params.get("sym", ["TTE.PA"]).pop(0).upper()
        qte = params.get("qte", ["1"]).pop(0)
        code = params.get("code", [""]).pop(0).lower()
        sp = f"{ROOT}/donnees/sauvegarde_joueur.json"
        d = json.load(open(sp, encoding="utf-8")) if os.path.exists(sp) else {"cash": 1000000, "actions": {}, "biens": [], "mois": 1, "prestige": 0}
        if action == "monde2d":
            hud = f"💵 {d.get('cash',0):,.0f} F | 📅 M{d.get('mois',1)} | ⭐ {d.get('prestige',0)} pts"
            act = " | ".join([f"{k}:{v}" for k, v in d.get("actions", {}).items() if v > 0]) or "0 action"
            html_2d = open(f"{ROOT}/modules/scene_mobile_2d.html", encoding="utf-8").read().replace("__HUD__", hud).replace("__BIENS__", ",".join(d.get("biens", []))).replace("__ACT__", act)
            self.send_response(200); self.send_header("Content-type", "text/html; charset=utf-8"); self.end_headers(); self.wfile.write(html_2d.encode("utf-8")); return
        gp = f"{ROOT}/donnees/guides_pedagogiques.json"
        if action in ("express", "academie", "regles") and os.path.exists(gp):
            sortie = json.load(open(gp, encoding="utf-8")).get(action, "")
        elif action == "journal":
            cp = f"{ROOT}/logs/historique_alertes.csv"
            sortie = open(cp, encoding="utf-8").read() if os.path.exists(cp) else "Aucune alerte."
        elif action == "reset_wl":
            wp = f"{ROOT}/donnees/watchlist.json"
            if os.path.exists(wp): os.remove(wp)
            sortie = "✔ Watchlist réinitialisée."
        else:
            cmds = {"sonde": ["python3", f"{ROOT}/modules/sonde_entreprise.py", sym], "scanner": ["python3", f"{ROOT}/modules/scanner_marche.py"],
                    "simu": ["python3", f"{ROOT}/modules/simulateur_bot.py", sym], "portefeuille": ["python3", f"{ROOT}/modules/portefeuille_fictif.py"],
                    "alerte": ["python3", f"{ROOT}/modules/alerte_seuil.py", sym], "etat": ["python3", f"{ROOT}/modules/jeu_tycoon.py", "etat"],
                    "travailler": ["python3", f"{ROOT}/modules/jeu_tycoon.py", "travailler"], "acheter": ["python3", f"{ROOT}/modules/jeu_tycoon.py", "acheter_action", sym, qte],
                    "vendre": ["python3", f"{ROOT}/modules/jeu_tycoon.py", "vendre_action", sym, qte], "bien": ["python3", f"{ROOT}/modules/jeu_tycoon.py", "acheter_bien", code]}
            sortie = subprocess.run(cmds.get(action, cmds["etat"]), capture_output=True, text=True).stdout
        d = json.load(open(sp, encoding="utf-8")) if os.path.exists(sp) else d
        html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Labo Finance Pro</title>
        <style>body{{font-family:sans-serif;background:#0d1117;color:#e6edf3;margin:0;padding:10px}}.hdr{{background:#161b22;padding:10px;text-align:center;border-radius:8px;margin-bottom:8px}}
        .card{{background:#161b22;padding:10px;border-radius:8px;border:1px solid #30363d;margin-bottom:8px}}input,button{{padding:9px;border-radius:6px;border:none;font-size:12px;font-weight:bold;box-sizing:border-box}}
        input{{background:#21262d;color:white;border:1px solid #30363d;width:100%}}.g3{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:5px;margin-top:6px}}.row{{display:flex;gap:5px;margin-bottom:5px}}
        .b1{{background:#1f6feb;color:#fff}}.b2{{background:#8957e5;color:#fff}}.b3{{background:#238636;color:#fff}}.b4{{background:#da3633;color:#fff}}.b5{{background:#d29922;color:#000}}.b6{{background:#f59e0b;color:#000}}.b0{{background:#21262d;color:#c9d1d9}}
        pre{{white-space:pre-wrap;font-size:11px;line-height:1.4;color:#e6edf3;overflow-x:auto}}</style></head><body>
        <div class="hdr"><b style="color:#58a6ff">📊 LABO FINANCE v1.5 PRO</b><div style="color:#3fb950;font-size:12px;margin-top:4px;font-weight:bold">💵 {d.get('cash',0):,.0f} F | 📅 M{d.get('mois',1)} | ⭐ {d.get('prestige',0)} pts</div></div>
        <div class="card"><form method="GET"><div class="row"><input type="text" name="sym" value="{sym}"><input type="number" name="qte" value="{qte}" min="1" style="max-width:70px"></div>
        <div class="g3"><button class="b1" name="action" value="sonde">🔍 1. Santé</button><button class="b6" name="action" value="monde2d">🎮 MONDE 2.5D</button><button class="b2" name="action" value="scanner">📡 3. Top 10</button>
        <button class="b3" name="action" value="simu">🤖 4. Bot 6m</button><button class="b3" name="action" value="portefeuille">💼 5. Diversifié</button><button class="b5" name="action" value="alerte">🚨 6. Alerte</button>
        <button class="b0" name="action" value="journal">📜 7. Journal</button><button class="b0" name="action" value="express">⚡ 8. Express</button><button class="b0" name="action" value="academie">🎓 9. Académie</button>
        <button class="b0" name="action" value="regles">⚖️ 10. Règles</button><button class="b0" name="action" value="reset_wl">🗑️ 11. Reset</button><button class="b0" name="action" value="etat">👤 Profil/Biens</button></div>
        <div class="g3" style="margin-top:8px;border-top:1px solid #30363d;padding-top:8px"><button class="b3" name="action" value="travailler">💼 Travailler</button><button class="b1" name="action" value="acheter">🟢 Acheter</button><button class="b4" name="action" value="vendre">🔴 Vendre</button>
        <input type="text" name="code" placeholder="Code bien"><button class="b2" name="action" value="bien">🏠 Acheter Bien</button></div></form></div>
        <div class="card"><pre>{sortie}</pre></div></body></html>"""
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        try:
            self.wfile.write(html.encode("utf-8"))
        except BrokenPipeError:
            pass

socketserver.TCPServer.allow_reuse_address = True
with socketserver.TCPServer(("0.0.0.0", 0), MobileHandler) as httpd:
    port_libre = list(httpd.server_address).pop(1)
    print(f"\n📱 APP MOBILE COMPLÈTE PRÊTE : http://{get_ip()}:{port_libre}\n")
    httpd.serve_forever()

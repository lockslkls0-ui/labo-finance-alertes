import os, csv, subprocess
from datetime import datetime

ROOT = os.path.expanduser("~/labo_finance")
OUT = os.path.expanduser(f"~/labo_finance/donnees/Rapport_Marche_{datetime.now().strftime('%Y-%m-%d_%Hh%M')}.html")

# Exécute un scan frais pour alimenter le rapport
res = subprocess.run(["python3", f"{ROOT}/modules/scanner_marche.py"], capture_output=True, text=True)

html = f"""<!DOCTYPE html>
<html lang="fr">
<head><meta charset="utf-8"><title>Rapport Labo Finance</title>
<style>
body {{ font-family: sans-serif; background: #0d1117; color: #e6edf3; padding: 30px; }}
h1 {{ color: #58a6ff; }}
pre {{ background: #161b22; padding: 15px; border-radius: 8px; border: 1px solid #30363d; font-size: 14px; }}
.note {{ color: #8b949e; font-size: 12px; margin-top: 20px; }}
</style></head>
<body>
<h1>📊 Rapport d'Analyse & Alertes — Labo Finance v1.1 Pro</h1>
<p>Généré le : <strong>{datetime.now().strftime('%d/%m/%Y à %H:%M')}</strong></p>
<h2>📡 Résultats du Scanner Multi-Entreprises</h2>
<pre>{res.stdout}</pre>
<p class="note">⚖️ Document généré à titre strictement éducatif et analytique (0 accès bancaire).</p>
</body></html>"""

with open(OUT, "w", encoding="utf-8") as f:
    f.write(html)

print(f"✔ Rapport hors-ligne généré : {OUT}")
subprocess.Popen(["xdg-open", OUT], stderr=subprocess.DEVNULL)

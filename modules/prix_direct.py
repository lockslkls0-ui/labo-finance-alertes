#!/usr/bin/env python3
# Récupération directe des cours et historique 6 mois (Anti-NaN) pour l'application mobile Godot
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modules.data_bourse import serie_propre

def main():
    sym = sys.argv[1].strip().upper() if len(sys.argv) > 1 else "TTE.PA"
    cl = serie_propre(sym, "6mo")
    if len(cl) >= 2:
        closes = [round(float(v), 2) for v in cl.values]
        p = closes[-1]
        dev = "EUR" if sym.endswith(".PA") else "USD"
        cfp = round(p * (119.33 if dev == "EUR" else 110.0))
        res = {"ok": True, "nom": sym, "prix": p, "dev": dev, "cfp": cfp, "min": min(closes), "max": max(closes), "closes": closes}
        print(json.dumps(res))
    else:
        print(json.dumps({"ok": False, "nom": sym}))

if __name__ == "__main__":
    main()

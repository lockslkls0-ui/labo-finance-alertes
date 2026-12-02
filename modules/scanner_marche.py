import yfinance as yf
import csv, json, os
from datetime import datetime

ROOT = os.path.expanduser("~/labo_finance")
wl_path = f"{ROOT}/donnees/watchlist.json"
os.makedirs(os.path.dirname(wl_path), exist_ok=True)

defaut = [
    ["TTE.PA", "TotalEnergies"], ["MC.PA", "LVMH"], ["AIR.PA", "Airbus"],
    ["SAN.PA", "Sanofi"], ["BNP.PA", "BNP Paribas"], ["ERA.PA", "Eramet (Nickel)"],
    ["AAPL", "Apple"], ["MSFT", "Microsoft"], ["NVDA", "Nvidia"], ["GOLD", "Barrick Gold"]
]

if not os.path.exists(wl_path):
    with open(wl_path, "w", encoding="utf-8") as f:
        json.dump(defaut, f, indent=2)

with open(wl_path, encoding="utf-8") as f:
    watchlist = json.load(f)

print(f"\n📡 SCANNER WATCHLIST PERSONNALISÉE ({len(watchlist)} valeurs)...\n")
print(f"{'SYMBOLE':<10} | {'ENTREPRISE':<18} | {'PRIX':<10} | {'RSI 14J':<8} | {'SOLIDITÉ':<16} | {'SIGNAL'}")
print("-" * 82)

log_csv = f"{ROOT}/logs/historique_alertes.csv"
os.makedirs(os.path.dirname(log_csv), exist_ok=True)
nouveau_csv = not os.path.exists(log_csv)

with open(log_csv, "a", newline="", encoding="utf-8") as f_csv:
    writer = csv.writer(f_csv)
    if nouveau_csv:
        writer.writerow(["Date", "Symbole", "Entreprise", "Prix", "RSI", "Solidite", "Signal"])

    for sym, nom in watchlist:
        try:
            t = yf.Ticker(sym)
            df = t.history(period="1mo")
            if df.empty or len(df) < 15:
                continue
            prix = float(df["Close"].dropna().iloc[-1])
            delta = df["Close"].diff()
            gain = delta.clip(lower=0).rolling(14).mean()
            perte = (-delta.clip(upper=0)).rolling(14).mean()
            rsi_val = float((100 - (100 / (1 + (gain / perte)))).iloc[-1])
            
            info = t.info
            cash = float(info.get("totalCash") or 0)
            dettes = float(info.get("totalDebt") or 0)
            marge = float(info.get("profitMargins") or 0) * 100
            
            solidite = "🟢 SOLIDE" if (cash > dettes * 0.5 and marge > 5) else ("🟡 MOYEN" if marge > 0 else "🔴 FRAGILE")
            signal = "🟢 Zone Achat (RSI bas)" if rsi_val < 35 else ("🔴 Zone Haute (RSI haut)" if rsi_val > 70 else "⚪ Neutre")
            
            print(f"{sym:<10} | {nom:<18} | {prix:<10.2f} | {rsi_val:<8.1f} | {solidite:<16} | {signal}")
            
            if "Zone" in signal:
                writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M"), sym, nom, round(prix, 2), round(rsi_val, 1), solidite, signal])
        except Exception:
            print(f"{sym:<10} | {nom:<18} | {'Erreur':<10} | {'-':<8} | {'-':<16} | Indisponible")

print("\n✔ Scan terminé. Signaux archivés dans logs/historique_alertes.csv.\n")

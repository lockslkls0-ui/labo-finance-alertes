import sys, json, os
import yfinance as yf

symbole = sys.argv[1] if len(sys.argv) > 1 else "TTE.PA"
print(f"\n🔍 Analyse en temps réel de : {symbole}...")

t = yf.Ticker(symbole)
hist = t.history(period="1mo")
info = t.info

if hist.empty:
    print("❌ Impossible de récupérer les cours pour ce symbole.")
    sys.exit(1)

prix_actuel = float(hist["Close"].dropna().iloc[-1])
prix_min_30j = float(hist["Low"].min())
prix_max_30j = float(hist["High"].max())

# Calcul de solidité financière (Cash vs Dettes)
cash = float(info.get("totalCash") or 0)
dettes = float(info.get("totalDebt") or 0)
marge = float(info.get("profitMargins") or 0) * 100

ratio_sante = (cash / dettes) if dettes > 0 else 2.0
verdict = "🟢 SOLIDE" if (ratio_sante > 0.5 and marge > 5) else ("🟡 À SURVEILLER" if marge > 0 else "🔴 RISQUE ÉLEVÉ")

rapport = {
    "symbole": symbole,
    "nom": info.get("shortName", symbole),
    "devise": info.get("currency", "EUR"),
    "prix": round(prix_actuel, 2),
    "support_30j": round(prix_min_30j, 2),
    "resistance_30j": round(prix_max_30j, 2),
    "tresorerie": cash,
    "dettes": dettes,
    "marge_nette_pct": round(marge, 2),
    "verdict": verdict
}

os.makedirs(os.path.expanduser("~/labo_finance/donnees"), exist_ok=True)
with open(os.path.expanduser(f"~/labo_finance/donnees/{symbole}.json"), "w") as f:
    json.dump(rapport, f, indent=2)

print(f"🏢 Entreprise   : {rapport['nom']} ({symbole})")
print(f"💰 Prix actuel  : {rapport['prix']} {rapport['devise']}")
print(f"📉 Support 30j  : {rapport['support_30j']} | 📈 Résistance 30j : {rapport['resistance_30j']}")
print(f"🏦 Trésorerie   : {cash:,.0f} | 💳 Dettes : {dettes:,.0f}")
print(f"📊 Marge nette  : {rapport['marge_nette_pct']}% | Verdict : {verdict}\n")

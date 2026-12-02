import sys, json, os
import yfinance as yf

symbole = sys.argv.pop(1) if len(sys.argv) > 1 else "TTE.PA"
capital_depart = 1000000.0
capital = capital_depart
actions = 0.0
prix_achat = 0.0
trades = 0

print(f"\n🤖 Simulation Backtest (6 mois) sur : {symbole} | Capital fictif : {capital:,.0f} F")

df = yf.Ticker(symbole).history(period="6mo")
if df.empty or len(df) < 25:
    print("❌ Données historiques insuffisantes.")
    sys.exit(1)

delta = df["Close"].diff()
gain = delta.clip(lower=0).rolling(14).mean()
perte = (-delta.clip(upper=0)).rolling(14).mean()
rs = gain / perte
df["RSI"] = 100 - (100 / (1 + rs))

for date, row in df.iterrows():
    prix = float(row["Close"])
    rsi = float(row["RSI"]) if not row["RSI"] != row["RSI"] else 50.0
    
    if actions == 0 and rsi < 35.0:
        actions = capital / prix
        prix_achat = prix
        capital = 0.0
        trades += 1
        print(f"  🟢 [ACHAT] {str(date)[:10]} à {prix:.2f} (RSI: {rsi:.1f} -> Signal survendu)")
        
    elif actions > 0:
        perf = (prix - prix_achat) / prix_achat
        if perf >= 0.10 or perf <= -0.05 or rsi > 70.0:
            capital = actions * prix
            raison = "🎯 Take-Profit +10%" if perf >= 0.10 else ("🛑 Stop-Loss -5%" if perf <= -0.05 else "📈 RSI Haut > 70")
            print(f"  🔴 [VENTE] {str(date)[:10]} à {prix:.2f} ({raison} | Perf: {perf*100:+.2f}%)")
            actions = 0.0

valeur_finale = capital + (actions * float(df["Close"].dropna().iloc[-1]))
bilan_pct = ((valeur_finale - capital_depart) / capital_depart) * 100

print(f"\n📊 RÉSULTAT SIMULATION ({trades} opération(s)) :")
print(f"💰 Capital final : {valeur_finale:,.0f} F ({bilan_pct:+.2f}%)\n")

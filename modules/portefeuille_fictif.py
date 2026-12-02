import sys, yfinance as yf

symboles = sys.argv[1:] if len(sys.argv) > 1 else ["TTE.PA", "AIR.PA", "AAPL", "NVDA"]
capital_total = 1000000.0
part = capital_total / len(symboles)

print(f"\n💼 COMPARATEUR DE PORTEFEUILLE DIVERSIFIÉ (6 MOIS — CAPITAL FICTIF : {capital_total:,.0f} F)")
print(f"• Répartition égale : {part:,.0f} F par entreprise ({len(symboles)} actifs)\n")
print(f"{'SYMBOLE':<10} | {'PRIX DÉBUT':<12} | {'PRIX ACTUEL':<12} | {'PERF 6M':<10} | {'VALEUR FINALE'}")
print("-" * 70)

total_final = 0.0
for sym in symboles:
    df = yf.Ticker(sym).history(period="6mo")
    if df.empty or len(df) < 5:
        print(f"{sym:<10} | {'Indisponible':<12}")
        total_final += part
        continue
    p_deb = float(df["Close"].dropna().iloc[0])
    p_fin = float(df["Close"].dropna().iloc[-1])
    perf = (p_fin - p_deb) / p_deb
    val = part * (1 + perf)
    total_final += val
    print(f"{sym:<10} | {p_deb:<12.2f} | {p_fin:<12.2f} | {perf*100:+8.2f}% | {val:,.0f} F")

bilan = ((total_final - capital_total) / capital_total) * 100
print("-" * 70)
print(f"🏆 VALEUR TOTALE DU PORTEFEUILLE FICTIF : {total_final:,.0f} F ({bilan:+.2f}%)\n")

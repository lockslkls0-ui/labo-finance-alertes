import sys, os, subprocess
import yfinance as yf

symbole = sys.argv.pop(1) if len(sys.argv) > 1 else "TTE.PA"
df = yf.Ticker(symbole).history(period="1mo")

if df.empty:
    print("❌ Impossible de récupérer les données pour l'alerte.")
    sys.exit(1)

prix = float(df["Close"].dropna().iloc[-1])
plus_haut = float(df["High"].max())
support = float(df["Low"].min())
recul_pct = ((prix - plus_haut) / plus_haut) * 100

print(f"\n🚨 SURVEILLANCE DES SEUILS — {symbole}")
print(f"• Prix actuel     : {prix:.2f}")
print(f"• Plus haut (30j) : {plus_haut:.2f}")
print(f"• Support (30j)   : {support:.2f}")
print(f"• Écart vs sommet : {recul_pct:.2f}%\n")

if recul_pct <= -5.0 or prix <= support * 1.02:
    msg = f"⚠️ ALERTE BAISSE sur {symbole} : prix à {prix:.2f} ({recul_pct:.1f}% sous le sommet 30j)."
    print(msg)
    subprocess.run(["notify-send", "-u", "critical", "🚨 Alerte Labo Finance", msg], stderr=subprocess.DEVNULL)
else:
    print(f"✅ Aucune alerte critique : le cours de {symbole} reste au-dessus de son seuil de vigilance.")

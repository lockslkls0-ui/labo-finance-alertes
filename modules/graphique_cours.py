#!/usr/bin/env python3
# Module de tracé graphique 6 mois (lancé via subprocess depuis app_trading_labo.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import matplotlib.pyplot as plt
from modules.data_bourse import serie_propre

def graphique_6_mois(symbole="TTE.PA", periode="6mo"):
    sym = str(symbole).strip().upper() or "TTE.PA"
    cl = serie_propre(sym, periode)
    plt.style.use("dark_background")
    fig, ax = plt.subplots(figsize=(9, 4.5))
    if len(cl) > 0:
        dernier = float(cl.iloc[-1])
        mini = float(cl.min())
        ax.plot(cl.index, cl.values, color="#38bdf8", linewidth=2.2, label=f"{sym} ({dernier:.2f})")
        ax.fill_between(cl.index, cl.values, mini, color="#38bdf8", alpha=0.15)
        ax.set_title(f"Évolution de {sym} ({periode})", fontsize=13, fontweight="bold")
        ax.legend(loc="upper left")
    else:
        ax.text(0.5, 0.5, f"Aucune donnée pour {sym}", ha="center", va="center", color="#f87171")
    ax.grid(True, linestyle="--", alpha=0.3)
    fig.autofmt_xdate()
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    sym_arg = sys.argv[1] if len(sys.argv) > 1 else "TTE.PA"
    graphique_6_mois(sym_arg, "6mo")

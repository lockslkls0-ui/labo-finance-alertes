import matplotlib.pyplot as plt
from modules.data_bourse import serie_propre

def graphique_6_mois(symbole, periode="6mo"):
    sym = str(symbole).strip().upper() or "TTE.PA"
    cl = serie_propre(sym, periode)
    plt.style.use("dark_background")
    fig, ax = plt.subplots(figsize=(9, 4.5))
    if len(cl) > 0:
        ax.plot(cl.index, cl.values, color="#38bdf8", linewidth=2.2, label=f"{sym} ({float(cl.iloc[-1]):.2f})")
        ax.fill_between(cl.index, cl.values, float(cl.min()), color="#38bdf8", alpha=0.15)
        ax.set_title(f"Cours {sym} ({periode})", fontsize=13, fontweight="bold")
        ax.legend(loc="upper left")
    else:
        ax.text(0.5, 0.5, f"Aucune donnée pour {sym}", ha="center", va="center", color="#f87171")
    ax.grid(True, linestyle="--", alpha=0.3)
    fig.autofmt_xdate()
    plt.tight_layout()
    plt.show()

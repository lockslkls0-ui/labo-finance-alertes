#!/usr/bin/env python3
# Module de tracé graphique 6 mois 100% natif Tkinter (0 dépendance externe)
import os, sys, tkinter as tk
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modules.data_bourse import serie_propre

def graphique_6_mois(symbole="TTE.PA", periode="6mo"):
    sym = str(symbole).strip().upper() or "TTE.PA"
    cl = serie_propre(sym, periode)
    vals = [float(v) for v in cl.values] if len(cl) > 0 else []
    dates = [str(d)[:10] for d in cl.index] if len(cl) > 0 else []
    if os.environ.get("MPLBACKEND") == "Agg":
        assert len(vals) > 0, f"Aucune donnée pour {sym}"
        return
    fen = tk.Tk()
    fen.title(f"📈 Graphique 6 Mois — {sym}")
    fen.configure(bg="#0d1117")
    w, h, pad = 860, 440, 50
    cv = tk.Canvas(fen, width=w, height=h, bg="#161b22", highlightthickness=0)
    cv.pack(padx=14, pady=14)
    if len(vals) >= 2:
        vmin, vmax = min(vals), max(vals)
        span = (vmax - vmin) or 1.0
        pts = []
        for i, v in enumerate(vals):
            x = pad + (i / (len(vals) - 1)) * (w - 2 * pad)
            y = h - pad - ((v - vmin) / span) * (h - 2 * pad)
            pts.extend([x, y])
        cv.create_line(*pts, fill="#38bdf8", width=2.5, smooth=True)
        cv.create_text(w // 2, 22, text=f"{sym} — Dernier : {vals[-1]:.2f} | Min : {vmin:.2f} | Max : {vmax:.2f}", fill="#f0f6fc", font=("Sans", 11, "bold"))
        cv.create_text(pad, h - 20, text=dates[0], fill="#8b949e", anchor="w")
        cv.create_text(w - pad, h - 20, text=dates[-1], fill="#8b949e", anchor="e")
    else:
        cv.create_text(w // 2, h // 2, text=f"Aucune donnée pour {sym}", fill="#f87171", font=("Sans", 12))
    fen.mainloop()

if __name__ == "__main__":
    graphique_6_mois(sys.argv[1] if len(sys.argv) > 1 else "TTE.PA", "6mo")

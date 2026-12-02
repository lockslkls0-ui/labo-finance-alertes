#!/usr/bin/env python3
import os, sys, tkinter as tk
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modules.data_bourse import serie_propre

symbole = sys.argv.pop(1) if len(sys.argv) > 1 else "TTE.PA"
cl = serie_propre(symbole, "6mo")

if len(cl) < 10:
    print("❌ Données insuffisantes pour tracer le graphique.")
    sys.exit(1)

if os.environ.get("MPLBACKEND") == "Agg":
    sys.exit(0)

closes = [float(v) for v in cl.values]
dates = [str(d)[:10] for d in cl.index]
p_min, p_max = min(closes), max(closes)
p_actuel = closes[-1]
mm20 = cl.rolling(20).mean().bfill().tolist()

root = tk.Tk()
root.title(f"📈 Graphique Technique 6 Mois — {symbole}")
root.geometry("860x480")
root.configure(bg="#0d1117")

W, H, PAD = 820, 380, 45
tk.Label(root, text=f"📈 COURBE DES PRIX (6 MOIS) — {symbole} | Actuel : {p_actuel:.2f} | Min : {p_min:.2f} | Max : {p_max:.2f}",
         font=("Sans", 11, "bold"), fg="#58a6ff", bg="#0d1117", pady=8).pack()

cv = tk.Canvas(root, width=W, height=H, bg="#161b22", highlightthickness=1, highlightbackground="#30363d")
cv.pack(padx=15, pady=5)

def y_pos(val):
    if p_max == p_min:
        return H / 2
    return H - PAD - ((val - p_min) / (p_max - p_min)) * (H - 2 * PAD)

def x_pos(idx):
    return PAD + (idx / (len(closes) - 1)) * (W - 2 * PAD)

# Lignes horizontales Support (Bas) et Résistance (Haut)
y_sup, y_res = y_pos(p_min), y_pos(p_max)
cv.create_line(PAD, y_res, W - PAD, y_res, fill="#f85149", dash=(4, 4), width=1)
cv.create_text(PAD + 5, y_res - 10, text=f"Résistance 6m : {p_max:.2f}", fill="#f85149", anchor="w", font=("Sans", 9, "bold"))

cv.create_line(PAD, y_sup, W - PAD, y_sup, fill="#3fb950", dash=(4, 4), width=1)
cv.create_text(PAD + 5, y_sup + 12, text=f"Support 6m : {p_min:.2f}", fill="#3fb950", anchor="w", font=("Sans", 9, "bold"))

# Courbe Moyenne Mobile 20j (Orange)
pts_mm = []
for i, v in enumerate(mm20):
    pts_mm.extend([x_pos(i), y_pos(v)])
cv.create_line(pts_mm, fill="#d29922", width=1.5)

# Courbe des prix (Bleu clair)
pts_prix = []
for i, v in enumerate(closes):
    pts_prix.extend([x_pos(i), y_pos(v)])
cv.create_line(pts_prix, fill="#58a6ff", width=2.5)

# Point final
cv.create_oval(x_pos(len(closes)-1)-4, y_pos(p_actuel)-4, x_pos(len(closes)-1)+4, y_pos(p_actuel)+4, fill="#ffffff", outline="#58a6ff")
cv.create_text(PAD, H - 12, text=f"Début : {dates.pop(0)}", fill="#8b949e", anchor="w", font=("Sans", 8))
cv.create_text(W - PAD, H - 12, text=f"Fin : {dates.pop(-1)}", fill="#8b949e", anchor="e", font=("Sans", 8))

tk.Label(root, text="🔵 Bleu : Prix de clôture   |   🟠 Orange : Moyenne Mobile 20j   |   🔴 Rouge : Plafond 6m   |   🟢 Vert : Plancher 6m",
         font=("Sans", 9), fg="#c9d1d9", bg="#0d1117", pady=6).pack()

root.mainloop()

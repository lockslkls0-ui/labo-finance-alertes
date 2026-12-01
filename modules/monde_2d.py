import tkinter as tk
import json, os, math

SAVE = os.path.expanduser("~/labo_finance/donnees/sauvegarde_joueur.json")
d = json.load(open(SAVE, encoding="utf-8")) if os.path.exists(SAVE) else {"cash": 1000000, "actions": {}, "biens": [], "prestige": 0, "mois": 1}
biens = d.get("biens", [])
actions = {k: v for k, v in d.get("actions", {}).items() if v > 0}

root = tk.Tk()
root.title("🏝️ Baie de Nouméa 2.5D — Ton Empire & Portefeuille")
root.geometry("960x540")
cv = tk.Canvas(root, width=960, height=540, bg="#0ea5e9", highlightthickness=0)
cv.pack(fill="both", expand=True)

# 1. Ciel dégradé + Soleil + Mont-Dore en 2.5D
for i, col in enumerate(("#0284c7", "#0ea5e9", "#38bdf8", "#7dd3fc", "#bae6fd")):
    cv.create_rectangle(0, i*44, 960, (i+1)*44, fill=col, outline="")
cv.create_oval(810, 35, 890, 115, fill="#fef08a", outline="#fde047", width=4)
cv.create_polygon(0, 220, 160, 135, 340, 220, fill="#1e3a8a", outline="")
cv.create_polygon(220, 220, 440, 115, 680, 220, fill="#1d4ed8", outline="")
cv.create_polygon(560, 220, 770, 145, 960, 220, fill="#2563eb", outline="")

# 2. Lagon turquoise + Vagues animées + Promenade + Route 2.5D
cv.create_rectangle(0, 220, 960, 330, fill="#06b6d4", outline="")
vagues = [cv.create_line(x, 245 + (x%3)*22, x+55, 245 + (x%3)*22, fill="#cffafe", width=2) for x in range(30, 920, 110)]
cv.create_rectangle(0, 330, 960, 415, fill="#fde68a", outline="")
cv.create_rectangle(0, 415, 960, 540, fill="#1e293b", outline="")
cv.create_line(0, 415, 960, 415, fill="#94a3b8", width=4)
for x in range(15, 960, 90):
    cv.create_rectangle(x, 472, x+48, 480, fill="#f8fafc", outline="")

# 3. Panneau Boursier Lumineux de la Ville (affiche tes vraies actions détenues)
cv.create_rectangle(675, 210, 690, 355, fill="#334155", outline="#0f172a")
cv.create_rectangle(560, 130, 810, 220, fill="#090d16", outline="#38bdf8", width=3)
cv.create_text(685, 146, text="📡 BOURSE EN DIRECT (PORTEFEUILLE)", fill="#38bdf8", font=("Monospace", 8, "bold"))
txt_act = " | ".join([f"{k}: {v} act." for k, v in list(actions.items())[:3]]) if actions else "Aucune action (Achète sur le panneau !)"
cv.create_text(685, 180, text=txt_act, fill="#4ade80", font=("Monospace", 9, "bold"), width=230)

# 4. Cocotiers décoratifs en perspective
for cx in (45, 365, 895):
    cv.create_line(cx, 355, cx+8, 265, fill="#78350f", width=7)
    for dx, dy in ((-32, -8), (34, -6), (-24, -24), (26, -22), (0, -30)):
        cv.create_oval(cx+8+dx-16, 265+dy-7, cx+8+dx+16, 265+dy+7, fill="#15803d", outline="#14532d")

# 5. Bâtiment en 2.5D isométrique selon tes achats
if any("Villa" in b for b in biens):
    cv.create_polygon(90, 220, 260, 220, 295, 195, 125, 195, fill="#ef4444", outline="#0f172a")
    cv.create_rectangle(90, 220, 260, 355, fill="#f8fafc", outline="#0f172a", width=2)
    cv.create_polygon(260, 220, 295, 195, 295, 330, 260, 355, fill="#cbd5e1", outline="#0f172a")
    cv.create_oval(270, 345, 355, 380, fill="#38bdf8", outline="#ffffff", width=2)
    cv.create_text(185, 180, text="🏰 VILLA LUXE & PISCINE", fill="#0f172a", font=("Sans", 9, "bold"))
elif any("Studio" in b for b in biens):
    cv.create_rectangle(105, 185, 235, 355, fill="#e2e8f0", outline="#0f172a", width=2)
    cv.create_polygon(235, 185, 270, 165, 270, 335, 235, 355, fill="#94a3b8", outline="#0f172a")
    for wy in (205, 245, 285):
        cv.create_rectangle(125, wy, 160, wy+25, fill="#38bdf8")
        cv.create_rectangle(180, wy, 215, wy+25, fill="#38bdf8")
    cv.create_text(175, 150, text="🏢 RÉSIDENCE ANSE VATA", fill="#0f172a", font=("Sans", 9, "bold"))
else:
    cv.create_polygon(115, 355, 175, 275, 235, 355, fill="#f97316", outline="#0f172a", width=2)
    cv.create_polygon(175, 275, 235, 355, 260, 340, 200, 265, fill="#c2410c", outline="#0f172a")
    cv.create_text(180, 252, text="⛺ CAMPEMENT DÉBUTANT", fill="#0f172a", font=("Sans", 9, "bold"))

# 6. Catamaran 2.5D sur le lagon
if any("Catamaran" in b for b in biens):
    cv.create_polygon(430, 280, 545, 280, 525, 298, 445, 298, fill="#ffffff", outline="#0f172a", width=2)
    cv.create_polygon(485, 195, 485, 276, 535, 276, fill="#fef08a", outline="#0f172a")
    cv.create_text(485, 180, text="⛵ CATAMARAN", fill="#0f172a", font=("Sans", 8, "bold"))

# 7. Véhicule 2.5D multi-pièces animé sur la route
objs_veh = []
vx = 220
if any("Pick-up" in b for b in biens):
    objs_veh.append(cv.create_rectangle(vx, 432, vx+130, 466, fill="#16a34a", outline="#0f172a", width=2))
    objs_veh.append(cv.create_rectangle(vx+65, 412, vx+125, 432, fill="#15803d", outline="#0f172a"))
    objs_veh.append(cv.create_rectangle(vx+88, 416, vx+120, 430, fill="#bae6fd"))
    objs_veh.append(cv.create_oval(vx+15, 456, vx+41, 482, fill="#090d16", outline="#cbd5e1", width=3))
    objs_veh.append(cv.create_oval(vx+90, 456, vx+116, 482, fill="#090d16", outline="#cbd5e1", width=3))
    objs_veh.append(cv.create_text(vx+65, 398, text="🛻 4x4 HILUX VIP", fill="#ffffff", font=("Sans", 9, "bold")))
elif any("Citadine" in b for b in biens):
    objs_veh.append(cv.create_rectangle(vx, 438, vx+105, 466, fill="#ef4444", outline="#0f172a", width=2))
    objs_veh.append(cv.create_polygon(vx+20, 438, vx+35, 418, vx+80, 418, vx+92, 438, fill="#dc2626", outline="#0f172a"))
    objs_veh.append(cv.create_oval(vx+14, 456, vx+36, 478, fill="#090d16", outline="#cbd5e1", width=2))
    objs_veh.append(cv.create_oval(vx+70, 456, vx+92, 478, fill="#090d16", outline="#cbd5e1", width=2))
    objs_veh.append(cv.create_text(vx+52, 405, text="🚗 CITADINE", fill="#ffffff", font=("Sans", 9, "bold")))
else:
    objs_veh.append(cv.create_oval(vx+6, 415, vx+24, 433, fill="#fde047", outline="#0f172a"))
    objs_veh.append(cv.create_rectangle(vx+5, 433, vx+25, 462, fill="#3b82f6", outline="#0f172a"))
    objs_veh.append(cv.create_text(vx+15, 402, text="🚶 INVESTISSEUR", fill="#ffffff", font=("Sans", 9, "bold")))

# 8. HUD Supérieur Pro
cv.create_rectangle(12, 10, 948, 46, fill="#090d16", outline="#38bdf8", width=2)
hud = f"💵 CASH : {d.get('cash', 0):,.0f} F CFP   |   📅 MOIS #{d.get('mois', 1)}   |   ⭐ PRESTIGE : {d.get('prestige', 0)} pts   |   🏠 BIENS : {len(biens)}   |   📈 ACTIONS : {sum(actions.values())}"
cv.create_text(480, 28, text=hud, fill="#38bdf8", font=("Sans", 10, "bold"))

tick = 0
def animer():
    global tick
    tick += 1
    for item in objs_veh:
        cv.move(item, 2.5, 0)
    if next(iter(cv.bbox(next(iter(objs_veh))))) > 960:
        for item in objs_veh:
            cv.move(item, -1080, 0)
    for i, vg in enumerate(vagues):
        cv.move(vg, math.sin(tick * 0.1 + i) * 0.6, 0)
    root.after(28, animer)

animer()
root.mainloop()

import tkinter as tk
import json, os

SAVE = os.path.expanduser("~/labo_finance/donnees/sauvegarde_joueur.json")
d = json.load(open(SAVE, encoding="utf-8")) if os.path.exists(SAVE) else {"cash": 1000000, "biens": [], "prestige": 0, "mois": 1}
biens = d.get("biens", [])

root = tk.Tk()
root.title("🏝️ Monde 2D — Ton Évolution & Patrimoine (Nouméa)")
root.geometry("860x440")
cv = tk.Canvas(root, width=860, height=440, bg="#1e90ff", highlightthickness=0)
cv.pack(fill="both", expand=True)

# Ciel, Soleil, Lagon et Route
cv.create_rectangle(0, 0, 860, 250, fill="#38bdf8", outline="")
cv.create_oval(720, 30, 790, 100, fill="#fde047", outline="")
cv.create_rectangle(0, 250, 860, 310, fill="#0284c7", outline="")
cv.create_rectangle(0, 310, 860, 370, fill="#eab308", outline="")
cv.create_rectangle(0, 370, 860, 440, fill="#334155", outline="")
for x in range(20, 860, 80):
    cv.create_rectangle(x, 402, x + 40, 408, fill="#f8fafc", outline="")

# 1. Logement (selon tes achats)
if any("Villa" in b for b in biens):
    cv.create_rectangle(60, 160, 290, 310, fill="#f8fafc", outline="#0f172a", width=2)
    cv.create_polygon(45, 160, 175, 95, 305, 160, fill="#dc2626", outline="#0f172a")
    cv.create_rectangle(100, 200, 150, 240, fill="#7dd3fc")
    cv.create_rectangle(200, 200, 250, 240, fill="#7dd3fc")
    cv.create_rectangle(155, 250, 195, 310, fill="#78350f")
    cv.create_text(175, 80, text="🏰 VILLA VUE MER NOUMÉA", font=("Sans", 10, "bold"), fill="#0f172a")
elif any("Studio" in b for b in biens):
    cv.create_rectangle(90, 190, 240, 310, fill="#e2e8f0", outline="#0f172a", width=2)
    cv.create_polygon(80, 190, 165, 145, 250, 190, fill="#2563eb")
    cv.create_rectangle(145, 255, 185, 310, fill="#78350f")
    cv.create_text(165, 130, text="🏢 STUDIO ANSE VATA", font=("Sans", 10, "bold"), fill="#0f172a")
else:
    cv.create_polygon(110, 310, 165, 240, 220, 310, fill="#f97316", outline="#0f172a")
    cv.create_text(165, 225, text="⛺ Tente Débutant", font=("Sans", 9, "bold"), fill="#0f172a")

# 2. Catamaran sur le lagon
if any("Catamaran" in b for b in biens):
    cv.create_polygon(560, 275, 670, 275, 650, 292, 580, 292, fill="#ffffff", outline="#0f172a")
    cv.create_polygon(615, 190, 615, 270, 660, 270, fill="#fef08a", outline="#0f172a")
    cv.create_text(615, 175, text="⛵ CATAMARAN LAGON", font=("Sans", 9, "bold"), fill="#0f172a")

# 3. Véhicule sur la route (animé)
veh_x = 360
if any("Pick-up" in b for b in biens):
    veh = cv.create_rectangle(veh_x, 340, veh_x + 115, 382, fill="#16a34a", outline="#0f172a", width=2)
    lbl_v = cv.create_text(veh_x + 55, 325, text="🛻 4x4 HILUX", font=("Sans", 9, "bold"), fill="#ffffff")
elif any("Citadine" in b for b in biens):
    veh = cv.create_rectangle(veh_x, 348, veh_x + 90, 382, fill="#ef4444", outline="#0f172a", width=2)
    lbl_v = cv.create_text(veh_x + 45, 333, text="🚗 CITADINE", font=("Sans", 9, "bold"), fill="#ffffff")
elif any("Vélo" in b for b in biens):
    veh = cv.create_oval(veh_x, 355, veh_x + 45, 385, outline="#fde047", width=3)
    lbl_v = cv.create_text(veh_x + 22, 340, text="🚲 VÉLO ÉLEC", font=("Sans", 9, "bold"), fill="#ffffff")
else:
    veh = cv.create_rectangle(veh_x, 345, veh_x + 22, 385, fill="#facc15", outline="#0f172a")
    lbl_v = cv.create_text(veh_x + 11, 330, text="🚶 À PIED", font=("Sans", 9, "bold"), fill="#ffffff")

# HUD Supérieur (Cash, Mois, Prestige)
cv.create_rectangle(10, 10, 850, 48, fill="#0f172a", outline="#38bdf8")
hud_txt = f"💵 CASH : {d.get('cash', 0):,.0f} F CFP   |   📅 MOIS #{d.get('mois', 1)}   |   ⭐ PRESTIGE : {d.get('prestige', 0)} pts   |   🏠 BIENS : {len(biens)}"
cv.create_text(430, 29, text=hud_txt, fill="#38bdf8", font=("Sans", 11, "bold"))

def animer():
    cv.move(veh, 2, 0)
    cv.move(lbl_v, 2, 0)
    if cv.bbox(veh)[0] > 860:
        cv.move(veh, -920, 0)
        cv.move(lbl_v, -920, 0)
    root.after(30, animer)

animer()
root.mainloop()

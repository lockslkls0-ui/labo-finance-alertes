import json, os, sys
import yfinance as yf

SAVE = os.path.expanduser("~/labo_finance/donnees/sauvegarde_joueur.json")

BOUTIQUE = [
    ("velo", "🚲 Vélo Électrique", 150000, 0, 5, "Transport économique"),
    ("clio", "🚗 Citadine d'occasion", 950000, 0, 12, "+12 Prestige"),
    ("hilux", "🛻 Pick-up 4x4 Neuf", 4500000, 0, 30, "+30 Prestige | Débloque statut Cadre"),
    ("appart", "🏢 Studio Anse Vata", 18000000, 95000, 60, "+95 000 F/mois de loyer"),
    ("bateau", "⛵ Catamaran Lagon", 35000000, 0, 100, "+100 Prestige"),
    ("villa", "🏰 Villa Vue Mer Nouméa", 85000000, 350000, 250, "+350 000 F/mois de loyer")
]

CARRIERES = [
    (0, 0, "🛠️ Petit Boulot / Débutant", 180000),
    (1500000, 10, "💻 Technicien / Employé Qualifié", 320000),
    (5000000, 30, "📊 Cadre / Ingénieur", 550000),
    (20000000, 80, "🏢 Directeur / Chef d'Entreprise", 1200000),
    (60000000, 200, "👑 Magnat du Pacifique", 3500000)
]

def charger():
    if not os.path.exists(SAVE):
        data = {"cash": 1000000.0, "actions": {}, "biens": [], "prestige": 0, "mois": 1}
        sauver(data)
        return data
    d = json.load(open(SAVE, encoding="utf-8"))
    d.setdefault("mois", 1)
    return d

def sauver(data):
    os.makedirs(os.path.dirname(SAVE), exist_ok=True)
    json.dump(data, open(SAVE, "w", encoding="utf-8"), indent=2, ensure_ascii=False)

def get_prix_cfp(sym):
    t = yf.Ticker(sym)
    h = t.history(period="5d")
    if h.empty:
        return 0.0
    p = float(h["Close"].dropna().iloc[-1])
    dev = t.info.get("currency", "EUR")
    return round(p * (119.33 if dev == "EUR" else 110.0), 0)

def calcul_metier_et_rentes(d, patrimoine):
    metier, salaire = CARRIERES[0][2], CARRIERES[0][3]
    for seuil_pat, seuil_pres, titre, sal in CARRIERES:
        if patrimoine >= seuil_pat or d["prestige"] >= seuil_pres:
            metier, salaire = titre, sal
    rentes = sum(b[3] for b in BOUTIQUE if b[1] in d["biens"])
    return metier, salaire, rentes

def etat_complet():
    d = charger()
    val_actions = 0.0
    lignes_act = []
    for sym, qte in d["actions"].items():
        if qte > 0:
            p = get_prix_cfp(sym)
            tot = p * qte
            val_actions += tot
            lignes_act.append(f"  • {sym:<8} : {qte} action(s) x {p:,.0f} F = {tot:,.0f} F")
    patrimoine = d["cash"] + val_actions + sum(b[2] for b in BOUTIQUE if b[1] in d["biens"])
    metier, salaire, rentes = calcul_metier_et_rentes(d, patrimoine)

    print(f"\n🎮 PROFIL VIE & BOURSE (Mois #{d['mois']}) | PRESTIGE : {d['prestige']} pts")
    print(f"💼 Métier actuel     : {metier} (Salaire : +{salaire:,.0f} F/mois)")
    print(f"🏘️ Rentes locatives  : +{rentes:,.0f} F/mois | 🧾 Charges vie : -85,000 F/mois")
    print(f"💵 Cash disponible   : {d['cash']:,.0f} F CFP")
    print(f"📊 Valeur Actions    : {val_actions:,.0f} F CFP")
    print(f"🏆 PATRIMOINE TOTAL  : {patrimoine:,.0f} F CFP\n")
    print("📦 PORTEFEUILLE D'ACTIONS :")
    print("\n".join(lignes_act) if lignes_act else "  (Aucune action détenue)")
    print("\n🛒 BOUTIQUE STYLE DE VIE & IMMOBILIER (Code -> Prix) :")
    for code, nom, prix, rente, pres, desc in BOUTIQUE:
        statut = "✅ ACQUIS" if nom in d["biens"] else f"{prix:,.0f} F"
        print(f"  [{code:<6}] {nom:<24} : {statut:<14} | {desc}")

if __name__ == "__main__":
    cmd = sys.argv.pop(1) if len(sys.argv) > 1 else "etat"
    d = charger()
    if cmd == "travailler":
        val_act = sum(get_prix_cfp(s) * q for s, q in d["actions"].items() if q > 0)
        pat = d["cash"] + val_act + sum(b[2] for b in BOUTIQUE if b[1] in d["biens"])
        metier, salaire, rentes = calcul_metier_et_rentes(d, pat)
        net = salaire + rentes - 85000
        d["cash"] += net
        d["mois"] += 1
        d["prestige"] += 2
        sauver(d)
        print(f"💼 MOIS TRAVAILLÉ ({metier}) : Salaire +{salaire:,.0f} F + Rentes +{rentes:,.0f} F - Charges 85,000 F = {net:+,.0f} F CFP !")
    elif cmd == "acheter_action":
        sym = sys.argv.pop(1).upper()
        qte = int(sys.argv.pop(1))
        prix = get_prix_cfp(sym)
        cout = prix * qte
        if prix <= 0:
            print("❌ Symbole introuvable.")
        elif d["cash"] >= cout:
            d["cash"] -= cout
            d["actions"][sym] = d["actions"].get(sym, 0) + qte
            sauver(d)
            print(f"✅ Achat réussi : {qte} x {sym} pour {cout:,.0f} F CFP !")
        else:
            print(f"❌ Cash insuffisant ({d['cash']:,.0f} F disponibles pour {cout:,.0f} F requis).")
    elif cmd == "vendre_action":
        sym = sys.argv.pop(1).upper()
        qte = int(sys.argv.pop(1))
        if d["actions"].get(sym, 0) >= qte:
            prix = get_prix_cfp(sym)
            gain = prix * qte
            d["actions"][sym] -= qte
            d["cash"] += gain
            sauver(d)
            print(f"💰 Vente réussie : {qte} x {sym} pour +{gain:,.0f} F CFP !")
        else:
            print(f"❌ Tu ne possèdes pas assez d'actions {sym}.")
    elif cmd == "acheter_bien":
        code = sys.argv.pop(1).lower()
        trouve = next((b for b in BOUTIQUE if b[0] == code), None)
        if not trouve:
            print("❌ Code boutique inconnu.")
        elif trouve[1] in d["biens"]:
            print("ℹ️ Tu possèdes déjà ce bien !")
        elif d["cash"] >= trouve[2]:
            d["cash"] -= trouve[2][2]
            d["biens"].append(trouve[1])
            d["prestige"] += trouve[4][4]
            sauver(d)
            print(f"🎉 FÉLICITATIONS ! Tu as acquis : {trouve[1]} !")
        else:
            print(f"❌ Cash insuffisant ({trouve[2]:,.0f} F requis).")
    etat_complet()

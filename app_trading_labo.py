import tkinter as tk
from tkinter import scrolledtext, simpledialog
import subprocess, os, json, threading

ROOT = os.path.expanduser("~/labo_finance")

class LaboFinanceApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📊 Labo Finance & Alertes v1.1 Pro — Analyse, Portefeuille & Académie")
        self.root.geometry("950x680")
        self.root.configure(bg="#0d1117")

        hdr = tk.Frame(root, bg="#161b22", pady=10)
        hdr.pack(fill="x")
        tk.Label(hdr, text="📊 LABO FINANCE & ALERTES v1.1 PRO", font=("Sans", 13, "bold"), fg="#58a6ff", bg="#161b22").pack()
        tk.Label(hdr, text="Analyse fondamentale, graphiques, portefeuille fictif diversifié, rapports HTML et formation (0 accès bancaire)", font=("Sans", 9), fg="#8b949e", bg="#161b22").pack()

        bar = tk.Frame(root, bg="#0d1117", pady=8)
        bar.pack(fill="x", padx=15)
        tk.Label(bar, text="Symbole :", fg="#c9d1d9", bg="#0d1117", font=("Sans", 10, "bold")).pack(side="left")
        self.ent_sym = tk.Entry(bar, width=12, font=("Sans", 11, "bold"), bg="#21262d", fg="#ffffff", insertbackground="white")
        self.ent_sym.insert(0, "TTE.PA")
        self.ent_sym.pack(side="left", padx=8)

        for sym, nom in [("TTE.PA", "Total"), ("AIR.PA", "Airbus"), ("ERA.PA", "Eramet"), ("MC.PA", "LVMH"), ("AAPL", "Apple"), ("NVDA", "Nvidia")]:
            b = tk.Button(bar, text=f"{nom}", bg="#21262d", fg="#c9d1d9", relief="flat", padx=7, command=lambda s=sym: self.set_sym(s))
            b.pack(side="left", padx=3)

        tk.Button(bar, text="➕ Ajouter à ma Watchlist", bg="#238636", fg="white", relief="flat", padx=8, command=self.ajouter_watchlist).pack(side="right")

        btns = tk.Frame(root, bg="#0d1117", pady=4)
        btns.pack(fill="x", padx=15)

        self.creer_btn(btns, "🔍 1. Santé & Bilan", "#1f6feb", self.lancer_sonde, 0, 0)
        self.creer_btn(btns, "📈 2. Graphique 6 Mois", "#0969da", self.lancer_graphique, 0, 1)
        self.creer_btn(btns, "📡 3. Scanner Watchlist", "#8957e5", self.lancer_scanner, 0, 2)
        self.creer_btn(btns, "🤖 4. Simuler Bot (1 Action)", "#238636", self.lancer_simu, 1, 0)
        self.creer_btn(btns, "💼 5. Portefeuille Diversifié", "#2ea043", self.lancer_portefeuille, 1, 1)
        self.creer_btn(btns, "🚨 6. Vérifier Alerte Baisse", "#d29922", self.lancer_alerte, 1, 2)
        self.creer_btn(btns, "📄 7. Rapport HTML / PDF", "#30363d", self.lancer_rapport_html, 2, 0)
        self.creer_btn(btns, "📜 8. Journal des Alertes", "#30363d", self.afficher_journal, 2, 1)
        self.creer_btn(btns, "⚡ 9. Guide Express", "#21262d", self.guide_express, 2, 2)
        self.creer_btn(btns, "🎓 10. Académie Complète", "#21262d", self.academie_complete, 3, 0)
        self.creer_btn(btns, "⚖️ 11. Règles & Sécurité", "#21262d", self.transparence, 3, 1)
        self.creer_btn(btns, "🗑️ 12. Réinitialiser Watchlist", "#21262d", self.reset_watchlist, 3, 2)

        self.zone = scrolledtext.ScrolledText(root, font=("Monospace", 10), bg="#161b22", fg="#e6edf3", insertbackground="white", padx=12, pady=12)
        self.zone.pack(fill="both", expand=True, padx=15, pady=10)
        self.ecrire("✔ Labo Finance v1.1 Pro prêt.\nNouveautés : Watchlist personnalisable, Portefeuille Diversifié fictif et Export Rapport HTML.\n")

    def creer_btn(self, parent, txt, col, cmd, r, c):
        b = tk.Button(parent, text=txt, bg=col, fg="white", font=("Sans", 9, "bold"), relief="flat", pady=6, command=cmd)
        b.grid(row=r, column=c, sticky="ew", padx=4, pady=3)
        parent.columnconfigure(c, weight=1)

    def set_sym(self, s):
        self.ent_sym.delete(0, tk.END)
        self.ent_sym.insert(0, s)

    def ecrire(self, txt):
        self.zone.insert(tk.END, txt + "\n")
        self.zone.see(tk.END)

    def exec_cmd(self, cmd_list):
        self.zone.delete("1.0", tk.END)
        self.ecrire("⏳ Traitement en cours...\n")
        def run():
            res = subprocess.run(cmd_list, capture_output=True, text=True)
            out = res.stdout + ("\n⚠️ Note :\n" + res.stderr if res.stderr else "")
            self.root.after(0, lambda: self.afficher_resultat(out))
        threading.Thread(target=run, daemon=True).start()

    def afficher_resultat(self, out):
        self.zone.delete("1.0", tk.END)
        self.ecrire(out)

    def ajouter_watchlist(self):
        sym = self.ent_sym.get().strip().upper()
        if not sym:
            return
        nom = simpledialog.askstring("Watchlist", f"Nom de l'entreprise pour {sym} :", initialvalue=sym)
        if not nom:
            return
        wl_p = f"{ROOT}/donnees/watchlist.json"
        wl = json.load(open(wl_p, encoding="utf-8")) if os.path.exists(wl_p) else []
        wl.append([sym, nom])
        json.dump(wl, open(wl_p, "w", encoding="utf-8"), indent=2)
        self.ecrire(f"✔ {nom} ({sym}) ajouté à ta Watchlist personnalisée !")

    def reset_watchlist(self):
        wl_p = f"{ROOT}/donnees/watchlist.json"
        if os.path.exists(wl_p):
            os.remove(wl_p)
        self.ecrire("✔ Watchlist réinitialisée aux 10 valeurs par défaut.")

    def lancer_sonde(self):
        s = self.ent_sym.get().strip() or "TTE.PA"
        self.exec_cmd(["python3", f"{ROOT}/modules/sonde_entreprise.py", s])

    def lancer_graphique(self):
        s = self.ent_sym.get().strip() or "TTE.PA"
        subprocess.Popen(["python3", f"{ROOT}/modules/graphique_cours.py", s])
        self.ecrire(f"📈 Fenêtre graphique ouverte pour {s}.")

    def lancer_scanner(self):
        self.exec_cmd(["python3", f"{ROOT}/modules/scanner_marche.py"])

    def lancer_simu(self):
        s = self.ent_sym.get().strip() or "TTE.PA"
        self.exec_cmd(["python3", f"{ROOT}/modules/simulateur_bot.py", s])

    def lancer_portefeuille(self):
        self.exec_cmd(["python3", f"{ROOT}/modules/portefeuille_fictif.py"])

    def lancer_alerte(self):
        s = self.ent_sym.get().strip() or "TTE.PA"
        self.exec_cmd(["python3", f"{ROOT}/modules/alerte_seuil.py", s])

    def lancer_rapport_html(self):
        self.exec_cmd(["python3", f"{ROOT}/modules/export_rapport_html.py"])

    def afficher_journal(self):
        self.zone.delete("1.0", tk.END)
        csv_p = f"{ROOT}/logs/historique_alertes.csv"
        if not os.path.exists(csv_p):
            self.ecrire("📜 Aucune alerte archivée. Lance d'abord '📡 3. Scanner Watchlist'.")
            return
        self.ecrire("📜 HISTORIQUE DES SIGNAUX & ALERTES ARCHIVÉS :\n")
        with open(csv_p, encoding="utf-8") as f:
            self.ecrire(f.read())

    def guide_express(self):
        self.zone.delete("1.0", tk.END)
        self.ecrire("""⚡ GUIDE EXPRESS — L'ESSENTIEL EN 4 POINTS SIMPLES

1. ACHETER UNE ACTION = ACHETER UNE PART D'ENTREPRISE :
   • Si l'entreprise gagne de l'argent et grandit, sa valeur monte. Si elle s'endette trop ou perd des clients, elle baisse.

2. LA RÈGLE DES 2 FEUX VERTS :
   • Feu 1 (Solidité) : L'entreprise a du cash et fait des bénéfices (bouton 1).
   • Feu 2 (Prix raisonnable) : Le RSI est bas (< 35) ou proche du support (bouton 2 et 3).

3. NE JAMAIS METTRE TOUS SES OEUFS DANS LE MÊME PANIER :
• Teste le bouton '💼 5. Portefeuille Diversifié' pour voir comment répartir un capital fictif sur plusieurs secteurs réduit le risque global.
4. RÔLE DE CETTE APPLICATION :
• Elle fait les calculs mathématiques et t'alerte. Elle ne touche jamais à ton argent.
""")

    def academie_complete(self):
self.zone.delete("1.0", tk.END)
self.ecrire("""🎓 ACADÉMIE BOURSE COMPLÈTE — COMPRENDRE LE FONCTIONNEMENT RÉEL
CHAPITRE 1 : COMMENT FONCTIONNE UNE BOURSE ?
• Une bourse (Euronext Paris, NASDAQ, NYSE) est un marché où s'affrontent l'offre (vendeurs) et la demande (acheteurs).
• Le prix affiché à la seconde est simplement le prix de la dernière transaction entre un acheteur et un vendeur.
CHAPITRE 2 : ANALYSE FONDAMENTALE VS ANALYSE TECHNIQUE
• Analyse Fondamentale (Le fond) : On lit les comptes de l'entreprise (Trésorerie, Dettes, Marge nette, Score Z d'Altman) pour savoir si elle est solide ou proche de la faillite.
• Analyse Technique (La forme) : On étie la courbe des prix, les supports (planchers), les résistances (plafonds), la Moyenne Mobile 20 jours et le RSI (force du mouvement).
CHAPITRE 3 : POURQUOI AUCUN ALGORITHME N'EST INFAILLIBLE ?
• Les mathématiques calculent des probabilités basées sur le passé, jamais des certitudes sur l'avenir.
• Une annonce politique, une crise sanitaire, une grève ou une guerre peut faire chuter un cours de 20 % en quelques secondes (phénomène de 'Gap' ou 'Slippage'), sautant par-dessus tous les calculs.
CHAPITRE 4 : DIVERSIFICATION & GESTION DU RISQUE
• Les professionnels répartissent toujours leur capital sur plusieurs entreprises et secteurs (énergie, industrie, technologie) afin qu'une baisse sur une société soit compensée par les autres.
""")
def transparence(self):
self.zone.delete("1.0", tk.END)
self.ecrire("""⚖️ TRANSPARENCE, LIMITES & SÉCURITÉ DE L'APPLICATION
• ISOLATION FINANCIÈRE TOTALE : Ce logiciel ne contient aucune connexion bancaire, aucun module de paiement et ne passe aucun ordre réel.
• SOURCE DES DONNÉES : Les cours et bilans proviennent de flux publics (Yahoo Finance) pouvant présenter un léger décalage temporel.
• USAGE STRICTEMENT ÉDUCATIF : Les simulations en F CFP fictifs et les alertes de seuils servent à comprendre les mécanismes financiers et informatiques sans aucun risque.
""")
if name == "main":
root = tk.Tk()
app = LaboFinanceApp(root)
root.mainloop()

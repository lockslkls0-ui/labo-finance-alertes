import tkinter as tk
from tkinter import scrolledtext, simpledialog, messagebox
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

        jeu = tk.Frame(root, bg="#161b22", pady=6)
        jeu.pack(fill="x", padx=15, pady=4)
        tk.Button(jeu, text="🎮 MONDE 2D", bg="#f59e0b", fg="#000000", font=("Sans", 9, "bold"), relief="flat", padx=8, command=self.ouvrir_monde_2d).pack(side="left", padx=4)
        self.lbl_hud = tk.Label(jeu, text="💵 Cash: -- F", fg="#3fb950", bg="#161b22", font=("Sans", 9, "bold"))
        self.lbl_hud.pack(side="right", padx=8)
        self.maj_hud()
        tk.Button(jeu, text="👤 Profil & Boutique", bg="#21262d", fg="white", relief="flat", padx=8, command=self.jeu_etat).pack(side="left", padx=3)
        tk.Button(jeu, text="💼 Travailler (+1 Mois)", bg="#238636", fg="white", relief="flat", padx=8, command=self.jeu_travailler).pack(side="left", padx=3)
        tk.Button(jeu, text="🟢 Acheter Action", bg="#1f6feb", fg="white", relief="flat", padx=8, command=self.jeu_acheter_act).pack(side="left", padx=3)
        tk.Button(jeu, text="🔴 Vendre Action", bg="#da3633", fg="white", relief="flat", padx=8, command=self.jeu_vendre_act).pack(side="left", padx=3)
        tk.Button(jeu, text="🏠 Acheter Bien", bg="#8957e5", fg="white", relief="flat", padx=8, command=self.jeu_acheter_bien).pack(side="left", padx=3)

        self.zone = scrolledtext.ScrolledText(root, font=("Monospace", 10), bg="#161b22", fg="#e6edf3", insertbackground="white", padx=12, pady=12)
        self.zone.pack(fill="both", expand=True, padx=15, pady=10)
        self.zone.bind("<Control-a>", self.tout_selectionner)
        self.zone.bind("<Control-A>", self.tout_selectionner)
        self.root.bind("<Control-f>", self.rechercher_texte)
        self.root.bind("<Control-F>", self.rechercher_texte)

        self.ecrire("✔ Labo Finance v1.1 Pro prêt (Ctrl+F pour rechercher dans les textes).\n")

    def tout_selectionner(self, event=None):
        self.zone.tag_add("sel", "1.0", "end")
        return "break"

    def rechercher_texte(self, event=None):
        mot = simpledialog.askstring("Rechercher (Ctrl+F)", "Mot ou chiffre à chercher :")
        self.zone.tag_remove("trouve", "1.0", "end")
        if not mot:
            return
        pos = "1.0"
        nb = 0
        while True:
            pos = self.zone.search(mot, pos, nocase=True, stopindex="end")
            if not pos:
                break
            fin = f"{pos}+{len(mot)}c"
            self.zone.tag_add("trouve", pos, fin)
            if nb == 0:
                self.zone.see(pos)
            pos = fin
            nb += 1
        self.zone.tag_config("trouve", background="#d29922", foreground="#000000")
        if nb == 0:
            messagebox.showinfo("Recherche", f"Aucun résultat pour '{mot}'.")

    def ouvrir_monde_2d(self):
        subprocess.Popen(["python3", f"{ROOT}/modules/monde_2d.py"])

    def maj_hud(self):
        sp = f"{ROOT}/donnees/sauvegarde_joueur.json"
        if os.path.exists(sp):
            d = json.load(open(sp, encoding="utf-8"))
            self.lbl_hud.config(text=f"💵 {d.get('cash',0):,.0f} F | 📅 M{d.get('mois',1)} | ⭐ {d.get('prestige',0)} pts")
        self.root.after(2000, self.maj_hud)

    def jeu_etat(self):
        self.exec_cmd(["python3", f"{ROOT}/modules/jeu_tycoon.py", "etat"])

    def jeu_travailler(self):
        self.exec_cmd(["python3", f"{ROOT}/modules/jeu_tycoon.py", "travailler"])

    def jeu_acheter_act(self):
        s = self.ent_sym.get().strip().upper() or "TTE.PA"
        q = simpledialog.askinteger("Acheter Action (Jeu)", f"Combien d'actions {s} acheter ?", minvalue=1, initialvalue=1)
        if q:
            self.exec_cmd(["python3", f"{ROOT}/modules/jeu_tycoon.py", "acheter_action", s, str(q)])

    def jeu_vendre_act(self):
        s = self.ent_sym.get().strip().upper() or "TTE.PA"
        q = simpledialog.askinteger("Vendre Action (Jeu)", f"Combien d'actions {s} vendre ?", minvalue=1, initialvalue=1)
        if q:
            self.exec_cmd(["python3", f"{ROOT}/modules/jeu_tycoon.py", "vendre_action", s, str(q)])

    def jeu_acheter_bien(self):
        c = simpledialog.askstring("Boutique Vie", "Code du bien (velo, clio, hilux, appart, bateau, villa) :")
        if c:
            self.exec_cmd(["python3", f"{ROOT}/modules/jeu_tycoon.py", "acheter_bien", c.strip().lower()])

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

    def lire_guide(self, cle):
        self.zone.delete("1.0", tk.END)
        gp = f"{ROOT}/donnees/guides_pedagogiques.json"
        if not os.path.exists(gp):
            subprocess.run(["python3", f"{ROOT}/modules/generer_guides.py"])
        data = json.load(open(gp, encoding="utf-8"))
        self.ecrire(data.get(cle, "Guide introuvable."))

    def guide_express(self):
        self.lire_guide("express")

    def academie_complete(self):
        self.lire_guide("academie")

    def transparence(self):
        self.lire_guide("regles")

if __name__ == "__main__":
    root = tk.Tk()
    app = LaboFinanceApp(root)
    root.mainloop()

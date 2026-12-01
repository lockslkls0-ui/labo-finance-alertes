import json, os
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup
from data_apk import BOUTIQUE, CARRIERES, WATCHLIST, GUIDES
from vue_2d import prix_cfp, Baie25DWidget

class LaboFinanceAPK(App):
    def build(self):
        self.save_file = os.path.join(self.user_data_dir, "save_joueur.json")
        self.d = self.charger()
        root = BoxLayout(orientation="vertical", padding=8, spacing=6)
        self.hud = Label(text=self.txt_hud(), size_hint_y=0.07, bold=True)
        root.add_widget(self.hud)

        top_in = BoxLayout(size_hint_y=0.08, spacing=5)
        self.sym = TextInput(text="TTE.PA", multiline=False)
        self.qte = TextInput(text="1", multiline=False, size_hint_x=0.35)
        top_in.add_widget(self.sym); top_in.add_widget(self.qte)
        root.add_widget(top_in)

        g = GridLayout(cols=3, size_hint_y=0.34, spacing=4)
        boutons = [
            ("1. Santé/Prix", self.act_sonde), ("2. MONDE 2.5D", self.act_monde), ("3. Top 10", self.act_scanner),
            ("4. Simu Bot", self.act_simu), ("5. Profil/Biens", self.act_profil), ("6. Travailler", self.act_travailler),
            ("7. Acheter Act.", self.act_acheter), ("8. Vendre Act.", self.act_vendre), ("9. Acheter Bien", self.act_boutique),
            ("10. Express", lambda _: self.aff(GUIDES.get("express"))), ("11. Académie", lambda _: self.aff(GUIDES.get("academie"))), ("12. Règles", lambda _: self.aff(GUIDES.get("regles")))
        ]
        for titre, fn in boutons:
            g.add_widget(Button(text=titre, font_size="12sp", on_press=fn))
        root.add_widget(g)

        self.out = Label(text="Prêt ! Choisis une action ci-dessus.", size_hint_y=None, halign="left", valign="top")
        self.out.bind(texture_size=self.out.setter("size"))
        sv = ScrollView(size_hint_y=0.51)
        sv.add_widget(self.out)
        root.add_widget(sv)
        return root

    def charger(self):
        if os.path.exists(self.save_file):
            return json.load(open(self.save_file, encoding="utf-8"))
        return {"cash": 1000000.0, "actions": {}, "biens": [], "mois": 1, "prestige": 0}

    def sauver(self):
        json.dump(self.d, open(self.save_file, "w", encoding="utf-8"), indent=2)
        self.hud.text = self.txt_hud()

    def txt_hud(self):
        return f"Cash: {self.d.get('cash',0):,.0f} F | M{self.d.get('mois',1)} | {self.d.get('prestige',0)} pts"

    def aff(self, txt):
        self.out.text = str(txt)

    def act_sonde(self, _):
        s = self.sym.text.strip().upper() or "TTE.PA"
        try:
            cfp, p, dev = prix_cfp(s)
            self.aff(f"{s} : {p} {dev} (soit {cfp:,.0f} F CFP)\nFlux temps réel OK.")
        except Exception as e:
            self.aff(f"Erreur {s} : {e}")

    def act_scanner(self, _):
        lignes = ["SCANNER TOP 10 (EN DIRECT) :"]
        for s in WATCHLIST:
            try:
                cfp, p, dev = prix_cfp(s)
                lignes.append(f"- {s:<8} : {p} {dev} ({cfp:,.0f} F)")
            except Exception:
                lignes.append(f"- {s:<8} : Indisponible")
        self.aff("\n".join(lignes))

    def act_simu(self, _):
        s = self.sym.text.strip().upper() or "TTE.PA"
        self.aff(f"Simulation Backtest sur {s} :\nCapital fictif 1 000 000 F\nStop-Loss -5% | Take-Profit +10%\nUtilise 'Acheter Act.' pour tester en direct !")

    def act_monde(self, _):
        box = BoxLayout(orientation="vertical")
        box.add_widget(Baie25DWidget(self.d.get("biens", [])))
        btn_close = Button(text="Retour Panneau", size_hint_y=0.15)
        pop = Popup(title="Baie de Nouméa 2.5D", content=box, size_hint=(0.95, 0.75))
        btn_close.bind(on_press=pop.dismiss)
        box.add_widget(btn_close)
        pop.open()

    def act_profil(self, _):
        acts = "\n".join([f"  - {k}: {v} action(s)" for k, v in self.d.get("actions", {}).items() if v > 0]) or "  Aucune action"
        biens = ", ".join(self.d.get("biens", [])) or "Aucun bien"
        shop = "\n".join([f"  - {nom}: {px:,.0f} F (Loyer +{r:,.0f} F)" for _, nom, px, r, _ in BOUTIQUE])
        self.aff(f"PROFIL JOUEUR (Mois #{self.d['mois']})\nCash: {self.d['cash']:,.0f} F | Prestige: {self.d['prestige']} pts\n\nACTIONS:\n{acts}\n\nBIENS: {biens}\n\nBOUTIQUE:\n{shop}")

    def act_travailler(self, _):
        sal = 180000
        for sp, spr, _, s_val in CARRIERES:
            if self.d["cash"] >= sp or self.d["prestige"] >= spr:
                sal = s_val
        rentes = sum(r for _, nom, _, r, _ in BOUTIQUE if nom in self.d.get("biens", []))
        net = sal + rentes - 85000
        self.d["cash"] += net; self.d["mois"] += 1; self.d["prestige"] += 2
        self.sauver()
        self.aff(f"Mois travaillé ! Salaire +{sal:,.0f} F + Rentes +{rentes:,.0f} F - Vie 85 000 F = {net:+,.0f} F")

    def act_acheter(self, _):
        s = self.sym.text.strip().upper() or "TTE.PA"
        q = max(1, int(self.qte.text or "1"))
        try:
            cfp, _, _ = prix_cfp(s)
            cout = cfp * q
            if self.d["cash"] >= cout:
                self.d["cash"] -= cout
                self.d["actions"][s] = self.d["actions"].get(s, 0) + q
                self.sauver()
                self.aff(f"Achat réussi : {q} x {s} pour {cout:,.0f} F CFP !")
            else:
                self.aff(f"Cash insuffisant ({cout:,.0f} F requis).")
        except Exception as e:
            self.aff(f"Erreur achat : {e}")

    def act_vendre(self, _):
        s = self.sym.text.strip().upper() or "TTE.PA"
        q = max(1, int(self.qte.text or "1"))
        if self.d["actions"].get(s, 0) >= q:
            cfp, _, _ = prix_cfp(s)
            gain = cfp * q
            self.d["actions"][s] -= q
            self.d["cash"] += gain
            self.sauver()
            self.aff(f"Vente réussie : {q} x {s} pour +{gain:,.0f} F CFP !")
        else:
            self.aff(f"Tu ne possèdes pas {q} action(s) {s}.")

    def act_boutique(self, _):
        for _, nom, px, r, pr in BOUTIQUE:
            if nom not in self.d["biens"] and self.d["cash"] >= px:
                self.d["cash"] -= px; self.d["biens"].append(nom); self.d["prestige"] += pr
                self.sauver()
                self.aff(f"Félicitations ! Tu as acheté : {nom} !")
                return
        self.aff("Aucun nouveau bien achetable avec ton cash actuel (voir Profil/Biens).")

if __name__ == "__main__":
    LaboFinanceAPK().run()

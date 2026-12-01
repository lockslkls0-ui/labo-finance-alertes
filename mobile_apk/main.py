import json, urllib.request
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView

class LaboMobileApp(App):
    def build(self):
        self.cash, self.mois, self.biens = 1000000, 1, []
        root = BoxLayout(orientation="vertical", padding=10, spacing=8)
        self.hud = Label(text=self.get_hud(), size_hint_y=0.08, bold=True)
        root.add_widget(self.hud)
        self.sym = TextInput(text="TTE.PA", multiline=False, size_hint_y=0.08)
        root.add_widget(self.sym)
        row = BoxLayout(size_hint_y=0.09, spacing=6)
        row.add_widget(Button(text="🔍 Prix Réel", on_press=self.check_prix))
        row.add_widget(Button(text="💼 Travailler (+1M)", on_press=self.travailler))
        row.add_widget(Button(text="🏠 Acheter Villa", on_press=self.acheter_villa))
        root.add_widget(row)
        self.out = Label(text="Prêt. Tape un symbole (TTE.PA, AAPL) et clique Prix Réel.", size_hint_y=None, halign="left", valign="top")
        self.out.bind(texture_size=self.out.setter("size"))
        sv = ScrollView()
        sv.add_widget(self.out)
        root.add_widget(sv)
        return root

    def get_hud(self):
        return f"Cash: {self.cash:,.0f} F | Mois: {self.mois} | Biens: {len(self.biens)}"

    def travailler(self, _):
        self.cash += 95000 + (350000 if "Villa" in self.biens else 0)
        self.mois += 1
        self.hud.text = self.get_hud()
        self.out.text = f"Mois #{self.mois} travaillé ! Salaire encaissé."

    def acheter_villa(self, _):
        if self.cash >= 85000000 and "Villa" not in self.biens:
            self.cash -= 85000000
            self.biens.append("Villa")
            self.hud.text = self.get_hud()
            self.out.text = "Félicitations ! Villa achetée (+350 000 F/mois de loyer)."
        else:
            self.out.text = "Cash insuffisant (85 000 000 F requis) ou déjà acquise."

    def check_prix(self, _):
        s = self.sym.text.strip().upper() or "TTE.PA"
        try:
            url = f"https://yahoo.com{s}?interval=1d&range=5d"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            data = json.loads(urllib.request.urlopen(req, timeout=6).read().decode())
            res = data["chart"]["result"].pop(0)
            prix = res["meta"]["regularMarketPrice"]
            dev = res["meta"]["currency"]
            self.out.text = f"{s} : {prix} {dev} (Flux temps réel OK)"
        except Exception as e:
            self.out.text = f"Erreur réseau pour {s} : {e}"

if __name__ == "__main__":
    LaboMobileApp().run()

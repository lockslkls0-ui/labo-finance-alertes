import json, urllib.request
from kivy.uix.widget import Widget
from kivy.graphics import Color, Rectangle, Ellipse, Triangle
from kivy.clock import Clock

def prix_cfp(sym):
    url = f"https://yahoo.com{sym}?interval=1d&range=1mo"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    data = json.loads(urllib.request.urlopen(req, timeout=6).read().decode())
    res = data["chart"]["result"].pop(0)
    p = float(res["meta"]["regularMarketPrice"])
    dev = res["meta"].get("currency", "EUR")
    return round(p * (119.33 if dev == "EUR" else 110.0), 0), p, dev

class Baie25DWidget(Widget):
    def __init__(self, biens, **kwargs):
        super().__init__(**kwargs)
        self.biens = biens
        self.vx = 40
        Clock.schedule_interval(self.update_scene, 1.0 / 30.0)

    def update_scene(self, dt):
        self.vx = (self.vx + 2.5) % max(300, self.width)
        self.canvas.clear()
        w, h = self.width, self.height
        with self.canvas:
            Color(0.22, 0.74, 0.97); Rectangle(pos=(0, h*0.45), size=(w, h*0.55))
            Color(0.11, 0.30, 0.85); Triangle(points=[0, h*0.45, w*0.35, h*0.85, w*0.75, h*0.45])
            Color(0.02, 0.71, 0.83); Rectangle(pos=(0, h*0.28), size=(w, h*0.17))
            Color(0.99, 0.90, 0.54); Rectangle(pos=(0, h*0.16), size=(w, h*0.12))
            Color(0.12, 0.16, 0.23); Rectangle(pos=(0, 0), size=(w, h*0.16))
            if "Villa Vue Mer" in self.biens:
                Color(0.97, 0.98, 0.99); Rectangle(pos=(w*0.08, h*0.22), size=(w*0.28, h*0.28))
                Color(0.93, 0.26, 0.26); Triangle(points=[w*0.06, h*0.50, w*0.22, h*0.64, w*0.38, h*0.50])
            elif "Studio Anse Vata" in self.biens:
                Color(0.88, 0.91, 0.94); Rectangle(pos=(w*0.10, h*0.22), size=(w*0.22, h*0.34))
            else:
                Color(0.97, 0.45, 0.08); Triangle(points=[w*0.08, h*0.22, w*0.18, h*0.40, w*0.28, h*0.22])
            if "Catamaran Lagon" in self.biens:
                Color(1, 1, 1); Rectangle(pos=(w*0.55, h*0.33), size=(w*0.16, h*0.04))
                Color(0.99, 0.94, 0.54); Triangle(points=[w*0.63, h*0.37, w*0.63, h*0.52, w*0.70, h*0.37])
            if "Pick-up 4x4 Neuf" in self.biens:
                Color(0.08, 0.64, 0.29); Rectangle(pos=(self.vx, h*0.05), size=(75, 26))
            elif "Citadine Occasion" in self.biens:
                Color(0.93, 0.26, 0.26); Rectangle(pos=(self.vx, h*0.05), size=(60, 22))
            else:
                Color(0.98, 0.80, 0.08); Ellipse(pos=(self.vx, h*0.05), size=(18, 26))

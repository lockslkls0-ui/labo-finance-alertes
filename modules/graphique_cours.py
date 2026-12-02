import urllib.request, json, csv, io
from datetime import datetime
import matplotlib.pyplot as plt

def _donnees_rapides(sym, period="6mo"):
    s_clean = sym.strip().upper() or "TTE.PA"
    # Source 1 : Yahoo Finance JSON léger avec User-Agent
    try:
        url = f"https://yahoo.com{s_clean}?range={period}&interval=1d"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (X11; Linux x86_64)"})
        with urllib.request.urlopen(req, timeout=4) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        res = data["chart"]["result"][0]
        dates, vals = [], []
        for t, c in zip(res["timestamp"], res["indicators"]["quote"][0]["close"]):
            if c is not None:
                dates.append(datetime.fromtimestamp(t))
                vals.append(float(c))
        if vals:
            return dates, vals
    except Exception:
        pass

    # Source 2 : Secours Stooq CSV gratuit (sans blocage 429)
    try:
        stooq_sym = s_clean.lower().replace(".pa", ".fr")
        if "." not in stooq_sym and "-" not in stooq_sym:
            stooq_sym += ".us"
        url2 = f"https://stooq.com{stooq_sym}&i=d"
        req2 = urllib.request.Request(url2, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req2, timeout=5) as resp2:
            rows = list(csv.DictReader(io.StringIO(resp2.read().decode("utf-8"))))[-130:]
        dates, vals = [], []
        for r in rows:
            if r.get("Close") and r["Close"] != "N/D":
                dates.append(datetime.strptime(r["Date"], "%Y-%m-%d"))
                vals.append(float(r["Close"]))
        if vals:
            return dates, vals
    except Exception:
        pass
    return [], []

def afficher_graphique(symbole, periode="6mo"):
    sym = symbole.strip().upper() or "TTE.PA"
    dates, vals = _donnees_rapides(sym, periode)
    plt.style.use("dark_background")
    fig, ax = plt.subplots(figsize=(9, 4.5))
    if vals:
        ax.plot(dates, vals, color="#38bdf8", linewidth=2.2, label=f"{sym} ({vals[-1]:.2f})")
        ax.fill_between(dates, vals, min(vals), color="#38bdf8", alpha=0.14)
        ax.set_title(f"Évolution de {sym} ({periode})", fontsize=13, fontweight="bold")
        ax.legend(loc="upper left")
    else:
        ax.text(0.5, 0.5, f"Aucune donnée disponible pour {sym}", ha="center", va="center", color="#f87171")
    ax.grid(True, linestyle="--", alpha=0.3)
    fig.autofmt_xdate()
    plt.tight_layout()
    plt.show()

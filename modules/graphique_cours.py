import urllib.request, json
from datetime import datetime
import matplotlib.pyplot as plt
import yfinance as yf

def _donnees_rapides(sym, period="6mo"):
    try:
        df = yf.download(sym, period=period, progress=False, threads=False)
        if hasattr(df, "columns") and getattr(df.columns, "nlevels", 1) > 1:
            df.columns = df.columns.get_level_values(0)
        if not df.empty and "Close" in df:
            s = df["Close"].dropna()
            if len(s) > 0:
                return list(s.index), [float(v) for v in s.values]
    except Exception:
        pass
    url = f"https://yahoo.com{sym}?range={period}&interval=1d"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=5) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    res = data["chart"]["result"][0]
    ts = res["timestamp"]
    closes = res["indicators"]["quote"][0]["close"]
    dates, vals = [], []
    for t, c in zip(ts, closes):
        if c is not None:
            dates.append(datetime.fromtimestamp(t))
            vals.append(float(c))
    return dates, vals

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

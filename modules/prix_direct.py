import sys, json, yfinance as yf

sym = sys.argv.pop(1) if len(sys.argv) > 1 else "TTE.PA"
t = yf.Ticker(sym)
h = t.history(period="1mo")
if h.empty:
    print(json.dumps({"ok": False}))
else:
    p = float(h["Close"].dropna().iloc[-1])
    info = t.info
    dev = info.get("currency", "EUR")
    cash = float(info.get("totalCash") or 0)
    dettes = float(info.get("totalDebt") or 0)
    marge = round(float(info.get("profitMargins") or 0) * 100, 2)
    ratio = (cash / dettes) if dettes > 0 else 2.0
    verdict = "SOLIDE" if (ratio > 0.5 and marge > 5) else ("A SURVEILLER" if marge > 0 else "RISQUE ELEVE")
    print(json.dumps({
        "ok": True, "sym": sym, "nom": info.get("shortName", sym), "prix": round(p, 2), "dev": dev,
        "cfp": round(p * (119.33 if dev == "EUR" else 110.0)),
        "min": round(float(h["Low"].min()), 2), "max": round(float(h["High"].max()), 2),
        "cash": int(cash), "dettes": int(dettes), "marge": marge, "verdict": verdict
    }))

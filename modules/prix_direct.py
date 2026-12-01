import sys, json, yfinance as yf

sym = sys.argv.pop(1) if len(sys.argv) > 1 else "TTE.PA"
t = yf.Ticker(sym)
h = t.history(period="1mo")
if h.empty:
    print(json.dumps({"ok": False}))
else:
    p = float(h["Close"].iloc[-1])
    dev = t.info.get("currency", "EUR")
    print(json.dumps({
        "ok": True, "sym": sym, "prix": round(p, 2), "dev": dev,
        "cfp": round(p * (119.33 if dev == "EUR" else 110.0)),
        "min": round(float(h["Low"].min()), 2), "max": round(float(h["High"].max()), 2)
    }))

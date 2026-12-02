import urllib.request, json
import yfinance as yf
import pandas as pd

def serie_propre(sym, period="6mo"):
    s = sym.strip().upper() or "TTE.PA"
    try:
        df = yf.download(s, period=period, progress=False, threads=False)
        if hasattr(df, "columns") and getattr(df.columns, "nlevels", 1) > 1:
            df.columns = df.columns.get_level_values(0)
        if not df.empty and "Close" in df:
            cl = pd.to_numeric(df["Close"], errors="coerce").dropna()
            if len(cl) > 0:
                return cl
    except Exception:
        pass
    try:
        url = f"https://yahoo.com{s}?range={period}&interval=1d"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=5) as r:
            res = json.loads(r.read().decode("utf-8"))["chart"]["result"][0]
        ts = res["timestamp"]
        vals = res["indicators"]["quote"][0]["close"]
        pairs = [(pd.to_datetime(t, unit="s"), float(v)) for t, v in zip(ts, vals) if v is not None]
        if pairs:
            idx, c = zip(*pairs)
            return pd.Series(c, index=idx, name="Close")
    except Exception:
        pass
    return pd.Series(dtype=float)

def dernier_prix(sym):
    cl = serie_propre(sym, "1mo")
    return float(cl.iloc[-1]) if len(cl) > 0 else 0.0

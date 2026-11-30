"""Daily trend bot for Alpaca (PAPER by default). Standard library only.
Env: ALPACA_KEY, ALPACA_SECRET, MAX_CAPITAL (required), DRY_RUN=1 to only print,
     ALPACA_LIVE=1 + LIVE_CONFIRM="I ACCEPT REAL TRADES" for real money (off by default)."""
import csv, datetime as dt, json, os, sys, urllib.request, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from trend_core import UNIVERSE, target_weights, plan_orders

LIVE = os.environ.get("ALPACA_LIVE") == "1" and os.environ.get("LIVE_CONFIRM") == "I ACCEPT REAL TRADES"
BASE = "https://api.alpaca.markets" if LIVE else "https://paper-api.alpaca.markets"
DATA = "https://data.alpaca.markets"
HDR = {"APCA-API-KEY-ID": os.environ.get("ALPACA_KEY", ""), "APCA-API-SECRET-KEY": os.environ.get("ALPACA_SECRET", ""),
       "Content-Type": "application/json"}


def call(url, body=None):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None, headers=HDR,
                                 method="POST" if body else "GET")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read() or b"{}")


def history():
    start = (dt.date.today() - dt.timedelta(days=420)).isoformat()
    out = {s: [] for s in UNIVERSE}
    token = None
    while True:
        q = {"symbols": ",".join(UNIVERSE), "timeframe": "1Day", "start": start, "limit": 10000,
             "adjustment": "split", "feed": "iex"}
        if token:
            q["page_token"] = token
        j = call(f"{DATA}/v2/stocks/bars?" + urllib.parse.urlencode(q))
        for sym, bars in (j.get("bars") or {}).items():
            out[sym] += [(b["t"][:10], b["c"]) for b in bars]
        token = j.get("next_page_token")
        if not token:
            break
    today = dt.date.today().isoformat()
    return {s: [c for d, c in sorted(v) if d < today] for s, v in out.items()}   # drop today's unfinished bar


def main():
    cap = float(os.environ.get("MAX_CAPITAL", "0"))
    if cap <= 0:
        sys.exit("MAX_CAPITAL is required")
    clock = call(f"{BASE}/v2/clock")
    if not clock.get("is_open"):
        print("market closed today, nothing to do"); return
    h = history()
    prices = {s: v[-1] for s, v in h.items()}
    acct = call(f"{BASE}/v2/account")
    usable = min(float(acct["equity"]), cap)
    held = {p["symbol"]: int(float(p["qty"])) for p in call(f"{BASE}/v2/positions") if p["symbol"] in UNIVERSE}
    w = target_weights(h)
    orders = plan_orders(w, prices, held, usable)
    mode = "LIVE" if LIVE else "PAPER"
    print(f"{mode} equity {acct['equity']} usable {usable:.0f} weights {({k: round(v, 3) for k, v in w.items()})} held {held}")
    if sum(sh * prices[s] for s, _, sh in orders) > usable:
        sys.exit("REFUSING: orders exceed usable capital")
    for sym, side, sh in orders:
        print(f"{'DRY' if os.environ.get('DRY_RUN') == '1' else 'SEND'} {side} {sh} {sym} ~${sh * prices[sym]:.0f}")
        if os.environ.get("DRY_RUN") == "1":
            continue
        r = call(f"{BASE}/v2/orders", {"symbol": sym, "qty": str(sh), "side": side.lower(), "type": "market", "time_in_force": "day"})
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "trades_log.csv"), "a", newline="") as f:
            csv.writer(f).writerow([dt.datetime.utcnow().isoformat(timespec="seconds"), mode, sym, side, sh, round(prices[sym], 2), r.get("status")])
    if not orders:
        print("no trades needed")


if __name__ == "__main__":
    main()

"""Pure trend logic (55/20 Donchian breakout, vol-targeted, capped). No network."""
import math, statistics as st

UNIVERSE = ["SPY", "QQQ", "TLT", "GLD", "UUP"]
ENTRY, EXIT = 55, 20            # breakout windows in trading days
MAX_PER_ETF = 0.30              # never more than 30% of the usable capital in one ETF
MAX_GROSS = 0.60                # never more than 60% of the usable capital invested in total
MIN_TRADE_USD = 25.0            # ignore tiny rebalances


def signal_state(closes, entry=ENTRY, exit_=EXIT):
    """Replay the breakout rule over the whole history; return 1 (long) or 0 (flat)."""
    s = 0
    for k in range(entry + 1, len(closes)):
        last = closes[k]
        hi = max(closes[k - entry:k])
        lo = min(closes[k - exit_:k])
        if s == 0 and last > hi:
            s = 1
        elif s == 1 and last < lo:
            s = 0
    return s


def target_weights(history, risk=0.10):
    """history: {symbol: [closes oldest->newest]}. Returns {symbol: weight of usable capital}."""
    n = len(history)
    w = {}
    for sym, c in history.items():
        if len(c) < ENTRY + 25 or signal_state(c) == 0:
            w[sym] = 0.0
            continue
        rets = [c[i] / c[i - 1] - 1 for i in range(len(c) - 20, len(c))]
        vol = (st.pstdev(rets) * math.sqrt(252)) or 1e-6
        w[sym] = min(risk / n / vol, MAX_PER_ETF)
    gross = sum(w.values())
    if gross > MAX_GROSS:                       # scale everything down together
        w = {k: v * MAX_GROSS / gross for k, v in w.items()}
    return w


def plan_orders(weights, prices, current_shares, usable_capital):
    """Return a list of (symbol, 'BUY'/'SELL', shares) to move holdings to the target."""
    orders = []
    for sym, w in weights.items():
        px = prices[sym]
        target = math.floor(w * usable_capital / px)
        diff = target - current_shares.get(sym, 0)
        if diff != 0 and abs(diff) * px >= MIN_TRADE_USD:
            orders.append((sym, "BUY" if diff > 0 else "SELL", abs(diff)))
    # sells first, so cash is freed before buys
    orders.sort(key=lambda o: 0 if o[1] == "SELL" else 1)
    return orders

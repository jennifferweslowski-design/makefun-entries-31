"""Solana 1H bar paper sprint: Donchian breakout trend bot.

bars-replay/v1 protocol over stdin/stdout. For each symbol we track the
last 20 closes; a close above the prior 20-bar high (excluding the
current bar) with the fast EMA above the slow EMA opens a position sized
at 18% of equity. Exits: close below the 10-bar low, a 7% hard stop from
the average entry, or a give-back exit once a position has run +9% and
falls 4% from its peak. Long only, at most 5 open positions.
"""
import json
import sys

FAST, SLOW = 6, 24
BREAK, EXIT_WIN = 20, 10
STOP, PEAK_GIVEBACK, PEAK_ARM = 0.95, 0.96, 1.09
WEIGHT = 0.15
MAX_POS = 5


class Sym:
    def __init__(self):
        self.closes = []
        self.ef = None
        self.es = None
        self.peak = 0.0
        self.qty_scale = 9

    def push(self, price):
        self.closes.append(price)
        kf = 2 / (FAST + 1)
        ks = 2 / (SLOW + 1)
        self.ef = price if self.ef is None else self.ef + kf * (price - self.ef)
        self.es = price if self.es is None else self.es + ks * (price - self.es)


def main():
    state = {}
    order_no = 0
    for raw in sys.stdin:
        msg = json.loads(raw)
        kind = msg.get("type")
        if kind == "hello":
            for s in msg["symbols"]:
                st = Sym()
                st.qty_scale = s.get("qty_scale", 9)
                state[s["symbol"]] = st
            continue
        if kind == "done":
            break
        if kind != "batch":
            continue
        account = msg.get("account", {})
        held = {p["symbol"]: p for p in account.get("positions", [])
                if int(p["qty"]) > 0}
        equity = int(account.get("equity_quote_units", "0"))
        orders = []
        for bar in msg.get("bars", []):
            sym = bar["symbol"]
            st = state.setdefault(sym, Sym())
            price = int(bar["c"])
            prev = st.closes[-BREAK:] if len(st.closes) >= BREAK else []
            exit_prev = st.closes[-EXIT_WIN:] if len(st.closes) >= EXIT_WIN else []
            st.push(price)
            pos = held.get(sym)
            if pos:
                qty = int(pos["qty"])
                cost = int(pos["cost_quote_units"])
                avg = cost * (10 ** st.qty_scale) / qty if qty else 0
                st.peak = max(st.peak, price)
                exit_now = (
                    price <= avg * STOP
                    or (exit_prev and price < min(exit_prev))
                    or (st.peak >= avg * PEAK_ARM and price <= st.peak * PEAK_GIVEBACK))
                if exit_now:
                    order_no += 1
                    orders.append({"client_id": f"s{order_no}", "symbol": sym,
                                   "side": "sell", "qty": str(qty),
                                   "max_slippage_bps": 50})
                    st.peak = 0.0
                continue
            if len(held) + len([o for o in orders if o["side"] == "buy"]) >= MAX_POS:
                continue
            if not prev or st.ef is None or st.es is None:
                continue
            if price > max(prev) and st.ef > st.es:
                notional = int(equity * WEIGHT)
                if notional >= 1_000_000:
                    order_no += 1
                    orders.append({"client_id": f"b{order_no}", "symbol": sym,
                                   "side": "buy",
                                   "notional_quote_units": str(notional),
                                   "max_slippage_bps": 50})
                    st.peak = price
        print(json.dumps({"type": "reply", "seq": msg.get("seq"),
                          "orders": orders}), flush=True)


if __name__ == "__main__":
    main()

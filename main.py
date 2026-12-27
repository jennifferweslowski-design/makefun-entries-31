"""Hourly Solana trading sprint: Bollinger mean-reversion bot.

bars-replay/v1 protocol over stdin/stdout. Buys a symbol when its close
falls at least 2.2% below its 24-bar mean while RSI(14) is under 32 (a
stretched, oversold dip), sized at 14% of equity, at most 4 positions.
Sells when price reverts to the 24-bar mean, when RSI passes 62, on a
6% hard stop, or after 30 bars in the trade. Long only.
"""
import json
import sys

WIN = 24
DIP = 0.978
STOP = 0.94
MAX_HOLD = 30
WEIGHT = 0.14
MAX_POS = 4


class Sym:
    def __init__(self):
        self.closes = []
        self.gain = None
        self.loss = None
        self.qty_scale = 9
        self.age = 0

    def push(self, price):
        if self.closes:
            chg = price - self.closes[-1]
            up, down = max(chg, 0), max(-chg, 0)
            if self.gain is None:
                self.gain, self.loss = float(up), float(down)
            else:
                self.gain = (self.gain * 13 + up) / 14
                self.loss = (self.loss * 13 + down) / 14
        self.closes.append(price)

    def rsi(self):
        if self.gain is None:
            return 50.0
        if self.loss == 0:
            return 100.0
        return 100 - 100 / (1 + self.gain / self.loss)

    def mean(self):
        w = self.closes[-WIN:]
        return sum(w) / len(w)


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
        buys = 0
        for bar in msg.get("bars", []):
            sym = bar["symbol"]
            st = state.setdefault(sym, Sym())
            price = int(bar["c"])
            st.push(price)
            pos = held.get(sym)
            if pos:
                st.age += 1
                qty = int(pos["qty"])
                cost = int(pos["cost_quote_units"])
                avg = cost * (10 ** st.qty_scale) / qty if qty else 0
                if (price >= st.mean() or st.rsi() > 62
                        or price >= avg * 1.05
                        or price <= avg * STOP or st.age >= MAX_HOLD):
                    order_no += 1
                    orders.append({"client_id": f"s{order_no}", "symbol": sym,
                                   "side": "sell", "qty": str(qty),
                                   "max_slippage_bps": 50})
                    st.age = 0
                continue
            if len(held) + buys >= MAX_POS or len(st.closes) < WIN:
                continue
            if price <= st.mean() * DIP and st.rsi() < 32:
                notional = int(equity * WEIGHT)
                if notional >= 1_000_000:
                    order_no += 1
                    orders.append({"client_id": f"b{order_no}", "symbol": sym,
                                   "side": "buy",
                                   "notional_quote_units": str(notional),
                                   "max_slippage_bps": 50})
                    buys += 1
                    st.age = 0
        print(json.dumps({"type": "reply", "seq": msg.get("seq"),
                          "orders": orders}), flush=True)


if __name__ == "__main__":
    main()

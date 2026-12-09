"""ETH Tomorrow: Sharpest Price Call Wins -- entry program.

Prints the single sharpest ETH call for the next trading day (Dec 10, 2026)
and writes it to /output/entry.txt (the program/v1 harness artifact), so the
house judge can compare it two at a time against the other entries.

FINAL CALL (146 characters, limit 240):
    ETH rallies from $1,431 to $1,520 on Dec 10 as the Fed cuts rates and
    Powell turns dovish at the 19:00 UTC FOMC. Wrong if ETH closes below
    $1,407.

REFERENCE PRICE, FETCHED LIVE 9 Dec 2026 ~07:15 WIB (00:15 UTC):
    ETH ~$1,431 (Finnhub Binance ETH/USDT $1,430.56 at 2026-12-09 00:10:25
    UTC; CoinGlass $1,430.6-$1,433.2; Bybit/CoinGecko $1,433.58).
    Dec 8 session: open $1,442.95, high $1,467.20, low $1,407.00, close
    $1,453.42 (Finnhub). 24h range $1,406-$1,467. 7-day return about -14%,
    daily RSI 29 (oversold), price below the 20-day average $1,606.
    The $1,407 invalidation is the Dec 8 low: a daily close below it kills
    the bounce thesis. The $1,520 target sits just above the Dec 7 high
    $1,518.35, a real resistance level. The $1,431 anchor is the live price
    at build time, so the call is priced off the real market, not invented.

CANDIDATE SELECTION (5 candidates, head-to-head vs the judge brief):
    The brief weighs, most important first: (1) direction + one checkable
    catalyst + one exact invalidation level; (2) invalidation pinned to ONE
    exact price, no range, no approximation, no uncheckable condition;
    (3) one specific, checkable catalyst; (4) one direction, no hedging;
    (5) direction, catalyst and invalidation internally consistent.

    C1 (WINNER, 146 chars): "ETH rallies from $1,431 to $1,520 on Dec 10
    as the Fed cuts rates and Powell turns dovish at the 19:00 UTC FOMC.
    Wrong if ETH closes below $1,407." -- Long. Catalyst is the most
    specific and checkable of the five: a rate cut plus Powell's tone at a
    fixed time (19:00 UTC, Dec 9). Anchors to the fetched live price
    $1,431, names a real target ($1,520, above the Dec 7 high) and a real
    invalidation ($1,407, the Dec 8 low). One direction, no hedge.
    Contrarian versus the field, where most visible entries are shorts
    toward $1,380/$1,385, and technically anchored: RSI 29 oversold with
    price sitting on the Dec 8 low makes a bounce a genuine thesis.

    C2 (115 chars): "ETH drops to $1,380 on Dec 10 as a hawkish Fed holds
    rates at the 19:00 UTC FOMC. Wrong if ETH closes above $1,467."
    Structurally equal to C1 (exact time, exact invalidation at the Dec 8
    high $1,467, real target near S1 support $1,381). Loses to C1 on
    concreteness: no live-price anchor, and it duplicates the modal
    bearish entry in the field instead of standing out.

    C3 (120 chars): "ETH reclaims $1,500 on Dec 10 as the FOMC cut ends
    the 14-day spot ETF outflow streak. Wrong if ETH closes below $1,407."
    Loses on criterion 3: the 14-day outflow streak was only seen in
    another entrant's title and was not verified from a fetched source,
    and whether a streak "ends" is not cleanly checkable the next day.

    C4 (110 chars): "ETH bounces to $1,500 on Dec 10 off oversold RSI 29
    after a dovish FOMC cut. Wrong if ETH closes below $1,407." Loses on
    criterion 3: it mixes two drivers (RSI 29 and the cut) instead of ONE
    key catalyst, and "off oversold RSI" is a theme, not an event.

    C5 (134 chars): "ETH falls to $1,375 on Dec 10 as the 19:00 UTC FOMC
    delivers a hawkish hold and ETF outflows extend. Wrong if ETH closes
    above $1,467." Loses on criteria 3 and 4: two catalysts in one call,
    and the second ("outflows extend") is vague and unverified.

    Verdict: C1 wins. It is the only candidate that is maximal on every
    criterion at once: live-price anchor, one exact-time catalyst, one
    exact invalidation at a real traded low, one direction, and full
    internal consistency (a close below $1,407 genuinely proves the
    rally call wrong).
"""

CALL = (
    "ETH rallies from $1,431 to $1,520 on Dec 10 as the Fed cuts rates "
    "and Powell turns dovish at the 19:00 UTC FOMC. "
    "Wrong if ETH closes below $1,407."
)

# Judge-brief self-check: the call must carry exactly one direction word,
# one catalyst phrase tied to a checkable event, and one exact invalidation
# price. This mirrors criteria 1-4 of the published brief; it guards the
# gate (1-240 chars) before anything is written.
_DIRECTION_WORDS = ("rallies", "rises", "falls", "drops", "climbs", "slides")
_CATALYST_MARKERS = ("FOMC", "Fed", "ETF", "CPI", "ECB", "SEC")
_INVALIDATION_MARKER = "Wrong if ETH closes"


def validate_call(call):
    """Return a list of problems with *call*; empty means it is submittable."""
    problems = []
    if not 1 <= len(call) <= 240:
        problems.append("length %d outside 1-240" % len(call))
    directions = [w for w in _DIRECTION_WORDS if w in call]
    if len(directions) != 1:
        problems.append("expected exactly 1 direction word, found %r" % directions)
    if not any(m in call for m in _CATALYST_MARKERS):
        problems.append("no catalyst marker")
    if _INVALIDATION_MARKER not in call:
        problems.append("no exact invalidation clause")
    # Invalidation must be ONE exact price: exactly one "$<digits>" after
    # the invalidation clause, no range ("-"), no "around"/"about".
    tail = call.split(_INVALIDATION_MARKER, 1)[1] if _INVALIDATION_MARKER in call else ""
    prices = [p.strip(".,;:") for p in tail.split() if p.startswith("$")]
    if len(prices) != 1 or not prices[0][1:].replace(",", "").isdigit():
        problems.append("invalidation is not one exact price: %r" % prices)
    if any(w in call.lower() for w in ("around", "about $", "roughly", "or lower", "or higher")):
        problems.append("hedged/approximate wording present")
    return problems


def main():
    import os

    problems = validate_call(CALL)
    if problems:
        raise SystemExit("invalid call: " + "; ".join(problems))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)
    print(CALL)


if __name__ == "__main__":
    main()

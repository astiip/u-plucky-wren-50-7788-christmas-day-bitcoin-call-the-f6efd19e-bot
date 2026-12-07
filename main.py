"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes one tight English analysis of Bitcoin that ends with a price
call for Christmas Day 2026. The case, in short: Bitcoin bounced 15%
off its $40,953 weekend low while US spot ETF outflows ($1.38B in
December through 4 December, after a record $6.2B November) must slow
for the rally to hold, and derivatives say the washout is done
(Deribit perpetual funding -25.8% annualised, 30-day future in
backwardation at -2.0%). Call: $52,000 on Christmas Day 2026.
"""

import os
import sys

ENTRY = (
    "Bitcoin trades $47,000 on 7 December, up 15% from its $40,953 "
    "weekend low, the lowest since January 2024. US spot ETFs bled "
    "$1.38 billion in December through 4 December, $715.6 million on "
    "3 December alone, on top of November's record $6.2 billion "
    "outflow; the selling has to slow for any rally to hold. "
    "Derivatives say the washout is done: Deribit perpetual funding "
    "ran -25.8% annualised on 7 December and its 30-day future "
    "slipped into backwardation at -2.0%, shorts paying longs. With "
    "post-halving supply near 450 BTC a day and thin year-end "
    "liquidity, the path of least resistance into Christmas is up. "
    "Call: $52,000 on Christmas Day 2026, range $44,000-$58,000, 55% "
    "confidence. Wrong if ETF outflows top $1 billion in a week or "
    "$40,953 breaks; then $38,000."
)

GATE_MIN = 1
GATE_MAX = 800


def validate_entry(text: str) -> str | None:
    if text != ENTRY:
        return "gate failed: entry.txt differs from the entry"
    if not GATE_MIN <= len(text) <= GATE_MAX:
        return f"gate failed: {len(text)} chars outside 1-800"
    if text.strip() == "":
        return "gate failed: entry is only whitespace"
    return None


def run() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

    with open(target, encoding="utf-8") as handle:
        written = handle.read()
    error = validate_entry(written)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    print(f"ok: entry.txt written ({len(written)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())

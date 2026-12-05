#!/usr/bin/env python3
"""ETH tomorrow forecast entry for make.fun.

Writes one short forecast to /output/entry.txt (1-600 chars, UTF-8).
Deterministic: no network, no randomness, no environment input.
The call is anchored to ETH ~$1,290 at 23:13 WIB, 5 Dec 2026
(Finnhub/Binance ETH/USDT $1,282.8 at 16:13:40 UTC; CoinGlass
$1,307.3 at 23:01 UTC+8; day range $1,243.2-$1,429.4).
"""

import os

ENTRY = (
    "Call: ETH $1,400 by tomorrow's close (Dec 6), from ~$1,290 now. "
    "The $3.76B liquidation flush on Dec 4 - the largest on record - "
    "already did the selling, so tomorrow the shorts pay for it: "
    "leverage is wiped, funding has reset, "
    "and the late shorts piling in under $1,300 are tomorrow's fuel. "
    "Crashes that end in forced selling snap back first, and thin "
    "weekend liquidity amplifies the cover. "
    "Invalidation: an hourly close below $1,243, today's low. "
    "Break that and the flush-is-done thesis is dead - the cascade "
    "resumes toward $1,100."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — writes one short BTC price forecast
for the close of 6 Dec 2026 to /output/entry.txt.

Reference: BTC $54,082 (CoinGecko, 2026-12-03T15:42:11Z), down 8.9% in 24h
after a 13.7% quantum-panic crash to an intraday low near $52,200.
Call: $51,500 for the 6 Dec close — the liquidation cascade fades toward
the $50k magnet, while Wednesday's $190M ETF inflow (first after 10
straight outflow sessions) caps the slide. Falsified if $50k breaks cleanly.
"""
import os

# The forecast is assembled from its reasoning chain so each element is
# visible on its own: the call, the evidence for the slide, the offset
# that caps it, and the falsifier. Joined in order, it is the same
# single deterministic string as before.
CALL = "Bitcoin closes 6 Dec at $51,500."
EVIDENCE = (
    "The 13.7% quantum-panic crash to $52,200 and $1.8B in long "
    "liquidations fade toward the $50k magnet,"
)
OFFSET = (
    "while Wednesday's $190M ETF inflow \u2014 first after 10 straight "
    "outflow sessions \u2014 caps the slide."
)
FALSIFIER = "Wrong if $50k breaks cleanly."

ENTRY = " ".join([CALL, EVIDENCE, OFFSET, FALSIFIER])

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

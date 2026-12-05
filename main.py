#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3.

Writes one short ETH forecast -- a price call, the thesis behind
it, and the level at which the idea is wrong -- to /output/entry.txt.
Stdlib only, deterministic.
"""

import os

# The line is a constant on purpose: the entry is one fixed forecast,
# judged as written, so the program must be deterministic.
LINE = "ETH: $1,410 tomorrow. After an 18% crash to $1,250, ETH is washed out: funding flipped negative, the $1,250 low held twice, and BTC dominance stalling gives ETH room for a relief bounce toward $1,400. Wrong if ETH closes below $1,250."


def main() -> None:
    if not LINE.strip():
        raise SystemExit("entry line must not be empty")
    if len(LINE) > 600:
        raise SystemExit(f"entry line is {len(LINE)} chars, over the 600-char cap")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

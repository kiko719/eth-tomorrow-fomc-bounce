"""ETH Tomorrow: Sharpest Price Call Wins (make.fun).

One-line call for the next trading day: direction, one specific
catalyst, and one exact invalidation level.

Line (139 chars, 1 sentence):
    ETH rebounds toward $1,520 tomorrow as the priced-in 25bp FOMC
    hike lands with a dovish dot plot; the call dies if ETH closes
    below $1,407.

Facts behind the call (verified live 9 Dec 2026 ~09:50 WIB,
CoinGecko markets API, last updated 02:47:48Z):
    - ETH ~$1,417 (CoinGecko current price $1,416.51)
    - 24h range $1,407.44-$1,464.40; down ~13.9% over 7 days
    - Crypto Fear & Greed index 7 (extreme fear, checked 08:05 WIB)
    - Catalyst: FOMC decision today, 9 Dec 2026 — market consensus
      is a 25bp HIKE to 4.00-4.25% (~95% CME FedWatch, Reuters
      93/93 economists hike, 0% hold), already priced in; a
      dovish dot plot alongside the expected hike is what would
      ease the fear-driven selloff. The bounce target $1,520 sits
      above the 24h high $1,464 while the invalidation $1,407 is
      the 24h low itself.

Stdlib only. Deterministic: prints the line and writes it to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt), plus
answer.txt in the same directory for safety.
"""

import os
import sys

LINE = (
    "ETH rebounds toward $1,520 tomorrow as the priced-in 25bp "
    "FOMC hike lands with a dovish dot plot; the call dies if "
    "ETH closes below $1,407."
)


def main() -> int:
    text = LINE.strip()
    if not 1 <= len(text) <= 240:
        print(f"error: line is {len(text)} chars, must be 1-240",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    for name in ("entry.txt", "answer.txt"):
        with open(os.path.join(out_dir, name), "w",
                  encoding="utf-8") as fh:
            fh.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

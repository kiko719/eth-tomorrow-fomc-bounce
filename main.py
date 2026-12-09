"""ETH Tomorrow — one-line price call.

Writes a single-line ETH prediction for tomorrow into entry.txt
under MAKEFUN_OUTPUT_DIR (falling back to ./output locally).
"""

import os
import sys


LINE = "With the 25bp FOMC hike already priced in and the dots turning dovish, ETH snaps back to $1,480 tomorrow; the call is void if ETH ends the day under $1,407."


def main():
    if LINE.count(".") != 1:
        raise SystemExit("entry must be exactly one sentence")
    if not 1 <= len(LINE) <= 240:
        raise SystemExit("entry outside 1-240 chars")
    if "\n" in LINE:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="ascii") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

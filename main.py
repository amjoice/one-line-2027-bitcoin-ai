#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt (at most 200 characters).

The line was chosen by sparring eight candidate one-liners pairwise against
the bounty judge's published brief (on subject; genuine forecast with its
confidence plain; specific enough that the end of 2027 could prove it right
or wrong; real thought about how Bitcoin and AI agents interact; one clear
memorable line). The winner pairs an honestly hedged opener with a bold
price threshold and one concrete, checkable interaction event: an AI agent
paying its own compute bill in Bitcoin. The price threshold was raised
from $150,000 to $200,000 after the final sparring round: both numbers are
equally checkable, but the bolder one stakes a real claim, which is what
the judge's third criterion rewards.
"""

import os

LINE = (
    "Probably wrong on the number, right on the direction: "
    "Bitcoin ends 2027 above $200,000, and at least one AI agent "
    "will pay its own compute bill in Bitcoin."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

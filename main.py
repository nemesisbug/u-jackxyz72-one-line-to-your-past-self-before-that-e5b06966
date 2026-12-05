#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one line to /output/entry.txt: the warning I wish I could
send back to myself moments before the trade I regret most — the night I
bet the rent on a barber's tip.
"""

import os

LINE = (
    "You are about to bet the rent on a coin your barber tipped you "
    "\u2014 it's $0.83 now, $0.12 by sunrise, and the barber sold an hour ago."
)


def main() -> None:
    # Gate: exactly one line, 1-280 UTF-8 characters, no explanation.
    assert "\n" not in LINE and 1 <= len(LINE) <= 280, "line fails the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""SOL Tomorrow entry: one exact SOL/USD call for tomorrow plus its catalyst.

The brief rewards a complete call (level, day, catalyst), a concrete
mechanism naming who buys or sells and why, conviction with no hedging,
and an angle the rest of the field will not have. SOL sits near $60.8
after a +2% bounce to a $63.27 intraday high inside a -26% month, so
the sharpest mechanism is the fight over that high: shorts who faded
the bounce are trapped under it. Version 4: the range holds both ends.
"""

LEVEL = "SOL settles tomorrow at $61.75"
MECHANISM = ": dip buyers keep defending $60, but the $63.27 supply wall "
CATALYST = "caps every push before the weekend."

LINE = LEVEL + MECHANISM + CATALYST


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

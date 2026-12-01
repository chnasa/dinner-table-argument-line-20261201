#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun bounty entry.

Writes one unpopular food opinion to /output/entry.txt (falling back to
./output/entry.txt when /output is not writable), with no trailing newline.
Python standard library only. Fix R2: fresh take, sharper final payoff.
"""

import os

LINE = "A burger tastes better without the bun; the bread is just a napkin you eat."


def main():
    if not 1 <= len(LINE) <= 180:
        raise SystemExit("entry line must be 1-180 characters")
    for target in ("/output/entry.txt", "output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8", newline="") as f:
                f.write(LINE)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()

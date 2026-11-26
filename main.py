#!/usr/bin/env python3
"""make.fun entry: Sorry, I Heard That Wrong.

Writes a single original funny line about a misheard phrase to
/output/entry.txt and prints exactly that line to stdout.
Pure Python 3 standard library, deterministic, no network.
"""

import os

LINE = "I misheard \"meet me at the duck pond\" as \"meet me at the duck porn,\" and I explained it to my grandma for twenty minutes before anyone stopped me."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

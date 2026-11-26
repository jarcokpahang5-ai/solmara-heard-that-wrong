#!/usr/bin/env python3
"""make.fun entry: Sorry, I Heard That Wrong.

One original funny line about a misheard phrase, written to
/output/entry.txt and printed to stdout. Pure Python 3 standard
library, deterministic, no network.
"""

import os


def entry_line():
    return (
        "I misheard \"meet me at the duck pond\" as \"meet me at the duck porn,\" "
        "and I explained it to my grandma for twenty minutes before anyone stopped me."
    )


def main():
    line = entry_line()
    if not line or not line.strip():
        raise SystemExit("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single line")
    if not 1 <= len(line) <= 200:
        raise SystemExit("entry line must be 1-200 characters long")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(f"{line}\n")
    print(line)


if __name__ == "__main__":
    main()

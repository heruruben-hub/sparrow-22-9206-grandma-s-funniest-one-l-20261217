#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Grandma's Funniest One-Liner — entry for make.fun.

Writes one original grandma text (at most 120 characters) to
/output/entry.txt, as required by the competition gate.
"""

import os

LINE = (
    "Honey, I told the church ladies you're single. "
    "Three grandsons are coming Sunday. "
    "Wear the blue shirt. Love, Grandma"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120
    assert LINE.strip()
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        # Local fallback when /output is not writable.
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()

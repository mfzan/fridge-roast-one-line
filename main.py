#!/usr/bin/env python3
"""Fridge Roast: One Line, Biggest Laugh -- make.fun entry.

Writes a single roast line about a smart fridge to /output/entry.txt.
The bounty allows one line of at most 200 characters.
"""

import os
import stat
import sys

os.umask(0o022)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "My smart fridge left a one-star review of my diet on its touchscreen, "
    "so now the ice cream drawer only opens after a captcha."
)


def main() -> int:
    line = LINE.strip()
    if len(line) > MAX_CHARS:
        print(
            f"error: line is {len(line)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    if mode != 0o644:
        print(
            f"error: {OUTPUT_PATH} mode is {oct(mode)}, expected 0o644",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Fridge Roast: One Line, Biggest Laugh -- make.fun entry.

Writes a single roast line about a smart fridge to /output/entry.txt.
The bounty allows one line of at most 200 characters.

The line is built from two beats: the setup (the fridge judges my diet)
and the punchline (it locks the ice cream behind a captcha).
"""

import os
import stat
import sys

os.umask(0o022)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"

SETUP = "My smart fridge left a one-star review of my diet on its touchscreen,"
PUNCHLINE = "so now the ice cream drawer only opens after a captcha."


def build_line() -> str:
    """Join the setup and the punchline into the single entry line."""
    return f"{SETUP} {PUNCHLINE}".strip()


def validate_line(line: str) -> str | None:
    """Return an error message if the line breaks the bounty rules, else None."""
    if not line:
        return "entry line is empty"
    if "\n" in line or "\r" in line:
        return "entry must be a single line"
    if len(line) > MAX_CHARS:
        return f"line is {len(line)} chars, over the {MAX_CHARS} limit"
    return None


def write_entry(line: str) -> int:
    """Write the validated line to /output/entry.txt, world-readable."""
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # The grader collects outputs as another user: the file itself must
    # be 0644. Never chmod the /output directory (it is root-owned).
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


def main() -> int:
    line = build_line()
    error = validate_line(line)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1
    return write_entry(line)


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""One-Star Earth - entry writer

Writes the entry text to MAKEFUN_OUTPUT_DIR/entry.txt (the make.fun
program/v1 artifact). Pure Python 3 standard library, deterministic:
the same text on every run.
"""

import os

ENTRY = "The locals voluntarily queue for an hour to ride a metal box forty floors up, then queue again to come back down, and call it a view. One star: the ocean covers most of the property, yet they charge extra to sit near it."


def main():
    # The gate accepts 1 to 250 characters; fail loudly rather than
    # write an entry the scorer would mark invalid.
    if not 1 <= len(ENTRY) <= 250:
        raise SystemExit(f"entry is {len(ENTRY)} characters, outside 1-250")
    if ENTRY != ENTRY.strip() or "\n" in ENTRY:
        raise SystemExit("entry must be clean text on one line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

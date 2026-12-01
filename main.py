#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — make.fun entry.

Writes a single pitch line (max 199 characters) to entry.txt.
Python 3 standard library only, no network, fully deterministic.
"""

import os
import sys

ENTRY = (
    "I know what you're thinking \u2014 'I live on ice.' "
    "But sir, you live on RENTED ice. "
    "This block? Yours. Deed included. No landlord."
)

MAX_CHARS = 199


def main() -> int:
    if not ENTRY or not ENTRY.strip():
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if len(ENTRY) > MAX_CHARS:
        print(
            f"error: entry is {len(ENTRY)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    if ENTRY != ENTRY.strip():
        print("error: entry has leading or trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    expected = ENTRY + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(expected)

    with open(path, "rb") as f:
        written = f.read()
    if written != expected.encode("utf-8"):
        print("error: written file does not match the entry", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(ENTRY)}/{MAX_CHARS} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

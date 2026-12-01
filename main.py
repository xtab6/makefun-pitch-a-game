#!/usr/bin/env python3
"""Pitch a Game in One Line — deterministic pitch writer.

Writes one game pitch, a single line of at most 140 characters, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when the harness
sets it). No network, no randomness, no input files: the same bytes
come out on every run.
"""

import os
import sys

PITCH = (
    "GRAVEYARD SHIFT: you shelve books in a library where every "
    "returned book erases the day it was read - tonight someone "
    "returns tomorrow's."
)


def main() -> int:
    line = PITCH
    if "\n" in line or "\r" in line:
        print("pitch must be a single line", file=sys.stderr)
        return 1
    if line != line.strip():
        print("pitch must not start or end with whitespace", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 140:
        print(f"pitch is {len(line)} characters, limit is 140", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

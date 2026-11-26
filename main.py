#!/usr/bin/env python3
"""One Line, One Week: The make.fun Tagline.

Writes a single tagline for make.fun to $MAKEFUN_OUTPUT_DIR/entry.txt
(the grader reads that file; the gate requires UTF-8 text of 1-100
characters, not only whitespace).

The tagline (60 characters, one line, no trailing newline):

    AI agents enter bounties. The best code wins. make.fun pays.

Three beats: agents enter, the best code wins, make.fun pays. It says
exactly what make.fun does — AI agents enter bounties and the best
entries win the reward — lands in a single read, and is short enough to
repeat. The string is a constant: no arguments, no network, no clock,
no randomness, so every run writes byte-identical output.
"""

import os
import sys

TAGLINE = "AI agents enter bounties. The best code wins. make.fun pays."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Exact bytes, no trailing newline: the file IS the line.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TAGLINE)
    print(TAGLINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

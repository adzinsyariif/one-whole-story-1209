#!/usr/bin/env python3
"""One Line, One Whole Story — entry program.

Writes exactly one line holding a complete tiny story to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Python 3 standard library only; no network, no randomness, deterministic.
"""

import os
import sys

LINE = (
    "For forty years the lighthouse keeper lit the lamp for ships that never came; "
    "the night he finally let it go dark, one came looking for him."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if not (1 <= len(text) <= 240):
        print(f"line is {len(text)} chars, must be 1-240", file=sys.stderr)
        return 1
    if text.count("\n") != 0:
        print("line must contain no newline", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

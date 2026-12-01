#!/usr/bin/env python3
"""Release Notes From Real Life — make.fun entry.

Writes the single changelog line for the entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /tmp), with no trailing newline.
Standard library only.
"""

import os
import sys

LINE = (
    "v1.9.3 \u2014 Fixed: the 'quick 5-minute' YouTube break. "
    "It now ends at 2:47 a.m. Known issue: you still call it research."
)


def main() -> int:
    if not LINE.strip():
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if len(LINE) > 160:
        print(f"error: entry line is {len(LINE)} chars, exceeds 160", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/tmp"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

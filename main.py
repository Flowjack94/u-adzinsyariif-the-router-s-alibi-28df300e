#!/usr/bin/env python3
"""The Router's Alibi — one funny line from a WiFi router.

Writes the router's excuse for dropping the connection at the worst
possible moment to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Bare standard library only; output is byte-identical on every run.
"""

import os

LINE = "I didn't drop you \u2014 I heard 'this call decides my promotion' and fainted. Routers have feelings too, mostly fear."


def main():
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

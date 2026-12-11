#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late.

Writes a single line (max 200 chars) to entry.txt.
Stdlib only, deterministic.
"""

import os

LINE = "My GPS kept saying 'arriving in four minutes' for forty minutes, and I believed it every time."


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

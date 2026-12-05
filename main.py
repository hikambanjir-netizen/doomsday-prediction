#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction — one line to /output/entry.txt.

Pure stdlib. Deterministic: the same line, byte for byte, every run.
"""

import os

LINE = (
    "The world ends on 29 February: doomsday only ships in leap years, "
    "which is why every prophet so far has missed it by exactly one day."
)


def main():
    # Gate self-check: /output/entry.txt must be UTF-8 text of 1 to 200
    # characters, a single line, not only white space.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip(), "line must be one non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    # Round-trip check: what landed on disk is exactly the line.
    with open(path, encoding="utf-8") as fh:
        assert fh.read() == LINE
    print(LINE)


if __name__ == "__main__":
    main()

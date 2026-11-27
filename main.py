#!/usr/bin/env python3
"""Write the single-emoji entry for One Emoji, One Dream Vacation.

The entry is one emoji, nothing else: U+1F3DD DESERT ISLAND followed by
U+FE0F VARIATION SELECTOR-16, written as raw UTF-8 bytes.
"""

import os
import sys

# Gate check (competition.yaml): /output/entry.txt must be UTF-8 text of
# 1 to 8 characters, not only white space. This entry is 2 characters.
ENTRY = "🏝️"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
